# Password Manager

A secure, standalone password manager application for Windows OS. All passwords are encrypted using industry-standard encryption algorithms and stored locally on your machine.

## Features

- **Secure Encryption**: Uses Fernet (symmetric encryption) with PBKDF2 key derivation
- **Master Password Protection**: All passwords protected by a master password
- **Change Master Password**: Securely change your master password anytime
- **Local Storage**: All data stored locally on your machine - no cloud sync
- **Comprehensive Logging**: Detailed logs for debugging and monitoring
- **User-Friendly CLI**: Simple command-line interface for easy password management
- **Clipboard Support**: Copy passwords to clipboard with auto-clear after 10 seconds
- **Service Search**: Quickly find stored passwords by searching for service names

## Installation

### Prerequisites

- **Python 3.8 or higher**
- **Windows OS** (tested on Windows 10/11)

### Setup Instructions

1. **Extract the application** to your desired location

2. **Install dependencies**:
   ```
   pip install -r requirements.txt
   ```

   Or install them manually:
   ```
   pip install cryptography>=41.0.0
   pip install pyperclip>=1.8.2
   ```

3. **Run the application**:
   ```
   python main.py
   ```

## Usage

### First Run

On your first run, you'll be prompted to create a master password. Choose a strong password (at least 6 characters) that you'll remember - this is critical for accessing your passwords.

```
================================================
Password Manager - First Time Setup
================================================

No password database found. Let's create one!


Create a strong master password to protect your passwords.
Requirements: At least 6 characters
Create master password:
Confirm master password:
✓ Master password created successfully!
```

### Main Menu Commands

Once logged in, you have access to the following commands:

| Command | Description |
|---------|-------------|
| `add` | Add a new password entry |
| `view` | View password for a specific service |
| `list` | List all stored services |
| `search` | Search for services by name |
| `update` | Update an existing password |
| `delete` | Delete a password entry |
| `copy` | Copy password to clipboard |
| `change` | Change your master password |
| `help` | Show available commands |
| `exit` | Exit the application |

### Example Workflow

```
Enter your choice: add

==================================================
Add New Password
==================================================
Service/Website name: Gmail
Username/Email: myemail@gmail.com
Password: (hidden input)

✓ Password for 'Gmail' added successfully!

Enter your choice: view

Enter service name: Gmail

==================================================
Password Details for 'Gmail'
==================================================
Username: myemail@gmail.com
Password: ●●●●●●●●
Created:  2026-02-13 10:30:45
Modified: 2026-02-13 10:30:45
==================================================

Enter your choice: list

==================================================
Stored Services (1)
==================================================
1. Gmail
==================================================
```

## Project Structure

```
password_manager/
├── main.py                 # Application entry point
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── src/                   # Source code package
│   ├── __init__.py        # Package initialization
│   ├── app.py             # Main application logic
│   ├── cli.py             # Command-line interface
│   ├── database.py        # Password database management
│   ├── encryption.py      # Encryption/decryption utilities
│   └── logger.py          # Logging configuration
├── logs/                  # Application logs (created automatically)
│   └── password_manager_YYYYMMDD_HHMMSS.log
└── data/                  # Data storage (created automatically)
    └── passwords.json     # Encrypted password database
```

## Logging

The application automatically creates a log file in the `logs` folder each time it runs. Log files are named with timestamp: `password_manager_YYYYMMDD_HHMMSS.log`

### Log Levels

- **DEBUG**: Detailed information for debugging
- **INFO**: General information about application flow
- **WARNING**: Warning messages for unexpected situations
- **ERROR**: Error messages when operations fail

### Troubleshooting Tips

1. **Check the logs folder** for detailed error messages
2. **Verify master password** if you can't access stored passwords
3. **Ensure required packages** are installed: `pip install -r requirements.txt`
4. **Check file permissions** on the data and logs folders

## Security Considerations

### What This Application Does

✓ Uses Fernet (symmetric encryption) from the cryptography library  
✓ Derives encryption keys using PBKDF2 with SHA-256  
✓ Stores passwords encrypted in a JSON file  
✓ Never transmits data over the network  
✓ All processing happens locally on your machine  

### Best Practices

1. **Create a strong master password** - This protects all your stored passwords
2. **Never share your master password** - If compromised, all passwords are at risk
3. **Keep your data folder secure** - Don't share or backup this folder in public cloud
4. **Regularly backup** - Keep backups of your encrypted passwords.json file
5. **Close the application** - Always properly exit the application when done

## Requirements

### Python Packages

- **cryptography**: For encryption and decryption functionality
- **pyperclip**: For clipboard operations

All dependencies are listed in `requirements.txt`

## Troubleshooting

### "ModuleNotFoundError: No module named 'cryptography'"

**Solution**: Install missing dependencies
```
pip install -r requirements.txt
```

### "Incorrect master password!" message

**Solution**: Ensure you're entering the correct master password. If you forget it, you won't be able to recover your passwords, so keep it safe!

### "Could not copy to clipboard" error

**Solution**: Ensure pyperclip is installed and working:
```
pip install --upgrade pyperclip
```

### "Database file is corrupted" error

**Solution**: The passwords.json file may be corrupted. Check the logs folder for details. If it persists, you can rename the corrupted file and start fresh.

## Performance

- **Add/Update/Delete**: Instant
- **View/Retrieve**: < 100ms
- **Search**: < 50ms
- **Encryption/Decryption**: < 500ms per password

## Limitations

- Single-threaded CLI interface
- No cloud sync (intentional for security)
- No auto-backup functionality
- No password strength meter

## Future Enhancements

- [ ] Password strength meter
- [x] Master password change functionality (v1.1.0)
- [ ] Export/Import encrypted backups
- [ ] Password generation utility
- [ ] Multi-user support
- [ ] GUI interface (WxPython or PyQt)
- [ ] Automatic timeout/lock feature
- [ ] Password expiration notifications

## Support

For issues or questions:

1. Check the logs folder (`logs/`) for detailed error information
2. Review the troubleshooting section above
3. Ensure all dependencies are properly installed

## License

This application is provided as-is for personal use.

## Changelog

### Version 1.1.0 (2026-02-13)

- **New Feature**: Change master password functionality
- All passwords are automatically re-encrypted when master password is changed
- Master password change requires verification of current password
- Enhanced security with master password rotation capability
- Updated documentation with new feature

### Version 1.0.0 (2026-02-13)

- Initial release
- Master password protection
- Secure encryption with Fernet
- Add, view, update, delete passwords
- Search functionality
- Clipboard support
- Comprehensive logging

## Security Note

This application stores passwords locally in an encrypted format. While encryption provides strong protection, it is not impervious to attack. For maximum security:

- Keep your master password secure and remember it
- Don't store your password database on shared cloud services
- Regularly backup your encrypted passwords
- Keep your system and Python updated

Remember: Your master password is the only key to your stored passwords. If you lose it, your passwords will be gone forever.
