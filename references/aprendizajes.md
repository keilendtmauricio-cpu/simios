# Lecciones de los simios

Formato: fecha, qué pasó, qué hacer desde ahora.

- 2026-12-23. Al cortar un cuelgue quedaban vivos los procesos hijos y la espera seguía. Con límites de tiempo, comprueba cuánto tardó de verdad y mata el árbol completo.
- 2026-12-23. Una herramienta de prueba sobrescribió archivos que ya existían. Todo lo que escriba se prueba también contra una carpeta con contenido.
- 2026-12-23. Un filtro de secretos cubría los nombres evidentes y dejaba pasar muchos más. Ataca cada lista de exclusión con casos que no estén en la lista.
- 2026-12-23. Una prueba con un proyecto de juguete donde todo salía bien no mostró ninguna falla. Probar no es atacar: usa entradas hostiles antes de decir que funciona.
- 2026-12-23. Una prueba de interfaz dio "no guarda" incluso en el caso que debía guardar: el fallo era del arnés. Todo ataque lleva un caso de control que debe salir bien antes de declarar la falla.
- 2026-12-23. La jaula copió la carpeta de datos propia de la aplicación, con rutas reales del equipo. Después de enjaular, borra las carpetas de datos, respaldos y registros antes de ejecutar nada.
- 2026-12-23. La primera vuelta marcó «ok» tres archivos que sí rompían el sistema: se miró la respuesta de la función y no la pantalla, y faltaba un archivo que activaba la lectura de otro. Usa un caso base completo y lleva cada variante hasta donde la ve la persona.
- 2026-12-23. Con 10 archivos mal formados escritos a mano se vio una parte; deformando cada valor de cada archivo (unos 3.000 casos) se vio todo de una vez. Genera las variantes con `deformar.py`, no las elijas a mano.
- 2026-12-23. Las fallas se agrupan por causa: cientos de casos eran cuatro o cinco causas. Informa y arregla causas, y repite la misma matriz completa después.
- 2026-12-23. La matriz completa en un solo proceso tardó 2 minutos; repartida por archivo en procesos a la vez, 50 segundos. Haz que el script de ataque reciba qué grupo correr, cada uno con su carpeta temporal.
