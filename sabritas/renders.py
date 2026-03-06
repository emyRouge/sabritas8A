import json
import base64
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad
from rest_framework.renderers import BaseRenderer
from django.conf import settings


class AESRenderer(BaseRenderer):
    """
    Renderer personalizado que cifra TODA respuesta antes de salir del servidor.
    El front recibe siempre: { "ciphertext": "base64..." }
    """
    media_type = "application/json"
    format = "json"

    def render(self, data, media_type=None, renderer_context=None):
        key = settings.AES_SECRET_KEY.encode("utf-8")
        iv  = settings.AES_IV.encode("utf-8")

        plaintext = json.dumps(data, ensure_ascii=False).encode("utf-8")
        cipher = AES.new(key, AES.MODE_CBC, iv)
        ciphertext = cipher.encrypt(pad(plaintext, 16))
        ciphertext_b64 = base64.b64encode(ciphertext).decode("utf-8")

        return json.dumps({"ciphertext": ciphertext_b64})