from logging_setup import setup_logging
import logging

setup_logging()

complete_logger = logging.getLogger("complete")
error_logger = logging.getLogger("error")


if __name__ == "__main__":
    complete_logger.info("This is a complete log message.")
    error_logger.error("This is an error log message.")