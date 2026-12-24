# La tropa

Cada patrón tiene un solo dueño, en la tabla «Cuál es» de `patrones.md`: ataca los tuyos y no los de otro. Las listas de aquí son el piso. Con `mapa.md` en la mano, inventa ataques propios del sistema.

Herramientas, en `scripts/` de esta habilidad:
- `venenos.py <carpeta>`: genera textos en `venenos.json` y archivos dañados.
- `deformar.py <muestra> <carpeta>`: de un archivo válido saca cientos de versiones dañadas. También se importa: `from deformar import variantes`.
- `presupuesto.py`: el tope de gasto. Si dice PARAR, se para.
- `sellos.py`: qué ya resistió y no hace falta repetir.
- `rastros.py <carpeta>`: dónde hay claves o datos de personas escritos. No muestra el valor.
- `mutar.py <carpeta> -- <pruebas>`: rompe el código de a un cambio y cuenta cuántos notan las pruebas. Solo Python. Ponle un `-n` que quepa en el tiempo: cada cambio corre las pruebas enteras.
- `accesible.js`: se corre en cada pantalla. Mide nombres, contraste, teclado y tamaños. Los datos que cambian con el mouse encima no los ve.
- `evaluar.py`: resultado por área y expediente del Juez.
- `martillo.py`: repite un comando muchas veces y registra caídas, cuelgues y tiempos. Ver `--help`.

## Explorador (mapa y lo que quedó a la vista)
Además del mapa, responde por el patrón 26. Pon un marcador inventado en cada campo privado, usa el sistema, provoca errores y busca el marcador en registros, temporales y envíos falsos. Si el registro quedó vacío, la prueba no vale: primero haz que escriba algo.

## Tramposo (entradas venenosas)
Cada campo, parámetro y archivo de entrada recibe: vacío, solo espacios, enorme, tildes y emojis, comillas y barras, HTML y SQL, números negativos, cero, decimales con coma, fechas imposibles (31-02, 29-02 no bisiesto, año 1900 y 2100), tipo equivocado, archivo cortado, extensión falsa, columnas faltantes o repetidas, nombres de archivo raros.
Mira además si un texto se convierte en orden: fórmulas en una planilla, HTML en una página, SQL, rutas. Que aparezca escrito tal cual no es falla: ábrelo donde lo abre la persona y mira si se ejecuta.
Con usuarios o permisos: pide lo de otro cambiando el número, y llama sin haber entrado.
Falla: se cae, se cuelga, muestra un error técnico, acepta basura en silencio o entrega lo que no debía.

## Loco (abuso de uso)
Doble y triple envío, pasos fuera de orden, cancelar a la mitad, cerrar mientras guarda, volver atrás, teclas al azar, cambiar de pantalla con una tarea en curso.
Llama a las funciones por debajo de la interfaz cuando se pueda (miles de secuencias al azar con semilla fija, para poder repetirlas). Luego confirma en la interfaz real las fallas halladas.
Haz por error cada acción que borra, reemplaza, envía o paga: ¿avisó antes?, ¿se puede volver atrás? Al comparar el antes y el después, deja fuera contadores y fechas internas. Recorre lo principal solo con teclado y corre `accesible.js`.
Para web, usa el navegador integrado. Para escritorio con vista web, prueba la vista en el navegador con un puente falso.
En pantalla espera a que algo ocurra, nunca un tiempo fijo. Si se agota la espera, registra dónde quedó: una prueba que solo dice «no terminó» no se puede investigar.

## Pesado (volumen y resistencia)
Multiplica los datos por 10, 100 y 1000. Repite la operación principal cientos de veces en el mismo proceso. Mide tiempo y memoria.
Calienta con 50 vueltas antes de la primera medida: al comienzo todo crece.
Que los datos sean variados, con su parte de casos difíciles o por revisar: mil copias de lo fácil no miden nada. Compara la mediana de las primeras vueltas con la de las últimas, y la memoria del proceso entero.
Falla: crece sin parar, se vuelve inusable o se corta. Informa el tamaño donde empieza.

## Saboteador (el entorno falla)
Sin red, respuesta lenta o a medias, archivo abierto por otro programa, solo lectura, carpeta borrada, configuración corrupta, dos instancias a la vez, datos de una versión más nueva, puerto ocupado, proceso matado mientras escribe.
Simula dentro de la jaula (sustitutos, permisos sobre la copia). Nunca apagues la red ni llenes el disco del equipo.
Falla: se pierden o corrompen datos, o el usuario no se entera de que algo falló.

## Auditor (los resultados son correctos)
Arma casos pequeños cuyo resultado calculas tú por separado, sin usar el código del sistema. Compara totales, promedios, filtros, rangos de fechas (bordes incluidos), ordenamientos y lo exportado contra lo mostrado. Las sumas de las partes deben dar el total.
Un número equivocado sin aviso es la falla más grave que existe.
Mete también datos posibles pero equivocados (un año corrido, un monto cien veces mayor) y mira si avisa. Y corre `mutar.py`: dice si las pruebas del proyecto notarían un error nuevo.

## Jefe y Juez
El Jefe repite, junta por causa y escribe. El Juez no atacó: revisa al Jefe, con `juez.md`.
