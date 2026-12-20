"""Logs structurés en JSON, une ligne par évènement."""

import json
import logging
from datetime import UTC, datetime


class FormatJSON(logging.Formatter):
    def format(self, record):
        donnees = {
            "horodatage": datetime.fromtimestamp(record.created, UTC).isoformat(),
            "niveau": record.levelname,
            "journal": record.name,
            "message": record.getMessage(),
        }
        if record.exc_info:
            donnees["exception"] = self.formatException(record.exc_info)
        return json.dumps(donnees, ensure_ascii=False)
