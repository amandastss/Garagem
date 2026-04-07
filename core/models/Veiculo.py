from django.db import models


class Veiculo(models.Model):
    ano = models.IntegerField(null=True, default=0)
    preco = models.DecimalField(max_digits=7, decimal_places=2, null=True, default=0)

    modelo = models.ForeignKey('core.Modelo', on_delete=models.CASCADE)
    cor = models.ForeignKey('core.Cor', on_delete=models.CASCADE)
    acessorios = models.ManyToManyField(
        'core.Acessorio',
        blank=True,
        related_name='veiculos'
    )

    def __str__(self):
        return f"{self.id} - {self.modelo} - {self.cor} - {self.ano}"
