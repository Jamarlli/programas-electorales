"""Prepara la revisión de ejes de contraste: para cada eje, los extractos candidatos.

Un extracto es candidato si:
- su subtema principal o uno secundario está entre los subtemas del eje;
- su texto contiene alguna palabra clave del eje;
- o ya marcaba posición en ese eje.

Uso: python -I pipeline/ejes_candidatos.py <eleccion> <n_grupos> [--partidos a,b,c] [--ejes x,y] [--desde N]
Escribe <eleccion>/proceso/ejes/candidatos-NN.json (reparto equilibrado de ejes por grupos).
Con --partidos solo entran extractos de esos partidos y los grupos se numeran desde N
(para revisar partidos nuevos sin tocar los grupos ya revisados).
Con --ejes solo entran esos ejes (para revisar ejes nuevos en todos los partidos).

Los subtemas y la expresión regular de cada eje están en <eleccion>/proceso/ejes/filtros.json:
    {"<eje>": {"subtemas": ["<subtema>", …], "patron": "<regex>"}, …}
con los mismos ejes que la taxonomía de la elección. Los de 2026 están en pipeline/ejes/filtros.generales-2026-11.json.
"""
import json, re, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402

E = argumento(__doc__)
n = int(sys.argv[2])
args = sys.argv[3:]
solo = set(args[args.index('--partidos') + 1].split(',')) if '--partidos' in args else None
sel = set(args[args.index('--ejes') + 1].split(',')) if '--ejes' in args else None
desde = int(args[args.index('--desde') + 1]) if '--desde' in args else 1
assert (solo is None and sel is None) == (desde == 1), 'usa --partidos o --ejes junto con --desde'
data = E.proceso

_f = data / 'ejes' / 'filtros.json'
if not _f.exists():
    sys.exit(f'falta {_f}: los filtros de candidatos de cada eje (ver pipeline/ejes/filtros.generales-2026-11.json)')
CFG = {k: (v['subtemas'], v['patron']) for k, v in json.loads(_f.read_text(encoding='utf-8')).items()}


def main():
    tax = json.loads((data / 'taxonomia.json').read_text(encoding='utf-8'))
    ejes = {e['id']: e for e in tax['ejes']}
    assert set(ejes) == set(CFG), set(ejes) ^ set(CFG)
    ext = {f['id']: f for f in json.loads((data / 'extractos.json').read_text(encoding='utf-8'))}
    cl = {c['id']: c for c in json.loads((data / 'clasificacion.json').read_text(encoding='utf-8'))}
    paquetes = []
    for eid, (subs, rx) in CFG.items():
        if sel is not None and eid not in sel:
            continue
        r = re.compile(rx)
        cands = []
        for i, f in ext.items():
            if solo is not None and f['partido'] not in solo:
                continue
            c = cl[i]
            marcado = any(x['eje'] == eid for x in c['ejes'])
            if marcado or c['subtema'] in subs or set(c['otros']) & set(subs) or r.search(f['texto']):
                cands.append({'id': i, 'partido': f['partido'], 'titular': c['titular'],
                              'marca_actual': [x['posicion'] for x in c['ejes'] if x['eje'] == eid],
                              'texto': f['texto']})
        e = ejes[eid]
        paquetes.append({'eje': eid, 'pregunta': e['pregunta'], 'posiciones': e['posiciones'],
                         'n': len(cands), 'palabras': sum(len(x['texto'].split()) for x in cands), 'candidatos': cands})
    # reparto por palabras (codicioso)
    grupos = [[] for _ in range(n)]
    for p in sorted(paquetes, key=lambda p: -p['palabras']):
        min(grupos, key=lambda g: sum(x['palabras'] for x in g)).append(p)
    out = data / 'ejes'
    out.mkdir(exist_ok=True)
    for k, g in enumerate(grupos, desde):
        assert desde == 1 or not (out / f'candidatos-{k:02d}.json').exists(), f'ya existe candidatos-{k:02d}.json'
        (out / f'candidatos-{k:02d}.json').write_text(json.dumps(g, ensure_ascii=False, indent=1), encoding='utf-8')
        print(f'grupo {k:02d}: {len(g)} ejes, {sum(p["n"] for p in g)} candidatos, {sum(p["palabras"] for p in g)} palabras:',
              ', '.join(f'{p["eje"]}({p["n"]})' for p in g))


main()
