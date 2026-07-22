import logging


def get_logger():
    # Configure the application Logger
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # Writes log to a file
    handler = logging.FileHandler("logs/trading_bot.log")

    # Define the log message Format
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s")
    handler.setFormatter(formatter)

    # Attach the Logger to the handler
    if not logger.handlers:
        logger.addHandler(handler)
    return logger
