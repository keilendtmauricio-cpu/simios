# Dónde se esconden las fallas

Dónde fallan los sistemas, con la pista para verlas leyendo el código y el ataque que las muestra. Cruza cada entrada del mapa con esta lista **antes** de escribir ataques. Cada falla pertenece a un solo patrón: abajo está cómo elegirlo.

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
| 18 | **Lo que viene de fuera manda** | Un nombre, una ruta o una dirección que viene dentro de un archivo o una respuesta decide dónde se escribe, qué se abre o qué se ejecuta | Un comprimido con `../`, una ruta ajena, HTML o SQL en un nombre, un texto que llega a un comando, un `=` al comienzo de una celda, un documento con macros: nada sale de su carpeta ni se ejecuta |
| 19 | **Algo válido pero extremo lo congela** | Cálculos o dibujos cuyo tamaño depende de un valor leído; todo se vuelve a leer cada vez | Un número de 40 cifras en un nombre, 20.000 registros: ¿responde en segundos? |
| 20 | **Lo que se leyó al abrir envejece** | «Hoy», la lista o la configuración se calculan una vez al partir | Deja la app abierta y cambia el día, o el archivo desde otro programa: ¿muestra lo nuevo? |
| 21 | **El resultado cambia sin que cambien los datos** | Orden de carpetas o conjuntos sin ordenar, hora del equipo, empates sin regla | Los mismos datos en otro orden, dos veces: todo debe salir igual |
| 22 | **Funciona aquí y no en lo que se entrega** | Archivos que git ignora, rutas del equipo, algo que el navegador recuerda y la ventana del programa no | Descarga limpia, programa construido e instalador, en una carpeta nueva: repite ahí lo principal |
| 23 | **Un dato posible pero equivocado entra sin aviso** | Se revisa la forma (es una fecha, es un número) y no si calza con lo demás | Un año corrido, una salida antes de la entrada, un monto cien veces mayor: ¿avisa antes de calcular? |
| 24 | **Lo guardado queda pegado al registro equivocado** | Notas o correcciones amarradas a un nombre, una posición o un número que puede cambiar | Intercambia dos nombres, corre la numeración, reordena la lista: cada nota debe seguir con lo suyo |
| 25 | **La cuenta está mal hecha** | Sumas, promedios y porcentajes en los bordes: último día, mes vacío, redondeo, división por cero | Casos chicos con el resultado calculado aparte. Las partes deben sumar el total, y lo exportado calzar con la pantalla |
| 26 | **Algo privado queda a la vista** | Claves en el código, el instalador, los registros o una dirección web; se envía más de lo necesario | `rastros.py` sobre la copia y sobre lo construido. Pon un marcador inventado en cada campo privado y búscalo en registros, temporales y envíos falsos |
| 27 | **Basta pedirlo para verlo o cambiarlo** | El permiso se revisa en la pantalla y no donde se entrega el dato; un servidor local que le responde a cualquiera | Pide lo de otro usuario cambiando el número; llama sin haber entrado; llama al servidor local desde otra página |
| 28 | **Con el uso normal crece sin parar** | Listas, registros, temporales o respaldos que se agregan y nunca se limpian | Lo principal 100, 500 y 1.000 veces en el mismo proceso: compara memoria, disco y tiempo del comienzo y del final |
| 29 | **No todos pueden usarlo** | Elementos que solo responden al mouse, avisos dados solo con color, letra clara sobre fondo claro, botones sin nombre | Lo principal solo con teclado; `accesible.js` en cada pantalla, también con el texto al 200 % |
| 30 | **Dos programas o dos versiones se pisan** | Comparten carpeta, puerto, formato o portapapeles; un número de versión que nadie mira | Abre dos a la vez; guarda con la versión nueva y abre con la anterior; ocupa el puerto antes de partir |
| 31 | **Las pruebas no ven lo que se rompe** | Muchas pruebas que pasan y pocas que comparen el resultado | `mutar.py`: rompe el código a propósito, de a un cambio, y cuenta cuántos notan las pruebas |
| 32 | **Una acción grave no avisa ni se puede deshacer** | Borrar, reemplazar, enviar o pagar con un solo clic; ante la duda, sigue de largo | Haz cada una por error: ¿dijo antes qué iba a pasar?, ¿se puede volver atrás? |

## Cuál es: un solo patrón por falla
Baja por la lista y quédate con el **primero** que calce con la causa. Así una falla no se cuenta dos veces y cada cruce lo ataca un solo simio.

| # | Pregunta | Dueño | Dónde termina | Área |
|---|---|---|---|---|
| 22 | ¿Solo falla fuera del equipo donde se hizo? | Jefe | Si también falla aquí, sigue bajando | Se adapta |
| 18 | ¿Un dato de fuera eligió dónde escribir, abrir o ejecutar? | Tramposo | Si solo se mostró mal, es 6 o 16 | Seguro |
| 27 | ¿Alguien sin permiso pudo verlo o cambiarlo? | Tramposo | Lo pidió y se lo dieron | Seguro |
| 26 | ¿Quedó a la vista algo privado? | Explorador | Se filtró solo; si hubo que pedirlo, es 27 | Seguro |
| 30 | ¿Falla solo si hay otro programa u otra versión al lado? | Saboteador | Si basta esperar un instante, es 11 | Convive |
| 1 | ¿Falló justo lo que debía recuperar? | Saboteador | Solo recuperar, restaurar o migrar | Fiable |
| 14 | ¿Lo botó algo que no era el resultado? | Saboteador | Contadores, registros y estadísticas | Fiable |
| 13 | ¿Se mostró o guardó un error como si fueran datos? | Saboteador | Había un error y nadie lo miró | Hace lo que debe |
| 12 | ¿Se siguió como si no hubiera nada? | Saboteador | La lectura escondió el error y devolvió vacío | Fiable |
| 15 | ¿Lo dañado dejó de verse? | Tramposo | El dato sigue en el disco; si se perdió, es 12 | Fácil de usar |
| 10 | ¿Una parte mala apagó las demás? | Tramposo | Si solo falló lo suyo, es 5 | Fiable |
| 5 | ¿Abre bien, pero trae algo inesperado adentro? | Tramposo | Si ni siquiera abre, es 6 | Fiable |
| 2 | ¿Quedó a medias al cortarse? | Saboteador | También un solo archivo escrito directo sobre el bueno | Fiable |
| 24 | ¿Lo guardado quedó en otro registro? | Saboteador | Está bien guardado, pero en el lugar equivocado | Hace lo que debe |
| 4 | ¿Algo peor tomó el lugar de algo mejor? | Saboteador | Terminó de guardar, pero encima de lo que servía | Fiable |
| 3 | ¿Lo escrito nunca llegó a guardarse? | Loco | Faltó el momento de guardar, no falló el guardado | Fiable |
| 17 | ¿Se hizo más de una vez? | Loco | La misma acción repetida | Fácil de usar |
| 9 | ¿Llegó en otro orden? | Loco | Acciones o respuestas distintas que se cruzan | Fiable |
| 20 | ¿Era correcto al abrir y ya no? | Loco | Pasó el tiempo, nadie se adelantó | Hace lo que debe |
| 11 | ¿Bastaba con esperar un instante? | Saboteador | Archivo o servicio ocupado por un momento | Fiable |
| 16 | ¿Un texto normal impidió terminar? | Tramposo | Es un texto de la persona, no un archivo dañado | Hace lo que debe |
| 19 | ¿Se congela o tarda demasiado? | Pesado | Termina bien, pero no a tiempo | Rápido |
| 28 | ¿Empeora cuanto más se usa? | Pesado | Uso normal repetido; si basta un solo dato extremo, es 19 | Rápido |
| 23 | ¿El dato entró mal, aunque era posible? | Auditor | La cuenta está bien hecha; lo malo es lo que se le dio | Hace lo que debe |
| 21 | ¿Los mismos datos dan otro resultado? | Auditor | Si siempre da el mismo número y está mal, es 25 | Hace lo que debe |
| 25 | ¿La cuenta da mal con datos buenos? | Auditor | Siempre da el mismo número, y está mal | Hace lo que debe |
| 32 | ¿La persona hizo algo grave por error y nada la frenó? | Loco | Hizo lo que se le pidió; si el programa reemplazó algo por su cuenta, es 4 | Cuida a la persona |
| 29 | ¿Alguien no puede usarlo por cómo ve o se mueve? | Loco | Funciona, pero no para todos | Fácil de usar |
| 7 | ¿El aviso manda a hacer algo que no sirve? | Jefe | El texto se entiende, pero aconseja mal | Fácil de usar |
| 6 | ¿El aviso no se entiende? | Tramposo | Técnico, en otro idioma o con rutas | Fácil de usar |
| 31 | ¿Un error nuevo pasaría sin que nadie lo note? | Auditor | Es un riesgo del próximo cambio, no una falla de hoy: a lo más, media | Fácil de mantener |
| 8 | ¿Ya se había arreglado en otro lugar? | Jefe | No es una causa: es el barrido de todas las anteriores | Todas |

## De dónde salen
- **Del 1 al 24:** fallas que ya ocurrieron en sistemas reales.
- **Del 25 al 32:** huecos que mostró la comparación con normas reconocidas. Se citan, no se copian:

| Patrón | Norma |
|---|---|
| 25 | ISO/IEC 25010:2023, corrección funcional |
| 26 | OWASP ASVS 5.0: 13.3.1, 14.2.1, 14.2.3 y 16.2.5 |
| 27 | OWASP ASVS 5.0: 8.2.1, 8.2.2 y 8.3.1 |
| 28 | ISO/IEC 25010:2023, eficiencia de desempeño |
| 29 | WCAG 2.2, nivel AA: 1.4.1, 1.4.3, 1.4.4, 2.1.1, 2.4.7, 2.5.8, 3.3.2 y 4.1.2 |
| 30 | ISO/IEC 25010:2023, compatibilidad |
| 31 | ISO/IEC 25010:2023, mantenibilidad |
| 32 | ISO/IEC 25010:2023, protección; WCAG 2.2: 3.3.4 |

El 18 también se reforzó con OWASP ASVS 5.0: 1.2.4, 1.2.5, 1.2.10 y 5.3.2.

## Lo que aún no tiene patrón
No se da por cubierto. Si el sistema lo tiene, se ataca igual con `tropa.md` y se dice en el informe: pagos, cifrado y sesiones, servicios en la nube, uso desde el celular y otros idiomas.

Cuando una falla no calce con ninguna pregunta, corre `memoria.py buscar` y propón un patrón nuevo, en términos generales.

## Un «ok» que no vale
- La función respondió bien, pero **la pantalla no pudo mostrarlo**. Lleva cada variante hasta donde la ve la persona.
- El archivo atacado ni se leyó, porque faltaba otro que lo activa. Usa un caso base completo, con todas las fuentes presentes y con contenido.
- El caso de control tampoco funcionaba.
- El caso se anotó como bueno sin comparar nada. Cuenta solo comparaciones que podrían haber salido mal.
- Son muy pocos. Con menos de 10 casos, `evaluar.py` no da el patrón por mirado.
- Los datos de prueba eran todos parecidos y fáciles. Haz variar lo que cambia el trabajo del sistema, no solo la cantidad.

## Una «falla» que no vale
- Lo esperado lo inventó el ataque. Debe salir de la regla del sistema o de sus datos reales.
- El sistema se detuvo a propósito, con un mensaje claro y sin perder nada. Eso es resistir.
- Solo se logra llamando a la función por dentro, y desde la pantalla no se puede. Se anota, pero no cuenta como falla.
- La prueba esperó un tiempo fijo y el equipo estaba ocupado.
