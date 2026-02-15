#!/usr/bin/env python3
"""Test script for Password Manager."""

import subprocess
import sys
import time
import os

def test_password_manager():
    """Test password manager with various inputs."""
    
    print("=" * 60)
    print("TESTING PASSWORD MANAGER APPLICATION")
    print("=" * 60)
    
    # Get the absolute path to the password manager directory
    pm_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Test 1: First run with master password setup
    print("\n[TEST 1] First Run - Master Password Setup")
    print("-" * 60)
    
    process = subprocess.Popen(
        [sys.executable, "main.py"],
        cwd=pm_dir,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    # Simulate user input: create master password and exit
    test_input = "TestMaster123\nTestMaster123\nexit\n"
    
    stdout, stderr = process.communicate(input=test_input, timeout=30)
    
    print("STDOUT:")
    print(stdout)
    
    if stderr:
        print("\nSTDERR:")
        print(stderr)
    
    if process.returncode == 0:
        print("\n✓ TEST 1 PASSED: Application started successfully")
    else:
        print(f"\n✗ TEST 1 FAILED: Return code {process.returncode}")
        return False
    
    # Check if database was created
    print("\n[TEST 2] Database File Creation")
    print("-" * 60)
    
    db_file = os.path.join(pm_dir, "data", "passwords.json")
    if os.path.exists(db_file):
        print(f"✓ Database file created at: {db_file}")
        with open(db_file, 'r') as f:
            content = f.read()
            print(f"✓ Database file is readable ({len(content)} bytes)")
    else:
        print(f"✗ Database file not found at: {db_file}")
        return False
    
    # Check if log file was created
    print("\n[TEST 3] Log File Creation")
    print("-" * 60)
    
    logs_dir = os.path.join(pm_dir, "logs")
    if os.path.exists(logs_dir):
        log_files = [f for f in os.listdir(logs_dir) if f.endswith('.log')]
        if log_files:
            log_file = os.path.join(logs_dir, log_files[0])
            print(f"✓ Log file created: {log_file}")
            with open(log_file, 'r') as f:
                log_content = f.read()
                print(f"✓ Log file is readable ({len(log_content)} bytes)")
                if "Password Manager initialized" in log_content:
                    print("✓ Log contains expected initialization message")
        else:
            print("✗ No log files found in logs directory")
            return False
    else:
        print(f"✗ Logs directory not found at: {logs_dir}")
        return False
    
    # Test 4: Second run - Login with correct password
    print("\n[TEST 4] Second Run - Login with Master Password")
    print("-" * 60)
    
    process = subprocess.Popen(
        [sys.executable, "main.py"],
        cwd=pm_dir,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    test_input = "TestMaster123\nlist\nexit\n"
    
    stdout, stderr = process.communicate(input=test_input, timeout=30)
    
    if "verified successfully" in stdout or "Master Menu" in stdout or "enter your choice" in stdout.lower():
        print("✓ TEST 4 PASSED: Application accepted master password")
    else:
        print("✗ TEST 4 FAILED: Could not login with master password")
        print("STDOUT:", stdout[:500])
        return False
    
    # Test 5: Add password functionality
    print("\n[TEST 5] Add Password Functionality")
    print("-" * 60)
    
    process = subprocess.Popen(
        [sys.executable, "main.py"],
        cwd=pm_dir,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True
    )
    
    test_input = "TestMaster123\nadd\nGmail\ntest@gmail.com\nMyPassword123\nlist\nexit\n"
    
    stdout, stderr = process.communicate(input=test_input, timeout=30)
    
    if "added successfully" in stdout or "Gmail" in stdout:
        print("✓ TEST 5 PASSED: Password added successfully")
    else:
        print("✗ TEST 5 FAILED: Could not add password")
        print("STDOUT:", stdout[-500:])
        return False
    
    print("\n" + "=" * 60)
    print("ALL TESTS COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    
    return True

if __name__ == "__main__":
    try:
        success = test_password_manager()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Test failed with exception: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
