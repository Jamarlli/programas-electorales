"""Limpieza propia de «Mis compromisos», de la Agrupación Herreña Independiente (generales 29N 2026), en castellano.

El PDF se generó de su página web con proceso/ocr/web_html.py: un título y tres apartados con una frase de presentación y siete compromisos numerados cada uno.
Solo se quita la negrita de los títulos.
"""
from clean import plain


def limpiar(lineas):
    return [f"{l.split(' ', 1)[0]} {plain(l.split(' ', 1)[1])}" if l.startswith('#') else l for l in lineas]
