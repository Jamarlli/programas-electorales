"""Limpieza propia del programa de VOX para las generales del 10 de noviembre de 2019.

El PDF (25 páginas) es «100 medidas para la España Viva» (Vox, octubre de 2018): portada y
contraportada sin texto (la portada es una imagen con el título), y 10 capítulos en mayúsculas con
100 medidas numeradas de forma correlativa. No hay índice ni exposición. La conversión ya quita los
números de página y une las medidas cortadas por el salto de página.

Aquí:
- se pone como primera línea el título de la portada (que no tiene capa de texto);
- los capítulos pasan de «# **MAYÚSCULAS**» a «## Título» en minúsculas normales (tabla CAPS);
- las medidas «N. texto» se dejan tal cual (la medida 53 lleva en línea «1. La solidaridad… 2. La
  propiedad…», como en el PDF, y no se trocea).
"""
import unicodedata

TITULO = '# 100 medidas para la España Viva'

CAPS = {
    'ESPAÑA, UNIDAD Y SOBERANÍA': 'España, unidad y soberanía',
    'LEY ELECTORAL Y TRANSPARENCIA': 'Ley electoral y transparencia',
    'INMIGRACIÓN': 'Inmigración',
    'DEFENSA, SEGURIDAD Y FRONTERAS': 'Defensa, seguridad y fronteras',
    'ECONOMÍA Y RECURSOS': 'Economía y recursos',
    'SALUD': 'Salud',
    'EDUCACIÓN Y CULTURA': 'Educación y cultura',
    'VIDA Y FAMILIA': 'Vida y familia',
    'LIBERTADES Y JUSTICIA': 'Libertades y justicia',
    'EUROPA E INTERNACIONAL': 'Europa e internacional',
}


def limpiar(lineas):
    out = [TITULO, '']
    for l in lineas:
        s = unicodedata.normalize('NFC', l.strip())
        if s.startswith('#'):
            t = s.lstrip('#').replace('*', '').strip()
            if t not in CAPS:
                raise ValueError(f'título inesperado: {s}')
            out.append('## ' + CAPS[t])
            continue
        out.append(s)
    return out
