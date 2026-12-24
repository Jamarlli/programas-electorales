"""Trocea los programas en Markdown en extractos literales.

Cada bloque de texto del programa acaba en exactamente un extracto (cobertura total).
- «medida»: una medida o compromiso numerado (o un punto de lista de primer nivel),
  con todo lo que cuelga de ella hasta la siguiente medida o título.
- «texto»: párrafos de exposición seguidos bajo un mismo título, agrupados hasta ~220 palabras.

Uso: python -I pipeline/segment.py <eleccion> <salida.json>
     python -I pipeline/segment.py <eleccion> --uno <id_partido> <salida.json>   (solo un programa, para revisarlo)

Lee <eleccion>/proceso/partidos.json (en ese orden) y <eleccion>/proceso/markdown/; entran los programas que ya
tienen Markdown. El troceo completo de una elección va en <eleccion>/proceso/extractos.json; si ya hay extractos
clasificados y cambia un programa, usa actualizar_extractos.py, que no mueve los ids.

Antes de trocear comprueba que el PDF de cada programa existe y es el del Markdown (sha256_pdf de su cabecera):
las páginas de los extractos salen de él. Si falta o es otro, para y dice cuál.

Si la búsqueda no encuentra la página de un extracto, o da una equivocada, se pone a mano en partidos.json:
"paginas_vistas": {"<comienzo literal del extracto>": <página del PDF>}, siempre después de mirarla en el PDF.

Cada programa marca sus medidas como puntos de lista de primer nivel («- » o «N. »). La única excepción son
PP, PSOE y Vox en las generales de 2026, que numeran sus medidas a su manera (PATRONES).
"""
import difflib, json, re, sys, pathlib, unicodedata
import pymupdf

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import Eleccion  # noqa: E402

# Cómo empieza una medida numerada en los programas que no las marcan como puntos de lista
PATRONES = {
    'generales-2026-11': {
        'PSOE': re.compile(r'^\*\*(\d+)\.'),
        'PP': re.compile(r'^\*\*(\d+)[ *]'),
        'VOX': re.compile(r'^(\d+)\.\s'),
    },
}
# En 2026 estos cuatro se trocearon primero y van delante en extractos.json
PRIMERO = {'generales-2026-11': ('PP', 'PSOE', 'VOX', 'FRENTEAMPLIO')}
MAX_TEXTO = 220


def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9]+', '', s)


def bloques(body):
    """Divide en bloques separados por línea en blanco; los subpuntos de lista se pegan a su punto."""
    out = []
    for raw in re.split(r'\n\s*\n', body):
        b = raw.strip('\n')
        if not b.strip():
            continue
        if re.match(r'^\s+[-*]\s', b) and out and not out[-1].startswith('#'):
            out[-1] += '\n' + b  # subpunto
        else:
            out.append(b)
    return out


def textos(pdf):
    return [p.get_text() for p in pymupdf.open(pdf)]


def arranque(texto):
    return norm(re.sub(r'[*_#>`]|^\s*[-\d.]+\s', ' ', texto))


def buscar_pagina(texto, pags, desde):
    """Página (1-based) donde aparece el arranque del extracto; busca a partir de la última encontrada."""
    n = arranque(texto)
    # Primero, el arranque tal cual. Si no aparece, se reintenta saltando de 1 a 3 caracteres:
    # en los escaneos con letra capitular, la capa de texto separa la letra grande del resto
    # («E1 Gobierno…»). Solo se llega aquí cuando el arranque entero no está en ninguna página.
    for salto in (0, 1, 2, 3):
        for largo in (60, 35, 20):
            clave = n[salto:salto + largo]
            if len(clave) < 12:
                continue
            for i in list(range(desde, len(pags))) + list(range(0, desde)):
                if clave in pags[i]:
                    return i + 1
    return None


# Otras formas de leer la capa de texto, para cuando el arranque no aparece tal cual. Cada una se aplica a la página
# y, si hace falta, también al extracto.
def _sin_tabla(t):
    """Hay fuentes sin tabla de caracteres: el PDF da el número de cada letra en la fuente, 29 menos que su código
    («&RQ HO ILQ» es «Con el fin»)."""
    return ''.join(chr(ord(c) + 29) if 3 <= ord(c) <= 97 and c not in ' \n\t\r' else c for c in t)


def _sin_ligaduras(n):
    """Hay PDF que pierden las ligaduras: «scal» por «fiscal»."""
    return re.sub('ff?[il]|ff', '', n)


VARIANTES = ((norm, lambda n: n), (lambda t: norm(_sin_tabla(t)), lambda n: n),
             (lambda t: _sin_ligaduras(norm(t)), _sin_ligaduras))


def _trozo_inicial(n, pag):
    """Cuánto mide el trozo más largo de la página que empieza en una de las nueve primeras letras de n."""
    mejor = 0
    for salto in range(9):
        while salto + mejor < len(n) and n[salto:salto + mejor + 1] in pag:
            mejor += 1
    return mejor


def pagina_reserva(texto, crudas, a, b):
    """Página de un extracto que buscar_pagina() no ha encontrado, o None si no es segura.

    Solo mira entre la página del extracto anterior (a) y la del siguiente (b), y solo vale si hay una única candidata:
    - el arranque (o el texto entero, si es más corto) está en una sola página, con alguna de las VARIANTES;
    - si a y b son la misma página, basta con que un trozo largo del comienzo esté en ella;
    - si no lo son, ese trozo tiene que empezar casi con el extracto. Un trozo de más adelante no sirve: el extracto
      puede empezar en la portada del capítulo y seguir dos páginas después."""
    if a > b:
        return None
    n = arranque(texto)
    zona = range(a, b + 1)
    for de_pagina, de_texto in VARIANTES:
        nn, pags = de_texto(n), {i: de_pagina(crudas[i - 1]) for i in zona}
        largos = [x for x in (60, 35, 20) if x <= len(nn)] or ([len(nn)] if len(nn) >= (4 if a == b else 8) else [])
        for largo in largos:
            hay = [i for i in zona if nn[:largo] in pags[i]]
            if len(hay) > 1:
                return None
            if hay:
                return hay[0]
        if a == b:
            if difflib.SequenceMatcher(None, nn[:200], pags[a], autojunk=False).find_longest_match().size >= 25:
                return a
            continue
        trozos = {i: _trozo_inicial(nn, pags[i]) for i in zona}
        i = max(zona, key=trozos.get)
        if trozos[i] >= 25 and all(trozos[j] < 15 for j in zona if j != i):
            return i
    return None


def patron_de(eleccion, clave):
    return PATRONES.get(eleccion, {}).get(clave)


def segmentar(md_path, pdf_path, clave, pid, patron=None, vistas=None):
    txt = md_path.read_text(encoding='utf-8')
    body = txt.split('---', 2)[2]
    crudas = textos(pdf_path)
    pags = [norm(t) for t in crudas]
    ruta = {}
    frags, actual = [], None

    def cerrar():
        nonlocal actual
        if actual:
            frags.append(actual)
            actual = None

    for b in bloques(body):
        h = re.match(r'^(#{1,6})\s+(.*)$', b)
        if h and '\n' not in b:
            cerrar()
            nivel = len(h.group(1))
            ruta = {k: v for k, v in ruta.items() if k < nivel}
            ruta[nivel] = h.group(2).strip()
            continue
        es_medida = False
        numero = None
        if patron is not None:
            m = patron.match(b)
            if m:
                es_medida, numero = True, m.group(1)
        else:  # cada punto de lista de primer nivel es una medida
            if re.match(r'^(-|\d+\.)\s', b):
                es_medida = True
        if es_medida:
            cerrar()
            actual = {'tipo': 'medida', 'numero': numero, 'ruta': [ruta[k] for k in sorted(ruta) if k > 1],
                      'bloques': [b]}
            continue
        if actual and actual['tipo'] == 'medida' and (re.match(r'^\s*[-*]\s', b) or patron is not None and clave in ('VOX', 'PP') and not b.startswith('_')):
            # subpuntos de una medida de Vox, o continuación de una medida del PP
            actual['bloques'].append(b)
            continue
        if actual and actual['tipo'] == 'texto':
            palabras = sum(len(x.split()) for x in actual['bloques'])
            if palabras + len(b.split()) <= MAX_TEXTO:
                actual['bloques'].append(b)
                continue
        cerrar()
        actual = {'tipo': 'texto', 'numero': None, 'ruta': [ruta[k] for k in sorted(ruta) if k > 1], 'bloques': [b]}
    cerrar()

    vistas, usadas = vistas or {}, set()
    out, desde = [], 0
    for i, f in enumerate(frags, 1):
        texto = '\n\n'.join(f['bloques'])
        # las páginas miradas a mano (paginas_vistas, en partidos.json) mandan sobre la búsqueda
        vista = next((x for x in vistas if texto.startswith(x)), None)
        usadas.add(vista)
        pag = vistas[vista] if vista else buscar_pagina(texto, pags, desde)
        if pag is None and len(pags) == 1:
            # Documento de una sola página (un folleto o un anuncio de prensa): no hay otra posible,
            # aunque el OCR haya roto el arranque del extracto.
            pag = 1
        if pag:
            desde = pag - 1
        out.append({
            'id': f'{pid}-{i:04d}',
            'partido': pid,
            'orden': i,
            'tipo': f['tipo'],
            'numero': f['numero'],
            'ruta': f['ruta'],
            'pagina': pag,
            'palabras': len(re.sub(r'[*_#]', ' ', texto).split()),
            'texto': texto,
        })
    # Segunda vuelta, solo para los que se han quedado sin página: con las de sus vecinos ya encontradas.
    # No mueve ninguna de las anteriores.
    conocidas = [f['pagina'] for f in out]
    for i, f in enumerate(out):
        if f['pagina'] is None:
            a = next((p for p in reversed(conocidas[:i]) if p), 1)
            b = next((p for p in conocidas[i + 1:] if p), len(pags))
            f['pagina'] = pagina_reserva(f['texto'], crudas, a, b)
    if set(vistas) - usadas:
        sys.exit(f'{pid}: hay paginas_vistas que no son el comienzo de ningún extracto: {sorted(set(vistas) - usadas)}')
    return out


def segmentar_partido(E, p):
    return segmentar(E.markdown(p['clave']), E.pdf_comprobado(p), p['clave'], p['id'], patron_de(E.id, p['clave']),
                     p.get('paginas_vistas'))


def main(E, salida, solo=None):
    todos = []
    primero = PRIMERO.get(E.id, ())
    partidos = sorted(E.partidos(), key=lambda p: primero.index(p['clave']) if p['clave'] in primero else len(primero))
    programas = [p for p in partidos if E.markdown(p['clave']).exists()]
    if solo:
        programas = [p for p in programas if p['id'] == solo]
        if not programas:
            sys.exit(f'{solo}: no está en partidos.json o aún no tiene Markdown')
    # antes de trocear nada: cada PDF existe y es el del que salió su Markdown (las páginas salen de él)
    problemas = [e for e in map(E.problema_pdf, programas) if e]
    if problemas:
        sys.exit('No troceo: hay PDF que faltan o no son los del Markdown.\n' + '\n'.join(problemas))
    for p in programas:
        clave, md = p['clave'], E.markdown(p['clave'])
        frs = segmentar_partido(E, p)
        # cobertura: todas las palabras del cuerpo están en algún extracto
        body = md.read_text(encoding='utf-8').split('---', 2)[2]
        cuerpo = [b for b in bloques(body) if not re.match(r'^#{1,6}\s[^\n]*$', b)]
        n_cuerpo = sum(len(re.sub(r'[*_#]', ' ', b).split()) for b in cuerpo)
        n_frag = sum(f['palabras'] for f in frs)
        sin_pag = sum(1 for f in frs if not f['pagina'])
        med = sum(1 for f in frs if f['tipo'] == 'medida')
        largos = sorted((f['palabras'], f['id']) for f in frs)[-3:]
        print(f"{clave}: {len(frs)} extractos ({med} medidas), {n_frag}/{n_cuerpo} palabras, sin página: {sin_pag}, más largos: {largos}")
        todos += frs
    salida.write_text(json.dumps(todos, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) == 2 and not a[1].startswith('-'):
        main(Eleccion(a[0]), pathlib.Path(a[1]))
    elif len(a) == 4 and a[1] == '--uno':
        main(Eleccion(a[0]), pathlib.Path(a[3]), solo=a[2])
    else:
        sys.exit(__doc__)
