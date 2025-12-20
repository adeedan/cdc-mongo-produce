from cryptography.fernet import Fernet
import os

def load_key(key_filename="secret.key"):
    if not os.path.exists(key_filename):
        print(f"Error: {key_filename} not found. Run generate_and_save_key() first.")
        return None
    return open(key_filename, "rb").read()


def decrypt_message(encrypted_message):
    key = load_key()
    f = Fernet(key)
    decrypted_message = f.decrypt(encrypted_message).decode()
    return decrypted_message

