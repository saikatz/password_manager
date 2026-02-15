#!/usr/bin/env python3
"""Direct unit tests for Password Manager components."""

import sys
import os
import json
import shutil

# Add src to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.logger import setup_logger, get_logger
from src.encryption import EncryptionManager
from src.database import PasswordDatabase

def test_suite():
    """Run comprehensive unit tests."""
    
    print("=" * 70)
    print("PASSWORD MANAGER - COMPREHENSIVE TEST SUITE")
    print("=" * 70)
    
    results = []
    
    # TEST 1: Logger Setup
    print("\n[TEST 1] Logger Setup and File Creation")
    print("-" * 70)
    try:
        test_log_dir = "test_logs"
        if os.path.exists(test_log_dir):
            shutil.rmtree(test_log_dir)
        
        logger = setup_logger(test_log_dir)
        logger.info("Test message")
        
        if os.path.exists(test_log_dir):
            log_files = os.listdir(test_log_dir)
            if log_files:
                print(f"✓ Log file created: {log_files[0]}")
                with open(os.path.join(test_log_dir, log_files[0]), 'r') as f:
                    log_content = f.read()
                    if "Test message" in log_content:
                        print("✓ Log message written successfully")
                        results.append(("Logger Setup", True))
                    else:
                        print("✗ Log message not found in file")
                        results.append(("Logger Setup", False))
            else:
                print("✗ No log files created")
                results.append(("Logger Setup", False))
        else:
            print("✗ Log directory not created")
            results.append(("Logger Setup", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Logger Setup", False))
    
    # TEST 2: Encryption and Decryption
    print("\n[TEST 2] Encryption and Decryption")
    print("-" * 70)
    try:
        master_pass = "SuperSecure123!"
        enc_manager = EncryptionManager(master_pass)
        
        test_password = "MyGmailPassword123"
        encrypted = enc_manager.encrypt_password(test_password)
        
        print(f"Original: {test_password}")
        print(f"Encrypted: {encrypted[:50]}...")
        
        decrypted = enc_manager.decrypt_password(encrypted)
        
        if decrypted == test_password:
            print(f"Decrypted: {decrypted}")
            print("✓ Encryption/Decryption working correctly")
            results.append(("Encryption", True))
        else:
            print(f"✗ Decrypted password doesn't match original")
            results.append(("Encryption", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Encryption", False))
    
    # TEST 3: Database Creation and Password Storage
    print("\n[TEST 3] Database Creation and Password Storage")
    print("-" * 70)
    try:
        test_db_dir = "test_data"
        test_db_file = os.path.join(test_db_dir, "test_passwords.json")
        
        if os.path.exists(test_db_dir):
            shutil.rmtree(test_db_dir)
        os.makedirs(test_db_dir)
        
        master_pass = "TestMaster123"
        enc_manager = EncryptionManager(master_pass)
        db = PasswordDatabase(test_db_file, enc_manager)
        
        # Add a password
        db.add_password("Gmail", "test@gmail.com", "GmailPass123")
        print("✓ Password added to database")
        
        # Verify file was created
        if os.path.exists(test_db_file):
            print(f"✓ Database file created: {test_db_file}")
            
            # Verify encrypted content
            with open(test_db_file, 'r') as f:
                db_content = json.load(f)
                if "Gmail" in db_content:
                    print("✓ Password entry saved in database")
                    if "GmailPass123" not in str(db_content):
                        print("✓ Password is encrypted (not stored in plain text)")
                    else:
                        print("✗ Password appears to be stored in plain text!")
                        results.append(("Database Storage", False))
                        raise ValueError("Security issue: Password in plaintext")
                else:
                    print("✗ Password entry not found in database")
        
        # Retrieve and verify password
        retrieved = db.get_password("Gmail")
        if retrieved and retrieved["password"] == "GmailPass123":
            print(f"✓ Password retrieved successfully: {retrieved['username']}")
            results.append(("Database Storage", True))
        else:
            print("✗ Retrieved password doesn't match")
            results.append(("Database Storage", False))
        
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Database Storage", False))
        import traceback
        traceback.print_exc()
    
    # TEST 4: Multiple Passwords
    print("\n[TEST 4] Multiple Passwords Management")
    print("-" * 70)
    try:
        db.add_password("Amazon", "amazon@email.com", "AmazonPass456")
        db.add_password("Facebook", "fb@email.com", "FbPass789")
        
        services = db.list_services()
        print(f"✓ Services stored: {', '.join(services)}")
        
        if len(services) == 3:
            print(f"✓ All 3 passwords stored correctly")
            results.append(("Multiple Passwords", True))
        else:
            print(f"✗ Expected 3 services, got {len(services)}")
            results.append(("Multiple Passwords", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Multiple Passwords", False))
    
    # TEST 5: Password Update
    print("\n[TEST 5] Password Update")
    print("-" * 70)
    try:
        db.update_password("Gmail", "NewGmailPass123")
        updated = db.get_password("Gmail")
        
        if updated["password"] == "NewGmailPass123":
            print("✓ Password updated successfully")
            print(f"✓ New password: {updated['password']}")
            results.append(("Password Update", True))
        else:
            print("✗ Password update failed")
            results.append(("Password Update", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Password Update", False))
    
    # TEST 6: Search Functionality
    print("\n[TEST 6] Search Functionality")
    print("-" * 70)
    try:
        search_results = db.search_service("mail")
        print(f"✓ Search for 'mail' returned: {search_results}")
        
        if "Gmail" in search_results:
            print("✓ Search found Gmail (case-insensitive)")
            results.append(("Search", True))
        else:
            print("✗ Search failed to find matching service")
            results.append(("Search", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Search", False))
    
    # TEST 7: Encryption Key Derivation (Wrong Password)
    print("\n[TEST 7] Encryption Security - Wrong Password")
    print("-" * 70)
    try:
        # Reload database with wrong password
        wrong_enc = EncryptionManager("WrongPassword")
        db_wrong = PasswordDatabase(test_db_file, wrong_enc)
        
        # Try to retrieve password with wrong master password
        try:
            db_wrong.get_password("Gmail")
            print("✗ Security issue: Wrong password accepted!")
            results.append(("Password Security", False))
        except ValueError as e:
            if "decrypt" in str(e).lower():
                print("✓ Wrong master password correctly rejected")
                print(f"  Error: {str(e)}")
                results.append(("Password Security", True))
            else:
                raise
    except Exception as e:
        if "decrypt" in str(e).lower():
            print("✓ Wrong master password correctly rejected")
            results.append(("Password Security", True))
        else:
            print(f"✗ Unexpected error: {str(e)}")
            results.append(("Password Security", False))
    
    # TEST 8: Password Deletion
    print("\n[TEST 8] Password Deletion")
    print("-" * 70)
    try:
        success = db.delete_password("Facebook")
        if success:
            services = db.list_services()
            if "Facebook" not in services:
                print("✓ Password deleted successfully")
                print(f"✓ Remaining services: {', '.join(services)}")
                results.append(("Password Deletion", True))
            else:
                print("✗ Password still present after deletion")
                results.append(("Password Deletion", False))
        else:
            print("✗ Deletion failed")
            results.append(("Password Deletion", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Password Deletion", False))
    
    # TEST 9: Persistence (Reload Database)
    print("\n[TEST 9] Data Persistence - Database Reload")
    print("-" * 70)
    try:
        # Create a fresh database instance from the same file
        fresh_db = PasswordDatabase(test_db_file, enc_manager)
        
        services = fresh_db.list_services()
        print(f"✓ Reloaded services: {', '.join(services)}")
        
        if "Gmail" in services and "Amazon" in services:
            retrieved = fresh_db.get_password("Gmail")
            if retrieved["password"] == "NewGmailPass123":
                print("✓ Persisted data loaded correctly")
                print("✓ Updated password still present after reload")
                results.append(("Data Persistence", True))
            else:
                print("✗ Password mismatch after reload")
                results.append(("Data Persistence", False))
        else:
            print("✗ Expected services not found after reload")
            results.append(("Data Persistence", False))
    except Exception as e:
        print(f"✗ Error: {str(e)}")
        results.append(("Data Persistence", False))
    
    # Cleanup
    print("\n[CLEANUP]")
    print("-" * 70)
    try:
        shutil.rmtree(test_log_dir)
        shutil.rmtree(test_db_dir)
        print("✓ Test directories cleaned up")
    except:
        pass
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print("=" * 70)
    print(f"Results: {passed}/{total} tests passed")
    print("=" * 70)
    
    return passed == total

if __name__ == "__main__":
    try:
        success = test_suite()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Test suite failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
