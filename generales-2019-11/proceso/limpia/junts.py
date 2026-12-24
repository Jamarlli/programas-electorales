"""Limpieza propia del programa de Junts per Catalunya «Eleccions al Congrés i al Senat. Programa electoral. 10 de
novembre de 2019» (generales del 10 de noviembre de 2019). En catalán.

Estructura del PDF (112 páginas, InDesign, creado el 4-11-2019): portada, una cita del president Puigdemont (p. 2),
el «Manifest electoral de Junts per Catalunya» en diez puntos numerados (p. 3), índice (pp. 4-7) y tres partes con
portadilla («JUNTS, GUANYEM», «PER LA INDEPENDÈNCIA, NI UN VOT ENRERE», «PER CATALUNYA, NI UN VOT ENRERE»), con
capítulos en Druk de 30 pt, apartados en mayúsculas (AkzidenzGrotesk Medium), y debajo títulos en negrita y títulos
subrayados. Cabeceras y pies: «JUNTS PER CATALUNYA», «PROGRAMA ELECTORAL — ELECCIONS AL CONGRÉS I AL SENAT — 10 N 2019»
y número de página.
- Títulos: la conversión les pone niveles al azar, deja algunos sin «#» y pierde los que abren página (p. 20, 22,
  30, 34, 43, 45, 58, 59, 65, 79, 87, 92, 104 y 106). Cada título se fija por su texto en TITULOS, en el orden del
  documento; los perdidos se insertan delante de la línea con que empiezan en el PDF (ANCLA).
  Partes -> ##, capítulos -> ###, apartados en mayúsculas -> ####, negritas -> #####, subrayados -> ######
  (los subrayados que cuelgan directamente de un apartado, ##### ; las dos negritas que cuelgan directamente del
  capítulo «Enfortim l’estat del benestar», ####).
- Manifest: los diez puntos «**N** — **Lema.** …» pasan a medidas «N. **Lema.** …»; el punto 6, que la conversión
  pone al final (es el último de la primera columna), vuelve a su sitio.
- Medidas: las viñetas del PDF («ᙨ»), que llegan como «- ᙨ»; las subviñetas quedan como subpuntos. Dos viñetas en
  la misma línea se separan; las viñetas que son el final de la anterior cortado por el salto de página se unen.
- En «Política energètica» y «Garantir la competitivitat empresarial» las viñetas de primer nivel son solo
  rótulos («Reducció de la tarifa», «En la internacionalització:»…): pasan a título y sus subviñetas, que son las
  medidas, a primer nivel.
- Viñetas que solo introducen la lista que sigue («Des de la perspectiva de l’accés a l’habitatge…:») pasan a
  párrafo, y las entradas en negrita («Per això:», «Entre les mesures a endegar:»…) que la conversión da como
  títulos, también.
- Listas que no son medidas (las incapacitats de l’Estat, l’ordre de prioritats, les xifres del 155, els greuges
  unilaterals): van en un solo bloque con su párrafo de entrada. La lista de lleis a derogar es una sola medida
  con subpuntos.
- Los párrafos de «Greuges en diferents àmbits i sectors» que empiezan en negrita son exposición: quedan como
  párrafos.
- Se quitan el índice, una cabecera «JUNTS PER CATALUNYA» en medio de una medida y un «###» vacío; se reparan dos
  títulos con la ligadura «fi» perdida, palabras partidas con guion y espacio («elaborar- la») y un «***» suelto.
"""
import re

from clean import norm, plain

TITULO = '# Eleccions al Congrés i al Senat. Programa electoral. 10 de novembre de 2019'

# (nivel, título, ancla): ancla = comienzo de la línea delante de la cual va el título si la conversión lo perdió
TITULOS = [
    (2, 'Manifest electoral de Junts per Catalunya', None),
    (2, 'Junts, guanyem', None),
    (3, 'La veu lliure de Catalunya', None),
    (3, 'El vot útil és Junts per Catalunya', None),
    (2, 'Per la independència, ni un vot enrere', None),
    (3, 'Democràcia i limitació de drets fonamentals', None),
    (4, 'Llibertat, amnistia i prou vulneració de drets fonamentals', None),
    (4, 'Acabar amb les negatives al diàleg i amb les retallades a l’autogovern', None),
    (4, 'Mesures recentralitzadores', None),
    (4, 'Limitació de les llibertats', None),
    (4, 'Judicialització de la política', None),
    (4, 'El 155 CE i els seus efectes', None),
    (3, 'Ofegament econòmic i financer', None),
    (4, 'Incompliments d’execució de les inversions pressupostades', None),
    (4, 'Baix pes de la inversió de l’Estat a Catalunya', None),
    (4, 'Impagament de la disposició addicional 3a de l’Estatut', None),
    (4, 'Dèficit fiscal estructural', None),
    (4, 'Objectiu de dèficit', None),
    (4, 'Model de finançament', None),
    (4, 'Limitació de mesures tributàries per incrementar ingressos', None),
    (4, 'Tutela financera i accés al crèdit', None),
    (3, 'Greuges en diferents àmbits i sectors', None),
    (4, 'Polítiques socials i d’ocupació', None),
    (4, 'Ensenyament', None),
    (4, 'Salut', None),
    (4, 'Justícia i seguretat', None),
    (4, 'Infraestructures i economia productiva', 'Any rere any s’incompleixen les inversions'),
    (4, 'Cultura, llengua i esport', '**Menysteniment de la llengua catalana.**'),
    (4, 'Acció exterior', None),
    (2, 'Per Catalunya, ni un vot enrere', None),
    (3, 'Enfortim l’estat del benestar. Reduïm les desigualtats', None),
    (4, 'Per tenir un estat del benestar, cal tenir un estat.', None),
    (4, 'Per un nou contracte social i generacional', None),
    (4, 'Lluitar contra la pobresa, fer efectiva la inclusió social i garantir el treball digne', None),
    (4, 'Suport a les famílies amb nens', None),
    (4, 'Més recursos per a polítiques d’habitatge social', None),
    (4, 'Polítiques de joventut. Formació, accés al mercat laboral i a l’habitatge',
     'Els joves són el futur de qualsevol societat.'),
    (4, 'Pensions. Garantir-les, recuperar el poder adquisitiu', None),
    (4, 'Persones en situació de dependència, promoció de l’autonomia personal i gent gran', None),
    (4, 'Atenció a les persones amb discapacitat: igualtat d’oportunitats',
     'Malgrat les dificultats dels darrers anys, cal seguir treballant per avançar en els drets'),
    (4, 'Resposta al repte de les migracions i l’acollida i integració de les persones refugiades', None),
    (4, 'Suport i col·laboració amb el tercer sector social i el voluntariat, impuls a la innovació social', None),
    (4, 'Salut: un servei sanitari universal de qualitat i eficaç', None),
    (4, 'Ensenyament. Defensem el model educatiu català amb un sistema educatiu propi', None),
    (4, 'Enfortir els ensenyaments de les universitats', None),
    (4, 'Igualtat de gènere, feminismes i lluita contra la violència masclista',
     'Quan parlem d’igualtat de gènere, parlem d’un problema estructural'),
    (4, 'Igualtat amb els col·lectius LGTBI i altres col·lectius discriminats',
     'Atacs o accions discriminatòries contra els col·lectius LGTBI'),
    (4, 'Cultura i llengua', None),
    (4, 'Esport. La visió catalana', None),
    (3, 'Una economia dinàmica, sostenible i al servei de les persones', None),
    (4, 'Més recursos i competències en el finançament de Catalunya', None),
    (5, 'La revisió del sistema de finançament de la Generalitat', None),
    (5, 'Pagar el deute de la disposició addicional tercera de l’Estatut', None),
    (5, 'Augmentar la inversió efectiva de l’Estat a Catalunya', None),
    (5, 'Recuperar les transferències de l’Estat a la Generalitat destinades a programes socials (dependència, '
        'infància, polítiques actives d’ocupació, etc.)', None),
    (5, 'Revisar el Fons de Facilitat Financera FFF', None),
    (5, 'Transformar crèdits en subvencions, a les activitats de recerca i innovació', None),
    (4, 'Ocupació: lluitar contra l’atur i la precarietat laboral. Millorar la qualitat de l’ocupació', None),
    (5, 'Polítiques per mantenir i crear llocs de treball, i per millorar-ne la qualitat', None),
    (6, 'Impuls al creixement competitiu i sostenible com a base de la creació d’ocupació', None),
    (6, 'Millorar salaris per dignificar l’ocupació i per ser més competitius', None),
    (5, 'Modificar la reforma laboral del 2012', None),
    (6, 'Minorar la dualitat en el mercat de treball', None),
    (5, 'Augmentar la seguretat i ocupabilitat dels treballadors: formació i acompanyament', None),
    (6, 'Més recursos per a les polítiques actives d’ocupació', None),
    (6, 'Millor formació per a l’ocupació', None),
    (6, 'Reforçar la protecció dels qui perden la feina', None),
    (5, 'Implementar polítiques actives específiques per a l’ocupació de diversos col·lectius',
     'Més ocupacions per als joves'),
    (6, 'Més ocupacions per als joves', None),
    (6, 'Atenció als treballadors més grans', '- La formació dels treballadors de més de quaranta-cinc anys'),
    (5, 'Suport a l’emprenedoria i al treball autònom', None),
    (6, 'Revisió de l’Estatut del Treball Autònom i de les cotitzacions socials', None),
    (6, 'Apropar la càrrega administrativa i fiscal a la realitat dels treballadors per compte propi', None),
    (6, 'Actualitzar la normativa que regula els TRADEs', None),
    (6, 'Suport a l’emprenedoria, a la solvència i a les segones oportunitats dels autònoms', None),
    (5, 'Salut en el treball. Prevenció de riscos laborals', None),
    (5, 'Mutualitats laborals', None),
    (5, 'Un mercat de treball més inclusiu i socialment responsable', None),
    (4, 'Una política econòmica per a un creixement de llarg termini, innovador i sostenible', None),
    (5, 'Invertir a Catalunya', None),
    (5, 'Impulsar la recerca i la innovació', None),
    (4, 'Política fiscal. Estimular l’economia, reduir les desigualtats',
     'Catalunya té un pes marginal en la definició de la política fiscal'),
    (4, 'Política financera. Més finançament a la inversió', None),
    (4, 'Política energètica: una energia sostenible, competitiva i segura', None),
    (4, 'Les polítiques d’impuls sectorial: agricultura, indústria, comerç, turisme i serveis', None),
    (5, 'Indústria', None),
    (5, 'Comerç', None),
    (5, 'Agricultura', None),
    (5, 'Turisme', None),
    (5, 'Logística', None),
    (4, 'Garantir la competitivitat empresarial', None),
    (4, 'Defensa de la petita i mitjana empresa i dels emprenedors', None),
    (4, 'Les infraestructures de futur: transport i comunicacions',
     'La Generalitat de Catalunya ha de ser el gestor de les principals infraestructures'),
    (5, 'Deutes pendents amb la Generalitat', None),
    (5, 'Ferrocarrils', None),
    (5, 'Xarxa viària', None),
    (5, 'Aeroports', None),
    (5, 'Ports', None),
    (5, 'Infraestructures hidràuliques i d’abastament d’aigua', None),
    (5, 'Transport', None),
    (6, 'Prioritzar la inversió pública sota criteris objectius de productivitat i d’eficiència social', None),
    (5, 'Tecnologies de la informació i de la comunicació', None),
    (6, 'Infraestructures TIC', None),
    (6, 'Serveis de telecomunicacions', None),
    (6, 'Indústria TIC', None),
    (6, 'Ciutat intel·ligents', None),
    (6, 'Neutralitat de la xarxa', None),
    (6, 'Ciberseguretat', None),
    (6, 'Societat digital', None),
    (6, 'Administració digital', None),
    (6, 'Consorci de la Zona Franca', None),
    (4, 'Compromesos amb un país més saludable, respectuós amb la natura i el medi ambient',
     'El canvi climàtic és un repte global, urgent i ineludible'),
    (3, 'Una administració al servei dels ciutadans', None),
    (4, 'Administració pública i ciutadania', None),
    (5, 'L’aplicació de l’art. 155 de la Constitució pactada per PP, PSOE i C’s va ser il·legal i serà il·legal '
        'si es torna a aplicar', None),
    (5, 'L’impacte de l’aplicació del art.155 CE sobre l’administració de la Generalitat',
     'L’impacte d’aquella decisió d’aplicar el 155 CE'),
    (5, 'L’aplicació de l’art.155 CE sobre l’administració local catalana', None),
    (5, 'Denunciar el bloqueig del superàvit dels ajuntaments', None),
    (5, 'Reivindiquem la competència de la Generalitat en administracions locals', None),
    (5, 'Derogar la Llei de Reforma i Sostenibilitat de l’Administració Local (LRSAL)', None),
    (4, 'L’administració de justícia', None),
    (4, 'Seguretat i defensa', None),
    (4, 'Mitjans de comunicació', None),
    (4, 'Catalunya i les polítiques europea i exterior', None),
    (4, 'Millorar la cooperació amb el desenvolupament', 'Catalunya sempre s’ha destacat per la seva predisposició'),
    (4, 'Donar resposta al problema dels refugiats', None),
    (4, 'Governança i regeneració democràtica', 'Catalunya sempre ha reclamat governança de proximitat'),
    (5, 'Millora de la qualitat democràtica', None),
    (5, 'Millora de la transparència, la participació. L’avaluació i la rendició de comptes', None),
    (5, 'La lluita contra la corrupció', None),
    (5, 'Donar suport a les conclusions de la Comissió d’Estudi del Parlament de Catalunya de les Mesures de Lluita '
        'contra la Corrupció per a la Regeneració Democràtica per ser aplicades al conjunt de l’Estat.', None),
    (6, 'Regular amb credibilitat els aforaments', None),
    (5, 'Desfranquització de la vida institucional, política i ciutadana de l’estat espanyol', None),
]
# entradas en negrita que la conversión da como títulos: pasan a párrafo
ENTRADAS = ('Per això:', 'Des de la perspectiva fiscal i pressupostària, proposem:',
            'Des de la perspectiva de la llengua:', 'Entre les mesures a endegar:', 'Addicionalment promourem:')
# viñetas que solo introducen la lista que sigue: pasan a párrafo
VINETAS_ENTRADA = ('Des de la perspectiva de l’accés a l’habitatge i de polítiques d’emancipació:',
                   'Addicionalment, hi ha diverses mesures fiscals puntuals',
                   'En matèria de defensa cal una triple actuació:')
# viñetas de primer nivel que son rótulos de las de segundo: pasan a título (#####) y sus subviñetas, a medidas
ROTULOS = ('Polítiques d’estalvi, eficiència energètica i baixes emissions aplicades a:',
           'Augmentar l’ús de les fonts d’energia renovables, fonamentalment les autòctones:',
           'Potenciar el vehicle elèctric:', 'Democratització de l’energia, participació social en el nou model energètic.',
           'Reducció de la tarifa', 'Decidir sobre la política energètica', 'Lluitar contra la pobresa energètica',
           'Sobre el tancament de les nuclears', 'En la internacionalització:', 'En la innovació empresarial:',
           'En l’emprenedoria:')
# listas que no son medidas: van en un bloque con su párrafo de entrada
LLISTES = ('L’exili i els presos polítics evidencien', 'Fa falta un canvi absolut de prioritats.',
           'L’impacte d’aquella decisió d’aplicar el 155 CE', 'A aquesta realitat hi hem d’afegir altres temes')
# lista de leyes a derogar: una medida con subpuntos
DEROGAR = 'Entre les reformes que legislatives recents que cal derogar citar:'
ARREGLOS = [
    ('Millorar salaris per dignifcar li ’ocupació', 'Millorar salaris per dignificar l’ocupació'),
    ('càrrega administrativa i fscal a la realitat dels treballadors per compte propii',
     'càrrega administrativa i fiscal a la realitat dels treballadors per compte propi'),
    ('s’ha d’in- crementar', 's’ha d’incrementar'),
    ('de la no- prevenció', 'de la no-prevenció'),
    ('Alba- CELLS', 'Alba-CELLS'),
    ('l’1% del PIB. ***', 'l’1% del PIB.'),
]


def clave(s):
    return norm(plain(s))


def limpiar(lineas):
    b = [l.rstrip() for l in lineas]
    for a, z in ARREGLOS:
        b = [l.replace(a, z) for l in b]
    # palabras partidas con guion y espacio: «elaborar- la»
    b = [re.sub(r'(\w)- (la|les|lo|los|ho|hi|se|ne|li)\b', r'\1-\2', l) for l in b]
    # índice
    i0 = next(i for i, l in enumerate(b) if plain(l) == 'ÍNDEX')
    i1 = next(i for i, l in enumerate(b) if i > i0 and l.startswith('## JUNTS, GUANYEM'))
    b = b[:i0] + b[i1:]
    b = [l for l in b if l.strip() and plain(l) not in ('', 'JUNTS PER CATALUNYA')]

    assert plain(b[0]) == 'ELECCIONS AL CONGRÉS I AL SENAT PROGRAMA ELECTORAL 10 DE NOVEMBRE DE 2019', b[0]
    b = b[1:]

    # manifest: punts numerats, el 6 al seu lloc
    pts = {}
    out = []
    for l in b:
        m = re.match(r'^\*\*(\d+)\*\* — (.*)$', l)
        if m:
            pts[int(m.group(1))] = f'{m.group(1)}. {m.group(2)}'
            if len(pts) == 10:
                out += [pts[k] for k in range(1, 11)]
            continue
        out.append(l)
    assert sorted(pts) == list(range(1, 11)), sorted(pts)
    b = out

    # viñetas: dos en una línea, continuaciones cortadas por el salto de página
    out = []
    for l in b:
        m = re.match(r'^(\s*)- ᙨ\s*(.*)$', l)
        if not m:
            assert 'ᙨ' not in l, l
            out.append(l)
            continue
        sang = '  ' if m.group(1) else ''
        trozos = [t.strip() for t in m.group(2).split('ᙨ')]
        t0 = trozos[0]
        prev = out[-1] if out else ''
        if prev.lstrip().startswith('- ') and not prev.endswith(('.', ';', ':', ',')) and (
                t0[:1].islower() or t0.startswith('Integració (FAMI)')):
            out[-1] = prev + ' ' + t0
        else:
            out.append(f'{sang}- {t0}')
        out += [f'{sang}- {t}' for t in trozos[1:]]
    b = out

    # títulos
    out, k = [], 0
    for l in b:
        if k < len(TITULOS) and TITULOS[k][2] and l.startswith(TITULOS[k][2]):
            n, t, _ = TITULOS[k]
            out.append('#' * n + ' ' + t)
            k += 1
        if k < len(TITULOS) and len(l) < 260 and clave(l) == norm(TITULOS[k][1]):
            n, t, _ = TITULOS[k]
            out.append('#' * n + ' ' + t)
            k += 1
            continue
        if l.startswith('#'):
            p = plain(l)
            if p in ENTRADAS:
                out.append(f'**{p}**')
                continue
            if p == 'President Carles Puigdemont':
                out.append(f'**{p}**')
                continue
            raise AssertionError(f'título inesperado: {l} (esperado {TITULOS[k][1] if k < len(TITULOS) else "-"})')
        out.append(l)
    assert k == len(TITULOS), f'título no encontrado: {TITULOS[k]}'
    b = out

    # viñetas de entrada -> párrafo
    b = [l[2:] if l.startswith('- ') and l[2:].startswith(VINETAS_ENTRADA) else l for l in b]

    # rótulos -> título, y sus subviñetas -> medidas
    out, sube, n = [], False, 0
    for l in b:
        if l.startswith('- ') and l[2:] in ROTULOS:
            out.append('##### ' + l[2:].rstrip(':.'))
            sube, n = True, n + 1
            continue
        if sube and l.startswith('  - '):
            out.append(l[2:])
            continue
        sube = False
        out.append(l)
    assert n == len(ROTULOS), n
    b = out

    # bloques
    res, i = [TITULO], 0
    while i < len(b):
        l = b[i]
        if l.startswith(LLISTES) or l == DEROGAR:
            j = i + 1
            while j < len(b) and b[j].startswith('- '):
                j += 1
            assert j > i + 1, l
            if l == DEROGAR:
                res.append('\n'.join(['- ' + l] + ['  ' + x for x in b[i + 1:j]]))
            else:
                res.append('\n'.join(b[i:j]))
            i = j
            continue
        res.append(l)
        i += 1
    for ini in LLISTES + (DEROGAR,):
        assert sum(1 for l in res if l.lstrip('- ').startswith(ini)) == 1, ini
    return [x for l in res for x in (l, '')]
