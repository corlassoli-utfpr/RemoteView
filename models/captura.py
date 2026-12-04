import mss
from PIL import Image
from io import BytesIO


def capturar_tela():
    # Captura a tela principal do computador
    with mss.mss() as captura:
        monitor = captura.monitors[1]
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
