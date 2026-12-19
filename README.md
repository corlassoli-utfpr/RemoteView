# RemoteView

## Sobre o projeto

O RemoteView é um aplicativo desktop de compartilhamento de tela desenvolvido em Python. A proposta é permitir que um participante crie uma sala e compartilhe a tela, enquanto os demais entram informando o IP do anfitrião e a senha definida para a sala.

O desenvolvimento começa com foco em redes locais (LAN), sem servidor central, contas ou banco de dados.

> O projeto está em desenvolvimento. A interface desktop inicial já está disponível, mas a criação de salas, a autenticação e a transmissão entre computadores ainda serão implementadas.

## Funcionamento planejado

1. O anfitrião abre o aplicativo e cria uma sala com senha.
2. O anfitrião seleciona o monitor e inicia o compartilhamento.
3. O aplicativo informa o IP e a porta para conexão.
4. Os participantes informam o IP e a senha.
5. Após a validação no anfitrião, os participantes visualizam a tela.
6. O anfitrião pode encerrar a sala.

A primeira versão terá uma tela compartilhada por sala, um anfitrião e múltiplos visualizadores, inicialmente na rede local.

## Escopo inicial

- Aplicativo executado em cada computador participante.
- Criação e encerramento de salas.
- Senha validada pelo serviço do anfitrião.
- Entrada por IP e senha.
- Seleção de monitor.
- Múltiplos visualizadores.

Ficam fora do escopo inicial: contas, banco de dados, servidor central, áudio, controle remoto e acesso pela internet entre redes diferentes.

## Tecnologias

- Python e Tkinter para a interface desktop.
- Flask para o serviço HTTP local já existente.
- MSS para captura dos monitores.
- Pillow para conversão das capturas em JPEG.
- HTML, CSS e JavaScript para o protótipo web anterior.

## Estrutura

    RemoteView/
    ├── agent/
    ├── controllers/
    ├── desktop/
    │   ├── __init__.py
    │   └── app.py
    ├── docs/
    ├── models/
    ├── views/
    ├── main.py
    └── requirements.txt

## Estado atual

A interface desktop inicial possui navegação entre as opções de criar e entrar em sala, além dos campos iniciais de senha e endereço IP. Os botões de ação estão desabilitados: ainda não há gerenciamento de salas, autenticação ou conexão pela interface.

O protótipo web permanece disponível para testes técnicos, mas não possui autenticação nem criptografia e não deve ser exposto diretamente à internet.

## Execução no Windows

Pré-requisitos: Python instalado e Git (caso clone o repositório).

    git clone https://github.com/corlassoli-utfpr/RemoteView.git
    cd RemoteView
    git switch master
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    pip install -r requirements.txt
    python main.py

O comando acima abre a interface desktop.

Para iniciar o protótipo web anterior:

    python main.py --web

Depois, acesse http://localhost:5000 no navegador.

## Segurança

O protótipo web atual não possui autenticação, autorização de participantes ou criptografia de transporte. Deve ser utilizado apenas em ambiente de teste. Na implementação das salas, a senha será validada no anfitrião e o acesso às rotas de compartilhamento dependerá de uma sessão autorizada.

## Planejamento

1. Interface desktop e navegação inicial. (Em andamento)
2. Integração com captura e criação/encerramento de salas.
3. Autenticação e entrada por IP e senha.
4. Transmissão entre computadores na LAN.
5. Suporte a múltiplos visualizadores.
6. Estabilização e geração do executável para Windows.

## Branches

- master: aplicativo desktop distribuído.
- refactor/frontend-vite: experimento separado com frontend Vite e backend Flask.
