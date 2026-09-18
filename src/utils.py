import os
import hashlib

def file_exists(filepath: str) -> bool:
    """Check if the provided file path exists."""
    return os.path.exists(filepath) and os.path.isfile(filepath)

def calculate_sha256(filepath: str) -> str:
    """Calculate the SHA256 integrity hash of a file."""
    if not file_exists(filepath):
        return "FILE_NOT_FOUND"
    
    sha256_hash = hashlib.sha256()
    with open(filepath, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()