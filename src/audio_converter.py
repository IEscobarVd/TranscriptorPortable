import subprocess
from pathlib import Path

from config import (
    FFMPEG_EXE,
    TEMP_AUDIO,
    SAMPLE_RATE,
    CHANNELS
)


class AudioConverter:

    VIDEO_EXTENSIONS = {
        ".mp4",
        ".mkv",
        ".avi",
        ".mov",
        ".wmv",
        ".flv",
        ".webm",
        ".mpeg",
        ".mpg"
    }

    AUDIO_EXTENSIONS = {
        ".mp3",
        ".wav",
        ".m4a",
        ".aac",
        ".ogg",
        ".flac",
        ".wma"
    }

    def es_video(self, archivo):

        return Path(archivo).suffix.lower() in self.VIDEO_EXTENSIONS

    def es_audio(self, archivo):

        return Path(archivo).suffix.lower() in self.AUDIO_EXTENSIONS

    def convertir(self, archivo):

        archivo = Path(archivo)

        # -------------------------
        # Verificar archivo origen
        # -------------------------

        if not archivo.exists():
            raise FileNotFoundError(
                f"No se encontró el archivo:\n\n{archivo}"
            )

        # -------------------------
        # Verificar FFmpeg
        # -------------------------

        if not FFMPEG_EXE.exists():
            raise FileNotFoundError(
                f"No se encontró ffmpeg.exe\n\n"
                f"Ruta esperada:\n{FFMPEG_EXE}"
            )

        # -------------------------
        # Si ya es WAV
        # -------------------------

        if archivo.suffix.lower() == ".wav":
            return str(archivo)

        # -------------------------
        # Eliminar temporal anterior
        # -------------------------

        if TEMP_AUDIO.exists():
            TEMP_AUDIO.unlink()

        comando = [
            str(FFMPEG_EXE),
            "-y",
            "-i",
            str(archivo),
            "-vn",
            "-acodec",
            "pcm_s16le",
            "-ar",
            str(SAMPLE_RATE),
            "-ac",
            str(CHANNELS),
            str(TEMP_AUDIO)
        ]

        print("\n========== FFMPEG ==========")
        print("Ejecutable:", FFMPEG_EXE)
        print("Archivo:", archivo)
        print("Salida:", TEMP_AUDIO)
        print("============================\n")

        proceso = subprocess.run(
            comando,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        if proceso.returncode != 0:

            raise Exception(
                f"FFmpeg devolvió un error:\n\n{proceso.stderr}"
            )

        if not TEMP_AUDIO.exists():

            raise FileNotFoundError(
                f"FFmpeg terminó correctamente, "
                f"pero no creó:\n{TEMP_AUDIO}"
            )

        return str(TEMP_AUDIO)

    def limpiar_temporal(self):

        if TEMP_AUDIO.exists():
            TEMP_AUDIO.unlink()