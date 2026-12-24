"""Limpieza propia del programa de Junts per Catalunya «Programa electoral. Per Catalunya.» (generales del 23 de julio de 2023).

Copia publicada por ABC (151 páginas, autor «Junts per Catalunya», creada el 19-7-2023). Estructura del PDF:
portada, índice (pp. 2-3), introducción «Per Catalunya.» y tres capítulos numerados en mayúsculas
(«1. PER RECUPERAR…»), con apartados «a.», «b.»… (o «A.», «B.», «C.» en el tercero), subapartados
«i.», «ii.»… subrayados y, debajo, títulos subrayados o en negrita sin numerar.
- La conversión pone los títulos con niveles al azar (o sin «#»): cada título se fija por su texto en TITULOS,
  en el orden del documento, y los que el PDF da en mayúsculas pasan a minúsculas normales.
  Capítulos -> ##, apartados -> ###, subapartados i./ii. -> ####, y debajo ##### y ######.
- Las medidas son las viñetas del PDF («●»), que ya llegan como «- ». Las subviñetas («○», «■») quedan
  sangradas como subpuntos de su medida.
- En «Polítiques per als joves» y en «Llengua» las viñetas de primer nivel son solo rótulos («Formació:»,
  «El català a Europa:»…): pasan a título y sus subviñetas, que son las medidas, a primer nivel.
- Viñetas que son solo una entrada («Davant d’aquest fet llargament denunciat proposem:»…) pasan a párrafo.
- Reparaciones de la conversión: viñetas «●»/«○» sin convertir, la lista numerada 1-7 de grans demandes
  con sangría de más, subviñetas que en el PDF son de primer nivel (justicia, discapacidad), trozos de una
  medida cortados en otra línea («Aprovació BOE: …», «de lloguer en sòls…», «patrimoni cultural.») y una
  frase partida por un resaltado («de s et-cents milions d’euro s es»).
"""
import re
from clean import norm, plain

TITULO = '# Programa electoral. Per Catalunya.'

# (nivel, título) en el orden del documento
TITULOS = [
    (2, 'Per Catalunya.'),
    (3, 'A què respon el nostre programa electoral? Què està en joc en aquestes eleccions?'),
    (3, 'Ja n’hi ha prou'),
    (3, 'Per Catalunya.'),
    (4, 'La coalició'),
    (3, 'La candidatura'),
    (2, '1. Per recuperar els nostres drets polítics i llibertats'),
    (3, 'a. Perquè ja n’hi ha prou.'),
    (4, 'i. Vulneració de drets fonamentals dels catalans.'),
    (5, 'Antecedents'),
    (5, 'Estratègia general'),
    (5, 'Estratègia a les Corts Generals'),
    (4, 'ii. Diferents governs, els mateixos greuges.'),
    (4, 'Memorial actualitzat de greuges en diferents àmbits i sectors'),
    (5, '1. Infraestructures'),
    (5, '2. Economia productiva'),
    (5, '3. Polítiques socials i d’ocupació'),
    (5, '4. Ensenyament'),
    (5, '5. Salut'),
    (5, '6. Justícia i seguretat'),
    (5, '7. Cultura, llengua i esport'),
    (5, '8. Acció exterior'),
    (4, 'iii. Pèrdua d’autogovern i vulneracions competencials'),
    (5, 'Alguns projectes de llei aprovats amb afectació competencial aquesta passada legislatura'),
    (3, 'b. Perquè cal fer front a la repressió politicojudicial i impulsar una regeneració democràtica'),
    (4, 'Acció política i denúncia'),
    (4, 'Prendre la iniciativa'),
    (3, 'c. Perquè cal perseverar en l’acció exterior'),
    (4, 'Catalunya i la Unió Europea'),
    (4, 'Catalunya i l’acció exterior'),
    (2, '2. Per fer respectar els nostres drets econòmics i fiscals'),
    (3, 'a. Dèficit fiscal i de finançament estructurals'),
    (4, 'i. Dèficit fiscal'),
    (4, 'ii. Infrafinançament injust de Catalunya'),
    (4, 'iii. La trampa del FLA'),
    (3, 'b. Dèficit estructural d’inversions'),
    (4, 'i. Incompliment d’execució d’inversions'),
    (4, 'ii. Baix pes de la inversió de l’Estat a Catalunya'),
    (5, 'Augmentar la inversió efectiva de l’Estat a Catalunya'),
    (4, 'iii. Impagament disposició addicional tercera de l’EAC'),
    (3, 'c. Dèficit d’infraestructures'),
    (4, 'i. Aeroports'),
    (4, 'ii. Ferrocarrils'),
    (4, 'iii. Ports'),
    (4, 'iv. Transport'),
    (4, 'v. Infraestructures hidràuliques i d’abastament d’aigua'),
    (4, 'vi. Xarxa viària'),
    (4, 'vii. Tecnologies de la informació i de la comunicació'),
    (5, 'Infraestructures TIC'),
    (5, 'Serveis de telecomunicacions'),
    (5, 'Serveis de plataformes digitals'),
    (5, 'Indústria TIC'),
    (5, 'Regulació de la intel·ligència artificial'),
    (5, 'Ciberseguretat'),
    (5, 'Societat digital'),
    (5, 'Administració digital'),
    (3, 'd. Posar l’economia i l’ocupació al servei de Catalunya'),
    (4, 'I. Política econòmica'),
    (4, 'ii. Política fiscal. Estimular l’economia, reduir les desigualtats'),
    (4, 'iii. Política financera. Al costat de l’economia productiva'),
    (4, 'iv. Polítiques d’ocupació i treball autònom'),
    (5, 'Polítiques per mantenir i crear llocs de treball, i per millorar-ne la qualitat.'),
    (6, 'Impuls al creixement competitiu i sostenible com a base de la creació d’ocupació'),
    (6, 'Millorar salaris per dignificar l’ocupació i per ser més competitius'),
    (5, 'Augmentar la seguretat i ocupabilitat dels treballadors: formació i acompanyament'),
    (6, 'Més recursos per a les polítiques actives d’ocupació'),
    (6, 'Millor formació per a l’ocupació'),
    (6, 'Reforçar la protecció dels qui perden la feina'),
    (5, 'Implementar polítiques actives específiques per a l’ocupació de diversos col·lectius'),
    (6, 'Més ocupacions per als joves'),
    (6, 'Atenció als treballadors més grans'),
    (6, 'Suport a l’emprenedoria i al treball autònom'),
    (6, 'Revisió de l’Estatut del treball autònom i de les cotitzacions socials'),
    (6, 'Apropar la càrrega administrativa i fiscal a la realitat dels treballadors per compte propi'),
    (6, 'Actualitzar la normativa que regula els TRADEs'),
    (6, 'Suport a l’emprenedoria, a la solvència i a les segones oportunitats dels autònoms'),
    (6, 'Salut en el treball. Prevenció de riscos laborals'),
    (6, 'Mutualitats laborals'),
    (6, 'Un mercat de treball més inclusiu i socialment responsable'),
    (4, 'v. Polítiques sectorials'),
    (5, '1. Agricultura'),
    (5, '2. Comerç'),
    (5, '3. Indústria'),
    (5, '4. Turisme'),
    (5, '5. Competitivitat empresarial'),
    (5, '6. Defensa de la micro, petita i mitjana empresa i dels emprenedors'),
    (5, '7. Model energètic'),
    (6, 'Polítiques d’estalvi, eficiència energètica i baixes emissions'),
    (6, 'Augmentar l’ús de les fonts d’energia renovables, fonamentalment les autòctones'),
    (6, 'Potenciar una mobilitat sostenible i el vehicle elèctric'),
    (6, 'Democratització de l’energia, participació social en el nou model energètic i lluita contra la '
        'pobresa energètica'),
    (6, 'Decisió sobre política energètica'),
    (6, 'Mix elèctric i al tancament de les nuclears'),
    (6, 'Subhasta elèctrica'),
    (2, '3. Per fer créixer els nostres drets socials, culturals i mediambientals'),
    (3, 'A. Drets i polítiques socials'),
    (4, 'i. Pobresa, inclusió social i treball digne'),
    (4, 'ii. Suport a les famílies amb nens'),
    (4, 'iii. Polítiques d’habitatge social'),
    (4, 'iv. Polítiques per als joves'),
    (5, 'Formació'),
    (5, 'Accés a l’habitatge i polítiques d’emancipació'),
    (5, 'Accés a l’ocupació'),
    (5, 'Salut'),
    (5, 'Drets'),
    (4, 'v. Pensions'),
    (4, 'vi. Gent gran i persones en situació de dependència'),
    (4, 'vii. Persones amb discapacitat'),
    (4, 'viii. Cooperació amb la iniciativa social del tercer sector i el voluntariat'),
    (4, 'ix. Cooperació al desenvolupament'),
    (4, 'x. Fluxos migratoris i acollida de refugiats'),
    (4, 'xi. Salut'),
    (4, 'xii. Igualtat'),
    (5, 'Igualtat de gènere i lluita contra la violència masclista'),
    (5, 'Igualtat amb el col·lectiu LGTBI i altres col·lectius discriminats'),
    (4, 'xiii. Ensenyament'),
    (5, 'Defensem el model educatiu propi de Catalunya'),
    (5, 'Els reptes del sistema universitari i de recerca de Catalunya'),
    (4, 'xiv. Una administració pública al servei del ciutadà'),
    (5, 'Administracions locals'),
    (5, 'Govern obert'),
    (4, 'xv. Una Administració de justícia al servei del ciutadà.'),
    (5, '1. El finançament de la justícia'),
    (5, '2. El català a la justícia'),
    (5, '3. La defensa de les competències de la Generalitat de Catalunya en matèria de justícia, '
        'compliment de l’Estatut'),
    (5, '4. Justícia eficient i àgil al servei de la ciutadania i respectuosa amb els drets dels professionals'),
    (5, '5. Propostes de millora en els àmbits processal i penal'),
    (5, '6. Àmbit del dret, les entitats jurídiques i la mediació'),
    (5, '7. Memòria democràtica'),
    (5, '8. Altres'),
    (6, 'Secretaris i interventors'),
    (4, 'xvi. Seguretat i defensa'),
    (5, 'Àrea de Policia i Seguretat Ciutadana'),
    (6, 'Actuacions'),
    (5, 'Trànsit i seguretat viària'),
    (5, 'Emergències, protecció civil i resiliència'),
    (5, 'Ciberseguretat'),
    (5, 'Defensa'),
    (5, 'Addicionalment promourem'),
    (4, 'xvii. Esport'),
    (3, 'B. Drets i polítiques culturals i lingüístiques'),
    (4, 'i. Cultura i llengua.'),
    (5, 'Llengua.'),
    (6, 'El català a Europa'),
    (6, 'La disponibilitat lingüística dels serveis i empleats públics estatals'),
    (6, 'La llengua als mitjans audiovisuals'),
    (6, 'La defensa de la llengua també en les normes i estructures estatals'),
    (5, 'Patrimoni'),
    (5, 'Equipaments'),
    (5, 'Legislació'),
    (5, 'Creadors'),
    (4, 'ii. Mitjans de comunicació'),
    (3, 'C. Drets i polítiques mediambientals i animals'),
    (4, 'i. Natura, medi ambient i canvi climàtic'),
    (4, 'II. Benestar animal'),
]
# viñetas de primer nivel que son rótulos: pasan a título y sus subviñetas a primer nivel
ROTULOS = {norm(t) for t in ('Formació', 'Accés a l’habitatge i polítiques d’emancipació', 'Accés a l’ocupació',
                             'Salut', 'Drets', 'El català a Europa',
                             'La disponibilitat lingüística dels serveis i empleats públics estatals',
                             'La llengua als mitjans audiovisuals',
                             'La defensa de la llengua també en les normes i estructures estatals')}
# viñetas que solo introducen la lista que sigue: pasan a párrafo
ENTRADAS = ('Entre els aspectes a endegar:',
            'Addicionalment, hi ha diverses mesures fiscals puntuals')
# subviñetas que en el PDF son de primer nivel
A_PRIMER = ('Revisió dels mòduls de pagament', 'Participació en la gestió dels comptes',
            'Obligació dels jutges i fiscals', 'Impulsar la figura de l’assistent personal',
            'Elaborar polítiques d’habitatge que fomentin')
# viñetas de primer nivel que en el PDF son subviñetas (nivel 2 o 3)
A_SEGUNDO = ('Compensar la Generalitat per la insuficiència', 'Incorporar la variable cost de la vida')
A_TERCERO = ('És fonamental adequar la legislació fiscal en matèria d’IVA', 'Increment de despesa estructural',
             'Incrementar les aportacions de l’Estat en les següents', 'Defensar que la declaració de l’IRPF')
# llistes de dades que no són mesures: (primera línia o final, última línia)
LLISTES = [
    ('- Ley Orgánica 3/2020', '- Ley de Vivienda'),
    ('Àmbits en què Catalunya ha vist afectada la seva sobirania', '- Urbanisme'),
    ('es veuen en els següents exemples:', '- Desdoblament de la línia ferroviària'),
]
ARREGLOS = [
    ('de s et-cents milions d’euro s es', 'de set-cents milions d’euros es'),
    ('en tots els fonts :', 'en tots els fonts:'),
    ('- ● ', '- '),
]


def clave(s):
    return norm(re.sub(r'^\s*-\s+', '', plain(s)).rstrip(' .:'))


def limpiar(lineas):
    b = [l.rstrip() for l in lineas]
    # índice
    i0 = next(i for i, l in enumerate(b) if plain(l) == 'Índex')
    i1 = next(i for i, l in enumerate(b) if i > i0 and l.startswith('### PER CATALUNYA'))
    b = b[:i0] + b[i1:]
    for a, z in ARREGLOS:
        b = [l.replace(a, z) for l in b]
    # viñetas sin convertir
    out = []
    for l in b:
        l = re.sub(r'^●\s*', '- ', l)
        if '○' in l and l.startswith('- '):
            a, z = l.split('○', 1)
            out += [a.rstrip(), '', '   - ' + z.strip()]
            continue
        out.append(l)
    b = [l for l in out if l.strip()]

    # trozos de una medida cortados en otra línea
    out = []
    for l in b:
        s = l.strip()
        if out and (s.startswith(('Aprovació BOE', '- Aprovació BOE'))
                    or re.match(r'^\s+- [a-zà-ú]', l)
                    or s.startswith(('Som el tercer territori que més aporta', 'GRECO;', 'Salou fins a Tarragona'))):
            out[-1] = out[-1] + ' ' + re.sub(r'^- ', '', s)
            continue
        out.append(l)
    b = out

    # títulos
    out, k = b[:2], 0
    for l in b[2:]:
        c = clave(l)
        if k < len(TITULOS) and len(l) < 200 and c == norm(TITULOS[k][1].rstrip(' .:')):
            n, t = TITULOS[k]
            out.append('#' * n + ' ' + t.rstrip(':'))
            k += 1
            continue
        assert not l.startswith('#'), l
        out.append(l)
    assert k == len(TITULOS), f'título no encontrado: {TITULOS[k]}'
    b = out

    # rótulos, entradas y sangrías
    out, sube = [], False
    for l in b:
        s = l.strip()
        if l.startswith('#'):
            sube = clave(l) in ROTULOS
            out.append(l)
            continue
        if l.startswith('- ') and s[2:].startswith(ENTRADAS):
            out.append(s[2:])
            sube = True
            continue
        if re.match(r'^\s+(-|\d+\.)\s', l):
            t = l.lstrip()
            if sube or t[2:].startswith(A_PRIMER) or re.match(r'^[2-7]\. (Traspàs|Compliment|Pagament)', t):
                l = t
            elif t[2:].startswith(A_TERCERO):
                l = '    ' + t
            else:
                l = re.sub(r'^ {5,}', '    ', l)
                l = re.sub(r'^ {1,3}(?=\S)', '  ', l)
        else:
            sube = sube and (l.startswith('- ') or s[:1].islower())  # o continuació d'una línia tallada
            if l.startswith('- ') and s[2:].startswith(A_SEGUNDO):
                l = '  ' + s
        out.append(l)
    b = out

    assert [plain(l) for l in b[:2]] == ['PROGRAMA ELECTORAL', 'PER CATALUNYA.'], b[:2]
    b = [TITULO] + b[2:]
    # llistes de dades (lleis, àmbits, exemples): un sol bloc, no una mesura per línia
    for ini, fi in LLISTES:
        i = next(i for i, l in enumerate(b) if l.startswith(ini) or l.endswith(ini))
        j = next(j for j, l in enumerate(b) if j > i and l.startswith(fi))
        assert all(l.startswith('- ') for l in b[i + 1:j + 1]), b[i:j + 1]
        b = b[:i] + ['\n'.join(b[i:j + 1])] + b[j + 1:]
    return [x for l in b for x in (l, '')]
