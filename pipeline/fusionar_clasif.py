"""Une la clasificación por lotes en <eleccion>/proceso/clasificacion.json, con los ids actuales.

Cada entrada guarda la huella (partido + texto) del extracto. Si se vuelve a trocear un
programa y los ids cambian, exportar.py la recupera por la huella.
También aplica las correcciones de subtema decididas al revisar las notas de los lotes, que están en
<eleccion>/proceso/clasif/correcciones.json (opcional): {"<subtema>": ["<id de los lotes>", …]}.
Las de 2026 (que estaban en el código de Programas 29N) están en pipeline/clasificacion/correcciones.generales-2026-11.json:
para rehacer el clasificacion.json de 2026, se copia a generales-2026-11/proceso/clasif/correcciones.json.

Uso: python -I pipeline/fusionar_clasif.py <eleccion>
"""
import json, re, sys, hashlib, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402

E = argumento(__doc__)
data = E.proceso

# Correcciones tras revisar las notas «SIN ENCAJE» (ids de los lotes)
_f = data / 'clasif' / 'correcciones.json'
CORRECCIONES = json.loads(_f.read_text(encoding='utf-8')) if _f.exists() else {}


def huella(partido, texto):
    return hashlib.sha1((partido + '\x00' + re.sub(r'\s+', ' ', texto).strip()).encode('utf-8')).hexdigest()


def main():
    por_huella = {}
    for lote in sorted((data / 'lotes').glob('lote-*.json')):
        textos = {f['id']: (f['partido'], f['texto']) for f in json.loads(lote.read_text(encoding='utf-8'))}
        cf = data / 'clasif' / lote.name
        if not cf.exists():
            print(f'{lote.name}: aún sin clasificar')
            continue
        for c in json.loads(cf.read_text(encoding='utf-8')):
            for sub, ids in CORRECCIONES.items():
                if c['id'] in ids:
                    c['otros'] = [x for x in c.get('otros', []) if x != sub]
                    c['subtema'] = sub
            por_huella[huella(*textos[c['id']])] = c

    extractos = json.loads((data / 'extractos.json').read_text(encoding='utf-8'))
    out, faltan = [], []
    for f in extractos:
        h = huella(f['partido'], f['texto'])
        c = por_huella.get(h)
        if not c:
            faltan.append(f['id'])
            continue
        out.append({'id': f['id'], 'huella': h, 'subtema': c['subtema'], 'otros': c.get('otros', []),
                    'titular': c['titular'], 'ejes': c.get('ejes', []), 'nota': c.get('nota', '')})
    (data / 'clasificacion.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f'{len(out)} clasificados; sin clasificación: {faltan}')


main()
