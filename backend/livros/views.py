from django.http import JsonResponse
from .models import Livros

def listar_livros(request):
    livros = Livros.objects.all().values('id','titulo', 'autor', 'genero', 'ano_publicacao')
    return JsonResponse(list(livros), safe=False)
