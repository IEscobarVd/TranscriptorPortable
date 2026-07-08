
import sys
import time

from PySide6.QtCore import QThread, QTimer, QUrl
from PySide6.QtGui import QDesktopServices
from PySide6.QtWidgets import (
    QApplication,
    QCheckBox,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from exporter import Exporter
from worker import Worker


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Transcriptor Portable")
        self.resize(980, 720)

        self.exporter = Exporter()
        self.archivo = ""
        self.resultado = None
        self.thread = None
        self.worker = None
        self.inicio = 0.0

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.actualizar_tiempo)

        self.crear_interfaz()
        self.actualizar_botones()

    def crear_interfaz(self):
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)

        self.lbl_archivo = QLabel("Archivo: ninguno seleccionado")
        self.lbl_archivo.setWordWrap(True)
        layout.addWidget(self.lbl_archivo)

        fila_superior = QHBoxLayout()

        self.btn_seleccionar = QPushButton("Seleccionar archivo")
        self.btn_seleccionar.clicked.connect(self.seleccionar_archivo)
        fila_superior.addWidget(self.btn_seleccionar)

        self.btn_transcribir = QPushButton("Transcribir")
        self.btn_transcribir.clicked.connect(self.iniciar_transcripcion)
        fila_superior.addWidget(self.btn_transcribir)

        self.btn_cancelar = QPushButton("Cancelar")
        self.btn_cancelar.clicked.connect(self.cancelar_proceso)
        fila_superior.addWidget(self.btn_cancelar)

        self.btn_limpiar = QPushButton("Limpiar")
        self.btn_limpiar.clicked.connect(self.limpiar_interfaz)
        fila_superior.addWidget(self.btn_limpiar)

        layout.addLayout(fila_superior)

        self.check_informe = QCheckBox("Generar informe con capturas")
        self.check_informe.setToolTip(
            "Detecta puntos importantes, extrae capturas del video "
            "y genera un informe DOCX."
        )
        layout.addWidget(self.check_informe)

        self.barra_progreso = QProgressBar()
        self.barra_progreso.setRange(0, 100)
        self.barra_progreso.setValue(0)
        layout.addWidget(self.barra_progreso)

        self.lbl_estado = QLabel("Estado: esperando")
        layout.addWidget(self.lbl_estado)

        self.lbl_tiempo = QLabel("Tiempo transcurrido: 00:00:00")
        layout.addWidget(self.lbl_tiempo)

        self.texto_resultado = QTextEdit()
        self.texto_resultado.setPlaceholderText(
            "Aquí aparecerá la transcripción..."
        )
        layout.addWidget(self.texto_resultado)

        self.lbl_info = QLabel("Palabras: 0 | Caracteres: 0")
        layout.addWidget(self.lbl_info)

        fila_exportacion = QHBoxLayout()

        self.btn_txt = QPushButton("Guardar TXT")
        self.btn_txt.clicked.connect(self.guardar_txt)
        fila_exportacion.addWidget(self.btn_txt)

        self.btn_docx = QPushButton("Guardar DOCX")
        self.btn_docx.clicked.connect(self.guardar_docx)
        fila_exportacion.addWidget(self.btn_docx)

        self.btn_srt = QPushButton("Guardar SRT")
        self.btn_srt.clicked.connect(self.guardar_srt)
        fila_exportacion.addWidget(self.btn_srt)

        self.btn_abrir_informe = QPushButton("Abrir informe")
        self.btn_abrir_informe.clicked.connect(self.abrir_informe)
        fila_exportacion.addWidget(self.btn_abrir_informe)

        layout.addLayout(fila_exportacion)

    def seleccionar_archivo(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar archivo",
            "",
            (
                "Audio y video "
                "(*.mp4 *.mkv *.avi *.mov *.wmv *.flv *.webm "
                "*.mpeg *.mpg *.mp3 *.wav *.m4a *.aac *.ogg "
                "*.flac *.wma);;Todos los archivos (*.*)"
            ),
        )

        if not archivo:
            return

        self.archivo = archivo
        self.resultado = None

        self.lbl_archivo.setText(f"Archivo: {archivo}")
        self.lbl_estado.setText("Estado: archivo seleccionado")
        self.barra_progreso.setValue(0)
        self.texto_resultado.clear()
        self.lbl_info.setText("Palabras: 0 | Caracteres: 0")

        self.actualizar_botones()

    def iniciar_transcripcion(self):
        if not self.archivo:
            QMessageBox.warning(
                self,
                "Archivo requerido",
                "Selecciona primero un archivo de audio o video.",
            )
            return

        self.resultado = None
        self.barra_progreso.setValue(0)
        self.texto_resultado.clear()
        self.lbl_info.setText("Palabras: 0 | Caracteres: 0")
        self.lbl_estado.setText("Estado: iniciando...")

        self.thread = QThread()
        self.worker = Worker(
            self.archivo,
            generar_informe=self.check_informe.isChecked(),
        )
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)

        self.worker.progreso.connect(self.barra_progreso.setValue)
        self.worker.estado.connect(self.actualizar_estado)
        self.worker.finalizado.connect(self.proceso_finalizado)
        self.worker.error.connect(self.proceso_con_error)

        self.worker.finalizado.connect(self.thread.quit)
        self.worker.error.connect(self.thread.quit)
        self.thread.finished.connect(self.limpiar_hilo)

        self.inicio = time.time()
        self.timer.start(1000)

        self.actualizar_botones(procesando=True)
        self.thread.start()

    def actualizar_estado(self, mensaje):
        self.lbl_estado.setText(f"Estado: {mensaje}")

    def actualizar_tiempo(self):
        transcurrido = int(time.time() - self.inicio)
        horas, resto = divmod(transcurrido, 3600)
        minutos, segundos = divmod(resto, 60)

        self.lbl_tiempo.setText(
            f"Tiempo transcurrido: "
            f"{horas:02}:{minutos:02}:{segundos:02}"
        )

    def cancelar_proceso(self):
        if self.worker is None:
            return

        self.lbl_estado.setText("Estado: solicitando cancelación...")
        self.worker.cancelar()
        self.btn_cancelar.setEnabled(False)

    def proceso_finalizado(self, resultado):
        self.timer.stop()
        self.resultado = resultado

        texto = resultado.get("texto", "")
        self.texto_resultado.setPlainText(texto)

        palabras = len(texto.split())
        caracteres = len(texto)

        self.lbl_info.setText(
            f"Palabras: {palabras} | Caracteres: {caracteres}"
        )

        self.lbl_estado.setText("Estado: proceso finalizado")
        self.barra_progreso.setValue(100)
        self.actualizar_botones()

        ruta_informe = resultado.get("informe")

        if ruta_informe:
            respuesta = QMessageBox.question(
                self,
                "Informe generado",
                (
                    "El informe fue generado correctamente.\n\n"
                    f"{ruta_informe}\n\n"
                    "¿Deseas abrirlo ahora?"
                ),
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.Yes,
            )

            if respuesta == QMessageBox.Yes:
                QDesktopServices.openUrl(
                    QUrl.fromLocalFile(ruta_informe)
                )

    def proceso_con_error(self, mensaje):
        self.timer.stop()

        if "cancelado por el usuario" in mensaje.lower():
            self.lbl_estado.setText("Estado: proceso cancelado")
            QMessageBox.information(
                self,
                "Proceso cancelado",
                "La operación fue cancelada.",
            )
        else:
            self.lbl_estado.setText("Estado: error")
            QMessageBox.critical(self, "Error", mensaje)

        self.actualizar_botones()

    def limpiar_hilo(self):
        if self.worker is not None:
            self.worker.deleteLater()

        if self.thread is not None:
            self.thread.deleteLater()

        self.worker = None
        self.thread = None

    def limpiar_interfaz(self):
        if self.thread is not None and self.thread.isRunning():
            QMessageBox.warning(
                self,
                "Proceso en curso",
                "Cancela o espera a que termine el proceso antes de limpiar.",
            )
            return

        self.archivo = ""
        self.resultado = None

        self.lbl_archivo.setText("Archivo: ninguno seleccionado")
        self.lbl_estado.setText("Estado: esperando")
        self.lbl_tiempo.setText("Tiempo transcurrido: 00:00:00")
        self.lbl_info.setText("Palabras: 0 | Caracteres: 0")

        self.barra_progreso.setValue(0)
        self.texto_resultado.clear()
        self.check_informe.setChecked(False)

        self.actualizar_botones()

    def actualizar_botones(self, procesando=False):
        tiene_archivo = bool(self.archivo)
        tiene_resultado = bool(self.resultado)
        tiene_informe = bool(
            self.resultado and self.resultado.get("informe")
        )

        self.btn_seleccionar.setEnabled(not procesando)
        self.btn_transcribir.setEnabled(
            tiene_archivo and not procesando
        )
        self.btn_cancelar.setEnabled(procesando)
        self.btn_limpiar.setEnabled(not procesando)
        self.check_informe.setEnabled(not procesando)

        self.btn_txt.setEnabled(tiene_resultado and not procesando)
        self.btn_docx.setEnabled(tiene_resultado and not procesando)
        self.btn_srt.setEnabled(tiene_resultado and not procesando)
        self.btn_abrir_informe.setEnabled(
            tiene_informe and not procesando
        )

    def guardar_txt(self):
        if not self.resultado:
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar transcripción TXT",
            "transcripcion.txt",
            "Archivo de texto (*.txt)",
        )

        if not ruta:
            return

        if not ruta.lower().endswith(".txt"):
            ruta += ".txt"

        self.exporter.guardar_txt(self.resultado["texto"], ruta)

    def guardar_docx(self):
        if not self.resultado:
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar transcripción DOCX",
            "transcripcion.docx",
            "Documento Word (*.docx)",
        )

        if not ruta:
            return

        if not ruta.lower().endswith(".docx"):
            ruta += ".docx"

        self.exporter.guardar_docx(self.resultado["texto"], ruta)

    def guardar_srt(self):
        if not self.resultado:
            return

        ruta, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar subtítulos SRT",
            "subtitulos.srt",
            "SubRip (*.srt)",
        )

        if not ruta:
            return

        if not ruta.lower().endswith(".srt"):
            ruta += ".srt"

        self.exporter.guardar_srt(
            self.resultado["segmentos"],
            ruta,
        )

    def abrir_informe(self):
        if not self.resultado:
            return

        ruta_informe = self.resultado.get("informe")

        if not ruta_informe:
            QMessageBox.information(
                self,
                "Sin informe",
                "No hay un informe generado para esta transcripción.",
            )
            return

        QDesktopServices.openUrl(
            QUrl.fromLocalFile(ruta_informe)
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)

    ventana = MainWindow()
    ventana.show()

    sys.exit(app.exec())
