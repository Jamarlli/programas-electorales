"""Construye los ficheros de una elección a partir de sus fuentes, de manual.json y de la exportación de sus programas.

Uso: python scripts/construir.py <ruta de la exportación> [--eleccion generales-2026-11]

La exportación es la de Programas 29N (2026) o la de pipeline/exportar.py (<eleccion>/proceso/exportar). Los resultados
salen de Interior (provisionales) o de la Junta Electoral Central (definitivos), según manual.json o, si no lo dice, según
los ficheros que haya en fuentes/.
"""
import argparse
import collections
import pathlib
import shutil

import jec
from comun import (catalogo, codigos_posibles, escribir_json, fallo, fuente_resultados, leer_boe, leer_json, mas_repetido,
                   mismo_territorio, plano, reglas_casado)

RAIZ = pathlib.Path(__file__).resolve().parent.parent


def agrupar(listas):
    grupos = collections.OrderedDict()
    for l in listas:
        grupos.setdefault(l['clave'], []).append(l)
    return grupos


# ---------------------------------------------------------------- Interior

def casar(listas_circ, cod, P, manual_casado, circ, camara):
    """Busca la única lista del BOE de esa circunscripción que corresponde a un código de Interior."""
    m = manual_casado.get((camara, plano(circ), cod))
    if m:
        hits = [l for l in listas_circ if l['literal'] == m]
        if len(hits) != 1:
            fallo(f'casado manual {camara} {circ} {cod}: {len(hits)} listas')
        return hits[0]
    for r in reglas_casado(P[cod]):
        hits = [l for l in listas_circ if r(l)]
        if len(hits) == 1:
            return hits[0]
        if len(hits) > 1:
            fallo(f'{camara} {circ} código {cod}: varias listas {[h["literal"] for h in hits]}')
    fallo(f'{camara} {circ} código {cod} ({P[cod]["siglas"]} | {P[cod]["nombre"]}): sin lista en el BOE')


def resultados(F, listas, M):
    C = leer_json(F / 'interior-candidaturas.json')
    P2, P3 = catalogo(C, 2, M), catalogo(C, 3, M)
    manual_casado = {(x['camara'], plano(x['circunscripcion']), x['codigo']): x['literal'] for x in M['casado_interior']}
    for l in listas:
        l['codigo_interior'] = l['votos'] = l['escanos'] = None
        l['agrupaciones_posibles'] = set()
    cong = [l for l in listas if l['camara'] == 'congreso']
    sen = [l for l in listas if l['camara'] == 'senado']

    h2 = leer_json(F / 'interior-congreso.json')
    for m in h2['mapa']:
        lc = [l for l in cong if mismo_territorio(l['circunscripcion'], m['nombre'])]
        if not lc:
            fallo(f'provincia de Interior sin listas en el BOE: {m["nombre"]}')
        for p in m['escrutinio']['partidos']:
            l = casar(lc, p['codigo'], P2, manual_casado, m['nombre'], 'congreso')
            if l['codigo_interior'] is not None:
                fallo(f'lista casada dos veces: {l["circunscripcion"]} {l["literal"]}')
            l['codigo_interior'], l['votos'], l['escanos'] = p['codigo'], p['votos']['pro'], p['cargos']['pro']

    h3 = leer_json(F / 'interior-senado-circunscripciones.json')
    for m in h3['mapa']:
        ls = [l for l in sen if mismo_territorio(l['circunscripcion'], m['nombre'])]
        if not ls:
            fallo(f'circunscripción de Interior sin listas en el BOE: {m["nombre"]}')
        for p in m['escrutinio']['partidos']:
            l = casar(ls, p['codigo'], P3, manual_casado, m['nombre'], 'senado')
            if l['codigo_interior'] is not None:
                fallo(f'lista casada dos veces: {l["circunscripcion"]} {l["literal"]}')
            l['codigo_interior'], l['escanos'] = p['codigo'], p['cargos']['pro']
        # Interior da las tres primeras candidaturas de cada circunscripción (alguna, con 0) y reparte
        # todos los escaños: el resto de listas de la circunscripción tiene 0 senadores.
        for l in ls:
            if l['escanos'] is None:
                l['escanos'] = 0
    # Senado sin senadores: el código, solo si el catálogo de Interior da uno y solo uno con esas siglas y nombre.
    # Si da varios, el código queda sin saber, pero la agrupación sí se sabe cuando todos son de la misma.
    for l in sen:
        if l['codigo_interior'] is None:
            hits = codigos_posibles(P3, l)
            if len(hits) == 1:
                l['codigo_interior'] = hits[0]
            else:
                l['agrupaciones_posibles'] = {P3[k]['agrupacion'] for k in hits}
    return P2, P3, h2, leer_json(F / 'interior-senado.json')


# ---------------------------------------------------------------- programas

def programas(exp, M):
    partidos = leer_json(exp / 'partidos.json')
    avisos = collections.defaultdict(list)
    for a in M['avisos_programas']:
        avisos[a['programa']].append(a['aviso'])
    publicacion = {x['programa']: x['publicacion'] for x in M['publicacion_programas']['excepciones']}
    out = []
    for p in partidos:
        # regla de manual.json: «publicado» solo si la copia es de la web oficial del partido
        pub = 'publicado' if p['tipo_fuente'].startswith('oficial') else 'sin-copia-oficial'
        out.append({
            'id': p['id'], 'titulo': p['titulo'], 'corto': p['corto'], 'idioma': p['idioma'],
            'publicacion': publicacion.get(p['id'], pub),
            'url_pdf': p['url_pdf'], 'url_origen': p['fuente'], 'origen': p['tipo_fuente'], 'paginas': p['paginas'],
            'fecha_descarga': p['fecha_descarga'], 'extractos': p['extractos'], 'avisos': avisos.get(p['id'], []),
            # la web de Programas 29N en el idioma del programa; cada extracto, en #/e/<id>
            'url_web': p['url_web'],
        })
    for x in M['programas_sin_texto']:
        out.append({
            'id': x['id'], 'titulo': x['titulo'], 'corto': x['corto'], 'idioma': x['idioma'],
            'publicacion': x['publicacion'], 'url_pdf': x['url_pdf'], 'url_origen': x['url_origen'], 'origen': None,
            'paginas': x['paginas'], 'fecha_descarga': None, 'extractos': 0, 'avisos': avisos.get(x['id'], []),
            'url_web': None,
        })
    ids = {p['id'] for p in out}
    if set(avisos) - ids or set(publicacion) - ids:
        fallo(f'avisos o publicación de programas que no existen: {(set(avisos) | set(publicacion)) - ids}')
    return out


# ---------------------------------------------------------------- candidaturas

def candidaturas(grupos, M, progs, P2, P3):
    """P2 y P3, los catálogos de Interior; None si los resultados son de la Junta Electoral Central."""
    por_clave = {plano(x['siglas']): x for x in M['candidaturas']}
    if len(por_clave) != len(M['candidaturas']):
        fallo('siglas repetidas en manual.json candidaturas')
    if set(por_clave) != set(grupos):
        fallo(f'manual.json y BOE no casan. Solo en BOE: {sorted(set(grupos) - set(por_clave))}; '
              f'solo en manual: {sorted(set(por_clave) - set(grupos))}')
    url = {p['id']: p['url_origen'] for p in progs}
    out = []
    for clave, ls in grupos.items():
        x = por_clave[clave]
        vinculos = []
        for v in x.get('programas', []):
            if v['programa'] not in url:
                fallo(f'{x["id"]}: programa {v["programa"]} no existe')
            fuente = v.get('fuente')
            # un programa propio se justifica con el propio documento; uno declarado, solo con una fuente que lo diga;
            # el estatal del partido en una federación suya, o el de un socio de una coalición, con la decisión de
            # ponerlo y una nota que lo cuente
            if not fuente and v['relacion'] == 'propio':
                fuente = url[v['programa']]
            if not fuente:
                fallo(f'{x["id"]}: vínculo {v["relacion"]} a {v["programa"]} sin fuente en manual.json')
            vinculos.append({'programa': v['programa'], 'papel': v['papel'], 'relacion': v['relacion'], 'fuente': fuente,
                             **({'nota': v['nota']} if 'nota' in v else {})})
        propios = [v['programa'] for v in vinculos if v['papel'] == 'base' and v['relacion'] == 'propio']
        if propios and propios[0] != x['id']:
            fallo(f'{x["id"]}: su programa propio es {propios[0]}; la candidatura debe llevar ese id')
        cuenta = collections.Counter((l['nombre'], l['siglas']) for l in ls)
        denominaciones = [{'nombre': n, 'siglas': s, 'listas': k}
                          for (n, s), k in sorted(cuenta.items(), key=lambda kv: (-kv[1], kv[0][0], kv[0][1] or ''))]
        listas = [{'camara': l['camara'], 'circunscripcion': l['circunscripcion'], 'literal_boe': l['literal'],
                   'codigo_interior': l['codigo_interior'], 'votos': l['votos'], 'escanos': l['escanos']}
                  for l in sorted(ls, key=lambda l: (l['camara'] != 'congreso', l['orden']))]
        agr = {}
        for camara, P in (('congreso', P2), ('senado', P3)):
            if P is None:
                agr[camara] = None
                continue
            lcam = [l for l in ls if l['camara'] == camara]
            a = {P[l['codigo_interior']]['agrupacion'] for l in lcam if l['codigo_interior']}
            a |= set().union(*(l['agrupaciones_posibles'] for l in lcam))
            if len(a) > 1:
                fallo(f'{x["id"]}: varias agrupaciones de Interior en {camara}: {sorted(a, key=int)}')
            agr[camara] = a.pop() if a else None
        # la formación con que la JEC suma sus votos al Congreso (el PSdeG, en la del PSOE)
        jec_ = {l['agrupacion_jec'] for l in ls if l.get('agrupacion_jec')}
        if len(jec_) > 1:
            fallo(f'{x["id"]}: la JEC la suma en varias formaciones: {sorted(jec_)}')
        lc = [l for l in ls if l['camara'] == 'congreso']
        lsen = [l for l in ls if l['camara'] == 'senado']
        res = {
            'diputados': sum(l['escanos'] or 0 for l in lc) if lc else None,
            'votos_congreso': sum(l['votos'] or 0 for l in lc) if lc else None,
            'senadores': sum(l['escanos'] or 0 for l in lsen) if lsen else None,
        }
        out.append({
            'id': x['id'],
            'nombre': mas_repetido([l['nombre'] for l in ls]),
            'siglas': mas_repetido([l['siglas'] for l in ls]),
            'denominaciones': denominaciones,
            'agrupacion_interior': agr,
            **({} if P2 else {'agrupacion_jec': jec_.pop() if jec_ else None}),
            'socios_boe': x.get('socios_boe', []),
            'programas': vinculos,
            'sin_programa': x.get('sin_programa'),
            'resultados': res,
            'listas': listas,
        })
    return sorted(out, key=lambda c: c['id'])


# ---------------------------------------------------------------- elección

def eleccion(M, F, exp, h2, h3):
    fu = leer_json(F / 'fuentes.json')
    x = leer_json(exp / 'eleccion.json')
    if x['id'] != M['eleccion']['id']:
        fallo(f'la exportación es de {x["id"]}, no de {M["eleccion"]["id"]}')
    e = {'id': x['id'], 'nombre': x['nombre'], 'tipo': M['eleccion']['tipo'], 'fecha': x['fecha'],
         'legislatura': x['legislatura'], 'camaras': M['eleccion']['camaras']}
    if h2:
        # Interior marca cada dato con «pro» (provisional) y «def» (definitivo); este repo usa el provisional
        e['resultados'] = 'provisional'
        e['escrutado'] = {'congreso': h2['escrutinio']['porcMesasEscrutadas']['pro'],
                          'senado': h3['escrutinio']['porcMesasEscrutadas']['pro']}
        e['fecha_escrutinio'] = {'congreso': h2['escrutinio']['fecha']['pro'], 'senado': h3['escrutinio']['fecha']['pro']}
    else:
        # los de la JEC son los del escrutinio general: no hay % escrutado ni hora
        e['resultados'] = 'definitivo'
        e['fuente_resultados'] = 'Junta Electoral Central'
        e['escrutado'] = {'congreso': None, 'senado': None}
        e['fecha_escrutinio'] = {'congreso': None, 'senado': None}
    e['fuentes'] = [{'archivo': k, 'url': v['url'], 'descripcion': v['descripcion'], 'descargado': v['descargado']}
                    for k, v in fu.items()]
    # dos fechas: la de los datos oficiales (BOE e Interior, la última descarga) y la de la búsqueda de programas
    # (la de la exportación de Programas 29N): de esta salen programas, estados de sin_programa y avisos
    e['fecha_datos'] = max(v['descargado'] for v in fu.values())[:10]
    e['fecha_programas'] = x['fecha_datos']
    e['fuente'] = M['fuente']
    # la web de Programas 29N, donde cada extracto tiene su enlace (#/e/<id>)
    e['web'] = x['web']
    return e


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('exportacion', help='carpeta con la exportación de los programas de la elección')
    ap.add_argument('--eleccion', default='generales-2026-11')
    a = ap.parse_args()
    exp = pathlib.Path(a.exportacion)
    D = RAIZ / a.eleccion
    F = D / 'fuentes'
    M = leer_json(D / 'manual.json')

    listas, _ = leer_boe(F, M)
    for i, l in enumerate(listas):
        l['orden'] = i
    grupos = agrupar(listas)
    if len(grupos) != M['misma_candidatura']['total']:
        fallo(f'salen {len(grupos)} candidaturas y manual.json dice {M["misma_candidatura"]["total"]}')
    if fuente_resultados(F, M) == 'jec':
        jec.resultados(F, listas, M)
        P2 = P3 = h2 = h3 = None
    else:
        P2, P3, h2, h3 = resultados(F, listas, M)
    progs = programas(exp, M)
    cands = candidaturas(grupos, M, progs, P2, P3)

    escribir_json(D / 'eleccion.json', eleccion(M, F, exp, h2, h3))
    escribir_json(D / 'candidaturas.json', cands)
    escribir_json(D / 'programas.json', progs)
    for f in ('temas.json', 'extractos.jsonl', 'choques.jsonl'):
        shutil.copyfile(exp / f, D / f)
    print(f'{len(cands)} candidaturas, {len(listas)} listas proclamadas '
          f'({sum(l["camara"] == "congreso" for l in listas)} Congreso, {sum(l["camara"] == "senado" for l in listas)} Senado), '
          f'{len(progs)} programas')


if __name__ == '__main__':
    main()
