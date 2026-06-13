# 🔐 PyVault — CLI Password Manager

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Storage](https://img.shields.io/badge/Storage-SQLite-lightgrey?style=flat-square)
![Encryption](https://img.shields.io/badge/Encryption-Fernet%20AES--128-orange?style=flat-square)

A lightweight command-line password manager built with Python.
Stores credentials in a local SQLite database with symmetric
encryption using the `cryptography` library.

---

## Features

- 🔒 AES-128 encryption via Fernet (auto-generates and stores key)
- 🗄️ SQLite-backed local storage
- 🔑 Secure random password generator
- 📋 Retrieve all credentials for a given service

---

## Requirements

- Python 3.8+
- `cryptography` library

Install dependencies:

```bash
pip install cryptography
```

---

## Usage

Run the script:

```bash
python password_manager.py
```

You'll see an interactive menu:

```
1. Add Password
2. Retrieve Password
3. Generate Random Password
4. Exit
```

On first run, an `encryption.key` file is auto-generated in the
working directory. **Keep this file safe** — losing it means losing
access to all stored passwords.

---

## File Structure

```
.
├── password_manager.py   # Main script
├── encryption.key        # Auto-generated encryption key (do not share)
└── password_manager.db   # SQLite database (auto-created)
```

---

## Security Notes

> ⚠️ This is a learning/personal-use project. For production use,
> consider a master password, key derivation (e.g. Argon2), and
> secure key storage.

- Passwords are encrypted before storage using Fernet symmetric encryption
- The key file (`encryption.key`) must be kept private
- Passwords are only decrypted in memory at retrieval time

---

## License

MIT
  