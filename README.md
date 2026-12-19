# RemoteView

Projeto de compartilhamento de tela em tempo real, desenvolvido como aplicação web.

> **Branch `refactor/frontend-vite`:** esta linha de desenvolvimento segue o modelo cliente-servidor. Um computador hospeda uma instância do RemoteView e os demais participantes acessam pelo navegador, utilizando o endereço IP do servidor. Os participantes não precisam instalar o projeto.

## Propostas de arquitetura

O repositório mantém duas propostas distintas:

| Branch | Arquitetura | Funcionamento pretendido |
|---|---|---|
| `refactor/frontend-vite` | Cliente-servidor | Um computador executa o servidor; os demais acessam pelo navegador através da rede. |
| `master` | Distribuída | Cada usuário executa sua própria aplicação e as conexões são estabelecidas entre os participantes, sem um servidor central permanente. |

As implementações devem evoluir independentemente. Este README descreve o estado da branch `refactor/frontend-vite`.

## Arquitetura desta branch

- **Frontend:** JavaScript e Vite.
- **Backend:** Python e Flask.
- **Banco de dados:** MySQL 8.4.
- **Ambiente do banco:** Docker Compose.
- **Transmissão planejada:** WebRTC.
- **Sinalização planejada:** Socket.IO.

O computador que hospeda a instância será responsável pelo backend e pelo banco de dados. Os participantes utilizarão um navegador para acessar a interface e participar das sessões.

A comunicação WebRTC será inicialmente P2P, adequada para grupos pequenos. Uma solução SFU poderá ser avaliada caso o projeto passe a exigir grupos maiores.

## Estado atual

Esta branch ainda está em desenvolvimento. Atualmente, já possui:

- Separação inicial entre frontend e backend.
- Frontend com Vite e uma demonstração local de captura de tela usando `getDisplayMedia()`.
- Backend Flask iniciado em `0.0.0.0:5000`.
- Rotas experimentais para listar monitores e obter uma captura JPEG do computador servidor.
- Configuração do MySQL 8.4 pelo Docker Compose.
- Módulo de conexão com MySQL e script de teste.
- Esquema inicial do banco para administradores, sessões, convites e participantes.
- Script para inicializar as tabelas.

**Ainda não existe transmissão de tela entre participantes.** A demonstração do frontend mostra a captura no próprio navegador, enquanto as rotas JPEG do backend são um protótipo separado. Autenticação, gerenciamento de sessões, convites, aprovação de participantes, Socket.IO e WebRTC ainda precisam ser implementados.

Consulte [docs/status.md](docs/status.md) para acompanhar as decisões, o estado detalhado e as próximas etapas.

## Requisitos

- Python 3.10 ou superior.
- Node.js e npm compatíveis com a versão do Vite utilizada.
- Docker Desktop ou Docker Engine com Docker Compose.
- Navegador com suporte à captura de tela, para testar a demonstração do frontend.

## Configuração do ambiente

Os comandos abaixo consideram a execução local do backend e do frontend, com apenas o MySQL em Docker.

### 1. Configurar as variáveis de ambiente

Na raiz do repositório, copie o arquivo de exemplo:

```powershell
Copy-Item .env.example .env
```

Edite o arquivo `.env` com as credenciais locais do MySQL. Não compartilhe nem versione esse arquivo.

### 2. Iniciar o banco de dados

Na raiz do repositório:

```powershell
docker compose up -d
```

O serviço MySQL utiliza a porta `3307` do computador, mapeada para a porta `3306` do container.

### 3. Instalar as dependências do backend

```powershell
cd backend
python -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
```

Se a política de execução do PowerShell impedir a ativação do ambiente virtual, consulte a documentação do Python ou execute o interpretador diretamente pelo caminho do ambiente.

### 4. Inicializar o banco

Ainda dentro da pasta `backend`:

```powershell
python init_db.py
python test_db.py
```

O primeiro comando cria as tabelas definidas em `database/schema.sql`. O segundo verifica a conexão com o MySQL.

### 5. Iniciar o backend

```powershell
python main.py
```

O servidor Flask será iniciado na porta `5000`, escutando em todas as interfaces de rede.

### 6. Iniciar o frontend

Em outro terminal, na raiz do repositório:

```powershell
cd frontend
npm install
npm run dev
```

O Vite inicia o frontend em modo de desenvolvimento. Para acessá-lo a partir de outro computador na rede durante o desenvolvimento, será necessário iniciar o Vite expondo sua interface de rede (por exemplo, com `npm run dev -- --host 0.0.0.0`) e configurar o acesso ao endereço do computador servidor.

> **Atenção:** essa configuração é apenas para desenvolvimento. O projeto ainda não possui uma implantação integrada que sirva o frontend e o backend por um único endereço. O proxy atual do Vite encaminha chamadas `/api` para o Flask local.

## Acesso pela rede e implantação

O backend já escuta em `0.0.0.0:5000`, mas isso, isoladamente, não significa que a aplicação completa esteja pronta para uso por outros computadores.

Antes de disponibilizar o sistema na rede, ainda será necessário:

1. Integrar a entrega do frontend com o backend ou definir uma hospedagem acessível na rede.
2. Configurar corretamente as URLs da API e a sinalização.
3. Implementar autenticação e autorização.
4. Implementar a transmissão WebRTC entre participantes.
5. Configurar firewall e regras de rede.
6. Utilizar HTTPS em um ambiente de implantação.

A API de captura de tela utiliza o backend e pode ser consultada, por exemplo, em `http://IP-DO-SERVIDOR:5000/api/monitores`, desde que o firewall permita a conexão. Isso é uma rota experimental, não o compartilhamento WebRTC entre participantes.

A API de captura de tela do navegador (`getDisplayMedia()`) exige um contexto seguro: normalmente HTTPS ou localhost. Portanto, o acesso remoto por HTTP em um IP da rede não deve ser considerado suficiente para essa funcionalidade.

## Estrutura do repositório

```text
RemoteView/
├── backend/
│   ├── agent/
│   ├── controllers/
│   ├── database/
│   │   ├── db.py
│   │   └── schema.sql
│   ├── models/
│   ├── init_db.py
│   ├── main.py
│   ├── requirements.txt
│   └── test_db.py
├── docs/
│   └── status.md
├── frontend/
│   ├── src/
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── .env.example
└── docker-compose.yml
```

## Contribuição e desenvolvimento

As decisões de arquitetura e o andamento desta linha de desenvolvimento devem ser registrados em [docs/status.md](docs/status.md). Alterações nesta branch devem preservar a proposta de uma instância hospedada em uma única máquina, acessível aos participantes pela rede.
