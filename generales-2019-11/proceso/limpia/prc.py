"""Limpieza propia de «Cantabria gana», el folleto del PRC para las generales de 2019 (24 páginas).

- Fuera: portada (p. 1), listas de candidatos (pp. 22-23), contraportada (p. 24), cabeceras «CANTABRIA GANA» y pies
  de foto con el nombre del candidato.
- El bruto mezcla columnas en las pp. 6, 14, 16 y 18 y deja como «texto de imagen» el título de la p. 4 y toda la
  p. 8: se ponen en el orden de la página (ARREGLOS y PAGINA_8). «Promoveremos iniciativas para» está en la p. 18
  casi tapado por el fondo verde, justo antes de «impulsar políticas de desarrollo rural».
- El logotipo del PRC que hace de palabra en dos títulos (pp. 8 y 21) se escribe «PRC».
- Medidas: los párrafos que son propuestas (MEDIDAS), los puntos de la deuda histórica y los tres compromisos
  ferroviarios. Las conexiones ferroviarias y las carreteras son una medida cada una, con su lista de subpuntos.
"""
import re

ARREGLOS = (
    ('¿Para qué?<br>', '## ¿Para qué?'),
    ('a Cantabria en_\n\n_Madrid?_', 'a Cantabria en Madrid?_'),
    ('**_Cantabria necesita presencia y reivindicación_** El Partido Regionalista ha sido una fuerza **_en Madrid_** '
     'política decisiva', '## Cantabria necesita presencia y reivindicación en Madrid\n\nEl Partido Regionalista ha '
     'sido una fuerza política decisiva'),
    ('siempre en manos y al servicio\n\nde los grandes', 'siempre en manos y al servicio de los grandes'),
    ('de los problemas. Reclamando', 'de los problemas.\n\nReclamando'),
    ('Comunidad Autónoma de\n\nmanera efectiva', 'Comunidad Autónoma de manera efectiva'),
    ('Puerto de Los Tornos\n\n- (Lanestosa- límite', 'Puerto de Los Tornos (Lanestosa- límite'),
    ('acceso directo\n\na Valderredible', 'acceso directo a Valderredible'),
    ('especialmente la\n\nlicitación', 'especialmente la licitación'),
    ('la cofinanciación\n\n### **_Cantabria se sube al tren del futuro_**\n\ndel **Centro',
     'la cofinanciación del **Centro'),
    ('de la UNESCO\n\ncomo Patrimonio', 'de la UNESCO como Patrimonio'),
    ('**traslado a Cantabria de la sede**\n\ndel Organismo', '**traslado a Cantabria de la sede** del Organismo'),
    ('### **_No somos más que nadie, pero tampoco_** El bienestar y la calidad de vida de los cántabros **_menos_**',
     '## No somos más que nadie, pero tampoco menos'),
    ('impulsar políticas de desarrollo rural', 'Promoveremos iniciativas para impulsar políticas de desarrollo rural'),
    ('\n\nPromoveremos iniciativas para\n\n', '\n\n'),
    ('las medidas necesarias\n\n- para garantizar la dignidad', 'las medidas necesarias para garantizar la dignidad'),
    ('no vuelvan a ser\n\nignoradas', 'no vuelvan a ser ignoradas'),
    ('C O N E L **E N M A D R I D**', '## Cantabria gana con el PRC en Madrid'),
)
TITULOS = {
    'Después de 40 años de dedicación exclusiva a Cantabria, el PRC se propone dar el salto a Madrid': '##',
    '¿Cuánto vale tu voto en Madrid?': '##',
    'Otra forma de hacer política': '##',
    'Infraestructuras para el progreso y la competitividad de Cantabria': '###',
    'Una financiación autonómica justa y acorde al coste real de los servicios, que no es el mismo en toda España': '###',
    'La lucha contra el despoblamiento rural: recuperar la vitalidad de nuestros pueblos': '###',
    'La deuda histórica del Estado con Cantabria': '###',
    'Más Cantabria, el compromiso de los representantes regionalistas con Cantabria desde Madrid': '##',
    '“Un acuerdo para Cantabria en materia ferroviaria”': '###',
}
PAGINA_8 = '''## El PRC te ofrece un voto útil y con garantías

Porque goza de la independencia necesaria para defender las prioridades y mandatos de la Comunidad Autónoma.

Nuestro voto ni está, ni estará nunca cautivo de intereses partidistas ajenos a nuestra tierra. Cantabria es nuestro \
único objetivo.

Te ofrecemos una voz propia en defensa de Cantabria y también de España frente a los desafíos soberanistas.'''
MEDIDAS = ('**Queremos demostrar en el Congreso', 'Cantabria en el mapa de las conexiones', 'Ejecución de los proyectos',
           '**El futuro del Puerto', 'Necesitamos la implicación', 'El **aeropuerto Seve', 'Demandaremos ayuda',
           'Instaremos al Gobierno', 'Propugnaremos el', 'Impulsaremos el cumplimiento', 'No vamos a transigir',
           'Promoveremos iniciativas', 'Reclamaremos ', 'Exigiremos ', 'Reivindicaremos ', 'En el marco del Pacto',
           '1º ', '2º ', '3º ')
SUBPUNTOS = ('Con honradez', 'Con cercanía', 'Con sentido común', 'Reclamando un trato', 'Hablando siempre',
             'Y defendiendo al mismo', 'Con la inclusión', 'Con avances', 'Con las necesarias', 'Con partidas',
             'Con la supresión', 'Con un Plan', 'Tercer carril', 'Mejora integral', 'N-621 Potes', 'Variante de Potes',
             'Mejora de la N-629', 'Enlace de la A-67', 'Los tramos pendientes')
FUERA = re.compile(r'C ?A ?N ?T ?A ?B ?R ?I ?A ?G ?A ?N ?A|www\.prc\.es|\*\*José María Mazón\*\*|\*\*Miguel Ángel Revilla')


def limpiar(lineas):
    t = '\n'.join(l.strip() for l in lineas)
    t = t[:t.index('## **_Un equipo ganador')]
    t = re.sub(r'^te<br>ofrece un voto<br>.*$', lambda m: PAGINA_8, t, flags=re.M)
    t = re.sub(r'\n{3,}', '\n\n', t)
    for viejo, nuevo in ARREGLOS:
        assert t.count(viejo) == 1, (t.count(viejo), viejo)
        t = t.replace(viejo, nuevo)
    out, tren = ['# Cantabria gana'], False
    for b in re.split(r'\n\s*\n', t):
        b = re.sub(r'\s+', ' ', re.sub(r'^- ', '', b.strip()))
        b = re.sub(r'(?<=\*\*) (?=[.,)])', '', b).replace('( **', '(**')
        limpio = re.sub(r'^#+ |[*_]', '', b).strip()
        if not b or FUERA.search(b):
            continue
        if limpio == 'Cantabria se sube al tren del futuro':
            if not tren:
                out.append('## ' + limpio)
            tren = True
        elif limpio in TITULOS:
            out.append(f'{TITULOS[limpio]} {limpio}')
        elif b.startswith('Nuestra presencia en Madrid será clave'):
            out.insert(-1, b)  # en la p. 14 va en la columna de la izquierda, antes del puerto
        else:
            out.append(('- ' if b.startswith(MEDIDAS) else '  - ' if b.startswith(SUBPUNTOS) else '') + b)
    return '\n\n'.join(out).split('\n')
