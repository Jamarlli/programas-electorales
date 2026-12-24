"""Limpieza propia del programa de UPN «Por el cambio en España por Navarra» (generales 23J 2023).

Estructura del PDF (6 páginas): portada (el título es imagen y no llega al bruto), una introducción con seis
objetivos principales (flechas con arranque en negrita), «Como objetivos más específicos, nos proponemos:»
con siete puntos numerados y diez apartados temáticos («Libertades», «Infraestructuras»…) con viñetas.
pymupdf4llm deja los apartados como «#»; pasan a «##». Las viñetas son las medidas, salvo dos que no lo son:
«UPN velará en las Cortes por los siguientes objetivos:» (entradilla, pasa a párrafo) y «Medioambiente,
energías renovables y vías verdes» (rótulo dentro de «Mundo rural», pasa a «###»).
En «A favor de la vida» la conversión partió dos viñetas en un falso subpunto; se reúnen.
La cabecera (logo y lema) y el pie con el número de página no llegan al bruto.
"""
import re
from clean import plain

TITULO = '# Por el cambio en España por Navarra'


def limpiar(lineas):
    out = [TITULO, '']
    for l in lineas:
        s = l.strip()
        if s.startswith('#'):
            out.append('## ' + plain(s).rstrip(' :')); continue
        m = re.match(r'^\*\*(\d+)\.\*\*\s*(.*)$', s)
        if m:
            out.append(f'{m.group(1)}. {m.group(2)}'); continue
        if s == '- UPN velará en las Cortes por los siguientes objetivos:':
            out.append(s[2:]); continue
        if s == '- Medioambiente, energías renovables y vías verdes':
            out.append('### ' + s[2:]); continue
        # viñeta partida por la conversión: «   - efectiva de…», «   - discapacidad.»
        m = re.match(r'^\s+-\s+([a-záéíóú].*)$', l)
        if m:
            while out and not out[-1].strip():
                out.pop()
            out[-1] = out[-1].rstrip() + ' ' + m.group(1); continue
        out.append(l)
    return out
