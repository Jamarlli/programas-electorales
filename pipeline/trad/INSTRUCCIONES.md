# Traducción de los programas electorales

Este repositorio reúne los programas electorales de cada elección ordenados por temas. Cada programa está en su idioma original: castellano (es), catalán (ca), valenciano (va), gallego (gl) o euskera (eu). Los que no están en castellano se traducen al castellano, y si una elección tiene una web en varios idiomas (como Programas 29N en las generales de 2026), se traducen también a los demás. Un lector tiene que poder fiarse de que la traducción dice **exactamente lo mismo** que el programa: ni más, ni menos, ni con otro tono.

Quien te encarga el trabajo te dice la elección (`<eleccion>`, su id en `elecciones.json`, por ejemplo `generales-2023-07`) y el lote. Todas las rutas son desde la raíz del repositorio, y desde ahí se ejecuta todo, siempre con `python -I`. En lo que sigue, `<trad>` es `<eleccion>/proceso/trad`.

## Qué hay en cada lote

`<trad>/lotes/<idioma>-NNN.txt` contiene una serie de extractos:

```
@@@ <id>
@h
<titular: lo hemos escrito nosotros, en castellano>
@t
<texto literal del programa, en Markdown>
@q
<cita: un trozo literal del texto de ese mismo extracto>
```

- `@h` falta cuando no hay que traducir el titular; `@t` y `@q` faltan cuando el texto ya está en el idioma de destino.
- `@t` puede estar en castellano, catalán, valenciano, gallego o euskera: cada programa está en su idioma.
- En los lotes `<idioma>-rutas.txt` cada entrada tiene un solo campo, `@s`. Es el título de un apartado del programa o, en las entradas `titulo:<partido>`, el título del programa entero.

## Qué hay que entregar

Un fichero con **la misma estructura**: los mismos `@@@ id` en el mismo orden y los mismos campos, cada uno con su traducción. Va en `<trad>/salida/<lote>.txt`.
- Si es largo, escríbelo en partes consecutivas: `<trad>/salida/<lote>.p1.txt`, `.p2.txt`… Cada parte empieza en una línea `@@@`. El validador las une.
- Después ejecuta `python -I pipeline/validar_trad.py <eleccion> <lote>` y corrige **todos** los errores hasta que salga `0 errores`.
- Mira también los avisos. Una longitud distinta puede estar bien, pero compruébalo.

## Reglas de traducción: el significado no se toca

1. **Traduce todo y solo lo que dice el original.**
   - No resumas, no omitas frases ni incisos, no añadas explicaciones.
   - No «mejores» el texto ni corrijas sus errores. Si el original es ambiguo, la traducción también tiene que serlo.
2. **Mantén la fuerza de cada afirmación.**
   - El mismo tiempo y modo verbal: «impulsaremos» → «impulsarem», no «impulsaríamos» ni «proponemos impulsar».
   - La misma negación y la misma modalidad: «podrá», «deberá», «garantizaremos», «estudiaremos».
   - Los mismos cuantificadores: «todos», «algunos», «al menos», «hasta», «más de».
   - Los mismos sujetos, en la misma persona: el partido habla en primera del plural.
3. **Las cifras, tal como están escritas.**
   - Si el original pone «2,5 %», «1.000 millones», «LO 1/2026» o «artículo 47», la traducción lleva las mismas cifras, con el formato del idioma de destino.
   - Si el original escribe un número en letras («dos años»), va en letras. No conviertas letras en cifras ni cifras en letras.
   - Los porcentajes en euskera se escriben con el signo delante: «%25». Las cifras siguen siendo las mismas.
4. **Nombres propios.**
   - Los nombres de partidos, coaliciones y personas no se traducen.
   - Tampoco se traducen las marcas ni los nombres oficiales de entidades que no tienen traducción establecida (SAREB, Casa 47, SEPES, Rodalies, FGC, Osakidetza…).
   - Las instituciones del Estado y las de la UE se traducen con su nombre habitual en el idioma de destino. Mira el glosario (`pipeline/trad/glosario.md`).
   - Planes, fondos, programas y ayudas con nombre propio: si el nombre es una marca o un lema (Sonríe, Nuevo Rumbo, «A Tu Lado», Veo, España Crece, NEURONA, Financia Europa, TU CASA, Verano Joven, ATRAE), la marca se deja como está y solo se traduce la palabra genérica que la precede: «Pla Sonríe», «Fons España Crece», «Xarxa NEURONA», «Bo IA». Si el nombre está hecho solo de palabras comunes que describen lo que es (Cuenta de Futuro, Mujer 45+, País de los 30 minutos, Becas Luisa de Medrano), se traduce entero: «Compte de Futur», «Dona 45+». Los nombres acuñados con palabras yuxtapuestas sin preposición, al estilo de una marca (Verano Joven, Hucha Hogar Joven), cuentan como marca y se dejan.
   - Las siglas no se desarrollan (UIMP sigue siendo UIMP) ni se crean.
   - Títulos de obras publicadas (informes, libros, campañas) entre comillas: se dejan como están («Viaje al interior de las macrogranjas»). Proyectos y asociaciones con nombre propio sin traducción establecida, también («Ecologistas en Acción»). Si tienen traducción establecida en el idioma de destino, se usa («Projecte Gran Simi» en ca/va).
   - Las leyes: se traduce la parte descriptiva y se mantienen el número y la fecha («Ley 12/2023, de 24 de mayo, por el derecho a la vivienda»).
5. **Lo que ya está en otro idioma se queda como está:** una frase en inglés, en latín o, en un programa en castellano, un lema en catalán o en euskera.
6. **El estilo del original.**
   - Si usa lenguaje inclusivo («vecinas y vecinos», «todas y todos»), mantenlo con el recurso equivalente, y no lo añadas donde no está.
   - Las MAYÚSCULAS, la negrita, la cursiva y las comillas se mantienen.
   - El registro es el de un programa político: formal, claro y natural en el idioma de destino. Que no se note que es una traducción, sin que eso cambie el contenido.
7. **La forma del Markdown, línea a línea.**
   - El texto traducido tiene el mismo número de líneas que el original, con las líneas en blanco en el mismo sitio.
   - Cada línea empieza igual: la misma sangría, la misma marca de lista («- », «* », «12. », «**89 »).
   - Lleva el mismo número de `**` (las negritas se mantienen y cubren lo mismo).
   - No unas ni partas líneas aunque una frase siga en la línea siguiente.
8. **Las citas (`@q`).**
   - Cada cita traducida tiene que ser **copia exacta** del trozo correspondiente de tu traducción del `@t`: el validador lo comprueba.
   - Primero traduce el texto y después copia de él el trozo que corresponde a la cita.
9. **Los titulares (`@h`)** son resúmenes nuestros en castellano. Tradúcelos con naturalidad, igual de cortos y sin añadir ni quitar ideas.
10. **Si dudas de cómo traducir un término**, elige la versión más literal que suene natural. No elijas la más bonita.
11. **Errores del original.**
    - Los datos, nombres, cifras, siglas y referencias legales se copian tal cual, aunque parezcan erróneos («Ley 26/1996», «Sociedad Tenedoras»).
    - Si el original tiene un error puramente gramatical (una concordancia, una palabra repetida, un verbo sin conjugar) y el sentido está claro, tradúcelo en forma correcta, con ese mismo sentido.
    - Si el sentido no está claro, tradúcelo lo más literal posible y no lo interpretes.

Al acabar, apunta en `<trad>/notas/<lote>.txt` las decisiones que conviene revisar: términos dudosos, errores del original que hayas corregido (regla 11) y pasajes oscuros que hayas dejado literales, cada uno con su id. Quien revise el lote lo leerá.

Si necesitas ficheros de trabajo (por ejemplo, una vista intercalada para comparar), créalos en la carpeta temporal que te indique quien te encarga el trabajo, nunca en el repositorio: hay otros traductores y revisores trabajando a la vez.

## Variedades

- **ca (catalán):** catalán estándar (IEC), el registro de la administración y la prensa en Cataluña.
- **va (valenciano):** valenciano normativo de la Acadèmia Valenciana de la Llengua, el de la Generalitat Valenciana y À Punt.
  - Demostrativos «este, esta, estos, estes, eixe, eixa».
  - Incoativos en -ix: «garantix, oferix, servixen».
  - Subjuntivo en -e: «que garantisca, que puga, que siga, que tinga».
  - Primera persona del presente en -e: «propose». Pero «proposem, impulsarem», como en catalán.
  - Vocabulario: «hui, eixir, huit, xiquet, servici, vore» solo si encaja en registro formal; «veure» y «servei» también son correctos. Sé coherente en todo el lote.
  - No lo escribas en catalán central: nada de «aquest», «sigui», «puguin», «garanteixin», «nens».
- **gl (gallego):** gallego normativo de la RAG (norma de 2003), el de la Xunta y la CRTVG. No uses la norma reintegracionista.
  - Formas «-ble» («posible», «sustentable»).
  - Contracciones normativas: «co, coa, polo, pola, nun, nunha».
  - Colocación correcta del pronombre átono: «comprometémonos», «que nos comprometemos».
- **eu (euskera):** euskera batua según las normas de Euskaltzaindia, el registro de las instituciones vascas y de EITB.
  - Frases naturales en euskera: reordena dentro de la frase lo que haga falta, pero sin cambiar el contenido.
  - Respeta la regla de las líneas: lo que está en una línea sigue en esa línea.
- **es (castellano):** castellano estándar de España.

## Glosario

Los términos que tienen que salir siempre igual, las siglas, la coherencia de nombres y topónimos y las decisiones de traducción ya fijadas están en `pipeline/trad/glosario.md`. Léelo entero: se amplía a menudo, y vale para todas las elecciones.

## Revisión (para quien revisa una traducción)

Se revisa **cada extracto**, no una muestra. Compara frase a frase el original (`<trad>/lotes/<lote>.txt`) con la traducción (`<trad>/salida/<lote>.txt`) y busca:

- frases, incisos o elementos de una lista que falten o sobren;
- cambios de significado: una negación perdida, «podrá» por «deberá», futuro por condicional, «hasta» por «al menos», sujetos cambiados, un término técnico mal traducido (por ejemplo, confundir «desgravación» con «exención»);
- falsos amigos y calcos que en el idioma de destino dicen otra cosa;
- trozos sin traducir, o en otra variedad (catalán central en un lote de valenciano, castellanismos en gallego…);
- incoherencias con el glosario;
- citas (`@q`) que ya no corresponden al trozo del original.

No reescribas lo que está bien solo por estilo. Corrige únicamente errores de significado, de idioma o de variedad, y frases que no se entiendan.

Para entregar la revisión:
1. Escribe `<trad>/revision/<lote>.txt` con **solo los extractos que corriges**, completos y con todos sus campos, en el mismo formato. Antes de cada `@@@` corregido, pon una línea `# <id>: <qué estaba mal, en pocas palabras>`.
2. Si no hay nada que corregir, el fichero contiene solo la línea `# sin cambios`.
3. Después comprueba la revisión en seco con `python -I pipeline/revdiff.py <eleccion> <lote> --check`: valida el lote como quedaría con tus correcciones, sin aplicarlas, y tiene que acabar en `0 errores`. Sin `--check`, `revdiff.py` enseña el diff de tus correcciones.
4. Quien encarga la revisión lee ese diff y la aplica con `python -I pipeline/aplicar_revision.py <eleccion> <lote>`, que sustituye los extractos corregidos y vuelve a validar el lote. El revisor no la aplica.
