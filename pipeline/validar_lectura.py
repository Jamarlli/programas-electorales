"""Paso 2 del método de temas: comprueba la propuesta de un lector contra su lote de lectura.

Uso: python -I pipeline/validar_lectura.py <eleccion> NN

Compara <eleccion>/proceso/diseno/propuestas/propuesta-NN.json con diseno/lectura/lectura-NN.json
(formato en pipeline/temas/INSTRUCCIONES-taxonomia.md, rol «Lector»). Es error:
  - un extracto del lote sin asunto o en dos asuntos; un id que no es del lote o que está en otro programa;
  - un programa del lote que falta en la propuesta, o uno que no es del lote;
  - claves de asunto repetidas o mal formadas (a01, a02… o «presentacion»), asuntos sin nombre o sin extractos;
  - una postura sin pregunta (¿…?), sin postura, con un asunto que no existe, con un extracto de otro programa
    o con una cita que no es literal o no tiene entre 5 y 40 palabras.
Es aviso: «terminos» fuera de 3–10 (salvo en presentacion), nombres de más de 70 caracteres, siglas o nombres de
partido en nombre o descripción, y un programa sin ninguna postura.

Sale con código 0 e imprime OK y un resumen si todo cuadra; si no, con código 1 y la lista de errores.
Solo biblioteca estándar.
"""
import re, sys, pathlib
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402
from temas_comun import diseno, leer, nombres_partido, plano  # noqa: E402

RE_CLAVE = re.compile(r'^(a\d{2,3}|presentacion)$')
CITA_MIN, CITA_MAX, NOMBRE_MAX = 5, 40, 70


def validar(E, nn):
    """Devuelve (errores, avisos, lectura, propuesta)."""
    errores, avisos = [], []
    d = diseno(E)
    lect = leer(d / 'lectura' / f'lectura-{nn}.json')
    rp = d / 'propuestas' / f'propuesta-{nn}.json'
    if not rp.is_file():
        return [f'no existe {rp}'], [], lect, None
    prop = leer(rp)
    if not isinstance(prop, dict):
        return ['la propuesta debe ser un objeto {"lote", "programas"}'], [], lect, None
    if str(prop.get('lote')) != nn:
        errores.append(f'lote {prop.get("lote")!r}, y debería ser "{nn}"')
    progs = prop.get('programas')
    if not isinstance(progs, list):
        return errores + ['programas: falta o no es una lista'], avisos, lect, prop

    partes = {p['partido']: p for p in lect['partes']}
    texto = {x['id']: x for p in lect['partes'] for x in p['extractos']}
    de_quien = {x['id']: p['partido'] for p in lect['partes'] for x in p['extractos']}
    nombres = nombres_partido(E)
    vistos_prog = Counter()

    for pi, pr in enumerate(progs):
        if not isinstance(pr, dict):
            errores.append(f'programas[{pi}]: no es un objeto'); continue
        pid = pr.get('partido')
        vistos_prog[pid] += 1
        if pid not in partes:
            errores.append(f'programas[{pi}]: el partido {pid!r} no está en este lote'); continue
        asuntos = pr.get('asuntos')
        if not isinstance(asuntos, list) or not asuntos:
            errores.append(f'{pid}: sin asuntos'); continue
        claves = Counter()
        uso = Counter()
        for ai, a in enumerate(asuntos):
            if not isinstance(a, dict):
                errores.append(f'{pid}.asuntos[{ai}]: no es un objeto'); continue
            k = a.get('clave')
            donde = f'{pid}:{k}'
            if not isinstance(k, str) or not RE_CLAVE.match(k):
                errores.append(f'{pid}.asuntos[{ai}]: clave inválida {k!r} (a01, a02… o presentacion)')
            claves[k] += 1
            nom = a.get('nombre')
            if not isinstance(nom, str) or not nom.strip():
                errores.append(f'{donde}: sin nombre')
            elif len(nom) > NOMBRE_MAX:
                avisos.append(f'{donde}: nombre de más de {NOMBRE_MAX} caracteres')
            if not isinstance(a.get('descripcion', ''), str):
                errores.append(f'{donde}: descripcion debe ser un texto')
            t = a.get('terminos', [])
            if not isinstance(t, list) or any(not isinstance(v, str) for v in t):
                errores.append(f'{donde}: terminos debe ser una lista de textos')
            elif k != 'presentacion' and not 3 <= len(t) <= 10:
                avisos.append(f'{donde}: {len(t)} términos (deberían ser de 3 a 10)')
            for campo in ('nombre', 'descripcion'):
                v = a.get(campo)
                if isinstance(v, str):
                    for s, r in nombres:
                        if r.search(v):
                            avisos.append(f'{donde}.{campo}: parece nombrar a un partido («{s}»)')
            ids = a.get('ids')
            if not isinstance(ids, list) or not ids:
                errores.append(f'{donde}: sin ids'); continue
            for i in ids:
                if i not in de_quien:
                    errores.append(f'{donde}: el id {i!r} no es de este lote')
                elif de_quien[i] != pid:
                    errores.append(f'{donde}: el id {i} es de otro programa ({de_quien[i]})')
                else:
                    uso[i] += 1
        for k, n in claves.items():
            if n > 1:
                errores.append(f'{pid}: clave de asunto repetida {k!r}')
        propios = [x['id'] for x in partes[pid]['extractos']]
        sin = [i for i in propios if uso[i] == 0]
        dos = [i for i in propios if uso[i] > 1]
        if sin:
            errores.append(f'{pid}: {len(sin)} extractos sin asunto: {sin[:15]}{" …" if len(sin) > 15 else ""}')
        if dos:
            errores.append(f'{pid}: {len(dos)} extractos en más de un asunto: {dos[:15]}{" …" if len(dos) > 15 else ""}')

        posturas = pr.get('posturas', [])
        if not isinstance(posturas, list):
            errores.append(f'{pid}: posturas debe ser una lista'); continue
        if not posturas:
            avisos.append(f'{pid}: ninguna postura')
        validas = set(claves)
        for qi, q in enumerate(posturas):
            donde = f'{pid}.posturas[{qi}]'
            if not isinstance(q, dict):
                errores.append(f'{donde}: no es un objeto'); continue
            p = q.get('pregunta')
            if not isinstance(p, str) or not (p.strip().startswith('¿') and p.strip().endswith('?')):
                errores.append(f'{donde}: la pregunta debe empezar por «¿» y acabar en «?»')
            if not isinstance(q.get('postura'), str) or not q['postura'].strip():
                errores.append(f'{donde}: sin postura')
            if q.get('asunto') not in validas:
                errores.append(f'{donde}: asunto desconocido {q.get("asunto")!r}')
            i = q.get('id')
            if i not in de_quien:
                errores.append(f'{donde}: el id {i!r} no es de este lote'); continue
            if de_quien[i] != pid:
                errores.append(f'{donde}: el id {i} es de otro programa ({de_quien[i]})'); continue
            c = q.get('cita')
            if not isinstance(c, str) or not c.strip():
                errores.append(f'{donde}: sin cita'); continue
            nw = len(c.split())
            if not CITA_MIN <= nw <= CITA_MAX:
                errores.append(f'{donde}: cita de {nw} palabras (entre {CITA_MIN} y {CITA_MAX})')
            x = texto[i]
            if plano(c) not in plano(x.get('texto')) and plano(c) not in plano(x.get('texto_es') or ''):
                errores.append(f'{donde}: la cita no es literal en {i}: «{c[:80]}»')

    for pid in partes:
        if vistos_prog[pid] == 0:
            errores.append(f'{pid}: el programa no está en la propuesta')
        elif vistos_prog[pid] > 1:
            errores.append(f'{pid}: el programa aparece {vistos_prog[pid]} veces en la propuesta')
    return errores, avisos, lect, prop


def main():
    E = argumento(__doc__)
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    nn = sys.argv[2].removeprefix('propuesta-').removeprefix('lectura-').removesuffix('.json')
    errores, avisos, lect, prop = validar(E, nn)
    for a in avisos:
        print('aviso:', a)
    if errores:
        print(f'{len(errores)} errores:')
        for e in errores[:200]:
            print(' -', e)
        if len(errores) > 200:
            print(f' … y {len(errores) - 200} más')
        sys.exit(1)
    res = []
    for pr in prop['programas']:
        n = len(pr['asuntos'])
        ext = sum(len(a['ids']) for a in pr['asuntos'])
        res.append(f'{pr["partido"]}: {ext} extractos en {n} asuntos, {len(pr.get("posturas", []))} posturas')
    print(f'OK: lote {nn}; ' + '; '.join(res))


if __name__ == '__main__':
    main()
