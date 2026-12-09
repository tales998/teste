from django.db import models
from professor.models import Professor

class Disciplina(models.Model):
    professor= models.ForeignKey(
        Professor,
        on_delete=models.CASCADE
    )
    nome = models.CharField(max_length=50)
    codigo_disciplina = models.CharField(max_length=10 , unique= True)
    carga_horaria = models.PositiveIntegerField()

    def __str__(self):
        return self.nome