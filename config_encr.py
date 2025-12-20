from cryptography.fernet import Fernet
import os


def load_key(key_filename="secret.key"):
    if not os.path.exists(key_filename):
        print(f"Error: {key_filename} not found. Run generate_and_save_key() first.")
        return None
    return open(key_filename, "rb").read()


def encrypt_message(message):
    key = load_key()
    f = Fernet(key)
    encoded_message = message.encode()
    encrypted_message = f.encrypt(encoded_message)
    return encrypted_message.decode()
