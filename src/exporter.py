from pathlib import Path 
from docx import Document 
from config import OUTPUT_DIR 
class Exporter: 
    def __init__(self): 
        OUTPUT_DIR.mkdir(exist_ok=True) 
    # ----------------------------------- 
    # TXT 
    # ----------------------------------- 
    def guardar_txt(self, texto, ruta): 
        ruta = Path(ruta) 
        with open(ruta, "w", encoding="utf-8") as archivo: 
            archivo.write(texto) 
    # ----------------------------------- 
    # DOCX 
    # ----------------------------------- 
    def guardar_docx(self, texto, ruta): 
        ruta = Path(ruta) 
        documento = Document() 
        documento.add_heading("Transcripción", level=1) 
        documento.add_paragraph(texto) 
        documento.save(ruta) 
    # ----------------------------------- 
    # SRT 
    # ----------------------------------- 
    def guardar_srt(self, segmentos, ruta): 
        ruta = Path(ruta) 
        with open(ruta, "w", encoding="utf-8") as archivo: 
            for indice, segmento in enumerate(segmentos, start=1): 
                archivo.write(f"{indice}\n") 
                archivo.write( 
                    f"{self.formato_srt(segmento['inicio'])} --> " 
                    f"{self.formato_srt(segmento['fin'])}\n" 
                ) 
                archivo.write(segmento["texto"] + "\n\n") 
    # ----------------------------------- 
    # Conversión de segundos a SRT 
    # ----------------------------------- 
    def formato_srt(self, segundos): 
        horas = int(segundos // 3600) 
        minutos = int((segundos % 3600) // 60) 
        segundos_restantes = int(segundos % 60) 
        milisegundos = int((segundos - int(segundos)) * 1000) 
        return ( 
            f"{horas:02}:" 
            f"{minutos:02}:" 
            f"{segundos_restantes:02}," 
            f"{milisegundos:03}" 
        ) 