import os
import sys
from .logger import setup_logger, get_logger
from .encryption import EncryptionManager
from .database import PasswordDatabase
from .cli import PasswordManagerCLI

class PasswordManager:
    """Main Password Manager application."""
    
    def __init__(self, log_dir="logs", data_dir="data"):
        """
        Initialize Password Manager.
        
        Args:
            log_dir (str): Directory for log files
            data_dir (str): Directory for data files
        """
        # Setup logging first
        self.logger = setup_logger(log_dir)
        self.logger.info("=" * 50)
        self.logger.info("Password Manager Application Started")
        self.logger.info("=" * 50)
        
        self.data_dir = data_dir
        self.db_file = os.path.join(data_dir, "passwords.json")
        
        self.encryption_manager = None
        self.database = None
        self.cli = None
        
        self.logger.info("Password Manager initialized")
    
    def initialize_app(self):
        """Initialize the application with master password."""
        try:
            self.logger.debug("Initializing application")
            
            # Check if database exists
            db_exists = os.path.exists(self.db_file)
            
            if db_exists:
                # Verify master password
                print("\n" + "=" * 50)
                print("Password Manager - Login")
                print("=" * 50)
                master_password = self._get_master_password("Enter master password: ", confirm=False)
            else:
                # Create new database
                print("\n" + "=" * 50)
                print("Password Manager - First Time Setup")
                print("=" * 50)
                print("\nNo password database found. Let's create one!")
                master_password = self._create_master_password()
            
            # Initialize encryption and database
            self.encryption_manager = EncryptionManager(master_password)
            self.database = PasswordDatabase(self.db_file, self.encryption_manager)
            
            # Test decryption to verify master password
            if db_exists and self.database.list_services():
                try:
                    # Try to decrypt first entry to verify password
                    first_service = self.database.list_services()[0]
                    self.database.get_password(first_service)
                    print("\n✓ Master password verified successfully!")
                    self.logger.info("Master password verified successfully")
                except ValueError:
                    self.logger.error("Master password verification failed")
                    print("\n✗ Incorrect master password!")
                    return False
            
            self.cli = PasswordManagerCLI(self.database, self.logger, self)
            self.logger.info("Application initialized successfully")
            return True
            
        except Exception as e:
            self.logger.error(f"Error initializing application: {str(e)}")
            print(f"\n✗ Error initializing application: {str(e)}")
            return False
    
    def _get_master_password(self, prompt, confirm=True):
        """
        Get master password from user.
        
        Args:
            prompt (str): Prompt to display
            confirm (bool): Whether to confirm password
        
        Returns:
            str: Master password
        """
        import getpass
        
        while True:
            password = getpass.getpass(prompt)
            
            if not password:
                print("✗ Password cannot be empty!")
                self.logger.warning("Empty password attempted")
                continue
            
            if len(password) < 6:
                print("✗ Password must be at least 6 characters!")
                self.logger.warning("Password too short")
                continue
            
            if confirm:
                confirm_password = getpass.getpass("Confirm master password: ")
                if password != confirm_password:
                    print("✗ Passwords do not match!")
                    self.logger.warning("Password confirmation mismatch")
                    continue
            
            return password
    
    def _create_master_password(self):
        """Create a new master password."""
        print("\nCreate a strong master password to protect your passwords.")
        print("Requirements: At least 6 characters")
        
        while True:
            password = self._get_master_password("Create master password: ", confirm=True)
            print("✓ Master password created successfully!")
            self.logger.info("Master password created")
            return password
    
    def change_master_password(self):
        """
        Change the master password.
        
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if not self.encryption_manager or not self.database:
                raise ValueError("Application not initialized")
            
            print("\n" + "=" * 50)
            print("Change Master Password")
            print("=" * 50)
            
            # Verify current password
            print("\nVerifying current master password...")
            current_password = self._get_master_password("Enter current master password: ", confirm=False)
            
            # Verify by trying to decrypt a password
            try:
                services = self.database.list_services()
                if services:
                    self.database.get_password(services[0])
            except ValueError:
                self.logger.error("Current master password verification failed")
                print("\n✗ Incorrect current master password!")
                return False
            
            print("✓ Current password verified")
            
            # Get new password
            print("\nEnter your new master password.")
            print("Requirements: At least 6 characters")
            new_password = self._get_master_password("Create new master password: ", confirm=True)
            
            # Create new encryption manager
            new_encryption_manager = EncryptionManager(new_password)
            
            # Change master password and re-encrypt all passwords
            print("\n⏳ Re-encrypting all passwords...")
            self.database.change_master_password(new_encryption_manager)
            
            # Update the encryption manager reference
            self.encryption_manager = new_encryption_manager
            
            print("✓ Master password changed successfully!")
            print(f"✓ All {len(self.database.list_services())} passwords re-encrypted with new master password")
            self.logger.info("Master password changed successfully")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Error changing master password: {str(e)}")
            print(f"\n✗ Error: {str(e)}")
            return False
    
    def run(self):
        """Run the application main loop."""
        try:
            if not self.initialize_app():
                self.logger.error("Failed to initialize application")
                return False
            
            self.logger.info("Starting main application loop")
            return self.cli.run()
            
        except KeyboardInterrupt:
            print("\n\n✓ Password Manager closed. Goodbye!")
            self.logger.info("Application closed by user (Ctrl+C)")
            return True
        except Exception as e:
            self.logger.error(f"Unexpected error in main loop: {str(e)}")
            print(f"\n✗ An error occurred: {str(e)}")
            return False
    
    def log_debug_info(self):
        """Log debug information."""
        self.logger.debug("=" * 50)
        self.logger.debug("Debug Information")
        self.logger.debug(f"Data directory: {self.data_dir}")
        self.logger.debug(f"Database file: {self.db_file}")
        if self.database:
            self.logger.debug(f"Stored services: {len(self.database.list_services())}")
        self.logger.debug("=" * 50)
