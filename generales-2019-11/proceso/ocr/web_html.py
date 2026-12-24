"""Saca el texto del programa de una página web guardada a un HTML sencillo, para imprimirlo a PDF con Chromium.
Uso: python3 -I generales-2019-11/proceso/ocr/web_html.py <cs|teruel> <entrada.html> <salida.html>

cs: ciudadanos-cs.org/programa-electoral. Solo el bloque de propuestas (.corporate--propuestas-page-content--content):
    título de la página, los diez bloques (I-X), sus apartados (h3) y las medidas numeradas (ol, con su número
    de inicio) con sus sublistas. Sin menús, pie, botones «Mostrar/Ocultar información» ni cookies.
teruel: teruelexiste.info/programa-electoral-teruel-existe/. Solo el texto de la entrada (.entry-content):
    título, párrafos, encabezados y listas, en su orden. Sin menús, pie, imágenes, el vídeo ni el tuit incrustado.
"""
import html, re, sys
from bs4 import BeautifulSoup

e = html.escape
t = lambda el: re.sub(r'\s+', ' ', el.get_text('')).strip()


def lista(el):
    """ol/ul -> HTML, con el número de inicio de las ol y las sublistas dentro de su punto.
    En la web de Cs algunas sublistas cuelgan de la lista y no de su punto: van con el punto anterior."""
    tag = el.name
    start = f' start="{e(el["start"])}"' if tag == 'ol' and el.get('start') else ''
    items = []
    for li in el.find_all(['li', 'ul', 'ol'], recursive=False):
        if li.name != 'li':
            items[-1] = items[-1].removesuffix('</li>') + lista(li) + '</li>'
            continue
        subs = li.find_all(['ul', 'ol'])
        for s in subs:
            s.extract()
        h4 = li.find('h4')
        sp = h4.find('span', class_='p') if h4 else None
        if sp:
            sp.extract()
            txt = f'<strong>{e(t(h4))}</strong> {e(t(sp))}'
        elif h4:
            txt = f'<strong>{e(t(h4))}</strong>' if t(h4) else ''
        else:
            txt = e(t(li))
        items.append(f'<li>{txt}' + ''.join(lista(s) for s in subs) + '</li>')
    return f'<{tag}{start}>' + ''.join(items) + f'</{tag}>'


def cs(s):
    raiz = s.select_one('.corporate--propuestas-page-content--content')
    head = raiz.select_one('.header')
    partes = [f'<h1>{e(t(head.select_one(".regular")))}</h1>', f'<p class="lema">{e(t(head.select_one(".small")))}</p>']
    for p in raiz.select('.propuestas > .propuesta'):
        partes.append(f'<h2>{e(t(p.select_one(".pre-titulo")))}. {e(t(p.select_one(".titulo")))}</h2>')
        for c in p.select_one('.co-apply-generic-styles-t3-with-p').children:
            if not getattr(c, 'name', None):
                assert not str(c).strip(), repr(str(c))
                continue
            if c.name == 'h3':
                partes.append(f'<h3>{e(t(c))}</h3>')
            elif c.name in ('ol', 'ul'):
                partes.append(lista(c))
            else:
                raise SystemExit(f'cs: elemento inesperado {c.name}')
    titulo = 'Programa electoral. Elecciones Generales 2019 - 10N · Ciudadanos'
    url = 'https://www.ciudadanos-cs.org/programa-electoral'
    aviso = (f'Documento generado a partir de una página web: el programa de Ciudadanos para el 10N se publicó como '
             f'página web ({url}); este PDF reproduce literalmente y en su orden el texto de la copia descargada el '
             f'21 de diciembre de 2026, sin el menú, el pie, los botones ni el aviso de cookies.')
    return titulo, aviso, partes, 'es'


def teruel(s):
    partes = [f'<h1>{e(t(s.select_one("h1.entry-title")))}</h1>']
    c = s.select_one('.entry-content .container') or s.select_one('.entry-content')
    for x in c.children:
        if not getattr(x, 'name', None):
            continue
        if x.name in ('figure', 'iframe', 'script', 'blockquote', 'style'):
            continue
        if x.name == 'p':
            if t(x):
                partes.append(f'<p>{e(t(x))}</p>')
        elif x.name in ('h2', 'h3', 'h4'):
            partes.append(f'<h3>{e(t(x))}</h3>')
        elif x.name in ('ul', 'ol'):
            partes.append(lista(x))
        else:
            raise SystemExit(f'teruel: elemento inesperado {x.name}')
    titulo = 'Programa electoral Teruel Existe · 10N'
    url = 'https://teruelexiste.info/programa-electoral-teruel-existe/'
    aviso = (f'Documento generado a partir de una página web: el programa de Teruel Existe para el 10N se publicó como '
             f'entrada de su web ({url}, 2 de noviembre de 2019); este PDF reproduce literalmente y en su orden el texto '
             f'de la copia descargada el 21 de diciembre de 2026, sin el menú, el pie, las imágenes, el vídeo ni el tuit incrustado.')
    return titulo, aviso, partes, 'es'


def main():
    cfg, entrada, salida = sys.argv[1:]
    s = BeautifulSoup(open(entrada, encoding='utf-8').read(), 'html.parser')
    titulo, aviso, partes, lang = {'cs': cs, 'teruel': teruel}[cfg](s)
    assert len(partes) > 5, 'no se ha encontrado el programa en la página'
    doc = f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{e(titulo)}</title>
<style>
@page {{ size: A4; margin: 22mm 20mm; }}
body {{ font-family: 'DejaVu Serif', Georgia, serif; font-size: 11pt; line-height: 1.4; color: #111; }}
.aviso {{ font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 9pt; border: 1px solid #999; padding: 6px 10px; margin-bottom: 18px; background: #f3f3f3; }}
h1 {{ font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 22pt; margin: 0 0 6px; }}
.lema {{ font-size: 13pt; margin: 0 0 18px; }}
h2 {{ font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 15pt; margin: 22px 0 6px; break-after: avoid; }}
h3 {{ font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 12.5pt; margin: 16px 0 6px; break-after: avoid; }}
p {{ margin: 6px 0; }} ol, ul {{ padding-left: 26px; }} li {{ margin: 4px 0; }}
</style></head><body><p class="aviso">{e(aviso)}</p>
{chr(10).join(partes)}
</body></html>'''
    open(salida, 'w', encoding='utf-8', newline='\n').write(doc)
    print(salida, len(partes), 'bloques')


main()
