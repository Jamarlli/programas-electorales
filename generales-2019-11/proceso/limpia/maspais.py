"""Limpieza propia del programa de Más País-Equo para las generales del 10N de 2019 («Programa.
Elecciones generales 10N. Reducido»).

El PDF (102 páginas) tiene portada, índice y diez capítulos, casi todos con una portadilla (título en
blanco sobre foto) que se quita porque repite el título del capítulo. Cabecera «PROGRAMA ELECCIONES
GENERALES 10N (RESUMEN)», pie «MASPAIS.ES» y número de página, que la conversión ya quita casi siempre.

La jerarquía se lee del PDF (tipo, cuerpo y color de cada rótulo):
- títulos de capítulo (amarillo, 27-36 pt) → «##»; subcapítulos (amarillo, 18 pt: «Un País más
  feminista», «Más Educación», «Un país para la infancia»…) → «###»;
- rótulos verdes de 13 pt: en el capítulo 1 («Un Acuerdo Verde para España») son los títulos de cada
  propuesta (allí no hay otro nivel); en el resto son apartados: los de MAYÚSCULAS → «###» (en minúsculas
  normales), y los demás → «####» cuando cuelgan de un subcapítulo o de un apartado en mayúsculas, o «###»
  si no;
- rótulos en negrita de 11 pt (verde oscuro) → título de una propuesta.
Cada propuesta (rótulo + sus párrafos, viñetas y listas numeradas) es una medida «- **Rótulo**», con sus
párrafos en el mismo punto y sus viñetas y listas como subpuntos. Lo que va bajo un título o apartado
antes de la primera propuesta (introducciones) son párrafos normales.
"""
import re
import sys
import unicodedata

PDF = None

TITULO = '# Programa. Elecciones generales 10N. Reducido'

DROP = (r'^PROGRAMA ELECCIONES GENERALES 10N \(RESUMEN\)$', r'^\**MASPAIS\.ES\**$',
        r'^facebook\.com/MasPaisEs')

# Arreglos de la conversión: (texto, arreglo)
ARREGLOS = [
    ('Artículo 10, D _e los derechos y deberes fundamentales_ ,',
     'Artículo 10, _De los derechos y deberes fundamentales_,'),
    ('Industria Verde (20202030).', 'Industria Verde (2020-2030).'),  # guion de fin de línea perdido
    ('en formatos abiertos _._', 'en formatos abiertos.'),
]
# Párrafos cortados por el salto de página que siguen con mayúscula: (fin, principio)
CORTES = [('Plan Nacional de Uso y Gestión de', 'Aguas Subterráneas que vele')]


def n(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('\u00ad', ''))
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', '', s)


def rotulos():
    """Rótulos del PDF en orden: (tipo, texto normalizado)."""
    import pymupdf
    doc = pymupdf.open(PDF)
    out, cap, prev = [], 0, None
    for pn, p in enumerate(doc, 1):
        if pn <= 2:
            continue  # portada e índice
        for b in p.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                sp = [s for s in l['spans'] if s['text'].strip()]
                if not sp:
                    continue
                s = sp[0]
                t = ''.join(x['text'] for x in sp)
                size, col, bold = round(s['size']), s['color'], 'Bold' in s['font']
                if bold and col == 0xffffff:
                    kind = 'portadilla'
                elif bold and col == 0x0fdec4 and size >= 27:
                    kind = 'cap'
                elif bold and col == 0x0fdec4 and size == 18:
                    kind = 'sub'
                elif bold and col == 0x004733 and size == 13:
                    kind = 's13'
                elif bold and size == 11 and (col == 0x005b56 or s['font'].startswith('Cambria')):
                    kind = 'med'
                else:
                    prev = None
                    continue
                if prev is not None and out and out[-1][0] == kind and prev == (pn, kind, size):
                    out[-1][1] += t
                else:
                    if kind == 'cap':
                        cap += 1
                    out.append([kind, t, cap])
                prev = (pn, kind, size)
    res = []
    for kind, t, c in out:
        t = t.strip()
        if kind == 's13':
            letras = re.sub(r'[^A-Za-zÁÉÍÓÚÑáéíóúñ]', '', t)
            if c == 1:
                kind = 'med'
            elif letras.isupper():
                kind = 'sec_mayus'
            else:
                kind = 'sec'
        res.append((kind, n(t)))
    return res


def frase(t):
    """MAYÚSCULAS → minúsculas con la inicial en mayúscula."""
    t = t.lower()
    t = t[0].upper() + t[1:]
    return t.replace('por el estado', 'por el Estado')


def limpiar(lineas):
    rs = rotulos()
    portadillas = {k for kind, k in rs if kind == 'portadilla'}
    rs = [r for r in rs if r[0] != 'portadilla']
    ini = next(i for i, l in enumerate(lineas) if l.startswith('# **UN ACUERDO VERDE'))
    texto = '\n'.join(lineas[ini:])
    for antes, despues in ARREGLOS:
        assert texto.count(antes) == 1, antes
        texto = texto.replace(antes, despues)
    for fin, principio in CORTES:
        texto, k = re.subn(re.escape(fin) + r'\s*\n\s*' + re.escape(principio), fin + ' ' + principio, texto)
        assert k == 1, fin
    ps = [l.strip() for l in texto.split('\n') if l.strip()]

    out = [TITULO]
    ptr = 0
    medida = False        # hay una medida abierta
    sub_cap = False       # el capítulo tiene subcapítulo abierto
    sec_may = False       # hay un apartado en mayúsculas abierto
    for p in ps:
        p = re.sub(r'\*\* +([,.;:)])', r'**\1', p)
        es_rot = p.startswith('#') or re.fullmatch(r'\*\*[^*]+\*\*', p)
        h = re.sub(r'\s+', ' ', p.lstrip('#').replace('**', '')).strip()
        if es_rot and n(h) in portadillas and h == h.upper():  # portadilla (en el bruto, en mayúsculas)
            continue
        kind = None
        if es_rot:
            for j in range(ptr, min(ptr + 4, len(rs))):
                if rs[j][1] == n(h):
                    for x in rs[ptr:j]:
                        print('rótulo del PDF sin casar:', x, file=sys.stderr)
                    kind = rs[j][0]
                    ptr = j + 1
                    break
        if kind is None:
            if es_rot:
                print('rótulo del bruto sin casar:', p, file=sys.stderr)
                p = p.lstrip('#').strip()
            if medida:
                m = re.match(r'^(-|\d+\.)\s+(.*)$', p)
                out.append(f'  {m.group(1)} {m.group(2)}' if m else p)
            else:
                out += ['', p]
            continue
        medida = False
        if kind == 'cap':
            out += ['', '## ' + h]
            sub_cap = sec_may = False
        elif kind == 'sub':
            out += ['', '### ' + h]
            sub_cap, sec_may = True, False
        elif kind == 'sec_mayus':
            out += ['', ('#### ' if sub_cap else '### ') + frase(h)]
            sec_may = True
        elif kind == 'sec':
            if h == 'Protección a personas sin hogar':  # apartado propio de «Políticas sociales»
                out += ['', '### ' + h]
            else:
                out += ['', ('#### ' if sub_cap or sec_may else '### ') + h]
        else:  # med
            out += ['', f'- **{h}**']
            medida = True
    falta = [r for r in rs[ptr:]]
    assert not falta, falta
    return out
