from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Leitor
from .serializers import LeitorSerializer

@api_view(['GET'])
def listar_leitores(request):
    leitores = Leitor.objects.all()
    serializer = LeitorSerializer(leitores, many=True)
    return Response(serializer.data)