"""Añade a <eleccion>/proceso/trad/<idioma>.json la traducción de programas que entran después, sin rehacer las demás.

Uso: python -I pipeline/trad_anadir.py <eleccion> <lote> <lote>-rutas

Para una elección cuya traducción vino ya junta (la de 2026, de Programas 29N, no trae los lotes) y no se puede volver a
juntar con trad_fusionar.py. Los dos lotes tienen el formato de siempre (trad/lotes y trad/salida), pasan validar_trad.py
sin errores y el de textos está revisado (trad/revision/<lote>.txt).
"""
import json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import validar_trad  # noqa: E402
from validar_trad import comprobar, leer  # noqa: E402
from eleccion import argumento  # noqa: E402


def main():
    TRAD = validar_trad.usar(argumento(__doc__))
    lote, rutas = sys.argv[2:4]
    if not (TRAD / 'revision' / f'{lote}.txt').exists():
        sys.exit(f'{lote}: sin revisar')
    for l in (lote, rutas):
        err, _ = comprobar(l)
        if err:
            sys.exit(f'{l}: {err}')
    destino = TRAD / f"{lote.split('-')[0]}.json"
    d = json.loads(destino.read_text(encoding='utf-8'))
    orig = dict(leer(TRAD / 'lotes' / f'{lote}.txt'))
    for i, c in leer(TRAD / 'salida' / f'{lote}.txt'):
        d['extractos'][i] = {'t': c['t'][0], 'q': dict(zip(orig[i].get('q', []), c.get('q', [])))}
    orig = dict(leer(TRAD / 'lotes' / f'{rutas}.txt'))
    for i, c in leer(TRAD / 'salida' / f'{rutas}.txt'):
        tipo, pid = i.split(':')[:2]
        if tipo == 'titulo':
            d['titulos'][pid] = c['s'][0]
        else:
            d['rutas'].setdefault(pid, {})[orig[i]['s'][0]] = c['s'][0]
    d['lotes'].update({lote: 'revisado', rutas: 'revisado'})
    destino.write_text(json.dumps(d, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    print(f"{destino.name}: {len(d['extractos'])} extractos")


if __name__ == '__main__':
    main()
