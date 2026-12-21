"""Comprueba que los ficheros de una elección cuadran con sus fuentes y con manual.json. Sale con 1 y dice qué falla.

Uso: python scripts/comprobar.py [--eleccion generales-2026-11] [--exportacion <exportación de Programas 29N>]
"""
import argparse
import collections
import filecmp
import json
import pathlib
import re
import sys

from comun import catalogo, codigos_posibles, contiene_fichas, leer_boe, leer_json, mismo_territorio, plano, reglas_casado

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ESTADOS = {'anunciado', 'solo-web', 'papel', 'pdf-sin-procesar', 'sin-copia-oficial', 'no-encontrado'}


def maximos(valores):
    c = collections.Counter(valores)
    return {v for v in c if c[v] == max(c.values())}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--eleccion', default='generales-2026-11')
    ap.add_argument('--exportacion', help='si se da, comprueba que temas, extractos y choques son copia exacta')
    a = ap.parse_args()
    D = RAIZ / a.eleccion
    F = D / 'fuentes'
    fallos = []

    def mal(msg):
        fallos.append(msg)

    def ok(msg, desde=None):
        # sin «desde», el que llama ya ha comprobado; con él, solo si no ha habido fallos desde ahí
        if desde is None or len(fallos) == desde:
            print('ok  ', msg)

    M = leer_json(D / 'manual.json')
    E = leer_json(D / 'eleccion.json')
    C = leer_json(D / 'candidaturas.json')
    P = leer_json(D / 'programas.json')
    fu = leer_json(F / 'fuentes.json')
    h2 = leer_json(F / 'interior-congreso.json')
    h3 = leer_json(F / 'interior-senado.json')
    h3c = leer_json(F / 'interior-senado-circunscripciones.json')
    cat = leer_json(F / 'interior-candidaturas.json')
    P2, P3 = catalogo(cat, 2, M), catalogo(cat, 3, M)
    escanos = M['eleccion']['escanos']
    man = {x['id']: x for x in M['candidaturas']}
    clave_de = {i: plano(x['siglas']) for i, x in man.items()}

    # fuentes
    marca = len(fallos)
    for f in fu:
        if not (F / f).is_file():
            mal(f'fuentes.json cita {f}, que no está')
    sobran = {p.name for p in F.iterdir()} - set(fu) - {'fuentes.json'}
    if sobran:
        mal(f'ficheros en fuentes/ sin entrada en fuentes.json: {sobran}')
    ok(f'fuentes: los {len(fu)} ficheros de fuentes.json están en fuentes/, y ninguno más', marca)

    # ids
    marca = len(fallos)
    for nombre, filas in (('candidaturas', C), ('programas', P)):
        ids = [x['id'] for x in filas]
        rep = [i for i, n in collections.Counter(ids).items() if n > 1]
        if rep:
            mal(f'ids repetidos en {nombre}: {rep}')
        raros = [i for i in ids if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', i)]
        if raros:
            mal(f'ids con mayúsculas, tildes u otros signos en {nombre}: {raros}')
    if set(x['id'] for x in C) != set(man):
        mal(f'candidaturas distintas de las de manual.json: {set(x["id"] for x in C) ^ set(man)}')
    ok('ningún id repetido; las candidaturas son las de manual.json', marca)

    # número de candidaturas: el que sale de aplicar la regla de manual.json al BOE
    boe, _ = leer_boe(F, M)
    claves_boe = {l['clave'] for l in boe}
    if not (len(C) == len(claves_boe) == M['misma_candidatura']['total']) or claves_boe != set(clave_de.values()):
        mal(f'{len(C)} candidaturas; la regla de manual.json da {len(claves_boe)} con el BOE; '
            f'manual.json dice {M["misma_candidatura"]["total"]}')
    else:
        ok(f'{len(C)} candidaturas: las que salen del BOE con la regla de manual.json, y las que dice manual.json')

    # listas: las del BOE con sus correcciones, todas, una sola vez y en la candidatura que les toca por la regla
    marca = len(fallos)
    esperadas = collections.Counter((l['camara'], l['circunscripcion'], l['literal'], l['clave']) for l in boe)
    tenemos = collections.Counter((l['camara'], l['circunscripcion'], l['literal_boe'], clave_de.get(c['id']))
                                  for c in C for l in c['listas'])
    if esperadas != tenemos:
        mal(f'las listas no son las del BOE o no están en su candidatura. Faltan: {list((esperadas - tenemos).items())[:5]}; '
            f'sobran: {list((tenemos - esperadas).items())[:5]}')
    lectura = {l['literal']: (l['nombre'], l['siglas']) for l in boe}
    for c in C:
        ns = [lectura.get(l['literal_boe'], (None, None)) for l in c['listas']]
        den = collections.Counter({(d['nombre'], d['siglas']): d['listas'] for d in c['denominaciones']})
        if den != collections.Counter(ns):
            mal(f'{c["id"]}: denominaciones distintas de las de sus listas en el BOE')
        if c['nombre'] not in maximos([n for n, _ in ns]) or c['siglas'] not in maximos([s for _, s in ns]):
            mal(f'{c["id"]}: nombre o siglas no son los más repetidos en sus listas del BOE')
    n_boe = collections.Counter(l['camara'] for l in boe)
    n_con = sum(1 for c in C for l in c['listas'] if l['camara'] == 'congreso')
    n_sen = sum(1 for c in C for l in c['listas'] if l['camara'] == 'senado')
    if (n_con, n_sen) != (n_boe['congreso'], n_boe['senado']):
        mal(f'listas: {n_con} al Congreso y {n_sen} al Senado; el BOE proclama {n_boe["congreso"]} y {n_boe["senado"]}')
    ok(f'listas proclamadas: {n_con} al Congreso y {n_sen} al Senado, las del BOE con sus correcciones, cada una en su '
       'candidatura; nombre, siglas y denominaciones salen de ellas', marca)

    # resultados de cada candidatura = suma de sus listas
    marca = len(fallos)
    for c in C:
        lc = [l for l in c['listas'] if l['camara'] == 'congreso']
        ls = [l for l in c['listas'] if l['camara'] == 'senado']
        r = {'diputados': sum(l['escanos'] or 0 for l in lc) if lc else None,
             'votos_congreso': sum(l['votos'] or 0 for l in lc) if lc else None,
             'senadores': sum(l['escanos'] or 0 for l in ls) if ls else None}
        if c['resultados'] != r:
            mal(f'{c["id"]}: resultados {c["resultados"]}; sus listas suman {r}')
    ok('los resultados de cada candidatura son la suma de sus listas', marca)

    def encaja(P_, cod, l, camara):
        if cod not in P_:
            return False
        n, s = lectura.get(l['literal_boe'], (None, None))
        x = {'nombre': n or '', 'siglas': s, 'literal': l['literal_boe']}
        manual = any(m['camara'] == camara and m['codigo'] == cod and m['literal'] == l['literal_boe']
                     and mismo_territorio(l['circunscripcion'], m['circunscripcion']) for m in M['casado_interior'])
        return manual or any(r(x) for r in reglas_casado(P_[cod]))

    # Congreso
    dip = sum(c['resultados']['diputados'] or 0 for c in C)
    if not (dip == escanos['congreso'] == h2['escrutinio']['cargos']):
        mal(f'{dip} diputados; manual.json dice {escanos["congreso"]} e Interior {h2["escrutinio"]["cargos"]}')
    else:
        ok(f'{dip} diputados, los de manual.json y los de Interior')
    votos = sum(c['resultados']['votos_congreso'] or 0 for c in C)
    vp = h2['escrutinio']['votosPartidos']['pro']
    if votos != vp:
        mal(f'votos al Congreso: {votos}; Interior da {vp} votos a candidaturas')
    else:
        ok(f'votos al Congreso: {votos}, igual a votosPartidos de Interior')
    marca = len(fallos)
    lc = [l for c in C for l in c['listas'] if l['camara'] == 'congreso']
    n_cod = 0
    for m in h2['mapa']:
        for p in m['escrutinio']['partidos']:
            n_cod += 1
            hits = [l for l in lc if l['codigo_interior'] == p['codigo'] and mismo_territorio(l['circunscripcion'], m['nombre'])]
            if len(hits) != 1:
                mal(f'Congreso {m["nombre"]} código {p["codigo"]}: {len(hits)} listas del BOE')
            elif (hits[0]['votos'], hits[0]['escanos']) != (p['votos']['pro'], p['cargos']['pro']):
                mal(f'Congreso {m["nombre"]} código {p["codigo"]}: votos o escaños distintos de Interior')
    for l in lc:
        if l['codigo_interior'] is None:
            mal(f'Congreso {l["circunscripcion"]}: lista sin código de Interior: {l["literal_boe"]}')
        elif not encaja(P2, l['codigo_interior'], l, 'congreso'):
            mal(f'Congreso {l["circunscripcion"]}: el código {l["codigo_interior"]} no es el de «{l["literal_boe"]}» '
                'en el catálogo de Interior')
    ok(f'cada código de Interior del Congreso ({n_cod} en {len(h2["mapa"])} provincias) casado con una sola lista del BOE, '
       'con sus votos y escaños, y al revés; cada código es el de esa lista en el catálogo de Interior', marca)

    # Senado
    sen = sum(c['resultados']['senadores'] or 0 for c in C)
    if not (sen == escanos['senado'] == h3['escrutinio']['cargos']):
        mal(f'{sen} senadores; manual.json dice {escanos["senado"]} e Interior {h3["escrutinio"]["cargos"]}')
    else:
        ok(f'{sen} senadores, los de manual.json y los de Interior')
    marca = len(fallos)
    ls = [l for c in C for l in c['listas'] if l['camara'] == 'senado']
    for m in h3c['mapa']:
        aqui = [l for l in ls if mismo_territorio(l['circunscripcion'], m['nombre'])]
        cods = set()
        for p in m['escrutinio']['partidos']:
            cods.add(p['codigo'])
            hits = [l for l in aqui if l['codigo_interior'] == p['codigo']]
            if len(hits) != 1:
                mal(f'Senado {m["nombre"]} código {p["codigo"]}: {len(hits)} listas del BOE')
            elif hits[0]['escanos'] != p['cargos']['pro']:
                mal(f'Senado {m["nombre"]} código {p["codigo"]}: senadores distintos de Interior')
        for l in aqui:
            if l['codigo_interior'] not in cods and l['escanos'] != 0:
                mal(f'Senado {m["nombre"]}: «{l["literal_boe"]}» tiene {l["escanos"]} senadores e Interior no le da ninguno')
    if len(h3c['mapa']) != len({l['circunscripcion'] for l in ls}):
        mal(f'Senado: {len({l["circunscripcion"] for l in ls})} circunscripciones en el BOE y {len(h3c["mapa"])} en Interior')
    sin_cod = 0
    for l in ls:
        if l['codigo_interior'] is None:
            sin_cod += 1
            n, s = lectura.get(l['literal_boe'], (None, None))
            if len(codigos_posibles(P3, {'nombre': n, 'siglas': s})) < 2:
                mal(f'Senado {l["circunscripcion"]}: «{l["literal_boe"]}» sin código, y el catálogo no da varios posibles')
        elif not encaja(P3, l['codigo_interior'], l, 'senado'):
            mal(f'Senado {l["circunscripcion"]}: el código {l["codigo_interior"]} no es el de «{l["literal_boe"]}» '
                'en el catálogo de Interior')
    ok(f'senadores lista a lista iguales a Interior en las {len(h3c["mapa"])} circunscripciones; cada código es el de su '
       f'lista en el catálogo; {sin_cod} listas sin senadores quedan sin código porque el catálogo da varios', marca)

    # agrupación de Interior de cada candidatura, por cámara
    marca = len(fallos)
    for c in C:
        for camara, P_ in (('congreso', P2), ('senado', P3)):
            agr = set()
            for l in c['listas']:
                if l['camara'] != camara:
                    continue
                if l['codigo_interior']:
                    agr.add(P_.get(l['codigo_interior'], {}).get('agrupacion'))
                else:
                    n, s = lectura.get(l['literal_boe'], (None, None))
                    agr |= {P_[k]['agrupacion'] for k in codigos_posibles(P_, {'nombre': n, 'siglas': s})}
            esperada = agr.pop() if len(agr) == 1 else None
            if agr or c['agrupacion_interior'][camara] != esperada:
                mal(f'{c["id"]}: agrupación de Interior en {camara} {c["agrupacion_interior"][camara]}; '
                    f'sus listas dan {sorted(x for x in agr | {esperada} if x)}')
    ok('la agrupación de Interior de cada candidatura es la de los códigos de sus listas', marca)

    # programas, vínculos, sin_programa y socios: los de manual.json, y con sentido
    progs = {p['id']: p for p in P}
    marca = len(fallos)
    for c in C:
        x = man.get(c['id'], {})
        esperados = []
        for v in x.get('programas', []):
            fuente = v.get('fuente') or (progs.get(v['programa'], {}).get('url_origen') if v['relacion'] == 'propio' else None)
            esperados.append({'programa': v['programa'], 'papel': v['papel'], 'relacion': v['relacion'], 'fuente': fuente})
        if c['programas'] != esperados:
            mal(f'{c["id"]}: vínculos distintos de los de manual.json')
        if c['sin_programa'] != x.get('sin_programa') or c['socios_boe'] != x.get('socios_boe', []):
            mal(f'{c["id"]}: sin_programa o socios_boe distintos de los de manual.json')
        bases = []
        for v in c['programas']:
            if v['programa'] not in progs:
                mal(f'{c["id"]}: vínculo a un programa que no existe: {v["programa"]}')
                continue
            if v['papel'] not in ('base', 'anexo') or v['relacion'] not in ('propio', 'declarado'):
                mal(f'{c["id"]}: papel o relación desconocidos en {v}')
            if not v.get('fuente'):
                mal(f'{c["id"]}: vínculo a {v["programa"]} sin fuente')
            if v['relacion'] == 'declarado' and v.get('fuente') in (progs[v['programa']]['url_origen'],
                                                                     progs[v['programa']]['url_pdf']):
                mal(f'{c["id"]}: vínculo declarado a {v["programa"]} cuya fuente es el propio programa, no quien lo declara')
            if v['papel'] == 'base':
                bases.append(v['programa'])
        con_texto = [b for b in bases if progs.get(b, {}).get('extractos')]
        s = c['sin_programa']
        if not c['programas'] and not s:
            mal(f'{c["id"]}: ni programas ni sin_programa')
        if con_texto and s:
            mal(f'{c["id"]}: tiene programa base con texto y además sin_programa')
        if not con_texto and not s:
            mal(f'{c["id"]}: sin programa base con texto y sin sin_programa')
        if s and (s.get('estado') not in ESTADOS or not s.get('fuente')):
            mal(f'{c["id"]}: sin_programa con estado desconocido o sin fuente: {s}')
        textos = [t for d in c['denominaciones'] for t in (d['nombre'], d['siglas']) if t]
        for socio in c['socios_boe']:
            if not any(contiene_fichas(t, socio) for t in textos):
                mal(f'{c["id"]}: el socio {socio} no sale, como palabra entera, de su nombre ni de sus siglas en el BOE')
    ok('vínculos, sin_programa y socios son los de manual.json; cada vínculo apunta a un programa que existe y tiene fuente '
       '(la de un declarado no es el propio programa); cada candidatura tiene programa base con texto o sin_programa; '
       'cada socio sale, como palabra entera, del nombre o las siglas del BOE', marca)

    # extractos y choques
    marca = len(fallos)
    cuenta = collections.Counter()
    ids_ext = set()
    with open(D / 'extractos.jsonl', encoding='utf-8') as f:
        for linea in f:
            x = json.loads(linea)
            ids_ext.add(x['id'])
            cuenta[x['partido']] += 1
            if x['partido'] not in progs:
                mal(f'extracto {x["id"]} de un programa que no existe: {x["partido"]}')
    for p in P:
        if cuenta[p['id']] != p['extractos']:
            mal(f'programa {p["id"]}: dice {p["extractos"]} extractos y hay {cuenta[p["id"]]}')
    n_ch = 0
    with open(D / 'choques.jsonl', encoding='utf-8') as f:
        for linea in f:
            x = json.loads(linea)
            n_ch += 1
            if x['extracto'] not in ids_ext:
                mal(f'choque que apunta a un extracto que no existe: {x["extracto"]}')
    ok(f'{len(ids_ext)} extractos y {n_ch} choques, todos de programas que existen; el número de extractos de cada programa cuadra', marca)

    # elección
    marca = len(fallos)
    if E['resultados'] not in ('provisional', 'definitivo'):
        mal(f'eleccion.json: resultados = {E["resultados"]}')
    for camara, h in (('congreso', h2), ('senado', h3)):
        if E['escrutado'][camara] != h['escrutinio']['porcMesasEscrutadas']['pro']:
            mal(f'eleccion.json: el % escrutado del {camara} no es el de Interior')
    if E['fecha_datos'] != max(v['descargado'] for v in fu.values())[:10]:
        mal('eleccion.json: fecha_datos no es la de la última descarga de las fuentes')
    ok(f'eleccion.json: escrutado {E["escrutado"]["congreso"]} % en el Congreso y {E["escrutado"]["senado"]} % en el Senado, '
       f'los de Interior; datos oficiales del {E["fecha_datos"]}, programas del {E["fecha_programas"]}', marca)

    if a.exportacion:
        exp = pathlib.Path(a.exportacion)
        marca = len(fallos)
        for f in ('temas.json', 'extractos.jsonl', 'choques.jsonl'):
            if not filecmp.cmp(exp / f, D / f, shallow=False):
                mal(f'{f} no es copia exacta de la exportación')
        if E['fecha_programas'] != leer_json(exp / 'eleccion.json')['fecha_datos']:
            mal('eleccion.json: fecha_programas no es la fecha de los datos de la exportación')
        ok('temas, extractos y choques son copia exacta de la exportación; fecha_programas es la suya', marca)

    if fallos:
        print(f'\n{len(fallos)} fallos:')
        for x in fallos:
            print('MAL ', x)
        sys.exit(1)
    print('\nTodo cuadra.')


if __name__ == '__main__':
    main()
