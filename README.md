# RemoteView

Projeto de compartilhamento de tela em tempo real, desenvolvido como aplicação web.

> **Branch `refactor/frontend-vite`:** esta linha segue o modelo cliente-servidor. Um computador hospeda uma instância do RemoteView e os demais participantes acessam pelo navegador, utilizando o IP do servidor. Os participantes não precisam instalar o projeto.

## Propostas de arquitetura

| Branch | Arquitetura | Funcionamento pretendido |
|---|---|---|
| `refactor/frontend-vite` | Cliente-servidor | Um computador executa o servidor; os demais acessam pelo navegador através da rede. |
| `master` | Distribuída | Cada usuário executa sua própria aplicação e estabelece conexões com outros participantes, sem um servidor central permanente. |

As implementações devem evoluir independentemente. Este README descreve a branch `refactor/frontend-vite`.

## Arquitetura

- **Frontend:** JavaScript e Vite.
- **Backend:** Python e Flask.
- **Banco de dados:** MySQL 8.4.
- **Ambiente do banco:** Docker Compose.
- **Transmissão planejada:** WebRTC.
- **Sinalização planejada:** Socket.IO.

## Acesso e autenticação

O sistema não terá cadastro de participantes.

- A instância possui um administrador, criado localmente pelo responsável pelo servidor.
- O administrador autentica-se para gerenciar as sessões.
- Para entrar, cada participante informa o token de convite compartilhado e um nome de identificação.
- O token identifica o convite, mas não aprova automaticamente a entrada.
- Cada solicitação é avaliada individualmente pelo administrador.
- Não haverá criação de conta, senha ou perfil permanente para participantes.

O primeiro administrador é criado pelo comando local `python create_admin.py`. Não existe rota pública para cadastrar administradores ou participantes.

## Estado atual

Esta branch ainda está em desenvolvimento. Atualmente, já possui:

- Separação inicial entre frontend e backend.
- Frontend com Vite e demonstração local de captura de tela usando `getDisplayMedia()`.
- Backend Flask iniciado em `0.0.0.0:5000`.
- Rotas experimentais para listar monitores e obter captura JPEG do computador servidor.
- Configuração do MySQL 8.4 pelo Docker Compose.
- Módulo de conexão com MySQL e esquema inicial do banco.
- Script para inicializar as tabelas.
- Criação local do administrador e endpoints básicos de login, logout e consulta de autenticação.
- Rotas administrativas para criar, listar, consultar e encerrar sessões.

**Ainda não existe transmissão de tela entre participantes.** A demonstração do frontend mostra a captura no próprio navegador, enquanto as rotas JPEG do backend são um protótipo separado. A geração e validação de tokens, solicitações de entrada, aprovação de participantes, Socket.IO e WebRTC ainda precisam ser implementados.

Consulte [docs/status.md](docs/status.md) para acompanhar as decisões e o andamento.

## Requisitos

- Python 3.10 ou superior.
- Node.js e npm compatíveis com a versão do Vite utilizada.
- Docker Desktop ou Docker Engine com Docker Compose.
- Navegador com suporte à captura de tela.

## Configuração do ambiente

Os comandos consideram o backend e o frontend executados localmente, com o MySQL em Docker.

### 1. Configurar variáveis de ambiente

Na raiz do repositório:

```powershell
Copy-Item .env.example .env
```

Edite o arquivo `.env` com as credenciais locais do MySQL. Gere uma chave para as sessões Flask:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Copie o resultado para `SECRET_KEY` no arquivo `.env`. Não compartilhe nem versione esse arquivo. Mantenha `COOKIE_SECURE=false` apenas no ambiente local HTTP; em produção com HTTPS, configure `COOKIE_SECURE=true`.

### 2. Iniciar o banco de dados

Na raiz:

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

### 4. Inicializar o banco e criar o administrador

Ainda na pasta `backend`:

```powershell
python init_db.py
python test_db.py
python create_admin.py
```

O comando de criação solicita usuário e senha pelo terminal. A senha não é exibida nem armazenada em texto puro. Ele cria somente o primeiro administrador e não oferece cadastro pela aplicação.

### 5. Iniciar o backend

```powershell
python main.py
```

O Flask inicia na porta `5000`, escutando em todas as interfaces de rede.

### 6. Iniciar o frontend

Em outro terminal:

```powershell
cd frontend
npm install
npm run dev
```

O Vite inicia em modo de desenvolvimento. O proxy atual encaminha chamadas `/api` para `http://localhost:5000`. O acesso integrado por um único endereço IP ainda será preparado.

## Endpoints administrativos

As rotas abaixo utilizam a sessão Flask. Faça login antes de chamar as rotas de gerenciamento de sessões.

| Método | Rota | Finalidade |
|---|---|---|
| POST | `/api/admin/login` | Autenticar o administrador. |
| POST | `/api/admin/logout` | Encerrar a sessão administrativa. |
| GET | `/api/admin/status` | Consultar o estado da autenticação. |
| POST | `/api/sessoes` | Criar uma sessão. |
| GET | `/api/sessoes` | Listar as sessões do administrador autenticado. |
| GET | `/api/sessoes/<id>` | Consultar uma sessão própria. |
| PATCH | `/api/sessoes/<id>/encerrar` | Encerrar uma sessão própria. |

### Exemplos de requisição

Criar uma sessão, enviando JSON:

```json
{
  "nome": "Reunião de teste"
}
```

As rotas de sessão exigem autenticação. O backend associa automaticamente a sessão ao administrador autenticado; não aceite nem envie `administrador_id` pelo corpo da requisição. Uma sessão de outro administrador não será exibida nem poderá ser consultada ou encerrada por quem não é seu proprietário.

A autenticação utiliza sessão assinada pelo Flask e cookie HTTP-only. As rotas administrativas futuras também deverão utilizar o decorador `administrador_necessario`.

## Acesso pela rede e implantação

O backend já escuta em `0.0.0.0:5000`, mas a aplicação completa ainda não está pronta para acesso remoto. Será necessário integrar a entrega do frontend, configurar as URLs da API e sinalização, implementar as funcionalidades de convite e WebRTC, configurar firewall e utilizar HTTPS.

A captura de tela do navegador (`getDisplayMedia()`) exige contexto seguro, normalmente HTTPS ou localhost. Acesso remoto por HTTP usando o IP não deve ser considerado suficiente.

## Estrutura relevante

```text
RemoteView/
├── backend/
│   ├── agent/
│   ├── controllers/
│   │   ├── authCtrl.py
│   │   ├── sessoesCtrl.py
│   │   └── telaCtrl.py
│   ├── database/
│   ├── services/
│   │   ├── authService.py
│   │   └── sessaoService.py
│   ├── create_admin.py
│   ├── init_db.py
│   └── main.py
├── docs/
│   └── status.md
├── frontend/
├── .env.example
└── docker-compose.yml
```

## Desenvolvimento

As decisões e o estado da implementação devem ser registrados em [docs/status.md](docs/status.md). Alterações nesta branch devem preservar a proposta de uma instância hospedada em uma única máquina, acessível aos participantes pela rede.
