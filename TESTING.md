# Testing Guide for Password Manager

This document provides instructions for testing the Password Manager application.

## Quick Start

### 1. Run Unit Tests (Automated)

The application includes comprehensive unit tests that verify all core functionality:

```bash
python unit_test.py
```

This will test:
- ✓ Logger setup and file creation
- ✓ Encryption and decryption
- ✓ Database creation and retrieval
- ✓ Multiple password management
- ✓ Password updates
- ✓ Search functionality
- ✓ Security (wrong password rejection)
- ✓ Password deletion
- ✓ Data persistence

**Expected Result**: 9/9 tests passed ✓

### 2. Run Setup Verification

Verify that all dependencies and files are properly installed:

```bash
python setup.py
```

This will check:
- Python version (3.8+)
- All required packages
- Project structure
- All modules can be imported

## Manual Testing

### Test 1: First Run - Master Password Creation

1. Run the application:
   ```bash
   python main.py
   ```

2. You should see:
   ```
   ==================================================
   Password Manager - First Time Setup
   ==================================================
   ```

3. Create a master password:
   - Enter a password (minimum 6 characters)
   - Confirm the password
   - You should see: "✓ Master password created successfully!"

4. You'll then be at the Main Menu

5. Test the exit command:
   ```
   exit
   ```

**Expected Result**: Application exits cleanly with log file created in `logs/` folder

---

### Test 2: Add Password Entry

1. Run the application:
   ```bash
   python main.py
   ```

2. Enter your master password (from Test 1)

3. At the menu, enter:
   ```
   add
   ```

4. Enter the following information:
   ```
   Service/Website name: Gmail
   Username/Email: myemail@gmail.com
   Password: MyGmailPassword123
   ```

5. You should see: "✓ Password for 'Gmail' added successfully!"

**Expected Result**: Password is encrypted and stored

---

### Test 3: List All Services

1. At the menu, enter:
   ```
   list
   ```

2. You should see all stored services:
   ```
   ==================================================
   Stored Services (1)
   ==================================================
   1. Gmail
   ==================================================
   ```

**Expected Result**: All services are displayed

---

### Test 4: View Password

1. At the menu, enter:
   ```
   view
   ```

2. When prompted, enter:
   ```
   Gmail
   ```

3. You should see:
   ```
   ==================================================
   Password Details for 'Gmail'
   ==================================================
   Username: myemail@gmail.com
   Password: MyGmailPassword123
   Created:  2026-02-13 10:30:45
   Modified: 2026-02-13 10:30:45
   ==================================================
   ```

**Expected Result**: Password is correctly decrypted and displayed

---

### Test 5: Search Service

1. At the menu, enter:
   ```
   search
   ```

2. When prompted, enter:
   ```
   mail
   ```

3. You should see:
   ```
   ==================================================
   Search Results for 'mail' (1)
   ==================================================
   1. Gmail
   ==================================================
   ```

**Expected Result**: Search finds matching services with partial matches (case-insensitive)

---

### Test 6: Update Password

1. At the menu, enter:
   ```
   update
   ```

2. When prompted, enter:
   ```
   Gmail
   ```

3. Enter the new password:
   ```
   NewGmailPassword456
   ```

4. You should see: "✓ Password for 'Gmail' updated successfully!"

5. Verify by viewing the password again - it should show the new password

**Expected Result**: Password is updated and persisted

---

### Test 7: Copy to Clipboard

1. At the menu, enter:
   ```
   copy
   ```

2. When prompted, enter:
   ```
   Gmail
   ```

3. You should see: "✓ Password for 'Gmail' copied to clipboard!"

4. The password will automatically clear from clipboard after 10 seconds

5. You can paste it with Ctrl+V (e.g., into Notepad)

**Expected Result**: Password is copied to clipboard and accessible for 10 seconds

---

### Test 8: Delete Password

1. At the menu, enter:
   ```
   delete
   ```

2. When prompted, enter:
   ```
   Gmail
   ```

3. Confirm deletion:
   ```
   yes
   ```

4. You should see: "✓ Password for 'Gmail' deleted successfully!"

5. List services to verify it's gone

**Expected Result**: Password is deleted and no longer appears in the list

---

### Test 9: Wrong Master Password

1. Run the application:
   ```bash
   python main.py
   ```

2. The database still exists in `data/passwords.json`

3. Try entering a WRONG master password

4. You should see: "✗ Incorrect master password!"

**Expected Result**: Application rejects incorrect master password and doesn't allow access

---

### Test 10: Application Crash Recovery

1. Run and use the application normally

2. Check the logs folder:
   ```
   logs/password_manager_YYYYMMDD_HHMMSS.log
   ```

3. Open the log file to verify:
   - All operations are logged
   - Timestamps are present
   - No error messages appear for normal operations

**Expected Result**: Comprehensive logs exist for debugging

---

## Debugging Guide

### Where to check for errors?

**1. Log Files**
```
logs/password_manager_*.log
```

Each run creates a new log file with detailed information. Check here first if something goes wrong.

**2. Log Levels**
- **ERROR**: Something went wrong
- **WARNING**: Unexpected but recoverable situation
- **INFO**: Normal operation flow
- **DEBUG**: Detailed diagnostic information

### Common Issues and Solutions

#### Issue: "ModuleNotFoundError: No module named 'cryptography'"

**Solution:**
```bash
pip install -r requirements.txt
```

#### Issue: "Could not copy to clipboard"

**Solution:**
1. Ensure pyperclip is installed: `pip install --upgrade pyperclip`
2. Try using a text editor like Notepad to paste
3. Check the log file for more details

#### Issue: "Incorrect master password" on second run

**Solution:**
1. Make sure you're entering the exact same password (case-sensitive)
2. Check the log file for clues
3. Delete `data/passwords.json` if you want to start fresh

#### Issue: Database file is corrupted

**Solution:**
1. Check the log file for the exact error
2. If possible, restore from backup
3. Worst case: Delete `data/passwords.json` and start fresh (all passwords will be lost)

---

## Performance Testing

The password manager should respond instantly to all operations:

- **Add password**: < 500ms
- **View password**: < 100ms  
- **Search**: < 50ms
- **Update password**: < 500ms
- **Delete password**: < 100ms
- **List services**: < 50ms

If operations are significantly slower, check:
- Disk I/O issues
- Encryption performance issues (see logs)
- System resource availability

---

## Security Testing

### Test: Encryption works

1. Open `data/passwords.json` in a text editor
2. You should NOT see your passwords in plain text
3. All passwords should be encrypted like: `gAAAAABpj9Dq5DnZ9KV223OEKepG7IxKdLPEaLdH4gp7...`

### Test: Master password controls access

1. Add a password with master password "Password123"
2. Try accessing with master password "WrongPassword"
3. You should get an error
4. The password database should remain encrypted

### Test: No plaintext passwords

1. Never see your actual passwords in any log files
2. Log files may show "Password added for service: Gmail" but never the actual password
3. Check: `grep "MyPassword" logs/*.log` should return nothing

---

## Automated Test Suite

For advanced testing, run the comprehensive test suite:

```bash
python unit_test.py
```

This tests:
- All core functionality
- Security features  
- Error handling
- Data persistence
- Encryption/decryption

**Output**: Detailed test results with pass/fail for each component

---

## Reporting Issues

If you find bugs:

1. **Check the log file** first (`logs/` folder)
2. **Note the error message** and timestamp
3. **Describe the steps** that led to the error
4. **Include log file contents** when reporting

---

## Notes

- The application is single-threaded and synchronous (CLI-based)
- First run takes slightly longer due to master password setup
- Subsequent runs are very fast
- All data is stored locally in the `data/` folder
- All operations are logged in the `logs/` folder

Enjoy using Password Manager! 🔐
