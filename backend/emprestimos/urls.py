from django.urls import path
from .views import listar_emprestimos, listar_emprestimos_pendentes

urlpatterns = [
path('transacoes/', listar_emprestimos),
path('transacoes/pendentes/', listar_emprestimos_pendentes),
]