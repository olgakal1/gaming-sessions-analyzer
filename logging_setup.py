import logging
import logging.config
import os


def setup_logging():
    os.makedirs("logs", exist_ok=True)

    logging.config.fileConfig(
        "logconfiguration.conf",
        disable_existing_loggers=False
    )

    return logging.getLogger("gamingAnalyzer")
