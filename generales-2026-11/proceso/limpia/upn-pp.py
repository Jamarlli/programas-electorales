"""Limpieza propia de «Compromisos» de UPN-PP (generales 29N 2026), en castellano.

El PDF se generó de su página web con proceso/ocr/web_html.py: un título, doce bloques y sus viñetas.
Se quita la negrita de los títulos, y las viñetas que van solas en su bloque, que la conversión deja como párrafo,
vuelven a ser viñetas.
"""
from clean import plain


def limpiar(lineas):
    out = []
    for l in lineas:
        if l.startswith('#'):
            l = f"{l.split(' ', 1)[0]} {plain(l.split(' ', 1)[1])}"
        elif l.strip() and not l.startswith('- '):
            l = f'- {l}'
        out.append(l)
    return out
