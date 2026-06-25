import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QTextEdit,
    QFileDialog, QProgressBar
)

from PySide6.QtCore import QThread, QObject, Signal

from transcriber import Transcriber


# -------------------------
# WORKER (HILO SECUNDARIO)
# -------------------------
class Worker(QObject):
    finished = Signal(str)
    progress = Signal(int)

    def __init__(self, transcriber, archivo):
        super().__init__()
        self.transcriber = transcriber
        self.archivo = archivo

    def run(self):
        segmentos, info = self.transcriber.model.transcribe(self.archivo)

        texto = ""

        for segment in segmentos:
            texto += segment.text + " "

            if getattr(info, "duration", None):
                progreso = int((segment.end / info.duration) * 100)
            else:
                progreso = 0

            self.progress.emit(min(progreso, 100))

        self.progress.emit(100)
        self.finished.emit(texto)


# -------------------------
# INTERFAZ
# -------------------------
class TranscriptorApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Transcriptor Local")
        self.setMinimumSize(900, 600)

        self.archivo = ""
        self.transcriptor = Transcriber()

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout()

        # Archivo
        self.label = QLabel("Archivo: ninguno seleccionado")
        layout.addWidget(self.label)

        # Botón archivo
        btn_file = QPushButton("Seleccionar archivo")
        btn_file.clicked.connect(self.seleccionar_archivo)
        layout.addWidget(btn_file)

        # Botón transcribir
        self.btn = QPushButton("Transcribir")
        self.btn.clicked.connect(self.transcribir)
        layout.addWidget(self.btn)

        # 🔥 BARRA DE PROGRESO
        self.progress = QProgressBar()
        self.progress.setValue(0)
        layout.addWidget(self.progress)

        # Texto resultado
        self.texto = QTextEdit()
        layout.addWidget(self.texto)

        # Botones guardar
        botones = QHBoxLayout()

        btn_txt = QPushButton("Guardar TXT")
        btn_txt.clicked.connect(self.guardar_txt)

        btn_docx = QPushButton("Guardar DOCX")
        btn_docx.clicked.connect(self.guardar_docx)

        botones.addWidget(btn_txt)
        botones.addWidget(btn_docx)

        layout.addLayout(botones)

        central.setLayout(layout)

    # -------------------------
    # FUNCIONES
    # -------------------------

    def seleccionar_archivo(self):
        archivo, _ = QFileDialog.getOpenFileName(
            self,
            "Seleccionar archivo",
            "",
            "Audio/Video (*.mp3 *.wav *.m4a *.mp4 *.mkv *.avi)"
        )

        if archivo:
            self.archivo = archivo
            self.label.setText(f"Archivo: {archivo}")

    def transcribir(self):
        if not self.archivo:
            self.texto.setText("Selecciona un archivo primero")
            return

        self.texto.setText("Transcribiendo...")
        self.progress.setValue(0)

        self.thread = QThread()
        self.worker = Worker(self.transcriptor, self.archivo)

        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.progress.connect(self.actualizar_progreso)
        self.worker.finished.connect(self.on_resultado)
        self.worker.finished.connect(self.thread.quit)

        self.thread.start()

    def actualizar_progreso(self, valor):
        self.progress.setValue(valor)

    def on_resultado(self, texto):
        self.texto.setText(texto)

    def guardar_txt(self):
        archivo, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar TXT",
            "",
            "Texto (*.txt)"
        )

        if archivo:
            with open(archivo, "w", encoding="utf-8") as f:
                f.write(self.texto.toPlainText())

    def guardar_docx(self):
        from docx import Document

        archivo, _ = QFileDialog.getSaveFileName(
            self,
            "Guardar DOCX",
            "",
            "Word (*.docx)"
        )

        if archivo:
            doc = Document()
            doc.add_paragraph(self.texto.toPlainText())
            doc.save(archivo)


# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":
    app = QApplication(sys.argv)
    ventana = TranscriptorApp()
    ventana.show()
    sys.exit(app.exec())