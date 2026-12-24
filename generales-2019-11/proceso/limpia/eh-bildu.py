"""Limpieza propia de los compromisos de EH Bildu para las generales del 10 de noviembre de 2019.

De las nueve páginas solo hay imágenes, y su texto en la página de SlideShare. El programa sale de su
transcripción, proceso/ocr/eh-bildu.html, y no del bruto, que le añadiría errores de conversión.

- El documento junta dos: «Compromiso político de EH Bildu» (pp. 1-3) y «Compromiso social de EH Bildu» (pp. 4-9).
  Cada portada pasa a «##» y sus títulos interiores a «###» y «####», en minúsculas normales. El título general
  («Compromisos de EH Bildu») es nuestro: el documento no lleva uno común.
- Son medidas las viñetas del compromiso político y cada párrafo de los apartados del social. Los párrafos de
  entrada son exposición. La lista de leyes que derogar va como subpuntos.
- Se unen los párrafos cortados por el salto de página. El lema y las palabras de las portadas no se copian.
"""
import html, pathlib, re

TITULOS = {
    'COMPROMISO POLÍTICO DE EH BILDU': '## Compromiso político de EH Bildu',
    'COMPROMISO CON LA CIUDADANÍA COMPROMISO CON EUSKAL HERRIA':
        '### Compromiso con la ciudadanía, compromiso con Euskal Herria',
    'COMPROMISO SOCIAL DE EH BILDU': '## Compromiso social de EH Bildu',
    'AGENDA SOCIAL COMPROMISO SOCIAL CON LA CIUDADANÍA': '### Agenda social: compromiso social con la ciudadanía',
}


def limpiar(lineas):
    origen = pathlib.Path(__file__).resolve().parents[1] / 'ocr' / 'eh-bildu.html'
    out, apartado = ['# Compromisos de EH Bildu'], False
    for tag, texto in re.findall(r'<(h\d|p)>(.*?)</\1>', origen.read_text(encoding='utf-8'), re.S):
        t = html.unescape(re.sub(r'</?b>', '**', texto))
        if tag != 'p':
            out.append(TITULOS.get(t, '#### ' + t))
            apartado = tag == 'h3'
        elif t.startswith(('+ ', 'UN PASO MÁS.')):
            continue
        elif t.startswith('• '):
            out.append(('  - ' if apartado else '- ') + t[2:])
        elif t[0].islower() or t.startswith('Vasco y Navarro de Relaciones'):
            out[-1] += ' ' + t
        else:
            out.append(('- ' if apartado else '') + t)
    return '\n\n'.join(out).split('\n')
