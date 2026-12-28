# Revisión independiente de B

28 de diciembre de 2026. **Dictamen favorable al argumento condicional y al control negativo.** Revisé [el informe](../b/informe.md) con SHA-256 `67e9928e1197f46adc6f78d9a0b77f819a1fab54adc59fb515343b4308b7ffdc` y [el control](../b/control.py) con SHA-256 `6e53a16a1810016900ebe3398a9b8c4aed8e2f79165d9994e9cb0f1283f2b7fc`. El resultado no prueba la desigualdad uniforme (B5), que el propio §6 refuta sin restringir las máscaras de entrada.

## Peso, signos y truncamiento

1. En (B1) la comparación con el grado tiene el sentido correcto. Al retirar un módulo se deja su factor igual a uno. En los restantes, la perturbación uniforme al retirar frecuencias es a lo sumo $`(p/T)\sum_j |u_{p,j}|^2\le K/T`$. Por ello $`\beta f_p\le1/4+o(1)`$. Cauchy sobre la primera retirada y el mismo argumento cuadrático sobre la segunda dan $`2/\sqrt K+2/T\le ab/8`$ en (B2).
2. La raíz cuadrada se toma en un intervalo positivo compacto independiente de $`n`$. Su varianza es $`O(1/p)`$ por comparación con uno. En el círculo complejo de radio dos, el término lineal del octavo momento tiene media cero, y para el resto basta esa varianza y la cota uniforme. La suma geométrica de las cotas de los coeficientes aporta $`2^{-m}C_1`$ a la cola en norma ocho. Aplicar Hölder a la diferencia de cuadrados confirma (B3) para un solo $`m`$ uniforme. El argumento requiere aceptar constantes fijas potencialmente enormes.

3. En (B4), Taylor alrededor de cero da un resto con media de su módulo $`O(1/p)`$ incluso donde $`|f_p|`$ no tiende a cero. La suma de recíprocos de primos de la franja está acotada, de manera que multiplicar los factores de frecuencia cero cuesta $`O(1)`$. Para $`r=4`$ se extraen a lo sumo ocho factores por módulo. Esto acredita la cota $`O(1/d)`$ sin crecer con $`n`$ y el tope de $`8m`$ primos distintos.

## Cuándo se obtiene un margen

La comparación del Gram con la identidad se aplica a la constante y los caracteres de un solo primo. Los otros caracteres se controlan mediante la hipótesis (B5), indispensable incluso en la frecuencia cero. Así, la cota $`3/8+o(1)`$ sale de $`1/8+1/4`$, y la pérdida suplementaria por $`g_M`$ es $`\sqrt{E g^4}/M\le1/8`$. Por tanto la norma ponderada de $`\beta U+g_M`$ es como máximo $`1+\sqrt{a+o(1)}(1/2+o(1))\lt2`$. El coste de la media añadida es menor que $`2/J`$. Esto deja el margen $`4/J-o(1)`$ anunciado.

El punto delicado es que $`Y`$ puede ser menor que uno en una posición ocupada. Se aplica $`Yd_0-h\le d_0`$ allí y la pérdida $`h(d_0-1)`$ donde la posición está libre. Es válida la transferencia al exceso. Para la **familia inicial** esto no acredita el mínimo de R1. Para la **subfamilia** de D10 sí, por la asignación de un dueño por sitio y la selección independiente de etiquetas. Respecto a los sitios del dueño, la unión seleccionada difiere a lo sumo en los de grado inicial al menos dos, de masa $`\le w`$.

La esperanza del relleno provisional es $`h`$ por cancelación de $`1-\theta U`$. Su varianza espectral y la de $`Y'`$ se estiman separadamente por independencia en los dueños. El cociente $`h/(1-\theta U)`$ está en $`[0,1]`$ y el paso $`q`$ permuta cada rejilla de $`\Lambda`$. Sumando las normas cuadráticas tras gran criba se paga $`O((n^{.5}+n^{.78})n/n^2)=O(n^{-.22})`$. Esto permite escoger una misma subfamilia que funciona en masa y proyección.

## Las dos comprobaciones adversas

* Para (B8), al completar las rejillas sin el cero cada diferencia tiene multiplicidad $`dp/\mathop{\mathrm{mcm}}(d,p)`$. El soporte compuesto con numerador unidad impide una frecuencia común con denominador primo incluso si $`p\mid d`$. El coste es $`O(p/(nd))`$ por cada $`p,d`$ tras el cuadrado de (B4). Para $`k=2`$ y $`p\mid d`$ la suma sin cuadrar cuesta $`O(n^{.39}\log n/n)`$ por salida, de norma dos $`O(n^{-.22}\log n)`$. Si falla (B5), por la cantidad fija de órdenes se puede escoger una línea y un orden en una subsucesión. Confirmo (B9). Los traslados independientes conservan el producto y los truncamientos como funciones en el producto de grupos trasladado. Ortogonalidad justifica la igualdad en esperanza, sin dar una cota para la máscara real.

* Para el ejemplo centrado en uno, la identidad de los redondeos se obtiene contando por separado el propio centro. El intervalo de la parte entera de $`(n-1)/(pq)`$ tiene $`O(n/(pQ))`$ valores y no incluye cero para $`n`$ grande. En cada valor el tramo de fracción menor que $`1/\log^2 n`$ cuesta $`O(1+pQ^2/(n\log^2 n))`$ enteros. Al sumar queda $`o(Q/\log n)`$, uniformemente. Así todos los $`f_p(1)`$ son negativos y en el bloque superior $`-f_p(1)\gg n^{-.01}/\log^3 n`$. El término de orden $`m`$ en ese punto basta para la divergencia del cuarto momento. Este contraejemplo es relevante para (B5), cuyo fracaso por sí mismo no refuta el peso.

Reproduje el control con Python ordinario y con $`-O`$ en cuatro modos. En ejecución normal devuelve código cero e imprime `CONTROL_OK 105 49 26`. Con `--self-test` devuelve código diez y señala `VIOLATION: traslados de caracteres`. Comprueba el transporte y la identidad de traslados en un ejemplo finito. No sustituye a la prueba asintótica.

## Adición de A · Recortar antes de comparar

Conservo los factores $`A_p`$, las constantes $`\beta,K,T`$ y los símbolos de B. Elijo $`C_0`$ como en (B3), aumentando si hace falta para que $`\mathbb E A^4\le C_0`$, lo que ya resulta de la estimación de $`F(1)`$ en norma ocho. **Fijo primero $`M=8\sqrt{C_0+2}`$ y solo después hago variar $`m`$.** Pongo $`P_M(u)=\min(M,u)`$ en los reales no negativos.

### 1. Aproximación uniforme en el intervalo físico

Para cualquier máscara de B, sin (B5), se cumple

```math
 \|P_M(F_m^2)-P_M(A)\|_{L^2(E)}
       \ll 2^{-m/2}+M/m. \tag{AB1}
```

En efecto, sea $`S=\sum_p f_p`$, $`T_2=\sum_p f_p^2`$ en el intervalo. Ambos tienen norma dos acotada. Para $`S`$ basta el Gram de B. Para $`T_2`$ se extrae su término constante $`\sum_p E_p f_p^2\le2`$, y el resto tiene frecuencias en $`\Lambda`$ con suma de cuadrados acotada por $`\sum_p E_p f_p^4\le 2T^2`$. Taylor da uniformemente para $`|t|=2`$

```math
 \mu_p+t y_p(x)=1-\tfrac12\beta t f_p(x)
                  +O(f_p(x)^2+E_p f_p^2).
```

Usar $`|1+z|^2\le \exp(2\Re z+|z|^2)`$ en cada factor. Así $`\rho(x)=\max_{|t|=2}|F(t,x)|^2`$ satisface $`\log_+\rho\ll1+|S|+T_2`$. La proporción con $`\rho>2^{m/2}`$ es $`O(1/m^2)`$. En el resto, Cauchy sobre ese círculo da $`|F_m-F(1)|\le 2^{-m}\sqrt\rho`$ y $`|F_m^2-A|\le3\cdot 2^{-m}\rho`$. Aplicar el recorte 1-Lipschitz allí y la cota $`M`$ en el conjunto excepcional prueba (AB1).

En el ejemplo centrado de B, $`\sum_p E_p f_p^2=o(1)`$ implica $`S,T_2=o_{L^2}(1)`$ por el mismo argumento. La expansión anterior y $`\sum_p|(\mu_p+t y_p)-1|^2\ll T_2+\sum_p E_p f_p^2`$ muestran que $`F(t,x)=1+o(1)`$ uniformemente en el círculo fuera de un conjunto de proporción $`o(1)`$. Para verlo, allí cada incremento respecto de uno es pequeño y la suma de sus logaritmos es la suma de los incrementos más un error acotado por la suma de sus cuadrados en módulo. Por Cauchy esto vale para $`F_m`$ incluso con $`m`$ fijo. Así los pesos recortados de ambos lados tienden a uno en norma dos. La obstrucción del §6 de B desaparece después del recorte.

### 2. Diagonal para productos de módulo uno en todos los órdenes

Uso la notación $`\mathcal I,\mathcal P`$ de [D11](../d/fases.md), **con los perfiles de B tras sus dos retiradas**. Para $`r`$ real acotado, sea $`B_r=A^{ir}=\prod_p A_p^{ir}`$. Trasladar cada $`f_p`$ independientemente por una clase uniforme $`\sigma_p`$ en su grupo da un perfil $`B_r^\sigma`$. Se tiene, uniformemente en los datos previos,

```math
 \mathbb E_\sigma\|(\mathcal I-\mathcal P)B_r^\sigma\|_2^2
       \ll n^{-.22}.
 \tag{AB2}
```

Por Taylor en $`A_p\ge1/2`$, un coeficiente no constante del factor $`A_p^{ir}`$ cuesta a lo sumo $`|r|\beta T/p+O(E_p f_p^2)\le C/p`$. El constante tiene módulo a lo sumo uno. Por tanto el coeficiente del carácter $`h/d`$ reducido tiene módulo a lo sumo $`C^{\omega(d)}/d`$, **sin restringir el orden**. El error conjunto de la constante y los primos individuales tiene norma $`O(n^{-.22}\log n)`$ por el Gram y la norma uno en $`L^2(\mathcal T)`$ del producto. En los denominadores compuestos se anulan todos los términos cruzados al promediar en $`\sigma`$. La cuenta de (B8), con ambas clases de salidas, cuesta en total

```math
 \ll \frac{1+\sum_{p\in P}p}{n}
           \prod_{p\in P}(1+C^2/p)\ll n^{-.22}.
```

El producto queda acotado por $`\exp(C^2\sum 1/p)`$. Para este argumento ambos cortes de B importan. La cota del módulo de cada fase por uno no implica el presupuesto por primo de sus coeficientes.

### 3. Aplicación al peso recortado

Para $`H_M=P_M(A)`$ se deduce

```math
 \mathbb E_\sigma\|(\mathcal I-\mathcal P)H_M^\sigma\|_2^2=o(1)
 \quad\text{para }M\text{ fijo}.
 \tag{AB3}
```

En efecto, $`R=\log A`$ tiene norma dos acotada tanto en el producto como en el intervalo físico, para todos los traslados, por la cuenta de medias y Gram de [D, §4](../d/fases.md). En este caso $`|f_p|\le T`$ y se usan constantes que pueden depender también de $`T`$. Para $`B>0`$ grande, extender $`u\mapsto\min(M,e^u)`$ desde $`[-B,B]`$ a una función periódica continua en $`[-2B,2B]`$ con valores en $`[0,M]`$, interpolando linealmente hasta cero en ambos extremos. Las medias de Fejér dan una aproximación uniforme por un número fijo de frecuencias con la misma cota de módulo. En efecto el núcleo es no negativo de integral uno y su integral fuera de cualquier entorno del cero tiende a cero por la cota geométrica. Basta uniformidad continua de la función periódica.

Al evaluar en $`R`$, el coste adicional de salir del intervalo de aproximación es $`O(M/B)`$ en cada norma dos por Chebyshev. Fijada la precisión, tomar $`B`$ y el número de frecuencias antes de $`n`$. Gran criba y Parseval pagan el error de aproximación en ambos análisis, y (AB2) paga la diferencia en la suma finita. Haciendo luego arbitraria la precisión se obtiene (AB3). Esta comparación se refiere al producto **después** de recortarlo. No da la potencia de (AB2) para ese recorte.

En una máscara real bastaría $`\|(\mathcal I-\mathcal P)H_M\|_2\le1/4`$ sin trasladar. En efecto $`\|A-H_M\|_{L^2(\mathcal T)}\le1/8`$ por el cuarto momento en el producto. Su media física es entonces a lo sumo $`1+3/8`$, y la distancia de sus coeficientes físicos en $`\Lambda`$ a $`-\beta v`$ en norma dos es a lo sumo $`3/8`$.

Se aplica por tanto (B7), incluso dejando margen para el error de (AB1) con $`m`$ fijo suficientemente grande. La elección real de los perfiles de $`U`$ está ligada a la máscara. Trasladarlos sin trasladar la máscara rompe la identificación de sus coeficientes. **La estimación en esperanza no resuelve ese caso.**

**Voto.** Continuaría únicamente con una prueba de viabilidad del transporte de D11 o de (AB2) en las fases **sin sortear**, para perfiles de máscaras genuinas que no superen ya el test de peso inicial. La comparación de módulo uno evita la divergencia puntual del ejemplo centrado. Exigiría una reducción cuantitativa del término cruzado frente al umbral de D11, o una condición de fase que la implique y se haya demostrado necesaria para todas las máscaras críticas. Si el primer paso solo mejora la diagonal, supone independencia de los perfiles observados o vuelve al cuarto momento físico previo al recorte, cerraría la vía. La mejora de $`1/e`$ sigue abierta.
