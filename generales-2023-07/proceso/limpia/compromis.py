"""Compromís-Sumar, generales 2023: «12 propostes ×12 ministeris».

El PDF (13 páginas) es una plantilla: en cada página de ministeri se dibuja primero el texto
del ministeri 1 (Educació) y luego se tapa con los rectángulos de fondo antes de escribir el
texto propio. El bruto de pymupdf4llm mezcla las dos capas, así que no se usa: el texto se
reconstruye del PDF quedándose solo con los caracteres que no tapa ningún relleno dibujado
después (el orden de dibujo sale de seqno en get_texttrace/get_drawings).

Estructura de cada página: número del ministeri (cuerpo 21, blanco), nombre del ministeri
(cuerpo 22,7, columna izquierda), números de las 12 propostes (cuerpo 26) y su texto
(cuerpo 10,5 a 11, columna derecha). Cada proposta es un párrafo; se separan por el salto vertical.
"""
import pymupdf

PDF = None


def _lineas(p):
    """Líneas visibles de la página: (y, cuerpo, texto)."""
    fills = [(dr['seqno'], pymupdf.Rect(dr['rect'])) for dr in p.get_drawings()
             if dr.get('fill') is not None]
    lin = {}
    for t in p.get_texttrace():
        if t['type'] == 3:  # texto invisible
            continue
        s = round(t['size'], 1)
        x0 = t['chars'][0][2][0] if t['chars'] else 0
        for i, c in enumerate(t['chars']):
            o = c[2]
            pt = pymupdf.Point(o[0] + 0.5, o[1] - t['size'] * 0.3)
            if any(q > t['seqno'] and r.contains(pt) for q, r in fills):
                continue
            # se ordena por el inicio de cada tramo y, dentro, por el orden del flujo: ordenar
            # por la x de cada letra desordena alguna («supefrície» por «superfície»)
            lin.setdefault((round(o[1]), s), []).append(((x0, i), chr(c[0])))
    out = []
    for (y, s), cs in sorted(lin.items()):
        cs.sort()
        out.append((y, s, ''.join(ch for _, ch in cs).strip()))
    return out


def _une(trozos):
    txt = ''
    for t in trozos:
        t = t.strip()
        if not t:
            continue
        if txt.endswith('-') and t[:1].islower():
            txt = txt[:-1] + t  # «d'Adminis-» + «tracions»
        else:
            txt = f'{txt} {t}' if txt else t
    return txt


def limpiar(lineas):
    d = pymupdf.open(PDF)
    portada = _lineas(d[0])
    grande = [t for _, s, t in portada if s > 60]   # 12 / propostes / ×12 / ministeris
    # Portada: «Programa Electoral 23J» y, en grande, «12 propostes ×12 ministeris».
    out = ['# Programa electoral 23J: ' + ' '.join(grande), '']
    for p in d.pages(1):
        L = _lineas(p)
        num = [t for _, s, t in L if s == 21.0]
        nombre = _une(t for _, s, t in L if s == 22.7)
        n_prop = [t for _, s, t in L if s == 26.0]
        cuerpo = [(y, t) for y, s, t in L if 10 < s < 12]
        props, prev = [], None
        for y, t in cuerpo:
            if prev is None or y - prev > 16:
                props.append([])
            props[-1].append(t)
            prev = y
        assert len(num) == 1 and len(props) == len(n_prop) == 12, (p.number + 1, num, len(props), n_prop)
        assert n_prop == [str(i) for i in range(1, 13)], n_prop
        out += [f'## {num[0]}. {nombre}', '']
        for n, pr in zip(n_prop, props):
            out += [f'{n}. {_une(pr)}', '']
    return out
