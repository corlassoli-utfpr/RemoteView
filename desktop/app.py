import tkinter as tk
from tkinter import ttk


class RemoteViewApp:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("RemoteView")
        self.janela.geometry("560x440")
        self.janela.minsize(480, 400)
        self.janela.configure(bg="#f4f6f8")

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
            text="Versão em desenvolvimento. Conexões em rede ainda não disponíveis.",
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

    def criar_cabecalho(self, titulo, descricao):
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
            "Configure a sala que será hospedada neste computador."
        )
        formulario = self.criar_formulario()
        ttk.Label(
            formulario, text="Senha da sala", style="Campo.TLabel"
        ).pack(anchor="w")
        ttk.Entry(formulario, show="*").pack(fill="x", pady=(6, 16))
        ttk.Label(
            formulario,
            text="A seleção do monitor e a inicialização da sala serão adicionadas na próxima etapa.",
            style="Descricao.TLabel", wraplength=420
        ).pack(anchor="w")
        ttk.Button(
            formulario, text="Criar sala (em desenvolvimento)",
            style="Acao.TButton", state="disabled"
        ).pack(anchor="e", pady=(18, 0))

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
            text="A conexão e a validação da senha serão implementadas na próxima etapa.",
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


def iniciar_aplicacao():
    janela = tk.Tk()
    RemoteViewApp(janela)
    janela.mainloop()
