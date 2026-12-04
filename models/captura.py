import mss
from PIL import Image
from io import BytesIO


def listar_monitores():
    # Obtém os monitores disponíveis no computador
    with mss.mss() as captura:
        monitores = captura.monitors[1:]

    # Organiza as informações dos monitores
    lista = []

    for indice, monitor in enumerate(monitores, start=1):
        lista.append({
            "id": indice,
            "largura": monitor["width"],
            "altura": monitor["height"]
        })

    return lista


def capturar_tela(monitor_id=1):
    # Captura a tela do monitor selecionado
    with mss.mss() as captura:
        if monitor_id < 1 or monitor_id >= len(captura.monitors):
            raise ValueError("Monitor inválido.")

        monitor = captura.monitors[monitor_id]
        imagem = captura.grab(monitor)

    # Converte a captura para uma imagem JPEG
    imagem_pil = Image.frombytes(
        "RGB",
        imagem.size,
        imagem.rgb
    )

    # Converte a imagem para bytes
    buffer = BytesIO()
    imagem_pil.save(buffer, format="JPEG", quality=70)

    return buffer.getvalue()
