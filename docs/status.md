# RemoteView — Relatório de evolução do projeto

**Data:** 19/12/2026  
**Repositório:** [corlassoli-utfpr/RemoteView](https://github.com/corlassoli-utfpr/RemoteView)  
**Branch:** `refactor/frontend-vite`

## 1. Apresentação do projeto

O RemoteView é um projeto que tem como objetivo desenvolver uma plataforma de compartilhamento de tela em tempo real, permitindo que diferentes participantes entrem em sessões e visualizem as telas compartilhadas por outros usuários.

A proposta é oferecer uma interface acessível pelo navegador, sem exigir a instalação de um aplicativo pelos participantes. Cada instância poderá utilizar um servidor próprio, permitindo que diferentes pessoas hospedem suas próprias sessões.

O projeto está sendo desenvolvido utilizando JavaScript no frontend, Python com Flask no backend, MySQL para persistência de dados e Docker para facilitar a configuração do ambiente.

## 2. Arquitetura planejada

A arquitetura prevista para o projeto é composta pelos seguintes elementos:

- **Frontend:** Vite e JavaScript, responsável pela interface e pelas interações com o usuário.
- **Backend:** Flask, responsável pela lógica da aplicação, gerenciamento de sessões e comunicação entre participantes.
- **Banco de dados:** MySQL, responsável por armazenar administradores, sessões, convites e participantes.
- **Comunicação em tempo real:** WebRTC, responsável pela transmissão de áudio e vídeo das telas.
- **Sinalização:** Socket.IO, planejado para auxiliar no estabelecimento das conexões WebRTC.
- **Infraestrutura:** Docker, para facilitar a execução do servidor e do banco de dados.
- **Hospedagem do frontend:** Vercel ou outra plataforma de hospedagem de conteúdo estático.

Inicialmente, a proposta é utilizar comunicação P2P com WebRTC, considerando grupos pequenos. Alternativas como SFU poderão ser avaliadas futuramente caso exista necessidade de atender grupos maiores.

## 3. Decisões de funcionamento e segurança

Durante o planejamento, algumas decisões importantes foram estabelecidas.

### 3.1. Gerenciamento de participantes

O acesso às sessões será realizado por meio de convites privados.

O funcionamento planejado é:

1. O administrador cria uma sessão.
2. O sistema gera um convite compartilhado.
3. Outros usuários utilizam esse convite para solicitar entrada.
4. Cada solicitação fica pendente de aprovação.
5. O administrador aprova ou rejeita cada participante individualmente.

Ter acesso ao convite não significa ter acesso automático à sessão.

Também está prevista a possibilidade de revogar convites, impedindo novas solicitações de entrada.

### 3.2. Autenticação

Inicialmente, não haverá cadastro público de administradores. Cada instância terá seu próprio administrador.

As senhas deverão ser armazenadas utilizando hash, e as operações administrativas deverão exigir autenticação e autorização.

### 3.3. Banco de dados

Foi escolhido o MySQL para persistência dos dados.

As principais tabelas inicialmente planejadas são:

- `administradores`: credenciais dos administradores.
- `sessoes`: informações das sessões criadas.
- `convites`: códigos de acesso e validade dos convites.
- `participantes`: usuários que solicitaram ou obtiveram acesso às sessões.

## 4. Evolução já realizada

Até o momento, o trabalho concentrou-se principalmente na organização da estrutura do projeto e na preparação do ambiente de desenvolvimento.

### 4.1. Separação do frontend e backend

O projeto foi reorganizado, separando os arquivos da interface dos arquivos responsáveis pelo servidor.

Estrutura relevante atual:

```text
RemoteView/
├── backend/
│   ├── agent/
│   ├── controllers/
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py
│   ├── models/
│   ├── main.py
│   ├── requirements.txt
│   └── test_db.py
├── frontend/
├── docker-compose.yml
├── .dockerignore
├── .env.example
└── .gitignore
```

### 4.2. Reorganização do frontend

O frontend foi migrado para uma estrutura baseada em Vite e JavaScript.

Atualmente, a interface possui uma funcionalidade experimental de captura da própria tela utilizando `navigator.mediaDevices.getDisplayMedia()`.

Essa funcionalidade permite selecionar uma tela ou janela e visualizar sua captura no próprio navegador. Ainda não existe transmissão dessa captura para outros participantes.

### 4.3. Preparação do Docker e MySQL

Foi criado o arquivo `docker-compose.yml` para executar o MySQL 8.4 em um container.

A configuração utiliza:

- Container: `remoteview-db`.
- Imagem: `mysql:8.4`.
- Banco inicial: `remoteview`.
- Usuário específico para a aplicação.
- Volume persistente para os dados.

A porta externa 3307 é utilizada para evitar conflito com uma instalação local do MySQL na porta 3306:

```yaml
ports:
  - "3307:3306"
```

### 4.4. Integração inicial com MySQL

Foi adicionado o módulo `backend/database/db.py`, responsável por centralizar a criação de conexões com o banco usando `mysql-connector-python`.

As configurações são lidas de variáveis de ambiente. Durante o desenvolvimento local, o módulo carrega o arquivo `.env` localizado na raiz do repositório por meio de `python-dotenv`.

Também foi adicionado o script `backend/test_db.py`, que executa uma consulta simples para verificar a conexão e exibir o nome do banco e a versão do servidor.

O arquivo `.env.example` agora documenta `DB_HOST` e `DB_PORT`, além das credenciais já utilizadas pelo Docker Compose.

**Importante:** a implementação foi adicionada ao repositório, mas sua execução depende da instalação das novas dependências e da validação no ambiente local. Portanto, a conexão ainda deve ser considerada pendente de teste.

### 4.5. Dependências

O arquivo `backend/requirements.txt` contém:

```text
Flask
mss
Pillow
mysql-connector-python
python-dotenv
```

O driver MySQL estabelece a conexão com o servidor. A biblioteca `python-dotenv` carrega as configurações locais do arquivo `.env`.

## 5. Estado atual do desenvolvimento

| Componente | Situação |
|---|---|
| Separação frontend/backend | Concluída |
| Estrutura inicial do Flask | Implementada |
| Frontend com Vite | Implementado |
| Captura local de tela | Protótipo funcional |
| Docker Compose | Configurado |
| Container MySQL | Configurado; execução deve ser conferida localmente |
| Driver MySQL | Adicionado às dependências |
| Módulo de conexão Flask/MySQL | Implementado; teste local pendente |
| Script de teste da conexão | Implementado; execução pendente |
| Criação das tabelas | Pendente |
| Autenticação de administradores | Pendente |
| Gerenciamento de sessões | Pendente |
| Sistema de convites | Pendente |
| Aprovação de participantes | Pendente |
| Comunicação Socket.IO | Pendente |
| Transmissão WebRTC | Pendente |
| Compartilhamento de áudio | Pendente |

A captura de tela existente ainda utiliza uma implementação anterior baseada em `mss` e Pillow no backend. Ela deverá ser substituída pela arquitetura de transmissão WebRTC quando essa etapa começar.

## 6. Como validar a conexão com o banco

Com o arquivo `.env` configurado na raiz do repositório, execute os comandos a partir dessa pasta:

```powershell
# Instala as dependências do backend
pip install -r backend/requirements.txt

# Inicia o MySQL
docker compose up -d

# Entra na pasta do backend
cd backend

# Executa o teste de conexão
python test_db.py
```

A conexão local utiliza `127.0.0.1:3307`, correspondente ao mapeamento de portas do Docker Compose. Se o backend for executado futuramente dentro de um container na mesma rede do Compose, o endereço deverá ser alterado para o nome do serviço (`db`) e a porta interna `3306`.

## 7. Próximas etapas planejadas

**Etapa 1 — Validar a integração com o banco de dados**
- Instalar as dependências atualizadas.
- Confirmar que o container MySQL está em execução.
- Executar `backend/test_db.py`.
- Corrigir eventuais problemas de conexão.

**Etapa 2 — Estrutura do banco**
- Definir os campos e relacionamentos das tabelas.
- Criar as tabelas iniciais.
- Testar operações básicas de consulta e inserção.

**Etapa 3 — Autenticação**
- Implementar a configuração inicial do administrador.
- Implementar login e logout.
- Proteger as operações administrativas.

**Etapa 4 — Gerenciamento de sessões**
- Criar sessões.
- Listar sessões.
- Encerrar sessões.
- Associar sessões ao administrador.

**Etapa 5 — Convites e participantes**
- Gerar convites.
- Validar códigos e validade.
- Registrar solicitações de entrada.
- Implementar aprovação, rejeição e remoção de participantes.

**Etapa 6 — Comunicação em tempo real**
- Integrar Socket.IO.
- Implementar sinalização WebRTC.
- Estabelecer conexões entre participantes.
- Transmitir telas e, posteriormente, áudio.

**Etapa 7 — Integração e implantação**
- Integrar completamente frontend e backend.
- Preparar o Docker para executar também o Flask.
- Configurar a hospedagem do frontend.
- Realizar testes de funcionamento e segurança.

## 8. Organização do trabalho em grupo

Como o projeto está sendo desenvolvido em grupo, a evolução deve considerar a participação dos demais integrantes. A estrutura atual permite que o grupo discuta e valide as decisões de arquitetura antes de avançar para funcionalidades que dependam de definições compartilhadas.

## 9. Considerações finais

O desenvolvimento do RemoteView avançou na organização estrutural, na preparação do ambiente MySQL e na implementação inicial do módulo de conexão entre Python e o banco de dados.

A próxima atividade é validar essa conexão no ambiente local. Após essa confirmação, será possível avançar para a definição e criação das tabelas e, posteriormente, para a implementação das funcionalidades centrais da aplicação.
