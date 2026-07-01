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
        extension = Path(archivo).suffix.lower() 
        return extension in self.VIDEO_EXTENSIONS 
    def es_audio(self, archivo): 
        extension = Path(archivo).suffix.lower() 
        return extension in self.AUDIO_EXTENSIONS 
    def convertir(self, archivo): 
        archivo = Path(archivo) 
        # Si ya es WAV simplemente devolverlo 
        if archivo.suffix.lower() == ".wav": 
            return str(archivo) 
        # Eliminar temporal anterior 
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
        proceso = subprocess.run( 
            comando, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.PIPE, 
            text=True 
        ) 
        if proceso.returncode != 0: 
            raise Exception( 
                f"Error al convertir el archivo:\n\n{proceso.stderr}" 
            ) 
        return str(TEMP_AUDIO) 
    def limpiar_temporal(self): 
        if TEMP_AUDIO.exists(): 
            TEMP_AUDIO.unlink() 