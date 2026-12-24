"""Limpieza propia del programa de «Eivissa i Formentera al Senat» (generales 23J 2023), en catalán, fechado
«Eivissa, juny de 2023».

Estructura del PDF (11 páginas, sin portada ni índice): seis párrafos de presentación en negrita, el título
«Programa Electoral», tres principios numerados «1-»…«3-» y cuatro compromisos de los candidatos numerados
«1.», «2-», «3-», «4.-» (todo en negrita en el bruto), y luego cinco partes («PRIMERA PART: …») con 22
apartados numerados («1- UNA FEINA DE QUALITAT», «2. EDUCACIÓ I SANITAT.»…) cuyas medidas son viñetas «●».

- El título «Programa Electoral» pasa a ser la primera línea (# Programa electoral); el documento no tiene otro.
- Las partes pasan a ## y los apartados a ###, en minúsculas normales y con su numeración original.
- Los principios y compromisos pasan a «N. » con su número; los párrafos pierden la negrita del bruto.
- El único número de página que llega al bruto («10», en medio de «REFORMA DEL SENAT») se quita y se une
  la medida partida por el salto de página.
- «EIVISSA, JUNY DE 2023.» (pie de firma) queda como párrafo, no como título.
"""
import re
from clean import plain

TITULO = '# Programa electoral'


def titulo(s):
    t = plain(s).rstrip()
    t = re.sub(r'\s+\.$', '.', t)          # «4. HABITATGE .» -> «4. HABITATGE.»
    t = t.lower()
    m = re.match(r'^(\d+[-.]\s*)?(.*)$', t)
    num, resto = m.group(1) or '', m.group(2)
    resto = resto[:1].upper() + resto[1:]
    resto = resto.replace('l’estat', 'l’Estat').replace('europa', 'Europa')
    return num + resto


def limpiar(lineas):
    out = [TITULO, '']
    i = 0
    while i < len(lineas):
        l = lineas[i]
        s = l.strip()
        i += 1
        if plain(s) == 'Programa Electoral':
            continue
        if re.match(r'^#+\s*\*\*EIVISSA, JUNY DE 2023', s):
            out.append(plain(s)); continue
        if s.startswith('#'):
            t = plain(s)
            nivel = '##' if re.match(r'^[A-ZÀ-Ú]+ PART:', t) else '###'
            out.append(f'{nivel} {titulo(s)}'); continue
        # principios «- **1- …**» y compromisos «**1. …**», «**2-…**», «**4.- …**»
        m = re.match(r'^(?:-\s+)?\*\*(\d+)\s*(?:\.-|-|\.)\s*(.*?)\*\*\s*$', s)
        if m:
            out.append(f'{m.group(1)}. {m.group(2)}'); continue
        # medida partida por el número de página 10
        m = re.match(r'^(.*\S)\s+10\s*$', l)
        if m and l.startswith('- '):
            j = i
            while j < len(lineas) and not lineas[j].strip():
                j += 1
            out.append(m.group(1) + ' ' + lineas[j].strip())
            i = j + 1
            continue
        if s.startswith('**') and s.endswith('**'):
            out.append(s[2:-2].strip()); continue
        out.append(l.replace('_Golden Visa_ ,', '_Golden Visa_,'))
    return out
