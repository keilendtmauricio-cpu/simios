# Qué se evalúa y contra qué

Los simios encuentran fallas; la evaluación dice **qué tan completo fue el examen**. Usa las 9 áreas de calidad de ISO/IEC 25010:2023, para que ninguna quede sin mirar sin que se note.

| Área | Nombre en la norma | Qué se pregunta | Patrones |
|---|---|---|---|
| Hace lo que debe | Functional suitability | ¿Los resultados son correctos y completos? | 13, 16, 20, 21, 23, 24, 25 |
| Fiable | Reliability | ¿Conserva los datos y se recupera cuando algo falla? | 1, 2, 3, 4, 5, 9, 10, 11, 12, 14 |
| Seguro | Security | ¿Solo ve y cambia cada cosa quien debe? | 18, 26, 27 |
| Fácil de usar | Interaction capability | ¿Se entiende, evita errores y sirve para todos? | 6, 7, 15, 17, 29 |
| Rápido | Performance efficiency | ¿Responde a tiempo, también con muchos datos y muchas horas? | 19, 28 |
| Convive | Compatibility | ¿Funciona junto a otros programas y versiones? | 30 |
| Se adapta | Flexibility | ¿Funciona en otro equipo, instalado de cero? | 22 |
| Fácil de mantener | Maintainability | ¿Se notaría un error nuevo? | 31 |
| Cuida a la persona | Safety | ¿Avisa y deja volver atrás antes de algo grave? | 32 |

El patrón 8 es un repaso de todos los demás y no pertenece a un área.

## Resultado de cada área
Lo calcula `scripts/evaluar.py`; nadie lo escribe a mano.

| Resultado | Cuándo |
|---|---|
| **No cumple** | Tiene una falla crítica o alta abierta |
| **Con reparos** | Solo fallas medias o bajas |
| **Cumple** | Sin fallas abiertas, y **todos** sus patrones se atacaron o tienen motivo para no aplicar |
| **Parcial** | Sin fallas, pero quedó algún patrón sin mirar, o con menos de 10 casos |
| **No evaluado** | Nadie la miró |
| **No aplica** | Ninguno de sus patrones tiene sentido en este sistema, con su motivo |

No hay nota de 0 a 100: un promedio esconde lo que nadie miró, y ocho áreas buenas no compensan perder datos.

## Veredicto
- Una falla crítica abierta: **no se puede entregar**.
- Una alta: **no conviene entregar**.
- Solo medias o bajas: se puede entregar **con reparos**.
- Ninguna, pero con áreas sin mirar: se puede entregar **en lo evaluado**, y se nombran.
- Sin la revisión del Juez, todo veredicto es **provisional**. Si el Juez devolvió el informe, no hay veredicto.

## Las normas, y para qué se usa cada una

| Norma | Quién la publica | Para qué se usa aquí |
|---|---|---|
| ISO/IEC 25010:2023 | ISO e IEC | Las 9 áreas |
| ISO/IEC 25040:2024 | ISO e IEC | El orden: definir, diseñar, planificar, ejecutar y concluir |
| OWASP ASVS 5.0 | OWASP | Qué mirar en seguridad (patrones 18, 26 y 27) |
| WCAG 2.2, nivel AA | W3C | Qué mirar en accesibilidad (patrón 29) y en acciones graves (32) |

**Es una guía, no una certificación.** Se dice «evaluado según», nunca «certificado» ni «cumple la norma»: los simios cubren una parte de cada una. OWASP no certifica programas y un certificado ISO lo da una empresa evaluadora.
