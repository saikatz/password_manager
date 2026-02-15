import os
import pyperclip
from typing import Optional

class PasswordManagerCLI:
    """Command Line Interface for Password Manager."""
    
    def __init__(self, database, logger, app=None):
        """
        Initialize CLI.
        
        Args:
            database (PasswordDatabase): Database instance
            logger: Logger instance
            app: PasswordManager app instance (for change password feature)
        """
        self.database = database
        self.logger = logger
        self.app = app
        self.running = True
    
    def run(self):
        """Run the CLI main loop."""
        try:
            self.show_welcome()
            
            while self.running:
                try:
                    self.show_menu()
                    choice = input("\nEnter your choice: ").strip().lower()
                    self.handle_choice(choice)
                except KeyboardInterrupt:
                    print("\n")
                    break
                except Exception as e:
                    self.logger.error(f"CLI Error: {str(e)}")
                    print(f"✗ Error: {str(e)}")
            
            return True
        except Exception as e:
            self.logger.error(f"Fatal CLI error: {str(e)}")
            print(f"\n✗ Fatal error: {str(e)}")
            return False
    
    def show_welcome(self):
        """Display welcome message."""
        print("\n" + "=" * 50)
        print("Welcome to Password Manager!")
        print("=" * 50)
        print("Your passwords are encrypted and securely stored.")
        print("Type 'help' to see all commands.")
    
    def show_menu(self):
        """Display main menu."""
        print("\n" + "-" * 50)
        print("Main Menu:")
        print("  add      - Add a new password")
        print("  view     - View password for a service")
        print("  list     - List all services")
        print("  search   - Search for a service")
        print("  update   - Update a password")
        print("  delete   - Delete a password")
        print("  copy     - Copy password to clipboard")
        print("  change   - Change master password")
        print("  help     - Show this help message")
        print("  exit     - Exit Password Manager")
        print("-" * 50)
    
    def handle_choice(self, choice):
        """Handle user menu choice."""
        if choice == 'add':
            self.add_password()
        elif choice == 'view':
            self.view_password()
        elif choice == 'list':
            self.list_services()
        elif choice == 'search':
            self.search_service()
        elif choice == 'update':
            self.update_password()
        elif choice == 'delete':
            self.delete_password()
        elif choice == 'copy':
            self.copy_to_clipboard()
        elif choice == 'change':
            self.change_master_password()
        elif choice == 'help':
            self.show_menu()
        elif choice == 'exit':
            self.running = False
            print("\n✓ Goodbye!")
            self.logger.info("User exited application")
        else:
            print("✗ Invalid command. Type 'help' for available commands.")
    
    def add_password(self):
        """Add a new password."""
        try:
            print("\n" + "=" * 50)
            print("Add New Password")
            print("=" * 50)
            
            service = input("Service/Website name: ").strip()
            if not service:
                print("✗ Service name cannot be empty!")
                self.logger.warning("Empty service name provided")
                return
            
            # Check if service already exists
            if service in self.database.list_services():
                confirm = input(f"Service '{service}' already exists. Overwrite? (yes/no): ").strip().lower()
                if confirm != 'yes':
                    print("✗ Cancelled")
                    return
            
            username = input("Username/Email: ").strip()
            if not username:
                print("✗ Username cannot be empty!")
                self.logger.warning("Empty username provided")
                return
            
            password = self._get_password_input("Password: ")
            if not password:
                print("✗ Password cannot be empty!")
                self.logger.warning("Empty password provided")
                return
            
            self.database.add_password(service, username, password)
            print(f"\n✓ Password for '{service}' added successfully!")
            self.logger.info(f"Password added for service: {service}")
            
        except Exception as e:
            self.logger.error(f"Error adding password: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def view_password(self):
        """View a password."""
        try:
            service = input("\nEnter service name: ").strip()
            if not service:
                print("✗ Service name cannot be empty!")
                return
            
            entry = self.database.get_password(service)
            
            if entry:
                print("\n" + "=" * 50)
                print(f"Password Details for '{service}'")
                print("=" * 50)
                print(f"Username: {entry['username']}")
                print(f"Password: {entry['password']}")
                print(f"Created:  {entry['created'][:19]}")
                print(f"Modified: {entry['modified'][:19]}")
                print("=" * 50)
                self.logger.info(f"Password viewed for service: {service}")
            else:
                print(f"✗ Service '{service}' not found!")
                
        except ValueError as e:
            self.logger.error(f"Decryption error: {str(e)}")
            print(f"✗ {str(e)}")
        except Exception as e:
            self.logger.error(f"Error viewing password: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def list_services(self):
        """List all stored services."""
        try:
            services = self.database.list_services()
            
            if not services:
                print("\n✓ No passwords stored yet!")
                return
            
            print("\n" + "=" * 50)
            print(f"Stored Services ({len(services)})")
            print("=" * 50)
            for i, service in enumerate(services, 1):
                print(f"{i}. {service}")
            print("=" * 50)
            self.logger.info(f"Listed {len(services)} services")
            
        except Exception as e:
            self.logger.error(f"Error listing services: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def search_service(self):
        """Search for a service."""
        try:
            query = input("\nEnter search query: ").strip()
            if not query:
                print("✗ Search query cannot be empty!")
                return
            
            results = self.database.search_service(query)
            
            if results:
                print("\n" + "=" * 50)
                print(f"Search Results for '{query}' ({len(results)})")
                print("=" * 50)
                for i, service in enumerate(results, 1):
                    print(f"{i}. {service}")
                print("=" * 50)
                self.logger.info(f"Search completed for query: {query}")
            else:
                print(f"✗ No services found matching '{query}'!")
                
        except Exception as e:
            self.logger.error(f"Error searching: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def update_password(self):
        """Update an existing password."""
        try:
            service = input("\nEnter service name: ").strip()
            if not service:
                print("✗ Service name cannot be empty!")
                return
            
            if service not in self.database.list_services():
                print(f"✗ Service '{service}' not found!")
                return
            
            new_password = self._get_password_input("New password: ")
            if not new_password:
                print("✗ Password cannot be empty!")
                return
            
            self.database.update_password(service, new_password)
            print(f"\n✓ Password for '{service}' updated successfully!")
            self.logger.info(f"Password updated for service: {service}")
            
        except Exception as e:
            self.logger.error(f"Error updating password: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def delete_password(self):
        """Delete a password."""
        try:
            service = input("\nEnter service name: ").strip()
            if not service:
                print("✗ Service name cannot be empty!")
                return
            
            if service not in self.database.list_services():
                print(f"✗ Service '{service}' not found!")
                return
            
            confirm = input(f"Are you sure you want to delete password for '{service}'? (yes/no): ").strip().lower()
            
            if confirm == 'yes':
                self.database.delete_password(service)
                print(f"\n✓ Password for '{service}' deleted successfully!")
                self.logger.info(f"Password deleted for service: {service}")
            else:
                print("✗ Deletion cancelled")
                
        except Exception as e:
            self.logger.error(f"Error deleting password: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def copy_to_clipboard(self):
        """Copy a password to clipboard."""
        try:
            service = input("\nEnter service name: ").strip()
            if not service:
                print("✗ Service name cannot be empty!")
                return
            
            entry = self.database.get_password(service)
            
            if entry:
                try:
                    pyperclip.copy(entry['password'])
                    print(f"\n✓ Password for '{service}' copied to clipboard!")
                    print("(It will be cleared in 10 seconds for security)")
                    self.logger.info(f"Password copied to clipboard for service: {service}")
                    
                    # Clear clipboard after 10 seconds
                    import time
                    time.sleep(10)
                    pyperclip.copy("")
                    
                except Exception as e:
                    self.logger.error(f"Clipboard error: {str(e)}")
                    print("✗ Could not copy to clipboard. Please ensure pyperclip is installed.")
            else:
                print(f"✗ Service '{service}' not found!")
                
        except ValueError as e:
            self.logger.error(f"Decryption error: {str(e)}")
            print(f"✗ {str(e)}")
        except Exception as e:
            self.logger.error(f"Error copying password: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def change_master_password(self):
        """Change the master password."""
        try:
            if not self.app:
                print("✗ Cannot change password: Application not properly initialized")
                self.logger.error("App instance not available for password change")
                return
            
            if self.app.change_master_password():
                self.logger.info("Master password changed successfully via CLI")
            else:
                self.logger.warning("Master password change failed")
                
        except Exception as e:
            self.logger.error(f"Error in change_master_password CLI: {str(e)}")
            print(f"✗ Error: {str(e)}")
    
    def _get_password_input(self, prompt):
        """Get password input (hidden)."""
        import getpass
        return getpass.getpass(prompt)
