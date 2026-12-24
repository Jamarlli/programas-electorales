"""Limpieza propia del programa del BNG (Eleccións xerais 23 de xullo de 2023, en gallego).

Estructura del PDF: portada (p. 1), índice (p. 2), «0. Introdución» y catorce capítulos «N. Título»
con apartados sin numerar. Las propuestas son viñetas «•» (texto), a dos niveles según su sangría.
En cada página se repite el lema «Que Galiza Conte! Con Máis Forza!» y un pie con el capítulo y la
página (el pie no llega al bruto).

Fallos de la conversión que se reparan aquí, comparando con el texto del propio PDF:
- pymupdf4llm pasa a minúscula la T y la D mayúsculas de una de las fuentes («transferencia»,
  «LGBt», «OtAN»): se restauran alineando las palabras del bruto con las del PDF;
- los guiones blandos del PDF salen como espacio («secto res»);
- la viñeta y su nivel se pierden o se confunden a menudo: se toman de las viñetas del PDF.
"""
import re
import difflib
import pymupdf
from clean import plain

PDF = None  # el pdf de partidos.json: lo pone limpia_uno.py

LEMA = re.compile(r'^Que \*\*Galiza\*\* Conte! \*\*Con Máis Forza!\*\*$')

# Viñeta con el lema de la página mezclado por la conversión (p. 13)
SAREB = ('- Que • transferencia dos activos da SAREB',
         '- Transferencia dos activos da SAREB (entidade de xestión de activos inmobiliarios das entidades '
         'financeiras saneadas) situados na Galiza, para incorporación nunha Bolsa de vivendas e inmóbeis '
         'para fomento da vivenda pública social en Galiza.')

# Medidas sin viñeta en el PDF: párrafos de propuesta (arranque de la línea)
SIN_VINETA = (
    'Recoñecemento legal das',          # 3, «Promover a igualdade real»
    'Impulso de políticas de',
    'Impulsar medidas dirixidas a',
    'Traspaso de todos os programas educativos',  # 6, educación (p. 33)
)

# Puntos que restituyen la «derrogación íntegra das contrarreformas laborais… entre outros dereitos:»
# (en el PDF van al mismo nivel, pero son su enumeración)
SUBNIVEL = (
    'Os 45 días de indemnización',
    'A autorización administrativa nos despedimentos',
    'Os salarios de tramitación',
    'Que non se poidan producir descolgues',
    'Que non poida haber modificación das condicións',
    'Medidas que poñan control á subcontratación',
    'A prevalencia dos convenios sectoriais',
)

# Títulos falsos: continuación de la línea anterior cortada por el salto de página
CONTINUACION = ('e social das persoas trans.', 'partidas de gasto social.', 'Investigación Pesqueira')


def letras(s):
    return re.sub(r'[^a-záéíóúñü]', '', plain(s).replace('**', '').lower())


def leer_pdf():
    doc = pymupdf.open(PDF)
    texto = '\n'.join(p.get_text() for p in doc)
    vinetas = []
    for p in doc:
        lineas = []
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                lineas.append((l['bbox'][0], l['bbox'][1], ''.join(s['text'] for s in l['spans'])))
        for x, y, t in lineas:
            if t.strip() == '•':
                cand = sorted((x2, t2) for x2, y2, t2 in lineas if abs(y2 - y) < 3 and x2 > x + 2)
                vinetas.append((letras(cand[0][1])[:25], 1 if x < 195 else 2))
    return texto, vinetas


def guiones_blandos(lineas, texto):
    """«secto res» -> «sectores»: el guion blando del PDF salió como espacio."""
    pares = set(re.findall(r'(\w+)\xad\s*(\w+)', texto))
    out = []
    for l in lineas:
        for a, b in pares:
            l = re.sub(rf'\b{re.escape(a)} {re.escape(b)}\b', a + b, l)
        out.append(l)
    return out


def mayusculas(lineas, texto):
    """Restaura las mayúsculas perdidas (sobre todo T y D) alineando las palabras del bruto con las del PDF."""
    pdf = re.findall(r'\w+', texto.replace('\xad', ''))
    toks = [(i, m.start(), m.group()) for i, l in enumerate(lineas) for m in re.finditer(r'\w+', l)]
    sm = difflib.SequenceMatcher(None, [t[2].lower() for t in toks], [w.lower() for w in pdf], autojunk=False)
    cambios = {}
    for tag, a1, a2, b1, b2 in sm.get_opcodes():
        if tag != 'equal':
            continue
        for k in range(a2 - a1):
            i, pos, w = toks[a1 + k]
            p = pdf[b1 + k]
            if w != p:
                cambios.setdefault(i, []).append((pos, p))
    out = list(lineas)
    for i, cs in cambios.items():
        l = out[i]
        for pos, p in cs:
            l = l[:pos] + p + l[pos + len(p):]
        out[i] = l
    return out


def limpiar(lineas):
    texto, vinetas = leer_pdf()
    # portada e índice: todo lo anterior a «0. INTRODUCIÓN»; lema de cada página
    ini = next(i for i, l in enumerate(lineas) if l.startswith('# ') and 'INTRODUCI' in l)
    lineas = [l for l in lineas[ini:] if not LEMA.match(l.strip())]
    lineas = [SAREB[1] if l.startswith(SAREB[0]) else l for l in lineas]
    # la primera línea de la p. 30 no llegó al bruto: final de la viñeta de las portas xiratorias
    i = next(i for i, l in enumerate(lineas) if l.rstrip().endswith('daquelas persoas que ostentaren'))
    lineas[i] = lineas[i].rstrip() + ' a condición de Deputadas e Senadoras.'

    lineas = guiones_blandos(lineas, texto)
    lineas = mayusculas(lineas, texto)

    out = ['# Programa electoral. Eleccións xerais 2023', '']
    ptr = vistas = 0
    for l in lineas:
        s = l.strip()
        # negritas rotas: «o i **nvestimento» -> «o **investimento»
        s = re.sub(r'(?<!\w)([b-df-hj-np-tv-zñ]) \*\*(\w)', r'**\1\2', s)
        s = s.replace('** **', ' ').replace('** ,', '**,').replace('ALCOASan Cibrao', 'ALCOA-San Cibrao')
        if not s:
            out.append(''); continue
        m = re.match(r'^(#+)\s+(.*)$', s)
        if m:
            t = plain(m.group(2))
            if t.startswith(CONTINUACION):
                s = m.group(2)
            elif len(m.group(1)) == 1:  # capítulo
                t = t.replace('INTRODUCIÓN', 'Introdución')
                out.append('## ' + t); continue
            elif not t.startswith('•'):
                out.append('### ' + t); continue
            else:
                s = re.sub(r'^(\*\*)?•\s*', r'\1', m.group(2))  # viñeta tomada por título
        if s.replace('**', '').startswith(CONTINUACION):
            j = len(out) - 1
            while not out[j].strip():
                j -= 1
            out[j] = (out[j] + ' ' + s).replace('** **', ' ')
            del out[j + 1:]
            continue
        c = re.sub(r'^(\*\*)?[-•]\s*', r'\1', s)
        c = re.sub(r'^-\s+', '', c)
        k = letras(c)
        nivel = None
        for j in range(ptr, min(ptr + 6, len(vinetas))):
            if k.startswith(vinetas[j][0]):
                nivel, ptr = vinetas[j][1], j + 1
                vistas += 1
                break
        if nivel is None and plain(c).replace('**', '').startswith(SIN_VINETA):
            nivel = 1
        if nivel == 1 and plain(c).replace('**', '').startswith(SUBNIVEL):
            nivel = 2
        if nivel:
            out.append(('- ' if nivel == 1 else '  - ') + c)
        else:
            out.append(c)
    assert vistas == len(vinetas), (vistas, len(vinetas))
    return out
