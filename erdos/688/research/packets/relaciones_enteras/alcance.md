# B-376 · Dos órdenes de ventanas y cancelaciones simultáneas

Se aceptan como prueba escrita los §§1–7 y (1)–(15) del [informe de autor](informe.md), versión 250ec5d821c7b975eda6e054e4c58ac093f50904. En §8 se toman progresiones de índices consecutivos con su paso original y la franja diádica completa para hacer tender $m/L$ a infinito. El [dictamen independiente de Codex](../../reviews/lectura_relaciones376/informe.md) explica las precisiones y el alcance. Se reprodujeron el [programa de autor](verificar.py), el [contraste del lector](../../reviews/lectura_relaciones376/control.py) y los fallos intencionados.

* Para $1/2<a<b<1$ se prueban sumas de transformadas en ventanas de longitud exacta $r\le M^{1-b}/\log^6 M$, en dos órdenes por partición fijados antes de conocer el soporte. Las particiones se eligen como en §4. La misma ley de cada primo debe servir para todos los ensayos. El mínimo difiere de la ocupación mínima de las clases completas en $O(1/\log M)$. Se recupera una clase casi entera por primo. Para $r\le M^{1-b-\varepsilon}$ bastan un número acotado de órdenes y la variante del §5 da un error que decrece como una potencia.
* En §6 se reemplazan las pruebas de frecuencias bajas por una sola suma ponderada en cada nodo de una malla común. Se recupera el coste en media recíproca. No se afirma entonces que cada primo tenga una clase casi llena.
* Los cubos de §7 dan relaciones de altura uno y soporte casi completo para diferencias de varios órdenes **positivos** a la vez, mientras la unión ocupa una fracción positiva. El orden cero y el recuento de relaciones requieren análisis aparte.

Queda separado el anexo A del lector. La reconstrucción no excluye que los soportes de todas las leyes juntas tengan densidad decreciente. No se ha reducido $1/e$.
