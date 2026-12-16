import logging


def get_logger(name: str) -> logging.Logger:
    # Initialize a logger instance with the specified name
    logger = logging.getLogger(name)
    # Set the logger level to DEBUG to capture all messages from DEBUG and above
    logger.setLevel(logging.DEBUG)

    # Create a console stream handler to output log messages to stdout/stderr
    handler = logging.StreamHandler()
    # Set the handler level to DEBUG to process all messages from DEBUG and above
    handler.setLevel(logging.DEBUG)

    # Configure the log message format: timestamp, logger name, severity level, and message
    formatter = logging.Formatter('%(asctime)s | %(name)s | %(levelname)s | %(message)s')
    handler.setFormatter(formatter)  # Attach the formatter to the stream handler

    # Register the configured handler with the logger
    logger.addHandler(handler)

    # Return the configured logger instance
    return logger