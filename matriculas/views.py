from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from alunos.models import Aluno
from .models import Matricula

def cadastrar(request):
    if request.method == 'POST':
        Matricula.objects.create(
            aluno_id=request.POST['aluno_id'],
            numero=request.POST['numero'],
            curso=request.POST['curso'],
            situacao=request.POST['situacao']
        )
        return redirect('cadastrar_matricula')

    alunos = Aluno.objects.all()
    return render(
        request,
        'matriculas/cadastrar.html',
        {'alunos': alunos}
    )

def listar(request):
    matriculas = Matricula.objects.all()
    return render(request, "matriculas/listar.html", {"matriculas": matriculas})

def pesquisar(request):
    termo = request.GET.get("q", "").strip()
    if termo:
        matriculas = Matricula.objects.filter(nome__icontains=termo)
    else:
        matriculas = Matricula.objects.all()

    return render(
        request,
        "matriculas/pesquisar.html",
        {"matriculas": matriculas, "termo": termo},
    )

def atualizar(request, id):
    matricula = get_object_or_404(Matricula, id=id)

    if request.method == "POST":
        matricula.numero = request.POST.get("numero")
        matricula.curso = request.POST.get("curso")
        matricula.data_matricula = request.POST.get("data_matricula")
        matricula.situacao = request.POST.get("situacao")
        matricula.save()
        return redirect("pesquisar_matricula")

    return render(request, "matriculas/atualizar.html", {"matricula": matricula})

def deletar(request, id):
    matricula = get_object_or_404(Matricula, id=id)

    if request.method == "POST":
        matricula.delete()
        return redirect("pesquisar_matricula")

    return render(request, "matriculas/deletar.html", {"matricula": matricula})
