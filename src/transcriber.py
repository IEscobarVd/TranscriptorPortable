import os 
from faster_whisper import WhisperModel 
class Transcriber: 
    def __init__(self): 
        # FFmpeg local 
        os.environ["PATH"] += os.pathsep + os.path.join(os.getcwd(), "ffmpeg") 
        self.model = WhisperModel("base", device="cpu", compute_type="int8") 

    def transcribir(self, archivo): 
        segmentos, info = self.model.transcribe(archivo) 
        texto = "" 
        for segment in segmentos: 

            texto += segment.text + " " 

        return texto 