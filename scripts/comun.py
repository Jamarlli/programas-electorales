"""Lo que comparten construir.py y comprobar.py: leer el BOE y normalizar textos."""
import collections
import json
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET


def plano(s):
    """Mayúsculas, sin tildes y solo letras y cifras: «PSE-EE (PSOE)» -> «PSEEEPSOE»."""
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').upper()
    return re.sub(r'[^A-Z0-9]', '', s)


def leer_json(ruta):
    with open(ruta, encoding='utf-8') as f:
        return json.load(f)


def escribir_json(ruta, datos):
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(datos, ensure_ascii=False, indent=1) + '\n')


def escribir_jsonl(ruta, filas):
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        for fila in filas:
            f.write(json.dumps(fila, ensure_ascii=False) + '\n')


def texto(p):
    # el BOE mete a veces espacios de ancho cero (U+200B) dentro de una palabra
    return ' '.join(''.join(p.itertext()).replace('\u200b', '').split())


def parrafos(ruta_xml):
    return [(p.get('class', ''), texto(p)) for p in ET.parse(ruta_xml).getroot().find('texto').iter('p')]


def junta_de(t):
    """«JUNTA ELECTORAL PROVINCIAL DE HUELVA» -> «HUELVA»."""
    return re.sub(r'^JUNTA ELECTORAL (PROVINCIAL )?DE ', '', t.upper()).strip()


def listas_boe(ruta_xml):
    """Cada lista del BOE de candidaturas proclamadas, en su orden.

    Devuelve dicts con junta, camara (congreso|senado), isla (solo Senado en Baleares y Canarias),
    cabecera (tal cual, con su número), proclamada (False si el BOE pone «No proclamada»).
    """
    ps = parrafos(ruta_xml)
    out, junta, camara, isla = [], None, None, None
    for i, (cl, t) in enumerate(ps):
        if t.upper().startswith('JUNTA ELECTORAL'):
            junta, camara, isla = junta_de(t), None, None
        elif t.upper() in ('CONGRESO DE LOS DIPUTADOS', 'SENADO'):
            camara, isla = ('congreso' if t.upper().startswith('CONGRESO') else 'senado'), None
        elif t.startswith('Circunscripción electoral:'):
            isla = t.split(':', 1)[1].strip()
        elif cl == 'centro_redonda' and re.match(r'^\d+\.\s', t):
            siguiente = ps[i + 1][1] if i + 1 < len(ps) else ''
            out.append({'junta': junta, 'camara': camara, 'isla': isla, 'cabecera': t,
                        'proclamada': not siguiente.startswith('No proclamada')})
    return out


def correcciones_texto(ruta_xml):
    """Texto plano de una corrección del BOE, para comprobar que una corrección citada está en ella."""
    return ' '.join(t for _, t in parrafos(ruta_xml))


def partir_denominacion(lit):
    """«NOMBRE (SIGLAS)» -> (NOMBRE, SIGLAS). Toma el último paréntesis (o corchete) equilibrado.

    Sin paréntesis al final, no hay siglas: (lit, None).
    """
    s = lit.strip()
    if s.endswith(']') and '[' in s:
        i = s.rfind('[')
        return s[:i].strip(), s[i + 1:-1].strip()
    if s.endswith(')'):
        hondo = 0
        for i in range(len(s) - 1, -1, -1):
            if s[i] == ')':
                hondo += 1
            elif s[i] == '(':
                hondo -= 1
                if hondo == 0:
                    return s[:i].strip(), s[i + 1:-1].strip()
    return s, None


def sin_numero(cabecera):
    return re.sub(r'^\d+\.\s*', '', cabecera).strip()


def nombre_propio(s):
    """«SANTA CRUZ DE TENERIFE» -> «Santa Cruz de Tenerife»."""
    menores = {'de', 'del', 'la', 'las', 'el', 'los', 'y'}
    palabras = s.lower().split()
    return ' '.join(p if (i and p in menores) else p[:1].upper() + p[1:] for i, p in enumerate(palabras))


def mismo_territorio(a, b):
    """Compara un nombre del BOE con uno de Interior, que puede venir doble: «Alacant/Alicante»."""
    pa = {plano(x) for x in a.split('/')}
    pb = {plano(x) for x in b.split('/')}
    return bool(pa & pb)


def fallo(msg):
    sys.exit('ERROR: ' + msg)


def leer_boe(F, M):
    """Listas del BOE con sus correcciones, sus siglas leídas y la clave de candidatura de manual.json.

    Devuelve (proclamadas, todas). Cada lista lleva además literal, nombre, siglas, circunscripcion y clave.
    """
    listas = listas_boe(F / 'boe.xml')
    # Correcciones de errores publicadas después, con el texto exacto de «donde dice» y «debe decir». Si además lleva
    # «proclamada», la corrección cambia si la lista está proclamada (el BOE lo dice con «No proclamada.» tras la cabecera).
    textos = {}
    for c in M['correcciones_boe']:
        if c['boe'] not in textos:
            textos[c['boe']] = correcciones_texto(F / f"boe-correccion-{c['boe']}.xml")
        t = textos[c['boe']]
        for frase in (c['donde_dice'], c['debe_decir']):
            if f'«{frase}' not in t and f'«Candidatura núm.: {frase}' not in t:
                fallo(f"la corrección {c['boe']} no contiene «{frase}»")
        hits = [l for l in listas if l['junta'] == c['junta'] and l['camara'] == c['camara']
                and c.get('isla') in (None, l['isla']) and l['cabecera'] == c['donde_dice']]
        if len(hits) != 1:
            fallo(f"corrección {c}: {len(hits)} listas con esa cabecera")
        if 'proclamada' in c:
            si, no = (re.escape(c[k]) + r'\.? ' for k in (('debe_decir', 'donde_dice') if c['proclamada']
                                                          else ('donde_dice', 'debe_decir')))
            if not (re.search(no + r'No proclamada', t) and re.search(si + r'(?!No proclamada)', t)):
                fallo(f"la corrección {c['boe']} no cambia la proclamación de «{c['donde_dice']}»")
            if hits[0]['proclamada'] == c['proclamada']:
                fallo(f"corrección {c}: la lista ya estaba así en el BOE")
            hits[0]['proclamada'] = c['proclamada']
        hits[0]['cabecera'] = c['debe_decir']
        hits[0]['correccion'] = c['boe']
    lectura = {x['literal']: x for x in M['lectura_siglas']}
    excep = {x['literal']: plano(x['con_siglas']) for x in M['misma_candidatura']['excepciones']}
    usadas = set()
    for l in listas:
        l['literal'] = sin_numero(l['cabecera'])
        if l['literal'] in lectura:
            x = lectura[l['literal']]
            l['nombre'], l['siglas'] = x['nombre'], x['siglas']
            usadas.add(l['literal'])
        else:
            l['nombre'], l['siglas'] = partir_denominacion(l['literal'])
        l['circunscripcion'] = l['isla'] or nombre_propio(l['junta'])
        # misma candidatura = mismas siglas normalizadas (sin siglas en el BOE, cuenta el nombre), salvo excepciones
        l['clave'] = plano(l['siglas'] if l['siglas'] else l['nombre'])
        if l['literal'] in excep and l['proclamada']:
            l['clave'] = excep[l['literal']]
            usadas.add(l['literal'])
    if (set(lectura) | set(excep)) - usadas:
        fallo(f'lectura_siglas o excepciones sin uso: {(set(lectura) | set(excep)) - usadas}')
    return [l for l in listas if l['proclamada']], listas


def fuente_resultados(F, M):
    """De quién son los resultados: «interior» (provisionales) o «jec» (definitivos, de la Junta Electoral Central)."""
    f = M['eleccion'].get('fuente_resultados')
    if f is None:
        hay = [x for x, fichero in (('interior', 'interior-congreso.json'), ('jec', 'jec-cuadros.xml'))
               if (F / fichero).is_file()]
        if len(hay) != 1:
            fallo(f'fuentes/ tiene resultados de {hay or "nadie"}: di cuáles se usan en eleccion.fuente_resultados')
        f = hay[0]
    if f not in ('interior', 'jec'):
        fallo(f'eleccion.fuente_resultados desconocida: {f}')
    return f


def catalogo(C, eleccion, M):
    """Catálogo de candidaturas de Interior de una cámara (2 Congreso, 3 Senado) en la convocatoria de manual.json."""
    e = [x for x in C['elecciones'] if x.get('eleccion') == eleccion][0]
    return e['convocatoria'][M['eleccion']['convocatoria_interior']]['partidos']


def mas_repetido(valores):
    c = collections.Counter(valores)
    return max(c, key=lambda v: (c[v], -valores.index(v)))


def reglas_casado(p):
    """Cómo se reconoce en el BOE una candidatura del catálogo de Interior, de más a menos estricta."""
    s, n = plano(p['siglas']), plano(p['nombre'])
    return [lambda l: bool(l['siglas']) and plano(l['siglas']) == s,
            lambda l: plano(l['nombre']) == n,
            lambda l: plano(l['literal']) == n + s]


def codigos_posibles(P, l):
    """Códigos del catálogo de Interior con las mismas siglas y el mismo nombre que la lista."""
    return [k for k, p in P.items() if plano(p['siglas']) == plano(l['siglas'] or l['nombre'])
            and plano(p['nombre']) == plano(l['nombre'])]


def fichas(s):
    """Palabras de unas siglas o un nombre, partidas por espacios, guiones, comas, barras y paréntesis."""
    s = unicodedata.normalize('NFD', s or '')
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn').upper()
    return [plano(t) for t in re.split(r'[\s\-,/()\[\]]+', s) if plano(t)]


def contiene_fichas(texto_, socio):
    """El socio aparece entero (palabra a palabra, seguidas) en el texto."""
    t, s = fichas(texto_), fichas(socio)
    return bool(s) and any(t[i:i + len(s)] == s for i in range(len(t) - len(s) + 1))
