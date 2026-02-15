"""Password Manager Package."""

from .logger import setup_logger, get_logger
from .encryption import EncryptionManager
from .database import PasswordDatabase
from .app import PasswordManager
from .cli import PasswordManagerCLI

__version__ = "1.1.0"
__all__ = [
    "setup_logger",
    "get_logger",
    "EncryptionManager",
    "PasswordDatabase",
    "PasswordManager",
    "PasswordManagerCLI"
]
