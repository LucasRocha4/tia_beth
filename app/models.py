from django.db import models
from django.contrib.auth.models import User

class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    preco = models.DecimalField(max_digits=10, decimal_places=2)
    imagem_url = models.CharField(max_length=255, blank=True, null=True) # Para guardar o emoji ou url
    categoria = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        db_table = 'produtos' # Garante que o Django use a tabela que criamos no DBeaver

    def __str__(self):
        return self.nome

class CarrinhoItem(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    produto = models.ForeignKey(Produto, on_delete=models.CASCADE)
    quantidade = models.PositiveIntegerField(default=1)
    data_criacao = models.DateTimeField(auto_now_add=True)

    def subtotal(self):
        return self.produto.preco * self.quantidade