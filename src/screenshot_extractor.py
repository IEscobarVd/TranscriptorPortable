import subprocess
from pathlib import Path

from config import FFMPEG_EXE, SCREENSHOTS_DIR


class ScreenshotExtractor:

    def __init__(self):
        SCREENSHOTS_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

    def limpiar_capturas(self):
        for archivo in SCREENSHOTS_DIR.glob("*.jpg"):
            try:
                archivo.unlink()
            except OSError:
                pass

    def capturar(
        self,
        video,
        segundo,
        indice
    ):
        video = Path(video)

        if not video.exists():
            raise FileNotFoundError(
                f"No se encontró el video:\n{video}"
            )

        if not FFMPEG_EXE.exists():
            raise FileNotFoundError(
                f"No se encontró FFmpeg:\n{FFMPEG_EXE}"
            )

        salida = (
            SCREENSHOTS_DIR
            / f"captura_{indice:03}.jpg"
        )

        comando = [
            str(FFMPEG_EXE),
            "-y",
            "-ss",
            str(max(0, segundo)),
            "-i",
            str(video),
            "-frames:v",
            "1",
            "-q:v",
            "2",
            str(salida)
        ]

        proceso = subprocess.run(
            comando,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        if proceso.returncode != 0:
            raise RuntimeError(
                "No se pudo generar la captura.\n\n"
                f"{proceso.stderr}"
            )

        if not salida.exists():
            raise FileNotFoundError(
                f"FFmpeg no creó la captura:\n{salida}"
            )

        return str(salida)

    def extraer_capturas(
        self,
        video,
        puntos
    ):
        self.limpiar_capturas()

        resultados = []

        for indice, punto in enumerate(
            puntos,
            start=1
        ):
            ruta = self.capturar(
                video=video,
                segundo=punto["inicio"],
                indice=indice
            )

            resultados.append({
                **punto,
                "captura": ruta
            })

        return resultados