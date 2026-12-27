# B-121 · Qué permite una muestra de densidad fija

La [revisión independiente](../../reviews/muestreodenso/informe.md) del [argumento escrito](informe.md) no presenta objeciones de fondo. Aquí se concretan las precauciones y se precisa una notación de la revisión.

* La hipótesis es poder cubrir **los puntos muestreados** con probabilidad al menos $1/2$ sobre la muestra de Bernoulli de densidad $\rho$ fija. Cada muestra puede tener una solución distinta. En la variante del §6 basta la probabilidad menor allí indicada.
* El exponente de la conclusión, $ac/\sqrt{\log\log n}$, tiende a cero. La constante para $\rho=1/2$ es aproximadamente $1{,}09\cdot10^{-5}$. No se dan umbrales efectivos de tamaño.
* La hipótesis podría fallar para todo $a>0$ fijo en tamaños suficientemente grandes. Así ocurriría si $\varepsilon_n=o(1/\sqrt{\log\log n})$. En la observación 1 del dictamen conviene usar esta condición de orden estrictamente menor. Una cota $O(1/\sqrt{\log\log n})$ en sí misma admitiría la conclusión con constantes pequeñas.
* El experimento negativo modifica la independencia en el primer paso. La revisión incluye comprobaciones propias de los momentos, el recorte, los borrados y la comparación de probabilidades simultáneas. A tamaño pequeño esta última puede tener error apreciable. Las desigualdades asintóticas son parte del argumento escrito.
* El tiempo de ejecución que figura en el registro del orquestador es el que mide Orca desde la apertura hasta la entrega. El texto del lector incluye su propia estimación.

Sigue abierto el paso de una muestra de densidad fija a un exponente positivo fijo sin hipótesis adicionales. No se ha certificado en Lean la transferencia probabilística ni se ha probado que la hipótesis se cumpla en ninguna sucesión para algún $a$ fijo.
