# ⚠️ DEVELOPER ACCESS ONLY

## CONFIDENTIAL - DO NOT DISTRIBUTE

This directory contains the source code for the EncryptOMatic challenge and is strictly for **developer use only**.

### ⛔ WARNING
- This folder contains challenge solutions and implementation details
- DO NOT include this directory when distributing the challenge
- DO NOT share these files with CTF participants
- Keep this source code private and secure

### 📁 Directory Structure
```
sourcecode/
├── main.py          # Program entry point
├── interface.py     # User interface implementation  
├── crypto.py        # Core encryption logic
└── utils.py         # Helper functions and utilities
```

### 🔧 Compilation Instructions
To compile the source code into an executable:

```bash
cd sourcecode
pip install pyinstaller
pyinstaller --onefile --console --name "EncryptOMatic" --clean main.py
```
The compiled executable will be available in the `dist` folder.

### 🔒 Distribution Instructions
When preparing the challenge for participants, only include:
- The compiled `EncryptOMatic.exe`
- The encrypted flag `flag.enc`