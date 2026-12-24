"""Limpieza propia del programa de Podemos para Unidas Podemos en las generales del 10 de noviembre de 2019
(«Las razones siguen intactas», 119 páginas).

El PDF que se procesa es la copia de proceso/ocr/ (el original con el texto blanco oculto de la versión del 28A
quitado); tiene capa de texto propia.

Estructura del PDF:
- p. 1 portada «Programa de PODEMOS.» / «Las razones siguen intactas» → «# Las razones siguen intactas»
  (se quita «Programa de PODEMOS.», el logotipo de la portada); p. 3 índice (se quita); p. 4 nota sobre el
  programa de 2016 (párrafo bajo el título).
- Nueve capítulos (##): «El país que podemos ser» y los ocho del índice. Cada uno (salvo el primero) empieza
  con una portadilla («#### Título» en el bruto) que se quita; el título se toma del que encabeza el texto
  («###### Título»). Su introducción son párrafos de exposición.
- 289 medidas numeradas «1.»-«289.» con el número en el margen y el arranque en negrita (el bruto pierde la
  negrita y se deja así). El bruto deja muchos números solos («###### 30.», «###### 31.», «###### 32.») y el
  texto de esas medidas después, sin número, o pone el número con la primera línea como título
  («###### 36. Elaborar … Es-»). Para no adivinar, la numeración se rehace con el PDF: se lee, en cada
  página, qué línea de texto empieza a la altura de cada número del margen y, en el bruto, se pone «N. » al
  párrafo (o título) que empieza igual, en orden. Se comprueba que salen las 289.
- Basura que se quita: cabecera «Las razones siguen intactas» («### …» en el bruto) y números de página;
  «Recomendaciones / para eventos» (texto oculto de la p. 25) y el logotipo «PODEMOS.»; el texto oculto
  bajo la portadilla de la p. 113 (repite la introducción de «Garantías de Justicia Territorial», que sí
  está en la p. 115).
- Dos medidas (106 y 199) tienen el arranque en negrita en una línea propia; el bruto lo convierte en título y
  deja el texto en otro párrafo: se unen en un solo punto.
- Reparaciones de la conversión: el espacio que mete antes del punto («allá .» → «allá.») y el texto que
  dejan partido las etiquetas <mark> en «online y presenciales» («o nline y pre se nciales»).
"""
import re
import pymupdf
from clean import plain

PDF = None

TITULO = '# Las razones siguen intactas'

CAPITULOS = (
    'El país que podemos ser',
    'Horizonte Verde y Nuevo Modelo Industrial',
    'Horizonte Morado y Economía de los Cuidados',
    'Horizonte Digital y Nueva Economía',
    'Garantías Democráticas y de Ciudadanía',
    'Garantías de Justicia Laboral y Pensiones',
    'Garantías de Justicia Social',
    'Garantías de Justicia Fiscal',
    'Garantías de Justicia Territorial',
)

QUITA = (
    r'^#*\s*Programa de PODEMOS\.$',
    r'^#*\s*Las razones s.*guen.*ntactas$',
    r'^#*\s*Índice$',
    r'^\|.*\|$',
    r'^\d+$',
    r'^Recomendaciones$',
    r'^para eventos$',
    r'^\**PODEMOS\.\**$',
    r'^#*\s*\d+\.$',  # número de medida solo: se rehace con el PDF
)


def clave(s):
    s = re.sub(r'<[^>]+>', '', s).replace('\xad', '')
    return re.sub(r'[^0-9a-záéíóúñü]', '', s.lower())


def medidas_pdf():
    """[(número, clave del arranque)] en el orden del PDF."""
    res = []
    for p in pymupdf.open(PDF):
        lin = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                lin.append((l['bbox'], ''.join(s['text'] for s in l['spans'])))
        for bb, t in lin:
            m = re.match(r'^\s*(\d+)\.\s*$', t)
            if not m:
                continue
            al = [t2 for bb2, t2 in lin if abs(bb2[1] - bb[1]) < 6 and bb2[0] > bb[0] + 10]
            assert al, (m.group(1), t)
            # solo la primera línea, sin la palabra que queda partida al final
            res.append((int(m.group(1)), clave(al[0].rsplit(' ', 1)[0] if '\xad' in al[0] else al[0])[:25]))
    assert [n for n, _ in res] == list(range(1, len(res) + 1)), 'numeración del PDF'
    return res


def limpiar(lineas):
    med = medidas_pdf()
    i = 0  # siguiente medida por colocar
    out = [TITULO, '']
    saltar = unir = False
    for l in lineas:
        s = l.strip()
        if saltar:  # texto oculto de la portadilla de la p. 113, hasta su número de página
            if re.match(r'^\d+$', s):
                saltar = False
            continue
        if s == 'Garantías de Justicia Territorial':
            saltar = True
            continue
        if any(re.match(r, s) for r in QUITA):
            continue
        s = s.replace('apuestas o nline y pre se nciales', 'apuestas online y presenciales')
        s = re.sub(r'(?<=\S) \.(?=\s|$)', '.', s)
        if not s:
            out.append('')
            continue
        titulo = s.startswith('#')
        if titulo:
            t = plain(re.sub(r'^#+\s*', '', s))
            if t in CAPITULOS:
                if s.startswith('#####'):
                    out += [f'## {t}', '']
                continue  # portadilla
            s = t
        m = re.match(r'^(\d+)\.\s+(.*)$', s)
        if m and i < len(med) and int(m.group(1)) == med[i][0]:
            out.append(f'{m.group(1)}. {m.group(2)}')
            i += 1
            continue
        if i < len(med) and clave(s).startswith(med[i][1]):
            out.append(f'{med[i][0]}. {s}')
            i += 1
            unir = titulo and s.endswith('.')
            continue
        if unir:  # el arranque en negrita de la medida salió como título y su texto, aparte
            k = len(out) - 1
            while not out[k]:
                k -= 1
            out[k:] = [out[k] + ' ' + s]
            unir = False
            continue
        if l.lstrip().startswith('#'):
            raise ValueError(f'título inesperado: {l!r}')
        out.append(s)
    assert i == len(med), f'colocadas {i} de {len(med)} medidas; falta la {med[i][0]}'
    return out
