<div align="center">

# Simios

**Una tropa de simios que intenta romper tu sistema antes de que lo haga una persona.**

Habilidad para [Claude Code](https://claude.com/claude-code) · [Los 32 patrones](docs/patrones.md) · [Informes reales](docs/informes.md) · [Estadísticas](references/estadisticas.md) · [Historia](HISTORIA.md)

[![Versión](https://img.shields.io/github/v/release/keilendtmauricio-cpu/simios?label=versi%C3%B3n)](https://github.com/keilendtmauricio-cpu/simios/releases) [![Licencia](https://img.shields.io/github/license/keilendtmauricio-cpu/simios?label=licencia)](LICENSE)

<img src="assets/escena.svg" width="820" alt="Los simios copian un programa en una jaula, lo golpean, muestran qué se rompió y vuelven a intentarlo cuando está arreglado">

</div>

## En un minuto

Un programa puede pasar todas sus pruebas y aun así perder tus datos el día en que algo sale mal. Las pruebas normales revisan que funcione lo esperado. **Los simios buscan lo que nadie esperaba:** archivos dañados, clics repetidos, cierres a mitad de camino, números que no cuadran.

1. **Copian** tu programa en una jaula. El original no se toca.
2. **Atacan** la copia con miles de casos.
3. **Repiten** cada falla para asegurarse de que es real, y un Juez revisa el trabajo.
4. **Te entregan** un informe en lenguaje simple: qué falla, cómo repetirlo, qué tan grave es y qué no se miró.

Tú decides qué se arregla. Sirve para programas de escritorio, páginas web, API y herramientas de consola.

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
| `/simios controlado 10% con juez` | Lo mismo, y otro agente revisa el informe |
| `/simios gorila` | La tropa completa, con varios agentes y Juez |
| `/simios kingkong` | Todo, sin confiar en ataques anteriores. Gasta muchos tokens y pide confirmación |
| `/simios gorila 25% los respaldos` | Cualquier nivel, con tope y sobre una parte |

## La tropa

<img src="assets/tropa.svg" width="820" alt="Los ocho simios: Explorador, Tramposo, Loco, Pesado, Saboteador, Auditor, Jefe y Juez, cada uno con su herramienta">

Cada patrón tiene **un solo dueño**, así dos simios no gastan tiempo en lo mismo.

| Simio | Qué intenta | Sus patrones |
|---|---|---|
| **Explorador** | Entender el sistema, trazar el mapa y ver si quedó algo privado a la vista | 26 |
| **Tramposo** | Colar datos imposibles, archivos dañados y órdenes disfrazadas de texto | 5, 6, 10, 15, 16, 18, 27 |
| **Loco** | Usarlo como nadie debería: doble clic, cerrar a medias, solo con teclado | 3, 9, 17, 20, 29, 32 |
| **Pesado** | Aplastarlo con volumen y con horas de uso | 19, 28 |
| **Saboteador** | Quitarle la red, bloquearle archivos, cortarle el proceso | 1, 2, 4, 11, 12, 13, 14, 24, 30 |
| **Auditor** | Comprobar que los números sean verdad y que las pruebas sirvan | 21, 23, 25, 31 |
| **Jefe** | Repetir cada falla, descartar las falsas y escribir el informe | 7, 8, 22 |
| **Juez** | No atacó. Repite lo grave y puede devolver el informe | — |

## Cómo se comportan

Estas reglas van primero que cualquier ataque:

- **Nunca atacan el original.** Trabajan en una copia sin tus claves ni tus datos reales, y con datos inventados.
- **Es una copia, no un muro.** Antes de ejecutar buscan si el programa toca correos, servicios o carpetas de fuera, y los cambian por falsos. Lo que no se puede aislar no se ejecuta, y se dice.
- **No tocan tu código** hasta que tú elijas qué arreglar.
- **Una falla se repite o no es falla.** Lo que ocurrió una vez va aparte, como sospecha.
- **Falla es lo que perjudica a una persona:** pierde datos, ve algo falso, no puede seguir o no entiende qué pasó.
- **Avisan lo que van a gastar** y respetan tu tope.
- **Dicen lo que no miraron.** «No encontré fallas» solo vale con cuántos casos se corrieron y qué quedó fuera.
- **Dejan en paz lo que ya está bueno.** Insistir ahí termina cambiando cosas que funcionaban.

## Cómo piensan un ataque: los cruces

<img src="assets/cruces.svg" width="820" alt="Una tabla se va llenando: cada entrada del programa se ataca con cada patrón y queda como resistió, falló, sellado o no aplica">

Un **patrón** es una forma de fallar que se repite en programas muy distintos. Por ejemplo, el 12: *lo que no se pudo leer se toma por vacío*. Hoy conocen **32**, [explicados uno a uno](docs/patrones.md) con un caso de la vida real.

Un **cruce** es una pregunta concreta: *¿qué pasa si a **esta entrada** le hago **esto**?* Antes de atacar, los simios anotan todas las entradas del programa (campos, archivos, botones, lo que exporta) y las cruzan con todos los patrones. Cada cruce termina de una de estas formas:

| Resultado | Qué significa |
|---|---|
| **Resistió** | Se atacó con todos los casos y aguantó |
| **Falló** | Se rompió, y la falla se pudo repetir |
| **Sellado** | Ya resistió antes y ni sus archivos ni el patrón han cambiado: no se repite |
| **No aplica** | No tiene sentido aquí, y se escribe por qué |
| **Pendiente** | No alcanzó el tope. Queda anotado para la próxima vez |

Pensarlo todo antes evita descubrir en la tercera vuelta algo que se podía ver en la primera. Cuando aparece una falla, además, buscan la misma causa en el resto del programa.

## Qué evalúan

<img src="assets/areas.svg" width="820" alt="Las 9 áreas de un ataque real, cada una con su resultado">

Encontrar fallas no basta: hay que saber **qué tan completo fue el examen**. Cada patrón responde por una de las 9 áreas de calidad de la norma internacional ISO/IEC 25010, y el resultado se calcula, no se opina:

| Resultado | Cuándo |
|---|---|
| **No cumple** | Tiene una falla crítica o alta sin arreglar |
| **Con reparos** | Solo fallas medias o bajas |
| **Cumple** | Sin fallas, y **todos** sus patrones se atacaron o se explicó por qué no aplican |
| **Parcial** | Sin fallas, pero quedó algo sin mirar |
| **No evaluado** | Nadie la miró, y se dice |

No hay nota de 0 a 100. Un promedio esconde lo que nadie revisó, y ocho áreas buenas no compensan perder datos. Prueba el ejemplo de la imagen con `python scripts/evaluar.py areas docs/ejemplo-evaluacion.json`.

**Con qué normas se guían:** ISO/IEC 25010 para las áreas, ISO/IEC 25040 para el orden de la evaluación, OWASP ASVS 5.0 en seguridad y WCAG 2.2 en accesibilidad. Es una guía, **no una certificación**: [qué toma de cada una](references/evaluacion.md).

## El Juez

<img src="assets/juez.svg" width="820" alt="El simio Juez repite las fallas graves y una muestra de lo que resistió; lo que no coincide vuelve al Jefe">

Quien atacó no debería ser el único que dice si atacó bien. El Juez es otro agente, que no participó. Repite todas las fallas graves y una muestra de lo que «resistió». La muestra sale de un cálculo, para que nadie elija lo que le conviene.

Si algo no coincide, el informe vuelve al Jefe y no hay veredicto. **En su primer caso real lo devolvió:** una falla estaba exagerada, algo que «resistía» no resistía y había [casos inflados](docs/informes.md#lo-que-dijo-el-juez).

## Por qué son diferentes

No reemplazan a las otras herramientas: miran otra cosa.

| Herramienta | Qué hace muy bien | Qué agregan los simios |
|---|---|---|
| **Pruebas del proyecto** | Avisar si se rompe algo que ya funcionaba | Buscan lo que nadie pensó en probar, y miden si esas pruebas notarían un error |
| **Generadores de datos al azar** (*fuzzers*) | Millones de entradas contra una función | Entienden para qué sirve el programa y miran el resultado donde lo ve la persona |
| **Analizadores de código** | Reglas conocidas sobre todo el código, en segundos | Lo ejecutan: informan lo que de verdad pasó, no lo que podría pasar |
| **Escáneres de seguridad** | Vulnerabilidades conocidas | Miran también datos perdidos, números falsos y avisos que confunden |
| **Pruebas de caos** | Apagar servidores en sistemas grandes | Lo mismo en chico: un archivo ocupado, un corte al guardar |
| **Pedirle a una IA que revise el código** | Opinar rápido sobre lo que lee | Cada falla viene repetida, con sus pasos, y otro agente la revisa |

**Cuándo conviene otra cosa:** si buscas vulnerabilidades en un sistema publicado, contrata una prueba de penetración. Si necesitas correr en cada cambio de código, usa tus pruebas y un analizador: los simios tardan minutos y gastan de tu plan.

## Resultados

<img src="assets/resultados.svg" width="820" alt="El mismo ataque antes y después de arreglar: de 714 casos con falla a 2 en una app, y de 642 a 0 en otra">

Tres apps de escritorio en Python, todas con sus propias pruebas en verde antes del ataque:

| App | Casos | Fallas | Tiempo | Gasto | Hoy |
|---|---|---|---|---|---|
| Redacta documentos | 10.182 | 17 (4 críticas) | 13 min | 4 puntos | Arregladas las 17 |
| Lee documentos y arma un panel | 14.782 | 23 (2 críticas) | 12 min, y el Juez 15 | 5 puntos, sin contar al Juez | En arreglo |
| Respalda y restaura | 3.045 en la segunda vuelta | 7 en la primera (1 crítica) | sin medir | sin medir | Arregladas |

Los puntos son del límite de 5 horas del plan Pro, con Claude Opus 5.6. Tu programa puede dar otros números.

**Lee los [informes completos](docs/informes.md):** qué se encontró, qué alarmas resultaron falsas y qué no se miró. Los números están en [estadísticas](references/estadisticas.md).

### Lo que han encontrado
- **Un año mal escrito inventaba alertas.** Un documento decía 2016 en vez de 2026, y el panel comparó contra diez años vacíos.
- **Guardar borraba el trabajo.** Si el archivo estaba ocupado un instante, la pantalla quedaba en blanco y el siguiente guardado escribía ese vacío encima.
- **No se podía restaurar justo cuando hacía falta.** Antes de recuperar, el programa intentaba respaldar la base dañada.
- **Una corrección aparecía en otro documento** si dos archivos intercambiaban su nombre.
- **Las notas desaparecían.** Un archivo que no se podía leer se tomaba por vacío.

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
- **El Juez también gasta.** En los niveles chicos la revisión es corta y la hace el mismo agente; el informe lo dice.

El tope no es exacto: se mide entre pasos y sobre toda tu cuenta. El porcentaje se lee en la app de escritorio de Claude; en la terminal te pedirán el número de `/usage`.

## Cómo aprenden

Un error se comete una vez. No se acumulan notas: cada error se convierte en un patrón, una regla, un script o una prueba que lo impide.

- Las lecciones las anotan solos. Los cambios a sus reglas o scripts los aprueba una persona.
- Lo que anotan queda en tu equipo. La memoria nunca guarda nombres, datos ni código de los proyectos atacados.
- Una [autoprueba](scripts/autoprueba.py) con 130 casos ataca sus propias herramientas y revisa que la memoria no tenga errores repetidos.

**¿Aprendieron algo contigo que le serviría a cualquiera?** [Mándalo](CONTRIBUTING.md). Nada se envía solo; se compara con lo que ya se sabe y una persona lo aprueba.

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
| [`docs/patrones.md`](docs/patrones.md) | Los 32 patrones, explicados para personas |
| [`docs/informes.md`](docs/informes.md) | Informes de ataques reales, sin nombres |
| [`SKILL.md`](SKILL.md) | El ritual: niveles, jaula, matriz, cuándo parar y cómo aprender |
| [`references/evaluacion.md`](references/evaluacion.md) | Las 9 áreas, cómo se decide el resultado y qué toma de cada norma |
| [`references/juez.md`](references/juez.md) | Qué revisa el Juez y cuándo devuelve un informe |
| [`references/patrones.md`](references/patrones.md) · [`tropa.md`](references/tropa.md) · [`informe.md`](references/informe.md) | Lo que leen los simios: patrones, tareas y formato |
| [`references/aprendizajes.md`](references/aprendizajes.md) · [`estadisticas.md`](references/estadisticas.md) | Lo aprendido y lo medido |
| `scripts/jaula.py` · `rastros.py` | Hace la copia segura · Busca claves y datos de personas sin mostrarlos |
| `scripts/deformar.py` · `venenos.py` · `martillo.py` | Dañan archivos, dan textos venenosos y repiten cientos de veces |
| `scripts/mutar.py` · `accesible.js` | Mide si las pruebas notan un error · Mide accesibilidad en cada pantalla |
| `scripts/evaluar.py` | Resultado por área y expediente del Juez |
| `scripts/sellos.py` · `memoria.py` · `presupuesto.py` | Recuerda lo que resistió, lo aprendido y lo gastado |
| `scripts/autoprueba.py` | Los simios atacándose a sí mismos |

## Lo que no prometen

Ningún QA encuentra todo. «Cumple» y los sellos significan «resistió estos casos», no «es perfecto». El Juez es otro agente de Claude, no una entidad externa, y puede equivocarse en lo mismo. Todavía no miran [pagos, sesiones, servicios en la nube ni celulares](references/patrones.md#lo-que-aún-no-tiene-patrón) con un patrón propio.

---

Creado por Mauricio Alarcón Keilendt, con Claude.

Licencia [MIT](LICENSE): puedes usarlo, modificarlo y compartirlo, también en proyectos comerciales, si conservas el aviso de autoría. Se entrega sin garantía.
