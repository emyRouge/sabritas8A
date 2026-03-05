import json
from cryptography.fernet import Fernet
from django.conf import settings

def get_fernet():
    return Fernet(settings.FERNET_KEY.encode())

def encrypt_payload(data):
    f = get_fernet()
    raw = json.dumps(data, ensure_ascii=False).encode("utf-8")
    return f.encrypt(raw).decode("utf-8")

def decrypt_payload(token):
    f = get_fernet()
    raw = f.decrypt(token.encode("utf-8"))
    return json.loads(raw.decode("utf-8"))