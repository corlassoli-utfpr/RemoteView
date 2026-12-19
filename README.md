# RemoteView

## Sobre o projeto

O RemoteView é um aplicativo desktop de compartilhamento de tela desenvolvido em Python. A proposta é permitir que um participante crie uma sala e compartilhe a tela, enquanto os demais entram informando o IP do anfitrião e a senha definida para a sala.

O desenvolvimento começa com foco em redes locais (LAN), sem servidor central, contas ou banco de dados.

> O projeto está em desenvolvimento. A criação de sala pelo anfitrião já está disponível; a conexão dos visualizadores ainda será implementada.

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
- Flask e Werkzeug para o serviço HTTP local.
- MSS para captura dos monitores.
- Pillow para conversão das capturas em JPEG.
- HTML, CSS e JavaScript para o protótipo web anterior.

## Estrutura

    RemoteView/
    ├── agent/
    │   ├── app.py
    │   ├── sala.py
    │   └── servidor.py
    ├── controllers/
    ├── desktop/
    ├── docs/
    ├── models/
    ├── tests/
    ├── views/
    ├── main.py
    └── requirements.txt

## Estado atual

A interface desktop permite criar uma sala no computador anfitrião, selecionar o monitor, definir uma senha e iniciar o serviço HTTP na porta 5000. O endereço IPv4 local é exibido na tela da sala ativa.

A senha é armazenada em memória usando PBKDF2-HMAC-SHA256 com salt aleatório. O endpoint de entrada valida a senha no anfitrião e emite um token de sessão. A rota de captura exige esse token e permite acessar somente o monitor selecionado. Há também limitação de tentativas de senha por endereço IP.

A opção de entrada pela interface ainda está em desenvolvimento. O protótipo web antigo não faz parte do fluxo autenticado do aplicativo desktop.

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

Para executar os testes automatizados:

    python -m unittest discover -s tests

## Segurança

A senha não é armazenada em texto puro. As sessões são mantidas em memória e invalidadas quando a sala é encerrada. Após cinco tentativas incorretas do mesmo endereço IP dentro da janela de um minuto, novas tentativas são temporariamente bloqueadas.

Nesta etapa, o tráfego HTTP ainda não é criptografado. Portanto, utilize somente em uma rede local confiável; não exponha a porta do aplicativo à internet. A criptografia de transporte e outras medidas de endurecimento serão avaliadas antes de uma distribuição mais ampla.

## Planejamento

1. Interface desktop e criação/encerramento de sala pelo anfitrião. (Em andamento)
2. Entrada pela interface desktop, com autenticação por IP e senha.
3. Visualização da tela e suporte a múltiplos participantes.
4. Validação entre computadores na LAN.
5. Estabilização, segurança e geração do executável para Windows.

## Branches

- master: aplicativo desktop distribuído.
- refactor/frontend-vite: experimento separado com frontend Vite e backend Flask.
