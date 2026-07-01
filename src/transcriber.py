from faster_whisper import WhisperModel 
from config import ( 
    WHISPER_MODEL, 
    DEVICE, 
    COMPUTE_TYPE 
) 
class Transcriber: 
    def __init__(self): 
        print("Cargando modelo Whisper...") 
        self.model = WhisperModel( 
            WHISPER_MODEL, 
            device=DEVICE, 
            compute_type=COMPUTE_TYPE 
        ) 
        print("Modelo cargado correctamente.") 
    def transcribir(self, archivo): 
        segmentos, info = self.model.transcribe( 
            archivo, 
            beam_size=5, 
            vad_filter=True 
        ) 
        lista_segmentos = [] 
        texto_completo = "" 
        for segmento in segmentos: 
            datos = { 
                "inicio": segmento.start, 
                "fin": segmento.end, 
                "texto": segmento.text.strip() 
            } 
            lista_segmentos.append(datos) 
            texto_completo += segmento.text.strip() + "\n" 
        return { 
            "texto": texto_completo.strip(), 
            "segmentos": lista_segmentos, 
            "idioma": info.language, 
            "probabilidad": info.language_probability, 
            "duracion": lista_segmentos[-1]["fin"] if lista_segmentos else 0 
        } 