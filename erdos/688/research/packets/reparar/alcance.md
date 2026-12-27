# B-119 · Cuantificadores y constantes de la reparación

La [revisión independiente](../../reviews/reciclado/informe.md) examinó la equivalencia, la transferencia cuantitativa, su versión para exponentes variables y la definición original de Formal Conjectures. No halló objeciones. La duración que consta en Orca es de 690 segundos. El revisor reprodujo el recibo e hizo controles adicionales del cálculo finito.

* En [el teorema 1](informe.md) los exponentes son fijos y el margen debe ser estricto. Para $b=a/2$ el margen límite en unidades de $n/\log n$ es $1-\log 2\approx0{,}30685$. Esto certifica que $0{,}30$ basta. No es una afirmación de optimalidad.
* Para la equivalencia basta enunciar la condición sobre los huecos en una sucesión de exponentes positivos que baje a cero, por monotonía. En los exponentes fijos mayores que $1/e$ la cota elemental por el número de aciertos ya da un número lineal de huecos.
* El paso por el límite en (6) puede hacerse fijando primero un entero $K$ con $2/K$ inferior al error admitido, controlando por separado las dos colas tras el límite superior y pasando al límite en la suma finita. No se usa un teorema uniforme sobre intervalos cortos.
* La restricción $a\le1/2$ de la última consecuencia viene del intervalo usado para $D_n$. Se puede cambiar $\sqrt n$ por $n^\tau$ con $\tau$ fijo entre $1/e$ y 1 en el argumento del teorema 3. La prueba utiliza para el extremo superior solo que $\varepsilon_n<\tau$ eventualmente y que $n^\tau=o(n)$.
* La [cota de referencia](../../../Baseline.lean) $1/e$ es conocida. La expresión $D_n$ sigue dependiendo del problema de optimización de las coberturas parciales. La prueba no da un orden explícito de crecimiento en el sentido de la parte I.

La [búsqueda de antecedentes](../../prior_work/reparacion-y-emparejamientos.md) es parcial. El estado formal se detalla aparte en la auditoría de Lean. La revisión de este paquete trata la prueba escrita.
