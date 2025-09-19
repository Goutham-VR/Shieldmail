from cryptography.fernet import Fernet
from django.core.files.base import ContentFile

# Generate a key (only once and store securely)
def generate_key() -> str:
    """Generate and return a secure encryption key."""
    return Fernet.generate_key().decode()  # Return as string for easy storage


def encrypt_uploaded_file(uploaded_file, key: str) -> bytes:
    fernet = Fernet(key.encode())
    original_data = uploaded_file.read()
    return fernet.encrypt(original_data)


# Decrypt the file
def decrypt_file(input_file_path: str, output_file_path: str, key: str) -> None:
    """
    Decrypt the contents of a file and write the decrypted data to a new file.

    :param input_file_path: Path to the encrypted file
    :param output_file_path: Path to save the decrypted file
    :param key: The decryption key (string)
    """
    fernet = Fernet(key.encode())
    try:
        with open(input_file_path, 'rb') as file:
            encrypted_data = file.read()

        decrypted_data = fernet.decrypt(encrypted_data)

        with open(output_file_path, 'wb') as file:
            file.write(decrypted_data)

        print(f"File decrypted successfully and saved to: {output_file_path}")

    except Exception as e:
        print(f"Decryption failed: {e}")