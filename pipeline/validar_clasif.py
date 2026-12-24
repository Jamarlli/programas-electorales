"""Comprueba un fichero de clasificación contra su lote y la taxonomía.

Uso: python -I pipeline/validar_clasif.py <eleccion> <NN> [--dir <carpeta>]
Compara <eleccion>/proceso/clasif/lote-NN.json con <eleccion>/proceso/lotes/lote-NN.json y con la taxonomía de
esa elección (<eleccion>/proceso/taxonomia.json).
Con --dir (relativa a <eleccion>/proceso/, por ejemplo diseno/piloto), lee <carpeta>/lotes/ y <carpeta>/clasif/:
son los lotes del piloto que escribe muestra.py.
Sale con código 1 y lista los errores si algo no cuadra.
"""
import json, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402

E = argumento(__doc__)
base = E.proceso
if len(sys.argv) == 5 and sys.argv[3] == '--dir':
    base = E.proceso / sys.argv[4]
    del sys.argv[3:]
if len(sys.argv) != 3:
    sys.exit(__doc__)
nn = sys.argv[2].removeprefix('lote-').removesuffix('.json')
tax = json.loads((E.proceso / 'taxonomia.json').read_text(encoding='utf-8'))
lote = json.loads((base / 'lotes' / f'lote-{nn}.json').read_text(encoding='utf-8'))
try:
    cl = json.loads((base / 'clasif' / f'lote-{nn}.json').read_text(encoding='utf-8'))
except Exception as e:
    print('JSON inválido:', e); sys.exit(1)

subtemas = {s['id'] for b in tax['bloques'] for s in b['subtemas']}
ejes = {e['id']: {p['id'] for p in e['posiciones']} for e in tax['ejes']}
errores = []
ids_lote = [f['id'] for f in lote]
ids_cl = [c.get('id') for c in cl]
faltan = [i for i in ids_lote if i not in ids_cl]
sobran = [i for i in ids_cl if i not in ids_lote]
dup = sorted({i for i in ids_cl if ids_cl.count(i) > 1})
if faltan: errores.append(f'faltan {len(faltan)} ids: {faltan[:10]}')
if sobran: errores.append(f'ids que no son del lote: {sobran[:10]}')
if dup: errores.append(f'ids duplicados: {dup[:10]}')
for c in cl:
    i = c.get('id')
    if c.get('subtema') not in subtemas:
        errores.append(f'{i}: subtema desconocido {c.get("subtema")!r}')
    for s in c.get('otros', []):
        if s not in subtemas:
            errores.append(f'{i}: subtema secundario desconocido {s!r}')
    if len(c.get('otros', [])) > 2:
        errores.append(f'{i}: más de 2 subtemas secundarios')
    t = c.get('titular', '')
    if not t or len(t.split()) > 14:
        errores.append(f'{i}: titular vacío o de más de 14 palabras')
    for e in c.get('ejes', []):
        if e.get('eje') not in ejes:
            errores.append(f'{i}: eje desconocido {e.get("eje")!r}')
        elif e.get('posicion') not in ejes[e['eje']]:
            errores.append(f'{i}: posición {e.get("posicion")!r} no existe en {e["eje"]}')
if errores:
    print(f'{len(errores)} errores'); print('\n'.join(errores[:60])); sys.exit(1)
print(f'OK: {len(cl)} extractos clasificados')
