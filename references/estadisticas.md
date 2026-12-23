# Estadísticas de los ataques

No se nombra ningún proyecto. Lo que no se midió dice «sin medir»: nunca se estima.

## Ataques medidos

| Fecha | Nivel | Qué era | Tamaño | Modelo | Tiempo | Casos | Fallas | Gasto |
|---|---|---|---|---|---|---|---|---|
| 23-12-2026 | controlado | App de escritorio en Python | 152 archivos, 12.934 líneas de código | Claude Opus 5.6 | 13 min | 10.182 | 17 (4 críticas, 3 altas, 6 medias, 4 bajas) | 4 puntos |

- **Tiempo:** desde que se fija el tope hasta que se anota el consumo. No incluye arreglar.
- **Casos:** ataques automáticos. No cuenta las pruebas que el proyecto ya traía.
- **Gasto:** puntos del límite de 5 horas del plan Pro. En otro plan, el mismo ataque marca otro número.

### En qué se fue el tiempo

| Leer, trazar el mapa y escribir los ataques | Atacar, repetir y probar en pantalla | Informe y sellos |
|---|---|---|
| 4 min | 6 min | 3 min |

## Antes y después de arreglar

El mismo ataque, repetido sobre el código arreglado. Cuenta casos con falla, no causas: una sola causa puede romper cientos de casos.

| Fecha | Qué era | Fallas arregladas | Casos con falla antes | Después | Tiempo en arreglar |
|---|---|---|---|---|---|
| 23-12-2026 | App de escritorio en Python | 17 de 17 | 714 de 8.860 | 2 de 9.273 | 12 min las 10 medias y bajas, con pruebas y ataque repetido; las 7 graves, sin medir |
| 23-12-2026 | Otra app de escritorio en Python | todas las causas halladas | 642 de 3.045 | 0 de 3.045 | sin medir |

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

Las 24 fallas de los dos ataques, cada una en un solo [patrón](patrones.md).

| Patrón | Fallas |
|---|---|
| 4. Lo malo reemplaza a lo bueno | 4 |
| 3. Se guarda con un solo evento | 3 |
| 6. Error técnico a la vista | 3 |
| 2. Cambios a medias | 2 |
| 5. Válido por fuera, malo por dentro | 2 |
| 12. Lo que no se pudo leer se toma por vacío | 2 |
| 1, 9, 10, 11, 13, 14, 15 y 16 | 1 cada uno |

Los patrones 7 y 8, y del 17 al 22, vienen de correcciones hechas fuera de estos ataques.

### Las pruebas que quedaron

| | Antes del ataque | Después |
|---|---|---|
| Pruebas propias de la app | 552 | 601 |

Las 552 pasaban antes del ataque, con las 17 fallas adentro. De las 23 pruebas escritas para las 10 medias y bajas, 22 fallan con el código anterior: esa es la señal de que sirven.
