from pathlib import Path 
import os 
# =========================== 
# RUTA BASE DEL PROYECTO 
# =========================== 
BASE_DIR = Path(__file__).resolve().parent.parent 
# =========================== 
# CARPETAS 
# =========================== 
SRC_DIR = BASE_DIR / "src" 
TEMP_DIR = BASE_DIR / "temp" 
OUTPUT_DIR = BASE_DIR / "output" 
MODELS_DIR = BASE_DIR / "models" 
FFMPEG_DIR = BASE_DIR / "ffmpeg" 
# Crear carpetas si no existen 
TEMP_DIR.mkdir(exist_ok=True) 
OUTPUT_DIR.mkdir(exist_ok=True) 
MODELS_DIR.mkdir(exist_ok=True) 
# =========================== 
# FFMPEG 
# =========================== 
FFMPEG_EXE = FFMPEG_DIR / "ffmpeg.exe" 
FFPROBE_EXE = FFMPEG_DIR / "ffprobe.exe" 
# Agregar FFmpeg al PATH 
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