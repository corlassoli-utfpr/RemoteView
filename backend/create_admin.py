from getpass import getpass

from services.authService import criar_administrador


def main():
    print("Configuração inicial do administrador do RemoteView")
    print("Este comando não cria contas de participantes.\n")

    usuario = input("Usuário do administrador: ").strip()

    if not usuario or len(usuario) > 80:
        print("O usuário deve conter entre 1 e 80 caracteres.")
        return

    senha = getpass("Senha (mínimo de 12 caracteres): ")
    confirmacao = getpass("Confirme a senha: ")

    if len(senha) < 12:
        print("A senha deve possuir pelo menos 12 caracteres.")
        return

    if senha != confirmacao:
        print("As senhas não conferem.")
        return

    try:
        criar_administrador(usuario, senha)
        print("Administrador inicial criado com sucesso.")
    except ValueError as erro:
        print(erro)


if __name__ == "__main__":
    main()
