# Historia de los simios

Cada versión nació de algo que salió mal. Lo más nuevo va arriba.

## 9.0 · 24-12-2026 · Saber qué tan completo fue el examen
- **Problema:** el informe decía qué se rompió, pero no qué áreas nadie había mirado. Al comparar los 22 patrones con las 9 áreas de ISO/IEC 25010, tres estaban vacías y en seguridad había uno solo. Y nadie revisaba al que escribe el informe.
- **Evaluación:** cada patrón responde por un área y `evaluar.py` calcula el resultado. Lo que no se miró dice «no evaluado».
- **Juez:** otro agente repite las fallas graves y una muestra de lo que resistió. Puede devolver el informe.
- **Diez patrones nuevos,** ya son 32. Dos salieron de un ataque real; ocho, de la comparación con las normas.
- **Herramientas:** `rastros.py` busca claves sin mostrarlas, `mutar.py` mide si las pruebas notarían un error y `accesible.js` revisa cada pantalla.
- **Probado** en la copia de una app real: el Juez coincidió en 8 de 10 puntos y devolvió el informe. Halló una gravedad exagerada, un «resistió» que no resistía y casos inflados por los propios simios. De ahí salió el mínimo de 10 casos.
- Guía de patrones, informes reales y cinco animaciones nuevas.

## 8.0 · 23-12-2026 · Cada falla en su lugar
- **Problema:** una misma falla cabía en varios patrones, dos simios podían atacar lo mismo y nada avisaba si una lección nueva repetía otra. Y lo corregido fuera de un ataque no enseñaba nada.
- **Cambio:** siete patrones nuevos, sacados de fallas reales: ya son 22. Cada uno tiene una pregunta, un dueño y una frontera, y `memoria.py` avisa si algo se repite o queda sin dueño.
- **Menos que mirar:** el informe parte con una tabla por causa, de a lo más cinco decisiones.
- **Aportes:** cualquiera puede [mandar una lección](CONTRIBUTING.md). Se lee como dato y la aprueba una persona. Lo que anota cada equipo ya no se publica.
- Animaciones en vez de diagramas.

## 7.0 · 23-12-2026 · Saber si el arreglo sirvió
- **Problema:** el ataque decía qué estaba roto, pero nadie medía si arreglarlo había funcionado. Dos arreglos quedaron cortos porque se pusieron en un camino y no en sus hermanos.
- **Cambio:** `presupuesto.py arreglado` anota el antes y el después del mismo ataque. Al arreglar se listan todos los caminos de la causa, y cada prueba nueva debe fallar con el código anterior.
- **Dos patrones nuevos:** «lo secundario bota lo principal» y «lo dañado desaparece sin aviso». Y una lista de fallas que no valen, para no dar falsas alarmas.
- **Resultado:** las 17 fallas arregladas. El mismo ataque pasó de 714 casos con falla a 2, y ninguno de los 2 afecta a la persona.

## 6.0 · 23-12-2026 · Cuánto tardan y con qué modelo
- **Problema:** no se sabía cuánto demora un ataque ni con qué modelo se hizo. Y la jaula dejó fuera una parte del programa porque su carpeta se llamaba «datos».
- **Cambio:** cada ataque anota tiempo, modelo, casos y fallas, y el aviso muestra lo que tardó el anterior. Nacen las [estadísticas](references/estadisticas.md). La jaula reconoce una carpeta de código aunque tenga nombre de datos.
- **Dos patrones nuevos:** «lo que no se pudo leer se toma por vacío» y «un error entra como si fueran datos».
- **Resultado:** primer ataque `controlado` medido: 13 minutos con Claude Opus 5.6, 10.182 casos y 17 fallas en una app que pasaba sus 552 pruebas.

## 5.0 · 23-12-2026 · Saber cuánto gastan
- **Problema:** un ataque podía consumir el plan de la persona sin avisarle.
- **Cambio:** aviso antes de partir, tope en porcentaje para cualquier nivel y simio `controlado`, que ataca por partes, lo más dañino primero, y sigue otro día donde quedó.
- Cada ataque anota lo que costó, para estimar mejor el siguiente.

## 4.0 · 23-12-2026 · Saber cuándo parar
- **Problema:** nada les decía que algo ya estaba bueno, así que cada ataque partía de cero. Y las lecciones repetían lo que ya estaba en las reglas.
- **Cambio:** sellos que vencen solo si algo cambia, regla para terminar el ataque y memoria en la que cada error se convierte en algo que lo impide.
- La autoprueba también vigila la memoria. Portada, icono e historia.

## 3.0 · 23-12-2026 · Todo en una pasada
- **Problema:** el primer ataque real dio por buenas tres partes que sí fallaban. Miró la respuesta interna y no la pantalla, con pocos casos elegidos a mano.
- **Cambio:** matriz de entradas contra patrones, `deformar.py` para generar todas las variantes y barrido de la misma causa. La jaula respeta lo que git ignora y deja fuera los datos.
- **Resultado:** 3.045 casos sobre el mismo sistema, con 642 fallos. Después de arreglar las causas, ninguno.

## 2.0 · 23-12-2026 · Primer sistema real
- Encontraron 7 fallas que las 51 pruebas propias de ese sistema no veían. La peor: no se podía restaurar un respaldo si la base estaba dañada.
- **Aprendido:** todo ataque lleva un caso de control. Una prueba mal armada casi se informa como falla.

## 1.0 · 23-12-2026 · Los simios se atacan a sí mismos
- Nace la tropa, con jaula, venenos y martillo.
- Antes de usarla se atacó a sí misma: fallaban 23 de 29 casos. La jaula dejaba pasar claves y una herramienta podía sobrescribir archivos. Quedó en 30 de 30.
- Nacen la memoria de errores y la autoprueba.
