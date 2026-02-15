#!/usr/bin/env python3
"""
Password Manager - Main Entry Point

A secure standalone password manager for Windows OS.
All passwords are encrypted using industry-standard encryption.

Usage:
    python main.py
"""

import os
import sys

# Add the current directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.app import PasswordManager

def main():
    """Main entry point for Password Manager."""
    try:
        # Initialize and run the application
        app = PasswordManager(log_dir="logs", data_dir="data")
        success = app.run()
        
        # Log final status
        app.log_debug_info()
        
        return 0 if success else 1
        
    except Exception as e:
        print(f"\nFatal Error: {str(e)}")
        print("Check the logs folder for more details.")
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
