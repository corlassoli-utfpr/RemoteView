import socket
import tkinter as tk
from tkinter import messagebox, ttk

from agent.app import gerenciador_sala
from agent.servidor import ServidorSala
from models import captura


class RemoteViewApp:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("RemoteView")
        self.janela.geometry("560x460")
        self.janela.minsize(480, 400)
        self.janela.configure(bg="#f4f6f8")
        self.servidor = None

        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure("Titulo.TLabel", background="#f4f6f8",
                         foreground="#17212b", font=("Segoe UI", 22, "bold"))
        estilo.configure("Descricao.TLabel", background="#f4f6f8",
                         foreground="#536170", font=("Segoe UI", 10))
        estilo.configure("Secao.TLabel", background="#ffffff",
                         foreground="#17212b", font=("Segoe UI", 14, "bold"))
        estilo.configure("Campo.TLabel", background="#ffffff",
                         foreground="#344252", font=("Segoe UI", 10))
        estilo.configure("Acao.TButton", font=("Segoe UI", 10, "bold"),
                         padding=(12, 9))

        self.conteudo = tk.Frame(janela, bg="#f4f6f8")
        self.conteudo.pack(fill="both", expand=True, padx=32, pady=28)
        self.janela.protocol("WM_DELETE_WINDOW", self.fechar_aplicacao)
        self.mostrar_inicio()

    def limpar_conteudo(self):
        for componente in self.conteudo.winfo_children():
            componente.destroy()

    def mostrar_inicio(self):
        self.limpar_conteudo()
        ttk.Label(self.conteudo, text="RemoteView",
                  style="Titulo.TLabel").pack(anchor="w")
        ttk.Label(
            self.conteudo,
            text="Compartilhe sua tela com outros participantes da rede.",
            style="Descricao.TLabel"
        ).pack(anchor="w", pady=(5, 26))

        self.criar_cartao(
            "Criar sala",
            "Compartilhe a tela deste computador e permita que outras pessoas se conectem.",
            "Criar sala",
            self.mostrar_criar_sala
        )
        self.criar_cartao(
            "Entrar em uma sala",
            "Conecte-se informando o endereço IP do anfitrião e a senha.",
            "Entrar em sala",
            self.mostrar_entrar_sala
        )
        ttk.Label(
            self.conteudo,
            text="A conexão de visualizadores será habilitada na próxima etapa.",
            style="Descricao.TLabel",
            wraplength=480
        ).pack(anchor="w", pady=(20, 0))

    def criar_cartao(self, titulo, descricao, texto_botao, comando):
        cartao = tk.Frame(
            self.conteudo, bg="#ffffff", highlightbackground="#dce2e8",
            highlightthickness=1, padx=18, pady=15
        )
        cartao.pack(fill="x", pady=7)
        ttk.Label(cartao, text=titulo, style="Secao.TLabel").pack(anchor="w")
        ttk.Label(
            cartao, text=descricao, style="Descricao.TLabel", wraplength=430
        ).pack(anchor="w", pady=(5, 12))
        ttk.Button(
            cartao, text=texto_botao, style="Acao.TButton", command=comando
        ).pack(anchor="e")

    def criar_cabecalho(self, titulo, descricao, mostrar_voltar=True):
        if mostrar_voltar:
            ttk.Button(
                self.conteudo, text="Voltar", command=self.mostrar_inicio
            ).pack(anchor="w", pady=(0, 22))
        ttk.Label(
            self.conteudo, text=titulo, style="Titulo.TLabel"
        ).pack(anchor="w")
        ttk.Label(
            self.conteudo, text=descricao, style="Descricao.TLabel",
            wraplength=470
        ).pack(anchor="w", pady=(5, 24))

    def mostrar_criar_sala(self):
        self.limpar_conteudo()
        self.criar_cabecalho(
            "Criar sala",
            "Defina uma senha e escolha qual monitor será compartilhado."
        )

        formulario = self.criar_formulario()
        ttk.Label(
            formulario, text="Senha da sala (mínimo de 6 caracteres)",
            style="Campo.TLabel"
        ).pack(anchor="w")
        self.campo_senha = ttk.Entry(formulario, show="*")
        self.campo_senha.pack(fill="x", pady=(6, 16))

        ttk.Label(
            formulario, text="Monitor", style="Campo.TLabel"
        ).pack(anchor="w")
        try:
            self.monitores = captura.listar_monitores()
        except Exception as erro:
            messagebox.showerror(
                "Erro ao listar monitores",
                f"Não foi possível identificar os monitores: {erro}"
            )
            self.monitores = []

        self.opcoes_monitores = {
            f"Monitor {monitor['id']} — {monitor['largura']}x{monitor['altura']}":
                monitor["id"]
            for monitor in self.monitores
        }
        self.monitor_var = tk.StringVar()
        self.seletor_monitor = ttk.Combobox(
            formulario,
            textvariable=self.monitor_var,
            values=list(self.opcoes_monitores),
            state="readonly"
        )
        self.seletor_monitor.pack(fill="x", pady=(6, 16))

        if self.opcoes_monitores:
            self.seletor_monitor.current(0)

        ttk.Button(
            formulario, text="Criar sala", style="Acao.TButton",
            command=self.criar_sala
        ).pack(anchor="e", pady=(8, 0))

    def criar_sala(self):
        senha = self.campo_senha.get()
        monitor_id = self.opcoes_monitores.get(self.monitor_var.get())

        if len(senha) < 6:
            messagebox.showwarning(
                "Senha inválida",
                "A senha deve ter pelo menos 6 caracteres."
            )
            return

        if monitor_id is None:
            messagebox.showwarning(
                "Monitor não selecionado",
                "Selecione um monitor para compartilhar."
            )
            return

        try:
            gerenciador_sala.criar(senha, monitor_id)
            self.servidor = ServidorSala()
            self.servidor.iniciar()
            self.campo_senha.delete(0, tk.END)
        except (ValueError, RuntimeError) as erro:
            gerenciador_sala.encerrar()
            self.servidor = None
            messagebox.showerror("Não foi possível criar a sala", str(erro))
            return

        self.mostrar_sala_ativa(monitor_id)

    def mostrar_sala_ativa(self, monitor_id):
        self.limpar_conteudo()
        self.criar_cabecalho(
            "Sala ativa",
            "O compartilhamento está hospedado neste computador.",
            mostrar_voltar=False
        )

        formulario = self.criar_formulario()
        endereco = obter_ip_local()

        ttk.Label(
            formulario, text="Endereço para conexão",
            style="Campo.TLabel"
        ).pack(anchor="w")
        ttk.Label(
            formulario, text=f"{endereco}:5000",
            style="Secao.TLabel"
        ).pack(anchor="w", pady=(4, 16))

        ttk.Label(
            formulario, text=f"Monitor compartilhado: {monitor_id}",
            style="Campo.TLabel"
        ).pack(anchor="w", pady=(0, 12))
        ttk.Label(
            formulario,
            text="Mantenha este aplicativo aberto para que a sala continue disponível.",
            style="Descricao.TLabel", wraplength=420
        ).pack(anchor="w")

        ttk.Button(
            formulario, text="Encerrar sala", style="Acao.TButton",
            command=self.encerrar_sala
        ).pack(anchor="e", pady=(22, 0))

    def mostrar_entrar_sala(self):
        self.limpar_conteudo()
        self.criar_cabecalho(
            "Entrar em uma sala",
            "Informe os dados fornecidos pela pessoa que está hospedando a sala."
        )
        formulario = self.criar_formulario()
        ttk.Label(
            formulario, text="Endereço IP do anfitrião", style="Campo.TLabel"
        ).pack(anchor="w")
        ttk.Entry(formulario).pack(fill="x", pady=(6, 16))
        ttk.Label(
            formulario, text="Senha da sala", style="Campo.TLabel"
        ).pack(anchor="w")
        ttk.Entry(formulario, show="*").pack(fill="x", pady=(6, 16))
        ttk.Label(
            formulario,
            text="A conexão de visualizadores será implementada na próxima etapa.",
            style="Descricao.TLabel", wraplength=420
        ).pack(anchor="w")
        ttk.Button(
            formulario, text="Conectar (em desenvolvimento)",
            style="Acao.TButton", state="disabled"
        ).pack(anchor="e", pady=(18, 0))

    def criar_formulario(self):
        formulario = tk.Frame(
            self.conteudo, bg="#ffffff", padx=18, pady=18,
            highlightbackground="#dce2e8", highlightthickness=1
        )
        formulario.pack(fill="x")
        return formulario

    def encerrar_sala(self):
        gerenciador_sala.encerrar()
        if self.servidor:
            self.servidor.encerrar()
            self.servidor = None
        self.mostrar_inicio()

    def fechar_aplicacao(self):
        self.encerrar_sala()
        self.janela.destroy()


def obter_ip_local():
    """Identifica o endereço IPv4 usado pela rede local."""
    conexao = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        conexao.connect(("192.0.2.1", 1))
        return conexao.getsockname()[0]
    except OSError:
        return "IP indisponível"
    finally:
        conexao.close()


def iniciar_aplicacao():
    janela = tk.Tk()
    RemoteViewApp(janela)
    janela.mainloop()
