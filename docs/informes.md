# Informes de ataques reales

Cuatro ataques que ocurrieron de verdad, del 23 al 24 de diciembre de 2026. No se nombran los programas ni sus archivos. Lo que no se midió dice «sin medir».

| # | Qué se atacó | Nivel | Casos | Fallas | Hoy |
|---|---|---|---|---|---|
| [1](#1-una-app-que-lee-documentos-y-arma-un-panel) | App que lee documentos y arma un panel | gorila | 13.246, y 1.536 con los patrones nuevos | 23 | En arreglo |
| [2](#2-una-app-que-redacta-documentos) | App que redacta documentos | controlado | 10.182 | 17 | Las 17 arregladas |
| [3](#3-una-app-que-respalda-y-restaura) | App que respalda y restaura | chimpancé | 3.045 en la segunda vuelta | 7, y más en la segunda vuelta | Arregladas |
| [4](#4-los-simios-contra-los-simios) | Los propios simios | — | 29 | 23 casos | Arregladas |

---

## 1. Una app que lee documentos y arma un panel

App de escritorio en Python con pantalla web: 11.661 líneas en 64 archivos. Sus 405 pruebas pasaban antes del ataque.
Nivel gorila, 12 minutos, 5 puntos de un tope de 30, con Claude Opus 5.6. Al día siguiente, la misma copia se atacó con los patrones nuevos y pasó por el Juez.

### Evaluación
**No se puede entregar: hay fallas críticas.** Juez: aprobado tras corregir.

| Área | Resultado | Fallas abiertas | Patrones mirados |
|---|---|---|---|
| Hace lo que debe | No cumple | 2 críticas, 2 medias, 2 bajas | 6 de 7 (falta 13) |
| Fiable | No cumple | 3 altas, 5 medias, 2 bajas | 7 de 10 (falta 4, 12, 14) |
| Seguro | Parcial | — | 2 de 3 (falta 27) |
| Fácil de usar | No cumple | 1 alta, 2 medias, 2 bajas | 5 de 5 |
| Rápido | Con reparos | 1 media | 2 de 2 |
| Convive | Cumple | — | 1 de 1 |
| Se adapta | No evaluado | — | 0 de 1 (falta 22) |
| Fácil de mantener | Con reparos | 1 media | 1 de 1 |
| Cuida a la persona | Cumple | — | 1 de 1 |

Los números entre paréntesis son [patrones](patrones.md) que nadie miró. Los datos están en [`ejemplo-evaluacion.json`](ejemplo-evaluacion.json).

### Para decidir
| Causa | Qué se pierde | Fallas | Recomendación |
|---|---|---|---|
| Se acepta cualquier año en la fecha | Alertas falsas, o el panel vacío | 2 | Arreglar ahora |
| Lo guardado no siempre queda bien amarrado | Correcciones en otro documento, a medias o que no se deshacen | 5 | Arreglar ahora |
| Cerrar la ventana no pregunta | Lo escrito sin guardar | 1 | Arreglar ahora |
| Un archivo propio dañado deja sin programa | No abre, o no dice qué hacer | 6 | Arreglar ahora |
| Detalles de uso | Panel del día anterior, imágenes sin hora, dobles clics, demora con muchos registros | 8 | Puede esperar |
| Las pruebas no miran algunos resultados | Un error futuro que nadie notaría | 1 | Puede esperar |

### Las fallas graves
| Gravedad | Patrón | Qué pasaba |
|---|---|---|
| Crítica | 23 | **Un año mal escrito inventa alertas.** Un solo documento fechado en 2016 en vez de 2026 hace que el panel pase de 0 a 3 alertas, si hay menos de 7 meses de historia. Nada avisa |
| Crítica | 24 | **Al intercambiar los nombres de dos archivos, la corrección pasa al otro,** si ambos cambian entre una lectura y la siguiente. Falló en 38 de 62 intentos |
| Alta | 10 | Escribir «26» como año guarda el año 26 y deja el panel vacío, también al volver a abrir |
| Alta | 2 | Si el disco falla a mitad de un cambio en grupo, queda guardada una parte |
| Alta | 3 | Cerrar la ventana pierde lo escrito sin preguntar |
| Alta | 6 | Con la base dañada, el programa no abre ni explica nada |

Además, 11 medias y 6 bajas: con doble clic en «Guardar», «Deshacer» no deshace; avisos que aconsejan mal, un corte al exportar que destruye el archivo anterior, el panel que después de medianoche sigue en el día de ayer, y otras.

### Lo que resistió
- **5.821 totales, filtros y gráficos** contra una cuenta hecha aparte.
- **3.620 acciones al azar** desde cuatro lugares a la vez.
- **1.000 vueltas de uso normal:** ni la memoria, ni el disco, ni el tiempo crecieron.
- **28 acciones que quitan algo:** todas se pueden deshacer.
- **La base ocupada por otro programa** mientras se guarda: espera y guarda, 18 de 18.
- **Fórmulas, HTML, SQL y rutas** dentro de un documento: se muestran como texto y no se ejecutan.
- **Dos programas abiertos a la vez,** y una base guardada por una versión más nueva.
- **Accesibilidad:** en 5 pantallas, ningún botón sin nombre, sin teclado ni con poco contraste.

### Alarmas que resultaron falsas
Se cuentan porque también son parte del trabajo:
- «Archivar no se puede deshacer»: sí se puede. Lo único que cambiaba era un contador interno.
- «Una página exportada trae HTML ajeno»: está ahí, pero como texto. Se abrió y no se ejecutó.
- «El registro no guarda datos privados»: la primera vez el registro estaba vacío, así que la prueba no valía. Se repitió provocando un error de verdad, y ahí sí se comprobó.
- **«Las pruebas notan 97 de cada 100 errores»: era mentira.** Una prueba fallaba solo por correr varias a la vez. Con un control que corre varias a la vez, el número real es **77 de cada 100** (31 de 40). Entre los 9 que nadie notó, dos harían mostrar números equivocados.

### Lo que dijo el Juez
Era otro agente, que no participó en el ataque. Tardó 15 minutos. Repitió 10 puntos, coincidió en 8 y **devolvió el informe**:

| Qué objetó | Qué se hizo |
|---|---|
| «Deshacer no deshace» no era una falla alta: no se pierde nada y hay otro botón que sí funciona | Bajó a media |
| «Resiste 2.300 registros» era cierto solo porque todos eran del tipo fácil. Con uno de cada diez por revisar, guardar una corrección tarda más de 9 segundos | Se agregó como falla |
| **Casos inflados:** en la prueba de datos privados, 13 de los 14 «casos» estaban anotados como buenos sin comparar nada | Se rehízo con comparaciones reales. Resistió, pero ahora se sabe |
| «Resistió» con 1 y con 5 casos | Se atacó de nuevo, con 18 y 28 |
| A las dos críticas les faltaba decir cuándo ocurren | Se agregaron las condiciones |

De ahí salieron reglas nuevas: menos de 10 casos no alcanza para «cumple», y el Juez lee cada script antes de correrlo.

### Lo que no se miró
El programa construido y su instalador, el servidor interno de la ventana, y qué pasa tras muchas horas abierto. Por eso hay áreas en «No evaluado» o «Parcial».

---

## 2. Una app que redacta documentos

App de escritorio en Python: 12.934 líneas en 152 archivos. Sus 552 pruebas pasaban, con las 17 fallas adentro.
Nivel controlado, 13 minutos, 4 puntos de un tope de 10, con Claude Opus 5.6.

| | Antes | Después |
|---|---|---|
| Casos con falla, mismo ataque | 714 de 8.860 | 2 de 9.273 |
| Pruebas propias | 552 | 601 |

### Las fallas graves
| Gravedad | Patrón | Qué pasaba |
|---|---|---|
| Crítica | 13 | **Guardar podía borrar el trabajo.** Si el archivo estaba ocupado un instante, la pantalla quedaba en blanco y decía «guardado». El siguiente guardado escribía el vacío encima |
| Crítica | 12 | **Las notas se perdían.** Una lista que no se pudo leer se tomaba por vacía, y al agregar algo se borraba el resto |
| Crítica | 12 | **Una lista de protección que no se pudo leer se ignoraba sin avisar,** y el programa seguía como si no existiera |
| Crítica | 4 | **La copia guardada se empobrecía.** Si el original se reemplazaba por uno con menos contenido, la copia también |
| Alta | 10 | Un solo archivo malo dejaba el programa en «Cargando…» para siempre |
| Alta | 2 | Un corte mientras copiaba una plantilla impedía crear más documentos |
| Alta | 16 | Un carácter invisible pegado desde Word impedía crear el documento |

### Lo que resistió
Doble y triple clic en crear y guardar, 390 imágenes dañadas, 40 documentos comparados con lo escrito, y 2.000 registros.

### Lo que enseñó
Dos arreglos quedaron cortos: se pusieron en un camino y faltó en sus hermanos. Se vio solo porque se repitió el ataque **completo**, no el caso arreglado. Una prueba de pantalla se quedó sin terminar una vez y no volvió a pasar en 20 intentos: sigue **sin explicar**.

---

## 3. Una app que respalda y restaura

App de escritorio en Python. Nivel chimpancé. Tiempo, modelo y gasto: sin medir, porque todavía no se anotaban.

| Gravedad | Patrón | Qué pasaba |
|---|---|---|
| Crítica | 1 | **No se podía restaurar con la base dañada,** que es justo cuando hace falta: antes de recuperar intentaba respaldar lo dañado |
| Alta | 2 | Si un archivo estaba abierto, la restauración quedaba a medias |
| Alta | 3 | Una nota se perdía al cerrar sin salir del cuadro |
| Media | 4 | Copiar por segunda vez el mismo día reemplazaba la copia buena |
| Media | 5 | Un archivo con contenido inesperado dejaba la pantalla sin cargar |

Además, 2 bajas.

### Lo que enseñó
**La primera vuelta se equivocó.** Dio por buenas tres partes que sí fallaban: miró la respuesta interna y no la pantalla, con pocos casos elegidos a mano. De ahí nacieron la matriz de cruces y el generador de variantes. En la segunda vuelta, con 3.045 casos, aparecieron 642 con falla. Después de arreglar las causas, ninguno.

---

## 4. Los simios contra los simios

Antes de usarlos en otra cosa se atacaron a sí mismos, y la primera versión **no estaba para entregar**: fallaron 23 de 29 casos.

| Gravedad | Qué pasaba |
|---|---|
| Crítica | La jaula copiaba 14 tipos de archivo con claves o datos |
| Crítica | El generador de venenos sobrescribía archivos con el mismo nombre |
| Alta | Un cuelgue con procesos hijos no se cortaba: 12 segundos con un límite de 2 |
| Alta | Un comando que pedía teclado quedaba esperando |
| Media | Errores técnicos y un registro que crecía sin límite |

Desde entonces, cada cambio debe pasar su [autoprueba](../scripts/autoprueba.py), que hoy tiene 130 casos.
