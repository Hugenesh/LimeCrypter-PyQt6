from pathlib import Path
import hashlib, json, os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def create_integrity_manifest(path: str, output: str) -> dict:
    p = Path(path)
    data = {"file": p.name, "size": p.stat().st_size, "sha256": sha256_file(path)}
    Path(output).write_text(json.dumps(data, indent=2), encoding="utf-8")
    return data

def verify_integrity(path: str, manifest_path: str) -> tuple[bool, str]:
    expected = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    actual = sha256_file(path)
    ok = actual == expected.get("sha256")
    return ok, actual

def encrypt_asset(source: str, destination: str, key_file: str) -> None:
    key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    plaintext = Path(source).read_bytes()
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, None)
    Path(destination).write_bytes(b"LCP1" + nonce + ciphertext)
    Path(key_file).write_bytes(key)
    try: os.chmod(key_file, 0o600)
    except OSError: pass

def decrypt_asset(source: str, destination: str, key_file: str) -> None:
    blob = Path(source).read_bytes()
    if not blob.startswith(b"LCP1") or len(blob) < 32:
        raise ValueError("Unsupported or damaged encrypted asset.")
    nonce, ciphertext = blob[4:16], blob[16:]
    plaintext = AESGCM(Path(key_file).read_bytes()).decrypt(nonce, ciphertext, None)
    Path(destination).write_bytes(plaintext)
