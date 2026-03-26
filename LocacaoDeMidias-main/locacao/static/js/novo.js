/**
 * Módulo para as funções do formulário de locação.
 */

// array para armazenar os itens da locação
let itensLocacao = [];

// formatadores
let fmtMoeda = new Intl.NumberFormat( 
    "pt-BR", {
        style: "currency",
        currency: "BRL"
    }
);

let fmtNumero = new Intl.NumberFormat( 
    "pt-BR", {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }
);

// componentes do formulário.
let formNovaLocacao;
let hiddenItensLocacao;
let txtQuantidade;
let selectMidia;
let btnInserir;
let btnRemover;
let btnLimpar;
let selectItensLocacao;
let divTotal;
    
function iniciar() {
    
    formNovaLocacao = document.getElementById("formNovaLocacao");
    hiddenItensLocacao = document.getElementById("hiddenItensLocacao");
    selectMidia = document.getElementById("selectMidia");
    txtQuantidade = document.getElementById("txtQuantidade");
    btnInserir = document.getElementById("btnInserir");
    btnRemover = document.getElementById("btnRemover");
    btnLimpar = document.getElementById("btnLimpar");
    selectItensLocacao = document.getElementById("selectItensLocacao");
    divTotal = document.getElementById("divTotal");
    
    // ao clicar no botão inserir
    btnInserir.addEventListener("click", event => {
        
    let idMidia = selectMidia.value;
    let option = selectMidia.selectedOptions[0];
    let valorAluguel = +option.dataset.valor;
    let titulo = option.dataset.titulo;

    // A quantidade sempre será 1 para exemplares
    let quantidade = 1;
        
    // verifica se já existe o item
    let itemIgual = itensLocacao.find(item => item.idMidia === idMidia);

    if (itemIgual) {
        alert("Este exemplar já foi adicionado à locação!");
        return;
    }

    // adiciona item novo
    itensLocacao.push({
        idMidia: idMidia,
        valorAluguel: valorAluguel,
        titulo: titulo,
        quantidade: quantidade
    });

    atualizar();
});

    
    // ao clicar no botão remover
    btnRemover.addEventListener("click", event => {
        let options = selectItensLocacao.selectedOptions;
        if (options.length === 0) {
            alert("Selecione um item da locação para remover!");
        } else if (confirm("Deseja remover o(s) item(ns) da locação selecionado(s)?")) {
            for (let i = 0; i < options.length; i++) {
                for (let j = 0; j < itensLocacao.length; j++) {
                    let item = itensLocacao[j];
                    if (options[i].value === item.idMidia) {
                        itensLocacao.splice(j, 1);
                        break;
                    }
                }
            }
            atualizar();
        }
    });
    
    // ao clicar no botão limpar
    btnLimpar.addEventListener("click", event => {
        if (confirm("Deseja remover todos os itens da locação?")) {
            itensLocacao = [];
            atualizar();
        }
    });
    
    // submissão da locação
    formNovaLocacao.addEventListener("submit", event => {
        if (selectItensLocacao.options.length === 0) {
            alert("Uma locação precisa conter pelo menos um item!");
            event.preventDefault();
        }
    });
    
    txtQuantidade.addEventListener("keydown", event => {
        if (event.key === "Enter") event.preventDefault();
    });
    
}

// atualiza lista e total
function atualizar() {
    selectItensLocacao.innerHTML = "";
    let total = 0;

    itensLocacao.forEach(item => {
        let valorItem = +item.valorAluguel * +item.quantidade;
        let opt = document.createElement("option");
        
        opt.textContent = `${item.titulo} - ${fmtMoeda.format(item.valorAluguel)} x ${fmtNumero.format(item.quantidade)} = ${fmtMoeda.format(valorItem)}`;
        opt.value = item.idMidia;

        selectItensLocacao.append(opt);
        total += valorItem;
    });
    
    divTotal.textContent = "Total: " + fmtMoeda.format(total);
    hiddenItensLocacao.value = JSON.stringify(
        itensLocacao.map(item => ({
            idMidia: item.idMidia,
            quantidade: item.quantidade
        }))
    );
};

iniciar();
