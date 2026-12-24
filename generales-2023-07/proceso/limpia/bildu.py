"""Limpieza propia del «Compromiso de Euskal Herria Bildu» (generales 23J 2023, en castellano).

Estructura del PDF (16 páginas): portada con el lema, una introducción sin título y tres capítulos
(«Derechos y bienestar social», «Libertades democráticas», «Soberanía») con apartados en verde.
pymupdf4llm deja los capítulos como «##» (con versalitas rotas: «bienestAr»), los apartados como «####»
y la cabecera lateral «Compromiso de Euskal Herria Bildu» en cada página, que se quita.
Medidas: en «Empleo y derechos laborales», puntos numerados 1-5 (el 1 con subpuntos); en «Justicia social»
y «Servicios públicos», bloques numerados y subrayados (1. Vivienda, 2. Pensiones…) que pasan a «####»
con sus viñetas «•» como medidas; en el resto, las viñetas «»» son las medidas.
"""
import re
from clean import plain

TITULO = '# Compromiso de Euskal Herria Bildu'
CAPITULOS = {
    'derechos y bienestar social': 'Derechos y bienestar social',
    'libertades democraticas': 'Libertades democráticas',
    'soberania': 'Soberanía',
}
DROP = (r'^(###\s*)?\*\*Compromiso de Euskal Herria Bildu\*\*$',)


def _sin_tildes(s):
    return s.lower().translate(str.maketrans('áéíóú', 'aeiou'))


def limpiar(lineas):
    out = [TITULO, '']
    apartado = None
    for l in lineas[1:]:
        s = l.strip()
        if re.match(DROP[0], s):
            continue
        if s.startswith('## '):
            out.append('## ' + CAPITULOS[_sin_tildes(plain(s))]); continue
        if s.startswith('#### '):
            apartado = plain(s)
            out.append('### ' + apartado); continue
        # bloques numerados y subrayados de «Justicia social» y «Servicios públicos»
        m = re.match(r'^(?:#+\s*)?(\d)\.\s+(?:<u>)?([^<]+?)(?:</u>)?$', s)
        if m and apartado in ('Justicia social', 'Servicios públicos'):
            out.append(f'#### {m.group(1)}. {m.group(2)}'); continue
        if apartado in ('Justicia social', 'Servicios públicos') and re.match(r'^-\s', s):
            out.append(s); continue
        # viñetas «»»
        m = re.match(r'^-\s+»\s*(.*)$', s)
        if m:
            if apartado == 'Autogobierno y transferencias':
                out.append('  - ' + m.group(1))  # lista de competencias: subpuntos de la exigencia
            else:
                out.append('- ' + m.group(1))
            continue
        if s.startswith('Exigiremos la transferencia de todas las competencias pendientes'):
            out.append('- ' + s); continue
        # párrafo sangrado bajo la medida 4 de empleo: va con ella
        if s.startswith('Transitoriamente, y hasta que la transferencia'):
            while out and not out[-1].strip():
                out.pop()
            out.append('   ' + s); continue
        out.append(l)
    return out
