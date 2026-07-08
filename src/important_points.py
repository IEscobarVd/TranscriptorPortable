from config import (
    IMPORTANT_KEYWORDS,
    MAX_IMPORTANT_POINTS,
    MIN_SECONDS_BETWEEN_SCREENSHOTS
)
class ImportantPointsDetector:
    def __init__(
        self,
        keywords=None,
        max_points=MAX_IMPORTANT_POINTS,
        min_seconds_between=MIN_SECONDS_BETWEEN_SCREENSHOTS
    ):
        self.keywords = [
            palabra.lower()
            for palabra in (keywords or IMPORTANT_KEYWORDS)
        ]
        self.max_points = max_points
        self.min_seconds_between = min_seconds_between
    def detectar(self, segmentos):
        candidatos = []
        for segmento in segmentos:
            texto = segmento.get("texto", "").strip()
            texto_minusculas = texto.lower()
            if not texto:
                continue
            coincidencias = sum(
                1
                for palabra in self.keywords
                if palabra in texto_minusculas
            )
            cantidad_palabras = len(texto.split())
            puntuacion = coincidencias * 5
            if cantidad_palabras >= 12:
                puntuacion += 1
            if cantidad_palabras >= 25:
                puntuacion += 1
            if texto.endswith((".", "!", "?")):
                puntuacion += 1
            if puntuacion == 0:
                continue
            candidatos.append({
                "inicio": float(segmento["inicio"]),
                "fin": float(segmento["fin"]),
                "texto": texto,
                "puntuacion": puntuacion,
                "coincidencias": coincidencias
            })
        candidatos.sort(
            key=lambda item: item["puntuacion"],
            reverse=True
        )
        seleccionados = []
        for candidato in candidatos:
            demasiado_cerca = any(
                abs(candidato["inicio"] - existente["inicio"])
                < self.min_seconds_between
                for existente in seleccionados
            )
            if demasiado_cerca:
                continue
            seleccionados.append(candidato)
            if len(seleccionados) >= self.max_points:
                break
        seleccionados.sort(key=lambda item: item["inicio"])
        return seleccionados