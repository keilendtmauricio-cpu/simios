# Dónde se esconden las fallas

Fallas que ya aparecieron en sistemas reales, con la pista para verlas leyendo el código y el ataque que las muestra. Cruza cada entrada del mapa con esta lista **antes** de escribir ataques. Cada falla pertenece a un solo patrón: abajo está cómo elegirlo.

| # | Patrón | Pista al leer | Ataque |
|---|---|---|---|
| 1 | **La red de seguridad necesita que esté sano lo que viene a salvar** | Recuperar, restaurar o migrar lee, valida o respalda antes el estado actual | Daña el estado actual y luego recupera |
| 2 | **Cambios a medias** | Un bucle que escribe, mueve o borra varios archivos o filas | Haz fallar el elemento del medio (archivo abierto, sin permiso). Corta una copia hacia otro disco o la red. Debe quedar todo o nada, sin restos |
| 3 | **Se guarda con un solo evento** | Guardado solo al salir del cuadro, con un botón, cada cierto tiempo o al hacer una pausa | Escribe y cierra; escribe diez segundos sin parar y mira el disco; escribe y cambia de pantalla; escribe durante una recarga |
| 4 | **Lo malo reemplaza a lo bueno** | Nombres de respaldo o exportación por día, por segundo, fijos, o con un número que vuelve a empezar (cada año, cada cliente). Una copia que siempre se queda con lo último leído | Copia bien, daña, copia de nuevo: ¿sigue estando la buena? Dos veces en el mismo segundo. El mismo número en otro periodo. Cambia el original por uno más pobre: ¿lo guardado se empobrece? |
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
| 16 | **Un texto normal que una pieza de abajo no acepta** | Lo que escribe o pega la persona llega sin limpiar a un documento, un nombre de archivo o una base | Los textos invisibles de `venenos.py` en **cada** campo, hasta el archivo final: pegar desde Word o un PDF basta |
| 17 | **La misma acción se hace dos veces** | Un botón que sigue activo mientras trabaja; crear sin mirar si ya existe | Doble y triple clic en cada botón que crea, envía o cobra: debe quedar uno |
| 18 | **Lo que viene de fuera manda** | Un nombre, una ruta o una dirección que viene dentro de un archivo o una respuesta decide dónde se escribe, qué se abre o qué se ejecuta | Un comprimido con `../`, una ruta ajena, HTML en un nombre, un documento con macros: nada sale de su carpeta ni se ejecuta |
| 19 | **Algo válido pero extremo lo congela** | Cálculos o dibujos cuyo tamaño depende de un valor leído; todo se vuelve a leer cada vez | Un número de 40 cifras en un nombre, 20.000 registros: ¿responde en segundos? |
| 20 | **Lo que se leyó al abrir envejece** | «Hoy», la lista o la configuración se calculan una vez al partir | Deja la app abierta y cambia el día, o el archivo desde otro programa: ¿muestra lo nuevo? |
| 21 | **El resultado cambia sin que cambien los datos** | Orden de carpetas o conjuntos sin ordenar, hora del equipo, empates sin regla | Los mismos datos en otro orden, dos veces: todo debe salir igual |
| 22 | **Funciona aquí y no en lo que se entrega** | Archivos que git ignora, rutas del equipo, algo que el navegador recuerda y la ventana del programa no | Descarga limpia, programa construido e instalador, en una carpeta nueva: repite ahí lo principal |

## Cuál es: un solo patrón por falla
Baja por la lista y quédate con el **primero** que calce con la causa. Así una falla no se cuenta dos veces y cada cruce lo ataca un solo simio.

| # | Pregunta | Dueño | Dónde termina |
|---|---|---|---|
| 22 | ¿Solo falla fuera del equipo donde se hizo? | Jefe | Si también falla aquí, sigue bajando |
| 18 | ¿Un dato de fuera eligió dónde escribir, abrir o ejecutar? | Tramposo | Si solo se mostró mal, es 6 o 16 |
| 1 | ¿Falló justo lo que debía recuperar? | Saboteador | Solo recuperar, restaurar o migrar |
| 14 | ¿Lo botó algo que no era el resultado? | Saboteador | Contadores, registros y estadísticas |
| 13 | ¿Se mostró o guardó un error como si fueran datos? | Saboteador | Había un error y nadie lo miró |
| 12 | ¿Se siguió como si no hubiera nada? | Saboteador | La lectura escondió el error y devolvió vacío |
| 15 | ¿Lo dañado dejó de verse? | Tramposo | El dato sigue en el disco; si se perdió, es 12 |
| 10 | ¿Una parte mala apagó las demás? | Tramposo | Si solo falló lo suyo, es 5 |
| 5 | ¿Abre bien, pero trae algo inesperado adentro? | Tramposo | Si ni siquiera abre, es 6 |
| 2 | ¿Quedó a medias al cortarse? | Saboteador | También un solo archivo escrito directo sobre el bueno |
| 4 | ¿Algo peor tomó el lugar de algo mejor? | Saboteador | Terminó de guardar, pero encima de lo que servía |
| 3 | ¿Lo escrito nunca llegó a guardarse? | Loco | Faltó el momento de guardar, no falló el guardado |
| 17 | ¿Se hizo más de una vez? | Loco | La misma acción repetida |
| 9 | ¿Llegó en otro orden? | Loco | Acciones o respuestas distintas que se cruzan |
| 20 | ¿Era correcto al abrir y ya no? | Loco | Pasó el tiempo, nadie se adelantó |
| 11 | ¿Bastaba con esperar un instante? | Saboteador | Archivo o servicio ocupado por un momento |
| 16 | ¿Un texto normal impidió terminar? | Tramposo | Es un texto de la persona, no un archivo dañado |
| 19 | ¿Se congela o tarda demasiado? | Pesado | Termina bien, pero no a tiempo |
| 21 | ¿Los mismos datos dan otro resultado? | Auditor | Si siempre da el mismo número y está mal, aún no tiene patrón |
| 7 | ¿El aviso manda a hacer algo que no sirve? | Jefe | El texto se entiende, pero aconseja mal |
| 6 | ¿El aviso no se entiende? | Tramposo | Técnico, en otro idioma o con rutas |
| 8 | ¿Ya se había arreglado en otro lugar? | Jefe | No es una causa: es el barrido de todas las anteriores |

## Lo que aún no tiene patrón
Nunca ha aparecido en un ataque, así que no se da por cubierto. Se ataca igual, con `tropa.md`: cuentas mal hechas, memoria que crece sin parar, permisos entre usuarios, pagos y accesibilidad.

Cuando una falla no calce con ninguna pregunta, corre `memoria.py buscar` y propón un patrón nuevo, en términos generales.

## Un «ok» que no vale
- La función respondió bien, pero **la pantalla no pudo mostrarlo**. Lleva cada variante hasta donde la ve la persona.
- El archivo atacado ni se leyó, porque faltaba otro que lo activa. Usa un caso base completo, con todas las fuentes presentes y con contenido.
- El caso de control tampoco funcionaba.

## Una «falla» que no vale
- Lo esperado lo inventó el ataque. Debe salir de la regla del sistema o de sus datos reales.
- El sistema se detuvo a propósito, con un mensaje claro y sin perder nada. Eso es resistir.
- Solo se logra llamando a la función por dentro, y desde la pantalla no se puede. Se anota, pero no cuenta como falla.
- La prueba esperó un tiempo fijo y el equipo estaba ocupado.
