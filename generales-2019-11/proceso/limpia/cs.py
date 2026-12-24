"""Limpieza propia del programa de Ciudadanos (Elecciones generales del 10 de noviembre de 2019).

Cs publicó el programa solo como página web; el PDF (32 páginas) se generó con proceso/ocr/web_html.py a partir
de la copia descargada: una nota inicial sobre la procedencia del documento, el título «Programa electoral /
ELECCIONES GENERALES 2019 - 10N» y diez bloques numerados en romanos (I-X), con apartados numerados dentro de cada
bloque y 250 medidas numeradas de forma correlativa. Cada medida es un párrafo con el compromiso en negrita y su
explicación detrás. No hay cabeceras ni pies ni folios.

- La nota inicial («Documento generado a partir de…») no es del partido: se quita.
- Título → «# Programa electoral elecciones generales 2019 - 10N».
- Bloques → «## I. Título»; apartados → «### N. Título» (el bruto pierde el «###» en tres de ellos).
- Medidas → «N. **compromiso** explicación».
- Ocho medidas (16, 84, 97, 141, 148, 186, 200 y 221) llevan una sublista → «   - Punto».
- Arreglos de la conversión: los párrafos cortados por el salto de página y la negrita de la medida partida en
  dos por el salto de página («…todos los**» / «**operadores.**»), que a veces el bruto saca como punto de lista.
"""
import re

TITULO = '# Programa electoral elecciones generales 2019 - 10N'


def limpiar(lineas):
    out = []
    for l in lineas:
        s = l.strip()
        if not s:
            continue
        if s.startswith('Documento generado a partir de una página web'):
            continue
        if s.startswith('# '):
            out.append(TITULO)
            continue
        if s == 'ELECCIONES GENERALES 2019 - 10N':
            continue
        m = re.match(r'^## \*\*([IVX]+\. .+?)\*\*$', s)
        if m:
            out.append(f'## {m.group(1).strip()}')
            continue
        m = re.match(r'^(?:### )?\*\*(\d+\. [^*]+?)\s*\*\*$', s)
        if m:
            out.append(f'### {m.group(1)}')
            continue
        if re.match(r'^\d+\. \*\*', s):
            out.append(s)
            continue
        # punto de una sublista, o continuación de lo anterior cortada por el salto de página
        prev = out[-1]
        assert re.match(r'^(\d+\. \*\*| +- )', prev), s
        punto = s.startswith('- ')
        s = s.removeprefix('- ')
        if punto and s.lstrip('*')[0].isupper() or prev.rstrip('* ').endswith(':'):
            out.append(f'   - {s}')
            continue
        if prev.endswith('**') and s.startswith('**'):
            out[-1] = prev[:-2] + ' ' + s[2:]
        else:
            out[-1] = prev + ' ' + s
    res = []
    for l in out:
        if res:
            res.append('')
        res.append(l)
    return res
