# programas-electorales

**Lo que propone cada partido en su programa electoral, con el texto literal y su página, junto a las candidaturas oficiales y sus escaños.**

Los datos de cada elección en España en ficheros JSON: las candidaturas proclamadas en el BOE, los resultados oficiales y el programa de cada partido, troceado y clasificado por temas. Sirven igual a una persona, a un script o a un asistente de IA. Están las generales del 29 de noviembre de 2026, las del 23 de julio de 2023 y las del 10 de noviembre de 2019.

[![Código: MIT](https://img.shields.io/badge/c%C3%B3digo-MIT-blue.svg)](LICENSE)
[![Clasificación: CC BY 4.0](https://img.shields.io/badge/clasificaci%C3%B3n-CC%20BY%204.0-lightgrey.svg)](#licencia)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)](scripts)

> **No oficial.** Sin relación con ningún partido, la Junta Electoral Central ni el Ministerio del Interior.

## Qué hay

Las cifras son de las generales de 2026; las de 2023 y 2019, más abajo.

- **Todas las candidaturas del BOE, ni una más.** 83 candidaturas y sus 895 listas (534 al Congreso y 361 al Senado), con el nombre y las siglas tal como los escribe el BOE.
- **Los resultados de Interior, lista a lista.** Votos y diputados por provincia, senadores por circunscripción: 350 diputados y 209 senadores, que `comprobar.py` cuadra con los totales de Interior.
- **Cada programa, entero.** 32 programas con texto, en 10.612 extractos con su página del PDF, en el idioma en que se publicaron (castellano, catalán, valenciano y gallego) y con su traducción al castellano.
- **Por temas y por choques.** Cada extracto lleva su tema y subtema, y cada programa su postura en las preguntas en que los partidos chocan, como «¿Qué hacer con el IRPF?», con la cita que la justifica.
- **Un programa, varias candidaturas.** El del PSOE lo llevan también el PSC, el PSdeG, el PSE-EE, el PSN y el PSIB; el Frente Amplio y Comuns se presentan con programas distintos y van por separado.
- **Lo que no se sabe, se dice.** Una coalición sin programa publicado lleva el estado del suyo (anunciado, en papel, sin copia oficial…) y una nota con su fuente. Las de EH Bildu y ERC al Senado llevan además el de cada socio, que sigue siendo del socio.

### Las generales de 2023

- 81 candidaturas y sus 1.090 listas (550 al Congreso y 540 al Senado), con los resultados **definitivos** de la Junta Electoral Central: 350 diputados y 208 senadores.
- 15 programas en 7.832 extractos: los de las candidaturas con escaño. Falta el de la Agrupación Socialista Gomera (un senador), que no hemos encontrado: si lo tienes, abre una issue o una pull request. La coalición de EH Bildu y ERC al Senado, sin programa común, lleva los de sus dos socios. De las demás todavía no se ha buscado el programa, y su estado lo dice (`no-buscado`).
- Interior ya no sirve los resultados de 2023. La Junta no da códigos de Interior, votos por lista al Senado ni % escrutado: van a `null`. `agrupacion_jec` es la formación con que la Junta suma los votos de cada candidatura.

### Las generales de noviembre de 2019

- 91 candidaturas y sus 1.276 listas (628 al Congreso y 648 al Senado), con los resultados **definitivos** de la Junta Electoral Central: 350 diputados y 208 senadores.
- 21 programas en 7.396 extractos, en castellano, catalán, valenciano y gallego: los de todas las candidaturas con escaño menos dos. Vox lleva dos documentos: las «100 medidas», que son de 2018, y su programa económico.
- 144 preguntas en que chocan, con 1.581 posturas y su cita.
- Faltan los de Navarra Suma y la Agrupación Socialista Gomera, que no hemos encontrado. Si tienes alguno, abre una issue o una pull request.
- Algunos no son un programa completo o no son de esa elección: los del PSC y Más País son resúmenes, el de la CUP es una propuesta de diez páginas y los de Compromís, el PRC y el PP con Foro son los de abril de 2019. El de EH Bildu es una copia que publicó un periódico. Lo dicen sus `avisos`.

## Usarlo desde un asistente

Hay un servidor MCP que sirve estos datos, de solo lectura, a Claude, Cursor o cualquier otro cliente que lance servidores en tu ordenador: [programas-electorales-mcp](https://github.com/Jamarlli/programas-electorales-mcp). En Claude Code se añade así:

```sh
claude mcp add programas-electorales -- npx -y github:Jamarlli/programas-electorales-mcp
```

Con él basta con preguntar: *«¿Qué proponen el PP y el PSOE sobre el alquiler?»*, *«¿Quién quiere subir el IRPF a las rentas altas y quién bajarlo?»*. Las ocho herramientas:

| Herramienta         | Qué hace                                                                              |
| ------------------- | ------------------------------------------------------------------------------------- |
| `indice_elecciones` | Las elecciones con datos, los partidos por escaños, los temas y las preguntas         |
| `ver_partidos`      | Las candidaturas de cada partido, dónde se presentan, sus escaños y su programa        |
| `ver_resultados`    | Votos y escaños de cada lista, por provincia o isla                                    |
| `que_dice`          | Lo que dice cada partido de un subtema, con el mismo cupo para todos                   |
| `buscar_programas`  | Los extractos con todas las palabras buscadas, también en la traducción               |
| `ver_choque`        | La postura de cada partido en una pregunta y la cita que la justifica                  |
| `ver_extracto`      | Un extracto entero, con su sección y su página                                         |
| `leer_programa`     | Un programa tal cual, de principio a fin, por tramos                                   |

Cada cita llega con el enlace a su página del PDF del partido. El servidor lee una copia de estos ficheros fijada en un commit: un programa no cambia después de las elecciones.

## Usarlo desde un script

Son JSON y JSON Lines, sin nada que instalar. Lo que dicen el PP y el PSOE del alquiler, con su página:

```python
import json

for linea in open('generales-2026-11/extractos.jsonl', encoding='utf-8'):
    e = json.loads(linea)
    if e['partido'] in ('pp', 'psoe') and 'vivienda-alquiler' in [e['subtema'], *e['otros_subtemas']]:
        print(e['id'], f"p. {e['pagina']}", e['titular'])
```

```
psoe-0097 p. 30 Alquilar a los veinte y comprar a los treinta: estabilidad para inquilinos
psoe-0098 p. 30 Ampliar la duración de los contratos de arrendamiento
psoe-0099 p. 30 Congelar temporalmente las rentas que superen los índices de referencia
…
pp-0164 p. 42 Derogar la Ley de Vivienda y eliminar zonas tensionadas e índice de precios
pp-0175 p. 43 Deducciones en el IRPF para inquilinos y propietarios que renueven tres años
```

Cada extracto trae además su texto literal (`texto`), su traducción si el programa no está en castellano (`texto_es`) y la sección del programa en que aparece (`ruta`). Los subtemas están en `temas.json`.

## Los ficheros

```
scripts/
  descargar.py      vuelve a bajar las fuentes de una elección
  construir.py      genera los ficheros de la elección
  comprobar.py      falla si algo no cuadra y dice qué
pipeline/           del PDF de un programa a sus extractos, temas, posturas y traducción
generales-2026-11/
  fuentes/          copia tal cual de lo descargado, y fuentes.json con la URL y la fecha de cada cosa
  manual.json       todo lo decidido a mano, cada cosa con su motivo y su fuente
  eleccion.json     la elección: fecha, cámaras, fuentes y fecha de los datos
  candidaturas.json una ficha por candidatura proclamada en el BOE
  programas.json    los documentos, sin depender de ninguna candidatura
  temas.json        temas y subtemas con los que se clasifican los extractos
  extractos.jsonl   el texto de cada programa, troceado y clasificado
  choques.jsonl     las posturas de cada programa en las preguntas en que chocan
  proceso/          los pasos intermedios, de los que salen programas, temas, extractos y choques
generales-2023-07/  lo mismo
generales-2019-11/  lo mismo
```

Así es una candidatura, la del PSdeG, con dos de sus cuatro listas (datos del 17 de diciembre de 2026):

```json
{
  "id": "psdeg",
  "nombre": "Partido dos Socialistas de Galicia-PSOE",
  "siglas": "PSdeG-PSOE",
  "agrupacion_interior": { "congreso": "1", "senado": null },
  "socios_boe": ["PSOE"],
  "programas": [
    { "programa": "psoe", "papel": "base", "relacion": "declarado", "fuente": "Programas 29N, candidaturas/programas-29N.md: «PSOE, PSC, PSdeG, PSE-EE, PSIB y PSN: el programa estatal del PSOE (114 p., el que ya usa la web)»" }
  ],
  "sin_programa": null,
  "resultados": { "diputados": 7, "votos_congreso": 515028, "senadores": null },
  "listas": [
    { "camara": "congreso", "circunscripcion": "A Coruña", "literal_boe": "Partido dos Socialistas de Galicia-PSOE (PSdeG-PSOE)", "codigo_interior": "54", "votos": 201429, "escanos": 2 },
    { "camara": "congreso", "circunscripcion": "Lugo", "literal_boe": "PARTIDO DOS SOCIALISTAS DE GALICIA-PSOE (PSdeG-PSOE)", "codigo_interior": "54", "votos": 61268, "escanos": 1 }
  ]
}
```

`senadores` es `null` porque el PSdeG no presenta listas al Senado: en Galicia, el PSOE va al Senado dentro del Senado de Progreso (PSOE-MS). `null` en `resultados` quiere decir siempre eso, que no se presenta a esa cámara, no que falte el dato.

## De dónde sale cada dato

De las generales de 2026 (las de cada elección, con su URL y su fecha, en `eleccion.json`):

| Dato                                   | Fuente                                                                                                 |
| -------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| Candidaturas y listas                  | BOE-A-2026-23103, con sus dos correcciones (BOE-A-2026-23383 y BOE-A-2026-24503)                       |
| Votos y escaños                        | Ministerio del Interior                                                                                |
| Programas                              | La web de cada partido; si no estaba allí, la copia que se indica (`origen` y avisos de cada programa) |
| Extractos, temas, traducción y choques | Hechos con [`pipeline/`](pipeline); los de 28 programas vienen de [Programas 29N](https://github.com/Jamarlli/programas29N) |

Algunos detalles:

- Dos listas son la misma candidatura si tienen las mismas siglas. Cuando el BOE escribe mal unas siglas, `manual.json` dice cómo leerlas (`lectura_siglas`), y eso decide también con qué listas se juntan; las demás excepciones van en `misma_candidatura`.
- Programas 29N contaba 84 candidaturas. Aquí se juntan dos listas del Senado de Progreso que allí iban aparte (La Rioja y Pontevedra) y se separa la de Ceuta, que el BOE da sin siglas ni partidos: 84 − 2 + 1 = 83.
- En el Senado, Interior da las tres primeras listas de cada circunscripción y no da votos por candidatura. Para las demás listas el código se busca en su catálogo; 35 (Falange, FIA y Por un Mundo Más Justo) se quedan con `codigo_interior` a `null` porque el catálogo tiene varios códigos con las mismas siglas y el mismo nombre. Ninguna saca senador.
- Lo que se dice de cada programa (si está publicado, sus avisos, el estado de los que no tienen texto) es de cuando se buscaron, no del día en que se bajaron los datos oficiales. Por eso `eleccion.json` lleva dos fechas: `fecha_datos` (BOE e Interior) y `fecha_programas`.

## La regla de los programas

No se atribuye a una candidatura un programa que nadie ha declarado. Un vínculo es:

- `propio`, si el documento es suyo;
- `declarado`, si hay una fuente que dice que lo usa, y esa fuente está escrita en `manual.json`;
- `estatal`, si es el programa estatal de su partido y no consta uno propio, pero ninguna fuente de la época dice que lo usara. Solo vale para las federaciones de un mismo partido (en 2023, el PSdeG y el PSN; en 2019, el PSdeG y el PSE-EE), y lleva una `nota` que lo cuenta;
- `socio`, si es el programa de uno de los partidos de una coalición. Sigue siendo de ese partido, no de la coalición: ni sus propuestas ni sus posturas se le atribuyen a ella, y lleva una `nota` que lo cuenta. Se decide caso a caso; de momento, solo en las coaliciones de EH Bildu y ERC al Senado, en 2023 y en 2026, que llevan los dos.

En las que no tienen programa, `sin_programa` dice el estado. `no-encontrado` es que se ha buscado y no aparece; `no-buscado`, que todavía no se ha buscado.

Las demás coaliciones sin programa común publicado (el Senado de Progreso y otras) no llevan programa, aunque en algunas lo probable sea que usen el de un socio. Los socios de cada coalición van aparte, y solo los que salen del nombre o las siglas del BOE.

En `programas.json`, `publicacion` es `publicado` solo si la copia viene de la web oficial del partido. Si viene de otro sitio, como las del PSOE y Podemos, que son de democrata.es, es `sin-copia-oficial`.

## Lo que no hace

- **No valora ni ordena por méritos.** Las cifras son las oficiales y los programas, los de cada partido. Titulares, temas y posturas se ponen con IA: orientan y pueden fallar. Antes de citar, el texto literal.
- **No rellena huecos.** Un dato que no existe va como `null` o con su estado, nunca como un cero o un programa prestado.
- **Todavía no tiene todas las elecciones.** Cada una va en su propia carpeta, con su `manual.json`; las que faltan se están preparando.

## Regenerarlo

Con Python 3.11 y nada más (`descargar.py` necesita también PyMuPDF para los resultados de la Junta Electoral Central, que saca de un PDF):

```sh
python scripts/descargar.py                                    # opcional: vuelve a bajar las fuentes

# 2026: --web, porque 28 de sus programas están también en la web de Programas 29N
python -I pipeline/exportar.py generales-2026-11 --web https://programas29n.jamarlli.workers.dev
python scripts/construir.py generales-2026-11/proceso/exportar --eleccion generales-2026-11
python scripts/comprobar.py --eleccion generales-2026-11 --exportacion generales-2026-11/proceso/exportar

# 2023
python -I pipeline/exportar.py generales-2023-07
python scripts/construir.py generales-2023-07/proceso/exportar --eleccion generales-2023-07
python scripts/comprobar.py --eleccion generales-2023-07 --exportacion generales-2023-07/proceso/exportar

# noviembre de 2019
python -I pipeline/exportar.py generales-2019-11
python scripts/construir.py generales-2019-11/proceso/exportar --eleccion generales-2019-11
python scripts/comprobar.py --eleccion generales-2019-11 --exportacion generales-2019-11/proceso/exportar
```

`construir.py` da siempre los mismos bytes con las mismas entradas. `comprobar.py` revisa, entre otras cosas, que estén todas las listas proclamadas en el BOE y cada una en su candidatura, que los votos y escaños de cada lista sean los de Interior o los de la Junta Electoral Central y los de cada candidatura la suma de sus listas, y que vínculos, socios y estados sean los de `manual.json`. Las cifras de cada elección salen de sus fuentes y de su `manual.json`, no del código.

Si ves un dato mal, abre una issue con la fuente que lo dice.

## Licencia

- El código de `scripts/` y `pipeline/`, [MIT](LICENSE).
- Titulares, clasificación y posturas están hechos con IA, bajo [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es).
- Las candidaturas son del Boletín Oficial del Estado y los resultados, del Ministerio del Interior o de la Junta Electoral Central: si los reutilizas, cita la fuente.
- **Los programas son de sus partidos** y no están bajo ninguna licencia de este repositorio. Su texto se copia sin cambios, salvo la traducción automática al castellano de los que están en otra lengua, para que cada cita se pueda comprobar con su original. El PP ([CC BY-NC 3.0 ES](https://creativecommons.org/licenses/by-nc/3.0/es/)) y el Frente Amplio ([CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.es)) publican su web con licencia no comercial; este proyecto no tiene fines comerciales.

Si un partido no quiere que su programa esté aquí, que abra una issue: en una semana se quitan su texto y sus extractos. El partido se queda, con sus candidaturas y sus resultados, que son datos oficiales.
