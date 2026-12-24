"""Limpieza propia del programa de ERC «Tornarem més forts» (generales del 10 de noviembre de 2019, en catalán).

Estructura del PDF (124 págs.): portada en imagen («Tornarem més forts / Programa electoral / Eleccions
a les Corts espanyoles 10 novembre 2019»), índice (págs. 2-4), «Presentació», «I. Compromís amb la
llibertat» (13 compromisos numerados), «II. Tornarem més forts, tornarem més fortes» (apartados 1-4 con
un subtítulo cada uno y líneas de actuación numeradas) y «III. Enfortim-nos per guanyar la República»,
con siete bloques numerados («1. Monarquia o República»…). Cada bloque tiene «A) Superem…»
(diagnóstico en apartados) y «B) Construïm…» (ámbitos en mayúsculas, con ejes numerados y medidas en
viñetas bajo «Propostes per a la República Catalana:» y «Mentrestant, mesures que presentarem al
Congrés i al Senat:»).
- Partes I-III y «Presentació» -> ##; bloques 1-7 y apartados 1-4 de la parte II -> ###; A)/B) y
  subtítulos de la parte II -> ####; apartados de A) y ámbitos de B) -> #####; «Propostes…» y
  «Mentrestant…» -> ######.
- La cabecera de página («programa eleccions generals 2019 / Esquerra Republicana») y los números de
  página ya los quita la conversión.
"""
import re

TITULO = '# Tornarem més forts'


def sin_marcas(s):
    s = re.sub(r'</?(?:u|mark)>', '', re.sub(r'^#+\s*', '', s)).replace('**', '')
    return re.sub(r'\s+', ' ', s).strip()


PROPIOS = (('república catalana', 'República Catalana'), ('república', 'República'),
           ('catalunya', 'Catalunya'), ('espanya', 'Espanya'), ('congrés', 'Congrés'),
           ('senat', 'Senat'), ('estat', 'Estat'))


def minusculas(t):
    """Título en mayúsculas -> mayúscula inicial y nombres propios."""
    m = re.match(r'^((?:\d+|[IV]+)\.\s+|[AB]\)\s+)?(.*)$', t)
    pre, resto = m.group(1) or '', m.group(2).lower()
    for a, b in PROPIOS:
        resto = re.sub(r'\b' + a + r'\b', b, resto)
    return pre + resto[0].upper() + resto[1:]


def limpiar(lineas):
    # 1) portada + índice: todo lo anterior a «PRESENTACIÓ»
    ini = next(i for i, l in enumerate(lineas) if l.startswith('#') and 'PRESENTACIÓ' in l)
    lineas = lineas[ini:]

    out = []
    parte = None  # 'I', 'II', 'III'
    for l in lineas:
        s = l.strip()
        # dos de estos epígrafes salen de la conversión como un párrafo en negrita (págs. 120 y 122)
        if s.startswith('**Mentrestant, mesures que presentarem'):
            s = '###### ' + s
        m = re.match(r'^(#+)\s', s)
        if m:
            t = sin_marcas(s)
            n = len(m.group(1))
            mayus = not re.search(r'[a-zà-ú]', t)
            if mayus:
                t = minusculas(t)
            if t == 'Presentació':
                nivel = 2
            elif re.match(r'^[IV]+\. ', t):
                nivel = 2
                parte = t.split('.')[0]
            elif re.match(r'^\d+\. ', t):  # bloques 1-7 de la parte III y apartados 1-4 de la parte II
                nivel = 3
            elif re.match(r'^[AB]\) ', t):
                nivel = 4
            elif t.startswith('Propostes per a la República Catalana') or t.startswith('Mentrestant, mesures'):
                nivel = 6
            elif t == 'Tornarem. I tornarem més forts.':  # lema de cierre de la introducción de la parte III
                out.append('**' + t + '**'); continue
            elif parte == 'II':
                nivel = 4
            elif t == 'Acumulem forces per avançar cap a la República Catalana':
                nivel = 3
            else:
                assert n == 5, s
                nivel = 5
            out.append('#' * nivel + ' ' + t); continue
        # viñetas «•» que la conversión no reconoce y subviñetas «➢»
        l = re.sub(r'^• ', '- ', l)
        l = re.sub(r'^\s+- ➢ ', '  - ', l)  # subpuntos (pág. 79)
        l = re.sub(r'^- ➢ ', '- ', l)  # «➢» al nivel de las demás viñetas (pág. 33): medidas
        # resaltados del PDF
        l = re.sub(r'</?mark>', '', l)
        out.append(l)

    # 2) viñeta partida en dos por la conversión (pág. 86): «…de base tecnològica** amb la» + «- creació…»
    i = next(i for i, l in enumerate(out) if l.rstrip().endswith('base tecnològica** amb la'))
    j = i + 1
    while not out[j].strip():
        j += 1
    assert out[j].startswith('- creació de nous vivers'), out[j][:40]
    out[i] = out[i].rstrip() + ' ' + out[j][2:]
    del out[i + 1:j + 1]

    text = '\n'.join(out)
    # espacio que la conversión mete entre el cierre de negrita y la puntuación: «**…** ,»
    text = re.sub(r'\*\* ([,.;:])', r'**\1', text)
    # puntuación suelta en negrita o cursiva: « **,**», « **.**», « **_._**», « _._»
    text = re.sub(r' (?:\*\*_|_|\*\*)([,.])(?:_\*\*|_|\*\*)(?=\s|$)', r'\1', text, flags=re.M)
    return [TITULO, ''] + text.split('\n')
