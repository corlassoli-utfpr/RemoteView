import argparse

from agent.app import app as servidor
from desktop import iniciar_aplicacao


def main():
    parser = argparse.ArgumentParser(description="RemoteView")
    parser.add_argument(
        "--web",
        action="store_true",
        help="Inicia o protótipo web em vez da interface desktop."
    )
    args = parser.parse_args()

    if args.web:
        servidor.run(host="0.0.0.0", port=5000, threaded=True)
    else:
        iniciar_aplicacao()


if __name__ == "__main__":
    main()
