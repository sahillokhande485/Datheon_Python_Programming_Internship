
# ==================================================
# Automated File Organizer and Cleanup Utility
# File: organizer.py
# Description: Main application
# Internship: Datheon Python Programming Internship
# ==================================================

from config import SOURCE_FOLDER
from file_handler import organize_files
from logger import setup_logger


def display_banner():
    """Display application heading."""

    print("\n" + "=" * 55)
    print("       AUTOMATED FILE ORGANIZER")
    print("              DATHEON INTERNSHIP")
    print("=" * 55)


def display_menu():
    """Display application menu."""

    print("\nChoose an option:")
    print("1. Preview file organization")
    print("2. Organize files")
    print("3. Exit")

    return input("\nEnter your choice (1-3): ").strip()


def display_summary(moved, skipped, errors, preview=False):
    """Display final execution summary."""

    print("\n" + "=" * 45)
    print("           EXECUTION SUMMARY")
    print("=" * 45)

    if preview:
        print(f"Files identified : {moved}")
        print("Files moved      : 0 (Preview only)")
    else:
        print(f"Files moved      : {moved}")

    print(f"Files skipped    : {skipped}")
    print(f"Errors           : {errors}")

    print("=" * 45)


def main():
    """Start the file organizer application."""

    logger = setup_logger()

    display_banner()

    print(f"\nSource folder: {SOURCE_FOLDER}")

    logger.info("File Organizer application started")

    while True:

        choice = display_menu()

        if choice == "1":

            print("\nStarting preview mode...")

            moved, skipped, errors = organize_files(
                SOURCE_FOLDER,
                logger,
                preview=True
            )

            display_summary(
                moved,
                skipped,
                errors,
                preview=True
            )

        elif choice == "2":

            confirmation = input(
                "\nAre you sure you want to move files? (yes/no): "
            ).strip().lower()

            if confirmation == "yes":

                print("\nOrganizing files...")

                moved, skipped, errors = organize_files(
                    SOURCE_FOLDER,
                    logger,
                    preview=False
                )

                display_summary(
                    moved,
                    skipped,
                    errors
                )

                logger.info(
                    "Organization completed. Moved=%s, "
                    "Skipped=%s, Errors=%s",
                    moved,
                    skipped,
                    errors
                )

            else:
                print("\nOperation cancelled.")
                logger.info("File organization cancelled")

        elif choice == "3":

            print("\nThank you for using File Organizer!")

            logger.info("Application closed")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
