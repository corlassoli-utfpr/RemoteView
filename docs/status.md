# Status do desenvolvimento

## Objetivo

Desenvolver o RemoteView como aplicativo desktop distribuído. Cada participante executará o aplicativo; um deles hospedará a sala e compartilhará a tela. O primeiro alvo é a rede local (LAN), sem servidor central, contas ou banco de dados.

## Já implementado

- [x] Captura de monitores com MSS.
- [x] Conversão da captura para JPEG com Pillow.
- [x] Servidor Flask com rotas para listar monitores e obter uma captura.
- [x] Protótipo web que consulta o servidor e atualiza a imagem.
- [x] Janela desktop inicial com navegação entre criar e entrar em sala.
- [x] Formulários visuais iniciais para senha e endereço IP.
- [x] Inicialização do protótipo web separadamente por meio de --web.

## Ainda não implementado

- [ ] Inicialização do serviço anfitrião pela interface desktop.
- [ ] Seleção de monitor pela interface desktop.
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
| Plataforma inicial | Windows |
| Interface | Tkinter |
| Hospedagem | Um participante atua como anfitrião |
| Conexão | IP do anfitrião |
| Segurança | Senha validada pelo anfitrião |
| Rede | LAN inicialmente |
| Compartilhamento | Uma tela por sala |
| Participantes | Um anfitrião e múltiplos visualizadores |
| Contas, banco e servidor central | Fora da primeira versão |
| Áudio e controle remoto | Fora do escopo inicial |

## Próximas etapas

1. Integrar a interface desktop ao serviço local de captura.
2. Implementar criação e encerramento de sala.
3. Implementar entrada por IP e senha, com validação no anfitrião.
4. Validar a transmissão entre dois computadores na mesma rede.
5. Expandir para múltiplos visualizadores.
6. Revisar segurança, estabilidade e distribuição para Windows.

## Observações

- A interface desktop atual é apenas a estrutura inicial de navegação e formulários; os botões de ação estão desabilitados.
- A implementação web utiliza polling HTTP de imagens JPEG; não é uma transmissão contínua de vídeo.
- O protótipo web não implementa salas ou autenticação.
- A branch refactor/frontend-vite é um experimento separado.
- As funcionalidades ainda não implementadas não devem ser consideradas concluídas ou testadas.
