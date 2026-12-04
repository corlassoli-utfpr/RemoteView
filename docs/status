# RemoteView — Relatório de evolução do projeto

**Data:** 04/12/2026  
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

Estrutura atual:

```text
RemoteView/
├── backend/
│   ├── agent/
│   │   ├── __init__.py
│   │   └── app.py
│   ├── controllers/
│   │   └── telaCtrl.py
│   ├── models/
│   │   └── captura.py
│   ├── main.py
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── main.js
│   │   └── style.css
│   ├── index.html
│   ├── package.json
│   ├── package-lock.json
│   └── vite.config.js
├── docker-compose.yml
├── .dockerignore
├── .env.example
└── .gitignore
```

A separação permite desenvolver e testar cada parte independentemente.

### 4.2. Reorganização do frontend

O frontend foi migrado para uma estrutura baseada em Vite e JavaScript.

Também foram removidos arquivos e recursos desnecessários que vinham do template inicial do Vite.

Atualmente, a interface possui uma funcionalidade experimental de captura da própria tela utilizando `navigator.mediaDevices.getDisplayMedia()`.

Essa funcionalidade permite selecionar uma tela ou janela e visualizar sua captura no próprio navegador.

Ainda não existe transmissão dessa captura para outros participantes.

### 4.3. Preparação do Docker e MySQL

Foi criado o arquivo `docker-compose.yml` para executar o MySQL 8.4 em um container.

A configuração utiliza:

- Container: `remoteview-db`.
- Imagem: `mysql:8.4`.
- Banco inicial: `remoteview`.
- Usuário específico para a aplicação.
- Volume persistente: `remoteview_mysql_data`.

Inicialmente, houve um conflito porque a porta 3306 já estava sendo utilizada pelo MySQL instalado no Windows.

A configuração foi ajustada para utilizar a porta externa 3307, mantendo a porta interna 3306.

Mapeamento atual:

```yaml
ports:
  - "3307:3306"
```

O container foi iniciado com sucesso utilizando:

```powershell
docker compose up -d
```

E sua execução foi confirmada com:

```powershell
docker compose ps
```

O container apresentou status `Up`.

### 4.4. Configuração das dependências

O arquivo `backend/requirements.txt` foi atualizado para incluir o driver de conexão com MySQL.

Dependências atuais:

```text
Flask
mss
Pillow
mysql-connector-python
```

O driver `mysql-connector-python` permitirá que o backend Python estabeleça conexões com o banco de dados.

### 4.5. Configuração de variáveis de ambiente

Foi criado o arquivo `.env.example` para documentar as variáveis necessárias para executar o ambiente.

As variáveis definidas são:

```env
DB_ROOT_PASSWORD=sua_senha_root
DB_NAME=remoteview
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
```

O arquivo `.env` deverá ser criado localmente com as credenciais reais.

Ele está protegido pelo `.gitignore`, evitando que senhas sejam publicadas no GitHub.

Também foram adicionados arquivos `.gitignore` e `.dockerignore` para evitar o versionamento ou envio desnecessário de arquivos temporários, ambientes virtuais e configurações locais.

## 5. Estado atual do desenvolvimento

É importante diferenciar o que já foi implementado daquilo que ainda está planejado.

| Componente | Situação |
|---|---|
| Separação frontend/backend | Concluída |
| Estrutura inicial do Flask | Implementada |
| Frontend com Vite | Implementado |
| Captura local de tela | Protótipo funcional |
| Docker Compose | Configurado |
| Container MySQL | Iniciado e verificado |
| Driver MySQL | Adicionado às dependências |
| Conexão Flask/MySQL | Pendente |
| Criação das tabelas | Pendente |
| Autenticação de administradores | Pendente |
| Gerenciamento de sessões | Pendente |
| Sistema de convites | Pendente |
| Aprovação de participantes | Pendente |
| Comunicação Socket.IO | Pendente |
| Transmissão WebRTC | Pendente |
| Compartilhamento de áudio | Pendente |

A captura de tela existente ainda utiliza uma implementação anterior baseada em `mss` e Pillow no backend. Ela deverá ser substituída pela arquitetura de transmissão WebRTC quando essa etapa começar.

## 6. Próximas etapas planejadas

Quando o desenvolvimento for retomado, a sequência sugerida é:

**Etapa 1 — Integração com o banco de dados**
- Criar o módulo `backend/database/db.py`.
- Configurar a conexão entre Flask e MySQL.
- Testar a conexão.
- Criar as tabelas iniciais.

**Etapa 2 — Autenticação**
- Implementar cadastro inicial do administrador.
- Implementar login e logout.
- Proteger as operações administrativas.

**Etapa 3 — Gerenciamento de sessões**
- Criar sessões.
- Listar sessões.
- Encerrar sessões.
- Associar sessões ao administrador.

**Etapa 4 — Convites e participantes**
- Gerar convites.
- Validar códigos e validade.
- Registrar solicitações de entrada.
- Implementar aprovação, rejeição e remoção de participantes.

**Etapa 5 — Comunicação em tempo real**
- Integrar Socket.IO.
- Implementar sinalização WebRTC.
- Estabelecer conexões entre participantes.
- Transmitir telas e, posteriormente, áudio.

**Etapa 6 — Integração e implantação**
- Integrar completamente frontend e backend.
- Preparar o Docker para executar também o Flask.
- Configurar a hospedagem do frontend.
- Realizar testes de funcionamento e segurança.

## 7. Organização do trabalho em grupo

Como o projeto está sendo desenvolvido em grupo, a próxima etapa deve considerar a participação dos demais integrantes.

A estrutura atual permite que o grupo discuta e valide as decisões de arquitetura antes de avançar para funcionalidades que dependam de definições compartilhadas.

Alguns pontos que podem ser discutidos:

- Divisão de responsabilidades entre frontend, backend e infraestrutura.
- Modelo definitivo de sessões e participantes.
- Funcionamento dos convites e aprovação de acesso.
- Estratégia de transmissão WebRTC.
- Necessidades de compartilhamento de áudio.
- Escopo da primeira versão funcional.

## 8. Considerações finais

Até o momento, o desenvolvimento do RemoteView concentrou-se na preparação estrutural do projeto, na organização do frontend e backend e na configuração do ambiente de banco de dados.

O ambiente MySQL já está sendo executado por meio do Docker, e as dependências necessárias para sua integração com Python foram adicionadas.

Entretanto, as funcionalidades centrais da aplicação, como autenticação, gerenciamento de sessões, convites e transmissão entre participantes, ainda não foram implementadas.

A próxima fase deverá priorizar a integração do backend com o banco de dados e a implementação gradual das funcionalidades, considerando também as definições e a divisão de tarefas entre os integrantes do grupo.