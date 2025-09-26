# 🔍 Walkthrough

## 1. Initial Analysis
- Found Windows executable `EncryptOMatic.exe`
- Used pyinstxtractor to extract Python bytecode:
````bash
python pyinstxtractor.py EncryptOMatic.exe
cd EncryptOMatic.exe_extracted
````

## 2. Extracted Files Analysis
- Located multiple .pyc files in extracted directory
- Used pylingual.io to decompile:
  - interface.pyc → interface.py 
  - crypto.py → crypto.py
  - utils.pyc → utils.py
  - main.pyc → main.py

## 3. Source Code Analysis

### Main Program Flow:
````python
from interface import welcometohell

# Simple entry point calling interface
if __name__ == "__main__":
    welcometohell()
````

### Utils Module:
````python
def _f1(): # Generates a-z
def _f2(): # Generates A-Z  
def _f3(): # Generates 0-9
def _jk(length): # Random string generator
````

### Interface Logic:
````python
def welcometohell():
    raw = input() # User input string
    key = input() # User input key
    encrypted = deathtrap(raw, key)
````

### Encryption Function:
````python
def deathtrap(data, key):
    # 1. Character manipulation with _mc()
    # 2. Base64 encoding
    # 3. Base64 string reversal
    # 4. Random padding (5 prefix + 3 suffix)
    # 5. Final string reversal
````

## 4. Decryption Development

Created Python script to reverse the encryption:
````python
import base64
import string


def reverse_deathtrap(encrypted, key):
    # Step 1: Reverse the final string
    enc_rev = encrypted[::-1]
    
    # Step 2: Remove padding (5 chars prefix, 3 chars suffix)
    core = enc_rev[5:-3][::-1]

    # Step 3: Attempt base64 decode
    try:
        raw = base64.b64decode(core).decode()
    except:
        return None

    # Step 4: Brute force character manipulation
    decrypted = ''
    for i, ch in enumerate(raw):
        found = False
        # Try each printable ASCII value
        for orig in range(32, 127):
            trial = chr(((orig ^ key + i) + i * key) % 127)
            if trial == ch:
                decrypted += chr(orig)
                found = True
                break
        if not found:
            decrypted += '?'
    return decrypted


def main():
    raw = input("Enter the encrypted text: ")
    print("\n🔍 Brute forcing all possible keys (1-10)...")

    for key in range(1, 11):
        result = reverse_deathtrap(raw, key)
        if result and all(c in string.printable for c in result):
            print(f"[KEY {key}] {result}")

if __name__ == "__main__":
    main()
````

## 5. Flag Recovery
- Input: `CuqRVlaBVEEFCooNiFkPxs5e1BCFSB3ZQ==ZLD2a`
- Output: `[KEY 6] CTF{3ncrypt3d_p4yL04d}`