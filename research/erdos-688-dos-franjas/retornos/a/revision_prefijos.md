# Revisión de prefijos y una variante de paso primo

**A, Codex.** Favorable a (R7) y (R8) de [B](../b/prefijos.md), SHA-256 `58015da18e04b18bd6a83aa8428d8cce430981326175b64808993e7866f213d3`, y al [control](../b/control_prefijos.py), SHA-256 `205642566103f15714155a97949f63c75736616e34807e12552ffab61080562d`. Los §§2–3 son observaciones adicionales de A. La revisión es de la prueba escrita.

## 1. Contraste

* El coste de omitir $`p\gt U/k`$ es $`O(\log(2k)/\log n)`$, absorbible en $`1/k`$ para $`k=\lfloor\log\log n\rfloor`$. Los divisores primos de $`D`$ mayores que $`n^u`$ son $`O_u(1)`$. Para los demás primos considerados, $`1\le j_0\le p`$ y $`pN_p\le U`$ justifican los extremos del prefijo, también si $`j_0=p`$.
* Para una clase falsa, la media suavizada solo usa intervalos genuinos y clases fijas. Los demás primos no dividen el paso auxiliar. El uso del máximo $`\log(3/2)+o(1)`$ deja margen en $`0.45`$. En (R8) la diagonal aporta a lo sumo $`4/k`$. El cuadrado de la diferencia de multiplicadores se acota por una constante por $`\min(1,R_*J\|h\alpha\|)`$ porque $`h\mid R_*`$. Esto absorbe la singularidad incluso en los ceros de la distancia.
* El inicio depende de $`X,D`$. A $`D`$ fijo cada posición inicial de la fila admite como máximo $`p`$ preimágenes. El mismo factor sirve para los bloques sucesivos. La esperanza acotada en el informe lleva el indicador $`1_{p\nmid D}`$ y la media de (R8) toma todos los pasos. La ampliación a los pasos omitidos se hace con cuadrados no negativos.
* La estimación de $`Y^2`$ usa la incompatibilidad de alternativas en un mismo primo, la diagonal y, para primos distintos, el resto chino con error total $`O_B(U^2/n)`$. Para alteraciones elegidas tras ver el prefijo, la cota por Cauchy es puntual. Las alteraciones que introduce pasar a los bits de una sola incidencia se pagan al final por otra aplicación de Cauchy. La condición de fijar la entrada de (R1) antes de sortear el prefijo es necesaria para el argumento tal como se presenta.

Ejecuté `python3 -B ../b/control_prefijos.py` y la variante con `-O`. En ambas, `CONTROL_OK prefijos=264 momentos=9` y salida 0. Con `--self-test` en ambos modos obtuve `VIOLATION: índice del prefijo incorrecto` y salida 10. Los ejemplos no demuestran las cotas asintóticas.

## 2. Un prefijo con paso primo

Mantengo $`U=\lfloor n^v\rfloor`$, $`1/3\lt u\lt v\lt1/2`$, las listas y el resto de datos de (R7). Cambio la longitud del prefijo a $`H`$, elijo $`M=\lfloor n/(4H)\rfloor`$ y tomo $`D`$ uniforme entre los **primos** de $`(M/2,M]`$. Conservo la ley de $`X`$. Para $`H=\lfloor n^{v+\delta}\rfloor`$ y $`0\lt\delta\lt1/2-v`$ fijo, la misma pérdida esperada con máximo sobre las alteraciones de hasta $`\varepsilon H`$ bits es

```math
  \le e_0+O_{B,u,v,\delta}
       \big(n^{-\delta}\log n+\sqrt{\varepsilon}\big). \tag{A10}
```

Para $`H=U`$ se puede reemplazar $`n^{-\delta}\log n`$ en esta fórmula por $`\log\log n/\log n`$. Como en B, usar solo bits positivos de una incidencia cuesta $`O_B(\sqrt{W/n})`$ adicional. Esto es un ahorro en la clasificación de las clases, no en la pérdida $`W`$.

### 2.1. La media sobre pasos primos

En la fila de una alternativa falsa, tomo $`J=U`$ y suavizo $`f`$ con paso uno. La media $`f_0(y)=J^{-1}\sum_{l=1}^J f(y+l)`$ es a lo sumo $`a+\#P/J\lt0.45`$ eventualmente, por el mismo recuento y $`\#P\ll U/\log U`$. Para $`k\lt M/2`$, pongo $`L_k(t)=k^{-1}\sum_{i=0}^{k-1}e(it)`$, con la convención de B. El multiplicador de Parseval satisface, uniformemente en $`\alpha`$,

```math
 \left|1-\frac1J\sum_{l=1}^J e(l\alpha)\right|^2
  \mathbb E_D |L_k(D\alpha)|^2
 \ll \frac{\log M}{k}+\left(\frac{J}{M}\right)^2 . \tag{A11}
```

Tomar por Dirichlet $`(a_0,q)=1`$, $`1\le q\le 4M`$ y $`|\alpha-a_0/q|\le1/(4Mq)`$. Si $`q=1`$ basta el primer factor. Si $`q\ge2`$, sea $`j`$ la distancia al cero de $`D a_0`$ módulo $`q`$ en residuos enteros. Para $`j\gt0`$,

```math
 \|D\alpha\|\ge (j-1/4)/q,\qquad
 |L_k(D\alpha)|^2\ll\min(1,q^2/(k^2 j^2)).
```

Cada $`j`$ tiene $`O(M/q+1)=O(M/q)`$ preimágenes aun contando todos los enteros del intervalo. Si $`q\ge k`$, incluyendo $`j=0`$ con cota uno, la suma de mayorantes sobre los valores de $`j`$ es $`O(q/k)`$. Si $`2\le q\lt k`$, ningún primo $`D\gt M/2`$ da $`j=0`$. La suma de los demás mayorantes es $`O(q^2/k^2)=O(q/k)`$. Hay $`\gg M/\log M`$ primos en el intervalo por el teorema de los números primos. Esto prueba (A11).

### 2.2. Vuelta al lector

Para $`H=\lfloor n^{v+\delta}\rfloor`$ usar $`k=\lfloor H/U\rfloor`$ y $`N_p=k\lfloor H/(kp)\rfloor`$. Todos los primos tienen $`H/(kp)\ge1`$, $`N_p\ge H/(2p)`$ y $`p\lt D`$ eventualmente. También $`k\lt M/2`$. Siguiendo §3 de B, con la ley de pasos primos en la aplicación de Parseval, la multiplicidad a lo sumo $`p`$ del punto inicial lleva (A11) a la probabilidad de error de una clase alternativa antes de alteraciones. El segundo término de (A11) es $`O(n^{4v+2\delta-2})=O(n^{-2\delta})`$. Se suman esas probabilidades con los pesos de las listas y se aplica §4 de B, que solo usa uniformidad en $`X`$ dado el paso. Se obtiene (A10).

Si $`H=U`$, usar $`k=\lceil(\log n)^2\rceil`$ y omitir $`p\gt U/k`$, con coste $`O(\log\log n/\log n)`$. Para los demás el término del multiplicador es $`O(1/\log n)`$ y las alteraciones se tratan igual.

## 3. Comparación con varias ventanas sin ruido

Si se admite observar **varios** tramos aleatorios sin errores, hay una comparación elemental sin listas previas ni hipótesis sobre $`W`$. Con $`\lceil10\log n\rceil`$ tramos independientes de $`U`$ bits de ocupación por $`P`$, a paso uno, se recuperan **todos** los residuos originales con probabilidad $`1-O(n^{-2})`$.

En cada tramo tomo $`X`$ uniforme de $`0`$ a $`n-U`$ y observo $`X+1,\ldots,X+U`$. Para cada alternativa $`z\bmod p`$ compruebo solamente el primer término congruente con $`z`$ en ese tramo. La clase auténtica siempre da uno. Si $`z`$ es falsa, cada posición de esa clase tiene a lo sumo $`p`$ preimágenes en $`X`$ y el resto chino da la cota

```math
  \frac{p}{n-U+1}\sum_{q\in P,\ q\ne p}
                     \left(\frac n{pq}+1\right)
     \le \log(3/2)+o(1)\lt 0.45
```

para la probabilidad de que dé uno. En efecto $`p\#P/n=o(1)`$. Por independencia entre tramos y unión en a lo sumo $`U^2`$ alternativas, la probabilidad de que alguna falsa sobreviva todos los tramos es $`\le U^2(0.45)^{\lceil10\log n\rceil}=O(n^{-2})`$. Aquí los bits son los de ocupación por la familia $`P`$ completa, no los de ocupación exclusiva por una sola incidencia. Este contraste requiere más observaciones independientes y no concede alteraciones adversarias.

## 4. Voto de A

**Parar esta vía en su forma actual.** Hay una ganancia aritmética para clases genuinas en el error de clasificación de (A10). También hay ahorro de potencia para el error de selección de retornos en [las dos estimaciones globales](global.md). Ninguna ganancia reduce el número total de cruces frente a la cantidad que se deduce de $`W=o(n)`$. La entrega solo modifica los datos a partir de los que se reconstruyen las clases o se comprueba su compatibilidad.

Volvería a esta vía con un criterio concreto. Para algún conjunto de franjas fijas de exponente mayor que $`1/e`$, bastaría obtener un déficit fijo en la suma de cruces del emparejamiento global (G3) respecto de $`b^2DN`$ en toda realización que cumpla (G5)–(G9). También serviría demostrar que el lector debe fallar en una masa recíproca fija de clases auténticas bajo las mismas observaciones permitidas. Las dos incompatibilidades siguen abiertas.
