# Limpieza de generales-2023-07

Revisión de la sesión principal del paso 2 (22-12-2026). Hay 14 programas. Once vienen del traspaso de Programas 29N (PP, PSOE, Vox, Sumar, ERC, Junts, EH Bildu, PNV, BNG, CC y UPN) y tres se han limpiado ahora (Sumar-En Comú Podem, Compromís-Sumar y Eivissa i Formentera al Senat). En los 14, `coverage.py` solo echa en falta índice, cabeceras, pies y créditos de portada, y `segment.py` cuadra las palabras sin dejar ningún extracto sin página. No se ha tocado ninguna limpieza: no ha hecho falta arreglar nada.

## Programas y extractos

`extractos.json` tiene ahora 7.776 extractos. Antes tenía 6.110. Los 6.110 de los once programas del traspaso salen idénticos, con los mismos ids y el mismo contenido. Los 1.666 nuevos son de ecp, compromis y eif.

| id | Clave | Idioma | Extractos | Medidas | Palabras |
|---|---|---|---:|---:|---:|
| pp | PP | castellano | 441 | 365 | 29.129 |
| psoe | PSOE | castellano | 1.626 | 1.277 | 99.800 |
| vox | VOX | castellano | 430 | 381 | 27.471 |
| sumar | SUMAR | castellano | 907 | 833 | 99.367 |
| erc | ERC | catalán | 1.050 | 834 | 61.749 |
| junts | JUNTS | catalán | 825 | 701 | 45.933 |
| bildu | EHBILDU | castellano | 77 | 60 | 3.376 |
| pnv | EAJPNV | castellano | 312 | 236 | 21.948 |
| bng | BNG | gallego | 319 | 270 | 16.514 |
| cc | CC | castellano | 58 | 52 | 5.286 |
| upn | UPN | castellano | 65 | 63 | 1.484 |
| ecp | SUMARECP | catalán | 1.417 | 1.147 | 66.282 |
| compromis | COMPROMIS | valenciano | 144 | 144 | 4.908 |
| eif | EIFSENAT | catalán | 105 | 100 | 2.943 |
| **Total** | | | **7.776** | **6.463** | |

## De dónde sale cada PDF

Los datos son de `partidos.json` (`tipo_fuente` y `fuente`). Ninguno ha necesitado OCR: los 14 PDF tienen capa de texto.

| id | Procedencia | Fichero en `fuentes/programas/` |
|---|---|---|
| pp | Oficial (pp.es) | `pp/programa_electoral_pp_23j_feijoo_2023.pdf` |
| psoe | Oficial (psoe.es), copia de Wayback del 9-7-2023, porque la web bloquea la descarga | `psoe/PROGRAMA_ELECTORAL-GENERALES-2023.pdf` |
| vox | Oficial (votaabascal.es). Es el PDF bueno, sha256 `4573922e…`, y coincide con el del traspaso | `vox/Programa-VOX-2023.pdf` |
| sumar | Oficial (movimientosumar.es) | `sumar/Un-Programa-para-ti.pdf` |
| erc | Oficial (esquerrarepublicana.cat) | `erc/e2023-programa.pdf` |
| junts | **De un tercero**: la copia que publicó ABC. No está en la web de Junts, aunque el PDF lleva como autor «Junts per Catalunya» | `junts/PROGRAMA-ELECTORAL-1.pdf` |
| bildu | Oficial (ehbildu.eus) | `eh-bildu/23J-COMPROMISO-DE-EUSKAL-HERRIA-BILDU.pdf` |
| pnv | Oficial (eaj-pnv.eus) | `eaj-pnv/20945_archivo.pdf` |
| bng | Oficial (bng.gal) | `bng/23_bng_xerais_programa.pdf` |
| cc | Oficial (coalicioncanaria.org). Es el PDF bueno, sha256 `cc33ca90…`, y coincide con el del traspaso | `cca/00_COALICION_POR_CANARIAS.pdf` |
| upn | Oficial (upn.org) | `upn/Programa-Generales-23J_V2-1.pdf` |
| ecp | Oficial (encomupodem.cat), copia de Wayback del 25-7-2023, porque la URL redirige hoy a comuns.cat. Es la segunda versión del programa, del 17-7-2023 | `sumar-ecp/Programa-SumarECP-2023.pdf` |
| compromis | Oficial (sumar.compromis.net), copia de Wayback del 29-6-2024, porque la web da HTTP 402. Versión en valenciano | `compromis-sumar/programa-val.pdf` |
| eif | Oficial: un PDF en Google Drive enlazado desde la web de la coalición. El enlace se vio en su copia de Wayback del 2-3-2024, porque la web ya no responde | `eivissa-formentera-senat/Programa electoral Eivissa i Formentera al Senat eleccions 2023.docx.pdf` |

## coverage.py

Cada programa se ha comprobado con `python -I pipeline/coverage.py <pdf> <markdown>`.

| Programa | Líneas que faltan | Qué son |
|---|---:|---|
| PP | 8 | Índice (p5) |
| PSOE | 367 | 263 pies «MADRID 7 DE JULIO 2023» y el índice (p5-p10) |
| VOX | 2 | Crédito de portada y contraportada «del 23J de 2023» (p1, p178) |
| SUMAR | 17 | Índice (p3-p4) y la cabecera de página del capítulo internacional (p137-p150) |
| ERC | 31 | Índice (p2-p5), cabecera «PROGRAMA ELECCIONS GENERALS 2023» y la nota «*versió pendent de revisió lingüística» (p131) |
| JUNTS | 24 | Índice (p2-p3) |
| EHBILDU | 0 | |
| EAJPNV | 0 | |
| BNG | 6 | Índice (p2) |
| CC | 0 | |
| UPN | 0 | |
| SUMARECP | 164 | 163 pies «Programa Electoral Eleccions Generals del 23J NN / 162», uno por página, y una línea del índice (p3) |
| COMPROMIS | 0 | |
| EIFSENAT | 0 | |

### Salidas literales

Para PSOE y SUMARECP se han quitado las líneas de pie repetidas: 263 «MADRID 7 DE JULIO 2023» en PSOE y 163 «Programa Electoral Eleccions Generals del 23J…» en SUMARECP. El resto se copia tal cual.

#### PSOE (sin las 263 líneas de pie)

```
generales-2023-07/proceso/markdown/PSOE_2023_programa.md: 367 líneas del PDF no encontradas
  p5: Una escuela que protege el bienestar emocional de sus alumnos. .............................. 100
  p5: nuestra sociedad ................................................................................................................. 101
  p5: desentiende de la desigualdad social............................................................................... 105
  p5: Un sistema educativo democrático y con más servicios ............................................... 106
  p5: INCLUSIVO . ............................................................................................................................. 107
  p5: las necesidades del mercado laboral, y a las de cada persona y cada empresa. ....... 108
  p5: Compromiso con los docentes de formación profesional. ............................................ 111
  p6: CIENCIA, INNOVACIÓN Y UNIVERSIDAD: ............................................................................ 111
  p6: Ciencia e innovación al servicio del bienestar de las personas .................................... 113
  p6: CULTURA PARA LA VIDA, VIVIR DIGNAMENTE DE LA CULTURA ................................... 117
  p6: Cultura, una cuestión de Estado ....................................................................................... 117
  p6: BLOQUE IV: LA MEJOR ESPAÑA, LA ESPAÑA FEMINISTA. ........................................................ 131
  p6: LA MEJOR ESPAÑA, LA ESPAÑA FEMINISTA. ................................................................... 131
  p6: IGUALDAD EN EL EMPLEO. ................................................................................................... 134
  p6: APUESTA POR EL EMPLEO VERDE Y DIGITAL. ................................................................. 135
  p6: SERVICIOS PUBLICOS DE CUIDADOS Y POLÍTICA DE TIEMPOS. ................................... 137
  p6: LA PARIDAD COMO REQUISITO DEMOCRÁTICO. .............................................................. 140
  p6: SESGOS DE GÉNERO. ............................................................................................................ 142
  p6: UNA INTELIGENCIA ARTIFICAL SIN SESGOS DE GÉNERO. ............................................. 143
  p6: LUCHA CONTRA LA VIOLENCIA MACHISTA. ...................................................................... 146
  p6: Ni un paso atrás contra la violencia machista ...................................................................... 146
  p6: Defender el pacto de estado contra la violencia de género. ................................................ 146
  p6: Renovar el pacto de estado contra la violencia de género. .................................................. 147
  p6: Menores huérfanos ............................................................................................................... 148
  p6: Ciberviolencia. Combatir la violencia de género en el ambito digital. .................................. 148
  p6: Seguir avanzando en la lucha contra la violencia machista. ................................................ 149
  p6: MUJERES JOVENES Y REDES SOCIALES ........................................................................... 150
  p6: Proteger a los menores de la pornografía ............................................................................ 151
  p7: Abolir la prostitución y erradicar la trata de seres humanos. ................................................ 152
  p7: No a los vientres de alquiler. ................................................................................................. 153
  p7: MÁS DERECHOS Y MEJORES VIDAS. .................................................................................. 154
  p7: Una maternidad libremente decidida. Derechos sexuales y reproductivos .......................... 154
  p7: Mejorar la salud de las mujeres. ........................................................................................... 155
  p7: Lucha contra la pobreza de las mujeres ............................................................................... 157
  p7: BLOQUE V. LA ESPAÑA DE LA COHESIÓN Y DEL BIENESTAR .................................................... 159
  p7: Nuestra visión del sistema de pensiones ............................................................................. 163
  p7: Apoyo y protección a las familias .......................................................................................... 166
  p7: El desafío de la longevidad. Derechos para todas las edades. ............................................ 171
  p7: Protección y promoción de los derechos de la Infancia ....................................................... 173
  p7: estratégicos de las políticas sociales .................................................................................... 179
  p7: LA INCLUSIÓN, UNA POLÍTICA DE ESTADO ....................................................................... 180
  p7: La inclusión social comienza en la lucha contra la desigualdad .......................................... 180
  p7: Hacia un país con pobreza cero. El Ingreso Mínimo Vital .................................................... 181
  p7: GARANTÍA EFECTIVA DE LOS DERECHOS DE LAS PERSONAS CON DISCAPACIDAD 185
  p7: La Inclusión Digital ................................................................................................................ 188
  p7: Refuerzo del Sistema Nacional de Salud ............................................................................. 194
  p8: profesionales sanitarios. ....................................................................................................... 195
  p8: Pacto por la Salud Mental ..................................................................................................... 197
  p8: Nuevos planes, más derechos y mejoras en el sistema....................................................... 197
  p8: Plan Nacional para la Promoción de la Salud ...................................................................... 198
  p8: Salud en el Trabajo ............................................................................................................... 199
  p8: Prevención frente al Tabaquismo. Apostando por una generación libre de humos. ............ 200
  p8: Drogas y Adicciones ............................................................................................................. 200
  p8: UnaCompromiso por  una mayor protección de las personas consumidoras y usuarias. ... 202
  p8: Personas con discapacidad, múltiple discriminación ............................................................ 206
  p8: La hora de la igualdad real para el colectivo LGTBI ............................................................. 207
  p8: 2030 Hacia el fin del VIH ...................................................................................................... 210
  p8: DEPORTE, MOTOR DE SALUD Y BIENESTAR ..................................................................... 213
  p8: Política de alquiler ................................................................................................................. 216
  p8: Políticas para colectivos vulnerables .................................................................................... 218
  p8: Acceso de las personas  jóvenes a la vivienda .................................................................... 220
  p8: BLOQUE VI: LA ESPAÑA DE LAS LIBERTADES Y LA CONVIVENCIA ............................................. 221
  p8: LA MEJOR ESPAÑA QUE CONVIVE INTEGRADA Y AVANZA EN DERECHOS ................ 221
  p8: La cohesión territorial en una España plural ........................................................................ 222
  p8: Un marco renovado de cogobernanza: cooperación y coordinación. .................................. 223
  p8: El impulso del municipalismo ................................................................................................ 225
  p8: Un modelo de financiación autonómica y local garante de los servicios de ciudadanía ...... 226
  p9: Apoyo a las zonas afectadas por catástrofes naturales ....................................................... 227
  p9: LA ESPAÑA DE LOS NUEVOS DERECHOS Y LIBERTADES .............................................. 228
  p9: Extensión y consolidación de nuevos derechos de las personas ........................................ 228
  p9: SEGURIDAD CIUDADANA ...................................................................................................... 230
  p9: Vive seguro como quieras .................................................................................................... 230
  p9: UNA ADMINISTRACIÓN PÚBLICA INTELIGENTE, ACCESIBLE Y PROACTIVA ............... 233
  p9: Un empleo público a la altura de los desafíos de país ......................................................... 234
  p9: Modernización de la Administración Pública ........................................................................ 237
  p9: POR UNA ESPAÑA QUE AVANZA EN TRANSPARENCIA Y CALIDAD DEMOCRÁTICA .. 237
  p9: Transparencia e integridad ................................................................................................... 238
  p9: Rendición de cuentas y participación ciudadana .................................................................. 239
  p9: Democracia reforzada ........................................................................................................... 240
  p9: MODERNIZACIÓN DE LA JUSTICIA. ..................................................................................... 240
  p9: Por una Justicia 5.0: una Justicia centrada en las personas. ............................................... 240
  p9: Servicio público de Justicia. .................................................................................................. 241
  p9: Justicia eficiente y sostenible. ............................................................................................... 242
  p9: Consolidación de derechos y garantías de la ciudadanía. ................................................... 243
  p9: Cogobernanza con las Comunidades cautónomas en materia de Justicia. ......................... 244
  p9: La Justicia española en Europa. ........................................................................................... 244
  p9: MEMORIA DEMOCRÁTICA, UNA CUESTIÓN DE ESTADO ................................................. 245
  p9: UNA ESPAÑA QUE AVANZA EN LAICIDAD ......................................................................... 246
  p9: MIGRACIÓN Y ASILO .................................................................................................................... 247
  p9: BLOQUE VII: LA ESPAÑA EUROPEA ABIERTA AL MUNDO ........................................................ 251
  p9: ESPAÑA, MOTOR DE EUROPA. UNA EUROPA FUERTE PARA UNA ESPAÑA FUERTE.251
  p9: PRÓSPERO, JUSTO Y ESTABLE. .......................................................................................... 253
  p9: SOLUCIONES MULTILATERALES PARA LOS DESAFÍOS GLOBALES............................. 255
  p9: ESPAÑA LIDERANDO NUESTRAS RELACIONES ESTRATÉGICAS. ................................. 255
  p10: América Latina, en el centro de la acción España y Europa. ............................................... 255
  p10: Excelentes relaciones transatlánticas que contribuyen a nuestra seguridad ....................... 256
  p10: Relaciones bilaterales estratégicas con nuestros vecinos ................................................... 256
  p10: Vecindad Sur: gestionando un espacio compartido ............................................................. 257
  p10: Relaciones con Asia-Pacífico. .............................................................................................. 258
  p10: España, referente en el mundo en la promoción de derechos. ............................................ 258
  p10: Españoles y españolas en el exterior: las personas  en el centro de la acción exterior ...... 259
  p10: España, un socio fiable para la seguridad internacional. ..................................................... 260
  p10: La Defensa al servicio de la ciudadanía y de la democracia. ............................................... 261
  p10: Nuestras y nuestros soldadosNuestro Ejército: la columna vertebral de nuestras Fuerzas
```

#### SUMARECP (sin las 163 líneas de pie)

```
generales-2023-07/proceso/markdown/SUMARECP_2023_programa.md: 164 líneas del PDF no encontradas
  p3: d’una transició ecològica justa i que tingui un rol propi en el món 160
```

#### PP
```
generales-2023-07/proceso/markdown/PP_2023_programa.md: 8 líneas del PDF no encontradas
  p5: 11 OBJETIVOS Y 119 PROPUESTAS..................12
  p5: 8 OBJETIVOS Y 93 PROPUESTAS...................42
  p5: 8 OBJETIVOS Y 74 PROPUESTAS ..................68
  p5: 4 OBJETIVOS Y 26 PROPUESTAS...................84
  p5: 8 OBJETIVOS Y 53 PROPUESTAS...................96
  p5: 4.	 Invertir en seguridad y defensa .......................101
  p5: Relanzar la cooperación internacional........102
  p5: España, país referente en el deporte............107
```

#### VOX
```
generales-2023-07/proceso/markdown/VOX_2023_programa.md: 2 líneas del PDF no encontradas
  p1: del 23J de 2023
  p178: del 23J de 2023
```

#### SUMAR
```
generales-2023-07/proceso/markdown/SUMAR_2023_programa.md: 17 líneas del PDF no encontradas
  p3: 2. Pesca, sostenibilidad y sector pesquero
  p4: España, potencia de paz y progreso
  p4: 4. Una política de movilidad humana con los derechos humanos en el centro	149
  p137: Un programa internacional. España, potencia de paz y progreso
  p138: Un programa internacional. España, potencia de paz y progreso
  p139: Un programa internacional. España, potencia de paz y progreso
  p140: Un programa internacional. España, potencia de paz y progreso
  p141: Un programa internacional. España, potencia de paz y progreso
  p142: Un programa internacional. España, potencia de paz y progreso
  p143: Un programa internacional. España, potencia de paz y progreso
  p144: Un programa internacional. España, potencia de paz y progreso
  p145: Un programa internacional. España, potencia de paz y progreso
  p146: Un programa internacional. España, potencia de paz y progreso
  p147: Un programa internacional. España, potencia de paz y progreso
  p148: Un programa internacional. España, potencia de paz y progreso
  p149: Un programa internacional. España, potencia de paz y progreso
  p150: Un programa internacional. España, potencia de paz y progreso
```

#### ERC
```
generales-2023-07/proceso/markdown/ERC_2023_programa.md: 31 líneas del PDF no encontradas
  p2: PROGRAMA ELECCIONS GENERALS 2023
  p4: b) Una energia 100% renovable, democràtica i de proximitat ..................................................................... 101
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 101
  p4: DRETS ANIMALS ............................................................................................................................... 103
  p4: a) Un Estat que no defensa el animals ......................................................................................................... 103
  p4: b) Una República per a tots els animals ....................................................................................................... 103
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 104
  p4: a) Unes infrastructures ineficients i subsidiàries ......................................................................................... 106
  p4: b) Un territori equilibrat i ben connectat ..................................................................................................... 109
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 110
  p4: a) L’especulació del preu de l’habitatge ....................................................................................................... 112
  p4: b) Una República que garanteixi el dret d’accés a un habitatge digne ......................................................... 113
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 113
  p4: 7. UNIFORMITAT O DIVERSITAT ....................................................................................................... 115
  p4: a) Negació de la realitat plurinacional i pluricultural de l’Estat.................................................................... 115
  p4: b) Una República creativa que inverteixi en cultura .................................................................................... 115
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 116
  p4: POLÍTICA LINGÜÍSTICA ..................................................................................................................... 118
  p4: a) Supremacia del castellà i al·lèrgia a la diversitat lingüística ..................................................................... 118
  p4: b) El català, llengua cohesionadora d’una societat plurilingüe .................................................................... 119
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 120
  p4: a) Atac a l’espai català de mitjans de comunicació ...................................................................................... 122
  p4: b) Un espai de comunicació per a una ciutadania lliure i informada ........................................................... 123
  p4: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 123
  p5: a) Els continus atacs al model d’escola catalana .......................................................................................... 125
  p5: b) Una República educadora amb equitat i valors compartits ..................................................................... 126
  p5: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 126
  p5: a) L’ofec centralista que immobilitza la universitat ...................................................................................... 127
  p5: b) Una universitat capdavantera per a una República avançada ................................................................. 128
  p5: c) Mentrestant, en defensa de Catalunya al Congrés i Senat ....................................................................... 128
  p131: *versió pendent de revisió lingüística
```

#### JUNTS
```
generales-2023-07/proceso/markdown/JUNTS_2023_programa.md: 24 líneas del PDF no encontradas
  p2: A què respon el nostre programa electoral? Què hi ha en joc en aquestes
  p2: iii. Impagament disposició addicional 3a de l’EAC ................................................................................... 40
  p3: iv. Polítiques per als joves .........................................................................................................................
  p3: v. Pensions ..........................................................................................................................................
  p3: vi. Gent gran i persones en situació de dependència .......................................................................... 105
  p3: vii. Persones amb discapacitat .......................................................................................................................
  p3: viii. Cooperació amb la iniciativa social del tercer sector i el voluntariat ............................ 108
  p3: ix. Cooperació al desenvolupament .................................................................................................................. 1
  p3: x. Fluxos migratoris i acollida de refugiats .................................................................................................... 110
  p3: xi. Salut ............................................................................................................................................
  p3: xii. Igualtat ........................................................................................................................................
  p3: xiii. Ensenyament ....................................................................................................................................
  p3: xiv. Una administració pública al servei del ciutadà .............................................................................. 121
  p3: xv. Una Administració de justícia al servei del ciutadà. ....................................................................... 123
  p3: xvi. Seguretat i defensa .............................................................................................................................
  p3: Emergències, protecció civil i resiliència ............................................................................. 134
  p3: Addicionalment promourem: ............................................................................................................................
  p3: xvii. Esport .........................................................................................................................................
  p3: B. DRETS I POLÍTIQUES CULTURALS I LINGÜÍSTIQUES .................................................... 139
  p3: i. Cultura i llengua. ................................................................................................................................
  p3: ii. Mitjans de comunicació ...........................................................................................................................
  p3: C. DRETS I POLÍTIQUES MEDIAMBIENTALS I ANIMALS ................................................... 144
  p3: i. Natura, medi ambient i canvi climàtic .............................................................................................................
  p3: II. Benestar animal ..................................................................................................................................
```

#### BNG
```
generales-2023-07/proceso/markdown/BNG_2023_programa.md: 6 líneas del PDF no encontradas
  p2: a) Loita contra a pobreza e promoción da inclusión social
  p2: c) Agro e pesca
  p2: d) Ciencia e innovación
  p2: e) Xestión directa dos fondos europeos (MRR)
  p2: 10. Pola protección do medio e a biodiversidade
  p2: 14. Pola paz e a convivencia dos pobos
```

#### EHBILDU
```
generales-2023-07/proceso/markdown/EHBILDU_2023_programa.md: 0 líneas del PDF no encontradas
```

#### EAJPNV
```
generales-2023-07/proceso/markdown/EAJPNV_2023_programa.md: 0 líneas del PDF no encontradas
```

#### CC
```
generales-2023-07/proceso/markdown/CC_2023_programa.md: 0 líneas del PDF no encontradas
```

#### UPN
```
generales-2023-07/proceso/markdown/UPN_2023_programa.md: 0 líneas del PDF no encontradas
```

#### COMPROMIS
```
generales-2023-07/proceso/markdown/COMPROMIS_2023_programa.md: 0 líneas del PDF no encontradas
```

#### EIFSENAT
```
generales-2023-07/proceso/markdown/EIFSENAT_2023_programa.md: 0 líneas del PDF no encontradas
```

## segment.py

Salida literal de `python -I pipeline/segment.py generales-2023-07 generales-2023-07/proceso/extractos.json`:

```
PP: 441 extractos (365 medidas), 29129/29129 palabras, sin página: 0, más largos: [(219, 'pp-0004'), (223, 'pp-0012'), (326, 'pp-0152')]
PSOE: 1626 extractos (1277 medidas), 99800/99800 palabras, sin página: 0, más largos: [(267, 'psoe-0732'), (279, 'psoe-0490'), (417, 'psoe-0043')]
VOX: 430 extractos (381 medidas), 27471/27471 palabras, sin página: 0, más largos: [(212, 'vox-0019'), (298, 'vox-0184'), (397, 'vox-0169')]
SUMAR: 907 extractos (833 medidas), 99367/99367 palabras, sin página: 0, más largos: [(447, 'sumar-0797'), (491, 'sumar-0426'), (527, 'sumar-0558')]
ERC: 1050 extractos (834 medidas), 61749/61749 palabras, sin página: 0, más largos: [(220, 'erc-0674'), (220, 'erc-0835'), (220, 'erc-1003')]
JUNTS: 825 extractos (701 medidas), 45933/45933 palabras, sin página: 0, más largos: [(294, 'junts-0050'), (318, 'junts-0307'), (419, 'junts-0656')]
EHBILDU: 77 extractos (60 medidas), 3376/3376 palabras, sin página: 0, más largos: [(129, 'bildu-0005'), (129, 'bildu-0051'), (195, 'bildu-0002')]
EAJPNV: 312 extractos (236 medidas), 21948/21948 palabras, sin página: 0, más largos: [(219, 'pnv-0004'), (220, 'pnv-0066'), (220, 'pnv-0151')]
BNG: 319 extractos (270 medidas), 16514/16514 palabras, sin página: 0, más largos: [(213, 'bng-0141'), (220, 'bng-0016'), (229, 'bng-0264')]
CC: 58 extractos (52 medidas), 5286/5286 palabras, sin página: 0, más largos: [(195, 'cc-0004'), (204, 'cc-0001'), (218, 'cc-0002')]
UPN: 65 extractos (63 medidas), 1484/1484 palabras, sin página: 0, más largos: [(49, 'upn-0001'), (53, 'upn-0004'), (58, 'upn-0007')]
SUMARECP: 1417 extractos (1147 medidas), 66282/66282 palabras, sin página: 0, más largos: [(216, 'ecp-1164'), (217, 'ecp-0372'), (300, 'ecp-0407')]
COMPROMIS: 144 extractos (144 medidas), 4908/4908 palabras, sin página: 0, más largos: [(70, 'compromis-0019'), (73, 'compromis-0085'), (76, 'compromis-0142')]
EIFSENAT: 105 extractos (100 medidas), 2943/2943 palabras, sin página: 0, más largos: [(121, 'eif-0001'), (132, 'eif-0003'), (191, 'eif-0002')]
```

Los 14 programas dan «N/N palabras» y «sin página: 0».

## Lo que se ha comprobado de los tres nuevos

- **ecp:**
  - Se ha cotejado el Markdown con el PDF en la página 100 (apartado 3.6, esport) y se ha leído el apartado 1.7. El texto está completo y en orden.
  - Las medidas son las viñetas del PDF y van como `- ` de primer nivel. Los subpuntos van sangrados, y hay 59.
  - El documento tiene cuatro niveles de apartado numerados, y por eso llega a `#####`, como Sumar.
  - Diferencia de criterio, que no se ha tocado: en 1.7 las listas de datos y de beneficios van como subpuntos, pero en 3.6 (esport) la lista de principios que precede a «proposem:» cuenta como medidas. Es lo que hace el PDF, que las marca igual con viñeta.
- **compromis:**
  - En las páginas impares del PDF, el texto oculto del ministeri 01 va bajo el propio de cada página. La limpieza lo quita, porque saca solo el texto visible.
  - Se ha cotejado con el PDF: el ministeri 03 está en la p4 y el 06 en la p7, y sus extractos llevan esas páginas.
  - Son 12 capítulos de 12 medidas `N. `.
- **eif:**
  - Tiene la presentación en párrafos, tres principios y cuatro compromisos `N. `, cinco partes `##`, 22 apartados `###` y las viñetas como medidas `- `.
  - El título «Programa Electoral» se ha subido al principio.
  - Se ha quitado un número de página suelto, el «10» dentro de «REFORMA DEL SENAT».

## Documentos raros

- **En otro idioma:**
  - En catalán: ERC, Junts, Sumar-En Comú Podem y Eivissa i Formentera al Senat.
  - En valenciano: Compromís-Sumar.
  - En gallego: BNG.
  - Se quedan en su idioma, sin traducir. La traducción es del paso 7.
- **Cortos o que no son un programa al uso:**
  - **CC** es el manifiesto «Coalición por Canarias», su único documento para el 23J (58 extractos).
  - **UPN:** 1.484 palabras.
  - **EH Bildu:** 3.376 palabras, un «compromiso».
  - **Compromís-Sumar:** «12 propostes ×12 ministeris», 13 páginas.
  - **Eivissa i Formentera al Senat:** 11 páginas, candidatura solo al Senado.
  - Todos parecen completos en lo que se proponen ser.
- **Copias que no son de la web del partido:**
  - Junts es de un tercero (ABC).
  - PSOE, ecp y compromis son copias de Wayback.
  - eif está en Google Drive, enlazado desde la web oficial.
- **Versión elegida:**
  - Compromís tiene también la versión en castellano (`programa-cas.pdf`). Se procesa la valenciana, que parece la original: la capa de texto de la castellana conserva texto en valenciano, y la capa de texto de la valenciana se creó 13 segundos después (indicios de la preparación).
  - La copia de ecp es la segunda versión del programa, del 17-7-2023, capturada dos días después de la elección.
- **OCR:** ninguno.
- **Rarezas del original que se han dejado como están:**
  - **ecp:** «La uniformitat única, l’operativitat d’aquesta» acaba cortada (p148). La numeración de 2.5 está desordenada. Los pies numeran sobre 162, aunque el PDF tiene 163 páginas.
  - **compromis:** la errata «Espors» en el ministeri 07.
  - **eif:** las erratas «coalició..» y «sol.licitin.».

## Lo que queda fuera y por qué

Todo sale de la preparación y de `programas-buscados.json`.

- **Usan un programa que ya está procesado:**
  - PSC, PSE-EE (PSOE) y PSIB-PSOE declaran el del PSOE.
  - Sumar Aragón declara el de Sumar.
  - AHI firma el manifiesto de CC (`cca/`).
- **Sin programa descargado:**
  - PSdeG-PSOE, PSN-PSOE, Sumar Andalucía, Sumar Galicia, Sumar Canarias e Izquierdas por la Independencia: no se encontró.
  - Sumar Més: solo está en la web, y no hay fichero en `fuentes/programas/`.
  - ASG: existe, pero no hay copia.
- **Copias no usadas:**
  - `compromis-sumar/programa-cas.pdf`, la versión castellana de Compromís.
  - `vox/Programa-VOX-2023-con-menos-peso.pdf` y `cca/COALICION_POR_CANARIAS.pdf`, las copias anteriores de Vox y CC, distintas de las del traspaso. Siguen en su carpeta.

## Nota del entorno

Durante la preparación y la limpieza, `/tmp` (tmpfs, 1,9 GB) se llenó. Los brutos y las salidas están enteros, porque se escribieron en `/home`. Al revisar, `/tmp` estaba al 24 %.

La línea del índice de SUMARECP (p3) lleva en el PDF un carácter de retroceso (U+0008) antes de «160»; se ha copiado tal cual.
