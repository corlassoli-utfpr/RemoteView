const campoIp = document.getElementById("ip");
const imagem = document.getElementById("imagem");
const status = document.getElementById("status");
const mensagem = document.getElementById("mensagem");

const btnConectar = document.getElementById("btnConectar");
const btnDesconectar = document.getElementById("btnDesconectar");

let temporizador = null;
let endereco = "";

// Inicia a conexão com o computador informado
function conectar() {
    const ip = campoIp.value.trim();

    if (!ip) {
        status.textContent = "Informe o IP do computador.";
        return;
    }

    // Encerra uma conexão anterior
    desconectar();

    // Define o endereço da tela do outro computador
    endereco = `http://${ip}:5000/api/tela`;

    mensagem.style.display = "none";
    imagem.style.display = "block";

    status.textContent = "Conectando...";

    // Solicita a primeira captura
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
    // Cancela a próxima atualização agendada
    if (temporizador !== null) {
        clearTimeout(temporizador);
        temporizador = null;
    }

    // Limpa o endereço da conexão
    endereco = "";

    // Esconde a imagem
    imagem.removeAttribute("src");
    imagem.style.display = "none";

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
