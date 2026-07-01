from PySide6.QtCore import QObject, Signal
from audio_converter import AudioConverter
from transcriber import Transcriber
class Worker(QObject):
    progreso = Signal(int)
    estado = Signal(str)
    finalizado = Signal(dict)
    error = Signal(str)
    tiempo = Signal(str)
    def __init__(self, archivo):
        super().__init__()
        self.archivo = archivo
        self._cancelado = False
        self.converter = AudioConverter()
        self.transcriber = Transcriber()
    def cancelar(self):
        self._cancelado = True
    def _check(self):
        if self._cancelado:
            raise Exception("Proceso cancelado por el usuario.")
    def run(self):
        try:
            self.estado.emit("Preparando archivo...")
            self.progreso.emit(5)
            self._check()
            self.estado.emit("Convirtiendo audio...")
            audio = self.converter.convertir(self.archivo)
            self.progreso.emit(25)
            self._check()
            self.estado.emit("Transcribiendo...")
            resultado = self.transcriber.transcribir(audio)
            self.progreso.emit(95)
            self._check()
            self.estado.emit("Limpiando archivos temporales...")
            self.converter.limpiar_temporal()
            self.progreso.emit(100)
            self.estado.emit("Proceso finalizado")
            self.finalizado.emit(resultado)
        except Exception as e:
            try:
                self.converter.limpiar_temporal()
            except Exception:
                pass
            self.error.emit(str(e))