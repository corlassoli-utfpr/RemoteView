# Status do desenvolvimento

## Objetivo

Desenvolver o RemoteView como aplicativo desktop distribuído. Cada participante executará o aplicativo; um deles hospedará a sala e compartilhará a tela. O primeiro alvo é a rede local (LAN), sem servidor central, contas ou banco de dados.

## Já implementado

- [x] Captura de monitores com MSS.
- [x] Conversão da captura para JPEG com Pillow.
- [x] Servidor Flask com rotas para listar monitores e obter uma captura.
- [x] Protótipo web anterior, mantido como referência.
- [x] Janela desktop com navegação entre criar e entrar em sala.
- [x] Seleção do monitor na interface de criação.
- [x] Criação e encerramento de sala pelo anfitrião.
- [x] Inicialização do serviço HTTP em uma thread separada.
- [x] Exibição do IP local e da porta da sala.
- [x] Armazenamento da senha em memória com PBKDF2-HMAC-SHA256 e salt aleatório.
- [x] Validação de senha no serviço anfitrião.
- [x] Emissão e validação de tokens de sessão.
- [x] Proteção da rota de captura e restrição ao monitor selecionado.
- [x] Limitação de tentativas incorretas por endereço IP.
- [x] Testes automatizados para o gerenciador de sala.

## Ainda não implementado

- [ ] Entrada de participantes pela interface desktop.
- [ ] Exibição da tela recebida no computador visualizador.
- [ ] Atualização contínua da imagem no visualizador.
- [ ] Suporte e validação com múltiplos visualizadores.
- [ ] Tratamento de desconexões e falhas de rede.
- [ ] Criptografia do tráfego HTTP.
- [ ] Empacotamento para distribuição.

## Decisões de escopo

| Tema | Direção inicial |
|---|---|
| Plataforma inicial | Windows |
| Interface | Tkinter |
| Hospedagem | Um participante atua como anfitrião |
| Conexão | IP do anfitrião |
| Segurança | Senha validada pelo anfitrião e token de sessão |
| Rede | LAN inicialmente |
| Compartilhamento | Uma tela por sala |
| Participantes | Um anfitrião e múltiplos visualizadores |
| Contas, banco e servidor central | Fora da primeira versão |
| Áudio e controle remoto | Fora do escopo inicial |

## Próximas etapas

1. Implementar a entrada de uma sala pela interface desktop.
2. Implementar a visualização da captura autenticada no participante.
3. Atualizar a imagem periodicamente e validar com mais de um visualizador.
4. Tratar desconexões, encerramento e erros de rede.
5. Revisar segurança, incluindo criptografia do tráfego.
6. Configurar a geração do executável para Windows.

## Observações

- A criação de sala inicia o serviço HTTP na porta 5000, ligado a todas as interfaces de rede.
- A senha é armazenada apenas em memória como hash PBKDF2 com salt aleatório.
- O endpoint de captura exige token Bearer emitido após a validação da senha.
- O tráfego HTTP não é criptografado nesta etapa. O uso deve ficar restrito a redes locais confiáveis.
- A interface de entrada ainda não está conectada ao serviço.
- O protótipo web antigo não utiliza o fluxo de autenticação atual.
- As funcionalidades ainda não implementadas não devem ser consideradas concluídas ou testadas.
