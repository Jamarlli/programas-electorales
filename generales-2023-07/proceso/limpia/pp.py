"""Limpieza propia del programa del Partido Popular (Elecciones generales 23J 2023).

Estructura del PDF: portada («Programa electoral / Un proyecto al servicio de un gran país / 365 medidas»),
índice, carta de Alberto Núñez Feijóo (introducción), página con los cinco ejes y cinco capítulos
(«Crecer de forma sostenible», «Cuidar y prosperar», «Regenerar y respetar», «Servir», «Liderar e influir»).
Cada capítulo abre con una exposición con rótulos en mayúsculas y, tras la portadilla «N objetivos y M
propuestas», objetivos con una entradilla en cursiva y medidas numeradas del 1 al 365 (correlativas en todo
el programa). Cada medida empieza con un arranque en negrita y mayúsculas; el número va en grande a la
izquierda y la conversión lo deja en medio del arranque («**TÍTULO** 13 **SIGUE** texto», «- **TÍTULO**» +
«- 2 texto», «##### 14» + «**TÍTULO**», «texto 40texto»…), a veces con dos o tres medidas en una línea.

- Capítulos → «##»; rótulos de la exposición → «###»; objetivos → «### N. Título» (numeración del índice).
- Medidas → «N. **ARRANQUE** texto»: se busca cada número en orden y la medida empieza en la última
  negrita en mayúsculas antes del número (o justo después, si el número va solo en su línea).
- Se quitan la portada, el índice, la portadilla «N objetivos y M propuestas», el título de capítulo
  repetido en ella y las citas destacadas («“» + frase en negrita), que repiten texto del programa.
"""
import re
from clean import norm

TITULO = '# Programa electoral. Un proyecto al servicio de un gran país'

CAPITULOS = ['CRECER DE FORMA SOSTENIBLE', 'CUIDAR Y PROSPERAR', 'REGENERAR Y RESPETAR', 'SERVIR',
             'LIDERAR E INFLUIR']

OBJETIVOS = [
    # Crecer de forma sostenible
    'Impulsar una economía basada en el talento, la innovación y el conocimiento',
    'Crear empleo de calidad para todos',
    'Igualdad',
    'Aprovechar las posibilidades de la inteligencia artificial',
    'Controlar el déficit y la deuda y reducir la presión fiscal',
    'Reindustrializar nuestra economía haciendo un mejor uso de los fondos europeos',
    'Un modelo más sostenible: fortalecer y proteger el sistema agroalimentario y el medio ambiente',
    'Combatir la despoblación y desarrollar la España rural',
    'Repensar nuestras infraestructuras y favorecer el acceso a la vivienda',
    'España una potencia mundial: el turismo',
    'Pacto nacional del agua y energía limpia y barata para todos y para siempre',
    # Cuidar y prosperar
    'Proteger y fortalecer el Sistema Nacional de Salud',
    'Una educación excelente y de calidad',
    'Apoyar la maternidad, la paternidad y la conciliación',
    'Infancia y adolescencia',
    'Cuidar a los mayores y combatir la soledad no deseada',
    'Las personas con discapacidad: igualdad e inclusión',
    'Erradicación de la violencia de género y de toda la violencia contra la mujer',
    'Trabajar por la igualdad de las personas LGTBi',
    # Regenerar y respetar
    'Garantizar la independencia de las instituciones y organismos del Estado',
    'Promover de forma efectiva la convivencia de todos',
    'El fortalecimiento del poder legislativo',
    'Promover una justicia a la altura de nuestros compromisos europeos',
    'Lograr un buen gobierno en el uso de los recursos públicos',
    'Reforzar la lealtad institucional y la cooperación entre las administraciones públicas',
    'Devolver la seguridad y tranquilidad a los ciudadanos',
    'En defensa de la propiedad privada de los españoles',
    # Servir
    'El ciudadano en el centro. Una Administración transparente y participativa',
    'Una Administración flexible, dinámica y eficaz',
    'Una Administración inteligente',
    'Atraer y retener el talento en la Administración',
    # Liderar e influir
    'España, en el puente de mando de la Unión Europea',
    'Iberoamérica, una prioridad renovada',
    'Recuperar el protagonismo de España en el mundo',
    'Invertir en seguridad y defensa',
    'Relanzar la cooperación internacional',
    'Mejorar el servicio a los españoles en el exterior',
    'España, una potencia cultural en el mundo',
    'España, país referente en el deporte',
]

PROPIOS = [('españa', 'España'), ('españoles', 'españoles'), ('estado de derecho', 'Estado de derecho'),
           ('constitución', 'Constitución'), ('administración', 'Administración'), ('gobierno', 'Gobierno'),
           ('política de estado', 'política de Estado'), ('partido popular', 'Partido Popular')]

# Reparaciones de la conversión comprobadas en el PDF
ARREGLOS = [
    # la medida 171 sale con su arranque repetido
    ('**IMPULSAREMOS EL CUMPLIMIENTO** 171 **DE LAS ACCIONES** que permitan llevar\n**DE LAS ACCIONES** que permitan llevar',
     '**IMPULSAREMOS EL CUMPLIMIENTO** 171 **DE LAS ACCIONES** que permitan llevar'),
    ('Obesidad Infantil 20222030', 'Obesidad Infantil 2022-2030'),
    ('la identifi173 cación', 'la 173 identificación'),
    ('I **NCENTIVAREMOS', '**INCENTIVAREMOS'),
    ('DESARRO-LLAREMOS', 'DESARROLLAREMOS'), ('PROMO-VEREMOS', 'PROMOVEREMOS'), ('colabo-ración', 'colaboración'),
]

MAY = 'A-ZÁÉÍÓÚÑÜ'

FIRMA = ['Alberto Núñez Feijóo', 'Presidente del Partido Popular', '']


def frase(t):
    s = re.sub(r'\s+', ' ', t).strip().lower()
    for a, b in PROPIOS:
        s = re.sub(r'\b' + a + r'\b', b, s)
    return s[0].upper() + s[1:]


def es_cita(s):
    return re.match(r'^(#+\s*)?(\*\*)?[“”"]+(\*\*)?$', s) is not None


def es_arranque_cita(s):
    """Frase en negrita de una cita destacada (no una medida, que empieza en mayúsculas)."""
    return s.startswith('**') and not re.match(rf'^\*\*[“‘"]?[{MAY}][{MAY} ]', s)


def limpiar_medida(t):
    t = re.sub(r'-\*\*\s*\*\*', '', t)          # «FUNCIO-** **NAMIENTO» → «FUNCIONAMIENTO»
    t = re.sub(r'\*\*\s+\*\*', ' ', t)          # dos trozos de la misma negrita
    t = re.sub(r'\*\*\s+([.,:;])', r'**\1', t)  # «**EMPRESAS** .» → «**EMPRESAS**.»
    t = re.sub(r'[ \t]+', ' ', t)
    return t.strip()


class Trocear:
    """Reparte el texto seguido de las medidas entre sus números (1..365, en orden)."""

    def __init__(self):
        self.n = 0

    def marcador(self, run, desde, n):
        """(ini, fin, suelto) del número n en run a partir de desde; suelto si va solo en su línea."""
        suelto = re.compile(rf'(?m)^(?:#+\s*)?{n}[ \t]*$')
        enlinea = re.compile(rf'(?<![\d.,/]){n}(?![\d%]|[.,]\d)')
        ms, me = suelto.search(run, desde), enlinea.search(run, desde)
        if ms and (not me or ms.start() <= me.start()):
            return ms.start(), ms.end(), True
        return (me.start(), me.end(), False) if me else None

    def __call__(self, run):
        run = run.strip('\n')
        cortes, desde = [], 0
        while True:
            n = self.n + 1
            m = self.marcador(run, desde, n)
            if not m:
                break
            ini, fin, suelto = m
            if suelto:
                # el arranque puede repetir el número en línea («130» + «**…** 130 **…**»): se quita
                dup = re.compile(rf'(?<![\d.,/]){n}(?![\d%]|[.,]\d)').search(run, fin)
                if dup and dup.start() - fin < 120:
                    run = run[:dup.start()] + run[dup.end():]
                inicio = fin
            else:
                trozo = run[desde:ini]
                cands = [desde + x.start() for x in re.finditer(rf'\*\*(?=[“‘"]?[{MAY}][{MAY} ])', trozo)]
                cands = [c for c in cands if run[:c].count('**') % 2 == 0]
                for x in re.finditer(rf'\. (?=[{MAY}]{{2,}}\b)', trozo):
                    if run[:desde + x.end()].count('**') % 2 == 1:
                        cands.append(desde + x.end())
                if not cands:
                    raise SystemExit(f'pp: medida {n} sin arranque en negrita: {run[max(0, ini - 150):ini + 50]!r}')
                inicio = max(cands)
            cortes.append((n, inicio, ini, fin, suelto))
            desde = fin
            self.n = n
        if not cortes:
            return [run]
        out = []
        primero = cortes[0][2] if cortes[0][4] else cortes[0][1]
        if run[:primero].strip():
            out.append(run[:primero].strip())
            print(f'pp: texto antes de la medida {cortes[0][0]}: {run[:primero][:80]!r}')
        for k, (n, inicio, ini, fin, suelto) in enumerate(cortes):
            if k + 1 < len(cortes):
                sig = cortes[k + 1]
                final = sig[2] if sig[4] else sig[1]
            else:
                final = len(run)
            t = run[inicio:final] if suelto else run[inicio:ini] + run[fin:final]
            if t.count('**') % 2 == 1:  # corte dentro de una negrita («…** 190 **“DISMINUIDOS”. RECUPERAREMOS…»)
                t = '**' + t if not t.startswith('**') else t.rstrip() + '**'
            out.append((n, t))
        return out


def emitir_medida(n, t):
    partes = t.split('\x00')
    lineas = [f'{n}. ' + limpiar_medida(partes[0].replace('\n', ' '))]
    for p in partes[1:]:
        lineas.append('  - ' + limpiar_medida(p.replace('\n', ' ')))
    return lineas


def unir_lineas(ls):
    """Une las líneas de un bloque de medidas; los subpuntos «- Texto» se marcan con \\x00."""
    run = ''
    for l in ls:
        s = l.strip()
        if re.match(r'^-\s+(?![\d*])', s):
            run += '\x00' + s[2:].strip()
            continue
        s = re.sub(r'^-\s+', '', s)
        if run and re.search(r'[a-záéíóúñ]-$', run) and re.match(r'^[a-záéíóúñ]', s):
            run = run[:-1] + s
        else:
            run += ('\n' if run else '') + s
    return run


def limpiar(lineas):
    texto = '\n'.join(l.rstrip() for l in lineas)
    texto = re.sub(r'\n[ \t]*\n+', '\n', texto)  # sin líneas en blanco: se reconstruyen al final
    for a, b in ARREGLOS:
        if a not in texto:
            raise SystemExit(f'pp: no encuentro {a!r}')
        texto = texto.replace(a, b)
    ls = texto.split('\n')

    i0 = next(i for i, l in enumerate(ls) if 'ALBERTO NÚÑEZ FEIJÓO' in l)
    out = [TITULO, '', '## Introducción', '', '### Alberto Núñez Feijóo', '']
    trocear = Trocear()
    caps_vistos, obj = set(), 0
    medidas, run, en_cita = False, [], False

    def vaciar():
        nonlocal run
        if run:
            for x in trocear(unir_lineas(run)):
                if isinstance(x, tuple):
                    out.extend(emitir_medida(*x) + [''])
                else:
                    out.extend([x.replace('\n', ' '), ''])
        run = []

    for l in ls[i0 + 1:]:
        s = l.strip()
        if not s or s.endswith('<br>'):  # texto de imagen («5<br>», «91 S ER VIR<br>»)
            continue
        if es_cita(s):
            en_cita = True
            continue
        if en_cita and es_arranque_cita(s):
            continue
        en_cita = False
        m = re.match(r'^#{4}\s+(' + '|'.join(CAPITULOS) + r')\b(.*)$', s)
        if m:
            vaciar()
            if m.group(1) not in caps_vistos:
                caps_vistos.add(m.group(1))
                out.extend([f'## {frase(m.group(1))}', ''])
                medidas = False
            if 'OBJETIVOS Y' in m.group(2):
                medidas = True
            continue
        if re.match(r'^#+\s*\d+ OBJETIVOS Y \d+ PROPUESTAS$', s):
            medidas = True
            continue
        m = re.match(r'^#+\s*(?:Objetivo|OBJETIVO)\s+(.+)$', s)
        if m:
            vaciar()
            t = OBJETIVOS[obj]
            if norm(m.group(1)) != norm(t):
                raise SystemExit(f'pp: objetivo {obj + 1} no cuadra: {m.group(1)!r} / {t!r}')
            obj += 1
            out.extend([f'### {numero_objetivo(obj)}. {t}', ''])
            continue
        if medidas:
            if s.startswith('_') and s.endswith('_'):
                vaciar()
                out.extend([s, ''])
            else:
                run.append(s)
            continue
        # exposición
        m = re.match(r'^#+\s*([A-ZÁÉÍÓÚÑ ]+)$', s)
        if m and m.group(1).strip() in CAPITULOS:  # página de los cinco ejes
            out.append(f'**{m.group(1).strip()}**')
            continue
        m = re.match(r'^(?:#+\s*)?(?:-|•)?\s*(?:•\s*)?\*\*([^*]+)\*\*\s*(.*)$', s)
        if m and re.match(rf'^[{MAY}][{MAY}0-9 ,:]+$', m.group(1).strip()) and len(m.group(1)) > 12:
            out.extend([f'### {frase(m.group(1))}', ''])
            if m.group(2):
                out.extend([m.group(2), ''])
            continue
        if out[-1].startswith('**') and out[-1].strip('*') in CAPITULOS:
            out[-1] = out[-1] + ' ' + s
            out.append('')
            continue
        out.extend([re.sub(r'^-\s+', '', s), ''])
        if s == 'El cambio está muy cerca y está en tus manos. Es el momento.':
            out.extend(FIRMA)  # la firma de la carta no sale en la conversión
    vaciar()
    if trocear.n != 365 or obj != len(OBJETIVOS):
        raise SystemExit(f'pp: salen {trocear.n} medidas y {obj} objetivos')
    return out


TAM = [11, 8, 8, 4, 8]


def numero_objetivo(k):
    for t in TAM:
        if k <= t:
            return k
        k -= t
    return k
