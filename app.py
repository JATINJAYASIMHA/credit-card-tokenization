from flask import Flask, request, jsonify
import uuid
from cryptography.fernet import Fernet
from key_manager import load_key

app = Flask(__name__)

# Load encryption key
fernet = Fernet(load_key())

# In-memory token store
token_store = {}

def mask_pan(pan):
    return "XXXX-XXXX-XXXX-" + pan[-4:]

def encrypt_pan(pan):
    return fernet.encrypt(pan.encode()).decode()

def decrypt_pan(encrypted_pan):
    return fernet.decrypt(encrypted_pan.encode()).decode()

@app.route("/tokenize", methods=["POST"])
def tokenize():
    data = request.json
    if not data or "pan" not in data:
        return jsonify({"error": "PAN is required"}), 400

    pan = data["pan"]
    encrypted_pan = encrypt_pan(pan)
    token = str(uuid.uuid4())

    token_store[token] = encrypted_pan

    return jsonify({
        "token": token,
        "masked_pan": mask_pan(pan)
    })

@app.route("/decrypt/<token>", methods=["GET"])
def decrypt(token):
    encrypted_pan = token_store.get(token)
    if not encrypted_pan:
        return jsonify({"error": "Invalid token"}), 404

    return jsonify({
        "pan": decrypt_pan(encrypted_pan)
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
