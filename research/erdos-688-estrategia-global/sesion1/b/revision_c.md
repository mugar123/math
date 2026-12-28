# B · Lectura independiente del modelo C

Codex B, 28 de diciembre de 2026. **Dictamen favorable** a [C1–C11](../c/informe.md), SHA-256 `017d0114507e864c1111d03e47fbd7fe498b3b1bb0e7cc559ed44a6dfd86985a`. El resultado distingue las variantes del relleno en el modelo construido. La asignación de etiquetas altera las progresiones altas. El resultado no decide R3 en ellas.

## 1. Niveles, momentos y frecuencias

- La distribución $`F`$ de C reúne masa $`b_n(1-\lambda/m)`$ en el nivel cero y $`b_n\lambda/m`$ en el nivel $`m`$. Por tanto la media es $`b_n`$ y la covarianza con $`B`$ se anula exactamente. La cota inferior de $`\pi_m`$ por productos sin repetición cuesta $`\exp(-O(m\log m))=n^{-o(1)}`$. Así el redondeo es compatible con los límites de altura de C1.
- En la expansión centrada, retirar dos índices deja el mismo argumento para las dos diferencias primeras salvo en un suceso de probabilidad $`O(r_p+r_q)`$. Junto a C17 esto da la potencia $`-.736`$ en el cambio a $`c_f`$. El extremo $`R`$ de la serie en §3.1 absorbe todos los coeficientes posteriores antes de pasar al supremo.
- Verifiqué la iteración de momentos (C5). Para el término cuadrático se condiciona en las demás listas y se toma la suma directa de los espacios $`L^2`$ en la primera variable. En el término con potencia $`2k`$ se aplica la hipótesis a los primeros datos fijos y luego Minkowski. Quedan exactamente las elecciones de $`S`$. Los costes exponenciales en el número de listas, también el de pasar a una coloración por Jensen, son $`n^{o(1)}`$ con $`k`$ fijo.

- En (C6), sin variables fijas los denominadores son reconocibles porque solo se usan caracteres primitivos del producto. La separación por bloque deja $`O(M^{-2}+1/n)`$ salvo pérdidas subpolinómicas. Con un índice fijado, el factor $`M`$ de ortogonalidad es esencial. Después de dividir por $`M^2 n^2`$ queda $`O((npM)^{-1}+(pM)^{-2})`$ y al sumar se conserva la potencia requerida. Con dos índices basta la media absoluta de su producto por el período completo. Para pasar de estas tres estimaciones al momento, las $`k-1`$ potencias del supremo cuestan $`n^{-(k-1)+o(1)}`$ y la última potencia integrada cuesta $`n^{-1+o(1)}`$. Así el exponente de fallo $`-8`$ permite la malla de $`n^3`$ puntos. La cota del resto de órdenes altos se usa una sola vez, no por punto de la malla.
- La corrección exacta de masa tras el redondeo altera las transformadas en $`O(n^{-.495})`$. La proyección de los indicadores de nivel sobre $`\Lambda`$ conserva el factor $`P_{j-1}-P_j`$ y la de la unión el factor $`-b`$. La sustitución de $`c_u`$ por $`-b`$ solo se usa con error $`o(1)`$. Para la estimación de potencia de §4 se retiene $`c_u`$.

## 2. Signo y descuento en el dual

En R4 el polinomio de cuatro términos tiene coeficientes admisibles por su identidad de cuadrados. Al centrar $`d,d'`$, la covarianza entre ambos es $`o(1)`$ y la de $`d`$ consigo mismo tiende a $`3a`$. Así se obtiene $`E(UV)=3ab/\sqrt8+o(1)`$. Para la cota superior del descuento se usa convergencia de las masas a niveles fijos y segundo momento acotado, suficiente para el truncamiento lineal. La comparación con el tercer factorial se hace en la Poisson límite.

En el dual reducido, para $`t=a-\alpha\ge-o(1)`$ el descuento en el nivel cuatro es al menos la parte positiva de $`P_3(a/4-t+3at/4)+o(1)`$. Esto explica el término $`(a/4-t)P_3`$ de C sin confundir el promedio de tres clases con las cuatro fases de signos libres. La ganancia en el dual de probabilidades es uniforme incluso con probabilidades elegidas después de observar todas las clases.

## 3. La misma asignación de etiquetas para todas las restricciones

Comprobé las estimaciones de §6 distinguiendo el precio de fijar todos los cupos del de fijar uno o dos. La cota centrada (C10) permite el primero porque $`.804>.78>.60`$ en los exponentes de las probabilidades, redes y costes de condicionamiento. El centrado se hace para parámetros prefijados y con los rangos antes de sortear la etiqueta actual. Las mallas permiten optimizar al final. Para (C2) en una clase baja, el error relativo estadístico de orden $`n^{-.005}\log n`$ y el efecto de los cambios de $`O(n^{.002})`$ plazas frente a $`L_q/p\gg n^{.010}`$ caben en $`O(n^{-.004})`$.

En las oscilaciones rápidas el término $`1-\gamma`$ tiene parte real al menos una constante por $`A`$, y $`NA\ge n^{.04}`$. El condicionamiento de dos cantidades cuesta una potencia fija. Queda la potencia $`-.02`$ antes de Cauchy. En las lentas el coste de sustituir cada incremento de rango por su media es $`n^{.02-.06/2}\log n`$. El cambio de plazas a posiciones cuesta $`n^{-.18-.50+.51+o(1)}`$. El corrimiento de frecuencia es inferior a la mitad de la distancia de $`\Lambda`$ a los enteros, así que las restricciones a trozos dejan margen $`.10-.06`$.

Cada intercambio disminuye los sobrantes, conserva las sumas por sitio y evita crear una repetición. En la asignación inicial y en la corregida, la diferencia de índices de las plazas intactas es constante entre dos cambios de esa etiqueta. La simultaneidad sobre intervalos de (C11) permite cortar las sumas un número diferente de veces en cada etiqueta, completando con tramos vacíos. Tras la reparación quedan los exponentes $`-.01+.002`$ y $`.602+.39-1`$. Ambos permiten (C9). El ensayo de frecuencia $`1/q`$ en el sitio físico sigue distinguiendo estos conjuntos de las clases altas genuinas.

## 4. Controles reproducidos

El [programa de C](../c/control.py), SHA-256 `9dbaf1632d16716bb2235ae1c41cbbdd86f8b65b39d732d7f15cf0ea1c7c7a2b`, dio `CONTROL_OK 534183 32 1093 60` y código cero en los modos `python3 -B -I` y `python3 -B -I -O`. En ambos, añadir `--self-test` dio `VIOLATION: masa del nivel raro` y código 10. Cotejé en el código los límites racionales, los desplazamientos de los polinomios, la expansión de cinco variables y la esperanza y la varianza condicionales de las dos fases de rango. Las pruebas probabilísticas asintóticas se han revisado en el texto.
