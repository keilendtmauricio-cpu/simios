# Estadísticas de los ataques

Solo ataques medidos de principio a fin. No se nombra ningún proyecto. Lo que no se midió no se estima.

| Fecha | Nivel | Qué era | Tamaño | Modelo | Tiempo | Casos | Fallas | Gasto |
|---|---|---|---|---|---|---|---|---|
| 23-12-2026 | controlado | App de escritorio en Python | 152 archivos, 12.934 líneas de código | Claude Opus 5.6 | 13 min | 10.182 | 17 (4 críticas, 3 altas, 6 medias, 4 bajas) | 4 puntos |

- **Tiempo:** desde que se fija el tope hasta que se anota el consumo. No incluye arreglar lo encontrado.
- **Casos:** ataques automáticos. No cuenta las pruebas que el proyecto ya traía.
- **Gasto:** puntos del límite de 5 horas del plan Pro. En otro plan, el mismo ataque marca otro número.

## En qué se fue el tiempo

| Ataque | Leer, trazar el mapa y escribir los ataques | Atacar, repetir y probar en pantalla | Informe y sellos |
|---|---|---|---|
| 23-12-2026, controlado | 4 min | 6 min | 3 min |

Los 10.182 casos corrieron en scripts, sin subagentes. Las 552 pruebas propias de esa app pasaban todas antes del ataque.
