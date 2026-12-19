# RemoteView

## 1. Sobre o projeto

O RemoteView é um aplicativo desktop de compartilhamento de tela desenvolvido em Python.

A proposta é permitir que diferentes participantes executem o mesmo aplicativo em seus computadores. Um participante cria uma sala e compartilha a tela; os demais entram informando o endereço IP do anfitrião e a senha definida para a sala.

O desenvolvimento será iniciado com foco em redes locais (LAN), sem depender de um servidor central, cadastro de usuários ou banco de dados.

> O projeto está em desenvolvimento. A implementação presente nesta branch ainda é um protótipo baseado em Flask que disponibiliza a captura de tela por HTTP. A experiência desktop, o gerenciamento de salas e a autenticação ainda serão implementados.

## 2. Objetivo e funcionamento esperado

O fluxo planejado para a primeira versão é:

1. O anfitrião abre o RemoteView e escolhe a opção de criar uma sala.
2. O aplicativo gera ou solicita uma senha para proteger a sala.
3. O anfitrião seleciona o monitor que deseja compartilhar.
4. O aplicativo informa o endereço IP e a porta para conexão.
5. Os participantes abrem o RemoteView em seus computadores e informam o IP do anfitrião e a senha.
6. Após a validação da senha, os participantes visualizam a tela compartilhada.
7. O anfitrião pode encerrar a sala, finalizando o compartilhamento.

Na primeira etapa, o escopo será limitado a uma tela compartilhada por sala, com suporte a múltiplos participantes como visualizadores.

## 3. Escopo inicial

### Incluído na primeira versão

- Aplicativo executado localmente em cada computador participante.
- Criação e encerramento de salas pelo anfitrião.
- Proteção das salas por senha, validada no lado do anfitrião.
- Entrada por endereço IP e senha.
- Seleção do monitor compartilhado.
- Um anfitrião transmitindo para múltiplos visualizadores.
- Comunicação inicialmente restrita à rede local.

### Fora do escopo inicial

- Cadastro e gerenciamento de contas.
- Banco de dados.
- Servidor central para intermediar as conexões.
- Compartilhamento de áudio.
- Controle remoto de teclado e mouse.
- Acesso pela internet entre redes diferentes.
- Sistema de convites, histórico ou persistência de salas.

Esses itens poderão ser reconsiderados em etapas futuras, conforme a necessidade e os resultados dos testes.

## 4. Tecnologias e arquitetura

A implementação atual utiliza:

- **Python:** linguagem principal.
- **Flask:** servidor HTTP local e rotas da aplicação.
- **MSS:** captura dos monitores.
- **Pillow:** conversão das capturas para JPEG.
- **HTML, CSS e JavaScript:** interface do protótipo atual.

A arquitetura final ainda será definida. A intenção é aproveitar o código de captura já existente e evoluir o projeto para uma aplicação desktop, mantendo o serviço de comunicação no computador que hospeda a sala.

A escolha da biblioteca de interface desktop e da tecnologia de transmissão será feita após avaliar simplicidade de implementação, qualidade da imagem, latência e consumo de recursos na rede local.

A senha deverá ser verificada pelo serviço do anfitrião. Esconder elementos na interface do participante não será considerado um mecanismo de autenticação.

## 5. Estrutura atual do projeto

```text
RemoteView/
├── agent/
│   ├── __init__.py
│   └── app.py
├── controllers/
│   └── telaCtrl.py
├── models/
│   └── captura.py
├── views/
│   ├── index.html
│   └── static/
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── script.js
├── main.py
└── requirements.txt
```

Essa estrutura representa o protótipo existente e poderá ser reorganizada durante a implementação da aplicação desktop.

## 6. Protótipo atual

Atualmente, o projeto possui um servidor Flask que pode ser iniciado com:

```powershell
python main.py
```

O servidor escuta na porta 5000 e disponibiliza:

- `GET /api/monitores`: lista os monitores disponíveis.
- `GET /api/tela`: retorna a captura do monitor padrão.
- `GET /api/tela/<monitor_id>`: retorna a captura do monitor informado.

A captura é realizada com MSS e convertida para JPEG com Pillow. A interface web atual consulta o servidor periodicamente para atualizar a imagem exibida.

Esse mecanismo é apenas a base técnica existente; ele ainda não implementa o fluxo de salas com senha nem a experiência desktop planejada.

## 7. Execução do protótipo

### Pré-requisitos

- Python instalado.
- Git instalado, caso o repositório seja obtido pelo GitHub.
- Windows ou outro sistema compatível com as dependências utilizadas.

### Clonar o repositório

```powershell
git clone https://github.com/corlassoli-utfpr/RemoteView.git
cd RemoteView
git switch master
```

### Criar e ativar o ambiente virtual

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Instalar as dependências

```powershell
pip install -r requirements.txt
```

### Iniciar

```powershell
python main.py
```

A interface do protótipo pode ser acessada pelo navegador em `http://localhost:5000`. Para testes em rede local, o acesso pode ser feito pelo IP do computador que iniciou o servidor, desde que a rede e o firewall permitam a conexão.

## 8. Segurança

A implementação atual não possui autenticação, autorização de participantes ou criptografia de transporte. Portanto, ela deve ser utilizada apenas em ambiente de teste e não deve ser exposta diretamente à internet.

Na evolução para salas protegidas:

- A senha será validada no anfitrião.
- O acesso aos endpoints de compartilhamento dependerá de uma sessão autorizada.
- As credenciais não deverão ser armazenadas em texto puro.
- O encerramento da sala deverá invalidar as conexões e sessões associadas.

As medidas específicas serão implementadas e documentadas junto com o gerenciamento de salas.

## 9. Planejamento de desenvolvimento

O desenvolvimento será dividido em etapas para validar cada parte antes de avançar:

1. **Aplicação desktop:** definir a interface e iniciar o aplicativo sem exigir que o usuário abra manualmente o navegador.
2. **Gerenciamento de salas:** criar e encerrar salas no computador anfitrião.
3. **Proteção por senha:** permitir entrada de participantes e validar a senha no anfitrião.
4. **Transmissão em rede local:** conectar dois computadores e validar a captura e visualização.
5. **Múltiplos participantes:** permitir que mais de um visualizador acompanhe a mesma transmissão.
6. **Estabilização:** tratar desconexões, erros, encerramento de sala e empacotamento para distribuição.

A tecnologia de transmissão será escolhida e validada durante as etapas iniciais, antes de ser adotada como solução definitiva.

## 10. Organização das branches

- `master`: desenvolvimento do aplicativo desktop distribuído descrito neste documento.
- `refactor/frontend-vite`: experimento separado de arquitetura com frontend Vite, backend Flask e infraestrutura de servidor.

As duas abordagens possuem objetivos diferentes. A evolução do aplicativo desktop será concentrada na branch `master`.
