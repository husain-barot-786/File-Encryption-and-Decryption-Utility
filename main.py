import os
from cryptography.fernet import Fernet

def generate_key(key_file='secret.key'):
    key = Fernet.generate_key()
    with open(key_file, 'wb') as key_out:
        key_out.write(key)
    print(f"Key generated and saved to {key_file}")

def load_key(key_file='secret.key'):
    with open(key_file, 'rb') as key_in:
        return key_in.read()

def encrypt_file(input_file, output_file, key_file='secret.key'):
    key = load_key(key_file)
    f = Fernet(key)

    with open(input_file, 'rb') as file_in:
        data = file_in.read()
    encrypted_data = f.encrypt(data)

    with open(output_file, 'wb') as file_out:
        file_out.write(encrypted_data)

    print(f"File '{input_file}' encrypted and saved as '{output_file}'")

def decrypt_file(input_file, output_file, key_file='secret.key'):
    key = load_key(key_file)
    f = Fernet(key)

    with open(input_file, 'rb') as file_in:
        encrypted_data = file_in.read()
    decrypted_data = f.decrypt(encrypted_data)

    with open(output_file, 'wb') as file_out:
        file_out.write(decrypted_data)

    print(f"File '{input_file}' decrypted and saved as '{output_file}'")

def main():
    print("----------------------------------")
    print("File Encryption/Decryption Utility")
    print("----------------------------------")
    print("1. Generate Secret Key")
    print("2. Encrypt File")
    print("3. Decrypt File")
    choice = input("Select an option (1-3): ")

    if choice == '1':
        generate_key()
    elif choice == '2':
        input_path = input("Enter path to file to encrypt: ")
        output_path = input("Enter path to save encrypted file: ")
        encrypt_file(input_path, output_path)
    elif choice == '3':
        input_path = input("Enter path to file to decrypt: ")
        output_path = input("Enter path to save decrypted file: ")
        decrypt_file(input_path, output_path)
    else:
        print("Invalid option.")

if __name__ == "__main__":
    main()