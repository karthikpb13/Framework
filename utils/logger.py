
import logging
import os


def get_logger(name, log_file):

    os.makedirs("logs", exist_ok=True)

    logger = logging.getLogger(name)

    logger.setLevel(logging.INFO)

    # Prevent duplicate log handlers
    if not logger.handlers:

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
        )

        # File Handler
        file_handler = logging.FileHandler(log_file)

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

        # Console Handler
        console_handler = logging.StreamHandler()

        console_handler.setFormatter(formatter)

        logger.addHandler(console_handler)

    return logger
