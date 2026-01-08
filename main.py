import os
from cryptography.fernet import Fernet

def print_banner():
    print("""
    🛡️  VAULT-X : STEALTH EDITION
    -----------------------------
    [AES-256 MILITARY ENCRYPTION]
    """)

def load_key():
    return open("secret.key", "rb").read()

def process_file(file_path, mode):
    key = load_key()
    f = Fernet(key)
    
    with open(file_path, "rb") as file:
        data = file.read()
    
    if mode == "E":
        # Encrypt the data
        final_data = f.encrypt(data)
        new_path = file_path + ".vault"
    else:
        # Decrypt the data
        final_data = f.decrypt(data)
        new_path = file_path.replace(".vault", "")

    # Write the new data
    with open(file_path, "wb") as file:
        file.write(final_data)
    
    # RENAME the file on the hard drive
    os.rename(file_path, new_path)
    return new_path

def process_folder(folder_path, mode):
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            # SAFETY: Never encrypt our own tools!
            if file in ["vault.py", "secret.key", "README.md"]:
                continue
            
            # Decrypt ONLY .vault files, Encrypt EVERYTHING ELSE
            if mode == "E" and not file.endswith(".vault"):
                path = os.path.join(root, file)
                new = process_file(path, "E")
                print(f"🔒 MASKED: {new}")
            elif mode == "D" and file.endswith(".vault"):
                path = os.path.join(root, file)
                new = process_file(path, "D")
                print(f"🔓 UNMASKED: {new}")

# --- START ---
print_banner()
action = input("Action: (E)ncrypt or (D)ecrypt? ").upper()
folder = input("Target Folder: ")

process_folder(folder, action)
print("\n✅ MISSION COMPLETE.")