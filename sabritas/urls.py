from django.urls import path
from .views import (
    SabritaListAPIView,
    SabritaCreateAPIView,
    SabritaUpdateAPIView,
    SabritaDeleteAPIView,
)

urlpatterns = [
    path("api/sabritas/", SabritaListAPIView.as_view(), name="sabrita_list"),
    path("api/sabritas/create/", SabritaCreateAPIView.as_view(), name="sabrita_create"),
    path("api/sabritas/<int:pk>/", SabritaUpdateAPIView.as_view(), name="sabrita_update"),
    path("api/sabritas/<int:pk>/delete/", SabritaDeleteAPIView.as_view(), name="sabrita_delete"),
]