# Memoria de los simios

Un error se comete una vez. Cada uno pasa por tres estados y termina **convertido en algo que lo impide**, no en una nota más:

1. **Vivo:** ocurrió y todavía depende de que alguien lo recuerde. Está en `vivas.md`.
2. **Convertido:** ya es un patrón, una regla, un script o una prueba. Pasa a la tabla y sale de `vivas.md`.
3. **Vigilado:** si es de un script, `autoprueba.py` lo comprueba en cada cambio.

`vivas.md` es de cada equipo: git la ignora, así nada se publica por accidente y actualizar no choca con lo anotado. Formato de cada línea, a lo más 10: `- AAAA-MM-DD. Qué pasó. Causa. En qué se puede convertir.`

Antes de anotar, corre `python scripts/memoria.py buscar "<qué pasó>"`. Muestra lo más parecido que ya se sabe. Busca por palabras y se le escapan las frases dichas de otra forma (con 14 de prueba, la correcta salió en 10), así que pasa también por «Cuál es» de `patrones.md`. Compara la causa:
- Está en `vivas.md`: no la repitas. Volvió a pasar, así que conviértela ahora.
- Está en la tabla: lo que la impedía no funcionó. Refuerza eso mismo; no agregues otra regla al lado.
- No está: anótala como viva, en general y sin datos de ningún proyecto.

## Ya aprendido

| Error | Qué lo impide ahora | Dónde |
|---|---|---|
| Cortar un cuelgue dejaba procesos hijos vivos | Se mata el árbol completo y se mide el tiempo real | `scripts/autoprueba.py` |
| Una herramienta sobrescribió archivos ajenos | Solo escriben en carpetas nuevas o vacías | `scripts/autoprueba.py` |
| La jaula copió claves, datos y rutas reales | Filtro ampliado; fuera quedan los datos, los registros y lo que git ignora | `scripts/jaula.py` |
| Se declaró una falla que era del propio ataque | Caso de control obligatorio | `SKILL.md` |
| Se dio por bueno lo que rompía la pantalla | «Un ok que no vale» y caso base completo | `references/patrones.md` |
| Unos pocos casos fáciles, elegidos a mano, no mostraron casi nada | Matriz de entradas contra patrones, y todas las variantes generadas | `scripts/deformar.py` |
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
| Los venenos no traían los invisibles que se pegan desde Word o un PDF | Textos invisibles en la lista | `scripts/venenos.py` |
| Una misma falla cabía en dos patrones y se atacaba dos veces | Una pregunta, un dueño y una frontera por patrón | `scripts/memoria.py` |
| Lo corregido fuera de un ataque no se convertía en aprendizaje | También se aprende de las correcciones que ya tiene el proyecto | `SKILL.md` |
| El informe no decía qué áreas nadie había mirado | Resultado por área calculado; sin cruces, «no evaluado» | `scripts/evaluar.py` |
| Nadie revisaba al que escribe el informe | Un Juez que no atacó repite lo grave y una muestra | `references/juez.md` |
| Las pruebas parecían notar todo, pero fallaban por estorbarse unas a otras | El control corre varias a la vez, igual que la medición | `scripts/mutar.py` |
| Deshacer parecía fallar, y solo cambiaba un contador interno | Al comparar, quedan fuera contadores y fechas internas | `references/tropa.md` |
| Se contaron casos anotados como buenos sin comparar nada | «Un ok que no vale», y el Juez lee cada script antes de correrlo | `references/juez.md` |
| Un volumen grande resistió porque todos sus datos eran iguales y fáciles | Se varía lo que cambia el trabajo, no solo la cantidad | `references/patrones.md` |
| Se buscó un dato privado en un registro que estaba vacío | Primero se provoca que el registro escriba algo | `references/tropa.md` |
