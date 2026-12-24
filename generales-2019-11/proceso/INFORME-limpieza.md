# Limpieza de generales-2019-11

Revisión de la sesión principal del paso 2 (22-12-2026). Hay 21 programas, de 20 candidaturas: Vox entra con dos documentos. Los tres últimos, PP-Foro, EH Bildu y PRC, se encontraron y se añadieron el 24-12-2026. En los 21, `coverage.py` solo echa en falta índice, cabeceras, pies, llamadas a nota y notas de procedencia que no son del partido. Además, `segment.py` cuadra las palabras y no deja ningún extracto sin página.

Lo que ha cambiado la sesión principal es una sola cosa, en `limpia/psc.py`. La tabla de candidatos al Senado de la contraportada se ha cambiado por una línea por provincia. Con la tabla, el troceo completo dejaba un extracto del PSC sin página (`sin página: 1`): las filas mezclaban las cuatro columnas del PDF y su arranque no estaba en la capa de texto de la p. 8. El texto es el mismo; las palabras pasan de 1.187 a 1.166 porque ya no se cuentan los `|` de la tabla.

El 24-12-2026 se arreglaron dos cosas que se vieron al clasificar: las sublistas de ocho medidas de Cs, que faltaban, y dos epígrafes de ERC que habían quedado como texto (ver «Documentos raros»).

## Programas y extractos

`extractos.json` tiene 7.396 extractos, de los que 6.347 son medidas.

| id | Clave | Idioma | Extractos | Medidas | Palabras |
|---|---|---|---:|---:|---:|
| psoe | PSOE | castellano | 189 | 178 | 13.138 |
| psc | PSC | catalán | 38 | 35 | 1.166 |
| pp | PP | castellano | 204 | 200 | 9.142 |
| vox | VOX | castellano | 100 | 100 | 3.559 |
| vox-economia | VOXECONOMIA | castellano | 74 | 53 | 3.232 |
| up | UP | castellano | 306 | 289 | 33.683 |
| ecp | ECP | catalán | 1.446 | 1.154 | 74.135 |
| encomun | ENCOMUN | gallego | 884 | 850 | 49.424 |
| erc | ERC | catalán | 857 | 656 | 54.732 |
| cs | CS | castellano | 250 | 250 | 16.303 |
| junts | JUNTS | catalán | 851 | 693 | 45.803 |
| pnv | EAJPNV | castellano | 226 | 158 | 17.538 |
| maspais | MASPAIS | castellano | 370 | 341 | 33.994 |
| compromis | COMPROMIS | valenciano | 1.038 | 962 | 44.926 |
| cup | CUP | catalán | 38 | 24 | 3.217 |
| cc | CC | castellano | 120 | 70 | 10.885 |
| bng | BNG | gallego | 286 | 235 | 13.736 |
| teruel | TERUELEXISTE | castellano | 27 | 26 | 1.054 |
| pp-foro | PPFORO | castellano | 31 | 29 | 1.349 |
| eh-bildu | EHBILDU | castellano | 26 | 24 | 1.391 |
| prc | PRC | castellano | 35 | 20 | 2.294 |
| **Total** | | | **7.396** | **6.347** | |

En los 21, las medidas son los puntos de lista de primer nivel (`- ` o `N. `). Se ha mirado el recuento de cada Markdown y una muestra de PSOE, PSC, Compromís, ECP, Más País y Junts.

## De dónde sale cada PDF

Los datos salen de `partidos.json` (`tipo_fuente`, `fuente` y `ocr`). Ningún PDF ha pasado por OCR. Seis se procesan desde un derivado en `proceso/ocr/`. Dos, Cs y Teruel Existe, son PDF generados a partir de la página web del partido. UP y Compromís son el PDF oficial con algo quitado. De PP-Foro y EH Bildu solo hay imágenes de las páginas: se han transcrito a mano, con las erratas del original, y se han pasado a PDF con las mismas páginas.

| id | Procedencia | Fichero que se procesa |
|---|---|---|
| psoe | Oficial (psoe.es), copia de Wayback del 9-11-2019, porque la web bloquea la descarga | `fuentes/programas/psoe/Ahora-progreso-programa-PSOE-10N-31102019.pdf` |
| psc | Oficial (socialistes.cat), de su archivo de historia electoral. **Solo resumen** | `fuentes/programas/psc/35_compromisos_socials.pdf` |
| pp | Oficial (pp.es) | `fuentes/programas/pp/pp_programa_electoral_2019.pdf` |
| vox | Oficial (voxespana.es), copia de Wayback del 24-11-2019. **Es un documento de 2018** | `fuentes/programas/vox/gal_c2d72e181103013447.pdf` |
| vox-economia | Oficial (voxespana.es), copia de Wayback del 8-11-2019. **Sectorial** | `fuentes/programas/vox/programa_economico_vox_10_n_web_1.pdf` |
| up | Oficial (podemos.info). **Derivado**: el PDF original sin el texto blanco oculto de la versión del 28A | `proceso/ocr/up.pdf` (original: `fuentes/programas/unidas-podemos/Podemos_programa_generales_10N.pdf`) |
| ecp | Oficial (encomupodem.cat), copia de Wayback del 9-11-2019 | `fuentes/programas/ecp/programa_ecp.10n.pdf` |
| encomun | Oficial (encomun.gal), copia de Wayback del 26-4-2022 | `fuentes/programas/en-comun-up/GEC_Programa_10N_v1.pdf` |
| erc | Oficial (esquerra.cat) | `fuentes/programas/erc-sobiranistes/e2019-2_programa.pdf` |
| cs | Oficial (ciudadanos-cs.org), publicado solo como página web. **Derivado**: PDF generado del HTML con `web_html.py` y Chromium | `proceso/ocr/cs.pdf` (original: `fuentes/programas/cs/programa-electoral.html`) |
| junts | Oficial (partitdemocrata.cat, la web del PDeCAT), copia de Wayback del 12-2-2026 | `fuentes/programas/jxcat-junts/Programa Electoral Eleccions Generals 10 novembre 2019_20191114101701.pdf` |
| pnv | Oficial (eaj-pnv.eus) | `fuentes/programas/eaj-pnv/programa-electoral-elecciones-generales-2019-10n.pdf` |
| maspais | Oficial (maspais.es), copia de Wayback del 9-11-2019. **Solo resumen** | `fuentes/programas/mas-pais-equo/programa.pdf` |
| compromis | Oficial (imparables.compromis.net). **Derivado**: solo la portada y las secciones de las generales del PDF del 28A | `proceso/ocr/compromis.pdf` (original: `fuentes/programas/mes-compromis/programa_complet_VAL.pdf`) |
| cup | Oficial (10n.cup.cat), copia de Wayback del 9-11-2019. **Propuesta de intervención, no programa completo** | `fuentes/programas/cup-pr/PROGRAMA cup 10N.pdf` |
| cc | Oficial (coalicioncanaria.org). **Acuerdo de coalición con manifiesto** | `fuentes/programas/cca-pnc-nc/10N_ACUERDO_Y_MANIFIESTO.pdf` |
| bng | Oficial (bng.gal, fichero en bnggaliza.opennemas.com) | `fuentes/programas/bng/19_bng_xerais_programa.pdf` |
| teruel | Oficial (teruelexiste.info), publicado solo como entrada de la web. **Derivado**: PDF generado del HTML con `web_html.py` y Chromium | `proceso/ocr/teruel.pdf` (original: `fuentes/programas/teruel-existe/programa-electoral-teruel-existe.html`) |
| pp-foro | Oficial (foroasturias.es), copia de Wayback del 28-5-2019. **Escaneado**, firmado para las generales de abril y mantenido en noviembre | `proceso/ocr/pp-foro.pdf`, de `proceso/ocr/pp-foro.html` (original: `fuentes/programas/pp-foro/programa_pp_foro_2019.pdf`) |
| eh-bildu | **De un tercero**: 20minutos, en SlideShare, 1-11-2019. Solo imágenes y su texto | `proceso/ocr/eh-bildu.pdf`, de `proceso/ocr/eh-bildu.html` (original: `fuentes/programas/eh-bildu/programa-electoral-bildu.pdf`) |
| prc | Oficial (docs.prc.es). **Folleto de las generales de abril**, mantenido en noviembre | `fuentes/programas/prc/Encarte_BAJ.pdf` |

Solo el de EH Bildu es de un tercero. El borrador de Cs que publicó okdiario no se usa (ver «Lo que queda fuera»).

## coverage.py

Cada programa se ha comprobado con `python -I pipeline/coverage.py <pdf> <markdown>`, con el PDF del campo `pdf`.

| Programa | Líneas que faltan | Qué son |
|---|---:|---|
| PSOE | 217 | Índice (pp. 2-12). Resume cada medida en una línea; el texto completo está en el cuerpo |
| PSC | 5 | Pie repetido «35 compromisos socials · …» (pp. 3-7) |
| PP | 0 | |
| VOX | 0 | |
| VOXECONOMIA | 5 | Líneas con llamada a nota (p6, p8, p10). El texto está; las llamadas van como `<sup>N</sup>` y por eso no casan |
| UP | 11 | Índice (p3), pie «Programa para un nuevo país» (p26) y 8 líneas de texto blanco oculto bajo el fondo de la portadilla de la p. 113 (ver «Documentos raros») |
| ECP | 46 | 43 cabeceras «BLOC 3. Justícia social i ciudadania» (pp. 69-123), 2 cabeceras de la presentación (pp. 4-5) y 1 línea del índice (p2) |
| ENCOMUN | 72 | 64 pies «En Común - Unidas Podemos · Programa Electoral Eleccións Xerais (Novembro) 2019» y 8 líneas del índice (p3) |
| ERC | 143 | 123 cabeceras «programa eleccions generals 2019», 19 líneas del índice y su título (pp. 2-4) |
| CS | 4 | Nota de procedencia del PDF generado (p1); no es del partido |
| JUNTS | 53 | Pie «PROGRAMA ELECTORAL — ELECCIONS AL CONGRÉS I AL SENAT — 10 N 2019» (páginas impares) |
| EAJPNV | 0 | |
| MASPAIS | 108 | 93 cabeceras «PROGRAMA ELECCIONES GENERALES 10N (RESUMEN)» y 15 líneas del índice (p2) |
| COMPROMIS | 7 | Rótulo de bloque «Cuidem de la gent» de las páginas separadoras |
| CUP | 0 | |
| CC | 32 | Cabecera «ACUERDO DE COALICIÓN ELECTORAL CC/PNC-NC (4 DE OCTUBRE DE 2019)» (pp. 2-33) |
| BNG | 0 | |
| TERUELEXISTE | 4 | Nota de procedencia del PDF generado (p1); no es del partido |
| PPFORO | 1 | La fecha de la firma (p5) |
| EHBILDU | 0 | |
| PRC | 2 | Título con las letras separadas, que está junto (p21), y título de la lista de candidatos (p22) |

Comprobado aparte:
- Las 217 líneas del PSOE son todas de las pp. 2-12. La p. 2 empieza por «INDICE» y la p. 13, por «INTRODUCCIÓN».
- La p. 113 de UP, renderizada, solo muestra el título «Garantías de Justicia Territorial» sobre fondo morado. Las líneas que faltan son de color `#ffffff` y no se ven.

### Salidas literales de coverage.py

Se copian tal cual, salvo dos cosas: se omite la primera línea (palabras del Markdown y páginas del PDF) y se quitan las líneas de cabecera o pie que se repiten más de dos veces, diciendo cuántas.

#### PSOE

```
generales-2019-11/proceso/markdown/PSOE_2019_programa.md: 217 líneas del PDF no encontradas
  p2: Derogación urgente de los aspectos más lesivos de la reforma laboral,
  p2: combatiendo la precariedad y el fraude laboral.
  p2: Nuevo Estatuto de los Trabajadores, recuperando el papel crucial de la
  p2: Incremento del SMI hasta situarlo en el 60% del salario medio.
  p2: Trabajadores autónomos: progresiva equiparación de sus niveles de
  p2: protección a los correspondientes al trabajador asalariado.
  p2: Modificación de la legislación sobre Salud Laboral, incluyendo nuevos
  p2: Economía Social: potenciación de las empresas de este sector.
  p2: Apoyo a la internacionalización de nuestras empresas, en particular de las
  p2: Blindaje de las pensiones públicas en la Constitución y nuevo acuerdo en
  p2: la Comisión del Pacto de Toledo para garantizar sostenibilidad financiera
  p2: y mantenimiento del poder adquisitivo de las pensiones de acuerdo con el
  p2: IPC real y mejora de las pensiones mínimas y no contributivas.
  p2: 1.10. Actualización de las pensiones en 2020 de acuerdo con el IPC real,
  p2: anticipando lo propuesto sobre el mantenimiento de su poder adquisitivo.
  p2: 1.11. Estatuto del Empleado Público: Desarrollo.
  p2: 1.12. Aumento del Salario de los empleados públicos en un 2% en 2020.
  p2: 1.13. Policías Nacionales y Guardias Civiles: cumplimiento de los acuerdos
  p2: existentes para la equiparación con los cuerpos autonómicos e impulso al
  p3: • Garantía de igualdad de trato y oportunidades.
  p3: • Presencia equilibrada en los Consejos de Administración.
  p3: • Equiparación permisos de paternidad y maternidad.
  p3: • Ley de usos del tiempo y racionalización de horarios.
  p3: • Pacto de Estado contra la violencia de Género: pleno desarrollo
  p3: • Consentimiento y delitos sexuales: “Solo sí es sí”.
  p3: • Ley contra la trata con fines de explotación sexual: hacia la
  p3: • Pacto Educativo, nueva Ley e incremento de recursos públicos.
  p3: • Escuelas públicas para niños de 0 a 3 años.
  p3: • Revisión del sistema de becas.
  p3: • Estrategia de Digitalización en Educación y Formación Profesional.
  p3: • Carrera docente: potenciación.
  p3: • Plan contra el fracaso y el abandono escolar.
  p3: • Inclusión y eliminación de la segregación escolar.
  p3: • Gratuidad de libros, material escolar y comedor.
  p3: • Orientación escolar para asegurar el desarrollo de todos los
  p4: • Becas y ayudas en la universidad.
  p4: • Pacto por la universidad: nueva Ley.
  p4: • Creación de un gran parque de alquiler asequible.
  p4: • Nueva Ley de vivienda. No a la especulación con la vivienda
  p4: • Medidas específicas para atender las necesidades habitacionales
  p4: • Eliminación de los copagos.
  p4: • Incremento de los recursos para el Sistema Nacional de
  p4: • Reforzar las políticas contra el tabaquismo.
  p4: • Estrategia de salud mental y prevención del suicidio.
  p4: • Enfermedades raras; atención al cáncer infantil.
  p4: • Terapias avanzadas hacia la medida de precisión.
  p4: • Erradicar las speudoterapias y movimientos anti-vacunas.
  p4: • Consolidación del Sistema de Atención a la Dependencia:
  p4: reducción de listas de espera.
  p4: • Ley para la protección integral de la Infancia y la
  p4: • Nueva Ley de familias, para dar un tratamiento equitativo y
  p4: acorde a las necesidades de las diferentes situaciones.
  p5: • Regulación del consumidor vulnerable y de la obsolescencia
  p5: • Prohibición de cortes de agua, luz y gas en situaciones de
  p5: • Máxima eficacia del gasto público.
  p5: • Convergencia con los países de nuestro entorno.
  p5: • Reforma en base a mayor justicia fiscal, sin perjuicio para familias
  p5: • Ley contra el Fraude Fiscal.
  p5: • Ampliación de la lista de morosos.
  p5: • Mayor control de contribuyentes con elevados patrimonios.
  p5: • Modificaciones normativas para permitir a los ayuntamientos
  p5: • Desactivación de la Tasa Rosa y reducción del IVA de los productos
  p5: • Ley contra la corrupción. Refuerzo de la Oficina de Conflicto de
  p5: • Elección en el Parlamento de miembros de órganos constitucionales
  p5: y organismos reguladores, primando igualdad, mérito, capacidad y
  p5: • Nueva Ley de seguridad ciudadana: derogación de la Ley mordaza.
  p5: • Eliminación del voto rogado.
  p5: • Ley de regulación de la eutanasia y Ley de derechos y garantías de
  p5: la dignidad de la persona al final de su vida.
  p5: • Denuncia de los Acuerdos entre España y la Santa Sede.
  p5: • Recuperación de bienes inmatriculados indebidamente por la
  p5: • Consejos Sectoriales de verificación del cumplimiento del Programa
  p6: • Ley para la Igualdad de trato y no Discriminación, Ley contra la
  p6: discriminación de las personas LGTBI, reforma de la Ley de
  p6: • Medidas para mejorar el acceso y la permanencia en la educación y
  p6: • Plan de acción contra los delitos de odio, garantizando la
  p6: prevención y la atención especializada a las víctimas.
  p6: • Pacto de Estado sobre inmigración, incluyendo la revisión de la
  p6: legislación actual, eliminando el principio de reciprocidad del
  p6: derecho al sufragio en las elecciones municipales de los extranjeros
  p6: • Reforma de la legislación sobre la obtención de la nacionalidad por
  p6: • Medidas específicas para apoyar a mujeres inmigrantes y
  p6: refugiadas en situación de vulnerabilidad.
  p6: • Agilización de trámites administrativos, en particular en los casos de
  p6: • Desarrollo de aspectos pendientes de la legislación sobre derecho
  p6: • Lucha contra el terrorismo y reconocimiento y respeto a sus
  p6: • Pacto de Estado para la Modernización del Administración de
  p6: • Derogación de la reforma del artículo 324 de la Ley de
  p7: • Potenciación de las Vocaciones STEM e impulso de las habilidades
  p7: • Fomento de la Formación Profesional para adaptarla al mercado
  p7: • Relevo generacional en las zonas afectadas por vaciamiento
  p7: • Refuerzo del derecho constitucional al medio ambiente.
  p7: • Aprobación de la Ley de Cambio Climático y Transición Ecológica,
  p7: del Plan Integral de Energía y Clima, de la Estrategia de Transición
  p7: Justa: en 2030, el 74% de la electricidad será renovable y el 100%
  p7: • Cada 5 años, presupuestos de carbono obligatorios para todos los
  p7: • Aprobación de un “Pacto Verde”, alineado con el Green Deal de la
  p7: UE, que comportara la reorientación de varias políticas.
  p7: • Reforma del mercado eléctrico, para favorecer la penetración de las
  p7: energías renovables trasladando la reducción de su coste al precio
  p7: • Plan de vivienda sostenible, promoviendo la rehabilitación con
  p7: criterios de eficiencia energética, energías renovables y auto
  p7: • Ley de Movilidad Sostenible. Obligatoriedad de delimitar zonas de
  p7: bajas emisiones en todas las ciudades de más de 50.000 habitantes
  p7: • Apoyo a la innovación tecnológica en el sector de la automoción
  p7: para conseguir eliminar las emisiones de CO2 en los vehículos
  p7: nuevos en el horizonte 2040.
  p7: • Pacto por la industria, con incentivos para favorecer su transición
  p7: ecológica y digital y aumentar su peso en el PIB.
  p7: • Política del agua, acorde con el desafío del cambio climático: más
  p7: ahorro y eficiencia y tecnologías avanzadas que garanticen
  p7: suministro, calidad y menor impacto ambiental.
  p8: • Remuneración más equilibrada en la cadena alimentaria a favor de
  p8: los productores, incentivando el consumo responsable de alimentos.
  p8: • Reducción de la huella ecológica del turismo y de su estacionalidad,
  p8: aprovechando el atractivo de nuestro patrimonio histórico-cultural y
  p8: • Estrategia de economía circular, incluyendo una Ley sobre plásticos
  p8: de un solo uso, con el objetivo de “residuo cero” en 2050.
  p8: • Preservación de la biodiversidad terrestre y marina en todas las
  p8: políticas sectoriales e introducción del “pago por servicios
  p8: reglamentada, y promoción de la trazabilidad de los alimentos
  p8: Forestales, mejorando y homogeneizando sus condiciones de
  p8: trabajo en todo el territorio.
  p8: • Actualización del Libro Blanco de la Educación Ambiental.
  p8: • Plan de Salud y Medio Ambiente, con especial énfasis en la
  p8: prevención y en el principio de precaución.
  p8: • Defensa de una Política Agraria Común suficientemente dotada.
  p8: • Mejora del Sistema de seguros agrarios.
  p8: • Política agrícola alineada con los “ecoesquemas” de la UE, para
  p8: garantizar rentabilidad y mayor sostenibilidad.
  p8: • Legislación de la cadena alimentaria para un reparto más justo y
  p8: • Aumento de la Inversión pública  con planificación plurianual que
  p8: garantice la plena implementación.
  p8: • Eliminación de las trabas burocráticas.
  p8: • Aprobación del Estatuto de Personal Docente Investigador, en el
  p8: contexto de una nueva Ley de universidades.
  p9: • Estabilización mediante suficiente Oferta Pública de Empleo,
  p9: aumentando la tasa de reposición de determinados puestos de
  p9: • Medidas específicas para cerrar la brecha de género en los
  p9: • Estrategia de Nación Emprendedora, incluyendo una ley de startups
  p9: y el apoyo específico a las PYMEs.
  p9: • Plan de apoyo a las tecnologías incentivadoras del cambio (big
  p9: data, internet de las cosas, súpercomputación...).
  p9: • Creación de una entidad pública para la financiación de la
  p9: transformación digital y de la transición ecológica, que integre
  p9: • Desarrollo de competencias digitales en el alumnado, desde la
  p9: educación primaria a la Formación Profesional, reformando el
  p9: • Completar el despliegue de redes e implantar y potenciar la
  p9: • Estrategia de ciudadanía digital, incluido un bono social de acceso a
  p9: • Programa para atraer y retener el talento de mujeres en el ámbito
  p9: digital, que comience por incentivar las vocaciones en edades
  p9: • Avance de la digitalización de la Administración para la evaluación y
  p9: definición de políticas públicas y para la agilización y mejora de los
  p9: • Plan de Ciberseguridad y potenciación del INCIBE, también como
  p9: polo de emprendimiento. Programas específicos para proteger a los
  p10: 5.1.1. España fuerte y cohesionada: haciendo frente al conflicto de
  p10: convivencia en Cataluña desde la Constitución y el dialogo.
  p10: 5.1.2. El Estado Autonómico puede garantizar la diversidad, la unidad y la
  p10: solidaridad, actuando todas las administraciones con lealtad institucional.
  p10: 5.1.3. Fortaleceremos todos los instrumentos de cooperación y coordinación,
  p10: entre el Gobierno de España y las Comunidades Autónomas y entre las
  p10: Comunidades Autónomas. Reforma del Senado.
  p10: 5.1.4. Clarificación de las respectivas competencias y mejora del intercambio
  p10: entre administraciones y participación de las Comunidades Autónomas
  p10: en determinadas actuaciones del Gobierno de España.
  p10: 5.1.5. Nuevo sistema de financiación autonómica.
  p10: 5.1.6. Nuevo sistema de financiación local.
  p10: 5.2.1. Aprobación de la Estrategia contra el reto demográfico.
  p10: 5.2.2. Mejora de la conexión con infraestructuras de tipo malla, mayor
  p10: inversión en trenes de cercanías y finalización corredores ya previstos.
  p10: 5.2.4. Servicio público de transporte diario hasta cabecera de comarca y
  p10: atención a domicilio para poblaciones sin centro de salud.
  p10: 5.2.5. Conectividad de todo el territorio: banda ancha a 30 MPs y 3G.
  p10: 5.2.6. Oficinas Comarcales para la Cohesión Territorial, para promover la
  p10: máxima implicación de todas las administraciones en la prestación de
  p10: servicios públicos básicos, así como las condiciones para la creación de
  p10: empleo en el medio rural.
  p10: 5.2.7. Inventario de bienes inmuebles y rústicos en manos muertas para
  p10: movilizarlo en favor de la fijación de población
  p11: 5.2.8. Aplicación plena de la Ley de Desarrollo Rural.
  p11: 5.2.9. Recuperación de efectivos de la policía y guardia civil para garantizar la
  p11: seguridad en todo el territorio.
  p11: 5.2.10. Criterios territoriales para reducir la desigualdad en el medio rural y
  p11: • Implementación de los instrumentos ya creados de la Agenda 2030,
  p11: garantizando la máxima coherencia de las políticas de todas las
  p11: administraciones para el cumplimiento de los objetivos de desarrollo
  p11: 6.1. Impulso desde la UE a un multilateralismo basado en reglas, para garantizar
  p11: una globalización más justa y sostenible, con respeto a los derechos
  p11: humanos y cumpliendo la Agenda 2030.
  p11: 6.2. Apoyo al New Green Deal de la UE
  p11: 6.3. La UE debe reducir la pobreza y la desigualdad. España apoyará: salario
  p11: mínimo interprofesional a nivel europeo; seguro europeo de desempleo;
  p11: consolidación del Pilar social de la UE, con carácter vinculante; estrategia
  p11: europea para la igualdad de género, vinculante; normas europeas para
  p11: garantizar la igualdad de trato y contra toda discriminación.
  p11: 6.4. Culminación de la Unión Económica y Monetaria: Creación de un Seguro
  p11: Europeo de Depósitos, armonización fiscal y erradicación de los paraísos
  p11: 6.5. Política europea de inmigración, modificando el sistema de acogida,
  p11: respetando los derechos humanos y trabajando con los países de origen y
  p11: 6.6. Contribuir desde España al cumplimiento de la Agenda 2030 a nivel europeo.
  p11: Aumento de la AOD hasta el 0,5% RNB a final de legislatura. Refuerzo de la
  p11: AECID y modificación de la legislación vigente, garantizando mayor
  p11: 6.7. La UE y América Latina.
  p12: 6.8. África, una prioridad para la UE. Apoyo al empoderamiento de la mujer, la
  p12: creación de instituciones democráticas, la educación y la sanidad, el
  p12: desarrollo tecnológico y la prevención y mitigación de los efectos del cambio
  p12: 6.9. Máxima exigencia de cumplimiento por parte de terceros países de las
  p12: normas sociales y ambientales, a través de los Tratados Comerciales, para
  p12: los que hay que reforzar la transparencia en su diseño y la evaluación de sus
  p12: resultados por parte del parlamento europeo.
  p12: 6.10. Fortalecer la seguridad de la UE ante todo tipo de riesgos, promoviendo la
  p12: paz fuera de nuestras fronteras, y avanzando en la Unión Europea de la
  p12: 6.11. Impulsar la eliminación de la exigencia de la unanimidad para
  p12: determinadas decisiones para hacer viable el avance en la integración
  p12: europea, en su caso a varias velocidades.
  p12: 6.12. Avanzar hacia una auténtica integración política en una Europa federal,
  p12: en la que participe activamente la España autonómica.
```

#### PSC

```
generales-2019-11/proceso/markdown/PSC_2019_programa.md: 5 líneas del PDF no encontradas
  p3: 35 compromisos socials  ·  35 compromisos socials  ·
  p4: 35 compromisos socials  ·  35 compromisos sociales  ·
  p5: ·  35 compromisos socials  ·  35 compromisos socials  ·
  p6: ·  35 compromisos socials  ·  35 compromisos socials
  p7: 35 compromisos socials  ·  35 compromisos socials
```

#### PP

```
generales-2019-11/proceso/markdown/PP_2019_programa.md: 0 líneas del PDF no encontradas
```

#### VOX

```
generales-2019-11/proceso/markdown/VOX_2019_programa.md: 0 líneas del PDF no encontradas
```

#### VOXECONOMIA

```
generales-2019-11/proceso/markdown/VOXECONOMIA_2019_programa.md: 5 líneas del PDF no encontradas
  p6: Tenemos un elevado paro estructural1. Ahora mismo el desempleo alcanza la cifra
  p6: de 3,23 millones de personas2 y el paro juvenil es del 33,2%3. No podemos seguir
  p8: sólo representa el 61%4 de lo que producen, y más libertad para gestionar su dinero.
  p10: PIB5 y lo que es más importante: de seguir así será imposible atender el pago de sus
  p10: gasto, el 22,6% de los ingresos y el 208,1% de sus gastos de personal6. Una subida de los
```

#### UP

```
generales-2019-11/proceso/markdown/UP_2019_programa.md: 11 líneas del PDF no encontradas
  p3: Garantías de Justicia Fiscal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 105
  p3: Garantías de Justicia Territorial. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 113
  p26: Programa para un nuevo país
  p113: ciada ha perpetuado zonas periféricas en el interior de nuestro
  p113: juventud sale solo con un billete de ida. Este desequilibrio se ha
  p113: intensificado en los últimos tiempos y ha afectado, incluso, a
  p113: Al mismo tiempo que dejan una España vaciada, las derechas
  p113: de Aznar quieren enfrentar a los distintos pueblos de este país.
  p113: Desde su misma Constitución, este es un país plurinacional en
  p113: el que la inmensa mayoría de sus pueblos conviven con frater­
  p113: nidad y deben poder elegir su destino. A su vez, hay que te­
```

#### ECP (sin las 43 líneas «BLOC 3. Justícia social i ciudadania»)

```
generales-2019-11/proceso/markdown/ECP_2019_programa.md: 46 líneas del PDF no encontradas
  p2: BLOC 3. Justícia social i ciutadana
  p4: Per un acord social,verd i feminista
  p5: Per un acord social,verd i feminista
```

#### ENCOMUN (sin las 62 líneas «En Común - Unidas Podemos · Programa Electoral Eleccións Xerais Novembro 2019»)

```
generales-2019-11/proceso/markdown/ENCOMUN_2019_programa.md: 72 líneas del PDF no encontradas
  p3: 101 |  3.3. Un catálogo ampliado de dereitos civís
  p3: 105 |  3.4. Un pais con memoria da súa historia
  p3: 109 |  3.5. Dereitos tamén dos animais
  p3: 112 |  4.0 Reformar o modelo de Estado
  p3: 114 |  4.1. Reformar o modelo de Estado, avanzar no autogoberno
  p3: 115 |  4.2. Máis recursos para Galicia, reformando o sistema de financiamento para avanzar na
  p3: 118 |  4.3. Un sistema fiscal xusto, que aumente os ingresos coa maior aportación dos que
  p3: 121 |  4.4. Política exterior en paz e democracia
  p8: En Común - Unidas Podemos · Programa Electoral Eleccións Xerais 2019
  p80: En Común - Unidas Podemos · Programa Electoral Eleccións Xerais 2019
```

#### ERC (sin las 123 líneas «programa eleccions generals 2019»)

```
generales-2019-11/proceso/markdown/ERC_2019_programa.md: 143 líneas del PDF no encontradas
  p2: PROGRAMA ELECCIONS GENERALS 2019
  p4: la desprotecció del medi ambient ..............................................................................................100
  p4: destrucció a tota costa................................................................................................................101
  p4: B) CONSTRUÏM UNA REPÚBLICA SOSTENIBLE I AMB EQUILIBRI TERRITORIAL..............102
  p4: una administració pública republicana: propera, eficient i transparent.......................................102
  p4: un territori equilibrat i ben connectat...........................................................................................104
  p4: una república que garanteixi el dret a accedir a un habitatge digne ..........................................106
  p4: un model mediambientalment sostenible, integral i innovador...................................................107
  p4: 7. UNIFORMITAT O DIVERSITAT..................................................................................................111
  p4: A) SUPEREM UN ESTAT UNIFORME AL·LÈRGIC A LA DIFERÈNCIA ..................................111
  p4: negació de la realitat pluricultural i plurilingüística......................................................................111
  p4: atac al model d’escola catalana..................................................................................................113
  p4: atac a l’espai català de mitjans de comunicació.........................................................................113
  p4: persones estrangeres tractades com a mercaderia....................................................................114
  p4: B) CONSTRUÏM UNA REPÚBLICA DIVERSA CULTURALMENT AVANÇADA........................115
  p4: una república catalana per a una societat diversa......................................................................116
  p4: el català, llengua vertebradora d’una societat plurilingüe...........................................................118
  p4: una república creativa que inverteixi en cultura..........................................................................120
  p4: un espai de comunicació per a una ciutadania lliure i informada................................................122
  p4: un projecte educatiu de país.......................................................................................................123
```

#### CS

```
generales-2019-11/proceso/markdown/CS_2019_programa.md: 4 líneas del PDF no encontradas
  p1: Documento generado a partir de una página web: el programa de Ciudadanos para el 10N se
  p1: publicó como página web (https://www.ciudadanos-cs.org/programa-electoral); este PDF reproduce
  p1: literalmente y en su orden el texto de la copia descargada el 21 de diciembre de 2026, sin el menú,
  p1: el pie, los botones ni el aviso de cookies.
```

#### JUNTS (sin las 53 líneas «PROGRAMA ELECTORAL — ELECCIONS AL CONGRÉS I AL SENAT — 10 N 2019»)

```
generales-2019-11/proceso/markdown/JUNTS_2019_programa.md: 53 líneas del PDF no encontradas
```

#### EAJPNV

```
generales-2019-11/proceso/markdown/EAJPNV_2019_programa.md: 0 líneas del PDF no encontradas
```

#### MASPAIS (sin las 93 líneas «PROGRAMA ELECCIONES GENERALES 10N (RESUMEN)»)

```
generales-2019-11/proceso/markdown/MASPAIS_2019_programa.md: 108 líneas del PDF no encontradas
  p2: Recursos Naturales, Biodiversidad y Adaptación al Cambio Climático  p. 14
  p2: Un País Más justo p. 25
  p2: España, un país de cuidados  p. 40
  p2: Un País más feminista p. 41
  p2: Un País Más saludable p. 50
  p2: Más Educación p. 55
  p2: Más Cultura p. 60
  p2: Políticas Sociales p. 66
  p2: Un país para la infancia  p. 66
  p2: Un país que cuida de sus mayores p. 68
  p2: prioridad de Más País-EQUO p. 69
  p2: dad funcional p. 71
  p2: Un País que cuida a los animales p. 74
  p2: Por una Europa ecológica, justa y de Paz 	p. 96
  p2: Cooperación Internacional para el Desarrollo Sostenible p. 100
```

#### COMPROMIS (sin las 7 líneas «Cuidem de la gent»)

```
generales-2019-11/proceso/markdown/COMPROMIS_2019_programa.md: 7 líneas del PDF no encontradas
```

#### CUP

```
generales-2019-11/proceso/markdown/CUP_2019_programa.md: 0 líneas del PDF no encontradas
```

#### CC (sin las 32 líneas «ACUERDO DE COALICIÓN ELECTORAL CC/PNC-NC (4 DE OCTUBRE DE 2019)»)

```
generales-2019-11/proceso/markdown/CC_2019_programa.md: 32 líneas del PDF no encontradas
```

#### BNG

```
generales-2019-11/proceso/markdown/BNG_2019_programa.md: 0 líneas del PDF no encontradas
```

#### TERUELEXISTE

```
generales-2019-11/proceso/markdown/TERUELEXISTE_2019_programa.md: 4 líneas del PDF no encontradas
  p1: Documento generado a partir de una página web: el programa de Teruel Existe para el 10N se
  p1: publicó como entrada de su web (https://teruelexiste.info/programa-electoral-teruel-existe/, 2 de
  p1: noviembre de 2019); este PDF reproduce literalmente y en su orden el texto de la copia descargada
  p1: el 21 de diciembre de 2026, sin el menú, el pie, las imágenes, el vídeo ni el tuit incrustado.
```

### Salida literal de segment.py

`python -I pipeline/segment.py generales-2019-11 generales-2019-11/proceso/extractos.json`:

```
PSOE: 189 extractos (178 medidas), 13138/13138 palabras, sin página: 0, más largos: [(204, 'psoe-0005'), (207, 'psoe-0004'), (216, 'psoe-0003')]
PSC: 38 extractos (35 medidas), 1166/1166 palabras, sin página: 0, más largos: [(55, 'psc-0028'), (60, 'psc-0035'), (76, 'psc-0001')]
PP: 204 extractos (200 medidas), 9142/9142 palabras, sin página: 0, más largos: [(177, 'pp-0002'), (179, 'pp-0001'), (207, 'pp-0004')]
VOX: 100 extractos (100 medidas), 3559/3559 palabras, sin página: 0, más largos: [(69, 'vox-0086'), (71, 'vox-0044'), (72, 'vox-0073')]
VOXECONOMIA: 74 extractos (53 medidas), 3232/3232 palabras, sin página: 0, más largos: [(210, 'vox-economia-0018'), (213, 'vox-economia-0056'), (214, 'vox-economia-0041')]
UP: 306 extractos (289 medidas), 33683/33683 palabras, sin página: 0, más largos: [(281, 'up-0172'), (286, 'up-0198'), (315, 'up-0042')]
ECP: 1446 extractos (1154 medidas), 74135/74135 palabras, sin página: 0, más largos: [(284, 'ecp-1359'), (337, 'ecp-1134'), (350, 'ecp-0012')]
ENCOMUN: 884 extractos (850 medidas), 49424/49424 palabras, sin página: 0, más largos: [(244, 'encomun-0730'), (261, 'encomun-0468'), (347, 'encomun-0113')]
ERC: 857 extractos (656 medidas), 54732/54732 palabras, sin página: 0, más largos: [(220, 'erc-0293'), (222, 'erc-0026'), (223, 'erc-0392')]
CS: 250 extractos (250 medidas), 16303/16303 palabras, sin página: 0, más largos: [(118, 'cs-0193'), (123, 'cs-0143'), (143, 'cs-0035')]
JUNTS: 851 extractos (693 medidas), 45803/45803 palabras, sin página: 0, más largos: [(220, 'junts-0024'), (243, 'junts-0300'), (289, 'junts-0353')]
EAJPNV: 226 extractos (158 medidas), 17538/17538 palabras, sin página: 0, más largos: [(216, 'pnv-0056'), (220, 'pnv-0002'), (285, 'pnv-0171')]
MASPAIS: 370 extractos (341 medidas), 33994/33994 palabras, sin página: 0, más largos: [(331, 'maspais-0275'), (414, 'maspais-0011'), (415, 'maspais-0358')]
COMPROMIS: 1038 extractos (962 medidas), 44926/44926 palabras, sin página: 0, más largos: [(252, 'compromis-0409'), (289, 'compromis-0246'), (330, 'compromis-0095')]
CUP: 38 extractos (24 medidas), 3217/3217 palabras, sin página: 0, más largos: [(208, 'cup-0005'), (211, 'cup-0003'), (221, 'cup-0006')]
CC: 120 extractos (70 medidas), 10885/10885 palabras, sin página: 0, más largos: [(208, 'cc-0064'), (208, 'cc-0105'), (230, 'cc-0115')]
BNG: 286 extractos (235 medidas), 13736/13736 palabras, sin página: 0, más largos: [(213, 'bng-0030'), (218, 'bng-0074'), (219, 'bng-0003')]
TERUELEXISTE: 27 extractos (26 medidas), 1054/1054 palabras, sin página: 0, más largos: [(68, 'teruel-0025'), (86, 'teruel-0023'), (202, 'teruel-0001')]
```

## Documentos raros

**Resúmenes o documentos que no son el programa completo:**
- **PSC**: «Ara sí. 35 compromisos socials», 8 páginas, unas 1.200 palabras. El texto no nombra la elección.
  - La contraportada (p. 8) es propaganda: cabezas de lista y candidatos al Senado. Se conserva porque solo se pueden quitar índice, cabeceras, pies y créditos. Forma un extracto de texto (psc-0038).
  - `tipo_fuente` dice que la portada es una imagen sin texto, pero «ARA SÍ.» está en la capa de texto.
- **Más País**: es el programa «Reducido», con la cabecera «(RESUMEN)» en cada página. Remite a programas sectoriales completos, que no se han procesado.
- **CUP**: es una «proposta d'intervenció» de 10 páginas. El propio texto dice que no es un programa exhaustivo.
- **CC**: es el acuerdo de coalición CC-PNC / Nueva Canarias.
  - El manifiesto «Hagamos fuerte a Canarias» (pp. 4-21) es la parte programática.
  - Los capítulos 3-9 son normas internas: listas, financiación, portavocías y comisiones. Allí las listas van sangradas y no cuentan como medidas.
- **Vox**: «100 medidas para la España Viva» es de octubre de 2018 y no nombra el 10N. Es lo que enlazaba la web de Vox como programa durante la campaña.
- **Vox (economía)**: es el «Programa económico. Resumen ejecutivo», de 17 páginas, que completa el anterior.
  - Las 7 notas al pie van al final de su capítulo.
  - Las llamadas a nota van como `<sup>N</sup>`.
- **Teruel Existe**: es corto (unas 1.100 palabras), pero completo. Es la entrada de su web del 2-11-2019.

**Documentos de otra elección:**
- **Compromís**: es el programa del 28A, que Més Compromís asumió para el 10N.
  - Habla de «les eleccions del 28 d'abril».
  - Quedan fuera los rótulos de bloque («Cuidem de la gent», «Protegim la Terra», «Garantim drets»), que agrupan los capítulos. Con ellos se pierde ese nivel de agrupación.
  - Quedan fuera las medidas 8 y 9 de «Cooperació internacional» (p. 131), que en el PDF son solo el número, sin texto.
- **ECP**: es del 10N, pero arrastra restos de programas anteriores: el «Pla estratègic… 2016-2020», el TTIP y un «(veure 8.5)» que no existe en este documento.
  - Hay un párrafo repetido entre 3.9 y 3.10 y erratas del propio PDF; se dejan como están.
  - El texto se rehízo desde el PDF con PyMuPDF (`PDF = None`) y no desde el bruto, pero la cabecera del Markdown dice «pymupdf4llm» igualmente. Lo mismo pasa con UP, Compromís y Más País, que leen el PDF para colocar números o niveles.
- **UP**: es el programa del 10N. Dice «las elecciones del 10 de noviembre» y remite a su programa de 2016.
  - En la p. 113 queda texto blanco oculto bajo el fondo morado: una versión anterior de la introducción de «Garantías de Justicia Territorial», que dice «las derechas de Aznar» donde la p. 115 dice «los partidos de siempre».
  - Ese texto no se ve, así que no entra en el Markdown.
  - El campo `ocr.herramienta` de `partidos.json` dice que el texto blanco «visible» de la p. 113 se conserva, pero no es visible. Lo que dice ahí habría que corregirlo, o quitar ese texto con `quitar_texto_blanco.py` como el de las demás páginas. Al Markdown no le afecta ninguna de las dos cosas.

**Cs: sublistas de ocho medidas.** En la web, las medidas 16, 84, 97, 141, 148, 186, 200 y 221 llevan una sublista que cuelga de la lista y no de su punto, y `web_html.py` se la saltaba. Se ha corregido el script, se ha vuelto a generar `proceso/ocr/cs.pdf` y se han actualizado los extractos con `actualizar_extractos.py`: siguen siendo 250, con los mismos ids.

**ERC: dos epígrafes que salían como texto.** «Mentrestant, mesures que presentarem al Congrés i al Senat» (pp. 120 y 122) salía de la conversión como un párrafo en negrita, y ocho medidas para el Congreso (`erc-0817` a `erc-0822`, `erc-0838` y `erc-0839`) quedaban bajo «Propostes per a la República Catalana». Ya van en su sección. Los dos extractos que eran solo el epígrafe (`erc-0816` y `erc-0837`) desaparecen; los demás conservan su id.

**Otros idiomas:** se quedan en su idioma, sin traducir.
- Catalán: PSC, ECP, ERC, Junts, CUP.
- Valenciano: Compromís.
- Gallego: En Común-UP, BNG. El BNG tiene además el apartado de la AGAL en el anexo en portugués (norma reintegracionista), como en el PDF.

**Dudas de estructura que se dejan como están** (las explican los informes de limpieza y el docstring de cada `limpia/<id>.py`):
- PNV: las «10 razones para votar a EAJ-PNV» cuentan como 10 medidas, aunque repiten compromisos anteriores.
- Compromís: los 10 logros numerados de la introducción también cuentan como medidas.
- ERC: los ejes numerados de cada ámbito cuentan como medidas.
- Junts: en «Política energètica» y «Garantir la competitivitat empresarial», los rótulos de primer nivel pasan a títulos `#####` y sus subviñetas pasan a medidas.
- PSOE 1.7 y 6.6, CUP eje 1 d y CC (párrafo del Sáhara): hay párrafos que en el PDF van dentro de una medida y quedan como extracto de texto aparte.
- ECP: `ecp-0348` es solo «Per això proposem:», repetido en el PDF.

## Lo que queda fuera y por qué

- **Cs**: el PDF «Borrador_Pro Cs_10N» (`fuentes/programas/cs/ciudadanos-programa-electoral-10n.pdf`), publicado por okdiario, no se procesa. Es un borrador y no es copia oficial. Se usa la página web oficial.
- **Compromís**: las secciones de las Corts Valencianes y el índice (pp. 2-5) del PDF del 28A, que es de 306 páginas. Son de otra elección.
- **UP**: el texto blanco oculto de la versión del 28A (pp. 4, 5, 6, 9, 16, 25, 37, 53, 62, 73, 95, 107 y 115), quitado en `proceso/ocr/up.pdf`, y el de la p. 113, que no se ve y no entra en el Markdown. Tampoco se procesa la síntesis de programa de IU.
- **Candidaturas con escaño sin programa propio**, sin entrada en `partidos.json`:
  - PSdeG-PSOE y PSE-EE, que llevan el del PSOE;
  - las cinco listas territoriales de Unidas Podemos (Andalucía, Comunitat Valenciana, Baleares, Asturias y Navarra), que llevan el de Podemos;
  - Navarra Suma y ASG, de las que no se ha encontrado ninguno.
- **Otros documentos de partidos que sí están**, sin procesar:
  - los dos resúmenes del BNG;
  - la versión en castellano de la CUP;
  - los programas sectoriales de Más País;
  - la imagen del programa de Teruel Existe;
  - la versión en euskera del PNV, que no se ha buscado.
- **Lo quitado dentro de cada programa**: índices, cabeceras, pies, números de página, portadillas, contraportadas sin programa y lemas sueltos. Los informes de limpieza lo detallan, y lo confirman las salidas de coverage de arriba.
