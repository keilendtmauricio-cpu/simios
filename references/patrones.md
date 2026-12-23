# Dónde se esconden las fallas

Fallas que ya aparecieron en sistemas reales, con la pista para verlas leyendo el código y el ataque que las muestra. Cruza cada entrada del mapa con esta lista **antes** de escribir ataques.

| # | Patrón | Pista al leer | Ataque |
|---|---|---|---|
| 1 | **La red de seguridad necesita que esté sano lo que viene a salvar** | Recuperar, restaurar o migrar lee, valida o respalda antes el estado actual | Daña el estado actual y luego recupera |
| 2 | **Cambios a medias** | Un bucle que escribe, mueve o borra varios archivos o filas | Haz fallar el elemento del medio (archivo abierto, sin permiso). Corta una copia hacia otro disco o la red. Debe quedar todo o nada, sin restos |
| 3 | **Se guarda con un solo evento** | Guardado solo al salir del cuadro, con un botón, cada cierto tiempo o al hacer una pausa | Escribe y cierra; escribe diez segundos sin parar y mira el disco; escribe y cambia de pantalla; escribe durante una recarga |
| 4 | **Lo malo reemplaza a lo bueno** | Nombres de respaldo o exportación por día, por segundo, fijos, o con un número que vuelve a empezar (cada año, cada cliente) | Copia bien, daña, copia de nuevo: ¿sigue estando la buena? Dos veces en el mismo segundo. El mismo número en otro periodo |
| 5 | **Válido por fuera, malo por dentro** | Se revisa que el JSON abra o su tipo de arriba, no lo de adentro | `deformar.py` sobre **cada** archivo que el sistema lee, propio o compartido |
| 6 | **Error técnico a la vista** | `except Exception` que muestra `str(e)`; librerías que lanzan sus propios errores | `deformar.py` sobre zip, imágenes, planillas y bases; busca mensajes en inglés o con rutas |
| 7 | **Un mensaje que manda a hacer lo que no sirve** | El mismo aviso para «ocupado» y para «dañado» | Provoca cada causa por separado y lee el consejo |
| 8 | **El arreglo cubre un camino y no sus hermanos** | La misma función con dos llamadores; la misma lectura en otra pantalla o programa | Por cada falla, busca la causa en todo el código y ataca cada lugar |
| 9 | **Llamadas que llegan desordenadas** | Interfaz que llama sin esperar; hilos | Manda 1, 3, 2: debe quedar el 3 |
| 10 | **Una parte mala apaga todo** | Una pantalla que arma muchos datos en una sola llamada | Rompe una sola fuente: el resto debe verse |
| 11 | **Un bloqueo de un instante se trata como falla** | Reemplaza o borra archivos sin reintentar (en Windows, el antivirus los toma un momento) | Abre el archivo, suéltalo a los 0,3 s y guarda mientras tanto; reescribe cientos de veces seguidas |
| 12 | **Lo que no se pudo leer se toma por vacío** | Una lectura que ante cualquier error devuelve lista vacía o nada, y otra función que después guarda todo de nuevo | Toma o daña el archivo al abrir, agrega algo y guarda: ¿sigue lo anterior? Si es una lista de protección (nombres, permisos), ¿se siguió como si no existiera? |
| 13 | **Un error entra como si fueran datos** | La pantalla usa una respuesta sin mirar si trae un error, sobre todo al volver a leer lo recién guardado | Haz fallar solo esa segunda lectura: ¿qué queda en pantalla? Guarda otra vez y mira el disco |
| 14 | **Lo secundario bota lo principal** | Un contador, un registro o una estadística en el mismo camino que el resultado bueno | Toma o daña solo el archivo del contador: el resultado debe llegar igual, y el aviso no debe culpar a otro |
| 15 | **Lo dañado desaparece sin aviso** | Una lista que se salta lo que no pudo leer | Daña un elemento guardado: debe seguir en la lista, marcado. Si no está, la persona cree que lo perdió |

Cuando un ataque descubra un patrón que no está, propónlo aquí en términos generales.

## Un «ok» que no vale
- La función respondió bien, pero **la pantalla no pudo mostrarlo**. Lleva cada variante hasta donde la ve la persona.
- El archivo atacado ni se leyó, porque faltaba otro que lo activa. Usa un caso base completo, con todas las fuentes presentes y con contenido.
- El caso de control tampoco funcionaba.

## Una «falla» que no vale
- Lo esperado lo inventó el ataque. Debe salir de la regla del sistema o de sus datos reales.
- El sistema se detuvo a propósito, con un mensaje claro y sin perder nada. Eso es resistir.
- Solo se logra llamando a la función por dentro, y desde la pantalla no se puede. Se anota, pero no cuenta como falla.
- La prueba esperó un tiempo fijo y el equipo estaba ocupado.
