from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import os
import base64
from .logger import get_logger

class EncryptionManager:
    """Manages encryption and decryption of passwords."""
    
    def __init__(self, master_password):
        """
        Initialize encryption manager with master password.
        
        Args:
            master_password (str): The master password for encryption
        """
        self.logger = get_logger()
        self.master_password = master_password
        self.cipher = self._derive_cipher(master_password)
        self.logger.debug("Encryption manager initialized")
    
    def _derive_cipher(self, master_password):
        """
        Derive encryption cipher from master password.
        
        Args:
            master_password (str): The master password
        
        Returns:
            Fernet: Encryption cipher object
        """
        try:
            # Create a deterministic salt (derived from password itself)
            salt = b'password_manager_salt_v1'
            
            # Derive key from password using PBKDF2
            kdf = PBKDF2HMAC(
                algorithm=hashes.SHA256(),
                length=32,
                salt=salt,
                iterations=100000,
                backend=default_backend()
            )
            key = base64.urlsafe_b64encode(
                kdf.derive(master_password.encode())
            )
            
            return Fernet(key)
        except Exception as e:
            self.logger.error(f"Error deriving cipher: {str(e)}")
            raise
    
    def encrypt_password(self, plain_password):
        """
        Encrypt a password.
        
        Args:
            plain_password (str): The password to encrypt
        
        Returns:
            str: The encrypted password (base64 encoded)
        """
        try:
            encrypted = self.cipher.encrypt(plain_password.encode())
            return encrypted.decode()
        except Exception as e:
            self.logger.error(f"Error encrypting password: {str(e)}")
            raise
    
    def decrypt_password(self, encrypted_password):
        """
        Decrypt a password.
        
        Args:
            encrypted_password (str): The encrypted password
        
        Returns:
            str: The decrypted password
        """
        try:
            decrypted = self.cipher.decrypt(encrypted_password.encode())
            return decrypted.decode()
        except InvalidToken:
            self.logger.error("Invalid token: Password decryption failed. Wrong master password?")
            raise ValueError("Could not decrypt password. Master password may be incorrect.")
        except Exception as e:
            self.logger.error(f"Error decrypting password: {str(e)}")
            raise
