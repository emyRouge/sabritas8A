from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Sabrita
from .serializers import SabritaSerializer
from .crypto import encrypt_payload, decrypt_payload

class SabritaViewSet(viewsets.ModelViewSet):
    queryset = Sabrita.objects.all()
    serializer_class = SabritaSerializer

    def perform_create(self, serializer):
        data = serializer.validated_data
        payload = {
            "nombre": data["nombre"],
            "marca": data["marca"],
            "sabor": data["sabor"],
            "precio": float(data["precio"]),
            "cantidad": data["cantidad"]
        }
        cifrado = encrypt_payload(payload)
        serializer.save(payload_cifrado=cifrado)

class EncryptAPIView(APIView):
    def post(self, request):
        payload = request.data
        cifrado = encrypt_payload(payload)
        return Response({"ciphertext": cifrado}, status=status.HTTP_200_OK)

class DecryptAPIView(APIView):
    def post(self, request):
        ciphertext = request.data.get("ciphertext")
        if not ciphertext:
            return Response({"error": "ciphertext requerido"}, status=400)
        plano = decrypt_payload(ciphertext)
        return Response({"plaintext": plano}, status=200)