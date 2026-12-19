# RemoteView — Estado da branch cliente-servidor

**Atualizado em:** 19/12/2026  
**Repositório:** [corlassoli-utfpr/RemoteView](https://github.com/corlassoli-utfpr/RemoteView)  
**Branch:** `refactor/frontend-vite`

## 1. Objetivo desta branch

Esta branch implementa a proposta cliente-servidor do RemoteView: um computador executa uma instância do sistema e atua como servidor. Os demais usuários acessam essa instância pelo navegador, utilizando o IP do computador servidor e não precisam instalar o projeto.

O computador servidor será responsável pelo backend, pelo banco de dados e pelo gerenciamento das sessões. A transmissão de tela entre os participantes será feita futuramente com WebRTC.

## 2. Separação das propostas do repositório

O repositório mantém duas linhas de desenvolvimento com objetivos diferentes:

| Branch | Proposta | Modelo |
|---|---|---|
| `refactor/frontend-vite` | Uma máquina hospeda a instância; participantes acessam pelo navegador usando o IP do servidor. | Cliente-servidor |
| `master` | Cada usuário executa sua própria aplicação e estabelece conexões com outros participantes, sem um servidor central permanente. | Distribuída |

As duas propostas devem permanecer independentes. As decisões e implementações desta documentação referem-se exclusivamente à branch `refactor/frontend-vite`.

A ausência de um servidor central na proposta distribuída não elimina necessariamente a necessidade de mecanismos auxiliares de descoberta, sinalização ou travessia de NAT. Esses aspectos deverão ser avaliados na linha correspondente.

## 3. Arquitetura planejada

- **Frontend:** JavaScript com Vite.
- **Backend:** Python com Flask.
- **Persistência:** MySQL.
- **Ambiente do banco:** Docker Compose.
- **Comunicação em tempo real:** Socket.IO para sinalização.
- **Transmissão de tela:** WebRTC, inicialmente P2P para grupos pequenos.
- **Acesso dos participantes:** navegador, através do endereço de rede do computador servidor.

Uma solução SFU poderá ser avaliada futuramente se o uso com grupos maiores justificar essa complexidade.

## 4. Funcionamento previsto

- Cada instância terá um administrador, sem cadastro público de administradores.
- O administrador poderá criar sessões.
- Cada sessão terá um convite compartilhado, revogável e com validade opcional.
- Cada uso do convite gera uma solicitação individual.
- O administrador aprova ou rejeita cada solicitação.
- Revogar o convite impede novas solicitações, mas não remove participantes já aprovados.
- Estados dos participantes: `pendente`, `aprovado`, `rejeitado` e `removido`.

## 5. Estrutura do banco de dados

O MySQL 8.4 é executado pelo Docker Compose, com a porta 3307 do host mapeada para a porta 3306 do container. No ambiente local, o backend conecta-se por `127.0.0.1:3307`.

As tabelas estão definidas em `backend/database/schema.sql`:

| Tabela | Responsabilidade |
|---|---|
| `administradores` | Usuário e hash da senha do administrador. |
| `sessoes` | Sessões e administrador responsável. |
| `convites` | Hash do código, validade e estado do convite. |
| `participantes` | Solicitações individuais e seus estados. |

Regras principais:

- Um administrador pode possuir várias sessões.
- Cada sessão possui no máximo um convite compartilhado.
- Um convite pode originar várias solicitações.
- A chave estrangeira composta garante que o participante pertence à sessão associada ao convite.
- A exclusão de uma sessão remove seu convite e as solicitações dependentes.
- Administradores referenciados por sessões não podem ser excluídos diretamente.

O código do convite será armazenado como hash SHA-256 hexadecimal (`codigo_hash`). A geração e validação ainda serão implementadas. O campo `senha_hash` armazenará somente o hash da senha, nunca a senha em texto puro.

### Inicialização do banco

Na raiz do repositório, configure o arquivo `.env` a partir de `.env.example`, inicie o MySQL e execute:

```powershell
docker compose up -d
cd backend
pip install -r requirements.txt
python init_db.py
python test_db.py
```

O script `init_db.py` lê `database/schema.sql` e cria as tabelas caso ainda não existam. A conexão com o MySQL foi testada localmente; a execução do script de inicialização do esquema ainda precisa ser confirmada no ambiente de desenvolvimento.

## 6. Implementações existentes

| Componente | Situação |
|---|---|
| Separação frontend/backend | Implementada |
| Frontend com Vite | Implementado |
| Demonstração de captura local com `getDisplayMedia()` | Implementada |
| Backend Flask escutando em `0.0.0.0:5000` | Implementado |
| Rotas experimentais de monitores e captura JPEG | Implementadas |
| Docker Compose com MySQL 8.4 | Configurado |
| Conexão Flask/MySQL | Implementada e testada localmente |
| Esquema inicial das tabelas | Implementado |
| Script de inicialização do esquema | Implementado; execução local pendente de confirmação |

### Limitações importantes do estado atual

- A captura de tela do frontend é uma demonstração local: o vídeo selecionado é exibido no próprio navegador.
- As rotas `/api/monitores` e `/api/tela` são um protótipo separado, que captura a tela do computador onde o backend está executando e retorna uma imagem JPEG.
- Ainda não existe transmissão de tela entre participantes.
- O backend não entrega o frontend como aplicação integrada; o Vite é executado separadamente em desenvolvimento.
- O proxy do Vite encaminha `/api` para `http://localhost:5000`, configuração voltada ao desenvolvimento local.
- O backend escutar em `0.0.0.0` permite conexões de rede às suas rotas, mas não torna a aplicação completa pronta para uso remoto.
- `getDisplayMedia()` exige contexto seguro, normalmente HTTPS ou localhost. Acesso por HTTP usando o IP da rede não é suficiente para assumir que a captura funcionará em outros computadores.

## 7. Próximas etapas

1. Confirmar a criação das tabelas executando `python init_db.py` e verificar a estrutura no MySQL.
2. Implementar a configuração inicial e autenticação do administrador.
3. Implementar criação, listagem e encerramento de sessões.
4. Implementar convites, solicitações e aprovação/rejeição/remoção de participantes.
5. Integrar Socket.IO e sinalização WebRTC.
6. Implementar transmissão de tela entre participantes e avaliar áudio.
7. Integrar a entrega do frontend com o backend ou definir uma hospedagem acessível na rede.
8. Preparar HTTPS, firewall, autorização e demais medidas de segurança.
9. Containerizar o backend e validar a implantação em uma máquina servidora.

## 8. Critérios para considerar esta branch funcionalmente concluída

A branch estará pronta para ser considerada concluída quando:

- O servidor puder ser iniciado em uma única máquina por um procedimento documentado.
- Outros computadores da rede puderem acessar a interface pelo IP do servidor, sem instalar o projeto.
- O administrador puder autenticar-se e gerenciar sessões.
- Convites e aprovação de participantes funcionarem conforme as regras definidas.
- A tela puder ser transmitida em tempo real aos participantes autorizados.
- O acesso remoto estiver protegido e testado, incluindo HTTPS e regras de rede.
- A implantação e o comportamento forem validados em mais de um computador.

## 9. Referências

- [README do projeto](../README.md)
- [Repositório RemoteView](https://github.com/corlassoli-utfpr/RemoteView)
