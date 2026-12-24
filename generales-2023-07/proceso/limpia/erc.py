"""Limpieza propia del programa de ERC «Defensa Catalunya!» (generales del 23 de julio de 2023, en catalán).

Estructura del PDF: portada, índice (págs. 2-4), «Presentació», «I. Compromís en defensa de
Catalunya» (diez compromisos numerados) y «II. Programa», con siete bloques numerados (hay dos «6.»
en el original), cada uno con ámbitos en mayúsculas («DRETS», «JUSTÍCIA»…) y en cada ámbito tres
apartados: «a)» diagnóstico, «b)» modelo de República (exposición y ejes numerados) y «c) Mentrestant,
en defensa de Catalunya al Congrés i Senat», con las medidas en viñetas, a veces bajo subtítulos.
- Bloques -> ##, ámbitos -> ###, apartados a/b/c -> ####, subtítulos -> #####. En «Economia», los
  «a)…e)» que cuelgan de «5) Garantir els ingressos…» -> ######.
- Cabeceras y pies («Eleccions Generals 2023 / programa electoral», número de página) ya los quita
  la conversión.
"""
import re

TITULO = '# Defensa Catalunya!'

NIVEL = {'#': '##', '##': '###', '###': '####', '####': '#####'}


def sin_marcas(s):
    return re.sub(r'\s+', ' ', re.sub(r'^#+\s*', '', s).replace('**', '')).strip()


def minusculas(t):
    """Título en mayúsculas -> mayúscula inicial y nombres propios."""
    m = re.match(r'^((?:\d+|[IV]+)\.\s+)?(.*)$', t)
    pre, resto = m.group(1) or '', m.group(2).lower()
    for a, b in (('catalunya', 'Catalunya'), ('república catalana', 'República Catalana'),
                 ('lgtbi', 'LGTBI'), ('l’europa', 'l’Europa')):
        resto = resto.replace(a, b)
    return pre + resto[0].upper() + resto[1:]


def siguiente(lineas, i):
    j = i + 1
    while j < len(lineas) and not lineas[j].strip():
        j += 1
    return j


def limpiar(lineas):
    # 1) portada + índice: todo lo anterior a «PRESENTACIÓ»
    ini = next(i for i, l in enumerate(lineas) if l.startswith('#') and 'PRESENTACIÓ' in l)
    lineas = lineas[ini:]

    # 2) la nota final «*versió pendent de revisió lingüística» (no es texto del programa)
    k = max(i for i, l in enumerate(lineas) if l.strip())
    assert lineas[k].strip() == '*versió pendent de revisió lingüística', lineas[k]
    lineas = lineas[:k]

    out = []
    for l in lineas:
        s = l.strip()
        m = re.match(r'^(#+)\s', s)
        if m:
            t = sin_marcas(s)
            if m.group(1) in ('#', '##'):  # bloques y ámbitos, en mayúsculas en el PDF
                t = minusculas(t)
            nivel = NIVEL[m.group(1)]
            if m.group(1) == '####' and re.match(r'^[a-e]\) ', t):  # a)…d) de «5) Garantir els ingressos…»
                nivel = '######'
            out.append(nivel + ' ' + t); continue
        out.append(l)

    def buscar(pred):
        return next(i for i, l in enumerate(out) if pred(l.strip()))

    # 3) subtítulos en negrita que la conversión no marca como título
    i = buscar(lambda s: s == '**Empadronament:**')  # dentro de «Regularització de treball i residència»
    out[i] = '###### Empadronament:'
    i = buscar(lambda s: s == '**Llengua catalana**')  # Esports, junto a «Seleccions esportives»
    out[i] = '##### Llengua catalana'
    i = buscar(lambda s: s == '- **Àmbit competencial**')
    out[i] = '##### Àmbit competencial'
    i = buscar(lambda s: s.startswith('e) **Lluitar contra el frau i elusió fiscal'))
    out[i] = '###### ' + sin_marcas(out[i])

    # 4) eje 3 de «Antifeixisme» con el número dentro de la negrita
    i = buscar(lambda s: s.startswith('**3. Igualtat efectiva i no-discriminació**'))
    out[i] = '3. **Igualtat efectiva i no-discriminació**' + out[i].split('**', 2)[2]

    # 5) viñetas: «-» vacía + «   - Texto» es una sola viñeta; las viñetas vacías del PDF se quitan;
    #    las viñetas sangradas restantes («a) …») son subpuntos de la medida anterior
    res = []
    for k, l in enumerate(out):
        if l.strip() == '-':
            continue
        if re.match(r'^\s+- ', l):
            j = k - 1
            while j >= 0 and not out[j].strip():
                j -= 1
            if out[j].strip() == '-':
                res.append('- ' + l.strip()[2:]); continue
            res.append('  - ' + l.strip()[2:]); continue
        res.append(l)
    out = res

    # 6) párrafo partido por el salto de página (pág. 9): «…títols nobiliaris en una» + «Espanya que…»
    i = buscar(lambda s: s.endswith('títols nobiliaris en una'))
    j = siguiente(out, i)
    assert out[j].startswith('Espanya que pateix'), out[j][:40]
    out[i] = out[i].rstrip() + ' ' + out[j].strip()
    del out[i + 1:j + 1]

    # 7) guiones de final de línea que la conversión se comió
    text = '\n'.join(out)
    for a, b in (('vol serne', 'vol ser-ne'), ('acabarho', 'acabar-ho'), ('empoderantla', 'empoderant-la'),
                 ('estarse', 'estar-se'), ('incentivarne', 'incentivar-ne'), ('facilitarne', 'facilitar-ne'),
                 ('viureles', 'viure-les'), ('equipararles', 'equiparar-les'), ('PSOEUP', 'PSOE-UP'),
                 ('jurídicamb', 'jurídic- amb'), ('N- 260', 'N-260')):
        assert text.count(a) == 1, (a, text.count(a))
        text = text.replace(a, b)
    # espacio que la conversión mete entre el cierre de negrita y la puntuación: «**…** ,»
    text = re.sub(r'\*\* ([,.;:])', r'**\1', text)

    return [TITULO, ''] + text.split('\n')
