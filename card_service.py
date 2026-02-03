import uuid
from cryptography.fernet import Fernet
from key_manager import load_key

# In-memory token storage (NO raw PAN persistence)
token_store = {}

# Load encryption key
fernet = Fernet(load_key())

def mask_pan(pan):
    return "XXXX-XXXX-XXXX-" + pan[-4:]

def encrypt_pan(pan):
    return fernet.encrypt(pan.encode()).decode()

def decrypt_pan(encrypted_pan):
    return fernet.decrypt(encrypted_pan.encode()).decode()

def tokenize_card(pan):
    encrypted_pan = encrypt_pan(pan)
    token = str(uuid.uuid4())
    token_store[token] = encrypted_pan
    return token, mask_pan(pan)

def retrieve_pan(token):
    encrypted_pan = token_store.get(token)
    if not encrypted_pan:
        return None
    return decrypt_pan(encrypted_pan)

if __name__ == "__main__":
    pan = input("Enter Credit Card Number: ")

    token, masked_pan = tokenize_card(pan)

    print("\nCard stored securely")
    print("Token:", token)
    print("Masked PAN:", masked_pan)

    choice = input("\nDo you want to decrypt PAN? (yes/no): ")
    if choice.lower() == "yes":
        print("Decrypted PAN:", retrieve_pan(token))
