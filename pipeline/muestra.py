"""Paso 7 del método de temas: saca la muestra del piloto y la reparte en lotes de clasificación.

Uso: python -I pipeline/muestra.py <eleccion> [--fraccion 0.1] [--minimo 40] [--semilla N] [--lotes 2]
                                   [--salida diseno/piloto]

De cada programa toma max(--minimo, fracción de sus extractos, redondeando hacia arriba), sin pasar de los que
tiene. La muestra se estratifica por capítulo (ruta[0]): cada capítulo aporta en proporción a sus extractos (por
restos mayores) y dentro de cada capítulo se elige al azar con la semilla (si no se da, una al azar).

Escribe en <eleccion>/proceso/<salida>/ (por defecto diseno/piloto/):
  lotes/lote-NN.json  con el formato de <eleccion>/proceso/lotes/ que lee pipeline/clasificacion/INSTRUCCIONES.md
                      (id, partido, tipo, numero, ruta, texto), en el orden del programa y con un número de
                      palabras parecido en cada lote; la salida del clasificador va en <salida>/clasif/lote-NN.json
                      y se comprueba con: python -I pipeline/validar_clasif.py <eleccion> NN --dir <salida>
  muestra.json        los parámetros, la semilla y los ids elegidos por programa y capítulo
Borra antes los lotes de una muestra anterior en la misma salida. Para la segunda vuelta del piloto, usa otra
semilla y otra salida (por ejemplo diseno/piloto-2). Solo biblioteca estándar.
"""
import math, random, secrets, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402
from temas_comun import capitulo, escribir, extractos, por_partido  # noqa: E402

CAMPOS = ('id', 'partido', 'tipo', 'numero', 'ruta', 'texto')


def opciones(argv):
    o = {'fraccion': 0.1, 'minimo': 40, 'semilla': None, 'lotes': 2, 'salida': 'diseno/piloto'}
    tipos = {'fraccion': float, 'minimo': int, 'semilla': int, 'lotes': int, 'salida': str}
    i = 2
    while i < len(argv):
        k = argv[i][2:] if argv[i].startswith('--') else None
        if k in tipos and i + 1 < len(argv):
            try:
                o[k] = tipos[k](argv[i + 1])
            except ValueError:
                sys.exit(f'--{k}: valor inválido {argv[i + 1]!r}')
            i += 2
        else:
            sys.exit(__doc__)
    if not 0 < o['fraccion'] <= 1 or o['minimo'] < 0 or o['lotes'] < 1:
        sys.exit('--fraccion entre 0 y 1, --minimo ≥ 0 y --lotes ≥ 1')
    return o


def reparto(tam, total):
    """Restos mayores: {capítulo: n} que suma `total`, proporcional a `tam` y sin pasar de cada tamaño."""
    n = sum(tam.values())
    cuota = {c: total * v / n for c, v in tam.items()}
    asig = {c: min(tam[c], math.floor(q)) for c, q in cuota.items()}
    resto = total - sum(asig.values())
    orden = sorted(tam, key=lambda c: (-(cuota[c] - math.floor(cuota[c])), -tam[c]))
    while resto > 0:
        movido = False
        for c in orden:
            if resto and asig[c] < tam[c]:
                asig[c] += 1; resto -= 1; movido = True
        if not movido:
            break
    return asig


def main():
    E = argumento(__doc__)
    o = opciones(sys.argv)
    semilla = o['semilla'] if o['semilla'] is not None else secrets.randbelow(10 ** 9)
    xs = extractos(E)
    grupos = por_partido(xs)
    elegidos, detalle = [], {}
    for p, ex in grupos.items():
        rng = random.Random(f'muestra:{semilla}:{p}')
        objetivo = min(len(ex), max(o['minimo'], math.ceil(o['fraccion'] * len(ex))))
        caps = {}
        for x in ex:
            caps.setdefault(capitulo(x), []).append(x)
        asig = reparto({c: len(v) for c, v in caps.items()}, objetivo)
        ids = set()
        detalle[p] = {'extractos': len(ex), 'muestra': objetivo, 'capitulos': {}}
        for c, v in caps.items():
            sel = rng.sample(v, asig[c]) if asig[c] else []
            ids |= {x['id'] for x in sel}
            detalle[p]['capitulos'][c] = {'extractos': len(v), 'muestra': asig[c], 'ids': sorted(x['id'] for x in sel)}
        elegidos += [x for x in ex if x['id'] in ids]

    salida = E.proceso / o['salida']
    dl = salida / 'lotes'
    dl.mkdir(parents=True, exist_ok=True)
    for f in dl.glob('lote-*.json'):
        f.unlink()
    total = sum(x['palabras'] for x in elegidos)
    lotes, actual, acum = [], [], 0
    for x in elegidos:
        actual.append({k: x.get(k) for k in CAMPOS})
        acum += x['palabras']
        if acum >= total / o['lotes'] * (len(lotes) + 1) and len(lotes) < o['lotes'] - 1:
            lotes.append(actual); actual = []
    if actual:
        lotes.append(actual)
    for i, l in enumerate(lotes, 1):
        escribir(dl / f'lote-{i:02d}.json', l)
        print(f'lote-{i:02d}: {len(l)} extractos, {l[0]["id"]} … {l[-1]["id"]}')
    escribir(salida / 'muestra.json', {'eleccion': E.id, 'semilla': semilla, 'fraccion': o['fraccion'],
                                       'minimo': o['minimo'], 'lotes': len(lotes), 'extractos': len(elegidos),
                                       'programas': detalle})
    for p, v in detalle.items():
        print(f'  {p}: {v["muestra"]} de {v["extractos"]} ({100 * v["muestra"] / v["extractos"]:.1f} %), '
              f'{sum(1 for c in v["capitulos"].values() if c["muestra"])} de {len(v["capitulos"])} capítulos')
    print(f'{len(elegidos)} extractos en {len(lotes)} lotes; semilla {semilla}; en {salida.relative_to(E.dir.parent)}')


if __name__ == '__main__':
    main()
