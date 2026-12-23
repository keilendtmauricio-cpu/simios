# Memoria de los simios

Un error se comete una vez. Cada uno pasa por tres estados y termina **convertido en algo que lo impide**, no en una nota más:

1. **Vivo:** ocurrió y todavía depende de que alguien lo recuerde. Está en la primera lista.
2. **Convertido:** ya es un patrón, una regla, un script o una prueba. Pasa a la tabla y sale de la primera lista.
3. **Vigilado:** si es de un script, `autoprueba.py` lo comprueba en cada cambio.

Antes de anotar, busca la causa en las dos listas:
- Está en «Vivas»: no la repitas. Volvió a pasar, así que conviértela ahora.
- Está en la tabla: lo que la impedía no funcionó. Refuerza eso mismo; no agregues otra regla al lado.
- No está: anótala como viva, en general y sin datos de ningún proyecto.

## Vivas
Máximo 10. Formato: `- AAAA-MM-DD. Qué pasó. Causa. En qué se puede convertir.`

## Ya aprendido

| Error | Qué lo impide ahora | Dónde |
|---|---|---|
| Cortar un cuelgue dejaba procesos hijos vivos | Se mata el árbol completo y se mide el tiempo real | `scripts/autoprueba.py` |
| Una herramienta sobrescribió archivos ajenos | Solo escriben en carpetas nuevas o vacías | `scripts/autoprueba.py` |
| El filtro de secretos dejaba pasar nombres no previstos | Lista ampliada, y queda fuera lo que git ignora | `scripts/jaula.py` |
| La jaula copió datos y rutas reales del equipo | Deja fuera carpetas de datos, respaldos y registros | `scripts/jaula.py` |
| Un proyecto de juguete donde todo salía bien no mostró nada | Matriz de entradas contra patrones, con casos hostiles | `SKILL.md` |
| Se declaró una falla que era del propio ataque | Caso de control obligatorio | `SKILL.md` |
| Se dio por bueno lo que rompía la pantalla | «Un ok que no vale» y caso base completo | `references/patrones.md` |
| Pocos casos elegidos a mano mostraron solo una parte | Se generan todas las variantes | `scripts/deformar.py` |
| Cientos de fallas eran pocas causas | Barrido por causa, y repetir la matriz completa tras arreglar | `SKILL.md` |
| El ataque completo tardaba demasiado | Grupos en paralelo | `SKILL.md` |
| Se volvía a atacar lo que ya había resistido | Sellos que vencen solo si algo cambia | `scripts/sellos.py` |
| Guardar fallaba si otro programa tomaba el archivo un instante | Se espera hasta un segundo antes de rendirse | `scripts/comun.py` |
| La jaula dejó fuera una parte del programa porque su carpeta se llamaba «datos» | Si git sigue código en ella, entra; los datos siguen fuera | `scripts/autoprueba.py` |
| Un arreglo se puso en un camino y faltó en sus hermanos | Se listan todos los caminos de la causa antes de arreglar | `SKILL.md` |
| Se marcó como falla una regla que el sistema no tenía | «Una falla que no vale»: lo esperado sale del sistema | `references/patrones.md` |
| Una prueba de pantalla falló solo porque el equipo estaba ocupado | Se espera a que algo ocurra, y al agotarse dice dónde quedó | `references/tropa.md` |
| Un caso nuevo de la autoprueba pasaba siempre y no comprobaba nada | Toda prueba nueva debe fallar antes del arreglo | `SKILL.md` |
| No quedaba registro de si los arreglos habían servido | Se anota el antes y el después del mismo ataque | `scripts/presupuesto.py` |
