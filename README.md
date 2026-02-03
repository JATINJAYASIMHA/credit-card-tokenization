🔐 Secure Credit Card Tokenization & Encryption Service

This project implements a secure credit card (PAN) encryption and tokenization service using Python and Flask, designed to demonstrate best practices in secure data handling, encryption, and API-based access control. The system ensures that raw credit card numbers are never persisted and are exposed only in a masked or encrypted form, aligning with PCI-DSS security principles.

🚀 Key Features

Strong Encryption: Uses symmetric encryption (Fernet / AES-256) to securely encrypt credit card numbers.

Tokenization: Generates a random, non-guessable token (UUID) for each encrypted PAN, similar to real-world payment gateways.

PAN Masking: Displays only the last four digits of the credit card number (XXXX-XXXX-XXXX-1234).

No Plaintext Storage: Raw PAN data is never written to disk or logs and exists only in memory.

REST API: Flask-based API endpoints for secure token generation and controlled decryption.

Security-Aware Design: Secrets and virtual environments are excluded from version control using .gitignore.

🧩 Architecture Overview

A client submits a credit card number (PAN) via a REST API.

The PAN is encrypted in memory using a symmetric encryption key.

A unique token is generated and mapped to the encrypted PAN.

Only the token and masked PAN are returned to the client.

Decryption is permitted only through token-based access (demo purpose).

🌐 API Endpoints

POST /tokenize
Accepts a credit card number and returns a token and masked PAN.

GET /decrypt/<token>
Returns the decrypted PAN associated with a valid token (for demonstration purposes only).

🔒 Security Considerations

Encryption keys are handled separately and never committed to source control.

Credit card numbers are never stored in plaintext.

The project follows defense-in-depth principles and models real-world payment tokenization systems.

Designed for educational and demonstration purposes, not for production payment processing.

🛠️ Technologies Used

Python 3

Flask

Cryptography (Fernet / AES)

UUID-based tokenization

Kali Linux (development environment)

📌 Use Case

This project is suitable for demonstrating:

Secure application development practices

Encryption and tokenization concepts

REST API security fundamentals

PCI-DSS–aligned handling of sensitive data
