import json
import os
from datetime import datetime
from .logger import get_logger
from .encryption import EncryptionManager

class PasswordDatabase:
    """Manages password storage and retrieval."""
    
    def __init__(self, db_file="data/passwords.json", encryption_manager=None):
        """
        Initialize password database.
        
        Args:
            db_file (str): Path to the database file
            encryption_manager (EncryptionManager): Encryption manager instance
        """
        self.logger = get_logger()
        self.db_file = db_file
        self.encryption_manager = encryption_manager
        self.passwords = {}
        self.load_database()
        self.logger.debug(f"Password database initialized at {db_file}")
    
    def load_database(self):
        """Load passwords from database file."""
        try:
            if os.path.exists(self.db_file):
                with open(self.db_file, 'r') as f:
                    self.passwords = json.load(f)
                self.logger.debug(f"Loaded {len(self.passwords)} passwords from database")
            else:
                self.passwords = {}
                self.logger.debug("Database file does not exist, starting with empty database")
        except json.JSONDecodeError as e:
            self.logger.error(f"Error decoding database file: {str(e)}")
            self.passwords = {}
            raise ValueError("Database file is corrupted. Starting fresh.")
        except Exception as e:
            self.logger.error(f"Error loading database: {str(e)}")
            raise
    
    def save_database(self):
        """Save passwords to database file."""
        try:
            # Ensure directory exists
            os.makedirs(os.path.dirname(self.db_file) or '.', exist_ok=True)
            
            with open(self.db_file, 'w') as f:
                json.dump(self.passwords, f, indent=2)
            self.logger.debug("Database saved successfully")
        except Exception as e:
            self.logger.error(f"Error saving database: {str(e)}")
            raise
    
    def add_password(self, service, username, password):
        """
        Add a new password entry.
        
        Args:
            service (str): Service/website name
            username (str): Username or email
            password (str): Password to store
        """
        try:
            if not self.encryption_manager:
                raise ValueError("Encryption manager not initialized")
            
            # Check if service already exists
            if service in self.passwords:
                self.logger.warning(f"Service '{service}' already exists, overwriting")
            
            encrypted_pwd = self.encryption_manager.encrypt_password(password)
            
            self.passwords[service] = {
                "username": username,
                "password": encrypted_pwd,
                "created": datetime.now().isoformat(),
                "modified": datetime.now().isoformat()
            }
            
            self.save_database()
            self.logger.info(f"Password added for service: {service}")
        except Exception as e:
            self.logger.error(f"Error adding password: {str(e)}")
            raise
    
    def get_password(self, service):
        """
        Retrieve a password entry.
        
        Args:
            service (str): Service name
        
        Returns:
            dict: Password entry with decrypted password
        """
        try:
            if service not in self.passwords:
                self.logger.warning(f"Service '{service}' not found")
                return None
            
            if not self.encryption_manager:
                raise ValueError("Encryption manager not initialized")
            
            entry = self.passwords[service].copy()
            entry["password"] = self.encryption_manager.decrypt_password(entry["password"])
            
            self.logger.debug(f"Retrieved password for service: {service}")
            return entry
        except Exception as e:
            self.logger.error(f"Error retrieving password for {service}: {str(e)}")
            raise
    
    def list_services(self):
        """
        Get list of all stored services.
        
        Returns:
            list: List of service names
        """
        self.logger.debug(f"Listed {len(self.passwords)} services")
        return list(self.passwords.keys())
    
    def update_password(self, service, new_password):
        """
        Update a password entry.
        
        Args:
            service (str): Service name
            new_password (str): New password
        """
        try:
            if service not in self.passwords:
                self.logger.warning(f"Service '{service}' not found for update")
                return False
            
            if not self.encryption_manager:
                raise ValueError("Encryption manager not initialized")
            
            encrypted_pwd = self.encryption_manager.encrypt_password(new_password)
            
            self.passwords[service]["password"] = encrypted_pwd
            self.passwords[service]["modified"] = datetime.now().isoformat()
            
            self.save_database()
            self.logger.info(f"Password updated for service: {service}")
            return True
        except Exception as e:
            self.logger.error(f"Error updating password for {service}: {str(e)}")
            raise
    
    def delete_password(self, service):
        """
        Delete a password entry.
        
        Args:
            service (str): Service name
        """
        try:
            if service not in self.passwords:
                self.logger.warning(f"Service '{service}' not found for deletion")
                return False
            
            del self.passwords[service]
            self.save_database()
            self.logger.info(f"Password deleted for service: {service}")
            return True
        except Exception as e:
            self.logger.error(f"Error deleting password for {service}: {str(e)}")
            raise
    
    def search_service(self, query):
        """
        Search for services matching query.
        
        Args:
            query (str): Search query
        
        Returns:
            list: List of matching service names
        """
        results = [s for s in self.passwords.keys() if query.lower() in s.lower()]
        self.logger.debug(f"Search for '{query}' returned {len(results)} results")
        return results
    
    def change_master_password(self, new_encryption_manager):
        """
        Change the master password by re-encrypting all passwords.
        
        Args:
            new_encryption_manager (EncryptionManager): New encryption manager with new password
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if not self.encryption_manager:
                raise ValueError("Current encryption manager not initialized")
            
            if not new_encryption_manager:
                raise ValueError("New encryption manager not provided")
            
            # Re-encrypt all passwords with the new master password
            for service in self.passwords:
                try:
                    # Decrypt with old password
                    decrypted_pwd = self.encryption_manager.decrypt_password(
                        self.passwords[service]["password"]
                    )
                    
                    # Encrypt with new password
                    encrypted_pwd = new_encryption_manager.encrypt_password(decrypted_pwd)
                    
                    # Update the stored encrypted password
                    self.passwords[service]["password"] = encrypted_pwd
                    self.passwords[service]["modified"] = datetime.now().isoformat()
                    
                except Exception as e:
                    self.logger.error(f"Error re-encrypting password for {service}: {str(e)}")
                    raise
            
            # Update the encryption manager reference
            self.encryption_manager = new_encryption_manager
            
            # Save the updated database
            self.save_database()
            self.logger.info(f"Master password changed successfully. Re-encrypted {len(self.passwords)} passwords")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error changing master password: {str(e)}")
            raise
