"""Resultados definitivos de unas generales: la resolución de la Junta Electoral Central (JEC) que publica el BOE.

Lo usan construir.py y comprobar.py cuando manual.json dice «"fuente_resultados": "jec"» en eleccion, o cuando en
fuentes/ están los ficheros de la JEC y no los de Interior. Lee dos ficheros de fuentes/:

- jec-cuadros.xml: el XML del BOE con los cuadros II y III (votos y escaños al Congreso por circunscripción). Es el de
  la resolución o, si los cuadros se volvieron a publicar corregidos, el de la corrección (como en 2019-11).
- jec-relaciones.txt: el texto del PDF de la resolución, con la relación de diputados y de senadores electos, que en el
  XML suele venir como imagen. Lo saca descargar.py, que ordena cada página por su posición: las columnas de una fila
  quedan en la misma línea, separadas por varios espacios. Si el XML trae las relaciones como tablas (2019-04), no hace
  falta.

Los cuadros suman bajo un partido varias candidaturas (el PSOE, con el PSdeG o el PSE-EE), pero en cada circunscripción
cada columna es de una sola lista. Lo que la JEC no da (códigos de Interior, votos por lista al Senado, % escrutado)
queda a null.
"""
import collections
import re
import xml.etree.ElementTree as ET

from comun import contiene_fichas, fallo, partir_denominacion, plano, texto

CUADROS, RELACIONES = 'jec-cuadros.xml', 'jec-relaciones.txt'
# el mismo territorio con otro nombre, en el BOE o en la JEC según el año
ALIAS = {'ILLESBALEARS': 'BALEARES', 'ISLASBALEARES': 'BALEARES', 'IBIZAFORMENTERA': 'EIVISSAFORMENTERA',
         'SCTENERIFE': 'SANTACRUZDETENERIFE'}
SECCIONES = (('Relación de Diputados proclamados electos', 'congreso'),
             ('Relación de Senadores proclamados electos', 'senado'),
             ('Relación de candidatos que no han obtenido escaño', 'no-electos'))
# cabeceras y pies de página del BOE, y cabeceras que se repiten en cada tabla
PAGINA = re.compile(r'BOLETÍN OFICIAL DEL ESTADO|Núm\. \d+|(Lunes|Martes|Miércoles|Jueves|Viernes|Sábado|Domingo) \d+ de '
                    r'\w+ de \d{4}|Sec\. [IVX]+\..*|Pág\.( \d+)?|cve: .*|Verificable en .*|Votos|elecciones generales de \d+ de .*|'
                    r'senado|congreso de los diputados', re.I)


def territorio(s):
    """Las formas de un nombre, comparables: «Palmas (Las).» -> {LASPALMAS}; «Balears (Illes): MENORCA» -> {MENORCA}."""
    s = s.split(':')[-1].strip().rstrip('.').strip()
    s = re.sub(r'^(.+?) \((.+)\)$', r'\2 \1', s)
    formas = {plano(x) for x in s.split('/')} | {plano(s)}
    return {ALIAS.get(x, x) for x in formas}


def numero(s):
    """«1.007.322» -> 1007322; una casilla vacía -> None (la candidatura no se presenta ahí)."""
    s = s.strip().rstrip('.')
    if not s:
        return None
    if not re.fullmatch(r'\d{1,3}(\.\d{3})*|\d+', s):
        fallo(f'cifra de la JEC que no se entiende: «{s}»')
    return int(s.replace('.', ''))


# ---------------------------------------------------------------- cuadros

def rejilla(tabla):
    """Las filas de una tabla con sus celdas combinadas repetidas en cada casilla que ocupan."""
    pendientes, filas = {}, []
    for tr in tabla.iter('tr'):
        fila, j = [], 0
        celdas = [c for c in tr if c.tag in ('td', 'th')]
        while celdas or j in pendientes:
            if j in pendientes:
                t, quedan = pendientes[j]
                fila.append(t)
                if quedan > 1:
                    pendientes[j] = (t, quedan - 1)
                else:
                    del pendientes[j]
                j += 1
                continue
            c = celdas.pop(0)
            t = texto(c)
            for _ in range(int(c.get('colspan') or 1)):
                if int(c.get('rowspan') or 1) > 1:
                    pendientes[j] = (t, int(c.get('rowspan')) - 1)
                fila.append(t)
                j += 1
        filas.append(fila)
    return filas


def leer_cuadros(ruta_xml):
    """Los cuadros II y III: una columna por formación.

    Devuelve (columnas, escanos): cada columna, {nombre, siglas, etiqueta, votos: {provincia: n}, escanos: {provincia:
    n}, total_votos, total_escanos}, solo con las provincias en que tiene votos; escanos, los de cada provincia.
    """
    columnas, escanos = [], {}
    for tabla in ET.parse(ruta_xml).getroot().find('texto').iter('table'):
        filas = rejilla(tabla)
        n_cab = next((i for i, f in enumerate(filas) if f and f[0]), 0)
        cab = filas[:n_cab]
        # las demás tablas (el cuadro I, las relaciones de electos) no llevan una columna de votos por formación
        if not cab or not {'Votos'} <= set(cab[-1]) <= {'', 'Votos', 'Escaños', 'Total escaños'} or n_cab < 2:
            continue
        de_tabla, j = [], 1
        while j < len(cab[-1]):
            if cab[-1][j] == 'Votos':
                textos = [f[j].rstrip('.').strip() for f in cab[:-1]]
                nombre, siglas = partir_denominacion(textos[0]) if len(textos) == 1 else textos[:2]
                col = {'nombre': nombre, 'siglas': siglas, 'etiqueta': f'{nombre} ({siglas})' if siglas else nombre,
                       'votos': {}, 'escanos': {}}
                con_escanos = j + 1 < len(cab[-1]) and cab[-1][j + 1] == 'Escaños'
                de_tabla.append((j, con_escanos, col))
                j += 1 + con_escanos
            else:
                j += 1
        i_total = next((k for k, t in enumerate(cab[0]) if t == 'Total escaños'), None)
        for f in filas[n_cab:]:
            total = plano(f[0]) == 'TOTALESTATAL'
            prov = f[0].rstrip('.').strip()
            if i_total is not None and not total:
                n = numero(f[i_total])
                if escanos.setdefault(prov, n) != n:
                    fallo(f'cuadros de la JEC: {prov} tiene {escanos[prov]} escaños en una tabla y {n} en otra')
            for j, con_escanos, col in de_tabla:
                v, e = numero(f[j]), (numero(f[j + 1]) if con_escanos else 0)
                if total:
                    col['total_votos'], col['total_escanos'] = v, e
                elif v is not None:
                    col['votos'][prov], col['escanos'][prov] = v, e or 0
        columnas += [c for _, _, c in de_tabla]
    if not columnas:
        fallo(f'{ruta_xml}: sin cuadros II y III')
    return columnas, escanos


# ---------------------------------------------------------------- relaciones de electos

def trozos(t):
    """El texto del PDF, celda a celda: las columnas de una línea van separadas por dos espacios o más."""
    # a veces el «Doña» de la línea siguiente cae en la de la isla: «Santa Cruz de Tenerife: TENERIFE Doña»
    t = re.sub(r'(: [A-ZÁÉÍÓÚÑ -]+[A-ZÁÉÍÓÚÑ]) (?:Don|Doña)[ \t]*$', r'\1', t, flags=re.M)
    return [' '.join(x.split()) for linea in re.split(r'[\n\f]', t) for x in re.split(r'\s{2,}', linea.strip())]


def lineas_relaciones(F):
    """Las celdas de cada relación, {seccion: [texto]}: del XML si las trae como tablas y si no, del texto del PDF."""
    celdas = []
    for x in ET.parse(F / CUADROS).getroot().find('texto'):
        celdas += [texto(c) for c in x.iter('td')] if x.tag == 'table' else [texto(x)]
    out = secciones(celdas)
    if not out.get('senado'):
        if not (F / RELACIONES).is_file():
            fallo(f'{CUADROS} no trae la relación de electos como tabla y falta {RELACIONES}')
        out = secciones(trozos((F / RELACIONES).read_text(encoding='utf-8')))
    for s in ('congreso', 'senado'):
        if not out.get(s):
            fallo(f'no se encuentra la relación de electos al {s} de la JEC')
    return out


def secciones(celdas):
    out, seccion = {}, None
    for t in celdas:
        nueva = next((s for frase, s in SECCIONES if t == frase), None)
        if nueva:
            seccion = out.setdefault(nueva, [])
        elif re.match(r'CUADRO [IVX]+\b', t):
            seccion = None
        elif seccion is not None and t and not PAGINA.fullmatch(t):
            seccion.append(t)
    return out


def por_territorio(lineas, circunscripciones):
    """[(circunscripción del BOE, [líneas])] de una relación."""
    claves = {k: c for c in circunscripciones for k in territorio(c)}
    out = []
    for t in lineas:
        # el nombre de la provincia, solo en su línea; las islas, tras el de su provincia («Palmas (Las): LANZAROTE»)
        c = next((claves[k] for k in territorio(t) if k in claves), None)
        if c and not (out and out[-1][0] == c):
            out.append((c, []))
        elif not out:
            fallo(f'relación de la JEC: «{t}» antes de la primera circunscripción')
        elif not c:
            out[-1][1].append(t)
    return out


def electos(lineas, listas, formas):
    """Los electos de cada lista: [(lista, texto)]. Cada uno es «Don/Doña…», su formación y, en el Senado, sus votos."""
    out = []
    for circ, ls in por_territorio(lineas, dict.fromkeys(l['circunscripcion'] for l in listas)):
        aqui = [l for l in listas if l['circunscripcion'] == circ]
        personas = []
        for t in ls:
            if re.match(r'(Don|Doña) ', t):
                personas.append([t])
            elif not personas:
                fallo(f'relación de la JEC, {circ}: «{t}» no es de ningún electo')
            else:
                personas[-1].append(t)
        for p in personas:
            junto = ' '.join(x for x in p if not re.fullmatch(r'[\d.]+', x))
            # «(proclamado electo tras la renuncia anticipada de…)» y los votos, si van en la misma celda
            junto = re.sub(r'( [\d.]+)+$', '', re.sub(r' ?\(proclamad[oa] elect[oa] [^)]*\)', '', junto))
            # la formación va al final, con el nombre de la lista en el BOE (a veces, con sus siglas); la más larga que
            # case. Si la nota de la renuncia ocupa varias líneas, la formación queda en medio: entonces, en su celda
            con_nota = any('(proclamad' in x for x in p)
            largo, hits = 0, []
            for l in aqui:
                for n in (l['nombre'], l['literal'], *formas(l)):
                    k = len(plano(n))
                    if k >= largo and (plano(junto).endswith(plano(n))
                                       or (con_nota and any(plano(x) == plano(n) for x in p))):
                        hits = [l] if k > largo else [h for h in hits if h is not l] + [l]
                        largo = k
            if len(hits) != 1:
                fallo(f'relación de la JEC, {circ}: «{junto}» casa con {len(hits)} listas; '
                      f'si es por el nombre de la formación, va en casado_jec de manual.json')
            out.append((hits[0], junto))
    return out


# ---------------------------------------------------------------- casar con el BOE

def casados_a_mano(M, camara):
    """casado_jec de manual.json, como función: de una lista, los nombres con que la escribe o la suma la JEC.

    Cada entrada lleva camara, literal (el del BOE), formacion (la de la JEC) y motivo; con circunscripciones, vale solo
    en esas.
    """
    xs = [x for x in M.get('casado_jec', []) if x['camara'] == camara]
    return lambda l: [x['formacion'] for x in xs if x['literal'] == (l.get('literal') or l['literal_boe'])
                      and l['circunscripcion'] in x.get('circunscripciones', [l['circunscripcion']])]


def sin_votos(l, M):
    """Si es una lista proclamada al Congreso que los cuadros de la JEC no recogen (sin_votos_jec de manual.json)."""
    return any(x['literal'] == (l.get('literal') or l['literal_boe']) and x['circunscripcion'] == l['circunscripcion']
               for x in M.get('sin_votos_jec', []))


def casar_columnas(columnas, prov, aqui, formas):
    """A qué lista del BOE corresponde cada columna con votos en una provincia. Falla si queda alguna suelta."""
    reglas = (
        lambda c, l: any(plano(m) in (plano(c['etiqueta']), plano(c['nombre'])) for m in formas(l)),
        lambda c, l: bool(l['siglas'] and c['siglas']) and plano(l['siglas']) == plano(c['siglas']),
        lambda c, l: plano(l['nombre']) == plano(c['nombre']),
        # la columna suma varias candidaturas y la de aquí lleva sus siglas: «PSdeG-PSOE» va en la de PSOE
        lambda c, l: bool(c['siglas']) and any(contiene_fichas(t, c['siglas']) for t in (l['siglas'], l['nombre']) if t),
    )
    cols = [c for c in columnas if prov in c['votos']]
    pares = []
    for regla in reglas:
        for c in cols:
            if any(c is d for d, _ in pares):
                continue
            hits = [l for l in aqui if not any(l is m for _, m in pares) and regla(c, l)]
            if len(hits) == 1:
                pares.append((c, hits[0]))
    libres_c = [c['etiqueta'] for c in cols if not any(c is d for d, _ in pares)]
    libres_l = [l['literal'] for l in aqui if not any(l is m for _, m in pares)]
    if libres_c or libres_l:
        fallo(f'Congreso, {prov}: columnas de la JEC sin lista del BOE: {libres_c}; listas sin columna: {libres_l}. '
              'Si son la misma, se dice en casado_jec de manual.json')
    return pares


def resultados(F, listas, M):
    """Pone en cada lista proclamada votos, escaños y la formación con que la suma la JEC (agrupacion_jec)."""
    for l in listas:
        l['codigo_interior'] = l['votos'] = l['escanos'] = l['agrupacion_jec'] = None
        l['agrupaciones_posibles'] = set()
    cong = [l for l in listas if l['camara'] == 'congreso']
    sen = [l for l in listas if l['camara'] == 'senado']
    columnas, escanos = leer_cuadros(F / CUADROS)
    formas = casados_a_mano(M, 'congreso')
    provincias = list(dict.fromkeys(l['circunscripcion'] for l in cong))
    vistas = set()
    for prov in escanos:
        c = [p for p in provincias if territorio(p) & territorio(prov)]
        if len(c) != 1:
            fallo(f'la provincia «{prov}» de la JEC casa con {c} en el BOE')
        vistas.add(c[0])
        aqui = [l for l in cong if l['circunscripcion'] == c[0]]
        for l in aqui:
            if sin_votos(l, M):
                l['escanos'] = 0
        for col, l in casar_columnas(columnas, prov, [l for l in aqui if not sin_votos(l, M)], formas):
            l['votos'], l['escanos'], l['agrupacion_jec'] = col['votos'][prov], col['escanos'][prov], col['etiqueta']
    if vistas != set(provincias):
        fallo(f'provincias del BOE sin resultados de la JEC: {set(provincias) - vistas}')
    # la relación de electos da el nombre de todos los senadores: las demás listas proclamadas tienen 0
    for l in sen:
        l['escanos'] = 0
    for l, _ in electos(lineas_relaciones(F)['senado'], sen, casados_a_mano(M, 'senado')):
        l['escanos'] += 1


# ---------------------------------------------------------------- comprobaciones

def votos_a_candidaturas(F):
    """Los votos a candidaturas del cuadro I, {provincia de la JEC: votos}. None si no se encuentra el cuadro.

    Cada fila es el nombre y seis cifras: electores, votantes, válidos (a candidaturas más en blanco), a candidaturas,
    en blanco y nulos (votantes menos válidos).
    """
    ruta = F / RELACIONES
    if ruta.is_file():
        m = re.search(r'^\s*CUADRO I\s*$(.*?)^\s*CUADRO II\s*$', ruta.read_text(encoding='utf-8'), re.M | re.S)
        celdas = trozos(m.group(1)) if m else []
    else:
        celdas = [texto(c) for c in next(ET.parse(F / CUADROS).getroot().find('texto').iter('table')).iter('td')]
    out = {}
    for i, t in enumerate(celdas):
        n = celdas[i + 1:i + 7]
        if t and not t[0].isdigit() and len(n) == 6 and all(re.fullmatch(r'\d{1,3}(\.\d{3})*', x) for x in n):
            _, votantes, validos, cand, blanco, nulos = map(numero, n)
            if validos != cand + blanco or votantes != validos + nulos:
                fallo(f'cuadro I de la JEC: la fila de {t} no cuadra')
            out[t.rstrip('.')] = cand
    return out or None


def comprobar(F, boe, C, M, mal, ok, marca):
    """Compara candidaturas.json con la resolución de la JEC. mal(msg), ok(msg, desde) y marca() son de comprobar.py."""
    escanos = M['eleccion']['escanos']
    columnas, por_prov = leer_cuadros(F / CUADROS)
    desde = marca()
    filas = [(c, l) for c in C for l in c['listas']]
    lc = [(c, l) for c, l in filas if l['camara'] == 'congreso']
    # las que la JEC no recoge no tienen casilla: van sin votos, y no se comparan con los cuadros
    for c, l in [x for x in lc if sin_votos(x[1], M)]:
        if (l['votos'], l['escanos']) != (None, 0):
            mal(f'{c["id"]}, {l["circunscripcion"]}: la JEC no la recoge y no puede llevar votos ni escaños')
        print(f'--   Congreso, {l["circunscripcion"]}: la JEC no recoge «{l["literal_boe"]}»; sus votos van a null')
    lc = [x for x in lc if not sin_votos(x[1], M)]
    ls = [(c, l) for c, l in filas if l['camara'] == 'senado']
    for c, l in filas:
        if l['codigo_interior'] is not None or (l['camara'] == 'senado' and l['votos'] is not None):
            mal(f'{c["id"]}, {l["circunscripcion"]}: la JEC no da códigos de Interior ni votos por lista al Senado')
    # las columnas suman lo que dice su fila de total, y los escaños de cada provincia, los suyos
    for col in columnas:
        if (sum(col['votos'].values()), sum(col['escanos'].values())) != (col['total_votos'], col['total_escanos']):
            mal(f'cuadros de la JEC: la columna {col["etiqueta"]} no suma su total')
    for prov, n in por_prov.items():
        aqui = [(c, l) for c, l in lc if territorio(l['circunscripcion']) & territorio(prov)]
        if sum(l['escanos'] for _, l in aqui) != n:
            mal(f'Congreso, {prov}: los escaños de sus listas no suman {n}')
        # cada casilla con votos es de una sola lista, y cada lista, de una casilla de la formación que la suma
        casillas = collections.Counter((k['etiqueta'], k['votos'][prov], k['escanos'][prov])
                                       for k in columnas if prov in k['votos'])
        tenemos = collections.Counter((c['agrupacion_jec'], l['votos'], l['escanos']) for c, l in aqui)
        if casillas != tenemos:
            mal(f'Congreso, {prov}: votos o escaños distintos de los de la JEC: {(casillas - tenemos) + (tenemos - casillas)}')
    if len(por_prov) != len({l['circunscripcion'] for _, l in lc}):
        mal('Congreso: las provincias de la JEC no son las del BOE')
    ok(f'Congreso: {len(lc)} listas del BOE, cada una con los votos y escaños de una casilla de los cuadros II y III de la '
       f'JEC, y al revés, en las {len(por_prov)} provincias; las {len(columnas)} columnas suman su total', desde)

    desde = marca()
    dip = sum(l['escanos'] for _, l in lc)
    sen = sum(l['escanos'] for _, l in ls)
    if (dip, sen) != (escanos['congreso'], escanos['senado']):
        mal(f'{dip} diputados y {sen} senadores; manual.json dice {escanos["congreso"]} y {escanos["senado"]}')
    ok(f'{dip} diputados y {sen} senadores, los de manual.json', desde)

    desde = marca()
    votos = sum(l['votos'] for _, l in lc)
    cuadro1 = votos_a_candidaturas(F)
    if cuadro1 is None:
        print('--   no se ha encontrado el cuadro I de la JEC: los votos a candidaturas no se comparan con él')
    else:
        total = cuadro1.pop('Total estatal', None)
        if total not in (None, votos) or len(cuadro1) != len(por_prov):
            mal(f'votos al Congreso: {votos}; el cuadro I de la JEC da {total} en {len(cuadro1)} provincias')
        for prov, n in cuadro1.items():
            suma = sum(l['votos'] for _, l in lc if territorio(l['circunscripcion']) & territorio(prov))
            if suma != n:
                mal(f'Congreso, {prov}: sus listas suman {suma} votos; el cuadro I de la JEC da {n} a candidaturas')
        ok(f'votos al Congreso: {votos}; los de cada provincia son sus votos a candidaturas del cuadro I de la JEC', desde)

    # las relaciones nominales, que son otra parte de la resolución
    relaciones = lineas_relaciones(F)
    literal = {(l['camara'], l['circunscripcion'], l['literal']): l for l in boe}
    for camara, mias in (('congreso', lc), ('senado', ls)):
        desde = marca()
        nombres = electos(relaciones[camara], [l for l in boe if l['camara'] == camara], casados_a_mano(M, camara))
        cuenta = collections.Counter((l['circunscripcion'], l['literal']) for l, _ in nombres)
        for _, l in mias:
            if cuenta[l['circunscripcion'], l['literal_boe']] != l['escanos']:
                mal(f'{camara}, {l["circunscripcion"]}, «{l["literal_boe"]}»: {l["escanos"]} escaños; en la relación de '
                    f'electos de la JEC hay {cuenta[l["circunscripcion"], l["literal_boe"]]}')
        ok(f'{camara}: los {len(nombres)} electos de la relación nominal de la JEC, lista a lista', desde)

    # todas las listas al Senado del BOE tienen candidatos en las relaciones de la JEC (electos o no)
    desde = marca()
    textos = collections.defaultdict(str)
    circ = dict.fromkeys(l['circunscripcion'] for _, l in ls)
    for s in ('senado', 'no-electos'):
        for c, t in por_territorio(relaciones.get(s, []), circ):
            textos[c] += plano(' '.join(x for x in t if not re.fullmatch(r'[\d.]+', x)))
    formas = casados_a_mano(M, 'senado')
    for _, l in ls:
        x = literal.get(('senado', l['circunscripcion'], l['literal_boe']))
        nombres = [x['nombre'] if x else l['literal_boe'], *formas(l)]
        if not any(plano(n) in textos[l['circunscripcion']] for n in nombres):
            mal(f'Senado, {l["circunscripcion"]}: ningún candidato de «{l["literal_boe"]}» en las relaciones de la JEC')
    ok(f'Senado: las {len(ls)} listas del BOE tienen candidatos en las relaciones de la JEC', desde)
