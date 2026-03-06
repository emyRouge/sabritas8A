
from django.urls import path, include
from .views import SecureSabritaCreateAPIView, SecureSabritaListAPIView
from rest_framework.routers import DefaultRouter
from .views import SabritaViewSet, EncryptAPIView, DecryptAPIView

router = DefaultRouter()
router.register(r'sabritas', SabritaViewSet, basename='sabrita')

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/encrypt/', EncryptAPIView.as_view(), name='encrypt'),
    path('api/decrypt/', DecryptAPIView.as_view(), name='decrypt'),

    #Nuevos endpoints para “viaje cifrado desde el front”
    path('api/secure/sabritas/', SecureSabritaCreateAPIView.as_view(), name='secure_create'),
    path('api/secure/sabritas/list/', SecureSabritaListAPIView.as_view(), name='secure_list'),
]