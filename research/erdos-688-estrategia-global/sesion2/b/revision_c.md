# B · Lectura de las restricciones aritméticas de C

28 de diciembre de 2026. **Dictamen favorable** a (C1)–(C12) de [C](../c/informe.md), SHA-256 `78ae5f63397c55de990b7e4e972b38169946db1dbc770a81704ea6285e0c6423`, y al [control](../c/control.py), SHA-256 `5bba8ee0a9904a8eb8c2649f34358bb9527844674755b4bc739f0c682d098f12`. La estimación próxima a cero de (C1b) es compartida con B. En esta parte contrasté la demostración de C por comparación con todas las clases, distinta del cálculo de extremos de (B9).

## 1. Comprobaciones

- Para (C1), si $`qh`$ se anula módulo el denominador $`t\ge2`$ de una aproximación reducida de la frecuencia, $`t=q`$ necesariamente. La contribución extrema es como máximo $`K=n/Q\le Q`$ en cada bloque antes de normalizar. En (C1b), al igualar longitudes, queda un error máximo de una posición por clase. El diámetro $`O(q\|\theta\|)`$ de las fases iniciales cancela el denominador geométrico. Esto fundamenta la versión centrada incluso en un arco que contiene cero.
- En (C2) la suma por fila de los términos singulares se estima por distancias ordenadas. En (C3), la energía del propio grado en las frecuencias escogidas es $`O(Mn^{-.80}\log^2n)`$, pues $`\|\lambda\|\ge n^{-.39}`$. La de $`G`$ se estima por dualidad con (C2) y Cauchy con el peso $`G\le D`$.
- En (C4) las dos cuentas de cardinalidad para la parte lineal y los primos de gran energía dan respectivamente $`n^{.399}`$ y $`2n^{.3995}`$. El resto cuesta $`O(n^{.009-.0095})`$. Los márgenes permiten los factores logarítmicos.

- En (C5) el desplazamiento del carácter lleva $`j`$ a $`j-c_p`$ en el núcleo. El peso de ese coeficiente es la fracción de la intersección exigida, siempre no negativa. Convolucionar la mayorante $`2u-f_p`$ solo una vez, manteniendo el factor exterior $`|r_p|`$, da la ganancia de (C6) incluso cuando $`w`$ decrece lentamente. Una progresión con paso no nulo conserva al menos la mitad de los elementos tras cada desplazamiento hasta casi la mitad de su longitud duplicada. Si la longitud duplicada alcanza $`p`$ se usa el grupo completo. El paso a (C7) es válido para los logaritmos reales simetrizados.
- En (C8) el término de la diagonal cuesta $`n^{.78+.20-1}=n^{-.02}`$. El resto admite también pesos complejos con módulo a lo sumo $`G`$ al usar valores absolutos. Para (C9) el grado del polinomio es menor que $`n^{.20}`$ eventualmente en la rama que lo usa, y una diferencia entre dos raíces del intervalo no puede tener dos divisores primos mayores que $`\sqrt n`$. En (C10) la energía de las altas retiradas se carga a su masa recíproca mediante la diferencia binaria de las uniones.
- En (C11) los primos que dividen todos los coeficientes del polinomio son $`O(B)`$ al mirar un coeficiente no nulo. Sobre las raíces enteras, el coste al incluir todos los primos bajos es a lo sumo $`O(n^{.39+.60-1})`$. La corrección de la media del logaritmo local deja una diferencia centrada, permitiendo usar de nuevo el Gram. En (C12) la frontera $`.39+2(.20-.395)=0`$ exige efectivamente el ahorro que se obtiene con $`\#H\ll n^{.60}/\log n`$.


## 2. Aplicación a (B7)

La prueba de (C12) permite imponer en (B8), con coste $`o(1)`$ incluso en valor absoluto, $`F(x)\ne0`$, $`D_*(x)\gt R`$ y $`D(x)\le n^{.395}`$ para todo $`F,B,R`$ bajo los cuantificadores de C. Basta usar en (C8) el módulo $`G`$ multiplicado por el conjugado de la fase de $`W`$ en los sitios descartados y usar que $`\|u\|_*`$ está acotada. Las otras dos retiradas utilizan la suma de módulos de los coeficientes o la norma dos de la onda, ambas disponibles en B. Tras estos filtros todavía vale (B11) porque se pueden anular sus multiplicadores en todos los sitios descartados. La conjunción no implica que la suma residual sea pequeña.

## 3. Reproducción

Ejecuté el control de C con y sin `-O`. En ambas ejecuciones ordinarias dio `CONTROL_OK 50352 7140 62 6` y código cero. En los dos modos con `--self-test` dio `VIOLATION: núcleo desplazado C5` y código diez. Verifiqué que el primo de contenido aparece en el cálculo de las raíces y que la mutación omite el desplazamiento que identifica el índice del núcleo. Estos controles comprueban igualdades finitas concretas.
