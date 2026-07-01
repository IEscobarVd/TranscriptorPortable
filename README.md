# TranscriptorPortable

TranscriptorPortable es una aplicación de transcripción local que convierte audio y video a texto usando **faster_whisper** y PySide6.

## Características

- Soporta archivos de audio y video comunes (`.mp3`, `.wav`, `.m4a`, `.mp4`, `.mkv`, `.avi`, `.mov`, `.flac`, `.aac`, `.ogg`).
- Convierte video/audio a WAV con `ffmpeg` antes de transcribir.
- Transcribe usando un modelo Whisper local.
- Exporta resultados a TXT, DOCX y SRT.
- Corre en una interfaz gráfica con barra de progreso y estado.

## Estructura del proyecto

- `src/main.py` - aplicación QT principal y flujo de la interfaz.
- `src/worker.py` - worker en segundo plano para manejar conversión y transcripción.
- `src/transcriber.py` - carga el modelo Whisper y procesa la transcripción.
- `src/audio_converter.py` - convierte archivos de audio/video a WAV con `ffmpeg`.
- `src/exporter.py` - guarda los resultados como TXT, DOCX o SRT.
- `src/config.py` - rutas, parámetros de audio y configuración del modelo.
- `src/utils.py` - archivo vacío reservado para utilidades futuras.

## Requisitos

- Python 3.11+ recomendado
- `PySide6`
- `faster_whisper`
- `python-docx`
- `ffmpeg` en `ffmpeg/ffmpeg.exe`

## Instalación

1. Crear y activar un entorno virtual:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install PySide6 faster_whisper python-docx
```

3. Asegurarse de que `ffmpeg/ffmpeg.exe` exista en el proyecto.

## Uso

Ejecuta la aplicación desde la raíz del proyecto:

```powershell
python src\main.py
```

Luego:

1. Selecciona un archivo de audio o video.
2. Pulsa `Transcribir`.
3. Guarda el resultado como TXT, DOCX o SRT.

## Notas

- El proyecto crea carpetas `temp/` y `output/` automáticamente.
- `src/config.py` controla el modelo Whisper, dispositivo y parámetros de audio.
- El guardado a DOCX y SRT usa `Exporter` para separar responsabilidades.

## Contribuciones

Si deseas mejorar el proyecto, puedes:

- Añadir más opciones de modelo.
- Mejorar el manejo de errores.
- Añadir soporte para otros formatos de exportación.
- Agregar pruebas unitarias.
