"""Reparte los extractos en lotes para clasificarlos.

Uso: python -I pipeline/lotes.py <eleccion> <n_lotes>

Lee <eleccion>/proceso/extractos.json y escribe <eleccion>/proceso/lotes/lote-NN.json, con un número de palabras
parecido en cada lote. En 2026 fueron 45 lotes para 10.264 extractos (unos 230 por lote).
"""
import json, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402

E = argumento(__doc__)
if len(sys.argv) != 3:
    sys.exit(__doc__)
src, out, n = E.proceso / 'extractos.json', E.proceso / 'lotes', int(sys.argv[2])
d = json.loads(src.read_text(encoding='utf-8'))
out.mkdir(parents=True, exist_ok=True)
total = sum(f['palabras'] for f in d)
objetivo = total / n
lotes, actual, acum = [], [], 0
for f in d:
    actual.append({k: f[k] for k in ('id', 'partido', 'tipo', 'numero', 'ruta', 'texto')})
    acum += f['palabras']
    if acum >= objetivo * (len(lotes) + 1) and len(lotes) < n - 1:
        lotes.append(actual)
        actual = []
if actual:
    lotes.append(actual)
for i, l in enumerate(lotes, 1):
    (out / f'lote-{i:02d}.json').write_text(json.dumps(l, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'lote-{i:02d}: {len(l)} extractos, {l[0]["id"]} … {l[-1]["id"]}')
