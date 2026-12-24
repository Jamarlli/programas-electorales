"""Paso 5 del método de temas: compara los dos diseños independientes de la taxonomía.

Uso: python -I pipeline/compara_taxonomias.py <eleccion> A B

Lee diseno/taxonomia-A.json y diseno/taxonomia-B.json (o las rutas que se den, si acaban en .json) y
diseno/anonimo/asuntos.json, que da el número de extractos de cada asunto. Todo se mide en extractos: un asunto
pesa lo que sus extractos.

Escribe diseno/diff-AB.md (con las letras dadas) con:
  - el acuerdo: qué parte de los extractos cae en el mismo sitio en A y en B (cada subtema de un diseño se empareja
    con el del otro que más extractos suyos recoge), lo mismo por bloques, y el índice de Rand ajustado;
  - las parejas de subtemas que se corresponden (cada uno recoge la mayoría de los extractos del otro);
  - los subtemas que solo están en uno, con adónde van sus extractos en el otro;
  - los asuntos que cada diseño puso en un sitio distinto, de más a menos extractos;
  - los asuntos que faltan en algún diseño o están en dos subtemas.
Imprime el resumen del acuerdo. Solo biblioteca estándar.
"""
import pathlib, sys
from collections import Counter, defaultdict
from math import comb

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402
from temas_comun import diseno, leer  # noqa: E402


def cargar(E, x):
    r = pathlib.Path(x) if x.endswith('.json') else diseno(E) / f'taxonomia-{x}.json'
    t = leer(r)
    sub, blo, nombre, dup = {}, {}, {}, []
    for b in t.get('bloques', []):
        nombre[b['id']] = b.get('nombre', '')
        for s in b.get('subtemas', []):
            nombre[s['id']] = s.get('nombre', '')
            for k in s.get('asuntos', []) or []:
                if k in sub:
                    dup.append(k)
                sub[k] = s['id']
                blo[k] = b['id']
    return r, sub, blo, nombre, dup


def ari(pares, n):
    """Índice de Rand ajustado a partir de {(a, b): peso}."""
    if n < 2:
        return 1.0
    fa, fb = Counter(), Counter()
    for (a, b), w in pares.items():
        fa[a] += w; fb[b] += w
    s_ij = sum(comb(w, 2) for w in pares.values())
    s_a = sum(comb(w, 2) for w in fa.values())
    s_b = sum(comb(w, 2) for w in fb.values())
    esp = s_a * s_b / comb(n, 2)
    mx = (s_a + s_b) / 2
    return 1.0 if mx == esp else (s_ij - esp) / (mx - esp)


def emparejar(pares):
    """Para cada grupo de la izquierda, el de la derecha que más peso suyo recoge; y el acuerdo así medido."""
    por = defaultdict(Counter)
    for (a, b), w in pares.items():
        por[a][b] += w
    mejor = {a: c.most_common(1)[0][0] for a, c in por.items()}
    acuerdo = sum(c[mejor[a]] for a, c in por.items())
    return mejor, acuerdo, por


def pct(a, b):
    return f'{100 * a / b:.1f} %' if b else '—'


def main():
    E = argumento(__doc__)
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    la, lb = sys.argv[2], sys.argv[3]
    ta, tb = (la if not la.endswith('.json') else 'A'), (lb if not lb.endswith('.json') else 'B')
    ra, sa, ba, na, da = cargar(E, la)
    rb, sb, bb, nb, db = cargar(E, lb)
    asu = leer(diseno(E) / 'anonimo' / 'asuntos.json')
    asu = {x['clave']: x for x in (asu['asuntos'] if isinstance(asu, dict) else asu)}

    comunes = [k for k in asu if k in sa and k in sb]
    n = sum(asu[k]['n'] for k in comunes)
    ps, pb = Counter(), Counter()
    for k in comunes:
        ps[(sa[k], sb[k])] += asu[k]['n']
        pb[(ba[k], bb[k])] += asu[k]['n']
    ab, acu_ab, por_ab = emparejar(ps)
    ba_, acu_ba, por_ba = emparejar(Counter({(b, a): w for (a, b), w in ps.items()}))
    _, acu_b_ab, _ = emparejar(pb)
    _, acu_b_ba, _ = emparejar(Counter({(b, a): w for (a, b), w in pb.items()}))
    tam_a, tam_b = Counter(), Counter()
    for (a, b), w in ps.items():
        tam_a[a] += w; tam_b[b] += w
    parejas = sorted([(a, b) for a, b in ab.items() if ba_.get(b) == a], key=lambda p: -ps[p])
    en_pareja_a = {a for a, _ in parejas}
    en_pareja_b = {b for _, b in parejas}
    indice = ari(ps, n)

    L = [f'# Comparación de las taxonomías {ta} y {tb} ({E.id})', '',
         f'- {ta}: `{ra.name}`, {len(set(ba.values()))} bloques, {len(set(sa.values()))} subtemas con asuntos.',
         f'- {tb}: `{rb.name}`, {len(set(bb.values()))} bloques, {len(set(sb.values()))} subtemas con asuntos.',
         f'- Asuntos: {len(asu)} ({sum(x["n"] for x in asu.values())} extractos); en los dos diseños: {len(comunes)} ({n} extractos).',
         '', '## Acuerdo (en extractos)', '',
         '| Medida | Valor |', '|---|---|',
         f'| Extractos en el mismo sitio, emparejando cada subtema de {ta} con el de {tb} que más recoge | {pct(acu_ab, n)} |',
         f'| Lo mismo, de {tb} a {ta} | {pct(acu_ba, n)} |',
         f'| Extractos en el mismo bloque ({ta}→{tb} / {tb}→{ta}) | {pct(acu_b_ab, n)} / {pct(acu_b_ba, n)} |',
         f'| Índice de Rand ajustado por subtemas (1 = iguales, 0 = como al azar) | {indice:.3f} |',
         f'| Parejas de subtemas que se corresponden | {len(parejas)} |', '']

    L += ['## Parejas de subtemas', '',
          f'Cada subtema de la pareja recoge la mayoría relativa de los extractos del otro.', '',
          f'| {ta} | {tb} | Extractos en los dos | % de {ta} | % de {tb} |', '|---|---|---|---|---|']
    for a, b in parejas:
        L.append(f'| `{a}` {na.get(a, "")} | `{b}` {nb.get(b, "")} | {ps[(a, b)]} | {pct(ps[(a, b)], tam_a[a])} | {pct(ps[(a, b)], tam_b[b])} |')

    def solo(lado, nom, tam, por, en_pareja, otro_nom):
        out = [f'## Subtemas que solo están en {lado}', '',
               f'Sin pareja en el otro diseño. Entre paréntesis, adónde van sus extractos.', '']
        filas = [s for s in tam if s not in en_pareja]
        if not filas:
            return out + ['Ninguno.', '']
        for s in sorted(filas, key=lambda s: -tam[s]):
            dest = ', '.join(f'`{b}` {otro_nom.get(b, "")} {w}' for b, w in por[s].most_common(4))
            out.append(f'- `{s}` {nom.get(s, "")}: {tam[s]} extractos ({dest})')
        return out + ['']

    L += solo(ta, na, tam_a, por_ab, en_pareja_a, nb)
    L += solo(tb, nb, tam_b, por_ba, en_pareja_b, na)

    L += ['## Asuntos colocados distinto', '',
          f'Asuntos cuyo subtema en {tb} no es la pareja (o el emparejado) de su subtema en {ta}.', '',
          f'| Asunto | Nombre | Extractos | {ta} | {tb} |', '|---|---|---|---|---|']
    distintos = [k for k in comunes if ab.get(sa[k]) != sb[k] or ba_.get(sb[k]) != sa[k]]
    for k in sorted(distintos, key=lambda k: (-asu[k]['n'], k)):
        L.append(f'| `{k}` | {asu[k]["nombre"]} | {asu[k]["n"]} | `{sa[k]}` | `{sb[k]}` |')
    if not distintos:
        L.append('| — | — | — | — | — |')
    L.append('')

    falta_a = [k for k in asu if k not in sa]
    falta_b = [k for k in asu if k not in sb]
    raros_a = [k for k in sa if k not in asu]
    raros_b = [k for k in sb if k not in asu]
    if falta_a or falta_b or da or db or raros_a or raros_b:
        L += ['## Problemas de cobertura', '']
        for t, xs in ((f'Asuntos que faltan en {ta}', falta_a), (f'Asuntos que faltan en {tb}', falta_b),
                      (f'Asuntos en dos subtemas de {ta}', da), (f'Asuntos en dos subtemas de {tb}', db),
                      (f'Asuntos desconocidos en {ta}', raros_a), (f'Asuntos desconocidos en {tb}', raros_b)):
            if xs:
                L.append(f'- {t} ({len(xs)}): ' + ', '.join(f'`{k}`' for k in xs[:40]) + (' …' if len(xs) > 40 else ''))
        L.append('')

    out = diseno(E) / f'diff-{ta}{tb}.md'
    out.write_text('\n'.join(L), encoding='utf-8')
    print(f'{ta}→{tb} {pct(acu_ab, n)}, {tb}→{ta} {pct(acu_ba, n)}, ARI {indice:.3f}, {len(parejas)} parejas, '
          f'{len(distintos)} asuntos colocados distinto; escrito {out.relative_to(E.dir.parent)}')


if __name__ == '__main__':
    main()
