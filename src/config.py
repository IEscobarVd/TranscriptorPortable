from pathlib import Path
import os


# ===========================
# RUTA BASE DEL PROYECTO
# ===========================

BASE_DIR = Path(__file__).resolve().parent.parent


# ===========================
# CARPETAS PRINCIPALES
# ===========================

SRC_DIR = BASE_DIR / "src"
TEMP_DIR = BASE_DIR / "temp"
OUTPUT_DIR = BASE_DIR / "output"
MODELS_DIR = BASE_DIR / "models"
FFMPEG_DIR = BASE_DIR / "ffmpeg"

TEMP_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
MODELS_DIR.mkdir(parents=True, exist_ok=True)


# ===========================
# FFMPEG
# ===========================

FFMPEG_EXE = FFMPEG_DIR / "ffmpeg.exe"
FFPROBE_EXE = FFMPEG_DIR / "ffprobe.exe"

# Permite que otras librerías encuentren FFmpeg.
os.environ["PATH"] += os.pathsep + str(FFMPEG_DIR)


# ===========================
# WHISPER
# ===========================

WHISPER_MODEL = "base"
DEVICE = "cpu"
COMPUTE_TYPE = "int8"


# ===========================
# AUDIO
# ===========================

SAMPLE_RATE = 16000
CHANNELS = 1

TEMP_AUDIO = TEMP_DIR / "audio.wav"


# ===========================
# EXPORTACIÓN
# ===========================

DEFAULT_TXT = OUTPUT_DIR / "transcripcion.txt"
DEFAULT_DOCX = OUTPUT_DIR / "transcripcion.docx"
DEFAULT_SRT = OUTPUT_DIR / "subtitulos.srt"


# ===========================
# INFORMES Y CAPTURAS
# ===========================

SCREENSHOTS_DIR = BASE_DIR / "screenshots"
REPORTS_DIR = BASE_DIR / "reports"

SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)


# Cantidad máxima de momentos relevantes
MAX_IMPORTANT_POINTS = 10

# Separación mínima entre capturas
MIN_SECONDS_BETWEEN_SCREENSHOTS = 30


# Palabras utilizadas para detectar momentos importantes
IMPORTANT_KEYWORDS = [
    "importante",
    "problema",
    "error",
    "incidente",
    "resultado",
    "conclusión",
    "configuración",
    "demostración",
    "cliente",
    "llamada",
    "solución",
    "revisar",
    "atención",
    "recordar",
    "backend",
    "frontend",
    "servidor",
    "prueba",
    "funcionamiento",
    "perfil",
    "desarrollo",
    "proceso",
    "sistema",
]