"""Limpieza propia del programa del PSC-PSOE para las generales del 10 de noviembre de 2019 («Ara sí.
35 compromisos socials», en catalán).

Estructura del PDF (8 páginas, InDesign, con capa de texto):
- p. 1 portada: foto y «ARA SÍ.» (el bruto no lo recoge; es el título del programa, «# Ara sí.»);
- p. 2 «El nostre compromís social» (##) y un párrafo de presentación;
- p. 3-7 «35 compromisos socials» (##): 35 compromisos numerados «1.»-«35.» (medidas «N. »), con el arranque
  en negrita (el bruto pierde la negrita y se deja así); cabecera o pie repetido «35 compromisos socials ·
  35 compromisos socials» (en la p. 4, «… sociales»), que el bruto ya no trae; los compromisos 6, 15 y 23
  siguen en la página siguiente y los une join_broken;
- p. 8 contraportada: «Ara, Govern. Ara, la Catalunya de tothom.» (##), los cabezas de lista con su cargo y
  «Ara, PSC al Senat per avançar.» (###) con los candidatos al Senado por provincia en cuatro columnas, que el
  bruto mezcla en una sola línea; se rehacen como una línea por provincia, en el orden del PDF (una
  tabla por filas mezclaba las columnas y segment.py no le encontraba la página).
"""
import re
from clean import plain


def limpiar(lineas):
    out = ['# Ara sí.', '']
    for l in lineas:
        s = l.strip()
        if s.startswith('#'):
            t = plain(re.sub(r'^#+\s*', '', s))
            nivel = '###' if t.startswith('Ara, PSC al Senat') else '##'
            out.append(f'{nivel} {t}')
        elif s.startswith('PER BARCELONA PER GIRONA PER LLEIDA PER TARRAGONA '):
            noms = re.findall(r'(?:[A-ZÀ-Ü]\.|[A-ZÀ-Ü][\w·-]+)(?: [A-ZÀ-Ü][\w·-]+)*? [A-ZÀ-Ü·-]{2,}(?: [A-ZÀ-Ü]{2,})*',
                              s[len('PER BARCELONA PER GIRONA PER LLEIDA PER TARRAGONA '):])
            assert len(noms) == 12, noms
            # Una línea por provincia (columna del PDF), con sus tres candidatos en orden: así el arranque
            # «PER BARCELONA Manuel CRUZ…» está en la capa de texto de la p. 8, que lee cada columna seguida,
            # y segment.py le encuentra la página (una tabla por filas mezcla las columnas y no la encuentra).
            for i, prov in enumerate(('PER BARCELONA', 'PER GIRONA', 'PER LLEIDA', 'PER TARRAGONA')):
                out += [f'**{prov}:** ' + ', '.join(noms[i::4]), '']
        else:
            out.append(l)
    return out
