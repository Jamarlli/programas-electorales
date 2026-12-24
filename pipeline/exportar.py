"""Escribe <eleccion>/proceso/exportar/, lo que lee scripts/construir.py.

Uso: python -I pipeline/exportar.py <eleccion> [--web <url>]

Es la exportar() de build_web.py de Programas 29N, sin la web: los datos en limpio para reutilizarlos (el MCP
de reforma-digital, Hugging Face), con el texto en Markdown tal cual, sin traducir, y lo nuestro (titular,
subtema, posturas) aparte. Sin fechas de generación, para que solo cambie si cambian los datos.

Lee de <eleccion>/proceso/: partidos.json (en ese orden), markdown/ (la cabecera de cada programa),
extractos.json, clasificacion.json, taxonomia.json, ejes/candidatos-NN.json y marcas-NN.json, y
trad/es.json (la traducción al castellano de los programas en otra lengua). La elección sale de elecciones.json.
Entran los programas que tienen Markdown y extractos.

Escribe:
- eleccion.json: id, nombre, fecha y legislatura de elecciones.json; web; fecha_datos (la última descarga de
  un programa) y fuente;
- partidos.json: un programa por entrada, con los datos de la cabecera de su Markdown;
- temas.json: bloques y ejes de la taxonomía de la elección;
- extractos.jsonl: cada extracto con su texto, su traducción al castellano, su titular y sus subtemas;
- choques.jsonl: las posturas de cada programa en los ejes, con su cita literal (y su traducción).

Si hay una web con los programas, --web da su dirección: va en eleccion.json y en el url_web de cada programa
(la web en el idioma del programa; cada extracto, en #/e/<id>). Si no, los dos van a null. Un programa que no está
en esa web lleva «sin_web» en partidos.json, y su url_web va a null.
El url_pdf de un programa es su fuente, salvo que partidos.json traiga otro (url_pdf), como el PDF que se generó
de un programa publicado solo como página web (solo_web en partidos.json; si no trae url_pdf, avisa).
Para rehacer 2026 hacen falta --web https://programas29n.jamarlli.workers.dev y el url_pdf de Junts (pipeline/README.md).

Falla (assert) si un programa en otra lengua no tiene traducción, si un extracto no tiene subtema, si hay huecos
en el orden de los extractos o si una cita no es literal: con la clasificación a medias no se exporta.
"""
import collections, hashlib, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from eleccion import CODIGO, argumento  # noqa: E402

# La web en el idioma de cada programa (rutas de la web de Programas 29N)
RUTA = {'es': '/', 'ca': '/ca/', 'va': '/va/', 'gl': '/gl/', 'eu': '/eu/'}
FUENTE = ('programas-electorales (github.com/Jamarlli/programas-electorales), a partir de los programas que publicó '
          'cada partido. El texto de los programas es de cada partido. La traducción al castellano de los que están en '
          'otra lengua es automática y no tiene licencia propia. Titulares, clasificación y posturas están hechos con '
          'IA, bajo CC BY 4.0.')


def front_matter(p):
    t = p.read_text(encoding='utf-8').split('---', 2)[1]
    return {m.group(1): m.group(2).strip().strip('"') for m in re.finditer(r'^(\w+):\s*(.*)$', t, re.M)}


def clave(partido, texto):  # misma huella que fusionar_clasif.py
    return hashlib.sha1((partido + '\x00' + re.sub(r'\s+', ' ', texto).strip()).encode('utf-8')).hexdigest()


def plano(s):  # misma normalización que pipeline/validar_ejes.py, que no se puede importar
    s = re.sub(r'[*_]', '', s)
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"')
    return re.sub(r'\s+', ' ', s).strip()


def cargar(E):
    """Lo que build_web.py montaba para la web y usaba exportar(): partidos, taxonomía, marcas y clasificación."""
    data = E.proceso
    tax = json.loads((data / 'taxonomia.json').read_text(encoding='utf-8'))
    extractos = json.loads((data / 'extractos.json').read_text(encoding='utf-8'))
    clasif = {c['huella']: c for c in json.loads((data / 'clasificacion.json').read_text(encoding='utf-8'))}

    # marcas revisadas de los ejes, con cita literal
    marcas_h = []
    for mf in sorted((data / 'ejes').glob('marcas-*.json')):
        cf = mf.with_name(mf.name.replace('marcas', 'candidatos'))
        tx = {c['id']: (c['partido'], c['texto']) for p in json.loads(cf.read_text(encoding='utf-8')) for c in p['candidatos']}
        for m in json.loads(mf.read_text(encoding='utf-8')):
            marcas_h.append((m['eje'], clave(*tx[m['id']]), m['posicion'], m['cita'], m['id']))
    ejes_revisados = {m[0] for m in marcas_h}

    subtemas = {s['id'] for b in tax['bloques'] for s in b['subtemas']}
    salida = {}
    for f in extractos:
        c = clasif.get(clave(f['partido'], f['texto']), {})
        s = c.get('subtema') if c.get('subtema') in subtemas else None
        salida[f['id']] = {'s': s, 'x': [x for x in c.get('otros', []) if x in subtemas and x != s],
                           'h': c.get('titular', '')}

    # en los ejes revisados, las marcas revisadas sustituyen a las del primer clasificador
    # Cada marca va a su extracto; si el id ha cambiado (se volvió a trocear), al que tiene hoy ese texto. Dos
    # extractos pueden tener el mismo texto (erc-0079 y erc-0170 en 2023): por la huella sola se juntarían.
    huella = {f['id']: clave(f['partido'], f['texto']) for f in extractos}
    por_huella = {h: i for i, h in huella.items()}
    marcas = [[e, i if huella.get(i) == h else por_huella[h], pos, cita]
              for e, h, pos, cita, i in marcas_h if h in por_huella]
    # sin revisar, la postura que puso quien clasificó; no la de una pregunta que ya se ha quitado
    por_revisar = {e['id'] for e in tax['ejes']} - ejes_revisados
    for f in extractos:
        c = clasif.get(clave(f['partido'], f['texto']), {})
        for e in c.get('ejes', []):
            if e['eje'] in por_revisar:
                marcas.append([e['eje'], f['id'], e['posicion'], ''])

    partidos = []
    con_extractos = {f['partido'] for f in extractos}
    for pt in E.partidos():
        md = E.markdown(pt['clave'])
        if pt['id'] not in con_extractos or not md.exists():
            print(f"{pt['id']}: sin extractos todavía, no entra")
            continue
        fm = front_matter(md)
        if pt.get('solo_web') and 'url_pdf' not in pt:
            print(f"AVISO {pt['id']}: es solo_web y no tiene url_pdf en partidos.json; url_pdf será su fuente, {fm['fuente_pdf']}")
        partidos.append({'id': pt['id'], 'corto': pt['corto'], **({'sigla': pt['sigla']} if 'sigla' in pt else {}),
                         'nombre': fm['partido'], 'titulo': fm['titulo'], 'fuente': fm['fuente_pdf'],
                         'tipoFuente': fm['tipo_fuente'], 'paginas': int(fm['paginas_pdf']), 'descarga': fm['fecha_descarga'],
                         'idioma': CODIGO[pt.get('idioma', 'castellano')],
                         **({'url_pdf': pt['url_pdf']} if 'url_pdf' in pt else {}),
                         **({'sin_web': True} if pt.get('sin_web') else {})})
    ids = {p['id'] for p in partidos}
    marcas = [m for m in marcas if m[1].rsplit('-', 1)[0] in ids]
    out = {'partidos': partidos, 'bloques': tax['bloques'], 'ejes': tax['ejes'], 'marcas': marcas}
    return out, [f for f in extractos if f['partido'] in ids], salida


def exportar(E, out, extractos, clasif, web=None):
    tr_f = E.proceso / 'trad' / 'es.json'
    tr = json.loads(tr_f.read_text(encoding='utf-8'))['extractos'] if tr_f.exists() else {}
    no_es = {p['id'] for p in out['partidos'] if p['idioma'] != 'es'}
    dest = E.proceso / 'exportar'
    dest.mkdir(parents=True, exist_ok=True)
    def escribe(nombre, obj):
        (dest / nombre).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + '\n', encoding='utf-8', newline='\n')
    def jsonl(nombre, filas):
        (dest / nombre).write_text(''.join(json.dumps(f, ensure_ascii=False) + '\n' for f in filas), encoding='utf-8', newline='\n')

    orden_p = {p['id']: k for k, p in enumerate(out['partidos'])}
    extractos = sorted(extractos, key=lambda f: (orden_p[f['partido']], f['orden']))
    por_id = {f['id']: f for f in extractos}
    ordenes = collections.defaultdict(list)
    for f in extractos:
        ordenes[f['partido']].append(f['orden'])
    for p, l in ordenes.items():
        assert l == list(range(1, len(l) + 1)), f'{p}: huecos en el orden de sus extractos'
    for f in extractos:
        assert f['partido'] not in no_es or 't' in tr.get(f['id'], {}), f'{f["id"]}: sin traducción al castellano'
        assert clasif.get(f['id'], {}).get('s'), f'{f["id"]}: sin subtema'

    info = E.info
    escribe('eleccion.json', {
        'id': E.id, 'nombre': info['nombre'], 'fecha': info['fecha'], 'legislatura': info['legislatura'], 'web': web,
        'fecha_datos': max(p['descarga'] for p in out['partidos']),
        'fuente': FUENTE,
    })
    n_extractos = collections.Counter(f['partido'] for f in extractos)
    escribe('partidos.json', [{
        'id': p['id'], 'corto': p['corto'], **({'sigla': p['sigla']} if 'sigla' in p else {}), 'nombre': p['nombre'],
        'titulo': p['titulo'], 'idioma': p['idioma'], 'fuente': p['fuente'], 'tipo_fuente': p['tipoFuente'],
        'url_pdf': p.get('url_pdf', p['fuente']),
        'url_web': web + RUTA[p['idioma']] if web and not p.get('sin_web') else None,
        'paginas': p['paginas'], 'fecha_descarga': p['descarga'], 'extractos': n_extractos[p['id']],
    } for p in out['partidos']])
    # lo que sostiene cada tema al diseñar la taxonomía (asuntos, apoyos) es interno: se queda en proceso/
    solo = lambda x, *campos: {k: v for k, v in x.items() if k in campos}
    escribe('temas.json', {
        'bloques': [{**solo(b, 'id', 'nombre'), 'subtemas': [solo(s, 'id', 'nombre', 'incluye') for s in b['subtemas']]}
                    for b in out['bloques']],
        'ejes': [{**solo(e, 'id', 'subtema', 'pregunta'), 'posiciones': [solo(p, 'id', 'nombre') for p in e['posiciones']]}
                 for e in out['ejes']]})
    jsonl('extractos.jsonl', [{
        'id': f['id'], 'partido': f['partido'], 'orden': f['orden'], 'tipo': f['tipo'], 'numero': f['numero'],
        'ruta': f['ruta'], 'pagina': f['pagina'], 'palabras': f['palabras'], 'texto': f['texto'],
        'texto_es': tr[f['id']]['t'] if f['partido'] in no_es else None,
        'titular': clasif[f['id']]['h'], 'subtema': clasif[f['id']]['s'], 'otros_subtemas': clasif[f['id']]['x'],
    } for f in extractos])

    # la traducción de una cita puede estar solo en otro extracto con el mismo texto y la misma traducción
    citas_es = {}
    for f in extractos:
        if f['partido'] in no_es:
            for q, t in tr[f['id']].get('q', {}).items():
                citas_es[f['partido'], f['texto'], tr[f['id']]['t'], q] = t
    choques = []
    for eje, i, pos, cita in sorted({tuple(m) for m in out['marcas']}):
        f = por_id[i]
        assert plano(cita) and plano(cita) in plano(f['texto']), f'{eje}/{i}: la cita no es literal'
        fila = {'eje': eje, 'posicion': pos, 'extracto': i, 'cita': cita, 'cita_es': None}
        if f['partido'] in no_es:
            propias = tr[i].get('q', {})
            fila['cita_es'] = (propias[cita] if cita in propias
                               else citas_es[f['partido'], f['texto'], tr[i]['t'], cita])
        choques.append(fila)
    orden_e = {e['id']: k for k, e in enumerate(out['ejes'])}
    choques.sort(key=lambda c: (orden_e[c['eje']], c['posicion'], orden_p[por_id[c['extracto']]['partido']], por_id[c['extracto']]['orden']))
    jsonl('choques.jsonl', choques)
    print(f'{dest}: {len(extractos)} extractos, {len(choques)} posturas con cita')


def main():
    E = argumento(__doc__)
    args = sys.argv[2:]
    web = None
    if '--web' in args:
        web = args[args.index('--web') + 1].rstrip('/')
    out, extractos, clasif = cargar(E)
    exportar(E, out, extractos, clasif, web)


if __name__ == '__main__':
    main()
