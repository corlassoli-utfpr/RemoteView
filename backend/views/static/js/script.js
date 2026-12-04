const campoIp = document.getElementById("ip");
const imagem = document.getElementById("imagem");
const status = document.getElementById("status");
const mensagem = document.getElementById("mensagem");
const monitorSelect = document.getElementById("monitor");

const btnConectar = document.getElementById("btnConectar");
const btnDesconectar = document.getElementById("btnDesconectar");

let temporizador = null;
let servidor = "";
let endereco = "";
let tentativaConexao = 0;

// Busca os monitores disponíveis no computador informado
async function conectar() {
    const ip = campoIp.value.trim();

    if (!ip) {
        status.textContent = "Informe o IP do computador.";
        return;
    }

    // Encerra uma conexão anterior
    desconectar();

    const tentativaAtual = ++tentativaConexao;

    // Define o endereço do servidor remoto
    servidor = `http://${ip}:5000`;

    status.textContent = "Buscando monitores disponíveis...";

    try {
        // Solicita a lista de monitores ao computador remoto
        const resposta = await fetch(`${servidor}/api/monitores`);

        if (!resposta.ok) {
            throw new Error("Não foi possível consultar os monitores.");
        }

        const monitores = await resposta.json();

        // Verifica se a conexão ainda é a mesma
        if (tentativaAtual !== tentativaConexao) {
            return;
        }

        if (monitores.length === 0) {
            throw new Error("Nenhum monitor foi encontrado.");
        }

        // Limpa as opções anteriores
        monitorSelect.innerHTML = "";

        // Adiciona os monitores disponíveis à lista
        monitores.forEach(function(monitor) {
            const opcao = document.createElement("option");

            opcao.value = monitor.id;
            opcao.textContent =
                `Monitor ${monitor.id} - ${monitor.largura}x${monitor.altura}`;

            monitorSelect.appendChild(opcao);
        });

        // Exibe a lista de monitores
        monitorSelect.hidden = false;

        mensagem.style.display = "none";
        imagem.style.display = "block";

        // Seleciona automaticamente o primeiro monitor
        monitorSelect.value = monitores[0].id;
        selecionarMonitor();

    } catch (erro) {
        if (tentativaAtual !== tentativaConexao) {
            return;
        }

        status.textContent = erro.message;
        mensagem.style.display = "block";
        mensagem.textContent = "Não foi possível estabelecer a conexão.";
    }
}

// Seleciona o monitor que será visualizado
function selecionarMonitor() {
    if (!servidor || !monitorSelect.value) {
        return;
    }

    // Cancela uma atualização agendada anteriormente
    if (temporizador !== null) {
        clearTimeout(temporizador);
        temporizador = null;
    }

    // Define o endereço do monitor selecionado
    endereco = `${servidor}/api/tela/${monitorSelect.value}`;

    status.textContent = "Conectando ao monitor...";

    atualizarTela();
}

// Solicita uma nova captura de tela
function atualizarTela() {
    if (!endereco) {
        return;
    }

    // Evita que o navegador reutilize uma imagem em cache
    imagem.src = `${endereco}?t=${Date.now()}`;
}

// Agenda a próxima atualização
function agendarAtualizacao(tempo) {
    if (!endereco) {
        return;
    }

    temporizador = setTimeout(atualizarTela, tempo);
}

// Encerra a conexão
function desconectar() {
    // Invalida consultas que ainda estejam em andamento
    tentativaConexao++;

    // Cancela a próxima atualização agendada
    if (temporizador !== null) {
        clearTimeout(temporizador);
        temporizador = null;
    }

    servidor = "";
    endereco = "";

    // Esconde a imagem
    imagem.removeAttribute("src");
    imagem.style.display = "none";

    // Esconde e limpa a lista de monitores
    monitorSelect.hidden = true;
    monitorSelect.innerHTML = "";

    // Exibe a mensagem inicial
    mensagem.style.display = "block";
    mensagem.textContent = "Digite o IP do computador que deseja visualizar.";

    status.textContent = "Nenhuma conexão ativa.";
}

// Executado quando uma imagem é recebida corretamente
imagem.onload = function() {
    if (!endereco) {
        return;
    }

    status.textContent = "Conectado — recebendo compartilhamento.";

    // Aguarda 500 ms antes de solicitar outra captura
    agendarAtualizacao(500);
};

// Executado quando ocorre uma falha ao carregar a imagem
imagem.onerror = function() {
    if (!endereco) {
        return;
    }

    status.textContent = "Não foi possível receber a tela. Verifique o IP e a conexão.";

    // Aguarda 1,5 segundo antes de tentar novamente
    agendarAtualizacao(1500);
};

// Associa os botões às funções
btnConectar.addEventListener("click", conectar);
btnDesconectar.addEventListener("click", desconectar);

// Permite trocar de monitor durante a conexão
monitorSelect.addEventListener("change", selecionarMonitor);
