from django.shortcuts import render, redirect, get_object_or_404
from .models import Midia
from .forms import MidiaForm

def listagem_midias(request):
    midias = Midia.objects.all()
    return render(request, 'midias/list.html', {'midias': midias})


def criar_midias(request):
    form = MidiaForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('listagem_midias')
    return render(request, 'midias/form.html', {'form': form})


def atualizar_midias(request, pk):
    midia = get_object_or_404(Midia, pk=pk)
    form = MidiaForm(request.POST or None, instance=midia)
    if form.is_valid():
        form.save()
        return redirect('listagem_midias')
    return render(request, 'midias/form.html', {'form': form})


def excluir_midias(request, pk):
    midia = get_object_or_404(Midia, pk=pk)
    if request.method == 'POST':
        midia.delete()
        return redirect('listagem_midias')
    return render(request, 'midias/delete.html', {'midia': midia})
