import base64
import json
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from django.conf import settings


def get_key_iv():
    """
    Retorna key e IV como bytes desde settings.
    AES_SECRET_KEY: exactamente 16, 24 o 32 caracteres (AES-128/192/256)
    AES_IV:         exactamente 16 caracteres
    """
    key = settings.AES_SECRET_KEY.encode("utf-8")
    iv  = settings.AES_IV.encode("utf-8")
    return key, iv


def encrypt_payload(data: dict) -> str:
    """
    Recibe un dict, regresa ciphertext en base64.
    """
    key, iv = get_key_iv()
    plaintext = json.dumps(data, ensure_ascii=False).encode("utf-8")
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(pad(plaintext, 16))
    return base64.b64encode(ciphertext).decode("utf-8")


def decrypt_payload(ciphertext_b64: str) -> dict:
    """
    Recibe ciphertext en base64, regresa el dict original.
    """
    key, iv = get_key_iv()
    enc = base64.b64decode(ciphertext_b64)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(enc), 16)
    return json.loads(plaintext.decode("utf-8"))