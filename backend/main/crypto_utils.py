import os
from pathlib import Path
from base64 import b64decode, b64encode
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

from Crypto.PublicKey import RSA
from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Util.Padding import pad, unpad
from Crypto.Hash import SHA256


def load_public_key():
    base_dir = Path(__file__).resolve().parent.parent
    path = base_dir / "keys" / "public_key.pem"
    try:
        with path.open("r") as f:
            return f.read()
    except:
        return None
    
def load_private_key():
    base_dir = Path(__file__).resolve().parent.parent
    path = base_dir / "keys" / "private_key.pem"

    try:
        with open(path, 'rb') as key_file:
            return RSA.import_key(key_file.read())
    except:
        return None

PRIVATE_KEY = load_private_key()

def decrypt_with_rsa(key):
    
    rsa_cipher = PKCS1_OAEP.new(PRIVATE_KEY, hashAlgo=SHA256) # RSA decrypter
    
    encrypted_bytes_key = b64decode(key) # b64string to bytes
    
    decrypted_key = rsa_cipher.decrypt(encrypted_bytes_key)

    return decrypted_key

def decrypt_with_aes(data, key, iv):

    aes_cipher = AES.new(key=key, mode=AES.MODE_CBC, iv=iv) # AES decrypter
    
    ciphertext = b64decode(data) # convert encoded payload from b64string to bytes
    
    decrypted_ciphertext = aes_cipher.decrypt(ciphertext)

    decrypted_payload = unpad(decrypted_ciphertext, AES.block_size) # remove extra bytes (required by AES-CBE method) = blocksize 16

    return decrypted_payload

def encrypt_aes(response, key: bytes, iv: bytes) -> str:

    if isinstance(response, str):
        response = response.encode('utf-8') # convert string to bytes

    padded_data = pad(response, block_size=AES.block_size) # add padding for *16 bytes

    aes_cipher = AES.new(key=key, iv=iv, mode=AES.MODE_CBC)

    encrypted_data = aes_cipher.encrypt(padded_data)

    return encrypted_data.hex() # hexadecimal str for AESCBE method
