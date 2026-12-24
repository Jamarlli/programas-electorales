"""Paso 1 del método de temas: reparte los programas de una elección entre los lectores.

Uso: python -I pipeline/repartir_lectura.py <eleccion> [--palabras 70000] [--semilla N]

- Cada programa entra entero y en un solo lote.
- Un programa de más de --palabras palabras se parte en tramos de capítulos completos (ruta[0]), los menos
  posibles y lo más parejos posible; cada tramo va a un lector distinto. Si un capítulo solo ya pasa del límite,
  va entero en su tramo y se avisa.
- Los programas cortos (y los tramos) se agrupan, en orden aleatorio, hasta unas --palabras palabras por lote.
- Los partidos se anonimizan con códigos p01…pNN al azar; los ids de extracto pasan a ser pNN-<número original>.

Escribe en <eleccion>/proceso/diseno/:
  lectura/lectura-NN.json   {"lote", "partes": [{"partido", "idioma", "desde", "hasta", "tramo", "extractos": [...]}]}
  clave.json                la correspondencia pNN → partido y el reparto (no la ven los lectores)
  semilla.txt               la semilla usada (si no se da, se elige una al azar)

Borra antes las lecturas de un reparto anterior. Solo biblioteca estándar.
"""
import math, random, secrets, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402
from temas_comun import capitulo, diseno, escribir, extractos, idioma, por_partido, sufijo  # noqa: E402


def opciones(argv):
    o = {'palabras': 70000, 'semilla': None}
    i = 2
    while i < len(argv):
        a = argv[i]
        if a in ('--palabras', '--semilla') and i + 1 < len(argv):
            try:
                o[a[2:]] = int(argv[i + 1])
            except ValueError:
                sys.exit(f'{a} necesita un entero')
            i += 2
        else:
            sys.exit(__doc__)
    return o


def capitulos(xs):
    """Tramos contiguos con el mismo ruta[0]: [(nombre, [extractos])]."""
    out = []
    for x in xs:
        c = capitulo(x)
        if out and out[-1][0] == c:
            out[-1][1].append(x)
        else:
            out.append((c, [x]))
    return out


def partir(caps, k):
    """Parte la lista de capítulos en k grupos contiguos minimizando el mayor número de palabras (programación
    dinámica). Devuelve [[capítulos]]."""
    w = [sum(x['palabras'] for x in c[1]) for c in caps]
    n = len(w)
    pre = [0]
    for v in w:
        pre.append(pre[-1] + v)
    INF = float('inf')
    # best[j][i]: mínimo del máximo al partir los i primeros capítulos en j grupos
    best = [[INF] * (n + 1) for _ in range(k + 1)]
    corte = [[0] * (n + 1) for _ in range(k + 1)]
    best[0][0] = 0
    for j in range(1, k + 1):
        for i in range(j, n + 1):
            for m in range(j - 1, i):
                v = max(best[j - 1][m], pre[i] - pre[m])
                if v < best[j][i]:
                    best[j][i], corte[j][i] = v, m
    grupos, i = [], n
    for j in range(k, 0, -1):
        m = corte[j][i]
        grupos.append(caps[m:i])
        i = m
    return grupos[::-1], best[k][n]


def tramos(xs, limite):
    """Un programa → lista de tramos (listas de extractos)."""
    total = sum(x['palabras'] for x in xs)
    if total <= limite:
        return [xs], []
    caps = capitulos(xs)
    avisos = []
    k0 = math.ceil(total / limite)
    if len(caps) < k0:
        avisos.append(f'solo tiene {len(caps)} capítulos para {total} palabras: cada capítulo va en un tramo')
        return [c[1] for c in caps], avisos
    for k in range(k0, len(caps) + 1):
        grupos, mayor = partir(caps, k)
        if mayor <= limite:
            break
    if mayor > limite:
        avisos.append(f'un capítulo pasa de {limite} palabras ({mayor}); va entero en su tramo')
    return [[x for c in g for x in c[1]] for g in grupos], avisos


def main():
    E = argumento(__doc__)
    o = opciones(sys.argv)
    semilla = o['semilla'] if o['semilla'] is not None else secrets.randbelow(10 ** 9)
    rng = random.Random(semilla)
    limite = o['palabras']
    partidos = E.partidos()
    info = {p['id']: p for p in partidos}
    xs = extractos(E)
    grupos = por_partido(xs)
    faltan = [p for p in info if p not in grupos]
    sobran = [p for p in grupos if p not in info]
    if faltan:
        print(f'aviso: partidos de partidos.json sin extractos: {", ".join(faltan)}')
    if sobran:
        sys.exit(f'extractos de partidos que no están en partidos.json: {", ".join(sobran)}')

    # códigos anónimos al azar
    ids = list(grupos)
    rng.shuffle(ids)
    codigo = {p: f'p{i:02d}' for i, p in enumerate(ids, 1)}

    # unidades de lectura: programas enteros o tramos de capítulos
    unidades = []
    for p in sorted(grupos, key=lambda p: codigo[p]):
        ts, avs = tramos(grupos[p], limite)
        for a in avs:
            print(f'aviso: {codigo[p]}: {a}')
        for i, t in enumerate(ts, 1):
            unidades.append({'partido': p, 'tramo': f'{i}/{len(ts)}' if len(ts) > 1 else None, 'extractos': t,
                             'palabras': sum(x['palabras'] for x in t)})

    # agrupar en lotes de hasta `limite` palabras: orden aleatorio y primer hueco que cabe
    rng.shuffle(unidades)
    lotes = []
    for u in unidades:
        for l in lotes:
            if sum(v['palabras'] for v in l) + u['palabras'] <= limite and all(v['partido'] != u['partido'] for v in l):
                l.append(u)
                break
        else:
            lotes.append([u])
    rng.shuffle(lotes)

    d = diseno(E)
    dl = d / 'lectura'
    dl.mkdir(parents=True, exist_ok=True)
    for f in dl.glob('lectura-*.json'):
        f.unlink()
    clave = {'eleccion': E.id, 'semilla': semilla, 'palabras_por_lote': limite,
             'partidos': {codigo[p]: p for p in sorted(grupos, key=lambda p: codigo[p])}, 'lotes': {}}
    for n, l in enumerate(lotes, 1):
        nn = f'{n:02d}'
        partes, resumen = [], []
        for u in l:
            c = codigo[u['partido']]
            ex = []
            for x in u['extractos']:
                y = {'id': f'{c}-{sufijo(x["id"])}', 'tipo': x.get('tipo'), 'ruta': x.get('ruta') or [],
                     'pagina': x.get('pagina'), 'texto': x['texto']}
                if x.get('numero') is not None:
                    y['numero'] = x['numero']
                if x.get('texto_es'):
                    y['texto_es'] = x['texto_es']
                ex.append(y)
            parte = {'partido': c, 'idioma': idioma(info.get(u['partido'], {})),
                     'desde': ex[0]['id'], 'hasta': ex[-1]['id'], 'extractos': ex}
            if u['tramo']:
                parte['tramo'] = u['tramo']
            partes.append(parte)
            resumen.append({'partido': c, 'programa': u['partido'], 'tramo': u['tramo'], 'desde': ex[0]['id'],
                            'hasta': ex[-1]['id'], 'extractos': len(ex), 'palabras': u['palabras']})
        escribir(dl / f'lectura-{nn}.json', {'lote': nn, 'partes': partes})
        clave['lotes'][nn] = resumen
        tot = sum(u['palabras'] for u in l)
        desc = ', '.join(f'{r["partido"]}{" (tramo " + r["tramo"] + ")" if r["tramo"] else ""}: {r["extractos"]} extractos'
                         for r in resumen)
        print(f'lectura-{nn}: {tot} palabras; {desc}')
    escribir(d / 'clave.json', clave)
    (d / 'semilla.txt').write_text(f'{semilla}\n', encoding='utf-8')
    print(f'{len(lotes)} lotes, {len(xs)} extractos, {len(grupos)} programas; semilla {semilla} '
          f'(apuntada en {(d / "semilla.txt").relative_to(E.dir.parent)})')


if __name__ == '__main__':
    main()
