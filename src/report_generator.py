
from datetime import datetime
from pathlib import Path

from docx import Document
from docx.shared import Inches

from config import REPORTS_DIR


class ReportGenerator:
    def __init__(self):
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    def generar_nombre(self, video):
        nombre_video = Path(video).stem
        fecha = datetime.now().strftime("%Y%m%d_%H%M%S")

        return REPORTS_DIR / f"informe_{nombre_video}_{fecha}.docx"

    def segundos_a_tiempo(self, segundos):
        segundos = int(segundos)

        horas, resto = divmod(segundos, 3600)
        minutos, segundos = divmod(resto, 60)

        return f"{horas:02}:{minutos:02}:{segundos:02}"

    def generar(
        self,
        video,
        resultado_transcripcion,
        puntos,
        ruta=None,
    ):
        video = Path(video)

        if ruta:
            ruta_informe = Path(ruta)
        else:
            ruta_informe = self.generar_nombre(video)

        documento = Document()

        documento.add_heading(
            "Informe de análisis de video",
            level=1,
        )

        documento.add_paragraph(
            f"Archivo: {video.name}"
        )

        documento.add_paragraph(
            "Idioma detectado: "
            f"{resultado_transcripcion.get('idioma', 'desconocido')}"
        )

        documento.add_paragraph(
            "Duración procesada: "
            f"{self.segundos_a_tiempo(
                resultado_transcripcion.get('duracion', 0)
            )}"
        )

        documento.add_paragraph(
            f"Puntos relevantes encontrados: {len(puntos)}"
        )

        documento.add_heading(
            "Puntos importantes",
            level=1,
        )

        if not puntos:
            documento.add_paragraph(
                "No se detectaron puntos relevantes "
                "con los criterios configurados."
            )

        for indice, punto in enumerate(puntos, start=1):
            tiempo = self.segundos_a_tiempo(
                punto.get("inicio", 0)
            )

            documento.add_heading(
                f"{indice}. Momento {tiempo}",
                level=2,
            )

            documento.add_paragraph(
                punto.get("texto", "")
            )

            captura = punto.get("captura")

            if captura and Path(captura).exists():
                documento.add_picture(
                    captura,
                    width=Inches(6.2),
                )

        documento.add_page_break()

        documento.add_heading(
            "Transcripción completa",
            level=1,
        )

        texto = resultado_transcripcion.get(
            "texto",
            "",
        )

        for parrafo in texto.splitlines():
            parrafo = parrafo.strip()

            if parrafo:
                documento.add_paragraph(parrafo)

        documento.save(ruta_informe)

        return str(ruta_informe)
