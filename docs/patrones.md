# Los 32 patrones, explicados

Un **patrón** es una forma de fallar que se repite en programas muy distintos. Conocerlos permite mirar un sistema nuevo y saber dónde golpear primero.

Cada uno se explica igual: qué pasa, cómo se ve en la vida real y qué le hacen los simios. La versión corta, que es la que ellos leen, está en [`references/patrones.md`](../references/patrones.md).

**De dónde vienen:** del 1 al 24 son fallas que ya ocurrieron en sistemas reales. Del 25 al 32 son huecos que mostró la comparación con [normas reconocidas](../references/evaluacion.md).

[Fiable](#fiable) · [Hace lo que debe](#hace-lo-que-debe) · [Seguro](#seguro) · [Fácil de usar](#fácil-de-usar) · [Rápido](#rápido) · [Se adapta](#se-adapta) · [Convive](#convive) · [Fácil de mantener](#fácil-de-mantener) · [Cuida a la persona](#cuida-a-la-persona) · [El repaso](#el-repaso)

## Fiable
*¿Conserva los datos y se recupera cuando algo falla?*

#### 1. La red de seguridad necesita que esté sano lo que viene a salvar
**En la vida real:** la base se daña y pides restaurar el respaldo. El programa responde que no puede, porque antes quiere respaldar la base dañada.
**Qué hacen:** dañan lo actual y recién entonces intentan recuperarlo.

#### 2. Cambios a medias
**En la vida real:** restauras tres archivos y el segundo está abierto. Quedas con uno viejo, dos nuevos y ningún aviso.
**Qué hacen:** hacen fallar el del medio. Debe quedar todo o nada.

#### 3. Se guarda con un solo evento
**En la vida real:** escribes una nota y cierras la ventana. La nota solo se guardaba al salir del cuadro.
**Qué hacen:** escriben y cierran, escriben sin parar, cambian de pantalla a la mitad.

#### 4. Lo malo reemplaza a lo bueno
**En la vida real:** el respaldo de la tarde lleva el mismo nombre que el de la mañana. Si los datos se dañaron al mediodía, se perdió la copia buena.
**Qué hacen:** copian bien, dañan, copian de nuevo y buscan la copia buena.

#### 5. Válido por fuera, malo por dentro
**En la vida real:** el archivo abre, pero donde debía haber una lista hay un número. La pantalla queda vacía.
**Qué hacen:** cambian cada valor de adentro por cientos de otros.

#### 9. Llamadas que llegan desordenadas
**En la vida real:** abres una ficha que tarda, luego otra. Al final ves la primera con el título de la segunda.
**Qué hacen:** piden 1, 3 y 2. Debe quedar la última que pediste.

#### 10. Una parte mala apaga todo
**En la vida real:** un registro de miles tiene la fecha mal y el panel entero aparece vacío.
**Qué hacen:** rompen una sola parte y miran si el resto sigue.

#### 11. Un bloqueo de un instante se trata como falla
**En la vida real:** el antivirus revisa el archivo medio segundo y el programa dice que no pudo guardar.
**Qué hacen:** toman el archivo 0,3 segundos y lo sueltan mientras se guarda.

#### 12. Lo que no se pudo leer se toma por vacío
**En la vida real:** tus notas estaban ocupadas al abrir, así que el programa creyó que no había. Agregas una y borra las otras.
**Qué hacen:** bloquean o dañan la lista, agregan algo y miran si lo anterior sigue.

#### 14. Lo secundario bota lo principal
**En la vida real:** la respuesta llegó bien, pero se descarta porque falló el contador de uso.
**Qué hacen:** dañan solo el contador o el registro. El resultado debe llegar igual.

## Hace lo que debe
*¿Los resultados son correctos y completos?*

#### 13. Un error entra como si fueran datos
**En la vida real:** guardas, el programa vuelve a leer, falla, y te muestra un formulario en blanco con el aviso «Guardado».
**Qué hacen:** hacen fallar solo esa segunda lectura.

#### 16. Un texto normal que una pieza de abajo no acepta
**En la vida real:** pegas un párrafo desde Word. Trae un carácter invisible y ya no se puede crear el documento.
**Qué hacen:** ponen los invisibles de Word y de los PDF en cada campo, hasta el archivo final.

#### 20. Lo que se leyó al abrir envejece
**En la vida real:** dejas el programa abierto toda la noche. En la mañana, «hoy» sigue siendo ayer.
**Qué hacen:** cambian el día, o el archivo desde otro programa, con la app abierta.

#### 21. El resultado cambia sin que cambien los datos
**En la vida real:** dos personas sacan el mismo reporte y el orden o el total no coincide.
**Qué hacen:** entregan los mismos datos en otro orden, dos veces.

#### 23. Un dato posible pero equivocado entra sin aviso
**En la vida real:** alguien escribe 2016 en vez de 2026. Es una fecha válida, así que entra. El panel compara contra diez años vacíos e inventa alertas.
**Qué hacen:** corren un año, invierten entrada y salida, multiplican un monto por cien. ¿Avisa antes de calcular?

#### 24. Lo guardado queda pegado al registro equivocado
**En la vida real:** corriges el documento 3. Después alguien intercambia los nombres del 3 y el 4, y tu corrección aparece en el otro.
**Qué hacen:** intercambian nombres, corren la numeración, reordenan la lista.

#### 25. La cuenta está mal hecha
**En la vida real:** el promedio del mes no cuenta el último día. Siempre da el mismo número, y siempre está mal.
**Qué hacen:** calculan aparte casos chicos y comparan. Las partes deben sumar el total.

## Seguro
*¿Solo ve y cambia cada cosa quien debe?*

#### 18. Lo que viene de fuera manda
**En la vida real:** abres una planilla que te mandaron y una celda con `=` ejecuta algo. O un comprimido escribe fuera de su carpeta.
**Qué hacen:** meten rutas, fórmulas, HTML y comandos en un nombre. Que se vean como texto está bien; que se ejecuten, no.

#### 26. Algo privado queda a la vista
**En la vida real:** la clave de un servicio quedó escrita dentro del instalador, o el nombre de un cliente en el registro de errores.
**Qué hacen:** ponen un marcador inventado en cada campo privado, usan el sistema y lo buscan donde no debería estar.

#### 27. Basta pedirlo para verlo o cambiarlo
**En la vida real:** en la dirección dice `pedido=105`. Pones 106 y ves el pedido de otra persona.
**Qué hacen:** cambian el número, llaman sin haber entrado y prueban con un usuario sin permiso.

## Fácil de usar
*¿Se entiende, evita errores y sirve para todos?*

#### 6. Error técnico a la vista
**En la vida real:** «File is not a zip file». La persona no sabe qué pasó ni qué hacer.
**Qué hacen:** dañan cada archivo y leen el mensaje como lo leería alguien que no programa.

#### 7. Un mensaje que manda a hacer lo que no sirve
**En la vida real:** «Cierra el programa y vuelve a intentar», cuando lo que está dañado es el archivo.
**Qué hacen:** provocan cada causa por separado y siguen el consejo al pie de la letra.

#### 15. Lo dañado desaparece sin aviso
**En la vida real:** un borrador dañado deja de salir en la lista. Sigue en el disco, pero crees que lo perdiste.
**Qué hacen:** dañan un elemento. Debe seguir en la lista, marcado.

#### 17. La misma acción se hace dos veces
**En la vida real:** haces doble clic en «Enviar» y salen dos correos, o dos cobros.
**Qué hacen:** doble y triple clic en todo lo que crea, envía o cobra.

#### 29. No todos pueden usarlo
**En la vida real:** el aviso es solo un punto rojo, y quien no distingue el rojo no se entera. O un botón que solo responde al mouse.
**Qué hacen:** recorren lo principal solo con teclado y miden contraste, nombres y tamaños en cada pantalla.

## Rápido
*¿Responde a tiempo, también con muchos datos y muchas horas?*

#### 19. Algo válido pero extremo lo congela
**En la vida real:** con 200 registros vuela; con 20.000, la pantalla se queda pegada.
**Qué hacen:** multiplican los datos por 10, 100 y 1.000, y ponen números absurdos.

#### 28. Con el uso normal crece sin parar
**En la vida real:** en la mañana va bien y en la tarde hay que reiniciarlo.
**Qué hacen:** repiten lo normal cientos de veces y comparan memoria, disco y tiempo del comienzo y del final.

## Se adapta
*¿Funciona en otro equipo, instalado de cero?*

#### 22. Funciona aquí y no en lo que se entrega
**En la vida real:** «en mi computador funciona». Faltaba un archivo que solo existía ahí.
**Qué hacen:** descargan limpio, construyen, instalan en una carpeta nueva y repiten lo principal.

## Convive
*¿Funciona junto a otros programas y versiones?*

#### 30. Dos programas o dos versiones se pisan
**En la vida real:** un compañero ya actualizó y tú no. Él guarda, y a ti ya no te abre el archivo.
**Qué hacen:** abren dos a la vez, guardan con la versión nueva y abren con la anterior.

## Fácil de mantener
*¿Se notaría un error nuevo?*

#### 31. Las pruebas no ven lo que se rompe
**En la vida real:** hay 500 pruebas en verde, pero si alguien cambia un «mayor que» por un «mayor o igual», siguen en verde.
**Qué hacen:** rompen el código a propósito, de a un cambio, y cuentan cuántos notan las pruebas.

## Cuida a la persona
*¿Avisa y deja volver atrás antes de algo grave?*

#### 32. Una acción grave no avisa ni se puede deshacer
**En la vida real:** «Eliminar» está al lado de «Editar». Un clic equivocado y no hay vuelta.
**Qué hacen:** cometen el error a propósito. ¿Dijo antes qué iba a pasar? ¿Se puede deshacer?

## El repaso

#### 8. El arreglo cubre un camino y no sus hermanos
**En la vida real:** arreglas la falla al guardar, pero exportar tenía la misma y nadie la buscó.
**Qué hacen:** por cada falla encontrada, buscan la misma causa en todo el resto. Por eso no pertenece a un área: las cruza todas.

---

## ¿Y si una falla cabe en dos patrones?
Cada patrón tiene una pregunta y las preguntas van en orden. Se usa **la primera que responda «sí»**, así una falla se cuenta una sola vez. Por ejemplo, un archivo dañado que deja la pantalla en blanco:

1. ¿Una parte mala apagó las demás? **Sí** → es el 10. Ahí se termina.
2. Si solo hubiera fallado lo suyo: ¿abre bien pero trae algo inesperado adentro? → sería el 5.

La lista completa está en [«Cuál es»](../references/patrones.md#cuál-es-un-solo-patrón-por-falla). Un programa revisa que ningún patrón quede sin pregunta, sin dueño, sin área o repetido.
