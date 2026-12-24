"""Compromís, generales 2019 (Més Compromís, 10N): «Programa Electoral 2019».

El PDF es la portada y las secciones «Eleccions Generals 2019» del programa conjunto de Compromís
(abril de 2019). Las páginas son apaisadas, a dos columnas, y el bruto de pymupdf4llm desordena los
bloques (medidas de la columna derecha antes que las de la izquierda, finales de medida fuera de
sitio), así que no se usa: el texto se rehace del PDF, que tiene una capa de texto buena, leyendo
cada página columna a columna (izquierda: x < 421) y de arriba abajo.

Estructura, por cuerpo y fuente:
- gris (0x808285): cabecera «Programa 2019» y número de página: fuera;
- negrita 45 blanca: bloque de las páginas separadoras («Cuidem de la gent», «Protegim la Terra»,
  «Garantim drets»), que se repite en cada separador junto al lema «Programa Electoral per a les
  Eleccions Generals de 2019» (negrita 23): fuera, salvo «Introducció», que no tiene capítulo
  numerado y pasa a ser ## ;
- negrita 26 blanca: capítulo numerado («1. Polítiques inclusives») → ## ;
- negrita 18 de color: apartado → ### ; si empieza por «- », subapartado → #### (sin el guion);
  un título puede ocupar varias líneas seguidas;
- negrita 14 de color «N.\t»: número de medida; «.\t» (se dibuja como guion): subpunto;
- regular / cursiva 9 y 8,3: texto. Los párrafos se separan por el salto vertical.
"""
import re
import pymupdf

PDF = None

GRIS = 0x808285
COL = 421
TERM = ('.', ':', ';', '!', '?', '»', ')')
SIGLAS = {'LGTBI', 'IVA'}


def _txt(spans):
    return ''.join(s['text'] for s in spans).replace('\t', ' ')


def _caso(t):
    """Títulos en mayúsculas → minúsculas con inicial mayúscula."""
    letras = [c for c in t if c.isalpha()]
    if not letras or any(c.islower() for c in letras):
        return t
    pal = [w if w in SIGLAS else w.lower() for w in t.split()]
    s = ' '.join(pal)
    return s[:1].upper() + s[1:]


def _une(a, b):
    a = a.rstrip(' ')
    b = b.strip()
    if not a:
        return b
    if a.endswith('\xad'):
        return a[:-1] + b
    if re.search(r'\w-$', a):
        return a + b
    return a + ' ' + b


def _lineas(p):
    out = []
    for b in p.get_text('dict', flags=pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_PRESERVE_IMAGES)['blocks']:
        for l in b.get('lines', []):
            sp = [s for s in l['spans'] if s['text'].strip()]
            if not sp or sp[0]['color'] == GRIS:
                continue
            x0, y0 = l['bbox'][0], l['bbox'][1]
            col = 0 if x0 < COL else 1
            out.append((col, round(y0, 1), x0, sp))
    out.sort(key=lambda r: (r[0], r[1], r[2]))
    return out


def limpiar(lineas):
    d = pymupdf.open(PDF)
    bloques = []          # (tipo, texto, x_texto, y_ultima, cuerpo)
    cur = None            # bloque abierto

    def cierra():
        nonlocal cur
        if cur:
            bloques.append(cur)
        cur = None

    titulo = None
    for p in d:
        nueva_col = True
        prev_col = None
        for col, y, x0, sp in _lineas(p):
            if col != prev_col:
                nueva_col, prev_col = True, col
            s0 = sp[0]
            size = round(s0['size'], 1)
            bold = 'Bold' in s0['font']
            t = _txt(sp)
            if bold and size >= 40:
                cierra()
                if t.strip() == 'Introducció':
                    bloques.append(['h2', t.strip()])
                continue
            if bold and 20 < size < 25:
                continue
            if bold and 25 <= size < 30:
                cierra()
                bloques.append(['h2', t.strip()])
                continue
            if bold and 17 <= size < 20:
                if p.number in (0, len(d) - 1):   # portada y contraportada
                    if titulo is None:
                        titulo = t.strip()
                    continue
                if (cur and cur[0] == 'h' and not t.lstrip().startswith('- ')
                        and not nueva_col and y - cur[3] < 30):
                    cur[1] = _une(cur[1], t)
                    cur[3] = y
                    continue
                cierra()
                cur = ['h', t, x0, y, size]
                nueva_col = False
                continue
            # marcador de medida o de subpunto
            if bold and size >= 13 and re.match(r'^\s*(\d+\.|\.)\s*$', s0['text']):
                cierra()
                m = s0['text'].strip()
                resto = _txt(sp[1:]).strip()
                # cur[2]: x del marcador; cur[4]: cuerpo del texto (None hasta la primera línea)
                cur = ['n' if m != '.' else 'b', m + ' ' if m != '.' else '', x0, y, None]
                if resto:
                    cur[1] += resto
                    cur[3], cur[4] = sp[1]['bbox'][1], round(sp[1]['size'], 1)
                nueva_col = False
                continue
            # texto
            size_t = size
            if re.match(r'\s*-\s', t) and x0 - (57 if col == 0 else 449) > 30:
                # llista amb guions dins d'un paràgraf (p. 89, modalitats turístiques)
                cierra()
                cur = ['d', re.sub(r'^\s*-\s*', '', t), x0, y, size_t]
                nueva_col = False
                continue
            if cur and cur[0] in ('n', 'b') and cur[4] is None:
                # primera línea de la medida
                cur[1] += t.strip()
                cur[3], cur[4] = y, size_t
                nueva_col = False
                continue
            if cur and cur[0] in ('p', 'n', 'b'):
                paso = 1.6 * (cur[4] or size_t) + 2
                if nueva_col:
                    # també si el text va sagnat com el d'una mesura: segon paràgraf de la mesura
                    # de la columna anterior (p. 19)
                    sigue = (not cur[1].rstrip(' \xad').endswith(TERM)
                             or t.lstrip()[:1].islower()
                             or (cur[0] in ('n', 'b') and x0 - (57 if col == 0 else 449) > 40))
                else:
                    # el texto de una medida va sangrado unos 28 pt respecto a su número
                    sigue = (y - cur[3]) < paso and (cur[0] == 'p' or x0 > cur[2] + 15)
                if sigue:
                    if nueva_col and cur[0] in ('n', 'b'):
                        cur[2] = x0 - 28
                    cur[1] = _une(cur[1], t)
                    cur[3] = y
                    nueva_col = False
                    continue
            cierra()
            cur = ['p', t, x0, y, size_t]
            nueva_col = False
    cierra()

    titulo = titulo or 'Programa Electoral 2019'
    out = ['# ' + titulo[:1] + titulo[1:].lower(), '']
    for b in bloques:
        tipo, t = b[0], re.sub(r'\s+', ' ', b[1].replace('\xad', '')).strip()
        if tipo == 'h2':
            out += ['## ' + _caso(t), '']
        elif tipo == 'h':
            if t.startswith('- '):
                out += ['#### ' + _caso(t[2:].strip()), '']
            else:
                out += ['### ' + _caso(t), '']
        elif tipo == 'n':
            if re.fullmatch(r'\d+\.', t):
                continue   # número sin texto (8 y 9 de «Cooperació internacional», p. 131)
            out += [t, '']
        elif tipo == 'd':
            out += ['- ' + t, '']
        elif tipo == 'b':
            if out and out[-1] == '':
                out.pop()
            out += ['  - ' + t, '']
        else:
            out += [t, '']
    return out
