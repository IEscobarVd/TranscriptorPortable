import sys
from PySide6.QtWidgets import (
    QApplication,QMainWindow,QWidget,QVBoxLayout,QHBoxLayout,
    QPushButton,QLabel,QTextEdit,QFileDialog,QProgressBar,QMessageBox
)
from PySide6.QtCore import QThread
from worker import Worker
from exporter import Exporter
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Transcriptor Portable")
        self.resize(900,600)
        self.exporter=Exporter()
        self.archivo=""
        self.resultado=None
        c=QWidget()
        self.setCentralWidget(c)
        l=QVBoxLayout(c)
        self.lblArchivo=QLabel("Archivo: Ninguno")
        l.addWidget(self.lblArchivo)
        fila=QHBoxLayout()
        self.btnSel=QPushButton("Seleccionar archivo")
        self.btnSel.clicked.connect(self.seleccionar)
        fila.addWidget(self.btnSel)
        self.btnTrans=QPushButton("Transcribir")
        self.btnTrans.clicked.connect(self.transcribir)
        fila.addWidget(self.btnTrans)
        l.addLayout(fila)
        self.progress=QProgressBar()
        l.addWidget(self.progress)
        self.lblEstado=QLabel("Estado: Esperando")
        l.addWidget(self.lblEstado)
        self.txt=QTextEdit()
        l.addWidget(self.txt)
        fila2=QHBoxLayout()
        self.btnTxt=QPushButton("Guardar TXT")
        self.btnTxt.clicked.connect(self.guardar_txt)
        fila2.addWidget(self.btnTxt)
        self.btnDoc=QPushButton("Guardar DOCX")
        self.btnDoc.clicked.connect(self.guardar_docx)
        fila2.addWidget(self.btnDoc)
        self.btnSrt=QPushButton("Guardar SRT")
        self.btnSrt.clicked.connect(self.guardar_srt)
        fila2.addWidget(self.btnSrt)
        l.addLayout(fila2)
    def seleccionar(self):
        f,_=QFileDialog.getOpenFileName(
            self,"Seleccionar","","Audio/Video (*.mp4 *.mkv *.avi *.mov *.mp3 *.wav *.m4a *.flac *.aac *.ogg)")
        if f:
            self.archivo=f
            self.lblArchivo.setText(f"Archivo: {f}")
    def transcribir(self):
        if not self.archivo:
            QMessageBox.warning(self,"Aviso","Seleccione un archivo.")
            return
        self.btnTrans.setEnabled(False)
        self.progress.setValue(0)
        self.lblEstado.setText("Estado: Iniciando...")
        self.thread=QThread()
        self.worker=Worker(self.archivo)
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.progreso.connect(self.progress.setValue)
        self.worker.estado.connect(lambda s:self.lblEstado.setText(f"Estado: {s}"))
        self.worker.finalizado.connect(self.finalizado)
        self.worker.error.connect(self.error)
        self.worker.finalizado.connect(self.thread.quit)
        self.worker.error.connect(self.thread.quit)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()
    def finalizado(self,res):
        self.resultado=res
        self.txt.setPlainText(res["texto"])
        self.lblEstado.setText("Estado: Finalizado")
        self.btnTrans.setEnabled(True)
    def error(self,msg):
        QMessageBox.critical(self,"Error",msg)
        self.lblEstado.setText("Estado: Error")
        self.btnTrans.setEnabled(True)
    def guardar_txt(self):
        if not self.resultado:return
        f,_=QFileDialog.getSaveFileName(self,"Guardar TXT","","Texto (*.txt)")
        if f:self.exporter.guardar_txt(self.resultado["texto"],f)
    def guardar_docx(self):
        if not self.resultado:return
        f,_=QFileDialog.getSaveFileName(self,"Guardar DOCX","","Word (*.docx)")
        if f:self.exporter.guardar_docx(self.resultado["texto"],f)
    def guardar_srt(self):
        if not self.resultado:return
        f,_=QFileDialog.getSaveFileName(self,"Guardar SRT","","SubRip (*.srt)")
        if f:self.exporter.guardar_srt(self.resultado["segmentos"],f)
if __name__=="__main__":
    app=QApplication(sys.argv)
    w=MainWindow()
    w.show()
    sys.exit(app.exec())