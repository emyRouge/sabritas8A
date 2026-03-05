from django.contrib import admin
from django.urls import path, include
from core import views as core

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', core.index, name='index'),
    path('onepage/', core.one_page, name='one_page'),
    path('', include('sabritas.urls')),
]