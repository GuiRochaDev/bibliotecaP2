from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Livro
from .serializers import LivroSerializer

@api_view(['GET'])
def listar_livros(request):
    livros = Livro.objects.all()
    serializer = LivroSerializer(livros, many=True)
    return Response(serializer.data)
