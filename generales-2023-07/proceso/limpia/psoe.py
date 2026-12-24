"""Limpieza propia del programa del PSOE para las elecciones generales del 23 de julio de 2023.

Estructura del PDF (272 páginas): portada, índice de nueve páginas, introducción («Un programa para
la mejor España», firmada en Madrid el 7 de julio de 2023) y siete bloques («BLOQUE I: …»). Cada bloque
abre con una portadilla que repite su título, una introducción y capítulos en mayúsculas y negrita,
con apartados en minúscula. Las medidas ya vienen como viñetas («- », subpuntos «   - »).

- Títulos: la lista TITULOS sigue el índice del PDF, más los rótulos del cuerpo que el índice no
  recoge (marcados con «# fuera del índice»). Se buscan en orden en las líneas que la conversión
  dejó como título o como negrita/cursiva sola. Bloques → «##», capítulos → «###», apartados → «####»,
  grupos dentro de un apartado → «#####». La introducción es «##» con sus apartados en «###».
- Se quitan el índice, las cabeceras de página («LA MEJOR ESPAÑA», «BLOQUE I»…), los números de
  página («/23») y las portadillas que repiten el título del bloque justo antes de la página que lo abre.
- Párrafos y viñetas cortados por un salto de página se unen aunque la continuación empiece por mayúscula.
- Títulos que en realidad son párrafos (un párrafo en negrita tomado por título, la firma «Madrid 7 de
  julio de 2023») vuelven a ser párrafos.
"""
import re
from clean import plain, norm

TITULO = '# Programa electoral. Elecciones generales 23 julio 2023'

TITULOS = [
    (2, 'Un programa para la mejor España'),
    (3, 'Una sociedad y una economía que avanzan.'),
    (3, 'Liderazgo europeo e internacional frente a la ola reaccionaria'),
    (3, 'La España que mira al futuro'),

    (2, 'Bloque I: Una política económica al servicio de la ciudadanía y de un crecimiento económico justo y sostenible'),
    (3, 'Estabilidad económica y financiera, reforzando la confianza en España en el ámbito internacional'),
    (3, 'Crecimiento económico y pacto por el pleno empleo, aprovechando el proceso de innovación tecnológica en beneficio de la sociedad'),
    (3, 'Una digitalización que aumente la productividad, la prosperidad, la cohesión social y territorial, poniendo en el centro a las personas'),
    (3, 'Apoyo a las empresas y autónomos en su proceso de modernización, impulsando el emprendimiento y el crecimiento empresarial'),
    (3, 'Apoyo a las familias y los trabajadores autónomos'),
    (3, 'Garantizar la inclusión financiera y digital, atendiendo especialmente a las personas mayores'),
    (3, 'Liderazgo de España en la construcción europea'),
    (3, 'Refuerzo de la gobernanza global'),
    (3, 'Una fiscalidad justa para un país moderno'),
    (3, 'Economía social'),
    (3, 'Turismo sostenible'),
    (3, 'Comercio'),
    (4, 'En materia de comercio interior'),
    (4, 'En el ámbito del comercio exterior'),
    (3, 'Política industrial para un modelo productivo en transformación'),
    (3, 'La mejor España conectada y digital'),
    (4, 'Derechos digitales para la democracia del futuro'),
    (4, 'Medidas para afrontar el reto de la ciberseguridad en el nuevo contexto geopolítico'),
    (4, 'Una España competitiva que apoya la trasformación digital de las empresas, las administraciones y del tejido productivo'),
    (4, 'Un plan de infraestructuras digitales para abrazar la disrupción tecnológica'),
    (4, 'Una digitalización inclusiva para impulsar el estado del bienestar, la igualdad de oportunidades, la cohesión social y la vertebración territorial'),
    (4, 'Convertir a España en un agente relevante en el ámbito de la microelectrónica y los semiconductores'),
    (4, 'La economía de la lengua y la digitalización'),
    (3, 'El sector agroalimentario. Protagonista de las oportunidades del desarrollo rural español'),
    (4, 'Defendemos el valor social y económico de un sector primario sostenible, innovador y de calidad'),
    (4, 'Retos de futuro'),
    (4, 'Por unos pueblos con futuro.'),  # fuera del índice
    (4, 'El sector agroalimentario como garantía de autonomía alimentaria, sana, segura y de calidad'),
    (4, 'Pesca y acuicultura. Un país que cuida de los recursos del mar y a su sector'),
    (4, 'Un sector cinegético que participa de la sostenibilidad del mundo rural'),

    (2, 'Bloque II: Una agenda verde para garantizar el bienestar de hoy y el del mañana'),
    (3, 'Energías renovables y reindustrialización verde, un plan para un nuevo modelo energético y productivo.'),
    (4, 'Desarrollo del potencial renovable y nuevas tecnologías'),
    (4, 'Un nuevo horizonte de reindustrialización a través de la cadena de valor de las energías renovables y de la generación de nuevas oportunidades de empleo'),
    (4, 'Garantizar la justicia social en el acceso a la energía para los consumidores vulnerables'),
    (4, 'La transición justa, un modelo de éxito social en la reconversión industrial y energética'),
    (3, 'Mejores oportunidades, calidad de vida y equilibrio de ecosistemas en el medio rural y el medio urbano'),
    (4, 'Infraestructuras, transporte y movilidad'),
    (5, 'Apuesta decidida por el ferrocarril'),
    (5, 'Cercanías y Rodalies'),
    (5, 'Alta velocidad'),
    (5, 'Corredores transeuropeos'),
    (5, 'Transporte ferroviario de mercancías'),
    (5, 'Electrificación de la red de carreteras'),
    (5, 'Transporte de mercancías por carretera'),
    (5, 'Red de Carreteras del Estado'),
    (5, 'Movilidad metropolitana'),
    (5, 'Seguridad viaria'),
    (5, 'Transporte marítimo de mercancías'),
    (5, 'Transporte aéreo'),
    (5, 'Aeropuertos'),
    (5, 'Movilidad sostenible y activa'),
    (5, 'Digitalización de la movilidad'),
    (3, 'Lucha contra la contaminación y eficiencia en el uso de los recursos. Hacia una economía circular e innovadora.'),
    (4, 'La economía circular como oportunidad de un nuevo sector económico y de empleo verde. Residuos y reducción de plásticos de envases'),
    (5, 'Ecodiseño, reutilización, reparación y reciclaje para una nueva economía circular.'),  # fuera del índice
    (4, 'Mejora de la gestión de residuos en el espacio urbano.'),
    (4, 'Contaminación por plásticos en la costa y el mar y otros espacios naturales'),
    (3, 'El derecho al medio ambiente y la participación ciudadana. Un país que aborda con valentía la emergencia climática desde la justicia social y la equidad'),
    (4, 'Derecho a un medio ambiente saludable y a la seguridad climática'),
    (4, 'Impulsaremos mayor ambición climática en el ámbito internacional y la búsqueda de acuerdos para la preservación de océanos, la biodiversidad y la reducción de plásticos'),
    (4, 'Revisión al alza de los compromisos climáticos de España'),
    (4, 'Las personas en el centro de la toma de decisiones de la acción climática'),
    (3, 'Conservación y restauración de la naturaleza. El medio ambiente como principal garante de la salud'),
    (4, 'Un país más resiliente y adaptado al cambio climático'),
    (5, 'Planes de protección de la costa y el mar para garantizar la seguridad de las ciudades litorales y un futuro sostenible de las actividades socioeconómicas relacionadas con la franja costera y el mar.'),  # fuera del índice
    (4, 'Anticipación frente a las sequías, inundaciones y la desertización'),
    (4, 'Prevención de incendios, gestión forestal y protección del medio rural'),
    (4, 'Preservación de la biodiversidad y los ecosistemas. Acuerdo 30x30'),
    (4, 'Preservación del patrimonio natural de los humedales.'),
    (4, 'Garantizar el agua para las generaciones futuras'),
    (3, 'Una agenda urbana centrada en el bienestar de las personas'),
    (4, 'Salud y medio ambiente'),
    (3, 'Reduciendo la desigualdad eliminamos la brecha rural-urbana'),
    (4, 'Servicios básicos de calidad, accesibles y a 30 minutos máximo en el mundo rural'),
    (4, 'Más innovación y mejores oportunidades en el mundo rural'),
    (4, 'Vivienda asequible y eficiente para nuestros pueblos'),
    (4, 'Mejor atención a las personas: refuerzo de la calidad de vida en el mundo rural'),
    (4, 'Pueblos seguros. Seguridad ciudadana y de los negocios del medio rural'),
    (4, 'Equilibrio entre el medio urbano y el rural: desconcentración de la Administración y las instituciones'),
    (4, 'Atención al mundo rural en la acción de gobierno y la legislación.'),
    (4, 'Las mujeres como motor del desarrollo económico del medio rural'),
    (4, 'La juventud para un medio rural y un sector agroalimentario vivo y con futuro'),

    (2, 'Bloque III. Un ascensor social que garantice el bienestar y la igualdad de oportunidades para los jóvenes'),
    (3, 'Por una educación excelente y equitativa a lo largo de la vida'),
    (4, 'Más y mejores oportunidades educativas'),
    (4, 'Una escuela que protege el bienestar emocional de sus alumnos.'),
    (4, 'El centro educativo. Un espacio exigente y excelente de aprendizaje ante los retos de nuestra sociedad'),
    (4, 'Docentes motivados, formados y ampliamente reconocidos para alcanzar la excelencia educativa'),
    (4, 'Un sistema educativo con nuevos servicios, más justo, participativo, que no se desentiende de la desigualdad social'),
    (4, 'Un sistema educativo democrático y con más servicios'),
    (3, 'Formación profesional, un proyecto intergeneracional para un futuro inclusivo.'),
    (4, 'Formación profesional como proyecto de éxito, con una oferta formativa adaptada a las necesidades del mercado laboral, y a las de cada persona y cada empresa.'),
    (4, 'Compromiso con los docentes de formación profesional.'),
    (3, 'Ciencia, innovación y universidad:'),
    (4, 'Universidad: Una universidad pública para la transformación y el progreso de la sociedad'),
    (4, 'Ciencia e innovación al servicio del bienestar de las personas'),
    (3, 'Cultura para la vida, vivir dignamente de la cultura'),
    (4, 'Cultura, una cuestión de Estado'),
    (3, 'Juventud'),
    (4, 'Educación, Formación y Cultura'),  # fuera del índice
    (4, 'Vivienda'),  # fuera del índice
    (4, 'Movilidad'),  # fuera del índice
    (4, 'Salud'),  # fuera del índice
    (4, 'Igualdad'),  # fuera del índice
    (4, 'Participación'),  # fuera del índice
    (4, 'Empleo'),  # fuera del índice

    (2, 'Bloque IV: La mejor España, la España feminista.'),
    (3, 'La mejor España, la España feminista.'),
    (3, 'Empleo. Vidas independientes y autónomas.'),  # fuera del índice
    (3, 'Igualdad en el empleo.'),
    (3, 'Apuesta por el empleo verde y digital.'),
    (3, 'Servicios publicos de cuidados y política de tiempos.'),
    (3, 'Pacto por la racionalización de los horarios y ley de usos del tiempo.'),
    (3, 'La paridad como requisito democrático.'),
    (3, 'Construir conocimiento, el futuro digital y la inteligencia artificial sin sesgos de género.'),
    (3, 'Una inteligencia artifical sin sesgos de género.'),
    (3, 'Igualdad efectiva entre mujeres y hombres como catalizador del mundo rural.'),
    (3, 'Lucha contra la violencia machista.'),
    (4, 'Ni un paso atrás contra la violencia machista'),
    (4, 'Defender el pacto de estado contra la violencia de género.'),
    (4, 'Renovar el pacto de estado contra la violencia de género.'),
    (4, 'Menores huérfanos'),
    (4, 'Ciberviolencia. Combatir la violencia de género en el ámbito digital.'),
    (4, 'Seguir avanzando en la lucha contra la violencia machista.'),
    (3, 'Mujeres jovenes y redes sociales'),
    (4, 'Proteger a los menores de la pornografía'),
    (3, 'Las mujeres no son mercancías. Ni prostitución ni vientres de alquiler.'),
    (4, 'Abolir la prostitución y erradicar la trata de seres humanos.'),
    (4, 'No a los vientres de alquiler.'),
    (3, 'Más derechos y mejores vidas.'),
    (4, 'Una maternidad libremente decidida. Derechos sexuales y reproductivos'),
    (4, 'Mejorar la salud de las mujeres.'),
    (4, 'Lucha contra la pobreza de las mujeres'),

    (2, 'Bloque V. La España de la cohesión y del bienestar'),
    (3, 'Pensiones'),
    (4, 'Nuestra visión del sistema de pensiones'),
    (3, 'Apoyo a las familias y politicas del bienestar para todas las personas'),
    (4, 'Apoyo y protección a las familias'),
    (4, 'Refuerzo y consolidación del sistema de servicios sociales, como cuarto pilar del estado del bienestar, y desarrollo del sistema de promoción de la autonomía personal y atención a la dependencia'),
    (4, 'Reforma del Sistema de Promoción de la Autonomía Personal y Atención a la Dependencia'),
    (4, 'El desafío de la longevidad. Derechos para todas las edades.'),
    (4, 'Protección y promoción de los derechos de la Infancia'),
    (5, 'Garantía de rentas y apoyo a la crianza'),  # fuera del índice
    (5, 'Educación y cuidado de la primera infancia (0 a 3 años)'),  # fuera del índice
    (5, 'Salud'),  # fuera del índice
    (5, 'Vivienda'),  # fuera del índice
    (5, 'Participación infantil'),  # fuera del índice
    (5, 'Protección de la infancia'),  # fuera del índice
    (4, 'Tercer sector social, la economía solidaria y los agentes socioeconómicos, aliados estratégicos de las políticas sociales'),
    (3, 'La inclusión, una política de Estado'),
    (4, 'La inclusión social comienza en la lucha contra la desigualdad'),
    (4, 'Hacia un país con pobreza cero. El Ingreso Mínimo Vital'),
    (4, 'Sinhogarismo'),
    (3, 'Garantía efectiva de los derechos de las personas con discapacidad'),
    (4, 'La Inclusión Digital'),
    (4, 'Las situaciones de soledad y su repercusión en el bienestar y la calidad de vida de la ciudadanía'),
    (3, 'Sanidad'),
    (4, 'Refuerzo del Sistema Nacional de Salud'),
    (4, 'Acuerdo por la Sanidad, que incluirá medidas para las listas de espera y en favor de las y los profesionales sanitarios.'),
    (4, 'Pacto por la Salud Mental'),
    (4, 'Nuevos planes, más derechos y mejoras en el sistema'),
    (4, 'Plan Nacional para la Promoción de la Salud'),
    (4, 'Salud en el Trabajo'),
    (4, 'Prevención frente al Tabaquismo. Apostando por una generación libre de humos.'),
    (4, 'Drogas y Adicciones'),
    (3, 'Consumo'),
    (4, 'Una Compromiso por una mayor protección de las personas consumidoras y usuarias.'),
    (3, 'Diversidad'),
    (4, 'Personas con discapacidad, múltiple discriminación'),
    (4, 'La hora de la igualdad real para el colectivo LGTBI'),
    (4, '2030 hacia el fin del VIH'),
    (4, 'La lucha contra cualquier tipo de discriminación, el racismo y los discursos de odio.'),
    (4, 'Pueblo Gitano'),
    (3, 'Deporte, motor de salud y bienestar'),
    (3, 'Vivienda'),
    (4, 'Política de alquiler'),
    (4, 'Políticas para colectivos vulnerables'),
    (4, 'Rehabilitación'),
    (4, 'Innovación'),
    (4, 'Acceso de las personas jóvenes a la vivienda'),

    (2, 'Bloque VI: La España de las libertades y la convivencia'),
    (3, 'La mejor España que convive integrada y avanza en derechos'),
    (4, 'La cohesión territorial en una España plural'),
    (4, 'Un marco renovado de cogobernanza: cooperación y coordinación.'),
    (4, 'El impulso del municipalismo'),
    (4, 'Un modelo de financiación autonómica y local garante de los servicios de ciudadanía'),
    (4, 'Apoyo a las zonas afectadas por catástrofes naturales'),
    (3, 'La España de los nuevos derechos y libertades'),
    (4, 'Extensión y consolidación de nuevos derechos de las personas'),
    (5, 'Lucha contra la discriminación y en favor de los derechos humanos'),  # fuera del índice
    (5, 'Nuevos derechos medioambientales'),  # fuera del índice
    (5, 'Nuevos derechos para la sociedad digital'),  # fuera del índice
    (3, 'Seguridad ciudadana'),
    (4, 'Vive seguro como quieras'),
    (3, 'Una Administración pública inteligente, accesible y proactiva'),
    (4, 'Un empleo público a la altura de los desafíos de país'),
    (4, 'Modernización de la Administración Pública'),
    (3, 'Por una España que avanza en transparencia y calidad democrática'),
    (4, 'Transparencia e integridad'),
    (4, 'Rendición de cuentas y participación ciudadana'),
    (4, 'Democracia reforzada'),
    (3, 'Modernización de la Justicia.'),
    (4, 'Por una Justicia 5.0: una Justicia centrada en las personas.'),
    (4, 'Servicio público de Justicia.'),
    (4, 'Justicia eficiente y sostenible.'),
    (4, 'Consolidación de derechos y garantías de la ciudadanía.'),
    (4, 'Ocupación'),
    (4, 'Cogobernanza con las Comunidades Autónomas en materia de Justicia.'),
    (4, 'La Justicia española en Europa.'),
    (3, 'Memoria democrática, una cuestión de Estado'),
    (3, 'Una España que avanza en laicidad'),
    (3, 'Migración y asilo'),

    (2, 'Bloque VII: La España europea abierta al mundo'),
    (3, 'España, motor de Europa. Una Europa fuerte para una España fuerte.'),
    (3, 'Compromiso firme con la cooperación internacional por un entorno más próspero, justo y estable.'),
    (3, 'Soluciones multilaterales para los desafíos globales.'),
    (3, 'España liderando nuestras relaciones estratégicas.'),
    (4, 'América Latina, en el centro de la acción España y Europa.'),
    (4, 'Excelentes relaciones transatlánticas que contribuyen a nuestra seguridad'),
    (4, 'Relaciones bilaterales estratégicas con nuestros vecinos'),
    (4, 'Vecindad Sur: gestionando un espacio compartido'),
    (4, 'África'),
    (4, 'Relaciones con Asia-Pacífico.'),
    (4, 'España, referente en el mundo en la promoción de derechos.'),
    (4, 'Españoles y españolas en el exterior: las personas en el centro de la acción exterior'),
    (3, 'Defensa'),
    (4, 'España, un socio fiable para la seguridad internacional.'),
    (4, 'La Defensa al servicio de la ciudadanía y de la democracia.'),
    (4, 'Nuestro Ejército: la columna vertebral de nuestras Fuerzas Armadas.'),
]

TERM = tuple('.:;!?)»"”…')

CABECERA = re.compile(r'^#+\s*(LA MEJOR ESPAÑA|BLOQUE [IVX]+)\s*$')
PAGINA = re.compile(r'^\s*(-\s+)?\|?/\d+\|?\s*$')


def candidato(s):
    """Línea que puede ser un título: marcada como título o entera en negrita o cursiva."""
    t = s.strip()
    return (t.startswith('#') or re.match(r'^\*\*[^*]+\*\*$', t) is not None
            or re.match(r'^_[^_]+_$', t) is not None
            or re.match(r'^(UN PROGRAMA PARA|BLOQUE [IVX]+[:.])', t) is not None)


def limpiar(lineas):
    # 1. Desde la portadilla de la introducción (después del índice)
    ini = next(i for i, l in enumerate(lineas) if l.strip().startswith('UN PROGRAMA PARA LA MEJOR ESPAÑA'))
    ls = [l.rstrip() for l in lineas[ini:]]

    # 2. Cabeceras y números de página; se marca dónde había un salto de página
    sin, brk = [], False
    for l in ls:
        if CABECERA.match(l.strip()) or PAGINA.match(l):
            brk = True; continue
        if not l.strip():
            continue
        sin.append((l, brk)); brk = False

    # 3. Títulos en el orden del índice
    out = []  # (texto, es_titulo)
    k = 0
    i = 0
    while i < len(sin):
        l, brk = sin[i]
        s = l.strip()
        if candidato(s) and k < len(TITULOS):
            nv, tit = TITULOS[k]
            nt, nl = norm(tit), norm(plain(s))
            if nl == nt:
                # portadilla del bloque: el mismo título se repite enseguida en la página que lo abre
                if any(norm(plain(x)) == nt for x, _ in sin[i + 1:i + 4]):
                    i += 1; continue
                out.append(('#' * nv + ' ' + tit, True)); k += 1; i += 1; continue
            if nl and nt.startswith(nl + ' ') and i + 1 < len(sin) and norm(plain(nl + ' ' + sin[i + 1][0])) == nt:
                out.append(('#' * nv + ' ' + tit, True)); k += 1; i += 2; continue
        if re.match(r'^BLOQUE [IVX]+[:.]', s):
            # portadilla del bloque VI, que el PDF numera «BLOQUE VII»: repite el título que sigue
            i += 1; continue
        if s.startswith('#'):
            t = plain(s)
            # párrafo en negrita tomado por título, o la firma de la introducción
            s = t if t.startswith('Madrid') else f'**{t}**'
            l = s
        # salto de página a media frase: se une aunque siga en mayúscula
        if brk and out and not out[-1][1] and not re.match(r'^(\s*[-*]\s|#)', l):
            p = out[-1][0].rstrip()
            pp = p[:-2].rstrip() if p.endswith('**') else p
            if not pp.endswith(TERM) and not re.match(r'^\*\*[^*]+\*\*$', p):
                cur = s
                if p.endswith('**') and cur.startswith('**'):
                    p, cur = p[:-2].rstrip(), cur[2:]
                out[-1] = ((p[:-1] + cur) if re.search(r'[a-záéíóúñ]-$', p) else (p + ' ' + cur), False)
                i += 1; continue
        out.append((l, False)); i += 1
    faltan = [t for _, t in TITULOS[k:]]
    if faltan:
        raise SystemExit(f'Títulos no encontrados a partir de: {faltan[0]!r}')

    res = []
    for l, tit in out:
        if not tit:
            # número de página que la conversión dejó dentro de la línea: «nuestra** /26 **seguridad»
            l = re.sub(r'\*\* /\d{1,3} \*\*', ' ', l)
            l = re.sub(r' /\d{1,3}(?= |$)', '', l)
        # viñeta partida en dos: «- … en convivencia desde» + «- modelos de …»
        if (re.match(r'^- (\*\*)?[a-záéíóúñ]', l) and res and res[-2].startswith('- ')
                and not res[-2].rstrip('* ').endswith(TERM)):
            res[-2] = res[-2].rstrip() + ' ' + l[2:]
            continue
        # subpuntos: la conversión sangra con 3 espacios por nivel; se dejan en 2
        m = re.match(r'^( +)([-*] )(.*)$', l)
        if m:
            l = '  ' * (len(m.group(1)) // 3) + '- ' + m.group(3)
        # espacio que la conversión mete entre el cierre de negrita y la puntuación: «**texto** ,»
        l = re.sub(r'\*\* +([,.;:])', r'**\1', l)
        res += [l, '']
    return [TITULO, ''] + res
