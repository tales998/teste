from django.shortcuts import render, redirect, get_object_or_404
from professor.models import Professor
from .models import Disciplina

def cadastrar(request):
    if request.method == 'POST':
        Disciplina.objects.create(
            professor_id=request.POST['professor_id'],
            nome=request.POST['nome'],
            codigo_disciplina=request.POST['cod_disciplina'],
            carga_horaria=request.POST['ch']
        )
        return redirect('cadastrar_disciplinas')

    professores = Professor.objects.all()
    return render(
        request,
        'disciplinas/cadastrar.html',
        {'professores': professores}
    )

def listar(request):
    disciplinas = Disciplina.objects.all()
    return render(request, "disciplinas/listar.html", {"disciplinas": disciplinas})

def pesquisar(request):
    termo = request.GET.get("q", "").strip()
    if termo:
        disciplinas = Disciplina.objects.filter(nome__icontains=termo)
    else:
        disciplinas = Disciplina.objects.all()

    return render(
        request,
        "disciplinas/pesquisar.html",
        {"disciplinas": disciplinas, "termo": termo},
    )

def atualizar(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)

    if request.method == "POST":
        disciplina.nome = request.POST.get("nome")
        disciplina.codigo_disciplina = request.POST.get("cod_disciplina")
        disciplina.carga_horaria = request.POST.get("ch")
        disciplina.professor_id = request.POST.get("professor_id")
        disciplina.save()
        return redirect("pesquisar_disciplinas")

    professores = Professor.objects.all()

    return render(request, "disciplinas/atualizar.html", {"disciplina": disciplina, "professores" : professores})

def deletar(request, id):
    disciplina = get_object_or_404(Disciplina, id=id)

    if request.method == "POST":
        disciplina.delete()
        return redirect("pesquisar_disciplinas")

    return render(request, "disciplinas/deletar.html", {"disciplina": disciplina})
