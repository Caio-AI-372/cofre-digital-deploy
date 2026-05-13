import re
import logging
from functools import wraps

class SecureLogger:
    def __init__(self, logger_name):
        self.logger = logging.getLogger(logger_name)

    def info(self, message):
        self.logger.info(message)

    def error(self, message):
        self.logger.error(message)

def mask_secret(secret, visible_chars=4):
    if not secret or len(secret) <= visible_chars * 2:
        return "***MASKED***"

    return secret[:visible_chars] + "*" * (len(secret) - visible_chars * 2) + secret[-visible_chars:]
