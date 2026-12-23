<div align="center">

<img src="assets/simio.svg" width="170" alt="Simio de QA con una lupa">

# Simios

**Una tropa de simios que intenta romper tu sistema antes de que lo haga una persona.**

Habilidad para [Claude Code](https://claude.com/claude-code) · [Historia](HISTORIA.md) · [Lo que han aprendido](references/aprendizajes.md) · [Estadísticas](references/estadisticas.md)

[![Versión](https://img.shields.io/github/v/release/keilendtmauricio-cpu/simios?label=versi%C3%B3n)](https://github.com/keilendtmauricio-cpu/simios/releases) [![Licencia](https://img.shields.io/github/license/keilendtmauricio-cpu/simios?label=licencia)](LICENSE)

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

```mermaid
flowchart TD
    A[Copia en la jaula] --> B[Mapa y matriz]
    B --> C{¿Tiene sello vigente?}
    C -- Sí --> D[Se deja en paz]
    C -- No --> E[Ataque]
    E --> F{¿Resistió?}
    F -- Sí --> G[Se sella]
    F -- No --> H[Barrido de la misma causa]
    H --> I[Informe]
    I --> J[Tú decides qué arreglar]
    J --> K[Arreglo con su prueba]
    K --> L[Mismo ataque: antes y después]
    L --> E
```

1. **La jaula.** Trabajan sobre una copia, sin tus claves ni tus datos reales. Es una copia, no un muro: antes de ejecutar algo revisan si el programa toca servicios o carpetas de fuera.
2. **La matriz.** Cruzan cada entrada del sistema con los [patrones de falla](references/patrones.md) ya conocidos. Se piensa todo antes, para encontrarlo en una pasada.
3. **El ataque.** Scripts con cientos o miles de casos, siempre con un caso de control que debe salir bien.
4. **El informe.** Solo fallas repetidas, ordenadas por daño, y también lo que no se atacó.
5. **El arreglo, si tú lo pides.** Cada falla deja una prueba que falla con el código anterior. Luego se repite el mismo ataque y se compara.

## Lo que ya está bueno se deja en paz

Cuando algo resiste, recibe un **sello** con la huella de los archivos de los que depende. Mientras esos archivos no cambien, los simios no lo vuelven a atacar. Si cambia uno, vence solo ese sello.

El ataque termina cuando la matriz está cerrada y no aparecen causas nuevas. Para seguir hace falta una hipótesis nueva; «por si acaso» no cuenta. `kingkong` ignora los sellos, para comprobar que no estén tapando nada.

## Cómo aprenden

Un error se comete una vez. No se acumulan notas: cada error se convierte en algo que lo impide.

```mermaid
flowchart LR
    A[Error de los simios] --> B{¿Ya está en la memoria?}
    B -- No --> C[Lección viva]
    B -- Volvió a pasar --> D[Se refuerza lo que debía impedirlo]
    C --> E[Se convierte en patrón, regla, script o prueba]
    D --> E
    E --> F[Sale de las vivas]
```

- Las lecciones las anotan solos. Los cambios a sus reglas o scripts los aprueba una persona.
- La memoria nunca guarda nombres, datos ni código de los proyectos atacados.
- Una [autoprueba](scripts/autoprueba.py) revisa los scripts y que la memoria no tenga errores repetidos ni apunte a algo que no existe.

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
| `scripts/presupuesto.py` | Avisa, controla y anota el gasto, y si el arreglo sirvió |
| `scripts/autoprueba.py` | Los simios atacándose a sí mismos |

## Lo que no prometen

Ningún QA encuentra todo. Los simios dicen qué atacaron y qué no, y un sello significa «resistió estos casos», no «es perfecto».

---

Creado por Mauricio Alarcón Keilendt, con Claude.

Licencia [MIT](LICENSE): puedes usarlo, modificarlo y compartirlo, también en proyectos comerciales, si conservas el aviso de autoría. Se entrega sin garantía.
