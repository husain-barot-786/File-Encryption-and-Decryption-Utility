# File Encryption and Decryption Utility

A simple, secure, and easy-to-use Python command-line tool for encrypting and decrypting files of any type using symmetric Fernet encryption. This project enables you to safeguard your files—text, documents, images, executables, archives, and more—by converting them into encrypted data and restoring them back to their original form.

---

## Features

- **Key Generation:** Create a strong, random encryption key for file security.
- **Encrypt Any File Type:** Supports encryption of all types of files (`.txt`, `.pdf`, `.xlsx`, `.png`, `.exe`, `.mp3`, `.zip`, etc.).
- **Decrypt Encrypted Files:** Restore the original file content exactly by decrypting with the secret key.
- **Binary-Safe Operations:** Reads and writes all files in binary mode to preserve exact contents.
- **Simple Command-Line Interface:** Easy-to-follow prompts for generating keys, encrypting, and decrypting files.
- **Single Key Usage:** Reuse the same secret key for all files, simplifying key management.
- **Cross-Platform Compatibility:** Works on Windows, macOS, and Linux with Python 3.x.

---

## Project Structure

File-Encryption-and-Decryption-Utility/
├── assets/
│   └── demo.mp4
├── main.py               # Main script to generate key, encrypt, decrypt
├── requirements.txt      # Required Python dependencies
├── data/
│   ├── example.txt       # Sample original file (user-defined)
│   ├── encrypted.txt     # Encrypted output file (user-defined)
│   └── decrypted.txt     # Decrypted output file (user-defined)
├── secret.key            # Generated encryption key (generated once)
├── README.md
├── .gitignore
└── Report.pdf

---

## Getting Started

### Requirements

- Python 3.x
- `cryptography` library (installed via `pip install -r requirements.txt`)

### How to Run

1. **Clone the Repository**
    ```sh
    git clone <GitHub repository link>
    cd <project folder>
    ```
    > _Replace `<GitHub repository link>` with the actual URL of this repository, and `<project folder>` with the folder name._

2. Open a terminal/command prompt inside the project directory.

3. Install required dependencies:
    ```
    pip install -r requirements.txt
    ```

4. Run the program:
    ```
    python main.py
    ```

5. Choose from the menu:

    - **1:** Generate a new secret encryption key (`secret.key`) — do this once.

    - **2:** Encrypt a file: provide the path of the input file and output encrypted file.
    
    - **3:** Decrypt a file: provide the path of the encrypted input file and desired decrypted output file (use original extension).

6. Follow prompts to provide file paths accordingly.

7. Your files will be securely encrypted or decrypted in the locations specified.

---

## Notes

- **Key Importance:** Keep your `secret.key` file safe and secret; it is mandatory for decrypting files.
- **File Extensions:** Maintain original file extensions when decrypting to successfully open files afterward.
- **File Types:** This tool can handle any file format — text, images, documents, executables, archives, audio, video, etc.
- **Binary Mode:** All file operations use binary read/write to ensure data integrity.

---

## Customization

You can extend this project by:

- Adding a GUI interface for easier use.
- Supporting batch encryption/decryption of multiple files.
- Incorporating password-based encryption with key derivation for enhanced security.
- Implementing key rotation and management systems.
- Logging encryption/decryption operations for auditing.

---