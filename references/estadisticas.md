# Estadísticas de los ataques

Lo que se encontró en cada uno está en los [informes reales](../docs/informes.md).

No se nombra ningún proyecto. Lo que no se midió dice «sin medir»: nunca se estima.

## Ataques medidos

| Fecha | Nivel | Qué era | Tamaño | Modelo | Tiempo | Casos | Fallas | Gasto |
|---|---|---|---|---|---|---|---|---|
| 23-12-2026 | controlado | App de escritorio en Python | 152 archivos, 12.934 líneas de código | Claude Opus 5.6 | 13 min | 10.182 | 17 (4 críticas, 3 altas, 6 medias, 4 bajas) | 4 puntos |
| 23-12-2026 | gorila | App de escritorio que lee documentos | 64 archivos, 11.661 líneas de código | Claude Opus 5.6 | 12 min | 13.246 | 21 (2 críticas, 5 altas, 8 medias, 6 bajas) | 5 puntos |
| 24-12-2026 | patrones 11, 18, 26 y 28 a 32 | La misma copia | igual | Claude Opus 5.6 | sin medir | 1.536 | 1 media, y otra que halló el Juez | sin medir |
| 28-12-2026 | chimpancé | Un cambio en una app de escritorio en Python | 26 archivos, 793 líneas nuevas | Claude Opus 5.6 | 14 min, con los arreglos | 6.056 | 3 (1 alta, 1 media, 1 baja) | 3 puntos |

- **Tiempo:** desde que se fija el tope hasta que se anota el consumo. No incluye arreglar.
- **Casos:** ataques automáticos. No cuenta las pruebas que el proyecto ya traía.
- **Gasto:** puntos del límite de 5 horas del plan Pro. En otro plan, el mismo ataque marca otro número.

### En qué se fue el tiempo (primera app)

| Leer, trazar el mapa y escribir los ataques | Atacar, repetir y probar en pantalla | Informe y sellos |
|---|---|---|
| 4 min | 6 min | 3 min |

## Antes y después de arreglar

El mismo ataque, repetido sobre el código arreglado. Cuenta casos con falla, no causas: una sola causa puede romper cientos de casos.

| Fecha | Qué era | Fallas arregladas | Casos con falla antes | Después | Tiempo en arreglar |
|---|---|---|---|---|---|
| 23-12-2026 | App de escritorio en Python | 17 de 17 | 714 de 8.860 | 2 de 9.273 | 12 min las 10 medias y bajas, con pruebas y ataque repetido; las 7 graves, sin medir |
| 23-12-2026 | Otra app de escritorio en Python | todas las causas halladas | 642 de 3.045 | 0 de 3.045 | sin medir |
| 28-12-2026 | Un cambio en una app de escritorio en Python | 3 de 3, y el problema que motivó el cambio | 311 de 2.632 | 0 de 5.533 | sin medir |

Los 2 casos que quedan en la primera no afectan a la persona: uno pierde una cuenta secundaria, pero el resultado llega; el otro no se puede hacer desde la pantalla.

### Dónde estaban (primera app)

| Qué se atacó | Casos con falla antes | Después |
|---|---|---|
| Memoria de documentos dañada | 203 | 0 |
| Archivos de datos dañados por dentro | 179 | 0 |
| Textos raros en cada campo | 174 | 0 |
| Configuración, plantilla e imágenes dañadas | 134 | 0 |
| Archivos tomados, cortes y guardados a la vez | 24 | 2 |

Repetir el ataque completo, con hasta cinco grupos a la vez, tomó 74 segundos.

### Qué tipo de falla aparece más

Las 47 fallas de los tres primeros ataques, cada una en un solo [patrón](patrones.md).

| Patrón | Fallas |
|---|---|
| 6. Error técnico a la vista | 5 |
| 2. Cambios a medias | 4 |
| 3. Se guarda con un solo evento | 4 |
| 4. Lo malo reemplaza a lo bueno | 4 |
| 5. Válido por fuera, malo por dentro | 4 |
| 10. Una parte mala apaga todo | 4 |
| 1. La red de seguridad necesita que esté sano lo que viene a salvar | 2 |
| 9. Llamadas que llegan desordenadas | 2 |
| 12. Lo que no se pudo leer se toma por vacío | 2 |
| 16. Un texto normal que una pieza de abajo no acepta | 2 |
| 17. La misma acción se hace dos veces | 2 |
| 7, 8, 11, 13, 14, 15, 19, 20, 21, 23, 24 y 31 | 1 cada uno |

Los patrones 18, 22, 25, 26, 27, 28, 29, 30 y 32 todavía no aparecen en estos tres ataques: vienen de otras correcciones o de las normas.

### Las pruebas que quedaron (primera app)

| | Antes del ataque | Después |
|---|---|---|
| Pruebas propias de la app | 552 | 601 |

Las 552 pasaban antes del ataque, con las 17 fallas adentro. De las 23 pruebas escritas para las 10 medias y bajas, 22 fallan con el código anterior: esa es la señal de que sirven.

### ¿Las pruebas notarían un error nuevo?

`mutar.py` rompe el código de a un cambio y cuenta cuántos notan las pruebas del proyecto.

| App | Pruebas | Cambios probados | Notados |
|---|---|---|---|
| La que lee documentos | 404 de 405 | 40, de 1.355 posibles | 31 (77 %) |
| La que redacta documentos | — | — | sin medir: sus pruebas tardan más de 100 segundos y abren otros programas |

La primera medición dio 97 % y era falsa: una prueba fallaba solo por correr varias a la vez. Desde entonces el control corre igual que la medición.

## Lo que cambia el Juez

| Fecha | Qué revisó | Tiempo | Coincidió | Devolvió |
|---|---|---|---|---|
| 24-12-2026 | 7 fallas y 3 puntos que «resistieron» | 15 min | 8 de 10 | 1 gravedad exagerada y 1 «resistió» que no resistía |

Fuera de esos 10 puntos, encontró casos anotados como buenos sin comparar nada. Se rehicieron.
