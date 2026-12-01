from django.http import JsonResponse
from .models import Emprestimo

def listar_emprestimos(request):
    emprestimo = Emprestimo.objects.all().values('id','data_emprestimo', 'data_devolucao', 'status','leitor', 'livros')
    return JsonResponse(list(emprestimo), safe=False)

from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Emprestimo
from .serializers import EmprestimoSerializer

@api_view(['GET'])
def listar_emprestimos(request):
    emprestimos = Emprestimo.objects.all()
    serializer = EmprestimoSerializer(emprestimos, many=True)
    return Response(serializer.data)

@api_view(['GET'])
def listar_emprestimos_pendentes(request):
    emprestimos = Emprestimo.objects.filter(status='PENDENTE')
    serializer = EmprestimoSerializer(emprestimos, many=True)
    return Response(serializer.data)
