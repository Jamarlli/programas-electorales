"""Paso 3 del método de temas: junta las propuestas de los lectores, mide cada asunto y lo anonimiza.

Uso: python -I pipeline/anonimizar.py <eleccion> [--semilla N]

Lee diseno/clave.json y todas las diseno/propuestas/propuesta-NN.json (las valida antes con validar_lectura.py:
si alguna falla, para). Escribe:

  diseno/anonimo/asuntos.json    {"asuntos": [{"clave": "P03:a07", "programa": "P03", "nombre", "descripcion",
                                  "terminos", "n", "pct", "muestras": [{"id": "x-00123", "texto": "…"}]}]}
                                  n: extractos del asunto; pct: su porcentaje sobre los extractos de su programa
                                  (con 4 decimales, para que validar_taxonomia.py pueda reconstruir el total);
                                  muestras: 3 extractos repartidos por el asunto, cortados a 300 caracteres
  diseno/anonimo/posturas.json   {"posturas": [{"programa", "asunto", "pregunta", "postura", "id": "x-…", "cita"}]}
  diseno/anonimo/programas.json  {"programas": [{"programa": "P03", "extractos", "idioma", "asuntos", "posturas"}]}
  diseno/clave-anonimo.json      la vuelta atrás (no la ven los diseñadores): x-… → id real, y de cada asunto
                                  su lote, su clave en la propuesta, su programa y sus ids reales

Cada partido pNN de la lectura pasa a ser PNN. Los ids de extracto pasan a ser opacos (x-00001…, en orden
aleatorio con la semilla; por defecto, la del reparto). Si un programa se leyó en varios tramos, sus asuntos se
numeran de nuevo (a01, a02…) y sus asuntos «presentacion» se juntan en uno (PNN:presentacion).
Solo biblioteca estándar.
"""
import random, sys, pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import argumento  # noqa: E402
from temas_comun import diseno, escribir, extractos, idioma, leer, por_partido, sufijo  # noqa: E402
from validar_lectura import validar  # noqa: E402

MUESTRAS, CORTE = 3, 300


def opciones(argv):
    o = {'semilla': None}
    i = 2
    while i < len(argv):
        if argv[i] == '--semilla' and i + 1 < len(argv):
            o['semilla'] = int(argv[i + 1]); i += 2
        else:
            sys.exit(__doc__)
    return o


def corta(s):
    s = ' '.join((s or '').split())
    return s if len(s) <= CORTE else s[:CORTE - 1].rstrip() + '…'


def repartidas(ids, k):
    if len(ids) <= k:
        return list(ids)
    return [ids[round(i * (len(ids) - 1) / (k - 1))] for i in range(k)]


def main():
    E = argumento(__doc__)
    o = opciones(sys.argv)
    d = diseno(E)
    clave = leer(d / 'clave.json')
    semilla = o['semilla'] if o['semilla'] is not None else clave['semilla']
    cod2p = clave['partidos']
    p2cod = {p: c for c, p in cod2p.items()}
    info = {p['id']: p for p in E.partidos()}
    xs = extractos(E)
    grupos = por_partido(xs)
    real = {x['id']: x for x in xs}

    # validar todas las propuestas
    fallos = []
    props = {}
    for nn in sorted(clave['lotes']):
        errores, _, _, prop = validar(E, nn)
        if errores:
            fallos.append(f'propuesta-{nn}: {len(errores)} errores (primero: {errores[0]})')
        props[nn] = prop
    if fallos:
        sys.exit('No se puede anonimizar; pasa antes validar_lectura.py en cada lote:\n  ' + '\n  '.join(fallos))

    # ids opacos
    todos = [x['id'] for x in xs]
    rng = random.Random(f'anonimizar:{semilla}')
    orden = todos[:]
    rng.shuffle(orden)
    ancho = max(5, len(str(len(orden))))
    opaco = {i: f'x-{k:0{ancho}d}' for k, i in enumerate(orden, 1)}

    def a_real(cod, i):
        return f'{cod2p[cod]}-{sufijo(i)}'

    # juntar por programa, en el orden de los tramos
    tramos = []   # (codigo, orden del tramo, nn, programa de la propuesta)
    for nn, resumen in clave['lotes'].items():
        for r in resumen:
            pr = next(p for p in props[nn]['programas'] if p['partido'] == r['partido'])
            t = int(r['tramo'].split('/')[0]) if r.get('tramo') else 1
            tramos.append((r['partido'], t, nn, pr))
    tramos.sort(key=lambda t: (t[0], t[1]))

    asuntos, posturas, programas, vuelta = [], [], [], {}
    for cod in sorted({t[0] for t in tramos}):
        P = 'P' + cod[1:]
        partido = cod2p[cod]
        total = len(grupos[partido])
        renombre = {}          # (nn, clave) → clave nueva
        juntos = {}            # clave nueva → asunto
        k = 0
        for _, _, nn, pr in (t for t in tramos if t[0] == cod):
            for a in pr['asuntos']:
                if a['clave'] == 'presentacion':
                    nueva = f'{P}:presentacion'
                else:
                    k += 1
                    nueva = f'{P}:a{k:02d}'
                renombre[(nn, a['clave'])] = nueva
                ids = [a_real(cod, i) for i in a['ids']]
                if nueva in juntos:
                    j = juntos[nueva]
                    j['ids'] += ids
                    j['origen'].append({'lote': nn, 'clave': a['clave']})
                    for t in a.get('terminos', []):
                        if t not in j['terminos']:
                            j['terminos'].append(t)
                    if a.get('descripcion') and a['descripcion'] not in j['descripcion']:
                        j['descripcion'] = (j['descripcion'] + ' / ' + a['descripcion']).strip(' /')
                else:
                    juntos[nueva] = {'nombre': a['nombre'], 'descripcion': a.get('descripcion', ''),
                                     'terminos': list(a.get('terminos', [])), 'ids': ids,
                                     'origen': [{'lote': nn, 'clave': a['clave']}]}
            for q in pr.get('posturas', []):
                posturas.append({'programa': P, 'asunto': renombre[(nn, q['asunto'])], 'pregunta': q['pregunta'],
                                 'postura': q['postura'], 'id': opaco[a_real(cod, q['id'])], 'cita': q['cita']})
        orden_ids = {x['id']: n for n, x in enumerate(grupos[partido])}
        for kk, a in juntos.items():
            a['ids'].sort(key=lambda i: orden_ids[i])
            n = len(a['ids'])
            asuntos.append({'clave': kk, 'programa': P, 'nombre': a['nombre'], 'descripcion': a['descripcion'],
                            'terminos': a['terminos'], 'n': n, 'pct': round(100 * n / total, 4),
                            'muestras': [{'id': opaco[i], 'texto': corta(real[i]['texto'])}
                                         for i in repartidas(a['ids'], MUESTRAS)]})
            vuelta[kk] = {'programa': partido, 'origen': a['origen'], 'ids': a['ids']}
        asignados = sum(len(a['ids']) for a in juntos.values())
        if asignados != total:
            sys.exit(f'{cod}: los asuntos recogen {asignados} extractos y el programa tiene {total}')
        programas.append({'programa': P, 'extractos': total, 'idioma': idioma(info.get(partido, {})),
                          'asuntos': len(juntos), 'posturas': sum(1 for q in posturas if q['programa'] == P)})

    faltan = [p for p in grupos if p not in p2cod]
    if faltan:
        sys.exit(f'programas sin lectura: {faltan}')

    da = d / 'anonimo'
    escribir(da / 'asuntos.json', {'asuntos': asuntos})
    escribir(da / 'posturas.json', {'posturas': posturas})
    escribir(da / 'programas.json', {'programas': programas})
    escribir(d / 'clave-anonimo.json', {'semilla': semilla, 'extractos': {v: k for k, v in opaco.items()},
                                        'asuntos': vuelta}, indent=None)
    for p in programas:
        print(f'{p["programa"]}: {p["extractos"]} extractos, {p["asuntos"]} asuntos, {p["posturas"]} posturas')
    print(f'OK: {len(asuntos)} asuntos y {len(posturas)} posturas de {len(programas)} programas en {da.relative_to(E.dir.parent)}')


if __name__ == '__main__':
    main()
