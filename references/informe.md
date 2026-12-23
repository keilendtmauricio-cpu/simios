# Formato del informe

Lenguaje simple, sin jerga. Primero lo que importa.

## Resumen
Tres líneas: veredicto (se puede entregar / no se puede entregar), cuántas fallas por gravedad, cuántos casos se corrieron. Al final, el tiempo, el modelo y lo gastado contra el tope.

## Para decidir
Lo único que la persona tiene que mirar. Una fila por causa, a lo más cinco; el resto se resume en una línea.

| Causa | Qué se pierde | Fallas que resuelve | Recomendación |
|---|---|---|---|

Recomendación: «arreglar ahora», «puede esperar» o «dejar así», con su motivo.

## Fallas
Ordenadas por gravedad:
- **Crítica**: pierde o daña datos, o entrega resultados falsos.
- **Alta**: se cae o bloquea una función principal.
- **Media**: molesta o confunde, tiene rodeo.
- **Baja**: detalle visual o de texto.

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

## Cobertura
La matriz: entradas contra patrones, con «resistió», «falló», «sellado» (fecha), «pendiente» (no alcanzó el tope) o «no aplica».

## No atacado
Qué quedó fuera y por qué.

## Arreglado después
Se agrega cuando se arregla: qué fallas, cuántas pruebas nuevas, y los casos con falla antes y después del mismo ataque. También lo que quedó sin explicar.
