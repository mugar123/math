# B · Un solo prefijo aritmético sin nombres de primos

**Codex B, 28 de diciembre de 2026. Prueba escrita.** La [cuenta de prefijos de Martini](https://github.com/rolottr/erdos-688-covering-records/tree/09069eacd6675b970ae32a93d0a8e21119f21a6b) motiva comparar los recuentos de una clase y una alternativa en un tramo común. Aquí se usa una progresión de paso aleatorio. El dato en cada posición es un solo bit sin identificar ningún primo.

## 1. Resultado

Mantengo $`P,T,R,d,t,s,a,u,v,W`$ de [R1](informe.md#1-enunciado-y-comparación), con $`1/3\lt u\lt v\lt1/2`$. Redondeo $`U=\lfloor n^v\rfloor`$. Solo se necesita en un primer paso la familia $`P`$, una clase $`a_p`$ por cada uno de sus primos y las listas $`\mathcal L_p`$ fijadas antes de elegir el prefijo, con

```math
 \sum_{p\in P}|\mathcal L_p|/p\le B=O(1),\qquad
 e_0=\sum_{p\in P:a_p\notin\mathcal L_p}1/p.
```

Elijo independientemente $`X`$ uniforme de $`1`$ a $`\lfloor n/2\rfloor`$ y $`D`$ uniforme de $`1`$ a $`M=\lfloor n/(4U)\rfloor`$. Se conocen $`X,D`$ y los bits

```math
 b_j=1_{\{d(X+jD)>0\}}, \qquad 1\le j\le U.
```

El lector de §2 calcula un solo resto $`\widehat a_p`$ por primo. Para $`k=\lfloor\log\log n\rfloor`$ y $`0\le\varepsilon\le1`$, se tiene

```math
 \mathbb E_{X,D}\left[
 \max_{\#\{j:b'_j\ne b_j\}\le\varepsilon U}
 \sum_{p:\widehat a_p(b')\ne a_p}\frac1p\right]
 \le e_0+O_{B,u,v}\left(\frac1k+\sqrt{\varepsilon}\right).
 \tag{R7}
```

Si $`W=o(n)`$ se puede proporcionar solo el indicador del suceso

```math
 d(X+jD)=1,\qquad t(X+jD)=s(X+jD)=0
```

en lugar de $`b_j`$, añadiendo $`O_B(\sqrt{W/n})`$ al error. Por tanto se pueden emplear exclusivamente **sitios de una incidencia** como bits positivos. Los datos genuinos de la primera muestra de R1 provienen todos de sitios con al menos dos incidencias. Son dos fuentes disjuntas.

En particular, bajo $`W=o(n)`$ y con el lector de R1, se obtiene la clase verdadera salvo masa recíproca $`o(1)`$ con probabilidad $`1-o(1)`$. Se admite cualquier estrategia de sustitución de una fracción fija menor que uno en R1 **antes** de sortear el prefijo, y $`o(U)`$ errores en los bits incluso tras ver ambos sorteos. La afirmación para el segundo sorteo es condicional en una primera entrada fijada, con estimaciones uniformes. No se intercambia el máximo sobre las sustituciones de R1 con la elección del prefijo.

## 2. El lector

Suponer $`n`$ grande. Se omiten los primos $`p>U/k`$ y los divisores de $`D`$, devolviendo en esos casos el resto cero. El coste en masa es $`O(\log(2k)/\log n+n^{-u})`$ por la cota usual para el número de primos en cada intervalo de razón dos y porque $`D\le n`$.

Para los restantes, por cada $`z\in\mathcal L_p`$ se halla el único $`1\le j_0\le p`$ con $`X+j_0D\equiv z\bmod p`$. Se calcula la media de los bits recibidos en los índices

```math
 j_0+i p,\quad 0\le i\lt N_p,\qquad
 N_p=k\left\lfloor\frac{U}{kp}\right\rfloor\ge\frac{U}{2p}.
```

Estos índices pertenecen al prefijo. El resto auténtico da media uno antes de los errores. Se devuelve el primer resto de la lista, en orden creciente, con media mayor que $`3/4`$, o cero si no hay ninguno. Solo se usan congruencias y cuentas enteras.

## 3. Una alternativa falsa

Fijar $`p\le U/k`$, $`z\ne a_p`$, e introducir en todos los enteros

```math
 f(y)=1_{\{1\le z+py\le n,\ d(z+py)>0\}},\qquad
 R_*=\mathop{\mathrm{mcm}}(1,\ldots,k),\quad J=\lfloor\sqrt n\rfloor.
```

Fuera del intervalo se entiende $`f=0`$. La media suavizada

```math
 f_0(y)=\frac1J\sum_{l=1}^J f(y+lR_*)
 \le a+\frac{U}{J}\lt 0.45
```

uniformemente para $`n`$ grande. En efecto $`p`$ nunca acierta y cada $`q\in P`$ diferente de $`p`$ acierta como máximo $`J/q+1`$ veces, pues $`q\nmid pR_*`$. La suma recíproca es como máximo $`\log(v/u)+o(1)\le\log(3/2)+o(1)`$ por Mertens.

Sea $`F=f-f_0`$. Afirmo que

```math
 \frac1M\sum_{D=1}^M\sum_{y\in\mathbb Z}
 \left|\frac1k\sum_{i=0}^{k-1}F(y+iD)\right|^2
 \ll \left(\frac1k+\frac{R_*J}{M}\right)\sum_y f(y)^2.
 \tag{R8}
```

Por Parseval el multiplicador de $`|\widehat f(\alpha)|^2`$ en la integral de la izquierda es

```math
 \left|1-\frac1J\sum_{l=1}^J e(lR_*\alpha)\right|^2
 \frac1{k^2}\sum_{i,j=0}^{k-1}\frac1M\sum_{D=1}^M e((i-j)D\alpha),
 \qquad e(t)=\exp(2\pi it).
```

La diagonal cuesta $`4/k`$ como máximo. Para $`h=|i-j|>0`$, la media en $`D`$ tiene módulo a lo sumo $`\min(1,1/(2M\|h\alpha\|))`$, con distancia al entero más cercano. Como $`h\mid R_*`$, el primer factor vale $`O(\min(1,R_*J\|h\alpha\|))`$. El producto cuesta $`O(R_*J/M)`$, incluso si $`h\alpha`$ es entero. Queda (R8). Puesto que $`R_*\le k^k=n^{o(1)}`$ y $`v\lt1/2`$, el segundo término es $`o(1/k)`$.

Para $`p\nmid D`$ la primera posición en la fila es $`y_0=(X+j_0D-z)/p`$. Las siguientes posiciones son exactamente $`y_0+iD`$. A $`D`$ fijo cada valor de $`y_0`$ corresponde a lo sumo a $`p`$ valores de $`X`$, uno por $`j_0`$. La misma cota vale para $`y_0+bkD`$ con $`b`$ fijo. Por tanto, en cada bloque consecutivo de $`k`$ posiciones, la esperanza del cuadrado de la media de $`F`$, multiplicada por $`1_{p\nmid D}`$, se acota por el miembro izquierdo de (R8) multiplicado por $`3p/n`$. Es $`O(1/k)`$ porque $`\sum_y f(y)^2\le n/p+1`$.

Por convexidad vale la misma cota para la media de los $`N_p`$ términos. Así la probabilidad de que $`p\nmid D`$ y la media verdadera de los bits en la alternativa falsa supere $`1/2`$ es $`O(1/k)`$. Se ha usado la diferencia fija entre $`0.45`$ y $`1/2`$. Sumando con peso $`1/p`$ sobre las listas, el coste esperado de estas excepciones es $`O(B/k)`$.

## 4. Efecto de la alteración de los bits

Poner $`Y(x)=\sum_{p\in P}1_{\{x\bmod p\in\mathcal L_p\}}`$. Por el resto chino y la incompatibilidad de dos restos distintos del mismo primo,

```math
 \frac1n\sum_{x\le n}Y(x)^2\le B+B^2+O_B(U^2/n).
```

En efecto se tienen a lo sumo $`BU`$ alternativas. Para cada $`j,D`$, una posición $`X+jD`$ tiene probabilidad a lo sumo $`3/n`$ por entero. Por tanto

```math
 \mathbb E_{X,D}\frac1U\sum_{j=1}^U Y(X+jD)^2=O_B(1).
```

Si $`S`$ es el conjunto de bits cambiados, la suma con pesos $`1/p`$ de las variaciones absolutas de las medias de todas las alternativas examinadas es a lo sumo

```math
 \frac{2}{U}\sum_{j\in S}Y(X+jD)
 \le 2\sqrt{\frac{|S|}{U}}\,
      \left(\frac1U\sum_{j=1}^U Y(X+jD)^2\right)^{1/2}.
```

Aquí se usa $`1/(pN_p)\le2/U`$. Toda decisión errónea fuera de las omisiones y excepciones ya pagadas exige una variación de al menos $`1/4`$ en una alternativa. La desigualdad es simultánea para todos los conjuntos $`S`$. Cauchy da (R7). Si se suministran bits de sitios de una incidencia, hay que añadir al conjunto alterado a lo sumo las posiciones con $`d+t+s\ge2`$, en número esperado a lo sumo $`3UW/n`$ por el mismo límite de probabilidad por entero. Otra aplicación de Cauchy prueba el suplemento de §1.

## 5. Alcance

La separación de las alternativas falsas es incondicional para las clases reales de $`P`$. El paso usa que la misma etiqueta tiene **el mismo resto** en todas las ventanas, incluida la que sirve para suavizar. La mera tabla de parejas no da la cota sobre $`f_0`$. Si se cambia cada resto erróneo de la salida por el verdadero, el exceso global cambia como máximo en la suma de las longitudes de las clases que se reemplazan. Tras dividir por $`n`$ el coste es a lo sumo la masa recíproca equivocada más $`U/n`$. Así una hipotética pérdida sublineal sobreviviría a la lectura con el prefijo.

Falta descartar que los bits procedan precisamente de las clases que se reconstruyen. El resultado pasa de listas de coste acotado a restos individuales bajo una observación adicional. No estima por debajo el mínimo de la pérdida de esos restos.
