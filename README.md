# 🛡️ VAULT-X | AES-256 File Encryption Suite

A lightweight, high-security Python utility designed to protect sensitive data using **AES-256 (Advanced Encryption Standard)**. Vault-X allows for individual file "sniping" or full-directory lockdowns.

![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
![Security](https://img.shields.io/badge/Security-AES--256-red)
![License](https://img.shields.io/badge/License-MIT-green)

## ⚡ Key Features
- **Military Grade Encryption:** Powered by the `cryptography` Fernet protocol.
- **Directory Sniper:** Ability to recursively encrypt/decrypt entire folders with one command.
- **Safety Safeguards:** Built-in logic to prevent self-encryption of keys and scripts.
- **Cyberpunk UI:** Custom ASCII interface for terminal-based operation.

## 🛠️ Installation
1. Install the cryptographic dependencies:
   ```bash
   pip install cryptography