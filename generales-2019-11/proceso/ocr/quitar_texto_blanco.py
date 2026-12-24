"""Quita de un PDF el texto pintado en blanco que no se ve (por ejemplo, una versión anterior que se quedó debajo).

Uso: python3 -I generales-2019-11/proceso/ocr/quitar_texto_blanco.py <entrada.pdf> <salida.pdf> [páginas]

Recorre el contenido de cada página (y de sus Form XObjects) siguiendo el color de relleno, y borra las
operaciones de texto (Tj, TJ, ', ") que se pintan con relleno blanco. Solo cambia las páginas en las que,
al renderizarlas a 100 ppp con pymupdf, la página sin ese texto se ve exactamente igual que la original:
si quitarlo cambia algo visible (texto blanco sobre fondo de color), la página se deja como estaba y se avisa.
Sin [páginas] mira todas; con ellas (p. ej. «5,6,9»), solo esas.
"""
import os, sys, subprocess, json, pathlib, tempfile
import pikepdf

TEXTO = {'Tj', 'TJ', "'", '"'}


def blanco(vals, n):
    try:
        v = [float(x) for x in vals]
    except (TypeError, ValueError):
        return False
    if n == 4 or len(v) == 4:
        return all(abs(x) < 1e-6 for x in v)
    return len(v) in (1, 3) and all(abs(x - 1) < 1e-6 for x in v)


def espacio(nombre, res):
    """Devuelve 'gray', 'rgb', 'cmyk' o None (Separation, DeviceN, Pattern, Indexed…: el 1 no es blanco)."""
    base = {'/DeviceGray': 'gray', '/DeviceRGB': 'rgb', '/DeviceCMYK': 'cmyk'}
    n = str(nombre)
    if n in base:
        return base[n]
    try:
        cs = res.ColorSpace[n]
    except (AttributeError, KeyError, TypeError):
        return None
    if isinstance(cs, pikepdf.Name):
        return base.get(str(cs))
    if isinstance(cs, pikepdf.Array) and str(cs[0]) == '/ICCBased':
        return {1: 'gray', 3: 'rgb', 4: 'cmyk'}.get(int(cs[1].get('/N', 0)))
    return None


def limpiar(stream_owner, pdf, vistos):
    ops = pikepdf.parse_content_stream(stream_owner)
    res = stream_owner.get('/Resources')
    out, pila, fill, quitados = [], [], None, 0
    ncomp, esp = 1, 'gray'
    for operands, op in ops:
        o = str(op)
        if o == 'q':
            pila.append((fill, ncomp, esp))
        elif o == 'Q':
            if pila:
                fill, ncomp, esp = pila.pop()
        elif o == 'g':
            fill, ncomp, esp = list(operands), 1, 'gray'
        elif o == 'rg':
            fill, ncomp, esp = list(operands), 3, 'rgb'
        elif o == 'k':
            fill, ncomp, esp = list(operands), 4, 'cmyk'
        elif o == 'cs':
            fill, esp = None, espacio(operands[0], res)
        elif o in ('sc', 'scn'):
            nums = [x for x in operands if not isinstance(x, pikepdf.Name)]
            fill, ncomp = (nums, len(nums)) if esp else (None, 0)
        elif o == 'Do':
            pass
        if o in TEXTO and fill is not None and blanco(fill, ncomp):
            quitados += 1
            continue
        out.append((operands, op))
    return out, quitados


def tratar_xobjects(res, pdf, vistos):
    n = 0
    if res is None or '/XObject' not in res:
        return 0
    for _, xo in res.XObject.items():
        if xo.objgen in vistos or xo.get('/Subtype') != '/Form':
            continue
        vistos.add(xo.objgen)
        nuevos, q = limpiar(xo, pdf, vistos)
        if q:
            xo.write(pikepdf.unparse_content_stream(nuevos))
            n += q
        n += tratar_xobjects(xo.get('/Resources'), pdf, vistos)
    return n


def main():
    ent, sal = sys.argv[1], sys.argv[2]
    pdf = pikepdf.open(ent)
    sel = None
    if len(sys.argv) > 3:
        sel = {int(x) for x in sys.argv[3].split(',')}
    with tempfile.TemporaryDirectory() as tmp:
        cand = pathlib.Path(tmp) / 'cand.pdf'
        cambios = {}
        for i, page in enumerate(pdf.pages, 1):
            if sel and i not in sel:
                continue
            nuevos, q = limpiar(page, pdf, set())
            q2 = 0
            if q:
                page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(nuevos))
            q2 = tratar_xobjects(page.get('/Resources'), pdf, set())
            if q or q2:
                cambios[i] = q + q2
        pdf.save(cand)
        # comparar renderizados: original y candidato
        # pikepdf está en el Python del sistema (el de ocrmypdf) y pymupdf en el del pipeline (PY_PYMUPDF)
        py = os.environ.get('PY_PYMUPDF', 'python3')
        r = subprocess.run([py, '-I', '-c', COMPARA, ent, str(cand), json.dumps(sorted(cambios))],
                           capture_output=True, text=True, check=True)
        iguales = set(json.loads(r.stdout))
        orig = pikepdf.open(ent)
        cand_pdf = pikepdf.open(cand)
        final = pikepdf.open(ent)
        for i in sorted(cambios):
            if i in iguales:
                final.pages[i - 1] = cand_pdf.pages[i - 1]
                print(f'p. {i}: quitadas {cambios[i]} operaciones de texto blanco (se ve igual)')
            else:
                print(f'p. {i}: AVISO: quitar el texto blanco cambia lo que se ve; se deja como estaba')
        final.save(sal)
        print(sal)


COMPARA = r'''
import sys, json, pymupdf
a, b, pags = pymupdf.open(sys.argv[1]), pymupdf.open(sys.argv[2]), json.loads(sys.argv[3])
ok = []
for i in pags:
    pa, pb = a[i-1].get_pixmap(dpi=100), b[i-1].get_pixmap(dpi=100)
    if pa.samples == pb.samples:
        ok.append(i)
print(json.dumps(ok))
'''

main()
