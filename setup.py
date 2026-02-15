#!/usr/bin/env python3
"""
Password Manager Setup and Installation Script
Ensures all dependencies are installed and directories are created
"""

import os
import sys
import subprocess

def check_python_version():
    """Check if Python version is 3.8 or higher."""
    if sys.version_info < (3, 8):
        print(f"✗ Python 3.8+ required. You have {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split(' ')[0]}")
    return True

def install_dependencies():
    """Install required Python packages."""
    print("\n[STEP 1] Installing Dependencies")
    print("-" * 60)
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        return False

def create_directories():
    """Create necessary directories."""
    print("\n[STEP 2] Creating Directories")
    print("-" * 60)
    
    directories = ["logs", "data"]
    
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"✓ Created directory: {directory}")
        else:
            print(f"✓ Directory exists: {directory}")
    
    return True

def verify_installation():
    """Verify that all components are installed correctly."""
    print("\n[STEP 3] Verifying Installation")
    print("-" * 60)
    
    try:
        # Check main.py
        if os.path.exists("main.py"):
            print("✓ main.py found")
        else:
            print("✗ main.py not found")
            return False
        
        # Check src package
        if os.path.isdir("src"):
            print("✓ src package found")
            required_files = ["__init__.py", "app.py", "cli.py", "database.py", "encryption.py", "logger.py"]
            for file in required_files:
                if os.path.exists(os.path.join("src", file)):
                    print(f"  ✓ {file}")
                else:
                    print(f"  ✗ {file} not found")
                    return False
        else:
            print("✗ src package not found")
            return False
        
        # Test imports
        print("\n✓ Testing imports...")
        from src.logger import setup_logger
        from src.encryption import EncryptionManager
        from src.database import PasswordDatabase
        from src.app import PasswordManager
        from src.cli import PasswordManagerCLI
        print("✓ All modules imported successfully")
        
        # Verify README
        if os.path.exists("README.md"):
            print("✓ README.md found")
        else:
            print("✗ README.md not found")
            return False
        
        return True
        
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False
    except Exception as e:
        print(f"✗ Verification failed: {e}")
        return False

def main():
    """Run setup process."""
    print("=" * 60)
    print("PASSWORD MANAGER SETUP")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Install dependencies
    if not install_dependencies():
        return False
    
    # Create directories
    if not create_directories():
        return False
    
    # Verify installation
    if not verify_installation():
        return False
    
    print("\n" + "=" * 60)
    print("✓ SETUP COMPLETE!")
    print("=" * 60)
    print("\nTo run the Password Manager:")
    print("  python main.py")
    print("\nFor help, see README.md")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
