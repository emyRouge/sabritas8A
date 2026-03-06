from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Sabrita
from rest_framework import generics
from .serializers_secure import SecureCreateSerializer
from .serializers import SabritaSerializer
from .crypto import encrypt_payload, decrypt_payload
class SecureSabritaCreateAPIView(APIView):
    """
    Recibe SOLO ciphertext (payload cifrado desde el FRONT),
    lo descifra en backend, valida campos, guarda y responde.
    """
    def post(self, request):
        s = SecureCreateSerializer(data=request.data)
        s.is_valid(raise_exception=True)

        ciphertext = s.validated_data["ciphertext"]

        try:
            payload = decrypt_payload(ciphertext)  # dict
        except Exception:
            return Response({"error": "ciphertext inválido o no se pudo descifrar"}, status=400)

        # Validación mínima (campos obligatorios)
        required = ["nombre", "marca", "sabor", "precio", "cantidad"]
        missing = [k for k in required if k not in payload]
        if missing:
            return Response({"error": f"Faltan campos: {missing}"}, status=400)

        # Crear en BD
        obj = Sabrita.objects.create(
            nombre=payload["nombre"],
            marca=payload["marca"],
            sabor=payload["sabor"],
            precio=payload["precio"],
            cantidad=payload["cantidad"],
            payload_cifrado=ciphertext,  # guardamos exactamente lo que viajó cifrado
        )

        return Response({
            "message": "Sabrita creada desde payload cifrado",
            "sabrita": SabritaSerializer(obj).data
        }, status=201)
        class SecureSabritaListAPIView(APIView):
    """
    Devuelve una lista donde el backend descifra payload_cifrado
    y regresa los datos listos para el FRONT.
    """
    def get(self, request):
        items = Sabrita.objects.all().order_by("-id")
        out = []

        for it in items:
            if it.payload_cifrado:
                try:
                    decrypted = decrypt_payload(it.payload_cifrado)
                except Exception:
                    decrypted = {"error": "No se pudo descifrar payload_cifrado"}
            else:
                decrypted = None

            out.append({
                "id": it.id,
                "ciphertext": it.payload_cifrado,
                "plaintext": decrypted
            })

        return Response(out, status=200)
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