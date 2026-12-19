# Status do desenvolvimento

## Objetivo atual

Desenvolver o RemoteView como um aplicativo desktop distribuído: cada participante executa o aplicativo, enquanto o computador anfitrião cria e gerencia a sala e disponibiliza a tela compartilhada.

O primeiro alvo é a comunicação em rede local (LAN), sem servidor central, contas ou banco de dados.

## Estado atual

### Já existe

- [x] Captura de monitores com MSS.
- [x] Conversão da captura para JPEG com Pillow.
- [x] Servidor Flask com endpoints para listar monitores e obter uma captura.
- [x] Interface web simples para conectar ao servidor e atualizar a imagem periodicamente.

### Ainda não implementado

- [ ] Aplicação desktop integrada.
- [ ] Criação e encerramento de salas.
- [ ] Geração e validação de senha no anfitrião.
- [ ] Entrada de participantes por IP e senha.
- [ ] Controle de sessões autorizadas.
- [ ] Transmissão para múltiplos visualizadores.
- [ ] Tratamento de desconexões e encerramento.
- [ ] Empacotamento para distribuição.

## Decisões de escopo

| Tema | Direção inicial |
|---|---|
| Modelo de execução | Aplicativo instalado/executado em cada participante |
| Hospedagem | Um dos participantes atua como anfitrião |
| Conexão | Endereço IP do anfitrião |
| Segurança da sala | Senha validada pelo anfitrião |
| Rede | LAN inicialmente |
| Compartilhamento | Uma tela por sala |
| Participantes | Um anfitrião e múltiplos visualizadores |
| Contas e banco de dados | Não serão necessários na primeira versão |
| Servidor central | Não será utilizado na primeira versão |
| Áudio e controle remoto | Fora do escopo inicial |

## Decisões técnicas pendentes

- Biblioteca ou framework para a interface desktop.
- Tecnologia de transmissão de imagem.
- Mecanismo de autenticação e manutenção das sessões da sala.
- Estratégia de empacotamento e distribuição.

Essas escolhas devem considerar simplicidade, latência, qualidade de imagem, consumo de CPU/rede e facilidade de instalação.

## Próximas etapas

1. Definir a experiência da aplicação desktop e sua integração com o serviço local.
2. Implementar o fluxo de criação e encerramento de sala.
3. Implementar entrada por IP e senha, com validação no anfitrião.
4. Validar a transmissão entre dois computadores na mesma rede.
5. Expandir para múltiplos visualizadores.
6. Revisar segurança, estabilidade e distribuição.

## Observações

- A implementação existente é um protótipo web baseado em polling HTTP de imagens JPEG; não é uma transmissão contínua de vídeo.
- A interface atual não implementa salas ou autenticação.
- A branch `refactor/frontend-vite` é um experimento arquitetural separado e não faz parte deste desenvolvimento.
- Os itens acima descrevem o estado conhecido do repositório; funcionalidades não marcadas como concluídas ainda precisam ser implementadas e testadas.
