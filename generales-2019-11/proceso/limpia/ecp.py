"""Limpieza propia del programa de En Comú Podem «Si vols solucions, vota solucions.» (generales del 10 de
noviembre de 2019), en catalán.

El bruto de pymupdf4llm sale muy roto en este PDF: parte casi todas las viñetas en dos («- **Arranque en
negreta** » + «- resto»), mezcla el orden de las columnas en algunas páginas (p. 7) y pega viñetas en medio
de la línea. Por eso esta limpieza no usa el bruto: rehace el texto desde el PDF (PDF = None), que está bien
maquetado y lleva la estructura en las fuentes:
- Dos columnas (x≈36 y x≈298). Los bloques que cruzan las dos (introducciones) cortan la página en franjas, y
  en cada franja va primero la columna izquierda y luego la derecha. En la p. 11 hay un corte más (TALLS).
- Fuera: portada (p. 1, de ahí sale el título junto con el del índice), índice (p. 2), contraportada en blanco
  (p. 168), la cabecera de página (TiemposText 14: «BLOC N. …»; Tiempos 12 en las pp. 4-5), el pie vertical
  «Programa Eleccions Generals En Comú Podem Novembre 2019», los números de página y una «z» suelta (p. 40).
- Títulos: TiemposDisplay 67 («BLOC N.» + título) -> ##; el de 34 de la presentación (p. 3) -> ##;
  TiemposDisplay 20: «N.N» -> ###, «N.N.N» -> #### (la numeración tal cual, aunque se repita o salte, como el
  «1.1.1» de 1.2 o el «1.» de 2.1); los de 20 sin número («Habitatge:» en 3.9.3…) -> #####.
- Párrafos enteros en negrita y cortos (subtítulos como «A. Model econòmic…», «Eix 1…» o los epígrafes de
  4.1 y 4.2) -> #####.
- Medidas: viñetas «●» -> «- », con su arranque en negrita; las líneas sangradas son su continuación, también
  al pasar de columna o de página. Los subpuntos «ο» (sangrados) -> «  - ». En las pp. 114 y 165 el PDF pone
  viñeta en cada línea: una viñeta que empieza en minúscula tras otra sin puntuación final sigue la anterior.
- Párrafos: un salto vertical mayor que el interlineado abre párrafo; un párrafo que sigue en otra columna o
  página se une si el anterior no acaba en puntuación ni es un subtítulo en negrita.
- La p. 26 empieza 1.7 con un párrafo en minúscula («desregulació absoluta…», le falta el principio en el
  PDF): su primera palabra va en cursiva para que join_broken no lo pegue al título.
- Las tablas de objetivos de 1.2 (pp. 11-12, letra de 9,5): la cabecera -> «##### Objectius — Justificació»
  (o «— Explicació de com crear-los») y un punto por fila, «Objectiu — Justificació»; si una celda de
  explicación tiene varias viñetas, las siguientes van como subpuntos; si la de objetivos tiene varias, las
  siguientes son puntos aparte.
- Erratas y repeticiones del PDF se dejan tal cual («Solcial», «mpulsar», «ntegració», 4.1.2 dos veces, el
  párrafo repetido al final de 3.9 y al principio de 3.10, «Per això proposem:» dos veces en 3.3.6…).
"""
import re
import pymupdf

PDF = None

TITULO = '# Si vols solucions, vota solucions. Programa eleccions generals En Comú Podem novembre 2019'

TERM = tuple('.:;!?)»"”…')
MID = 292          # frontera entre columnas
BASE = {'L': 36, 'R': 298, 'F': 36}


def _negreta(font):
    return 'Bold' in font


def _linies(pag, talls_extra=()):
    """Líneas de texto de la página, sin cabeceras ni pies, con sus fragmentos (texto, negrita)."""
    crues = []
    for b in pag.get_text('dict')['blocks']:
        ample = b['bbox'][2] - b['bbox'][0] > 330
        for l in b.get('lines', []):
            if l['dir'] != (1.0, 0.0):
                continue
            sp = [s for s in l['spans'] if s['text']]
            if not sp or not ''.join(s['text'] for s in sp).strip():
                continue
            x0, y0, x1, y1 = l['bbox']
            s0 = next(s for s in sp if s['text'].strip())
            mida, font = round(s0['size'], 1), s0['font']
            if x0 > 550:
                continue  # número de página
            if font == 'TiemposText-Medium' and mida == 14:
                continue  # cabecera «BLOC N. …»
            if 'Tiempos' in font and mida == 12 and y0 < 60:
                continue  # cabecera de la presentación
            if 'Light' in font and mida in (9.0, 10.5):
                continue  # pie
            if ''.join(s['text'] for s in sp).strip() == 'z':
                continue  # carácter suelto al pie de la p. 40
            crues.append(dict(x0=x0, y0=y0, x1=x1, y1=y1, mida=mida, font=font, ample=ample,
                              frag=[(s['text'], _negreta(s['font'])) for s in sp]))
    # fusionar líneas partidas en la misma altura y columna
    for c in crues:
        c['col'] = 'F' if c['ample'] else ('L' if c['x0'] < MID else 'R')
    crues.sort(key=lambda c: (c['col'] == 'R', round(c['y0']), c['x0']))
    out = []
    for c in crues:
        p = out[-1] if out else None
        if p and p['col'] == c['col'] and abs(p['y0'] - c['y0']) < 3 and c['x0'] >= p['x1'] - 2:
            p['frag'] += c['frag']; p['x1'] = c['x1']
            continue
        out.append(c)
    for c in out:
        t = ''.join(f for f, _ in c['frag'])
        c['vinyeta'] = t.lstrip().startswith('●')
        c['sub'] = re.match(r'^\s*ο(\s|$)', t) is not None
        # fuera los «●» de la viñeta (vienen dos: uno en negrita y otro normal) y los «ο» de los subpuntos
        fr, inici = [], True
        for f, n in c['frag']:
            if inici:
                f2 = f.lstrip()
                while f2.startswith('●') or re.match(r'ο(\s|$)', f2):
                    f2 = f2[1:].lstrip()
                if f2:
                    inici = False
                f = f2
            if f:
                fr.append((f, n))
        c['frag'] = fr
    out = [c for c in out if c['frag']]
    # ordenar: franjas cortadas por las líneas que cruzan las dos columnas
    fulls = sorted((c for c in out if c['col'] == 'F'), key=lambda c: c['y0'])
    talls = sorted([c['y0'] for c in fulls] + list(talls_extra))
    franja = lambda c: sum(1 for y in talls if y < c['y0'] - 1)
    seq = []
    for k in range(len(talls) + 1):
        if k:
            seq += [c for c in fulls if c['y0'] == talls[k - 1]]
        for col in 'LR':
            cs = sorted((c for c in out if c['col'] == col and franja(c) == k), key=lambda c: (c['y0'], c['x0']))
            for i, c in enumerate(cs):
                c['inici'] = i == 0
            seq += cs
    for c in fulls:
        c['inici'] = False
    return seq


def _afegir(item, frag):
    """Añade los fragmentos de una línea al elemento, uniendo bien el final de la línea anterior."""
    fs = item['frag']
    if fs:
        t, n = fs[-1]
        t = t.rstrip(' ')
        if t.endswith('\xad'):
            fs[-1] = (t[:-1], n)
        elif re.search(r'\w-$', t):
            fs[-1] = (t, n)
        else:
            fs[-1] = (t + ' ', n)
    fs += [(f.replace('\xad', '') if i else f.lstrip().replace('\xad', ''), n) for i, (f, n) in enumerate(frag)]


def _text(frag):
    """Texto con negritas en Markdown."""
    runs = []
    for f, n in frag:
        if not f.strip():
            n = runs[-1][1] if runs else False
        if runs and runs[-1][1] == n:
            runs[-1][0] += f
        else:
            runs.append([f, n])
    out = ''
    for f, n in runs:
        if n and f.strip():
            a = f[:len(f) - len(f.lstrip())]
            z = f[len(f.rstrip()):]
            out += a + '**' + f.strip() + '**' + z
        else:
            out += f
    out = re.sub(r'\s+', ' ', out).strip()
    out = re.sub(r'\*\*\s*\*\*', ' ', out)
    return out


def _tot_negreta(frag):
    return all(n for f, n in frag if f.strip())


def _celles(linies):
    """Agrupa las líneas de una celda en viñetas."""
    vs = []
    for y, t in linies:
        t = t.replace('\xad', '')
        if t.lstrip().startswith('●'):
            t = t.strip().lstrip('●').strip()
            if t:
                vs.append([y, t])
        elif vs:
            a = vs[-1][1]
            vs[-1][1] = (a + t.strip()) if re.search(r'\w-$', a) else (a + ' ' + t.strip())
    for v in vs:
        v[1] = re.sub(r'\s+', ' ', v[1]).strip()
    return vs


def _files_taula(pag):
    cel = []
    for b in pag.get_text('dict')['blocks']:
        for l in b.get('lines', []):
            sp = [s for s in l['spans'] if s['text'].strip()]
            if sp and round(sp[0]['size'], 1) == 9.5:
                cel.append((l['bbox'][0], l['bbox'][1], ''.join(s['text'] for s in l['spans'])))
    colx = sorted({round(x) for x, _, _ in cel})
    grups = []
    for x in colx:
        if grups and x - grups[-1][-1] < 20:
            grups[-1].append(x)
        else:
            grups.append([x])
    colx = [g[0] for g in grups]
    ci = lambda x: max(i for i, c in enumerate(colx) if round(x) >= c - 1)
    out = []
    for par in range(0, len(colx), 2):
        obj = _celles(sorted((y, t) for x, y, t in cel if ci(x) == par))
        exp = _celles(sorted((y, t) for x, y, t in cel if ci(x) == par + 1))
        # cada viñeta de objetivo abre fila si tiene una explicación a su altura
        files = []
        for y, t in obj:
            files.append([y, t, []])
        for y, t in exp:
            # la explicación va con la fila de objetivo más cercana por arriba
            f = max((f for f in files if f[0] <= y + 4), key=lambda f: f[0])
            f[2].append(t)
        for y, t, es in files:
            if es:
                out.append(f'- {t} — {es[0]}')
                out += [f'  - {e}' for e in es[1:]]
            else:
                out.append(f'- {t}')
            out.append('')
    return out


# Franjas que no marca ninguna línea a todo lo ancho: en la p. 11 la columna derecha sigue la introducción de
# 1.2 y debajo, en la izquierda, empiezan «3 eixos i 14 objectius» y la tabla.
TALLS = {11: (245,)}

TAULA_CAP = {11: '##### Objectius — Justificació', 12: '##### Objectius — Explicació de com crear-los'}
TAULA_RE = r'Objectius|Justificació|Explicació de com crear-los'


def limpiar(lineas):
    doc = pymupdf.open(PDF)
    items = []   # dict(tipus='h'|'p'|'b'|'raw', nivell, frag, mida)
    prev = None  # línea anterior
    for npag in range(2, doc.page_count - 1):   # pp. 3-167
        pag = doc[npag]
        taula = npag + 1 in (11, 12)
        taula_feta = cap_fet = False
        for c in _linies(pag, TALLS.get(npag + 1, ())):
            if c['mida'] == 9.5:
                if not taula_feta:
                    items.append(dict(tipus='raw', linies=_files_taula(pag)))
                    taula_feta = True
                prev = None
                continue
            text = _text(c['frag'])
            if taula and not re.sub(TAULA_RE, '', text.replace('**', '')).strip():
                if not cap_fet:
                    items.append(dict(tipus='raw', linies=[TAULA_CAP[npag + 1]]))
                    cap_fet = True
                continue
            head = 'Tiempos' in c['font']
            darrer = items[-1] if items else None
            gap = (c['y0'] - prev['y1']) if (prev and not c['inici'] and prev['col'] == c['col']) else None
            if head:
                if (darrer and darrer['tipus'] == 'h' and prev and prev.get('head') and darrer['mida'] == c['mida']
                        and (c['mida'] > 30 or (gap is not None and gap < 5
                                                and not re.match(r'\d+\.\d', text)))):
                    _afegir(darrer, c['frag'])
                else:
                    items.append(dict(tipus='h', mida=c['mida'], frag=list(c['frag'])))
                c['head'] = True
                prev = c
                continue
            sang = c['x0'] - BASE[c['col']] > 8
            marca = 'b' if c['vinyeta'] else ('s' if c['sub'] else None)
            if marca and darrer and darrer['tipus'] == marca and re.match(r'^[a-zà-ÿ]', text) \
                    and not _text(darrer['frag']).endswith(TERM):
                # viñeta puesta en cada línea (pp. 114 y 165): sigue el punto anterior
                _afegir(darrer, c['frag'])
            elif marca:
                items.append(dict(tipus=marca, frag=[]))
                _afegir(items[-1], c['frag'])
            elif darrer and darrer['tipus'] in ('p', 'b', 's') and (
                    (gap is not None and gap < 3 and not (darrer['tipus'] in 'bs' and not sang)
                     and not prev.get('head'))
                    or (gap is None and sang and darrer['tipus'] in 'bs')
                    or (gap is None and not sang and darrer['tipus'] == 'p'
                        and not _text(darrer['frag']).endswith(TERM) and not _tot_negreta(darrer['frag']))):
                _afegir(darrer, c['frag'])
            else:
                items.append(dict(tipus='p', frag=[]))
                _afegir(items[-1], c['frag'])
            prev = c

    out = [TITULO, '']
    for it in items:
        if it['tipus'] == 'raw':
            out += it['linies'] + ['']
            continue
        t = _text(it['frag'])
        if it['tipus'] == 'h':
            t = t.replace('**', '')
            if it['mida'] > 60:
                t = re.sub(r'^(BLOC \d+\.)\s*', r'\1 ', t)
                out.append('## ' + t)
            elif it['mida'] > 30:
                out.append('## ' + t)
            else:
                m = re.match(r'^(\d+(?:\.\d+)*)\.?\s', t)
                out.append(((('###' if m.group(1).count('.') <= 1 else '####') if m else '#####')) + ' ' + t)
        elif it['tipus'] == 'b':
            out.append('- ' + t)
        elif it['tipus'] == 's':
            out.append('  - ' + t)
        else:
            if _tot_negreta(it['frag']) and len(t) < 200:
                out.append('##### ' + t.replace('**', ''))
            else:
                if re.match(r'^[a-zà-ÿ]', t) and out[-2].startswith('#'):
                    # párrafo que empieza en minúscula tras un título (p. 26, falta el principio en el PDF):
                    # primera palabra en cursiva para que join_broken no lo pegue al título
                    t = re.sub(r'^(\w+)', r'_\1_', t)
                out.append(t)
        out.append('')
    return out
