"""Comprueba en seco la revisión de un lote de traducción, sin aplicarla.

Uso: python -I pipeline/revdiff.py <eleccion> <lote> [--check]

Lee la revisión (<eleccion>/proceso/trad/revision/<lote>.txt, con el formato de pipeline/trad/revisor.md), la
aplica en memoria sobre la traducción (<eleccion>/proceso/trad/salida/<lote>.txt) y:
- sin --check, enseña el diff de cada extracto corregido, con su nota «# <id>: <motivo>»;
- con --check, valida el lote ya corregido igual que validar_trad.py y comprueba la propia revisión.
No escribe nada. Quien encarga la revisión la lee, y la aplica con aplicar_revision.py.

Errores de la revisión: no está el fichero o está vacío; trae un extracto que no está en el lote o lo trae dos
veces; un extracto corregido no lleva delante su nota «# <id>: …»; «# sin cambios» junto con extractos.
Aviso: un extracto «corregido» que queda igual que la traducción.
Sale con código 1 si hay errores, de la revisión o del lote corregido.
"""
import difflib, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import validar_trad  # noqa: E402
from validar_trad import comprobar, leer  # noqa: E402
from aplicar_revision import escribir, leer_revision  # noqa: E402
from eleccion import argumento  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    TRAD = validar_trad.usar(argumento(__doc__))
    args = [a for a in sys.argv[2:] if a != '--check']
    if len(args) != 1:
        sys.exit(__doc__)
    check = '--check' in sys.argv
    lote = args[0].removesuffix('.txt')
    rev = TRAD / 'revision' / f'{lote}.txt'
    sal = TRAD / 'salida' / f'{lote}.txt'
    err, avi = [], []
    if not rev.exists():
        sys.exit(f'ERROR no está la revisión: {rev}')
    if not sal.exists():
        sys.exit(f'ERROR no está la traducción unida: {sal} (si solo hay partes, pasa antes validar_trad.py)')
    if not rev.read_text(encoding='utf-8').strip():
        err.append('la revisión está vacía: si no hay nada que corregir, tiene que decir «# sin cambios»')

    notas, cambios = leer_revision(rev)
    items = leer(sal)
    pos = {i: k for k, (i, _) in enumerate(items)}
    sin_cambios = any(re.match(r'^# sin cambios\s*$', n) for n in notas)
    if sin_cambios and cambios:
        err.append('dice «# sin cambios» pero trae extractos corregidos')
    # cada «@@@ id» corregido, con su nota justo antes («# id: motivo»)
    lineas = rev.read_text(encoding='utf-8').split('\n')
    motivo = {}
    for k, l in enumerate(lineas):
        if l.startswith('@@@ '):
            i = l[4:].strip()
            j = k - 1
            while j >= 0 and not lineas[j].strip():
                j -= 1
            if j < 0 or not lineas[j].startswith(f'# {i}:'):
                err.append(f'{i}: falta la nota «# {i}: <qué estaba mal>» justo antes del extracto')
            else:
                motivo[i] = lineas[j][len(f'# {i}:'):].strip()
    vistos = set()
    corregido = list(items)
    for i, campos in cambios:
        if i in vistos:
            err.append(f'{i}: la revisión lo trae dos veces')
        vistos.add(i)
        if i not in pos:
            err.append(f'{i}: no está en el lote')
            continue
        antes = items[pos[i]][1]
        if antes == campos:
            avi.append(f'{i}: la corrección deja el extracto igual que la traducción')
        corregido[pos[i]] = (i, campos)
        if not check:
            a = escribir([items[pos[i]]]).split('\n')
            b = escribir([(i, campos)]).split('\n')
            print(f'# {i}: {motivo.get(i, "(sin nota)")}')
            for l in difflib.unified_diff(a, b, 'traducción', 'revisión', n=0, lineterm=''):
                if not l.startswith(('---', '+++')):
                    print(l)
            print()

    if check:
        e2, a2 = comprobar(lote, corregido)
        err += e2
        avi += a2
    for e in err:
        print('ERROR', e)
    for a in avi:
        print('aviso', a)
    print(f'{lote}: revisión en seco, {len(cambios)} extractos corregidos'
          + (' (sin cambios)' if sin_cambios and not cambios else '')
          + f'; {len(err)} errores, {len(avi)} avisos' + ('' if check else ' (con --check se valida el lote corregido)'))
    sys.exit(1 if err else 0)


if __name__ == '__main__':
    main()
