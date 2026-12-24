"""Captura de tela sob autorização do usuário.

A captura só acontece quando o usuário pede. A imagem é temporária
e apagada após o uso, salvo se ele marcar "manter no histórico".
"""

import os
import tempfile
from datetime import datetime


def capture_screen() -> str:
    """Captura a tela principal e retorna o caminho do arquivo PNG."""
    import mss

    with mss.mss() as sct:
        shot = sct.grab(sct.monitors[1])
        path = os.path.join(
            tempfile.gettempdir(),
            f"nero-capture-{datetime.now().strftime('%Y%m%d-%H%M%S')}.png",
        )
        mss.tools.to_png(shot.rgb, (shot.width, shot.height), output=path)
        return path


def delete_capture(path: str) -> None:
    try:
        os.remove(path)
    except OSError:
        pass
