# B · Lectura de la familia común de D y alcance del umbral espectral

28 de diciembre de 2026. **Dictamen favorable** a D14–D19 de [D](../d/informe.md), SHA-256 `70afc370b7eca326d55988690c1eba5b28ab21836e3612d5e6b3abd20bff78e3`. El argumento requiere que se niegue el antecedente de D11, distingue correctamente las dos rejillas de frecuencias y conserva una familia común antes del borrado. Como comprobación adicional, abajo muestro por qué descartaría una prueba de D11 basada solo en la cardinalidad de los armónicos de (D19).

## 1. Comprobaciones

- De (B7) con $`M`$ suficientemente grande sale $`|EGW|`$ separado de cero. Para (D14) interesa rotar la onda con el signo que haga **negativa** la correlación con $`G`$. La simetría de $`\Lambda`$ mantiene el soporte al tomar la parte real. Rescalar por una constante fija permite las dos cotas cuadráticas.
- En (D15), $`d_q^2\le E_q(W^2/D)E_q(1/D)\le e_q`$. Al retirar la zona alta de masa $`\log(.60/v)=\kappa^2/64`$ se pierde como máximo $`\kappa/8+o(1)`$. La cota conjunta de los dos descartes por Markov es $`\sqrt{2/T}=\kappa/8`$. Tras el corte $`d_q\lt \kappa/8`$ y el error geométrico aún queda más de $`\kappa/2`$. La segunda aplicación de Cauchy da masa al menos $`\kappa^2/4`$.
- En (D16) las contribuciones de $`1/D`$ y $`1-1/D`$ cuestan cada una como máximo $`\kappa/128`$. Retirar $`E_q W`$ y la media global cuesta a lo sumo otras dos veces esa cantidad, de modo que queda al menos $`3\kappa/32`$. El recorte real indicado también funciona.

- En (D18) se puede tomar el representante de la frecuencia entre $`-1/2`$ y $`1/2`$. El paso geométrico cerca de cero es válido con el valor absoluto **dentro** de la suma sobre $`q`$. La comparación con la constante en (B9) usa la misma estimación por clase. Para las demás frecuencias, la aproximación de Dirichlet con denominador a lo sumo $`4Q`$ no puede tener denominador uno cuando $`\|\theta\|\gt 1/(4Q)`$.
- En (D17), $`s\partial_sY_s=W e^{isW}-(e^{isW}-1)/(is)`$ tiene norma dos a lo sumo dos. El coste de tomar el supremo es $`O(\log n)`$, pues $`w\ge1/n`$ si es positivo. Con $`\varepsilon=.60-v`$, el exponente en la cota integrada es $`v-1+(.80+\varepsilon)/2=-\varepsilon/2`$. La pérdida en primos es uniforme en $`\Gamma`$, pero la familia de primos tras la pérdida puede variar con $`\Gamma`$. La media con signo y (D18) prueban (D19).

## 2. Contraste independiente del número de armónicos

La consecuencia (D19) se puede superar incluso en casi toda la rejilla, si se conservan solo las cotas de tamaño y el soporte de la onda. Se construye una onda baja **auxiliar** $`W`$ con $`EW^2\le1`$, suma de cuadrados de coeficientes a lo sumo uno y hasta $`|c_{j/p}|\le1/p`$, y una constante $`c\gt 0`$ tales que simultáneamente para $`0\lt s\le1`$ y toda $`|\Gamma|\le cn`$

```math
 \sum_{k\notin\Gamma}|\widehat Y_s(k/n)|\ge c s\sqrt n,\qquad
 Y_s=(\exp(isW)-1)/(is)-W.
 \tag{B12}
```

En particular, sirve para todo $`n^{-.09}\le s\le1`$ con margen de potencia sobre (D19), porque $`1-v\lt .401`$. No se traslada ningún perfil de una máscara. Es una prueba de discriminación del criterio de tamaño aislado. No se obtiene (D14) ni (D17) de esta construcción.


**Prueba de (B12).** Uso el promedio $`\mathbf E`$ sobre las posibles elecciones de signos independientes $`\pm1`$ para fijar una onda. Para $`1\le j\le(p-1)/2`$ asignar al coseno y al seno de $`2\pi jx/p`$ coeficientes reales $`\sqrt2\,\epsilon_{p,j}/p`$ y $`\sqrt2\,\epsilon'_{p,j}/p`$ respectivamente. Sea $`X(x)`$ la suma. En notación compleja todos sus coeficientes tienen módulo $`1/p`$, así que su energía tiende a $`a`$ y su norma cuadrática en el intervalo también por el Gram. Escribir $`X(x)=\sum_i \epsilon_i b_i(x)`$ agrupando ambos tipos de signos. La covarianza es

```math
 K(x-y)=\mathbf E[X(x)X(y)]
   =\sum_p \frac{p1_{p\mid x-y}-1}{p^2}.
```

Así $`K(0)=\sigma^2=\sum_p(p-1)/p^2\to a`$ y $`K(h)=O(n^{-.368})`$ para $`0\lt |h|\lt n`$, pues a lo sumo dos primos bajos dividen $`h`$. Para $`F=X^2-\sigma^2`$, emparejando los cuatro signos,

```math
 C(x,y)=\mathbf E F(x)F(y)
       =2K(x-y)^2-2\sum_i b_i(x)^2 b_i(y)^2 .
```

La última suma es $`O(n^{-.736})`$ porque $`\max_i b_i(x)^2\le2n^{-.736}`$ y $`\sum_i b_i(y)^2=\sigma^2`$. Luego $`C(x,x)=2\sigma^4+o(1)`$ uniformemente, mientras que los otros términos son $`O(n^{-.736})`$.


Sea $`A_k=\widehat F(k/n)`$. Para los desplazamientos cíclicos $`h\bmod n`$ poner $`B_h=n^{-1}\sum_x C(x,x-h)`$ tomando el segundo punto en $`[1,n]`$. Por Parseval,

```math
 \sum_{k=0}^{n-1}(\mathbf E |A_k|^2)^2
 =n^{-1}\sum_{h\bmod n}|B_h|^2
 \ll 1/n+n^{-1.472}\ll 1/n.
```

Cada $`A_k`$ es un polinomio de grado a lo sumo dos en los signos. Para todo polinomio complejo multilineal $`P`$ de grado $`d`$ en signos se tiene $`\|P\|_4^2\le3^d\|P\|_2^2`$ en su promedio uniforme. Para verlo separar $`P=P_0+\epsilon P_1`$ en el último signo. Promediando primero en ese signo y usando Cauchy se obtiene $`\|P\|_4^2\le\|P_0\|_4^2+3\|P_1\|_4^2`$ por expansión de la cuarta potencia. Ahora se induce en el número de signos con grados $`d,d-1`$. En particular $`\mathbf E\sum_k |A_k|^4\ll1/n`$.

La media de $`S=\sum_k|A_k|^2`$ tiende a $`2a^2`$ y $`\mathbf E S^2=O(1)`$ por Cauchy en la suma de $`n`$ términos. Por tanto $`S\ge a^2`$ con probabilidad separada de cero, usando Cauchy en $`\mathbf E[S1_{S\ge a^2}]`$. También $`\mathbf E E X^6=O(1)`$ por expansión en los emparejamientos de seis signos, que da a lo sumo $`15\sigma^6`$. Por Markov se fija una realización con

```math
 S\ge a^2,\qquad \sum |A_k|^4\le C/n,\qquad E X^6\le C
```

para alguna constante fija $`C`$.


Suprimir $`\Gamma\cup\{0\}`$ quita a lo sumo $`\sqrt{C(|\Gamma|+1)/n}`$ de $`S`$. Para $`|\Gamma|\le c_0n`$ con $`c_0`$ suficientemente pequeña, queda al menos $`a^2/2`$. En los índices restantes, Hölder da

```math
 \sum |A_k|\ \ge\ \frac{(\sum |A_k|^2)^{3/2}}{(\sum |A_k|^4)^{1/2}}
 \gg\sqrt n .
```

Ahí los coeficientes de $`X^2`$ son los mismos. Fijar $`W=\lambda X`$ con $`0\lt \lambda\le1`$ constante suficientemente pequeña. La diferencia entre $`Y_s`$ y $`i s\lambda^2X^2/2`$ tiene norma dos a lo sumo $`s^2\lambda^3\sqrt C/6`$ por el resto de Taylor. Pasar a la suma de módulos de los coeficientes cuesta a lo sumo $`\sqrt n`$ por Cauchy y Parseval. Elegir $`\lambda`$ para que el error sea menor que la mitad del término principal incluso con $`s=1`$ prueba (B12).

**Lectura del resultado.** Si $`w`$ decrece lentamente, el test de amplitud sobre más de $`n^{.80}`$ armónicos no distingue siquiera una onda con coeficientes planos independientes de todas las clases altas. El mecanismo que falta tiene que aprovechar la relación de (B3) con $`U`$ o el **signo simultáneo** de (D17), o controlar escalas que el ejemplo no obliga a superar. No sería válido confundir (B12) con una refutación de D11 para uniones auténticas.
