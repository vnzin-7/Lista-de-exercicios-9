# core/views.py

from django.http import HttpResponse

def download(request, nome_arquivo, extensao):
    """
    Recebe o nome do arquivo e a extensão separadamente e exibe uma mensagem.
    """
    
    # Monta o nome completo do arquivo para exibição
    nome_completo = f"{nome_arquivo}.{extensao}"
    
    # Lógica de exibição simples
    mensagem = f"Baixando: {nome_completo}"
    
    # Em uma aplicação real, você faria a validação de segurança
    # e enviaria o arquivo binário com um cabeçalho Content-Disposition.
    
    return HttpResponse(f"<h1>{mensagem}</h1>")