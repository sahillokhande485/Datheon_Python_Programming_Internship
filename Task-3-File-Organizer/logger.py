
# ==========================================
# Automated File Organizer
# File: logger.py
# Description: Configure application logging
# ==========================================

import logging
from config import LOG_FOLDER, LOG_FILE


def setup_logger():
    """
    Create the log folder and configure logging.
    """

    # Create logs directory if it does not exist
    LOG_FOLDER.mkdir(parents=True, exist_ok=True)

    # Configure logging
    logging.basicConfig(
        filename=str(LOG_FILE),
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
        encoding="utf-8",
        force=True
    )

    return logging.getLogger("FileOrganizer")

