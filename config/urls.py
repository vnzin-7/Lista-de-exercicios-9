# config/urls.py

from django.contrib import admin
from django.urls import path, include  # <-- O 'include' é crucial para Apps

urlpatterns = [
    # Rota para a interface de administração
    path('admin/', admin.site.urls),
    
    # Rota que inclui todas as rotas definidas no seu app 'core'
    # path('', ...) significa que as rotas do core começarão logo após o domínio.
    path('', include('core.urls')), 
]