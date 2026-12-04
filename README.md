# RemoteView — Implementação Original

## 1. Sobre o projeto

O RemoteView é um projeto de compartilhamento remoto de tela desenvolvido com Python e Flask.

Na implementação original, o objetivo é permitir que um computador disponibilize a captura de seus monitores para visualização por outros dispositivos conectados à mesma rede.

O sistema utiliza requisições HTTP para obter imagens da tela, que são atualizadas periodicamente no navegador.

> Esta documentação descreve a implementação original do projeto, disponível na branch `master`. A arquitetura em desenvolvimento na branch `refactor/frontend-vite` possui uma proposta diferente.

## 2. Tecnologias utilizadas

- **Python:** linguagem utilizada no backend.
- **Flask:** criação do servidor web e das rotas HTTP.
- **MSS:** captura dos monitores disponíveis no computador.
- **Pillow:** conversão das capturas para imagens JPEG.
- **HTML:** estrutura da interface.
- **CSS:** estilização da interface.
- **JavaScript:** comunicação com o servidor e atualização das imagens.

As dependências Python estão listadas em `requirements.txt`.

## 3. Organização do projeto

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

### Responsabilidade dos diretórios

- `agent/`: configuração e inicialização da aplicação Flask.
- `controllers/`: definição das rotas e tratamento das requisições.
- `models/`: implementação da captura e conversão das imagens.
- `views/`: interface HTML e arquivos estáticos.
- `main.py`: ponto de entrada do servidor.
- `requirements.txt`: dependências necessárias.

## 4. Funcionamento do sistema

O funcionamento pode ser dividido em quatro etapas:

### 4.1. Inicialização do servidor

O arquivo `main.py` importa a aplicação Flask e inicia o servidor na porta 5000:

```python
from agent import app

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        threaded=True
    )
```

O endereço `0.0.0.0` permite que o servidor aceite conexões provenientes de outros dispositivos acessíveis pela rede, e não apenas conexões locais.

### 4.2. Listagem dos monitores

O Controller disponibiliza a rota:

```http
GET /api/monitores
```

Ela solicita ao Model a lista de monitores disponíveis.

No arquivo `models/captura.py`, a função `listar_monitores()` utiliza a biblioteca MSS:

```python
def listar_monitores():
    with mss.mss() as captura:
        monitores = captura.monitors[1:]

    lista = []

    for indice, monitor in enumerate(monitores, start=1):
        lista.append({
            "id": indice,
            "largura": monitor["width"],
            "altura": monitor["height"]
        })

    return lista
```

A resposta contém informações sobre os monitores, incluindo identificador, largura e altura.

### 4.3. Captura e conversão da tela

A rota responsável por disponibilizar a imagem é:

```http
GET /api/tela/<monitor_id>
```

Também existe uma rota padrão que utiliza o monitor de identificador 1:

```http
GET /api/tela
```

O Controller chama a função `capturar_tela()` do Model.

Essa função utiliza MSS para obter a captura e Pillow para convertê-la em JPEG:

```python
imagem_pil = Image.frombytes(
    "RGB",
    imagem.size,
    imagem.rgb
)

buffer = BytesIO()
imagem_pil.save(buffer, format="JPEG", quality=70)

return buffer.getvalue()
```

A imagem é retornada como bytes, permitindo que o Controller envie o conteúdo diretamente na resposta HTTP.

### 4.4. Atualização da imagem no navegador

O arquivo `views/static/js/script.js` controla a interface e a comunicação com o servidor.

O usuário informa o endereço IP do computador que deseja visualizar. O JavaScript utiliza esse endereço para consultar a API:

```javascript
servidor = `http://${ip}:5000`;

const resposta = await fetch(
    `${servidor}/api/monitores`
);
```

Após receber a lista de monitores, a interface permite selecionar qual deles será exibido.

A atualização da imagem acontece por meio da alteração do atributo `src` do elemento HTML `<img>`:

```javascript
imagem.src = `${endereco}?t=${Date.now()}`;
```

O parâmetro baseado no horário atual evita que o navegador reutilize uma imagem armazenada em cache.

Quando uma imagem é carregada corretamente, o JavaScript agenda uma nova atualização após 500 milissegundos:

```javascript
imagem.onload = function() {
    if (!endereco) {
        return;
    }

    status.textContent =
        "Conectado — recebendo compartilhamento.";

    agendarAtualizacao(500);
};
```

Caso ocorra uma falha, uma nova tentativa é agendada após 1,5 segundo.

Portanto, a transmissão original funciona por meio de requisições HTTP periódicas, e não por um fluxo contínuo de vídeo.

## 5. Execução do projeto

### 5.1. Pré-requisitos

- Python instalado.
- Git instalado (caso o projeto seja obtido pelo GitHub).
- Computador com monitor disponível para captura.

### 5.2. Clonar o repositório

```powershell
git clone https://github.com/corlassoli-utfpr/RemoteView.git

cd RemoteView
```

Para utilizar especificamente a implementação original:

```powershell
git switch master
```

### 5.3. Criar o ambiente virtual

```powershell
python -m venv venv
```

Ativar o ambiente:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5.4. Instalar as dependências

```powershell
pip install -r requirements.txt
```

### 5.5. Iniciar o servidor

```powershell
python main.py
```

O servidor será iniciado na porta 5000.

## 6. Acesso pela rede

Para permitir que outro dispositivo visualize a tela:

1. Inicie o servidor no computador cuja tela será compartilhada.
2. Identifique o endereço IP desse computador utilizando:

```powershell
ipconfig
```

3. Verifique se os dispositivos conseguem se comunicar pela rede.
4. Caso o Firewall do Windows bloqueie a conexão, permita o tráfego de entrada na porta TCP 5000 para a rede confiável utilizada.
5. Abra a interface do projeto no navegador e informe o IP do computador que está compartilhando a tela.
6. Clique em **Conectar** e selecione o monitor desejado.

A interface permite encerrar a conexão pelo botão **Desconectar**.

## 7. Limitações da implementação original

A versão original atende ao objetivo inicial de captura e visualização remota, mas possui algumas limitações:

- A atualização da tela depende de requisições HTTP periódicas.
- As imagens são transmitidas individualmente em formato JPEG.
- Não existe transmissão de áudio.
- Não há autenticação ou controle de acesso dos participantes.
- Não existe gerenciamento de sessões ou convites.
- A comunicação utiliza HTTP sem criptografia.
- O desempenho depende da frequência de atualização, da resolução das imagens e das condições da rede.

Por essas características, a implementação é mais adequada para testes e utilização em redes confiáveis do que para disponibilização pública na internet.

**Importante:** não exponha essa versão diretamente à internet sem implementar mecanismos adequados de autenticação, autorização e proteção da comunicação.

## 8. Evolução do projeto

A implementação original serviu como ponto de partida para o desenvolvimento do RemoteView.

Posteriormente, foi iniciada uma refatoração para separar o frontend do backend e preparar uma arquitetura mais adequada ao compartilhamento em tempo real.

A nova proposta está sendo desenvolvida na branch:

[`refactor/frontend-vite`](https://github.com/corlassoli-utfpr/RemoteView/tree/refactor/frontend-vite)

Nessa etapa, estão sendo planejados:

- Frontend independente utilizando Vite.
- Backend separado da interface.
- Banco de dados MySQL.
- Execução do servidor por Docker.
- Gerenciamento de sessões e participantes.
- Controle de acesso por convites e aprovação.
- Transmissão de tela e áudio utilizando WebRTC.

A branch `master` permanece como referência da implementação original, enquanto a branch de refatoração concentra o desenvolvimento da nova arquitetura.