"""Limpieza propia del programa de En Común-Unidas Podemos para las generales del 10 de noviembre de 2019
(«Conta con nós», 124 páginas, en gallego).

Estructura del PDF:
- p. 1 portada «CONTA CON NÓS» / «Programa Electoral» / «#galiciaencomún» / «Eleccións Xerais Novembro 2019»
  → «# Conta con nós» (se quita el resto de la portada); pp. 2-3 índice (se quita).
- «INTRODUCIÓN» (pp. 4-6) → «## Introdución», con tres apartados («Unha alternativa en común para recuperar o
  futuro», «Non son promesas, son feitos», «Temos futuro») → «###». Acaba con el lema «CONTA CON NÓS», que se
  deja como párrafo.
- Cuatro capítulos «1.0 A XENTE NO CENTRO DAS POLÍTICAS.» + subtítulo, etc. → «##» con el título del índice, que
  junta los dos en minúsculas normales («1.0 A xente no centro das políticas: emprego, protección…»). Cada uno
  abre con unas páginas de exposición (párrafos).
- Apartados «1.1» … «4.4»: el número y el título salen en el bruto como «# **1.1**» + línea aparte, como
  «**1.2** Título» o como «###### Título» → «### 1.1 Título», con el título del cuerpo.
- 850 medidas numeradas «01 ▶ Arranque en negrita.» … «850 ▶ …» → «N. **Arranque.** texto». El bruto a veces
  las pone como título («###### **56 ▶ …**»), deja la negrita fuera del número («57 **▶** …») o parte el número
  («3 **71 ▶**» = 371, «7 **42 ▶**» = 742). Se comprueba que salen todas, en orden.
- Los párrafos que siguen a una medida dentro de su apartado son de esa medida (van detrás de ella, sin
  número): se pegan como línea de continuación, para que la medida sea un solo extracto. Las viñetas «→» (y la
  «e» que el bruto saca en lugar de la flecha en la medida 180) son subpuntos «  - ».
- La conversión pierde la primera línea de 18 páginas (y la última de la p. 39). Tres son el arranque de las
  medidas 286, 728 y 834 (REPONER; lo que sigue en el bruto es su continuación o sus viñetas); las demás, la continuación del párrafo de la página anterior (FIN). Se
  reponen con el texto del PDF.
- Cabeceras y pies («En Común - Unidas Podemos · Programa Electoral…», «Conta con nós», números de página) no
  llegan al bruto.
"""
import re
from clean import plain

TITULO = '# Conta con nós'

CAPITULOS = {
    '1.0': '1.0 A xente no centro das políticas: emprego, protección, servizos públicos e benestar como dereitos '
           'cidadáns básicos',
    '2.0': '2.0 Transformar o modelo produtivo: máis riqueza e mellor repartida, avanzando na transición enerxética',
    '3.0': '3.0 Máis democracia reforzando os dereitos e as liberdades',
    '4.0': '4.0 Reformar o modelo de Estado',
}
# subtítulos de los capítulos (ya van en el título del índice)
SUBTITULOS = (
    'Emprego, protección, servizos públicos e benestar como dereitos cidadáns básicos',
    'Máis riqueza e mellor repartida, avanzando na transición enerxética',
    'Reforzando os dereitos e as liberdades',
)
INTRO = ('Unha alternativa en común para recuperar o futuro', 'Non son promesas, son feitos', 'Temos futuro')

# arranques de medida que la conversión perdió (primera línea de página), con el texto del PDF
# (va delante de la línea del bruto que empieza así)
REPONER = {
    'da Lei Reguladora de Facendas Locais, artigo 72.4':  # p. 39 (última línea)
        '**286 ▶ Consideración de vivenda baleira.** Modificación do Real Decreto Lei 2/2004, do Texto Refundido',
    '**729 ▶ Ampliación do CIS Carmen Avendaño**':  # p. 104
        '**728 ▶ Achegamento de presos galegos** a penais de Galicia.',
    '**→** Baixar o imposto de matriculación':  # p. 120
        '**834 ▶ Medidas fiscais para o cambio de modelo ecolóxico.**',
}
# primera línea de página que la conversión perdió, continuación del párrafo anterior (texto del PDF):
# va delante de la medida de la clave o, con clave de texto, delante del párrafo que empieza así
FIN = {
    78: '**seus estatutos autonómicos,** fixando mecanismos de cooperación co Estado.',  # p. 17
    165: 'nenas, especialmente nos ámbitos da educación, a sanidade, os servizos sociais e a protección.',  # p. 27
    241: 'segundo artigo 26.1 da Lei 3/2007.',  # p. 35
    309: 'tario público para o aforro de custos en derivacións externas.',  # p. 43
    338: 'que se resolvan antes do comezo do curso académico e se ingresen no primeiro trimestre.',  # p. 47
    421: 'perden o seu emprego, ou non conseguen acceder a un novo posto de traballo.',  # p. 60
    500: 'importante no sector industrial das comunicacións dixitais.',  # p. 72
    562: 'os privilexios fiscais para as empresas concesionarias.',  # p. 79
    570: 'e velocidade 30 en cidades.',  # p. 80
    577: 'de centrais nucleares e o desenvolvemento de enerxías renovables.',  # p. 81
    635: 'valer as súas demandas concretas.',  # p. 92
    676: 'nal dos produtos financeiros altamente especulativos, superando os Acordos de Basilea III.',  # p. 97
    824: 'Administracións Públicas, que deberán observar nas súas prioridades ese impacto.',  # p. 118
    848: 'tes doutros países cos que mantemos relacións históricas.',  # p. 123
    'Tamén, é necesario converter o Senado': 'rencia de competencias, dereitos e autonomía.',  # p. 113
}


def reponer_fin(out, texto):
    """Pega al último párrafo de out la línea perdida."""
    k = len(out) - 1
    while not out[k]:
        k -= 1
    prev = out[k].rstrip()
    if prev.endswith('**') and texto.startswith('**'):
        prev, texto = prev[:-2], texto[2:]
    if prev.endswith('-'):
        out[k] = prev[:-1] + texto
    else:
        out[k] = prev + ' ' + texto


MEDIDA = re.compile(r'^([\d\s*]+?)\.?\s*(\*\*)?▶\s*(\*\*(?=\s))?\s*(.*)$')


def medida(s):
    """(número, texto) si la línea es el arranque de una medida «N ▶ …»."""
    m = MEDIDA.match(re.sub(r'^#+\s*', '', s))
    if not m:
        return None
    pre = ''.join(g or '' for g in m.groups()[:3])
    resto = m.group(4).strip()
    if pre.count('**') % 2:  # el arranque va en negrita: «**N ▶ Arranque.** texto»
        resto = '**' + resto
    # negritas rotas: «extra** .» → «extra**.», «poboación **.**» → «poboación.»
    resto = re.sub(r'\s*\*\*\.\*\*', '.', resto)
    resto = re.sub(r'\*\*\s+\.', '**.', resto).replace('  ', ' ')
    return int(re.sub(r'\D', '', m.group(1))), resto


def limpiar(lineas):
    out = [TITULO, '']
    i = 0
    while not lineas[i].startswith('# **INTRODUCIÓN'):
        i += 1
    esperada = 1
    en_medida = False  # tras una medida, lo que sigue en su apartado es suyo
    apartado = None
    for l in lineas[i:]:
        s = l.strip()
        if not s:
            out.append('')
            continue
        t = plain(s)
        if t == 'INTRODUCIÓN':
            out += ['## Introdución', '']
            continue
        if t in INTRO:
            out += [f'### {t}', '']
            continue
        if t == 'CONTA CON NÓS':
            out += ['Conta con nós', '']
            continue
        m = re.match(r'^(\d\.0) ', t)
        if m and m.group(1) in CAPITULOS:
            out += [f'## {CAPITULOS[m.group(1)]}', '']
            en_medida = False
            continue
        if t in SUBTITULOS:
            continue
        m = re.match(r'^(\d\.\d{1,2})(?:\s+(.*))?$', t)
        if m and '▶' not in s:
            if m.group(2):
                out += [f'### {m.group(1)} {m.group(2)}', '']
            else:
                apartado = m.group(1)  # el título viene en la línea siguiente
            en_medida = False
            continue
        if apartado:
            out += [f'### {apartado} {t}', '']
            apartado = None
            continue
        for clave, texto in FIN.items():
            if isinstance(clave, str) and s.startswith(clave):
                reponer_fin(out, texto)
        for clave, texto in REPONER.items():
            if s.startswith(clave):
                n, texto = medida(texto)
                assert n == esperada, (n, esperada)
                out += [f'{n}. {texto}', '']
                esperada += 1
        md = medida(s)
        if md:
            n, texto = md
            if n in FIN:
                reponer_fin(out, FIN[n])
            assert n == esperada, (n, esperada, s)
            out += [f'{n}. {texto}', '']
            esperada += 1
            en_medida = True
            continue
        if s.startswith('#'):
            raise ValueError(f'título inesperado: {s!r}')
        if re.match(r'^\*\*(→|e)\*\*\s', s):
            out += ['  - ' + re.sub(r'^\*\*(→|e)\*\*\s*', '', s), '']
            continue
        if en_medida and re.match(r'^(\*\*)?[A-ZÁÉÍÓÚÑ0-9“"]', s):
            # párrafo de la medida (o continuación tras un salto de página): línea de continuación
            k = len(out) - 1
            while not out[k]:
                k -= 1
            prev = out[k]
            if not prev.rstrip().endswith(tuple('.:;!?)»"”…')) and not prev.startswith('  - '):
                out[k:] = [prev.rstrip() + ' ' + s, '']  # frase cortada por el salto de página
            else:
                out[k + 1:] = [s, '']  # sin línea en blanco: sigue en el mismo extracto
            continue
        out += [s, '']
    assert esperada == 851, esperada
    return out
