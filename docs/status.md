# RemoteView — Estado da branch cliente-servidor

**Atualizado em:** 19/12/2026  
**Repositório:** [corlassoli-utfpr/RemoteView](https://github.com/corlassoli-utfpr/RemoteView)  
**Branch:** `refactor/frontend-vite`

## 1. Objetivo

Esta branch segue a proposta cliente-servidor: um computador hospeda uma instância do RemoteView e os demais participantes acessam pelo navegador, utilizando o IP do servidor. Os participantes não precisam instalar o projeto.

A branch `master` mantém uma proposta diferente, distribuída, na qual cada usuário executa sua própria aplicação e as conexões são estabelecidas entre participantes, sem um servidor central permanente. As implementações devem evoluir independentemente.

## 2. Arquitetura

- **Frontend:** JavaScript com Vite.
- **Backend:** Python com Flask.
- **Persistência:** MySQL.
- **Ambiente do banco:** Docker Compose.
- **Sinalização planejada:** Socket.IO.
- **Transmissão planejada:** WebRTC, inicialmente P2P para grupos pequenos.

O computador servidor será responsável pelo backend, banco de dados e gerenciamento das sessões.

## 3. Acesso: administrador e participantes

O sistema **não terá cadastro de participantes**. Não haverá criação de conta, senha ou perfil permanente para quem entra em uma sessão.

### Administrador

- Cada instância terá um administrador responsável pelo servidor.
- A conta inicial será criada localmente por um comando de terminal.
- O administrador utilizará usuário e senha para autenticar-se e gerenciar sessões.
- Não haverá endpoint público para cadastrar administradores.

### Participantes

1. O administrador cria uma sessão.
2. O sistema gera um token de convite aleatório, compartilhável e com validade opcional.
3. O participante informa o token e um nome de identificação.
4. O sistema registra uma solicitação individual.
5. O administrador aprova ou rejeita a solicitação.
6. Somente participantes aprovados poderão ingressar na comunicação da sessão.

O token identifica o convite e permite solicitar entrada; ele não concede acesso automaticamente. Um mesmo convite pode ser utilizado por várias pessoas, gerando solicitações independentes. Revogar o convite impede novas solicitações, mas não remove participantes que já foram aprovados. A remoção de participantes aprovados será uma ação administrativa separada.

Estados previstos: `pendente`, `aprovado`, `rejeitado` e `removido`.

## 4. Banco de dados

O MySQL 8.4 é executado pelo Docker Compose, com a porta 3307 do host mapeada para a porta 3306 do container. No ambiente local, o backend conecta-se por `127.0.0.1:3307`.

As tabelas estão definidas em `backend/database/schema.sql`:

| Tabela | Responsabilidade |
|---|---|
| `administradores` | Credenciais do administrador. |
| `sessoes` | Sessões e administrador responsável. |
| `convites` | Hash do token, validade e estado do convite. |
| `participantes` | Solicitações individuais e seus estados. |

Um administrador pode possuir várias sessões. Cada sessão possui no máximo um convite compartilhado, que pode originar várias solicitações. A chave estrangeira composta garante que o participante pertence à sessão associada ao convite.

O token será armazenado como hash SHA-256 hexadecimal (`codigo_hash`), nunca em texto puro. A geração e validação do token ainda serão implementadas. A senha administrativa será armazenada como hash seguro no campo `senha_hash`.

### Inicialização

Na raiz do repositório, configure o arquivo `.env` a partir de `.env.example`, inicie o MySQL e execute:

```powershell
docker compose up -d
cd backend
pip install -r requirements.txt
python init_db.py
python test_db.py
```

A conexão com o MySQL foi testada localmente. A execução de `init_db.py` e os testes das rotas dependem de confirmação no ambiente de desenvolvimento.

## 5. Implementações existentes

| Componente | Situação |
|---|---|
| Separação frontend/backend | Implementada |
| Frontend com Vite | Implementado |
| Demonstração local com `getDisplayMedia()` | Implementada |
| Flask escutando em `0.0.0.0:5000` | Implementado |
| Rotas experimentais de monitores e captura JPEG | Implementadas |
| Docker Compose com MySQL 8.4 | Configurado |
| Conexão Flask/MySQL | Implementada e testada localmente |
| Esquema inicial do banco | Implementado |
| Script de inicialização do esquema | Implementado |
| Criação local do primeiro administrador | Implementada |
| Login/logout administrativo por sessão Flask | Implementados |
| Criação, listagem, consulta e encerramento de sessões | Implementados nesta etapa; teste local pendente |
| Cadastro público de participantes | Não previsto |
| Entrada de participantes por token | Pendente |
| Aprovação de participantes | Pendente |
| Socket.IO e sinalização | Pendente |
| Transmissão WebRTC | Pendente |

### Autenticação administrativa

- `backend/create_admin.py`: cria o primeiro administrador pelo terminal, solicitando senha com `getpass`; não existe cadastro pela API.
- `backend/services/authService.py`: consulta o administrador e verifica hash de senha com Werkzeug.
- `backend/controllers/authCtrl.py`: disponibiliza login, logout e consulta de status.
- `backend/agent/app.py`: configura a sessão Flask com cookie HTTP-only, SameSite Lax e duração de oito horas.
- `SECRET_KEY` é obrigatória e deve ser configurada no `.env`. `COOKIE_SECURE` deve ser ativada quando a aplicação estiver sob HTTPS.

### Gerenciamento de sessões

As rotas administrativas estão protegidas pelo decorador `administrador_necessario` e utilizam o identificador do administrador armazenado na sessão Flask. Todas as consultas e alterações filtram também pelo administrador responsável, impedindo acesso a sessões de outra conta.

| Método | Rota | Comportamento |
|---|---|---|
| `POST` | `/api/sessoes` | Cria uma sessão com o campo `nome` no JSON. |
| `GET` | `/api/sessoes` | Lista as sessões do administrador autenticado. |
| `GET` | `/api/sessoes/<id>` | Consulta uma sessão pertencente ao administrador. |
| `PATCH` | `/api/sessoes/<id>/encerrar` | Encerra uma sessão ativa. |

O nome é obrigatório e deve conter de 1 a 100 caracteres. Sessões encerradas permanecem registradas no banco. Consultar ou encerrar uma sessão inexistente ou pertencente a outro administrador retorna `404`.

### Limitações atuais

- A captura do frontend é apenas uma demonstração local.
- As rotas JPEG do backend são um protótipo separado; não há transmissão entre participantes.
- O frontend e o backend ainda são iniciados separadamente em desenvolvimento.
- A aplicação integrada ainda não está pronta para acesso remoto completo.
- `getDisplayMedia()` exige contexto seguro, normalmente HTTPS ou localhost.
- As rotas de gerenciamento de sessões ainda precisam ser testadas no ambiente local.

## 6. Próximas etapas

1. Testar as rotas de criação, listagem, consulta e encerramento de sessões.
2. Implementar geração, armazenamento, validação e revogação do token de convite.
3. Implementar solicitação de entrada por token e nome, sem cadastro de participantes.
4. Implementar aprovação, rejeição e remoção de participantes.
5. Integrar Socket.IO e sinalização WebRTC.
6. Implementar transmissão de tela entre participantes.
7. Integrar frontend e backend para acesso pelo IP do servidor.
8. Preparar HTTPS, firewall, proteção CSRF e implantação em Docker.

## 7. Critérios de conclusão

- O servidor é iniciado em uma única máquina.
- Outros computadores acessam a interface pelo IP do servidor, sem instalar o projeto.
- O administrador autentica-se e gerencia sessões.
- Participantes solicitam entrada apenas com token e nome, sem cadastro ou senha.
- O administrador aprova individualmente as solicitações.
- Somente participantes autorizados ingressam na transmissão.
- A transmissão funciona em tempo real e o acesso está protegido.
- O funcionamento é validado em mais de um computador.

## 8. Referências

- [README do projeto](../README.md)
- [Repositório RemoteView](https://github.com/corlassoli-utfpr/RemoteView)
