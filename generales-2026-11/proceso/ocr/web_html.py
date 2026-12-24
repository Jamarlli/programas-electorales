"""Saca el texto del programa de una página web guardada a un HTML sencillo, para imprimirlo a PDF con Chromium.
Uso: python3 -I generales-2026-11/proceso/ocr/web_html.py <ahi|upn-pp> <salida.html> <entrada.html>…

ahi: las tres páginas «Mis Compromisos» de ahi-elhierro.es (Defender, Conseguir, Trabajar), con siete compromisos
    numerados cada una. Sin menús, formulario, pie ni cookies.
upn-pp: la sección «Compromisos» de la portada de upn-pp.es, con sus bloques y viñetas. Sin las cartas de Feijóo e
    Ibarrola, la sección «Piénsalo», los candidatos ni las noticias.
El texto no se toca: solo se unen las líneas de un mismo título y las de una misma viñeta.
"""
import html, re, sys

e = html.escape


def lineas(f):
    s = open(f, encoding='utf-8').read()
    s = re.sub(r'(?s)<(script|style)[^>]*>.*?</\1>', '', s)
    s = html.unescape(re.sub(r'<[^>]+>', '\n', s))
    return [re.sub(r'\s+', ' ', l).strip() for l in s.split('\n') if l.strip()]


def ahi(ficheros):
    out = ['<h1>Mis compromisos</h1>']
    for f in ficheros:
        l = lineas(f)
        a = l.index('Instagram') + 1
        l = l[a:l.index('Mis Compromisos', a)]
        k = l.index('1')
        out += [f'<h2>{e(l[0])}</h2>', f'<p>{e(" ".join(l[1:k]))}</p>', '<ol>']
        n, bloques = 1, []
        for x in l[k:]:
            if x == str(n):
                bloques.append([])
                n += 1
            else:
                bloques[-1].append(x)
        assert len(bloques) == 7, (f, len(bloques))
        for b in bloques:
            out.append(f'<li><strong>{e(" ".join(b[:-1]))}</strong> {e(b[-1])}</li>')
        out.append('</ol>')
    return 'es', 'Mis compromisos', out


# saltos de página puestos a mano, para que ninguna viñeta quede sola arriba (la conversión la tomaría por cabecera)
SALTO = {x: ' style="break-before:page"' for x in ('Formar para un futuro mejor', 'Una vivienda que puedas pagar')}


def upn(ficheros):
    l = lineas(ficheros[0])
    a = l.index('COMPROMISOS') + 1
    l = l[a:l.index('02', a)]
    out, viñeta, abierta = ['<h1>Compromisos</h1>'], None, False
    # un título es la línea que no empieza por «•» y a la que sigue una viñeta
    for i, x in enumerate(l):
        if x.startswith('•'):
            if not abierta:
                out.append('<ul>'); abierta = True
            out.append(f'<li>{e(x[1:].strip())}</li>')
        elif i + 1 < len(l) and l[i + 1].startswith('•'):
            if abierta:
                out.append('</ul>'); abierta = False
            out.append(f'<h2{SALTO.get(x, "")}>{e(x)}</h2>')
        else:
            out[-1] = out[-1][:-5] + ' ' + e(x) + '</li>'
    out.append('</ul>')
    return 'es', 'Compromisos', out


lang, titulo, partes = {'ahi': ahi, 'upn-pp': upn}[sys.argv[1]](sys.argv[3:])
open(sys.argv[2], 'w', encoding='utf-8').write(
    f'<!DOCTYPE html><html lang="{lang}"><meta charset="utf-8"><title>{e(titulo)}</title>'
    '<style>body{font:12pt serif;margin:2cm}li{margin:1em 0;break-inside:avoid}</style>\n' + '\n'.join(partes) + '</html>\n')
