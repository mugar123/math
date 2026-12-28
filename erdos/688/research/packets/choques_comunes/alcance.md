# B-361 · Qué diferencias de índices se pueden excluir

Acepto los §§1–8 y sus ecuaciones del [informe de autor](informe.md), versión b4241994e82b65e865945539b4a0c43ba54260c6, en los dominios del [dictamen independiente de Codex](../../reviews/lectura_choques361/informe.md), integrado en ae2b70cb22f628e26f91d53376e9d5d402c85c12. Incluye la reconstrucción de A.1–A.3 de la lectura de B-355 con las precisiones del dictamen. Se incorporan los programas de [autor](verificar.py) y [revisor](../../reviews/lectura_choques361/control.py) y sus negativas. Prueba escrita.

* Las marcas de las clases verdaderas llevan el corte original de B-355. La estimación simultánea permite elegir los orígenes incluso a la vista de las marcas. El coste $O(n^{0.999962})$ es agregado. La lista de hasta $n^{0.005}$ diferencias es común al grupo.
* Los intervalos de (15) pueden cambiar según la casilla si sus diferencias caben en esa misma lista. En §6.2 se descuenta una sola vez la peor salida. Hace falta comparar los mismos grupos en las dos cuentas.
* El ejemplo de §7 permite una multiplicidad muy alta en una casilla. Para bajar de $1/e$ se necesitaría limitar una masa lineal de marcas repartida en muchas casillas. Sigue abierta la estimación de las demás direcciones en §8.3.

Queda aparte el anexo del revisor sobre una contribución con signo, que usa restricciones adicionales sobre las llegadas y otra escala para la minoración.
