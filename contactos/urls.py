from django.urls import path
from . import views


urlpatterns = [
    path('', views.lista_contactos, name='lista'),
    path('crear/', views.crear_contacto, name='crear'),
]
 