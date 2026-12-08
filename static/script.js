const API = "/api";
const CATEGORIAS = ["Alimentação", "Transporte", "Moradia", "Lazer", "Saúde", "Outros"];

const campoMes = document.getElementById("mes");
const campoTotal = document.getElementById("total");
const campoTotalFixos = document.getElementById("total-fixos");
const campoTotalUsuais = document.getElementById("total-usuais");
const resumoMes = document.getElementById("resumo-mes");

const formularioRenda = document.getElementById("form-renda");
const campoRenda = document.getElementById("renda");
const cartaoSobra = document.getElementById("cartao-sobra");
const campoSobra = document.getElementById("sobra");

const formularioFixo = document.getElementById("form-fixo");
const campoDescricaoFixo = document.getElementById("descricao-fixo");
const campoValorFixo = document.getElementById("valor-fixo");
const campoCategoriaFixo = document.getElementById("categoria-fixo");
const campoDiaFixo = document.getElementById("dia-fixo");
const listaFixos = document.getElementById("lista-fixos");

const formulario = document.getElementById("form-gasto");
const campoDescricao = document.getElementById("descricao");
const campoValor = document.getElementById("valor");
const campoCategoria = document.getElementById("categoria");
const campoData = document.getElementById("data");
const botaoSalvar = document.getElementById("botao-salvar");
const botaoCancelar = document.getElementById("botao-cancelar");
const listaGastos = document.getElementById("lista-gastos");

let idEmEdicao = null;


function formatarDinheiro(valor) {
    return valor.toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}

function formatarData(dataIso) {
    const [ano, mes, dia] = dataIso.split("-");
    return `${dia}/${mes}/${ano}`;
}

function dataDeHoje() {
    const hoje = new Date();
    const ano = hoje.getFullYear();
    const mes = String(hoje.getMonth() + 1).padStart(2, "0");
    const dia = String(hoje.getDate()).padStart(2, "0");
    return `${ano}-${mes}-${dia}`;
}

function mesAtual() {
    return dataDeHoje().slice(0, 7);
}

function preencherCategorias() {
    for (const select of [campoCategoria, campoCategoriaFixo]) {
        for (const nome of CATEGORIAS) {
            const opcao = document.createElement("option");
            opcao.value = nome;
            opcao.textContent = nome;
            select.appendChild(opcao);
        }
    }
}


function criarCelula(texto) {
    const celula = document.createElement("td");
    celula.textContent = texto;
    return celula;
}

function criarBotao(texto, classe, aoClicar) {
    const botao = document.createElement("button");
    botao.textContent = texto;
    botao.className = classe;
    botao.addEventListener("click", aoClicar);
    return botao;
}

function criarMensagemVazia(texto) {
    const item = document.createElement("li");
    item.className = "vazio";
    item.textContent = texto;
    return item;
}

function criarLinhaVazia(texto, colunas) {
    const linha = document.createElement("tr");
    const celula = criarCelula(texto);
    celula.colSpan = colunas;
    celula.className = "vazio";
    linha.appendChild(celula);
    return linha;
}

function criarItem(titulo, detalhe, valor, botoes) {
    const item = document.createElement("li");
    item.className = "item";

    const nome = document.createElement("span");
    nome.className = "item-nome";
    nome.textContent = titulo;

    const quantia = document.createElement("span");
    quantia.className = "item-valor";
    quantia.textContent = formatarDinheiro(valor);

    const meta = document.createElement("span");
    meta.className = "item-meta";
    meta.textContent = detalhe;

    const acoes = document.createElement("div");
    acoes.className = "item-acoes";
    acoes.append(...botoes);

    item.append(nome, quantia, meta, acoes);
    return item;
}


function mostrarGastos(gastos) {
    listaGastos.innerHTML = "";

    if (gastos.length === 0) {
        listaGastos.appendChild(criarMensagemVazia("Nenhum gasto neste mês."));
        return;
    }

    for (const gasto of gastos) {
        const botoes = [
            criarBotao("Editar", "mini cinza", () => iniciarEdicao(gasto)),
            criarBotao("Excluir", "mini vermelho", () => excluirGasto(gasto.id)),
        ];
        const detalhe = `${gasto.categoria} · ${formatarData(gasto.data)}`;
        listaGastos.appendChild(criarItem(gasto.descricao, detalhe, gasto.valor, botoes));
    }
}

function mostrarFixos(fixos) {
    listaFixos.innerHTML = "";

    if (fixos.length === 0) {
        listaFixos.appendChild(criarMensagemVazia("Nenhum gasto fixo cadastrado."));
        return;
    }

    for (const fixo of fixos) {
        const botoes = [
            criarBotao("Excluir", "mini vermelho", () => excluirFixo(fixo.id)),
        ];
        const detalhe = `${fixo.categoria} · vence dia ${fixo.dia_vencimento}`;
        listaFixos.appendChild(criarItem(fixo.descricao, detalhe, fixo.valor, botoes));
    }
}

function mostrarResumo(resumo) {
    resumoMes.innerHTML = "";

    let totalFixos = 0;
    let totalUsuais = 0;
    let totalGeral = 0;

    for (const item of resumo) {
        totalFixos += item.fixos;
        totalUsuais += item.usuais;
        totalGeral += item.total;

        const linha = document.createElement("tr");
        linha.appendChild(criarCelula(item.categoria));
        linha.appendChild(criarCelula(formatarDinheiro(item.fixos)));
        linha.appendChild(criarCelula(formatarDinheiro(item.usuais)));
        linha.appendChild(criarCelula(formatarDinheiro(item.total)));
        resumoMes.appendChild(linha);
    }

    if (resumo.length === 0) {
        resumoMes.appendChild(criarLinhaVazia("Nenhum gasto neste mês.", 4));
    } else {
        const linhaTotal = document.createElement("tr");
        linhaTotal.className = "linha-total";
        linhaTotal.appendChild(criarCelula("Total"));
        linhaTotal.appendChild(criarCelula(formatarDinheiro(totalFixos)));
        linhaTotal.appendChild(criarCelula(formatarDinheiro(totalUsuais)));
        linhaTotal.appendChild(criarCelula(formatarDinheiro(totalGeral)));
        resumoMes.appendChild(linhaTotal);
    }

    campoTotal.textContent = formatarDinheiro(totalGeral);
    campoTotalFixos.textContent = formatarDinheiro(totalFixos);
    campoTotalUsuais.textContent = formatarDinheiro(totalUsuais);

    return totalGeral;
}

function mostrarRenda(renda, totalGastos) {
    campoRenda.value = renda > 0 ? renda : "";

    if (renda > 0) {
        const sobra = Math.round((renda - totalGastos) * 100) / 100 || 0;
        campoSobra.textContent = formatarDinheiro(sobra);
        cartaoSobra.classList.toggle("negativa", sobra < 0);
    } else {
        campoSobra.textContent = "—";
        cartaoSobra.classList.remove("negativa");
    }
}


async function buscarJson(url) {
    const resposta = await fetch(url);
    if (!resposta.ok) {
        throw new Error("Erro ao buscar dados");
    }
    return resposta.json();
}

async function carregarTudo() {
    if (!campoMes.value) {
        campoMes.value = mesAtual();
    }
    const mes = campoMes.value;

    try {
        const [gastos, fixos, resumo, renda] = await Promise.all([
            buscarJson(`${API}/gastos?mes=${mes}`),
            buscarJson(`${API}/fixos`),
            buscarJson(`${API}/resumo?mes=${mes}`),
            buscarJson(`${API}/renda?mes=${mes}`),
        ]);
        mostrarGastos(gastos);
        mostrarFixos(fixos);
        const totalGeral = mostrarResumo(resumo);
        mostrarRenda(renda.valor, totalGeral);
    } catch (erro) {
        alert("Não foi possível carregar os dados. O servidor está ligado?");
    }
}


function limparFormulario() {
    formulario.reset();
    campoData.value = dataDeHoje();
    idEmEdicao = null;
    botaoSalvar.textContent = "Adicionar gasto";
    botaoCancelar.hidden = true;
}

function iniciarEdicao(gasto) {
    idEmEdicao = gasto.id;
    campoDescricao.value = gasto.descricao;
    campoValor.value = gasto.valor;
    campoCategoria.value = gasto.categoria;
    campoData.value = gasto.data;
    botaoSalvar.textContent = "Salvar alterações";
    botaoCancelar.hidden = false;
    campoDescricao.focus();
}

async function excluirGasto(id) {
    if (!confirm("Deseja realmente excluir este gasto?")) {
        return;
    }

    try {
        const resposta = await fetch(`${API}/gastos/${id}`, { method: "DELETE" });

        if (!resposta.ok) {
            alert("Não foi possível excluir o gasto.");
            return;
        }

        if (idEmEdicao === id) {
            limparFormulario();
        }
        carregarTudo();
    } catch (erro) {
        alert("Erro de conexão com o servidor.");
    }
}

async function excluirFixo(id) {
    if (!confirm("Deseja realmente excluir este gasto fixo?")) {
        return;
    }

    try {
        const resposta = await fetch(`${API}/fixos/${id}`, { method: "DELETE" });

        if (!resposta.ok) {
            alert("Não foi possível excluir o gasto fixo.");
            return;
        }

        carregarTudo();
    } catch (erro) {
        alert("Erro de conexão com o servidor.");
    }
}


formulario.addEventListener("submit", async (evento) => {
    evento.preventDefault();

    const gasto = {
        descricao: campoDescricao.value,
        valor: Number(campoValor.value),
        categoria: campoCategoria.value,
        data: campoData.value,
    };

    const url = idEmEdicao === null ? `${API}/gastos` : `${API}/gastos/${idEmEdicao}`;
    const metodo = idEmEdicao === null ? "POST" : "PUT";

    try {
        const resposta = await fetch(url, {
            method: metodo,
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(gasto),
        });

        if (!resposta.ok) {
            const erro = await resposta.json();
            alert(erro.erro || "Não foi possível salvar o gasto.");
            return;
        }

        limparFormulario();
        campoMes.value = gasto.data.slice(0, 7);
        carregarTudo();
    } catch (erro) {
        alert("Erro de conexão com o servidor.");
    }
});

formularioFixo.addEventListener("submit", async (evento) => {
    evento.preventDefault();

    const fixo = {
        descricao: campoDescricaoFixo.value,
        valor: Number(campoValorFixo.value),
        categoria: campoCategoriaFixo.value,
        dia_vencimento: Number(campoDiaFixo.value),
    };

    try {
        const resposta = await fetch(`${API}/fixos`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(fixo),
        });

        if (!resposta.ok) {
            const erro = await resposta.json();
            alert(erro.erro || "Não foi possível salvar o gasto fixo.");
            return;
        }

        formularioFixo.reset();
        carregarTudo();
    } catch (erro) {
        alert("Erro de conexão com o servidor.");
    }
});

formularioRenda.addEventListener("submit", async (evento) => {
    evento.preventDefault();

    const dados = {
        mes: campoMes.value || mesAtual(),
        valor: Number(campoRenda.value || 0),
    };

    try {
        const resposta = await fetch(`${API}/renda`, {
            method: "PUT",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(dados),
        });

        if (!resposta.ok) {
            const erro = await resposta.json();
            alert(erro.erro || "Não foi possível salvar a renda.");
            return;
        }

        carregarTudo();
    } catch (erro) {
        alert("Erro de conexão com o servidor.");
    }
});

botaoCancelar.addEventListener("click", limparFormulario);
campoMes.addEventListener("change", carregarTudo);


preencherCategorias();
limparFormulario();
campoMes.value = mesAtual();
carregarTudo();