# core/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # path('download/./', views.download, name='download')
    # Corrigido: Captura nome_arquivo, um ponto fixo, e a extensao.
    path(
        'download/<str:nome_arquivo>.<str:extensao>/', 
        views.download, 
        name='download'
    ),
]