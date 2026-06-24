import logging
import os


def get_logger():

    log_folder = "logs"

    if not os.path.exists(log_folder):
        os.makedirs(log_folder)

    logger = logging.getLogger("AutomationExercise")

    logger.setLevel(logging.INFO)

    if not logger.handlers:

        file_handler = logging.FileHandler(
            "logs/test_execution.log"
        )

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger