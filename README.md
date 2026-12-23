<div align="center">

# Simios

**Una tropa de simios que intenta romper tu sistema antes de que lo haga una persona.**

Habilidad para [Claude Code](https://claude.com/claude-code) · [Historia](HISTORIA.md) · [Lo que han aprendido](references/aprendizajes.md) · [Estadísticas](references/estadisticas.md)

[![Versión](https://img.shields.io/github/v/release/keilendtmauricio-cpu/simios?label=versi%C3%B3n)](https://github.com/keilendtmauricio-cpu/simios/releases) [![Licencia](https://img.shields.io/github/license/keilendtmauricio-cpu/simios?label=licencia)](LICENSE)

<img src="assets/escena.svg" width="820" alt="Los simios copian un programa en una jaula, lo golpean, muestran qué se rompió y vuelven a intentarlo cuando está arreglado">

</div>

## Para qué sirve

Un programa puede pasar todas sus pruebas y aun así perder tus datos el día en que algo sale mal. Las pruebas normales revisan que funcione lo esperado. Los simios buscan lo que nadie esperaba: archivos dañados, clics repetidos, cierres a mitad de camino, números que no cuadran.

Te entregan un informe en lenguaje simple con lo que falla, cómo repetirlo y qué tan grave es. **No tocan tu código:** tú decides qué se arregla.

Sirve para programas de escritorio, páginas web, API y herramientas de consola.

| Úsalos | No los uses |
|---|---|
| Antes de entregar una versión | Para revisar estilo o gustos: eso no es una falla |
| Después de un cambio grande | Contra sistemas de otros, o publicados y compartidos |
| Cuando un programa guarda datos que importan | Si nada cambió desde el último ataque |

## Cómo se usa

<img src="assets/consola.svg" width="820" alt="Resumen del primer ataque medido: 10.182 casos, 17 fallas, 13 minutos">

Solo actúan cuando tú los llamas. Abre Claude Code en tu proyecto y escribe:

| Escribes | Qué pasa |
|---|---|
| `/simios` | **Chimpancé:** revisión rápida de lo principal |
| `/simios controlado 10%` | **Controlado:** gasta a lo más ese porcentaje. Parte por lo más dañino y la próxima vez sigue donde quedó |
| `/simios gorila` | La tropa completa, con varios agentes |
| `/simios kingkong` | Todo, sin confiar en ataques anteriores. Gasta muchos tokens y pide confirmación |
| `/simios gorila 25% los respaldos` | Cualquier nivel, con tope y sobre una parte |

## Cuánto gastan

Antes de partir te muestran cuánto llevas usado de tu plan y hasta dónde llegaría el ataque:

```text
Simio: controlado
Tu plan ahora: 35% usado del límite de 5 horas (se renueva en 1h 36m), 35% del semanal
Costo esperado: sin datos todavía; este ataque será el primero en medirse
Tope pedido: 10 puntos, o sea hasta 45% del límite de 5 horas
```

- **Tú pones el tope.** Si no lo pones, te proponen uno y preguntan.
- **Al 80 % del tope** dejan de atacar y usan el resto para confirmar e informar.
- **Nunca siguen** si llevas 90 % de tu límite de 5 horas o del semanal.
- **Aprenden lo que cuesta:** cada ataque queda anotado en tu proyecto, con su tiempo y su modelo, y mejora la próxima estimación.

El tope no es exacto: se mide entre pasos y sobre toda tu cuenta. El porcentaje se lee en la app de escritorio de Claude; en la terminal te pedirán el número de `/usage`.

## Resultados

<img src="assets/resultados.svg" width="820" alt="El mismo ataque: 714 casos con falla antes de arreglar y 2 después">

Medidos en una app de escritorio en Python de 12.934 líneas. Sus 552 pruebas propias pasaban todas.

| | |
|---|---|
| **Fallas encontradas** | 17, de ellas 4 críticas |
| **Tiempo del ataque** | 13 minutos, con 10.182 casos |
| **Modelo** | Claude Opus 5.6 |
| **Gasto** | 4 puntos del límite de 5 horas (plan Pro), de un tope de 10 |
| **Después de arreglar** | el mismo ataque pasó de 714 casos con falla a 2, sin efecto para la persona |

Es una sola app con todo medido: la tuya puede dar otros números. El detalle y los próximos ataques están en [estadísticas](references/estadisticas.md).

### Qué tipo de cosas encuentran

Fallas reales de ese ataque, ya arregladas:

- **Guardar borraba el trabajo.** Si el archivo estaba ocupado un instante, la pantalla quedaba en blanco y el siguiente guardado escribía ese vacío encima.
- **Las notas desaparecían.** Un archivo que no se podía leer se tomaba por vacío, y al agregar una nota se perdían las demás.
- **Un archivo dañado lo detenía todo.** El programa quedaba en «Cargando…» para siempre.
- **En enero se perdía el documento del año anterior.** La numeración vuelve a empezar y el archivo no llevaba el año.
- **Una respuesta buena se botaba** porque falló un contador que nadie mira.

## La tropa

| Simio | Qué intenta |
|---|---|
| 🧭 **Explorador** | Entender el sistema y trazar el mapa de todo lo que se puede atacar |
| ☠️ **Tramposo** | Colar datos imposibles y archivos dañados |
| 🤪 **Loco** | Usarlo como nadie debería: doble clic, cerrar a medias, fuera de orden |
| 🏋️ **Pesado** | Aplastarlo con volumen |
| 💣 **Saboteador** | Quitarle la red, bloquearle archivos, cortarle el proceso |
| 🧮 **Auditor** | Comprobar que los números sean verdad |
| 👑 **Jefe** | Repetir cada falla, descartar las falsas y escribir el informe |

## Cómo trabajan

1. **La jaula.** Trabajan sobre una copia, sin tus claves ni tus datos reales. Es una copia, no un muro: antes de ejecutar algo revisan si el programa toca servicios o carpetas de fuera.
2. **La matriz.** Cruzan cada entrada del sistema con los [patrones de falla](references/patrones.md) ya conocidos. Se piensa todo antes, para encontrarlo en una pasada.
3. **El ataque.** Scripts con cientos o miles de casos, siempre con un caso de control que debe salir bien.
4. **El informe.** Parte con lo único que tienes que decidir, por causa y a lo más cinco. Después, cada falla repetida y lo que no se atacó.
5. **El arreglo, si tú lo pides.** Cada falla deja una prueba que falla con el código anterior. Luego se repite el mismo ataque y se compara.

## Lo que ya está bueno se deja en paz

Cuando algo resiste, recibe un **sello** con la huella de los archivos de los que depende. Mientras esos archivos no cambien, los simios no lo vuelven a atacar. Si cambia uno, vence solo ese sello.

El ataque termina cuando la matriz está cerrada y no aparecen causas nuevas. Para seguir hace falta una hipótesis nueva; «por si acaso» no cuenta. `kingkong` ignora los sellos, para comprobar que no estén tapando nada.

## Cómo aprenden

Un error se comete una vez. No se acumulan notas: cada error se convierte en algo que lo impide.

1. **Se anota** en tu equipo, solo si no se sabía ya.
2. **Se convierte** en un patrón, una regla, un script o una prueba, y sale de la lista.
3. **Si vuelve a pasar,** se refuerza lo que debía impedirlo; no se agrega otra nota al lado.

Hoy conocen **22 patrones de falla**. Cada uno tiene un solo dueño en la tropa y una pregunta que lo separa de los demás, para que una falla no se cuente dos veces. También está escrito [lo que aún no tiene patrón](references/patrones.md#lo-que-aún-no-tiene-patrón).

- Las lecciones las anotan solos. Los cambios a sus reglas o scripts los aprueba una persona.
- Lo que anotan queda en tu equipo: git lo ignora.
- La memoria nunca guarda nombres, datos ni código de los proyectos atacados.
- Una [autoprueba](scripts/autoprueba.py) revisa los scripts y que la memoria no tenga errores repetidos ni apunte a algo que no existe.

## Comparte lo que aprendieron contigo

Tus simios aprenden solo en tu equipo; nada se envía solo. Si una lección le sirve a cualquiera, [mándala](CONTRIBUTING.md): se compara con lo que ya se sabe, una persona la aprueba y llega a todos con la siguiente versión.

## Instalar

Necesitas Claude Code, Python 3.12 o posterior y Git. En Windows (PowerShell):

```powershell
git clone https://github.com/keilendtmauricio-cpu/simios.git "$env:USERPROFILE\.claude\skills\simios"
```

En Mac o Linux los scripts están pensados para funcionar, pero todavía no se han probado:

```bash
git clone https://github.com/keilendtmauricio-cpu/simios.git ~/.claude/skills/simios
```

## Qué hay adentro

| Archivo | Para qué |
|---|---|
| [`SKILL.md`](SKILL.md) | El ritual: niveles, jaula, matriz, cuándo parar y cómo aprender |
| [`references/patrones.md`](references/patrones.md) | Dónde se esconden las fallas |
| [`references/tropa.md`](references/tropa.md) | Qué hace cada simio |
| [`references/aprendizajes.md`](references/aprendizajes.md) | La memoria |
| [`references/informe.md`](references/informe.md) | El formato del informe |
| [`references/estadisticas.md`](references/estadisticas.md) | Tiempo, modelo, casos, fallas, y el antes y después de arreglar |
| `scripts/jaula.py` | Hace la copia segura |
| `scripts/deformar.py` | Daña un archivo de todas las formas posibles |
| `scripts/venenos.py` | Textos y archivos venenosos |
| `scripts/martillo.py` | Repite un comando cientos de veces |
| `scripts/sellos.py` | Recuerda lo que ya resistió |
| `scripts/memoria.py` | Evita lecciones repetidas y revisa las que mandan otras personas |
| `scripts/presupuesto.py` | Avisa, controla y anota el gasto, y si el arreglo sirvió |
| `scripts/autoprueba.py` | Los simios atacándose a sí mismos |

## Lo que no prometen

Ningún QA encuentra todo. Los simios dicen qué atacaron y qué no, y un sello significa «resistió estos casos», no «es perfecto».

---

Creado por Mauricio Alarcón Keilendt, con Claude.

Licencia [MIT](LICENSE): puedes usarlo, modificarlo y compartirlo, también en proyectos comerciales, si conservas el aviso de autoría. Se entrega sin garantía.
