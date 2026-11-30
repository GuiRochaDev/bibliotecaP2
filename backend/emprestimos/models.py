from django.db import models


class Emprestimo(models.Model):
    STATUS_CHOICES = [
        ('EMPRESTADO', 'Emprestado'),
        ('DEVOLVIDO', 'Devolvido'),
    ]

    data_emprestimo = models.DateField()
    data_devolucao = models.DateField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='EMPRESTADO',
    )
    leitor = models.ForeignKey(
        'leitores.Leitor',
        on_delete=models.CASCADE,
        related_name='emprestimos',
    )
    livro = models.ForeignKey(
        'livros.Livro',
        on_delete=models.CASCADE,
        related_name='emprestimos',
    )

    def __str__(self):
        return f"{self.leitor} - {self.livro} ({self.status})"