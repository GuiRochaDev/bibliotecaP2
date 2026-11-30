from django.http import JsonResponse
from .models import Leitor

def listar_leitores(request):
    leitores = Leitor.objects.all().values('id','nome', 'email', 'data_cadastro')
    return JsonResponse(list(leitores), safe=False)