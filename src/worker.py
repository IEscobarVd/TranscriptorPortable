
from PySide6.QtCore import QObject, Signal

from audio_converter import AudioConverter
from transcriber import Transcriber
from important_points import ImportantPointsDetector
from screenshot_extractor import ScreenshotExtractor
from report_generator import ReportGenerator


class Worker(QObject):
    progreso = Signal(int)
    estado = Signal(str)
    finalizado = Signal(dict)
    error = Signal(str)

    def __init__(self, archivo, generar_informe=False):
        super().__init__()

        self.archivo = archivo
        self.generar_informe = generar_informe
        self._cancelado = False

        self.converter = AudioConverter()
        self.transcriber = Transcriber()
        self.detector = ImportantPointsDetector()
        self.screenshot_extractor = ScreenshotExtractor()
        self.report_generator = ReportGenerator()

    def cancelar(self):
        self._cancelado = True

    def comprobar_cancelacion(self):
        if self._cancelado:
            raise RuntimeError("Proceso cancelado por el usuario.")

    def run(self):
        try:
            self.estado.emit("Preparando archivo...")
            self.progreso.emit(5)
            self.comprobar_cancelacion()

            self.estado.emit("Convirtiendo audio...")
            audio = self.converter.convertir(self.archivo)
            self.progreso.emit(25)
            self.comprobar_cancelacion()

            self.estado.emit("Transcribiendo...")
            resultado = self.transcriber.transcribir(audio)
            self.progreso.emit(75)
            self.comprobar_cancelacion()

            resultado["informe"] = None
            resultado["puntos_importantes"] = []

            if self.generar_informe:
                self.estado.emit("Detectando puntos importantes...")
                puntos = self.detector.detectar(
                    resultado.get("segmentos", [])
                )
                resultado["puntos_importantes"] = puntos
                self.progreso.emit(82)
                self.comprobar_cancelacion()

                self.estado.emit("Extrayendo capturas...")
                puntos_con_capturas = (
                    self.screenshot_extractor.extraer_capturas(
                        self.archivo,
                        puntos
                    )
                )
                resultado["puntos_importantes"] = puntos_con_capturas
                self.progreso.emit(92)
                self.comprobar_cancelacion()

                self.estado.emit("Generando informe...")
                ruta_informe = self.report_generator.generar(
                    video=self.archivo,
                    resultado_transcripcion=resultado,
                    puntos=puntos_con_capturas
                )
                resultado["informe"] = ruta_informe

            self.estado.emit("Limpiando archivos temporales...")
            self.converter.limpiar_temporal()

            self.progreso.emit(100)
            self.estado.emit("Proceso finalizado")
            self.finalizado.emit(resultado)

        except Exception as exc:
            try:
                self.converter.limpiar_temporal()
            except Exception:
                pass

            self.error.emit(str(exc))
