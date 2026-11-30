from django.http import JsonResponse
from .models import Emprestimo

def listar_emprestimos(request):
    emprestimo = Emprestimo.objects.all().values('id','data_emprestimo', 'data_devolucao', 'status','leitor', 'livros')
    return JsonResponse(list(emprestimo), safe=False)
