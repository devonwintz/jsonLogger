import os
import json
import logging
import logging.config
from datetime import datetime

class JSONFormatter(logging.Formatter):
    def __init__(self, schema=None):
        self.schema = schema or {}

        # All standard LogRecord attributes to ignore
        self.standard_attrs = set(
            logging.LogRecord("", 0, "", 0, "", (), None).__dict__.keys()
        )

    def format(self, record: logging.LogRecord):
        log_record = {}

        for output_key, record_attr in self.schema.items():
            if record_attr in ["timestamp", "eventTime"]:
                log_record[output_key] = datetime.fromtimestamp(record.created).strftime("%Y-%m-%d %H:%M:%S")
            elif hasattr(record, record_attr):
                log_record[output_key] = getattr(record, record_attr)
            elif record_attr == "message":
                log_record[output_key] =  record.getMessage()

        # Include exception info if present
        if record.exc_info:
            log_record["exception"] = self.formatException(record.exc_info)

        for key, value in record.__dict__.items():
            if key not in self.standard_attrs:
                log_record[key] = value

        return json.dumps(log_record)


def setup_logging(config_path="config.json"):
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Logging config file not found: {config_path}")

    with open(config_path, "r") as f:
        config = json.load(f)

    # Ensure log directories exist
    for handler in config.get("handlers", {}).values():
        filename = handler.get("filename")
        if filename:
            os.makedirs(os.path.dirname(filename), exist_ok=True)

    logging.config.dictConfig(config)

