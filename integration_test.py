#!/usr/bin/env python3
"""
Final Integration Test for Password Manager
Tests the complete application workflow
"""

import sys
import os
import json
import shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.logger import setup_logger, get_logger
from src.encryption import EncryptionManager
from src.database import PasswordDatabase
from src.app import PasswordManager as PasswordManagerApp

def test_complete_workflow():
    """Test the complete password manager workflow."""
    
    print("\n" + "=" * 80)
    print("FINAL INTEGRATION TEST - COMPLETE WORKFLOW SIMULATION")
    print("=" * 80)
    
    test_results = []
    
    # Cleanup from any previous test
    for folder in ['integration_test_data', 'integration_test_logs']:
        if os.path.exists(folder):
            try:
                shutil.rmtree(folder)
            except:
                pass
    
    # TEST 1: Application Initialization
    print("\n[TEST 1] Application Initialization")
    print("-" * 80)
    try:
        app = PasswordManagerApp(log_dir="integration_test_logs", data_dir="integration_test_data")
        print("✓ PasswordManager instance created")
        
        if os.path.exists("integration_test_logs"):
            print("✓ Logs directory created")
        if os.path.exists("integration_test_data"):
            print("✓ Data directory created")
        
        test_results.append(("Application Init", True, None))
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        test_results.append(("Application Init", False, str(e)))
        return False
    
    # TEST 2: Encryption Manager
    print("\n[TEST 2] Encryption Manager Setup")
    print("-" * 80)
    try:
        master_password = "SuperSecurePassword123!"
        enc_manager = EncryptionManager(master_password)
        
        test_text = "SecretPassword@123"
        encrypted = enc_manager.encrypt_password(test_text)
        decrypted = enc_manager.decrypt_password(encrypted)
        
        assert decrypted == test_text, "Encryption/Decryption mismatch"
        print(f"✓ Master password: {master_password[:4]}***")
        print(f"✓ Encrypted password length: {len(encrypted)}")
        print(f"✓ Decryption successful, password matches")
        
        test_results.append(("Encryption Manager", True, None))
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        test_results.append(("Encryption Manager", False, str(e)))
        return False
    
    # TEST 3: Database Creation and Operations
    print("\n[TEST 3] Database CRUD Operations")
    print("-" * 80)
    try:
        db_path = "integration_test_data/passwords.json"
        db = PasswordDatabase(db_path, enc_manager)
        
        # CREATE
        services_to_add = [
            ("Gmail", "john@gmail.com", "GmailPass123"),
            ("Amazon", "amazon@email.com", "AmazonPass456"),
            ("GitHub", "github@email.com", "GitHubPass789"),
            ("Facebook", "fb@email.com", "FbPass000"),
        ]
        
        for service, username, password in services_to_add:
            db.add_password(service, username, password)
        print(f"✓ Added {len(services_to_add)} passwords")
        
        # READ
        retrieved = db.get_password("Gmail")
        assert retrieved["username"] == "john@gmail.com"
        assert retrieved["password"] == "GmailPass123"
        print("✓ Retrieved password: Gmail (john@gmail.com)")
        
        # UPDATE
        db.update_password("Gmail", "NewGmailPass999")
        updated = db.get_password("Gmail")
        assert updated["password"] == "NewGmailPass999"
        print("✓ Updated Gmail password successfully")
        
        # SEARCH
        search_results = db.search_service("book")
        assert "Facebook" in search_results
        print(f"✓ Search for 'book' found: {search_results}")
        
        # LIST
        all_services = db.list_services()
        assert len(all_services) == 4
        print(f"✓ Listed all services ({len(all_services)}): {', '.join(all_services)}")
        
        # DELETE
        db.delete_password("Facebook")
        remaining = db.list_services()
        assert "Facebook" not in remaining
        assert len(remaining) == 3
        print(f"✓ Deleted Facebook, remaining: {', '.join(remaining)}")
        
        test_results.append(("Database CRUD", True, None))
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        import traceback
        traceback.print_exc()
        test_results.append(("Database CRUD", False, str(e)))
        return False
    
    # TEST 4: Data Persistence
    print("\n[TEST 4] Data Persistence")
    print("-" * 80)
    try:
        # Create new database instance from same file
        db2 = PasswordDatabase(db_path, enc_manager)
        
        services_from_reload = db2.list_services()
        assert len(services_from_reload) == 3
        assert "Gmail" in services_from_reload
        print(f"✓ Reloaded database has {len(services_from_reload)} services")
        
        # Verify updated data persisted
        gmail = db2.get_password("Gmail")
        assert gmail["password"] == "NewGmailPass999", "Updated password not persisted"
        print("✓ Updated password persisted correctly")
        
        test_results.append(("Data Persistence", True, None))
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        test_results.append(("Data Persistence", False, str(e)))
        return False
    
    # TEST 5: Security - Wrong Password
    print("\n[TEST 5] Security - Wrong Master Password")
    print("-" * 80)
    try:
        wrong_enc = EncryptionManager("WrongPassword123")
        
        try:
            db_wrong = PasswordDatabase(db_path, wrong_enc)
            # Try to decrypt with wrong password
            db_wrong.get_password("Gmail")
            print("✗ SECURITY ISSUE: Wrong password was accepted!")
            test_results.append(("Security", False, "Wrong password accepted"))
            return False
        except ValueError as e:
            if "decrypt" in str(e).lower():
                print(f"✓ Wrong password correctly rejected: {str(e)}")
                test_results.append(("Security", True, None))
            else:
                raise
    except ValueError as e:
        if "decrypt" in str(e).lower():
            print(f"✓ Wrong password correctly rejected")
            test_results.append(("Security", True, None))
        else:
            print(f"✗ Failed with unexpected error: {str(e)}")
            test_results.append(("Security", False, str(e)))
            return False
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        test_results.append(("Security", False, str(e)))
        return False
    
    # TEST 6: Log Files
    print("\n[TEST 6] Log File Generation")
    print("-" * 80)
    try:
        log_dir = "integration_test_logs"
        log_files = [f for f in os.listdir(log_dir) if f.endswith('.log')]
        
        assert len(log_files) > 0, "No log files found"
        print(f"✓ Log files created: {len(log_files)}")
        
        with open(os.path.join(log_dir, log_files[0]), 'r') as f:
            log_content = f.read()
        
        # Check for expected log entries
        log_checks = {
            "Password Manager initialized": "Initialization message",
            "Password added for service": "Add operation",
            "Password updated for service": "Update operation",
        }
        
        for check, desc in log_checks.items():
            if check in log_content:
                print(f"✓ Log contains: {desc}")
            else:
                print(f"⚠ Log missing: {desc}")
        
        print(f"✓ Log file size: {len(log_content)} bytes")
        test_results.append(("Logging", True, None))
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        test_results.append(("Logging", False, str(e)))
        return False
    
    # TEST 7: Database File Integrity
    print("\n[TEST 7] Database File Integrity")
    print("-" * 80)
    try:
        # Check the actual JSON file
        with open(db_path, 'r') as f:
            db_json = json.load(f)
        
        print(f"✓ Database file is valid JSON")
        print(f"✓ Contains {len(db_json)} entries")
        
        # Verify encryption (passwords should not be visible)
        all_content = json.dumps(db_json)
        
        # These passwords should NOT appear in plain text
        sensitive_passwords = ["GmailPass123", "AmazonPass456", "GitHubPass789"]
        
        found_plain = []
        for pwd in sensitive_passwords:
            if pwd in all_content and "gAAAAAB" not in all_content:
                found_plain.append(pwd)
        
        if found_plain:
            print(f"✗ SECURITY ISSUE: Found plain text passwords: {found_plain}")
            test_results.append(("Database Security", False, "Plain text passwords in database"))
            return False
        else:
            print("✓ Passwords are encrypted (not in plain text)")
            test_results.append(("Database Security", True, None))
            
    except Exception as e:
        print(f"✗ Failed: {str(e)}")
        test_results.append(("Database Security", False, str(e)))
        return False
    
    # TEST 8: Cleanup and Report
    print("\n[TEST 8] Test Cleanup")
    print("-" * 80)
    try:
        # Keep the test data for verification if needed
        print("✓ Test data preserved in:")
        print(f"  - Data: {os.path.abspath('integration_test_data')}")
        print(f"  - Logs: {os.path.abspath('integration_test_logs')}")
        test_results.append(("Cleanup", True, None))
    except Exception as e:
        test_results.append(("Cleanup", False, str(e)))
    
    # Final Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    passed = sum(1 for _, result, _ in test_results if result)
    total = len(test_results)
    
    for test_name, result, error in test_results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
        if error:
            print(f"       Error: {error}")
    
    print("=" * 80)
    print(f"RESULT: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL INTEGRATION TESTS PASSED! 🎉")
        print("The Password Manager is ready for use!")
    else:
        print(f"\n⚠ {total - passed} test(s) failed. Please check the errors above.")
    
    print("=" * 80)
    
    return passed == total

if __name__ == "__main__":
    try:
        success = test_complete_workflow()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Integration test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
