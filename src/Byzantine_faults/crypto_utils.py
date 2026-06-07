import hashlib
import hmac

# Shared secret key (for demo purposes)
SECRET_KEY = b"pbft_secret_key"


def sign_message(message):
    """
    Create a digital signature for a message.
    """
    signature = hmac.new(
        SECRET_KEY,
        message.encode(),
        hashlib.sha256
    ).hexdigest()

    return signature


def verify_signature(message, signature):
    """
    Verify the signature of a message.
    """
    expected_signature = hmac.new(
        SECRET_KEY,
        message.encode(),
        hashlib.sha256
    ).hexdigest()

    return hmac.compare_digest(
        signature,
        expected_signature
    )


# --------------------------
# Demo
# --------------------------

message = "Transfer Rs 100"

signature = sign_message(message)

print("Original Message :", message)
print("Digital Signature:", signature)

is_valid = verify_signature(message, signature)

print("\nSignature Valid?", is_valid)

# Tampered message
tampered_message = "Transfer Rs 1000"

is_valid_tampered = verify_signature(
    tampered_message,
    signature
)

print("\nTampered Message :", tampered_message)
print("Signature Valid?", is_valid_tampered)