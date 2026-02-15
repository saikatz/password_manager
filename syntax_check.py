import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Quick syntax check
try:
    from src.logger import setup_logger
    print("✓ Logger module imported successfully")
    
    from src.encryption import EncryptionManager
    print("✓ Encryption module imported successfully")
    
    from src.database import PasswordDatabase
    print("✓ Database module imported successfully")
    
    from src.app import PasswordManager
    print("✓ App module imported successfully")
    
    from src.cli import PasswordManagerCLI
    print("✓ CLI module imported successfully")
    
    # Test logger
    logger = setup_logger("logs")
    logger.info("Test log message")
    print("✓ Logger functional")
    
    # Test encryption
    enc = EncryptionManager("TestPassword123")
    encrypted = enc.encrypt_password("MySecret123")
    decrypted = enc.decrypt_password(encrypted)
    assert decrypted == "MySecret123"
    print("✓ Encryption/Decryption working correctly")
    
    print("\n" + "=" * 60)
    print("ALL SYNTAX AND BASIC TESTS PASSED!")
    print("=" * 60)
    
except Exception as e:
    print(f"✗ Error: {str(e)}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
