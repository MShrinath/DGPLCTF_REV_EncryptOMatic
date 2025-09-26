from crypto import deathtrap

def welcometohell():
    print("⚙️ Mega Encrypt-O-Matic v9.99")
    raw = input("Enter your flag or message: ").strip()
    if not raw:
        print("❌ Invalid input. Please enter a non-empty string.")
        return

    while True:
        try:
            key = int(input("Enter key (1-10): "))
            if 1 <= key <= 10:
                break
            else:
                print("❌ Invalid input. Please enter a number between 1 and 10.")
        except ValueError:
            print("❌ Invalid input. Please enter a valid integer.")

    encrypted = deathtrap(raw, key)
    print("Encrypted Output:\n" + encrypted)
