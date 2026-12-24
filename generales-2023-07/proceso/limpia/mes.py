"""Limpieza propia del programa de Sumar Més (generales 23J 2023, Illes Balears), en catalán.

Estructura del PDF (8 páginas): portada (p. 1), índice (p. 2) y tres capítulos («Illes sostenibles», «Illes socials» e
«Illes democràtiques i sobiranes») con 55 medidas de numeración seguida, repartidas en apartados numerados salvo en
el segundo, que no los lleva.

- Se quitan el índice (tabla) y su título.
- Los capítulos pasan a ## y los apartados a ###, con su numeración original.
- «Eleccions estatals 23 de juliol de 2023», el subtítulo de la portada, queda como párrafo.
"""
import re
from clean import plain


def limpiar(lineas):
    out = []
    for l in lineas:
        s = l.strip()
        if s.startswith('|') or re.match(r'^#+\s*\*\*Índex', s):
            continue
        if s.startswith('#'):
            t = plain(s)
            nivel = '#' if t.startswith('Un programa per viure') else '###' if re.match(r'^\d+\. ', t) else '##'
            out.append(f'{nivel} {t}')
            continue
        if s.startswith('**Eleccions estatals'):
            out.append(plain(s))
            continue
        out.append(l.replace('Crearem  la', 'Crearem la').replace('Farem la  transmissió', 'Farem la transmissió'))
    return out
