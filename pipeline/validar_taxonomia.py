"""Comprueba la forma de taxonomia.json de una elección y las reglas del método que se pueden mirar con un script.

Uso: python -I validar_taxonomia.py <fichero> [opciones]

Niveles (por defecto, el completo: taxonomía anclada y lista para clasificar y publicar):
  --forma                 solo la forma (compatible con la taxonomía de 2026, sin campos nuevos)
  --fase diseno           taxonomía en diseño: aún sin canon ni confianza (salida de Diseñador y Conciliador)
  --solo-ejes             <fichero> es una propuesta de ejes {"ejes": [...], "sin_contraste": [...]};
                          pide --taxonomia para conocer los subtemas

Datos con que contrastar (todos opcionales; lo que no se da no se comprueba):
  --taxonomia T           la taxonomía de la elección (con --solo-ejes)
  --extractos E           extractos (JSON o JSON Lines con id, partido y texto): ids de apoyo, umbrales y citas
  --asuntos A             asuntos anonimizados (lista, o {"asuntos": [...]}, con clave, n y pct): que estén
                          todos, cada uno en un solo subtema, y los umbrales
  --canon C               canon.json: que todo canon exista
  --lexico L              lexico.json {"prohibidas": [...], "en_disputa": [[...], ...]}: se suma al léxico de serie
  --partidos P            partidos.json o programas.json: ningún nombre ni sigla de partido en lo que se muestra
  --filtros F             ejes/filtros.json: cada eje con su entrada, regex válida que encuentra sus citas de apoyo
  --clasif K              clasificación (lista de {id, subtema}): tamaños de los subtemas (avisos)
  --antes V               versión anterior: la estructura no puede cambiar (paso de anclaje)
  --otras T1 T2 ...       taxonomías de otras elecciones: ids de subtema reutilizados y ids de eje repetidos
  --reglas R              reglas.json: sustituye los umbrales de serie

Sale con código 0 e imprime OK (más los avisos) si todo cuadra; si no, con código 1 y la lista de errores.
Solo biblioteca estándar.
"""
import glob, json, re, sys
from collections import Counter, defaultdict

REGLAS = {
    'subtema_min_programas': 2,        # nace si lo tratan ≥2 programas…
    'subtema_min_por_programa': 3,     # …con ≥3 extractos cada uno
    'subtema_solo_min_extractos': 8,   # o un programa con ≥8 extractos…
    'subtema_solo_min_pct': 2.0,       # …y ≥2 % de los suyos
    'bloques_min': 5, 'bloques_max': 20,
    'subtemas_por_bloque_min': 2, 'subtemas_por_bloque_max': 12,
    'subtemas_total_aviso_min': 20, 'subtemas_total_aviso_max': 130,
    'subtema_max_pct': 6.0,            # aviso con --clasif
    'subtema_min_extractos': 3,        # aviso con --clasif
    'nombre_max': 70, 'incluye_max': 400, 'pregunta_max': 90, 'posicion_max': 70,
    'posiciones_min': 2, 'posiciones_max': 4,
    'cita_min_palabras': 5, 'cita_max_palabras': 40,
    'canon_otros_max': 2,
}

# Léxico de serie; lexico.json lo amplía. Se busca por palabra entera, sin distinguir mayúsculas.
PROHIBIDAS = ['ultra', 'ultras', 'ultraderecha', 'ultraizquierda', 'extrema derecha', 'extrema izquierda',
              'radical', 'radicales', 'sanchismo', 'sanchista', 'chiringuito', 'chiringuitos', 'paguita',
              'paguitas', 'ley mordaza', 'adoctrinamiento', 'facha', 'fachas', 'golpista', 'golpistas',
              'filoetarra', 'filoetarras', 'casta', 'régimen del 78', 'trifachito', 'felipismo', 'aznarismo']
# Arranques y fórmulas de pregunta que presuponen la respuesta (error)
PRESUPONE = [r'^¿\s*c[oó]mo\s+(acabar|frenar|detener|combatir|evitar|parar)\b', r'\bde una vez\b', r'\bpor fin\b',
             r'\bde verdad\b', r'\bya\s+de\b']
# Adjetivos que suelen valorar (aviso, no error: a veces son parte de un nombre legal)
VALORATIVOS = ['abusiv', 'injust', 'necesari', 'histór', 'escandal', 'intolerab', 'irresponsab', 'desastros',
               'excesiv', 'ideológic', 'sectari', 'insolidari', 'populist', 'demagóg']
POSICIONES_VETADAS = {'otra', 'otras', 'otro', 'otros', 'ninguna', 'ninguno', 'ns-nc', 'no-se-pronuncia', 'nsnc'}

RE_ID = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
RE_CANON = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*\.[a-z0-9]+(-[a-z0-9]+)*$')
RE_ELECCION = re.compile(r'^(generales|europeas|referendum)-\d{4}-\d{2}$')
RE_INFINITIVO = re.compile(r'^(\w+?)(ar|er|ir|ír)(lo|la|los|las|le|les|se|nos)?$', re.I)

errores, avisos = [], []


def err(m): errores.append(m)
def aviso(m): avisos.append(m)


def leer(ruta):
    with open(ruta, encoding='utf-8') as f:
        txt = f.read()
    try:
        return json.loads(txt)
    except json.JSONDecodeError:
        try:
            return [json.loads(l) for l in txt.splitlines() if l.strip()]
        except json.JSONDecodeError as e:
            sys.exit(f'{ruta}: JSON inválido: {e}')


def plano(s):
    s = re.sub(r'[*_]', '', s)
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('«', '"').replace('»', '"')
    return re.sub(r'\s+', ' ', s).strip()


def args(argv):
    o = {'nivel': 'completo', 'otras': []}
    i = 1
    pos = []
    while i < len(argv):
        a = argv[i]
        if a == '--forma': o['nivel'] = 'forma'
        elif a == '--solo-ejes': o['solo_ejes'] = True
        elif a == '--fase':
            i += 1
            if i >= len(argv) or argv[i] not in ('diseno', 'completo'): sys.exit('--fase diseno|completo')
            o['nivel'] = argv[i]
        elif a == '--otras':
            i += 1
            while i < len(argv) and not argv[i].startswith('--'):
                o['otras'] += glob.glob(argv[i]) or [argv[i]]
                i += 1
            continue
        elif a in ('--taxonomia', '--extractos', '--asuntos', '--canon', '--lexico', '--partidos', '--filtros',
                   '--clasif', '--antes', '--reglas'):
            i += 1
            if i >= len(argv): sys.exit(f'falta el valor de {a}')
            o[a[2:]] = argv[i]
        elif a in ('-h', '--help'): sys.exit(__doc__)
        elif a.startswith('--'): sys.exit(f'opción desconocida {a}\n\n{__doc__}')
        else: pos.append(a)
        i += 1
    if len(pos) != 1: sys.exit(__doc__)
    o['fichero'] = pos[0]
    return o


# ---------- léxico ----------

def compilar_lexico(o):
    prohibidas = list(PROHIBIDAS)
    disputa = []
    if 'lexico' in o:
        lx = leer(o['lexico'])
        prohibidas += lx.get('prohibidas', [])
        for g in lx.get('en_disputa', []):
            disputa.append(g['terminos'] if isinstance(g, dict) else g)
    pal = lambda t: re.compile(r'(?<!\w)' + re.escape(t) + r'(?!\w)', re.I)
    partidos = []
    if 'partidos' in o:
        ps = leer(o['partidos'])
        if isinstance(ps, dict): ps = ps.get('partidos') or ps.get('programas') or []
        vistos = set()
        for p in ps:
            for k in ('siglas', 'corto', 'nombre'):
                v = (p.get(k) or '').strip() if isinstance(p.get(k), str) else ''
                if len(v) < 2 or v in vistos: continue
                vistos.add(v)
                # siglas y nombres cortos en mayúsculas: distinguen mayúsculas («PP», no «pp» de «ppm»)
                flags = 0 if (v.isupper() or len(v) <= 4) else re.I
                partidos.append((v, re.compile(r'(?<!\w)' + re.escape(v) + r'(?!\w)', flags)))
    return [(t, pal(t)) for t in prohibidas], [[(t, pal(t)) for t in g] for g in disputa], partidos


def mirar_texto(donde, s, lex, disputa_ctx=None):
    """Léxico prohibido y nombres de partido en un texto que se muestra."""
    prohib, disputa, partidos = lex
    for t, r in prohib:
        if r.search(s): err(f'{donde}: léxico prohibido «{t}» en «{s}»')
    for t, r in partidos:
        if r.search(s): err(f'{donde}: nombra a un partido («{t}») en «{s}»')
    for g in disputa:
        usados = [t for t, r in g if r.search(s)]
        if usados:
            ctx = s + ' ' + (disputa_ctx or '')
            otros = [t for t, r in g if r.search(ctx) and t not in usados]
            if len(usados) < 2 and not otros:
                err(f'{donde}: término en disputa «{usados[0]}» sin su pareja ({", ".join(t for t, _ in g if t not in usados)})')


# ---------- forma ----------

def es_txt(v, maxi=None):
    return isinstance(v, str) and v.strip() != '' and (maxi is None or len(v) <= maxi)


def forma_bloques(tax, R, nivel):
    ids = Counter()
    subt = {}
    bloques = tax.get('bloques')
    if not isinstance(bloques, list) or not bloques:
        err('bloques: falta o está vacío'); return subt
    for bi, b in enumerate(bloques):
        if not isinstance(b, dict): err(f'bloques[{bi}]: no es un objeto'); continue
        bid = b.get('id')
        if not isinstance(bid, str) or not RE_ID.match(bid): err(f'bloques[{bi}]: id inválido {bid!r}')
        else: ids[bid] += 1
        if not es_txt(b.get('nombre'), R['nombre_max']): err(f'{bid}: nombre vacío o de más de {R["nombre_max"]} caracteres')
        ss = b.get('subtemas')
        if not isinstance(ss, list) or not ss: err(f'{bid}: sin subtemas'); continue
        for si, s in enumerate(ss):
            if not isinstance(s, dict): err(f'{bid}.subtemas[{si}]: no es un objeto'); continue
            sid = s.get('id')
            if not isinstance(sid, str) or not RE_ID.match(sid):
                err(f'{bid}.subtemas[{si}]: id inválido {sid!r}'); continue
            ids[sid] += 1
            if not es_txt(s.get('nombre'), R['nombre_max']): err(f'{sid}: nombre vacío o de más de {R["nombre_max"]} caracteres')
            if not es_txt(s.get('incluye'), R['incluye_max']): err(f'{sid}: incluye vacío o de más de {R["incluye_max"]} caracteres')
            if 'general' in s and not isinstance(s['general'], bool): err(f'{sid}: general debe ser true o false')
            subt[sid] = dict(s, bloque=bid)
    for i, n in ids.items():
        if n > 1: err(f'id repetido {n} veces en la elección: {i}')
    return subt


def forma_eje(e, subt, R, donde, extra_pos=()):
    eid = e.get('id')
    if not isinstance(eid, str) or not RE_ID.match(eid) or not eid.startswith('eje-'):
        err(f'{donde}: id de eje inválido {eid!r} (eje-<objeto>)')
        eid = str(eid)
    if e.get('subtema') not in subt: err(f'{eid}: subtema desconocido {e.get("subtema")!r}')
    p = e.get('pregunta')
    if not es_txt(p): err(f'{eid}: sin pregunta')
    else:
        if not (p.startswith('¿') and p.endswith('?')): err(f'{eid}: la pregunta debe empezar por «¿» y acabar en «?»')
    ps = e.get('posiciones')
    if not isinstance(ps, list) or len(ps) < 2: err(f'{eid}: necesita al menos 2 posiciones'); return eid, []
    pids = []
    for k, q in enumerate(ps):
        qid = q.get('id') if isinstance(q, dict) else None
        if not isinstance(qid, str) or not RE_ID.match(qid): err(f'{eid}.posiciones[{k}]: id inválido {qid!r}'); continue
        pids.append(qid)
        if not es_txt(q.get('nombre')): err(f'{eid}/{qid}: posición sin nombre')
        if qid in POSICIONES_VETADAS or (isinstance(q.get('nombre'), str) and q['nombre'].strip().lower() in POSICIONES_VETADAS):
            err(f'{eid}/{qid}: no se admiten posiciones del tipo «otra» o «ninguna»')
        for c in q:
            if c not in ('id', 'nombre', 'apoyos', *extra_pos): aviso(f'{eid}/{qid}: campo desconocido {c!r}')
    for qid, n in Counter(pids).items():
        if n > 1: err(f'{eid}: posición repetida {qid}')
    return eid, pids


# ---------- reglas del método ----------

def reglas_subtemas(tax, subt, R, o, lex, ext, nivel):
    bloques = tax['bloques']
    nb = len(bloques)
    if not R['bloques_min'] <= nb <= R['bloques_max']:
        err(f'{nb} bloques: tienen que ser entre {R["bloques_min"]} y {R["bloques_max"]}')
    if not RE_ELECCION.match(str(tax.get('eleccion', ''))): err(f'eleccion inválida o ausente: {tax.get("eleccion")!r}')
    if not isinstance(tax.get('version'), int): err('version: falta o no es un entero')
    pres = next((b for b in bloques if b.get('id') == 'presentacion'), None)
    if pres is None or not any(s.get('id') == 'pres-diagnostico' for s in pres.get('subtemas', [])):
        err('falta el bloque presentacion con el subtema pres-diagnostico')
    for b in bloques:
        ss = b.get('subtemas', [])
        if b.get('id') != 'presentacion' and not R['subtemas_por_bloque_min'] <= len(ss) <= R['subtemas_por_bloque_max']:
            err(f'{b.get("id")}: {len(ss)} subtemas; tienen que ser entre {R["subtemas_por_bloque_min"]} y {R["subtemas_por_bloque_max"]}')
        gen = [s.get('id') for s in ss if s.get('general') is True]
        if b.get('id') == 'presentacion':
            if gen and gen != ['pres-diagnostico']: err('presentacion: el general debe ser pres-diagnostico')
        elif len(gen) != 1:
            err(f'{b.get("id")}: debe tener exactamente un subtema general (tiene {len(gen)})')
        mirar_texto(f'{b.get("id")}.nombre', b.get('nombre', ''), lex)
    nt = len(subt)
    if not R['subtemas_total_aviso_min'] <= nt <= R['subtemas_total_aviso_max']:
        aviso(f'{nt} subtemas: fuera del intervalo habitual ({R["subtemas_total_aviso_min"]}–{R["subtemas_total_aviso_max"]})')

    for sid, s in subt.items():
        mirar_texto(f'{sid}.nombre', s.get('nombre', ''), lex, disputa_ctx=s.get('incluye', ''))
        mirar_texto(f'{sid}.incluye', s.get('incluye', ''), (lex[0], [], lex[2]))
        exento = s.get('general') is True or sid == 'pres-diagnostico' or s['bloque'] == 'presentacion'
        # canon
        if nivel == 'completo':
            if not isinstance(s.get('canon'), str) or not RE_CANON.match(s['canon']):
                err(f'{sid}: canon ausente o inválido {s.get("canon")!r} (bloque.tema)')
            if s.get('confianza') not in ('alta', 'baja'): err(f'{sid}: confianza debe ser alta o baja')
        co = s.get('canon_otros', [])
        if not isinstance(co, list) or len(co) > R['canon_otros_max'] or any(not isinstance(c, str) or not RE_CANON.match(c) for c in co):
            err(f'{sid}: canon_otros debe ser una lista de hasta {R["canon_otros_max"]} ids del canon')
        elif s.get('canon') in co: err(f'{sid}: canon_otros repite el canon')
        # apoyos
        ap = s.get('apoyos')
        if ap is not None and (not isinstance(ap, list) or any(not isinstance(x, str) for x in ap)):
            err(f'{sid}: apoyos debe ser una lista de ids de extracto'); ap = None
        if nivel == 'completo' and not exento and not ap:
            err(f'{sid}: sin apoyos (todo subtema que no es general necesita extractos que lo sostengan)')
        if ap and ext is not None:
            desconocidos = [x for x in ap if x not in ext['por_id']]
            if desconocidos: err(f'{sid}: apoyos que no existen: {desconocidos[:5]}')
            if len(set(ap)) != len(ap): aviso(f'{sid}: apoyos repetidos')
            if not exento:
                umbral(sid, Counter(ext['por_id'][x]['partido'] for x in set(ap) if x in ext['por_id']),
                       ext['total_partido'], R, 'apoyos')


def umbral(sid, por_prog, total_prog, R, que):
    """por_prog: {programa: n}; total_prog: {programa: total de extractos}"""
    varios = sum(1 for n in por_prog.values() if n >= R['subtema_min_por_programa'])
    solo = [p for p, n in por_prog.items()
            if n >= R['subtema_solo_min_extractos'] and total_prog.get(p) and 100 * n / total_prog[p] >= R['subtema_solo_min_pct']]
    if varios < R['subtema_min_programas'] and not solo:
        detalle = ', '.join(f'{p}: {n}' for p, n in por_prog.most_common(4)) or 'ninguno'
        err(f'{sid}: no llega al umbral por {que} ({detalle}); hacen falta ≥{R["subtema_min_programas"]} programas con '
            f'≥{R["subtema_min_por_programa"]} o uno con ≥{R["subtema_solo_min_extractos"]} y ≥{R["subtema_solo_min_pct"]:g} %; '
            f'si no, va al general del bloque')


def reglas_asuntos(subt, R, ruta):
    a = leer(ruta)
    lista = a.get('asuntos', []) if isinstance(a, dict) else a
    info = {x['clave']: x for x in lista if isinstance(x, dict) and 'clave' in x}
    usado = defaultdict(list)
    for sid, s in subt.items():
        for k in s.get('asuntos', []) or []:
            usado[k].append(sid)
    for k, ss in usado.items():
        if k not in info: err(f'asunto desconocido {k} (en {", ".join(ss)})')
        if len(ss) > 1: err(f'asunto {k} en varios subtemas: {", ".join(ss)}')
    faltan = [k for k in info if k not in usado]
    if faltan: err(f'{len(faltan)} asuntos sin subtema: {faltan[:10]}')
    totales = {}
    for x in info.values():
        prog = x['clave'].split(':')[0]
        if 'pct' in x and x.get('pct'):
            totales[prog] = round(100 * x.get('n', 0) / x['pct']) if x['pct'] else 0
    for sid, s in subt.items():
        if s.get('general') is True or s['bloque'] == 'presentacion': continue
        ks = [k for k in s.get('asuntos', []) or [] if k in info]
        if not ks: err(f'{sid}: no recoge ningún asunto'); continue
        por = Counter()
        for k in ks: por[k.split(':')[0]] += info[k].get('n', 0)
        umbral(sid, por, totales, R, 'asuntos')


def comprobar_cita(donde, eid_ext, cita, ext, R):
    if not es_txt(cita): err(f'{donde}: cita vacía'); return None
    nw = len(cita.split())
    if not R['cita_min_palabras'] <= nw <= R['cita_max_palabras']:
        err(f'{donde}: cita de {nw} palabras (entre {R["cita_min_palabras"]} y {R["cita_max_palabras"]})')
    if ext is None: return None
    e = ext['por_id'].get(eid_ext)
    if e is None: err(f'{donde}: extracto desconocido {eid_ext!r}'); return None
    if plano(cita) not in plano(e.get('texto', '')) and plano(cita) not in plano(e.get('texto_es') or ''):
        err(f'{donde}: la cita no es literal en {eid_ext}: «{cita[:80]}»')
    return e


def reglas_ejes(ejes, subt, R, lex, ext, extra_pos, exige_apoyos):
    vistos = Counter()
    for k, e in enumerate(ejes):
        if not isinstance(e, dict): err(f'ejes[{k}]: no es un objeto'); continue
        eid, pids = forma_eje(e, subt, R, f'ejes[{k}]', extra_pos)
        vistos[eid] += 1
        p = e.get('pregunta') or ''
        if len(p) > R['pregunta_max']: err(f'{eid}: pregunta de más de {R["pregunta_max"]} caracteres')
        if any(re.search(r, p, re.I) for r in PRESUPONE):
            err(f'{eid}: la pregunta presupone la respuesta («{p}»)')
        for v in VALORATIVOS:
            if re.search(r'\b' + v, p, re.I): aviso(f'{eid}: posible adjetivo valorativo en la pregunta («{p}»)')
        mirar_texto(f'{eid}.pregunta', p, lex)
        ps = e.get('posiciones') or []
        if not R['posiciones_min'] <= len(ps) <= R['posiciones_max']:
            err(f'{eid}: {len(ps)} posiciones; tienen que ser entre {R["posiciones_min"]} y {R["posiciones_max"]}')
        partidos_por_pos = {}
        formas = set()
        for q in ps:
            if not isinstance(q, dict): continue
            qid, nom = q.get('id'), q.get('nombre') or ''
            if len(nom) > R['posicion_max']: err(f'{eid}/{qid}: nombre de posición de más de {R["posicion_max"]} caracteres')
            mirar_texto(f'{eid}/{qid}', nom, lex)
            primera = re.split(r'[\s,]+', nom.strip())[0] if nom.strip() else ''
            formas.add(bool(RE_INFINITIVO.match(primera)))
            ap = q.get('apoyos')
            if ap is None:
                if exige_apoyos: err(f'{eid}/{qid}: sin apoyos (cada posición necesita al menos una cita)')
                continue
            if not isinstance(ap, list) or not ap:
                err(f'{eid}/{qid}: apoyos vacío'); continue
            ps_ = set()
            for j, a in enumerate(ap):
                if not isinstance(a, dict): err(f'{eid}/{qid}.apoyos[{j}]: no es un objeto'); continue
                ex = comprobar_cita(f'{eid}/{qid}.apoyos[{j}]', a.get('id'), a.get('cita'), ext, R)
                if ex is not None: ps_.add(ex.get('partido'))
                elif ext is None and isinstance(a.get('id'), str): ps_.add(a['id'].rsplit('-', 1)[0])
            partidos_por_pos[qid] = ps_
        if len(formas) > 1:
            aviso(f'{eid}: las posiciones no tienen la misma forma gramatical (unas empiezan en infinitivo y otras no)')
        if partidos_por_pos:
            todos = set().union(*partidos_por_pos.values())
            con = [q for q, s in partidos_por_pos.items() if s]
            if len(todos) < 2 or len(con) < 2:
                err(f'{eid}: hace falta contraste: citas de al menos 2 partidos distintos en al menos 2 posiciones')
            else:
                # dos posiciones distintas sostenidas por dos partidos distintos
                ok = any(pa != pb for i, a in enumerate(con) for b in con[i + 1:]
                         for pa in partidos_por_pos[a] for pb in partidos_por_pos[b])
                if not ok: err(f'{eid}: las posiciones solo tienen citas de un mismo partido')
        m = e.get('mismo_asunto', [])
        if not isinstance(m, list) or any(not isinstance(x, str) or '/' not in x for x in m):
            err(f'{eid}: mismo_asunto debe ser una lista de «<eleccion>/<eje>»')
    for i, n in vistos.items():
        if n > 1: err(f'eje repetido: {i}')


def reglas_filtros(ejes, subt, ruta, ext):
    f = leer(ruta)
    if not isinstance(f, dict): err('filtros: debe ser un objeto {eje: {subtemas, patron}}'); return
    ids = {e.get('id') for e in ejes if isinstance(e, dict)}
    for i in ids - set(f): err(f'filtros: falta {i}')
    for i in set(f) - ids: err(f'filtros: {i} no es un eje de la taxonomía')
    for e in ejes:
        if not isinstance(e, dict) or e.get('id') not in f: continue
        eid, c = e['id'], f[e['id']]
        ss = c.get('subtemas')
        if not isinstance(ss, list) or not ss: err(f'filtros/{eid}: sin subtemas')
        else:
            for s in ss:
                if s not in subt: err(f'filtros/{eid}: subtema desconocido {s!r}')
        try:
            r = re.compile(c.get('patron') or '')
        except re.error as x:
            err(f'filtros/{eid}: regex inválida: {x}'); continue
        if not c.get('patron'): err(f'filtros/{eid}: patron vacío'); continue
        if ext is None: continue
        for q in e.get('posiciones', []):
            for a in q.get('apoyos', []) or []:
                ex = ext['por_id'].get(a.get('id'))
                if ex and not r.search(ex.get('texto', '')):
                    err(f'filtros/{eid}: el patrón no encuentra la cita de apoyo {a.get("id")} ({q.get("id")}); amplía los términos')


def reglas_canon(subt, ruta):
    c = leer(ruta)
    ids = set()
    for b in c.get('bloques', []):
        for t in b.get('temas', []):
            if t.get('retirado'): continue
            ids.add(t['id'])
    for sid, s in subt.items():
        for k in [s.get('canon')] + list(s.get('canon_otros', []) or []):
            if k and k not in ids: err(f'{sid}: canon desconocido o retirado {k!r}')


def reglas_antes(tax, ruta):
    v = leer(ruta)
    def estr(t):
        return [(b.get('id'), b.get('nombre'), [(s.get('id'), s.get('nombre'), s.get('incluye'), bool(s.get('general')))
                                                 for s in b.get('subtemas', [])]) for b in t.get('bloques', [])]
    a, b = estr(v), estr(tax)
    if a != b:
        for x, y in zip(a, b):
            if x != y: err(f'la estructura ha cambiado respecto a {ruta} (bloque {x[0]} → {y[0]}): el anclaje no puede tocarla'); break
        else: err(f'la estructura ha cambiado respecto a {ruta} (número de bloques)')


def reglas_otras(tax, subt, ejes, rutas, fichero):
    mia = tax.get('eleccion')
    sub_otras = defaultdict(dict)   # id -> {eleccion: canon}
    ejes_otras = defaultdict(set)   # id -> {eleccion}
    for r in rutas:
        try:
            if __import__('os').path.samefile(r, fichero): continue
        except OSError:
            pass
        t = leer(r)
        el = t.get('eleccion') or r
        if el == mia: continue
        for b in t.get('bloques', []):
            for s in b.get('subtemas', []):
                sub_otras[s['id']][el] = s.get('canon')
        for e in t.get('ejes', []):
            ejes_otras[e['id']].add(el)
    for sid, s in subt.items():
        if sid in ('pres-diagnostico',) or s['bloque'] == 'presentacion': continue
        if sid in sub_otras:
            iq = s.get('igual_que')
            if not iq:
                err(f'{sid}: el id ya existe en {", ".join(sorted(sub_otras[sid]))}; declara igual_que (mismo canon) o usa otro id')
            elif iq not in sub_otras[sid]:
                err(f'{sid}: igual_que {iq!r}, pero allí no existe ese id')
            elif sub_otras[sid][iq] and s.get('canon') and sub_otras[sid][iq] != s.get('canon'):
                err(f'{sid}: mismo id que en {iq} con canon distinto ({sub_otras[sid][iq]} ≠ {s.get("canon")}); usa otro id')
        elif s.get('igual_que'):
            err(f'{sid}: igual_que {s["igual_que"]!r}, pero ese id no aparece en las otras taxonomías')
    for e in ejes:
        eid = e.get('id') if isinstance(e, dict) else None
        if eid in ejes_otras:
            err(f'{eid}: ese id de eje ya existe en {", ".join(sorted(ejes_otras[eid]))}; usa {eid}-<año>')
        for m in (e.get('mismo_asunto') or []) if isinstance(e, dict) else []:
            el, _, otro = m.partition('/')
            if el not in {x for v in ejes_otras.values() for x in v} or el not in ejes_otras.get(otro, set()):
                err(f'{eid}: mismo_asunto {m!r} no existe en las otras taxonomías')


def reglas_clasif(subt, ruta, R):
    k = leer(ruta)
    n = Counter(c.get('subtema') for c in k if isinstance(c, dict))
    total = sum(n.values()) or 1
    for s in n:
        if s not in subt: err(f'clasificación: subtema desconocido {s!r}')
    for sid, s in subt.items():
        c = n.get(sid, 0)
        if 100 * c / total > R['subtema_max_pct'] and sid != 'pres-diagnostico':
            aviso(f'{sid}: {c} extractos ({100 * c / total:.1f} %), más del {R["subtema_max_pct"]:g} %: conviene partirlo')
        if c < R['subtema_min_extractos'] and not s.get('general'):
            aviso(f'{sid}: {c} extractos clasificados; conviene fusionarlo')


def cargar_extractos(ruta):
    xs = leer(ruta)
    if isinstance(xs, dict): xs = xs.get('extractos', [])
    por_id = {}
    for x in xs:
        if isinstance(x, dict) and 'id' in x:
            if 'partido' not in x: x = dict(x, partido=x['id'].rsplit('-', 1)[0])
            por_id[x['id']] = x
    return {'por_id': por_id, 'total_partido': Counter(x['partido'] for x in por_id.values())}


def main():
    o = args(sys.argv)
    R = dict(REGLAS)
    if 'reglas' in o:
        r = leer(o['reglas'])
        R.update({k: v for k, v in r.items() if k in REGLAS})
    datos = leer(o['fichero'])
    if not isinstance(datos, dict): sys.exit(f'{o["fichero"]}: debe ser un objeto JSON')
    lex = compilar_lexico(o)
    ext = cargar_extractos(o['extractos']) if 'extractos' in o else None
    nivel = o['nivel']

    if o.get('solo_ejes'):
        if 'taxonomia' not in o: sys.exit('--solo-ejes necesita --taxonomia')
        tax = leer(o['taxonomia'])
        subt = forma_bloques(tax, R, 'forma')
        ejes = datos.get('ejes')
        if not isinstance(ejes, list): err('ejes: falta o no es una lista'); ejes = []
        reglas_ejes(ejes, subt, R, lex, ext, ('terminos',), exige_apoyos=True)
        for e in ejes:
            if not isinstance(e, dict): continue
            eid = e.get('id')
            try: re.compile(e.get('patron') or '')
            except re.error as x: err(f'{eid}: regex inválida: {x}')
            if not e.get('patron'): err(f'{eid}: falta patron')
            fs = e.get('subtemas_filtro')
            if not isinstance(fs, list) or not fs or any(s not in subt for s in fs):
                err(f'{eid}: subtemas_filtro vacío o con subtemas desconocidos')
            for q in e.get('posiciones') or []:
                if not isinstance(q, dict): continue
                t = q.get('terminos')
                if not isinstance(t, list) or not t: err(f'{eid}/{q.get("id")}: faltan terminos (de cada lado)')
                if ext is not None and e.get('patron'):
                    try: r = re.compile(e['patron'])
                    except re.error: continue
                    for a in q.get('apoyos') or []:
                        x = ext['por_id'].get(a.get('id')) if isinstance(a, dict) else None
                        if x and not r.search(x.get('texto', '')):
                            err(f'{eid}: el patrón no encuentra la cita de apoyo {a.get("id")} ({q.get("id")})')
        sc = datos.get('sin_contraste', [])
        if not isinstance(sc, list): err('sin_contraste debe ser una lista')
        else:
            for j, s in enumerate(sc):
                if not isinstance(s, dict): err(f'sin_contraste[{j}]: no es un objeto'); continue
                if s.get('motivo') not in ('solo-un-lado', 'todos-coinciden'):
                    err(f'sin_contraste[{j}]: motivo debe ser solo-un-lado o todos-coinciden')
                if s.get('subtema') not in subt: err(f'sin_contraste[{j}]: subtema desconocido {s.get("subtema")!r}')
                for k, a in enumerate(s.get('apoyos') or []):
                    comprobar_cita(f'sin_contraste[{j}].apoyos[{k}]', a.get('id'), a.get('cita'), ext, R)
                if not s.get('apoyos'): err(f'sin_contraste[{j}]: sin apoyos')
        if o['otras']: reglas_otras(tax, {}, ejes, o['otras'], o['taxonomia'])
    else:
        tax = datos
        conocidos = {'version', 'eleccion', 'bloques', 'ejes', 'dudas'}
        for c in tax:
            if c not in conocidos: aviso(f'campo de primer nivel desconocido {c!r}')
        if 'version' not in tax and nivel == 'forma': aviso('falta version')
        subt = forma_bloques(tax, R, nivel)
        ejes = tax.get('ejes', [])
        if not isinstance(ejes, list): err('ejes: debe ser una lista'); ejes = []
        if nivel == 'forma':
            for k, e in enumerate(ejes):
                if isinstance(e, dict): forma_eje(e, subt, R, f'ejes[{k}]')
                else: err(f'ejes[{k}]: no es un objeto')
            ids_ejes = Counter(e.get('id') for e in ejes if isinstance(e, dict))
            for i, n in ids_ejes.items():
                if n > 1: err(f'eje repetido: {i}')
        else:
            reglas_subtemas(tax, subt, R, o, lex, ext, nivel)
            if nivel == 'diseno' and ejes: aviso('la taxonomía en diseño no debería traer ejes todavía')
            reglas_ejes(ejes, subt, R, lex, ext, (), exige_apoyos=(nivel == 'completo'))
            if 'asuntos' in o: reglas_asuntos(subt, R, o['asuntos'])
            if 'canon' in o: reglas_canon(subt, o['canon'])
            if 'antes' in o: reglas_antes(tax, o['antes'])
            if 'filtros' in o: reglas_filtros(ejes, subt, o['filtros'], ext)
            if 'clasif' in o: reglas_clasif(subt, o['clasif'], R)
            if o['otras']: reglas_otras(tax, subt, ejes, o['otras'], o['fichero'])

    for a in avisos: print('aviso:', a)
    if errores:
        print(f'{len(errores)} errores:')
        for e in errores[:200]: print(' -', e)
        if len(errores) > 200: print(f' … y {len(errores) - 200} más')
        sys.exit(1)
    print('OK')


if __name__ == '__main__':
    main()
