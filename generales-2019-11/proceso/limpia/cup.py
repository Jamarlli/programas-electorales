"""Limpieza propia de la «Proposta d'intervenció electoral de la CUP-Per la Ruptura a les eleccions estatals del
10-N» (generales del 10 de noviembre de 2019), en catalán.

No es un programa exhaustivo: la propia nota prèvia lo dice. PDF de 10 páginas: portada (p. 1, el lema
«COMBATEM EL RÈGIM, ESTENEM LA REBEL·LIA» y el subtítulo; «INGOVERNABLES» es imagen), nota prèvia (p. 2), siete
páginas de texto numeradas 1-7 (pp. 3-9) y contraportada sin texto (p. 10). El bruto sale limpio y en orden: no
trae cabeceras, pies ni números de página.

- Título → «# Combatem el règim, estenem la rebel·lia» (el lema de la portada); el subtítulo y la nota prèvia
  quedan como párrafos.
- Los tres títulos rojos («# …» en el bruto) → «## …».
- Las «grans línies d'intervenció política» (a), a), b), c), con la «a)» repetida tal cual en el PDF) y los
  puntos a.-d. de cada eje → medidas «- **…**», en la columna 0 (el bruto sangra los de los ejes 1-3).
- Los ejes numerados del tercer capítulo («1. AUTODETERMINACIÓ I AMNISTIA…», «1. EN DEFENSA DELS DRETS SOCIALS»
  —el PDF repite el 1—, «2. SALVEM EL PLANETA…», «3. FEMINISME…», «4. FEM FORA LA MÀFIA!») → «### N. …» con su
  arranque en negrita, en minúsculas; el resto del párrafo del eje queda como párrafo debajo. En los dos primeros
  la negrita acaba en «;» y «:», y el título conserva esa puntuación para que el párrafo, que sigue en
  minúscula, no se pegue al título.
- Los dos párrafos sangrados bajo la medida d. del eje 1 («Erradiquem el racisme…», «Destaquem el paper…»)
  quedan como párrafos normales.
- Arreglos de la conversión: espacio antes de puntuación tras la negrita («** ,»), la negrita de un punto
  suelto («**.**»), «d’ **estendre», y «aprofitantse» (en el PDF «aprofitant-» + «se» a final de línea).
"""
import re

TITULO = '# Combatem el règim, estenem la rebel·lia'


def eje(s):
    """«**1. AUTODETERMINACIÓ I AMNISTIA, per …** ; compromís…» → título + párrafo."""
    m = re.match(r'^\*\*(\d+)\. (.+?)\*\*\s*([;:]?)\s*(.*)$', s)
    num, neg, punt, resto = m.groups()
    neg = neg.strip()
    # mayúsculas del arranque a minúsculas, salvo la inicial
    caps = re.match(r'^([^a-zà-ÿ]+?)(?=,\s*[a-z]|$)', neg)
    lema = caps.group(1)
    neg = lema[0] + lema[1:].lower() + neg[len(lema):]
    return [f'### {num}. {neg}{punt}', '', resto]


def limpiar(lineas):
    out = []
    for l in lineas:
        s = l.strip()
        if not s:
            out.append('')
            continue
        if s == 'COMBATEM EL RÈGIM, ESTENEM LA REBEL·LIA':
            out.append(TITULO)
            continue
        s = re.sub(r'\*\* ([,;:.])', r'**\1', s)
        s = s.replace(' **.**', '.').replace('d’ **estendre', 'd’**estendre')
        s = s.replace('aprofitantse', 'aprofitant-se')
        if s.startswith('# '):
            out.append('#' + s)
            continue
        if re.match(r'^\*\*\d+\. ', s):
            out.extend(eje(s))
            continue
        out.append(s)
    return out
