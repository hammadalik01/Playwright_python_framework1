
import logging
import os


# Create logs directory
LOG_DIR = os.path.abspath(
    os.path.join(
        os.path.dirname(__file__),
        "..",
        "logs"
    )
)

os.makedirs(LOG_DIR, exist_ok=True)


# Log file path
LOG_FILE = os.path.join(
    LOG_DIR,
    "automation.log"
)


# Logger configuration
def get_logger():

    logger = logging.getLogger("PlaywrightFramework")

    logger.setLevel(logging.INFO)

    # Avoid adding handlers multiple times
    if not logger.handlers:

        # File handler
        file_handler = logging.FileHandler(
            LOG_FILE,
            mode="w",
            encoding="utf-8"
        )

        # Log format
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        file_handler.setFormatter(formatter)

        logger.addHandler(file_handler)

    return logger


logger = get_logger()
