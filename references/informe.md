# Formato del informe

Lenguaje simple, sin jerga. Primero lo que importa.

## Resumen
Tres líneas: el veredicto que da `evaluar.py areas`, cuántas fallas por gravedad, cuántos casos se corrieron. Al final, el tiempo, el modelo y lo gastado contra el tope.

## Evaluación por área
La tabla de `evaluar.py areas`, tal cual, con la línea del Juez. Después, una frase por cada área que no cumple o no se evaluó: qué significa para la persona.

## Para decidir
Lo único que la persona tiene que mirar. Una fila por causa, a lo más cinco; el resto se resume en una línea.

| Causa | Qué se pierde | Fallas que resuelve | Recomendación |
|---|---|---|---|

Recomendación: «arreglar ahora», «puede esperar» o «dejar así», con su motivo.

## Fallas
Ordenadas por gravedad:
- **Crítica**: en el uso normal pierde o daña algo ya guardado, o entrega resultados falsos sin avisar.
- **Alta**: se cae o bloquea una función principal, pierde lo escrito que aún no se guardaba, o daña datos solo si además falla el equipo (un corte, el disco).
- **Media**: molesta, confunde o demora, y hay otra forma de lograrlo.
- **Baja**: detalle visual o de texto, o algo muy difícil que ocurra.

Si una falla solo pasa en ciertas condiciones, el informe las dice.

Cada hallazgo:

### [Gravedad] Título en una frase
- **Patrón:** uno solo, según «Cuál es»
- **Qué pasa:** 
- **Cómo repetirlo:** pasos o comando exacto, con su semilla si la hay
- **Se esperaba:** 
- **Evidencia:** mensaje, archivo o captura
- **Causa probable:** `archivo:línea`, o "no determinada"

## Sospechas
Lo que ocurrió una vez y no se pudo repetir.

## Lo que dijo el Juez
Qué repitió, en qué no estuvo de acuerdo y cómo quedó. Si fue una revisión corta, se dice que no es independiente.

## Cobertura
La matriz: entradas contra patrones, con «resistió», «falló», «sellado» (fecha), «pendiente» (no alcanzó el tope) o «no aplica».

## No atacado
Qué quedó fuera y por qué.

## Arreglado después
Se agrega cuando se arregla: qué fallas, cuántas pruebas nuevas, y los casos con falla antes y después del mismo ataque. También lo que quedó sin explicar.
