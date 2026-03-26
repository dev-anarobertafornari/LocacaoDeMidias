from django.shortcuts import render, redirect, get_object_or_404
from midias.models import Ator
from .form import AtorForm


def listagem_atores(request):
    atores = Ator.objects.all().order_by('nome')
    return render(request, 'atores/listar.html', {'atores': atores})


def criar_atores(request):
    form = AtorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('listagem_atores')
    return render(request, 'atores/form.html', {'form': form})


def atualizar_atores(request, ator_id):
    ator = get_object_or_404(Ator, id=ator_id)
    form = AtorForm(request.POST or None, instance=ator)
    if form.is_valid():
        form.save()
        return redirect('listagem_atores')
    return render(request, 'atores/form.html', {'form': form})


def excluir_atores(request, ator_id):
    ator = get_object_or_404(Ator, id=ator_id)
    if request.method == 'POST':
        ator.delete()
        return redirect('listagem_atores')
    return render(request, 'atores/delete.html', {'ator': ator})
