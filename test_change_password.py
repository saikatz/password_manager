#!/usr/bin/env python3
"""
Test for Change Master Password Feature (v1.1.0)
"""

import sys
import os
import json
import shutil

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.logger import setup_logger, get_logger
from src.encryption import EncryptionManager
from src.database import PasswordDatabase

def test_change_master_password():
    """Test changing master password and re-encryption."""
    
    print("\n" + "=" * 80)
    print("CHANGE MASTER PASSWORD FEATURE TEST (v1.1.0)")
    print("=" * 80)
    
    results = []
    
    # Cleanup
    test_dir = "test_change_password"
    if os.path.exists(test_dir):
        try:
            shutil.rmtree(test_dir)
        except:
            pass
    os.makedirs(test_dir)
    
    try:
        # TEST 1: Setup database with old master password
        print("\n[TEST 1] Create database with original master password")
        print("-" * 80)
        
        original_password = "OriginalPassword123"
        db_file = os.path.join(test_dir, "passwords.json")
        
        enc_original = EncryptionManager(original_password)
        db = PasswordDatabase(db_file, enc_original)
        
        # Add some test passwords
        db.add_password("Gmail", "user@gmail.com", "GmailPass123")
        db.add_password("Amazon", "user@amazon.com", "AmazonPass456")
        db.add_password("GitHub", "user@github.com", "GitHubPass789")
        
        print(f"✓ Created database with {len(db.list_services())} passwords")
        print(f"✓ Services: {', '.join(db.list_services())}")
        results.append(("Database Setup", True, None))
        
        # TEST 2: Verify decryption with original password
        print("\n[TEST 2] Verify passwords with original master password")
        print("-" * 80)
        
        gmail_original = db.get_password("Gmail")
        assert gmail_original["password"] == "GmailPass123", "Password mismatch"
        print(f"✓ Gmail password verified: {gmail_original['username']}")
        
        amazon_original = db.get_password("Amazon")
        assert amazon_original["password"] == "AmazonPass456", "Password mismatch"
        print(f"✓ Amazon password verified: {amazon_original['username']}")
        
        results.append(("Original Password Verification", True, None))
        
        # TEST 3: Change master password
        print("\n[TEST 3] Change master password")
        print("-" * 80)
        
        new_password = "NewSecurePassword999"
        enc_new = EncryptionManager(new_password)
        
        # Call change master password
        db.change_master_password(enc_new)
        print("✓ Master password changed successfully")
        
        # Verify the encryption manager was updated
        assert db.encryption_manager == enc_new, "Encryption manager not updated"
        print("✓ Encryption manager updated to new password")
        
        results.append(("Change Master Password", True, None))
        
        # TEST 4: Verify all passwords are re-encrypted correctly with new password
        print("\n[TEST 4] Verify re-encrypted passwords with new master password")
        print("-" * 80)
        
        # Create a fresh database instance with new password
        db_new = PasswordDatabase(db_file, enc_new)
        
        gmail_new = db_new.get_password("Gmail")
        assert gmail_new["password"] == "GmailPass123", "Re-encrypted password mismatch for Gmail"
        print(f"✓ Gmail password correct after change: {gmail_new['username']}")
        
        amazon_new = db_new.get_password("Amazon")
        assert amazon_new["password"] == "AmazonPass456", "Re-encrypted password mismatch for Amazon"
        print(f"✓ Amazon password correct after change: {amazon_new['username']}")
        
        github_new = db_new.get_password("GitHub")
        assert github_new["password"] == "GitHubPass789", "Re-encrypted password mismatch for GitHub"
        print(f"✓ GitHub password correct after change: {github_new['username']}")
        
        results.append(("Re-encrypted Password Verification", True, None))
        
        # TEST 5: Verify old password no longer works
        print("\n[TEST 5] Verify old master password cannot decrypt")
        print("-" * 80)
        
        db_old = PasswordDatabase(db_file, enc_original)
        
        try:
            db_old.get_password("Gmail")
            print("✗ SECURITY ISSUE: Old password could still decrypt!")
            results.append(("Old Password Rejection", False, "Old password can still decrypt"))
        except ValueError as e:
            if "decrypt" in str(e).lower():
                print("✓ Old master password correctly rejected")
                print(f"  Error message: {str(e)}")
                results.append(("Old Password Rejection", True, None))
            else:
                raise
        
        # TEST 6: Verify database file integrity
        print("\n[TEST 6] Database file integrity")
        print("-" * 80)
        
        with open(db_file, 'r') as f:
            db_content = json.load(f)
        
        assert len(db_content) == 3, f"Expected 3 entries, got {len(db_content)}"
        print(f"✓ Database contains {len(db_content)} entries")
        
        # Verify passwords are encrypted (not plaintext)
        all_json = json.dumps(db_content)
        
        # These should NOT be in plaintext
        test_passwords = ["GmailPass123", "AmazonPass456", "GitHubPass789"]
        found_plaintext = []
        
        for pwd in test_passwords:
            if pwd in all_json and "gAAAAAB" not in all_json:
                found_plaintext.append(pwd)
        
        if found_plaintext:
            print(f"✗ Found plaintext passwords: {found_plaintext}")
            results.append(("Database Encryption", False, "Plaintext passwords found"))
        else:
            print("✓ All passwords remain encrypted in database")
            results.append(("Database Encryption", True, None))
        
        # TEST 7: Verify metadata preserved
        print("\n[TEST 7] Metadata preservation")
        print("-" * 80)
        
        gmail_meta = db_new.get_password("Gmail")
        assert "created" in gmail_meta, "Created timestamp missing"
        assert "modified" in gmail_meta, "Modified timestamp missing"
        assert "username" in gmail_meta, "Username missing"
        
        print(f"✓ Created: {gmail_meta['created']}")
        print(f"✓ Modified: {gmail_meta['modified']}")
        print(f"✓ Username: {gmail_meta['username']}")
        
        # Verify modified timestamp was updated
        original_modified = gmail_original.get("modified", "")
        new_modified = gmail_meta.get("modified", "")
        
        if original_modified != new_modified:
            print(f"✓ Modified timestamp updated during password change")
        
        results.append(("Metadata Preservation", True, None))
        
        # TEST 8: Multiple password changes
        print("\n[TEST 8] Multiple password changes")
        print("-" * 80)
        
        # Change again
        third_password = "ThirdPassword456"
        enc_third = EncryptionManager(third_password)
        
        db_new.change_master_password(enc_third)
        print("✓ Changed master password a second time")
        
        # Verify still works
        db_third = PasswordDatabase(db_file, enc_third)
        gmail_third = db_third.get_password("Gmail")
        assert gmail_third["password"] == "GmailPass123", "Password not correct after second change"
        print("✓ Passwords still correct after second change")
        
        results.append(("Multiple Changes", True, None))
        
    except Exception as e:
        print(f"✗ Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        results.append(("Exception", False, str(e)))
    
    finally:
        # Cleanup
        try:
            if os.path.exists(test_dir):
                shutil.rmtree(test_dir)
        except:
            pass
    
    # Summary
    print("\n" + "=" * 80)
    print("TEST SUMMARY")
    print("=" * 80)
    
    passed = sum(1 for _, result, _ in results if result)
    total = len(results)
    
    for test_name, result, error in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
        if error:
            print(f"       {error}")
    
    print("=" * 80)
    print(f"Results: {passed}/{total} tests passed")
    print("=" * 80)
    
    if passed == total:
        print("\n✅ ALL CHANGE PASSWORD TESTS PASSED!")
    else:
        print(f"\n⚠ {total - passed} TEST(S) FAILED")
    
    return passed == total

if __name__ == "__main__":
    try:
        success = test_change_master_password()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"\n✗ Test suite failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
