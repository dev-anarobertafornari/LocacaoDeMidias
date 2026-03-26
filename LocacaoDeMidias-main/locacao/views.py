import json
from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from midias.models import Locacao, ItemLocacao, Cliente, Exemplar, Midia
from django.db.models import F

def locacao_listagem(request):
    locacoes = Locacao.objects.all()
    return render(request, 'locacoes/list.html', {'locacoes': locacoes})

@transaction.atomic
def locacao_criar(request):
    clientes = Cliente.objects.all()
    exemplares_disponiveis = Exemplar.objects.filter(disponivel=True).select_related('midia') 

    if request.method == 'POST':
        cliente_id = request.POST.get('cliente')
        data_inicio = request.POST.get('data_inicio')
        data_fim = request.POST.get('data_fim')
        itens = request.POST.get('itens') 
        
        if not (cliente_id and data_inicio and data_fim and itens):
            return redirect('locacao_cr') 
        
        try:
            itens = json.loads(itens)
        except json.JSONDecodeError:
            return render(request, 'locacoes/form.html', {'clientes': clientes, 'erro_msg': 'Formato de itens inválido.'})
        
        try:
            loc = Locacao.objects.create(
                data_inicio=data_inicio,
                data_fim=data_fim,
                cancelada=False,
                cliente_id=cliente_id
            )

            exemplares_para_atualizar = []
            
            for item in itens:
                midia_id = item.get('idMidia')
                quantidade_desejada = item.get('quantidade')

                if midia_id and quantidade_desejada:
                    
                    try:
                        midia_id = int(midia_id)
                        quantidade_desejada = int(quantidade_desejada)
                    except ValueError:
                        print(f"ATENÇÃO: ID ou Quantidade inválida. Item ignorado.")
                        continue
                        
                    midia = Midia.objects.select_related('classificacao_interna').get(pk=midia_id)
                    valor = midia.classificacao_interna.valor_aluguel
                    
                    exemplares_disponiveis = Exemplar.objects.select_for_update().filter(
                        midia_id=midia_id,
                        disponivel=True
                    ).order_by('codigo_interno')[:quantidade_desejada] 

                    if len(exemplares_disponiveis) < quantidade_desejada:
                        raise Exception(f"Falta de Estoque: Apenas {len(exemplares_disponiveis)} de {quantidade_desejada} exemplares de '{midia.titulo}' estão disponíveis.")
                    
                    for exemplar in exemplares_disponiveis:
                        ItemLocacao.objects.create(
                            locacao=loc,
                            exemplar=exemplar,
                            valor=valor
                        )
                        exemplares_para_atualizar.append(exemplar.codigo_interno) 
                    
            Exemplar.objects.filter(codigo_interno__in=exemplares_para_atualizar).update(disponivel=False)

            return redirect('locacao_listagem')
        
        except Exception as e:
            print(f"FALHA CRÍTICA NA LOCAÇÃO: {e}")
            return render(request, 'locacoes/form.html', {
                'clientes': clientes,
                'exemplares': exemplares_disponiveis,
                'erro_msg': str(e)
            })

    return render(request, 'locacoes/form.html', {
        'clientes': clientes,
        'exemplares': exemplares_disponiveis
    })

# --------------------------------------------------------------------------------

@transaction.atomic
def locacao_cancelar(request, pk):
    locacao = get_object_or_404(Locacao, pk=pk)
    

    if request.method == 'POST':
        if locacao.cancelada:
            return redirect('locacao_listagem')

        try:
            item_locacoes = ItemLocacao.objects.filter(locacao=locacao)
            exemplar_ids = item_locacoes.values_list('exemplar__codigo_interno', flat=True)
            Exemplar.objects.filter(codigo_interno__in=exemplar_ids).update(disponivel=True)

            locacao.cancelada = True
            locacao.save()
            
            return redirect('locacao_listagem')
        
        except Exception as e:
            print(f"ERRO ao cancelar Locação {pk}: {e}")
            return redirect('locacao_listagem')
    return render(request, 'locacoes/cancel.html', {'locacao': locacao})