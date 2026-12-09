from django.db import models
from alunos.models import Aluno
from disciplinas.models import Disciplina

class Matricula(models.Model):
    aluno = models.ForeignKey(
        Aluno,
        on_delete= models.CASCADE
    )
    disciplina = models.ForeignKey(
        Disciplina,
        on_delete= models.CASCADE,
        null= True,
        blank= True
    )
    numero = models.CharField(max_length=20, unique=True)
    curso = models.CharField(max_length=100)
    data_matricula = models.DateField(auto_now_add=True)
    situacao = models.CharField(max_length=20)

    def __str__(self):
        return self.numero