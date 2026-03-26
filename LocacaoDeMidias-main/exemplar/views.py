from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import ProtectedError, RestrictedError

from midias.models import Exemplar
from .forms import ExemplarForm, CriarVariosExemplaresForm


# LISTAR
def listagem_exemplar(request):
    exemplares = Exemplar.objects.select_related("midia").all()
    return render(request, 'exemplar/list.html', {'exemplares': exemplares})


# CRIAR
def criar_exemplar(request):
    if request.method == "POST":
        form = ExemplarForm(request.POST)
        if form.is_valid():
            exemplar_instance = form.save(commit=False)
            exemplar_instance.disponivel = True
            exemplar_instance.save()
            return redirect("listagem_exemplar")
    else:
        form = ExemplarForm()
    return render(request, "exemplar/form.html", {"form": form, "titulo": "Novo Exemplar"})


# CRIAR VÁRIOS
def criar_varios(request):
    if request.method == "POST":
        form = CriarVariosExemplaresForm(request.POST)
        if form.is_valid():
            midia = form.cleaned_data['midia']
            quantidade = form.cleaned_data['quantidade']
            for _ in range(quantidade):
                Exemplar.objects.create(midia=midia, disponivel=True)
            return redirect("listagem_exemplar")
    else:
        form = CriarVariosExemplaresForm()
    return render(request, "exemplar/form_multiplos.html", {"form": form})


# ATUALIZAR
def atualizar_exemplar(request, pk):
    exemplar = get_object_or_404(Exemplar, pk=pk)

    if request.method == "POST":
        form = ExemplarForm(request.POST, instance=exemplar)
        if form.is_valid():
            form.save()
            return redirect("listagem_exemplar")
    else:
        form = ExemplarForm(instance=exemplar)

    return render(request, "exemplar/form.html", {"form": form, "titulo": "Editar Exemplar"})


# EXCLUIR
def excluir_exemplar(request, pk):
    exemplar = get_object_or_404(Exemplar, pk=pk)

    if request.method == "POST":
        try:
            exemplar.delete()
            messages.success(request, "Exemplar excluído com sucesso.")
            return redirect("listagem_exemplar")

        except ProtectedError:
            messages.error(request, "Este exemplar já está em uma locação e não pode ser excluído.")
            return redirect("listagem_exemplar")

        except RestrictedError:
            messages.error(request, "Este exemplar está restrito por integridade referencial.")
            return redirect("listagem_exemplar")

        except Exception as e:
            messages.error(request, f"Erro inesperado ao excluir: {str(e)}")
            return redirect("listagem_exemplar")

    return render(request, "exemplar/delete.html", {"exemplar": exemplar})
