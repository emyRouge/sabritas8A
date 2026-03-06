from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Sabrita
from .crypto import encrypt_payload, decrypt_payload
from .renders import AESRenderer


REQUIRED_FIELDS = ["nombre", "marca", "sabor", "precio", "cantidad"]


def validate_payload(payload: dict):
    """Valida que el payload descifrado tenga todos los campos requeridos."""
    missing = [k for k in REQUIRED_FIELDS if k not in payload]
    return missing


# LIST  GET /api/sabritas/
class SabritaListAPIView(APIView):
    """
    Devuelve la lista de sabritas.
    La respuesta sale CIFRADA gracias al AESRenderer.
    El front la descifra con AES (Web Crypto API).
    """
    renderer_classes = [AESRenderer]

    def get(self, request):
        items = Sabrita.objects.all().order_by("-id")
        data = []

        for it in items:
            if it.payload_cifrado:
                try:
                    plain = decrypt_payload(it.payload_cifrado)
                except Exception:
                    plain = {"error": "No se pudo descifrar"}
            else:
                plain = {}

            data.append({
                "id": it.id,
                "nombre":   plain.get("nombre"),
                "marca":    plain.get("marca"),
                "sabor":    plain.get("sabor"),
                "precio":   plain.get("precio"),
                "cantidad": plain.get("cantidad"),
            })

        return Response(data, status=status.HTTP_200_OK)


# CREATE  POST /api/sabritas/
class SabritaCreateAPIView(APIView):
    """
    Recibe { "ciphertext": "base64..." } cifrado desde el front.
    Descifra, valida, guarda en BD y responde cifrado.
    """
    renderer_classes = [AESRenderer]

    def post(self, request):
        ciphertext = request.data.get("ciphertext")
        if not ciphertext:
            return Response({"error": "ciphertext requerido"}, status=400)

        try:
            payload = decrypt_payload(ciphertext)
        except Exception:
            return Response({"error": "No se pudo descifrar el ciphertext"}, status=400)

        missing = validate_payload(payload)
        if missing:
            return Response({"error": f"Faltan campos: {missing}"}, status=400)

        Sabrita.objects.create(
            nombre=payload["nombre"],
            marca=payload["marca"],
            sabor=payload["sabor"],
            precio=payload["precio"],
            cantidad=payload["cantidad"],
            payload_cifrado=ciphertext,
        )

        return Response({"message": "Sabrita creada correctamente"}, status=201)


# UPDATE  PUT /api/sabritas/<pk>/
class SabritaUpdateAPIView(APIView):
    """
    Recibe { "ciphertext": "base64..." } cifrado desde el front.
    Descifra, valida, actualiza el registro y responde cifrado.
    """
    renderer_classes = [AESRenderer]

    def put(self, request, pk):
        try:
            obj = Sabrita.objects.get(pk=pk)
        except Sabrita.DoesNotExist:
            return Response({"error": "Sabrita no encontrada"}, status=404)

        ciphertext = request.data.get("ciphertext")
        if not ciphertext:
            return Response({"error": "ciphertext requerido"}, status=400)

        try:
            payload = decrypt_payload(ciphertext)
        except Exception:
            return Response({"error": "No se pudo descifrar el ciphertext"}, status=400)

        missing = validate_payload(payload)
        if missing:
            return Response({"error": f"Faltan campos: {missing}"}, status=400)

        obj.nombre         = payload["nombre"]
        obj.marca          = payload["marca"]
        obj.sabor          = payload["sabor"]
        obj.precio         = payload["precio"]
        obj.cantidad       = payload["cantidad"]
        obj.payload_cifrado = ciphertext
        obj.save()

        return Response({"message": "Sabrita actualizada correctamente"}, status=200)


# DELETE  DELETE /api/sabritas/<pk>/
class SabritaDeleteAPIView(APIView):
    """
    Elimina un registro por pk. Responde cifrado.
    """
    renderer_classes = [AESRenderer]

    def delete(self, request, pk):
        try:
            obj = Sabrita.objects.get(pk=pk)
        except Sabrita.DoesNotExist:
            return Response({"error": "Sabrita no encontrada"}, status=404)

        obj.delete()
        return Response({"message": "Sabrita eliminada correctamente"}, status=200)