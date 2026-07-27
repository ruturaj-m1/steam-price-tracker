import hashlib
import hmac
import os

_ITERATIONS = 200_000

def hash_password(password: str) -> tuple[str, str]:
    """Hash a plaintext password with a random salt.

    Returns (salt_hex, hash_hex) — both are stored, never the plaintext.
    """
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        _ITERATIONS,
    )
    return salt.hex(), digest.hex()


def verify_password(password: str, salt_hex: str, hash_hex: str) -> bool:
    """Check a plaintext password against a stored salt/hash pair."""
    salt = bytes.fromhex(salt_hex)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        _ITERATIONS,
    )
    return hmac.compare_digest(digest.hex(), hash_hex)