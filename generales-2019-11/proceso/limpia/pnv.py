"""Limpieza propia del programa de EAJ-PNV para las generales del 10 de noviembre de 2019 («Programa
electoral. Elecciones generales 2019-2023»), versión en castellano.

El PDF (35 páginas, las pp. 2 y 4 en blanco) tiene portada, índice (p. 3), 14 capítulos «TÍTULO ›» a
dos columnas, sin número en la página (el número sale del índice), y las «10 razones para votar a
EAJ-PNV» (pp. 34-35). Cada capítulo abre con una exposición y una frase del tipo «nos comprometemos a
trabajar en:»; después vienen las medidas, con «›» y arranque en negrita.

- Capítulos → «## N. Título», con el número y el título del índice.
- Medidas «- › **…**» → «- **…**»; los párrafos que siguen a una medida se quedan como párrafos;
  las viñetas «•» que cuelgan de una medida van como subpuntos, y las que cuelgan de un párrafo
  «EAJ-PNV apuesta por:» (I+D+i, internacionalización, turismo) son medidas.
- Capítulo 2: los tres compromisos en negrita tras «Por todo ello:» son medidas.
- Capítulo 14: los objetivos con viñeta de la exposición quedan como lista sangrada (no son medidas).
- 10 razones: lista numerada 1-10 (el número va aparte en el PDF).
- La conversión desordena bloques en varias páginas a dos columnas (pp. 5, 11, 26, 31 y 32) y pierde el
  guion de lista en otras (pp. 24 y 30); se reordenan y reparan según el PDF.
"""
import re

TITULO = '# Programa electoral. Elecciones generales 2019-2023'

CAPS = [
    'Análisis de las legislaturas XII y XIII (2016-2019)',
    'Las personas como eje principal de actuación: más autogobierno y Agenda 2030',
    'Máximo respeto y avance en derechos y libertades',
    'Horizonte económico',
    'Políticas sociales para reducir la desigualdad y proteger el Estado de bienestar',
    'Pensiones justas y dignas',
    'Sostenibilidad energética y compromiso decidido con el medioambiente',
    'Un modelo de aprendizaje del siglo XXI: educación y formación profesional',
    'Europa',
    'Estabilidad para un crecimiento económico y social',
    'Apuesta por la industria, sectores económicos, innovación e internacionalización',
    'El empleo, un reto de primer orden',
    'Infraestructuras de transporte para el desarrollo sostenible',
    'Ética y transparencia en la acción política e institucional',
]

DROP = (r'^PROGRAMA ELECTORAL 2019-2023$', r'^\d{1,2}$')


def _i(ls, pref, desde=0):
    for k in range(desde, len(ls)):
        if ls[k].lstrip().startswith(pref):
            return k
    raise ValueError(f'No encuentro «{pref}»')


def _mover(ls, ini, fin, antes):
    """Mueve el bloque [línea que empieza por ini, línea que empieza por fin) delante de la línea
    que empieza por antes."""
    a = _i(ls, ini)
    b = _i(ls, fin, a + 1)
    bloque = ls[a:b] + ['']
    resto = ls[:a] + ls[b:]
    c = _i(resto, antes)
    return resto[:c] + bloque + resto[c:]


def limpiar(lineas):
    ls = list(lineas)

    # Portada e índice fuera
    a = _i(ls, 'EAJ-PNV siempre ha apostado')
    ls = [TITULO, '', '# ' + CAPS[0], ''] + ls[a:]

    # Orden de lectura según el PDF
    # p. 5: «Otra legislatura non nata» cierra la columna izquierda
    ls = _mover(ls, 'Otra legislatura non nata', '# › **LAS PERSONAS', 'Además, la cuestión catalana')
    # p. 11: la columna izquierda acaba en «En este contexto… para» y sigue «alcanzar los objetivos»
    ls = _mover(ls, 'En este contexto, el Estado español no ha avanzado', '# › **POLÍTICAS SOCIALES',
                'alcanzar los objetivos 2020')
    # p. 26: «EAJ-PNV también…» y «La ciberseguridad» van antes de «por todos aquellos…»
    ls = _mover(ls, 'EAJ-PNV también muestra su apoyo decidido', '- Fomentar la apertura de nuevos',
                'por todos aquellos que traten datos')
    # p. 31: «Dar prioridad al empleo juvenil» y «La competencia digital… com-» antes de «petencias»
    ls = _mover(ls, '- › **Dar prioridad al empleo juvenil', '# › **INFRAESTRUCTURAS', 'petencias. Se trata')
    # p. 32: «Actualización de los Convenios Forales…» antes de «se encuentre recogido…»
    ls = _mover(ls, '- › **Actualización de los Convenios Forales', '# › **ÉTICA',
                'se encuentre recogido en Convenios')

    out = []
    cap = 0
    razones = False
    n_razon = 0
    for l in ls:
        s = l.strip()
        if l.startswith('# › '):
            cap += 1
            out.append(f'## {cap + 1}. {CAPS[cap]}')
            continue
        if l.startswith('# ') and CAPS[0] in l:
            out.append('## 1. ' + CAPS[0])
            continue
        if s.startswith('## **10 RAZONES'):
            out.append('## 10 razones para votar a EAJ-PNV')
            razones = True
            continue
        if razones:
            if s.startswith('### PARA VOTAR') or re.fullmatch(r'- \*\*\d+\*\*', s):
                continue
            if s.startswith('- que favorezca'):
                out[-1] += ' ' + s[2:]
                continue
            if s.startswith('- '):
                t = re.sub(r'^(\*\*)9 ', r'\1', s[2:])
                n_razon += 1
                out.append(f'{n_razon}. {t}')
                continue
            out.append(l)
            continue
        # medidas
        l = re.sub(r'^\s*- › ', '- ', l)
        l = re.sub(r'^› ', '- ', l)
        out.append(l)

    res = []
    for l in out:
        s = l.strip()
        # subpuntos con viñeta «•» o guion dentro de una medida
        if re.match(r'^•\s*', s):
            res.append('  - ' + re.sub(r'^•\s*', '', s))
            continue
        res.append(l)
    out = res

    # Arreglos por sitio
    res = []
    cap = 0
    for k, l in enumerate(out):
        s = l.strip()
        if l.startswith('## '):
            m = re.match(r'## (\d+)\.', l)
            cap = int(m.group(1)) if m else 0
        if l.startswith('   - ') or l.startswith('  - '):
            t = s[2:]
            # sangrados de más por la conversión: son medidas de primer nivel
            if t.startswith(('**', '› ')) and cap in (10, 12, 13):
                res.append('- ' + re.sub(r'^› ', '', t))
                continue
            if t.startswith('**de Euskadi**'):  # medida partida en dos (cap. 8)
                k2 = len(res) - 1
                while not res[k2].strip():
                    k2 -= 1
                res[k2] = res[k2].rstrip().rstrip('*').rstrip() + ' de Euskadi**' + t[len('**de Euskadi**'):]
                del res[k2 + 1:]
                continue
            res.append('  - ' + t)
            continue
        if cap in (11,) and re.match(r'^- (Favorecer|Fomentar|Impulsar programas|Reforzar)', s):
            res.append('  ' + s)
            continue
        if cap == 2 and s.startswith('**EAJ-PNV ') and s.endswith('**'):
            res.append('- ' + s)
            continue
        if cap == 14 and (re.match(r'^- (Escuchar|Informar|Un claro esfuerzo)', s) or s.startswith('Co-crear.')):
            res.append('  - ' + re.sub(r'^- ', '', s))
            continue
        res.append(l)
    # Viñetas que cuelgan de un párrafo «… apuesta por:» / «… se centra en:» (no de una medida):
    # cada una es una propuesta concreta → medida de primer nivel (salvo los objetivos del cap. 14)
    out, cap, padre = res, 0, ''
    res = []
    for l in out:
        if l.startswith('## '):
            m = re.match(r'## (\d+)\.', l)
            cap = int(m.group(1)) if m else 0
        if l.startswith('  - '):
            if cap != 14 and not padre.startswith('- ') and padre.rstrip().endswith(':'):
                l = l[2:]
        elif l.strip():
            padre = l
        res.append(l)

    # negrita/cursiva rota por la conversión: «**Apoyo a las Pymes y autónomos** .»
    return [re.sub(r'(\*\*|_) ([.,;:])', r'\1\2', l) for l in res]
