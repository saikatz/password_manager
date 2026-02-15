# Quick Start Guide

Welcome to the **Password Manager** - A secure, standalone application for managing your passwords on Windows.

## ⚡ 5-Minute Quick Start

### Step 1: Install Dependencies (First Time Only)

```bash
pip install -r requirements.txt
```

Or run the setup script:

```bash
python setup.py
```

### Step 2: Run the Application

```bash
python main.py
```

### Step 3: Create Your Master Password

On first run, you'll be prompted to create a master password:
- Choose a strong password (at least 6 characters)
- Remember this password - it's your only access to your stored passwords
- Confirm it by typing it again

### Step 4: Start Using!

You're now in the main menu. Try these commands:

```
add      → Add a new password
list     → See all your passwords
view     → View a specific password
search   → Find a password
update   → Change a password
delete   → Remove a password
copy     → Copy password to clipboard
change   → Change your master password
exit     → Exit the application
```

---

## 📋 Command Examples

### Add a Password
```
Enter your choice: add

Service/Website name: Gmail
Username/Email: myemail@gmail.com
Password: ••••••••••••••••••

✓ Password for 'Gmail' added successfully!
```

### View a Password
```
Enter your choice: view

Enter service name: Gmail

==================================================
Password Details for 'Gmail'
==================================================
Username: myemail@gmail.com
Password: myemail@123
Created:  2026-02-13 10:30:45
Modified: 2026-02-13 10:30:45
==================================================
```

### List All Passwords
```
Enter your choice: list

==================================================
Stored Services (5)
==================================================
1. Gmail
2. Amazon
3. GitHub
4. Facebook
5. Twitter
==================================================
```

### Search for a Password
```
Enter your choice: search

Enter search query: mail

==================================================
Search Results for 'mail' (2)
==================================================
1. Gmail
2. Yahoo Mail
==================================================
```

### Change Your Master Password
```
Enter your choice: change

==================================================
Change Master Password
==================================================

Verifying current master password...
Enter current master password: ••••••••••••••••••
✓ Current password verified

Enter your new master password.
Requirements: At least 6 characters
Create new master password: ••••••••••••••••••
Confirm master password: ••••••••••••••••••

⏳ Re-encrypting all passwords...
✓ Master password changed successfully!
✓ All 3 passwords re-encrypted with new master password
```

**Important**: All your passwords are automatically re-encrypted with the new master password. This process is instant and secure.

---

## 🔐 Security Features

✓ **Military-grade encryption** - Uses Fernet (symmetric encryption)  
✓ **Master password protection** - All passwords protected by your master password  
✓ **Change master password** - Securely update your master password anytime  
✓ **Local storage only** - No cloud, no syncing, no risk of online breaches  
✓ **Automatic logging** - All operations logged for transparency and debugging  
✓ **Clipboard auto-clear** - Passwords cleared from clipboard after 10 seconds  

---

## 📂 Folder Structure

```
password_manager/
├── main.py              # Run this to start the application
├── setup.py             # Run once to verify installation
├── requirements.txt     # Python dependencies
├── README.md            # Full documentation
├── TESTING.md           # Testing guide
├── START_GUIDE.md       # This file
├── src/                 # Source code
│   ├── app.py           # Main application logic
│   ├── cli.py           # Command-line interface
│   ├── database.py      # Password storage
│   ├── encryption.py    # Encryption/decryption
│   └── logger.py        # Logging system
├── logs/                # Application logs (auto-created)
└── data/                # Password database (auto-created)
```

---

## 🧪 Testing

The application includes comprehensive tests:

```bash
# Run unit tests (tests individual components)
python unit_test.py

# Run integration tests (tests complete workflow)
python integration_test.py
```

**Expected Result**: All tests pass ✓

---

## 🔍 Debugging

If something goes wrong:

1. **Check the logs folder**: `logs/password_manager_*.log`
2. **Look for ERROR or WARNING messages**
3. **Check the applications exit code**
4. **Run the tests**: `python unit_test.py`

---

## ⚠️ Important Notes

1. **Master Password**: Your master password is the ONLY key to your passwords
   - If you lose it, you cannot recover your passwords
   - Write it down somewhere safe, or use a password manager to store it (yes, meta!)

2. **Backups**: Regularly backup your `data/passwords.json` file
   - Store backups in a secure location
   - This is your encrypted password database

3. **Security**: Following best practices:
   - Don't share your `data/` folder
   - Keep your master password confidential
   - Update Python and dependencies regularly

4. **Single User**: This is a single-user, single-machine application
   - Not designed for multi-user or cloud scenarios
   - Designed for personal use only

---

## 🚀 Common Tasks

### How to change my master password?
Not supported in version 1.0. You would need to:
1. Export all passwords manually
2. Delete `data/passwords.json`
3. Run the app again and create a new master password
4. Re-add all your passwords

### How do I backup my passwords?
```bash
# Copy the encrypted database
cp data/passwords.json data/passwords.json.backup
```

### How do I reset everything?
```bash
# Delete the database and logs
rm data/passwords.json
rm logs/*.log

# Run the app again to start fresh
python main.py
```

### What if I forget my master password?
Unfortunately, you'll need to:
1. Start fresh with a new database
2. This is by design - no backdoor access even for me!

---

## 📞 Troubleshooting

| Problem | Solution |
|---------|----------|
| "module not found" | Run: `pip install -r requirements.txt` |
| "Incorrect password" | Make sure you're using the same password |
| "Database corrupted" | Check logs and consider starting fresh |
| "Clipboard error" | Ensure `pyperclip` is installed |
| "Can't create logs" | Check folder permissions |

---

## 📈 Next Steps

1. ✓ Run `python setup.py` - Verify installation
2. ✓ Run `python unit_test.py` - Test the application
3. ✓ Run `python main.py` - Start using it!
4. ✓ Check `README.md` - Learn more features
5. ✓ Check `TESTING.md` - Advanced testing guide

---

## 💡 Tips & Tricks

- Use `search` to quickly find a password
- Use `copy` to copy password to clipboard (auto-clears after 10 seconds)
- Your passwords are encrypted even in the database file - feel safe!
- Check `logs/` folder if something seems off

---

## Version
**Password Manager v1.0.0** - Released February 13, 2026

---

## What's Next?

🎯 Start using the application:

```bash
python main.py
```

🎓 Learn more features:
- See `README.md` for detailed documentation
- See `TESTING.md` for testing guide
- Run `python setup.py` to verify installation

🔗 Questions? Check the documentation:
- README.md - Full documentation
- TESTING.md - Testing and debugging guide
- Look in `logs/` folder for error messages

---

**Happy password managing! 🔐**
