# RemoteView — Relatório de evolução do projeto

**Data:** 19/12/2026  
**Repositório:** [corlassoli-utfpr/RemoteView](https://github.com/corlassoli-utfpr/RemoteView)  
**Branch:** `refactor/frontend-vite`

## 1. Apresentação

O RemoteView é uma plataforma em desenvolvimento para compartilhamento de tela em tempo real. A proposta é permitir que participantes acessem sessões pelo navegador, sem instalar um aplicativo cliente.

A arquitetura utiliza JavaScript com Vite no frontend, Python com Flask no backend, MySQL para persistência e Docker para o ambiente de banco de dados. A transmissão será implementada futuramente com WebRTC e Socket.IO para sinalização.

## 2. Decisões de funcionamento

- Cada instância terá um administrador, sem cadastro público de administradores.
- O administrador poderá criar sessões.
- Cada sessão terá um convite compartilhado, revogável e com validade opcional.
- Cada uso do convite gera uma solicitação individual.
- O administrador aprova ou rejeita cada solicitação.
- Revogar o convite impede novas solicitações, mas não remove participantes já aprovados.
- Estados dos participantes: `pendente`, `aprovado`, `rejeitado` e `removido`.

## 3. Estrutura do banco de dados

O MySQL 8.4 é executado pelo Docker Compose, com a porta 3307 do host mapeada para a porta 3306 do container. O backend local conecta-se por `127.0.0.1:3307`.

As tabelas estão definidas em `backend/database/schema.sql`:

| Tabela | Responsabilidade |
|---|---|
| `administradores` | Usuário e hash da senha do administrador. |
| `sessoes` | Sessões e administrador responsável. |
| `convites` | Hash do código, validade e estado do convite. |
| `participantes` | Solicitações individuais e seus estados. |

### 3.1. Relacionamentos e regras

- Um administrador pode possuir várias sessões.
- Cada sessão possui no máximo um convite compartilhado.
- Um convite pode originar várias solicitações.
- Cada participante pertence à sessão associada ao convite utilizado.
- A exclusão de uma sessão remove seu convite e as solicitações dependentes.
- Administradores referenciados por sessões não podem ser excluídos diretamente.

O código do convite será armazenado como hash SHA-256 hexadecimal (`codigo_hash`), não em texto puro. A geração e validação serão implementadas na camada de aplicação. O campo `senha_hash` armazenará somente um hash de senha produzido por algoritmo apropriado; nunca a senha em texto puro.

### 3.2. Inicialização

O script `backend/init_db.py` lê o arquivo SQL e cria as tabelas caso ainda não existam. Pode ser executado novamente sem recriar tabelas existentes.

A partir da raiz do repositório:

```powershell
cd backend
python init_db.py
```

O script utiliza a conexão centralizada em `database/db.py`. Nenhum administrador é inserido nesta etapa; a configuração inicial será tratada na etapa de autenticação.

## 4. Estado atual

| Componente | Situação |
|---|---|
| Separação frontend/backend | Implementada |
| Frontend com Vite | Implementado |
| Captura local de tela | Protótipo funcional |
| Docker Compose / MySQL | Configurado |
| Conexão Flask/MySQL | Implementada e testada localmente |
| Definição das tabelas iniciais | Implementada |
| Script de inicialização do esquema | Implementado; execução local pendente |
| Autenticação de administrador | Pendente |
| Gerenciamento de sessões | Pendente |
| Convites e participantes | Pendente |
| Socket.IO e sinalização | Pendente |
| Transmissão WebRTC | Pendente |

A captura de tela atual ainda utiliza `mss` e Pillow no backend. Ela será substituída pela transmissão WebRTC futuramente.

## 5. Próximas etapas

1. Executar `python init_db.py` e conferir as tabelas no MySQL.
2. Implementar a configuração inicial e autenticação do administrador.
3. Implementar criação e encerramento de sessões.
4. Implementar convites, solicitações e aprovação de participantes.
5. Integrar Socket.IO e sinalização WebRTC.
6. Integrar transmissão de tela e, posteriormente, áudio.
7. Preparar a execução do backend em Docker e realizar testes de segurança.

## 6. Considerações finais

A conexão entre o backend e o MySQL foi validada no ambiente local. A estrutura inicial do banco está definida em um arquivo SQL versionado, com um script Python para inicializar as tabelas. A próxima validação é executar esse script no ambiente de desenvolvimento antes de implementar autenticação e gerenciamento.
