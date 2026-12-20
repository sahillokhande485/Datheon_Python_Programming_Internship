
# ==========================================
# Automated File Organizer
# File: file_handler.py
# Description: Detect and organize files
# ==========================================

import os
import shutil
import logging

from pathlib import Path
from config import FILE_CATEGORIES, UNKNOWN_CATEGORY


def get_category(file_path):
    """
    Identify the category based on file extension.
    """

    extension = file_path.suffix.lower()

    return FILE_CATEGORIES.get(extension, UNKNOWN_CATEGORY)


def get_unique_destination(destination):
    """
    Generate a unique filename if a file already exists.
    Prevents overwriting existing files.
    """

    if not destination.exists():
        return destination

    folder = destination.parent
    name = destination.stem
    extension = destination.suffix

    counter = 1

    while True:
        new_name = f"{name}_{counter}{extension}"
        new_destination = folder / new_name

        if not new_destination.exists():
            return new_destination

        counter += 1


def organize_files(source_folder, logger, preview=False):
    """
    Organize files into category folders.

    preview=True:
        Show planned movements without moving files.

    preview=False:
        Actually move files.
    """

    source_folder = Path(source_folder)

    moved_count = 0
    skipped_count = 0
    error_count = 0

    if not source_folder.exists():
        logger.error("Source folder does not exist: %s", source_folder)
        print("Error: Source folder does not exist.")
        return moved_count, skipped_count, error_count

    if not source_folder.is_dir():
        logger.error("Source path is not a directory: %s", source_folder)
        print("Error: Selected path is not a folder.")
        return moved_count, skipped_count, error_count

    try:
        with os.scandir(source_folder) as entries:

            for entry in entries:

                if not entry.is_file(follow_symlinks=False):
                    continue

                source_file = Path(entry.path)

                # Identify file category
                category = get_category(source_file)

                # Create category folder path
                category_folder = source_folder / category

                # Generate destination path
                destination = get_unique_destination(
                    category_folder / source_file.name
                )

                if preview:
                    print(
                        f"[PREVIEW] {source_file.name} "
                        f"-> {category}/{destination.name}"
                    )

                    logger.info(
                        "PREVIEW: %s -> %s",
                        source_file,
                        destination
                    )

                    moved_count += 1
                    continue

                try:
                    # Create category folder
                    category_folder.mkdir(
                        parents=True,
                        exist_ok=True
                    )

                    # Move file safely
                    shutil.move(
                        str(source_file),
                        str(destination)
                    )

                    print(
                        f"[MOVED] {source_file.name} "
                        f"-> {category}/{destination.name}"
                    )

                    logger.info(
                        "Moved: %s -> %s",
                        source_file,
                        destination
                    )

                    moved_count += 1

                except PermissionError as error:
                    print(f"[PERMISSION DENIED] {source_file.name}")

                    logger.error(
                        "Permission denied for %s: %s",
                        source_file,
                        error
                    )

                    error_count += 1

                except shutil.Error as error:
                    print(f"[MOVE ERROR] {source_file.name}: {error}")

                    logger.error(
                        "Shutil error for %s: %s",
                        source_file,
                        error
                    )

                    error_count += 1

                except OSError as error:
                    print(f"[OS ERROR] {source_file.name}: {error}")

                    logger.error(
                        "Operating system error for %s: %s",
                        source_file,
                        error
                    )

                    error_count += 1

    except PermissionError as error:
        print("Permission denied while accessing source folder.")

        logger.error(
            "Cannot access source folder: %s",
            error
        )

        error_count += 1

    except OSError as error:
        print(f"Folder scanning error: {error}")

        logger.error(
            "Folder scanning failed: %s",
            error
        )

        error_count += 1

    return moved_count, skipped_count, error_count
