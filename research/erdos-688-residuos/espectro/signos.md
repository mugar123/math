# C · Quitar signos con coste lineal

[Blanco de ajuste](../../erdos-688-revision-estrategia/c/informe.md) · [Estado del 688](../../../erdos/688/docs/STATE.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Argumento de autor.** Se reduce el ajuste con signos al no negativo cuando la suma de las fracciones de residuos utilizados no excede $`2+10^{-8}`$. Los coeficientes pueden ser reales, arbitrariamente grandes o arbitrariamente pequeños. La pérdida de la reducción es lineal en el error de ajuste, también con borrados. Queda abierta la exclusión del ajuste por una clase por primo.

## 1. Enunciado

Sean $`I=[1,n]\cap\mathbb Z`$, $`P=(n^{.367},n^{.369}]\cap\mathbb P`$, $`H=(n^{.369},n]\cap\mathbb P`$. Se escoge una clase por primo de $`H`$. Llamamos $`D_H`$ al grado, $`Z=1_{D_H=0}`$ y $`w=\mathbf E(D_H-1)_+`$, donde $`\mathbf E`$ es la media en $`I`$. Se permite escoger funciones reales $`f_p`$ sobre los residuos de cada $`p\in P`$. Definimos

```math
 L(x)=\sum_{p\in P} f_p(x\bmod p),\qquad
 s_0=\sum_{p\in P} \frac{\#\{j:f_p(j)\ne0\}}p,
 \qquad \rho=\sum_{p\in P}\frac{1}{p}\sum_j\min(1,(-f_p(j))_+).
```

Para un conjunto de borrados $`E\subseteq I`$ sean $`\delta=|E|/n`$ y $`h=\mathbf E[1_{I\setminus E}|L-Z|]`$. Existen constantes $`C,w_0>0`$ y $`n_0`$ tales que

```math
 s_0\le2+10^{-8},\quad w\le w_0,\quad n\ge n_0
 \quad\Longrightarrow\quad \rho\le C(\delta+h). \tag{S1}
```

En particular, borrando además los sitios de algún término negativo de magnitud mayor que uno se pagan $`O(\delta+h)`$ de sitios en proporción. En el resto, anular todos los coeficientes negativos aumenta el error medio en $`O(\delta+h)`$. Si los coeficientes son enteros, se pueden borrar los sitios de cualquier coeficiente negativo al mismo coste y mantener la igualdad exacta fuera de los nuevos borrados cuando $`h=0`$. Para enteros se admite, en particular, la misma cota de $`2+10^{-8}`$ sobre el coste medio absoluto de todos los coeficientes en sus respectivos períodos, ya que cada coeficiente no nulo cuesta al menos uno en su residuo. Una constante adicional se cuenta dentro de las funciones $`f_p`$.

## 2. Cuentas uniformes

Llamamos etiqueta a un par $`i=(p,j)`$ de coeficiente no nulo. Su indicador es $`I_i(x)=1_{x\equiv j\bmod p}`$ y su masa nominal es $`m_i=1/p`$. Si $`U=\sum u_i I_i`$ con $`0\le u_i\le1`$ y $`s_U=\sum m_i u_i`$, entonces

```math
 \mathbf E U=(1+o(1))s_U,\qquad
 \mathbf E U^2\le(1+o(1))(s_U+s_U^2).
```

Para sumas $`U,V`$ de conjuntos disjuntos de etiquetas se tiene $`\mathbf E UV\le(1+o(1))s_U s_V`$. Más generalmente, para cualquier familia de pesos no negativos en pares de etiquetas distintas, se puede sustituir cada $`\mathbf E I_i I_j`$ por la cota $`(1+O(n^{-.262}))m_i m_j`$. Esto es el resto chino si las bases difieren y la disjunción si coinciden. El error relativo de una sola etiqueta es $`O(n^{-.631})`$.

Elijamos la franja

```math
 Q=(n^{.369},n^{.63}]\cap\mathbb P,\qquad d=D_Q,\qquad
 \sigma=\log(.63/.369)=.534923\ldots .
```

Por Mertens y redondeo, $`\mathbf E d=\sigma+o(1)`$. Se tiene **uniformemente**, incluso en una sola etiqueta,

```math
 \mathbf E(dU)=(\sigma+o(1))s_U. \tag{S2}
```

En efecto $`p q\le n^{.999}`$ para cada pareja. El error relativo en la media conjunta es a lo sumo $`n^{-.001}`$. No se usa un segundo momento de $`d`$. Si $`w=o(1)`$, entonces $`\Pr(d>0)=\sigma+o(1)`$ y $`\mathbf E Z=a+o(1)`$ con $`a=1+\log(.369)=.003041365\ldots`$, por el mismo recuento para $`H`$ y la definición de $`w`$.

## 3. Qué signos siguen activos al cambiar la escala

Si (S1) fallase se podría pasar a una sucesión con $`n\to\infty`$, $`w=o(1)`$, $`\rho>0`$ y $`h+\delta=o(\rho)`$. En efecto, se tomarían contraejemplos con $`C,n_0`$ crecientes y $`w_0`$ tendiendo a cero. Usamos $`\tau=10^{-8}`$.

Llamemos $`A,B`$ a las sumas de indicadores de etiquetas positivas y negativas, con masas nominales $`S,T`$, respectivamente. Sean $`r_i=\min(1,|f_p(j)|)`$ en ambas familias. Llamemos $`M,N`$ a las respectivas sumas con esos pesos. Sus masas nominales son $`R,\rho`$. Tenemos $`S+T\le2+\tau`$. Para cada entero $`k\ge1`$, $`A_k,B_k`$ solo cuentan etiquetas de magnitud al menos $`\rho/k`$. Pasamos a una subsucesión donde convergen todas las masas nominales de esos recuentos y también $`S,T,\rho`$. Escribimos

```math
 s=\lim_{k\to\infty}\lim_{n\to\infty}s_{A_k},\qquad
 t=\lim_{k\to\infty}\lim_{n\to\infty}s_{B_k}.
```

Ambos límites exteriores existen por monotonía. En los pasos siguientes siempre se toma primero el límite en $`n`$ para los cortes fijos.

**Afirmación.** $`t>0`$. Si $`\rho`$ tiene límite positivo, basta tomar un $`k`$ grande, ya que los coeficientes negativos de magnitud menor que $`\rho/k`$ solo pagan a lo sumo $`T\rho/k`$ de la masa $`\rho`$. Queda el caso $`\rho\to0`$, donde esta cuenta por sí sola no bastaría.

En ese caso $`R\le a+o(1)`$. En efecto, la probabilidad de una etiqueta negativa de magnitud mayor que uno es $`O(\rho)`$. Fuera de esos sitios y de $`E`$ se tiene $`M\le Z+N+|L-Z|`$. La contribución omitida de $`M`$ es $`o(1)`$ por su segundo momento acotado.

Sea $`M_0`$ la parte de $`M`$ con magnitud a lo sumo $`1/2`$, y $`R_0`$ su masa nominal. Afirmamos que $`R_0\le2\rho`$ eventualmente. Sobre $`Z=0`$ fuera de los borrados y de las negativas mayores que uno en magnitud, $`M_0\le N+|L-Z|`$. Las negativas mayores que uno cuestan a lo sumo $`(1+o(1))R_0\rho`$ de masa de $`M_0`$, por parejas. En $`Z=1`$, si acierta una etiqueta de $`M_0`$, la suma de las otras positivas recortadas más $`e(x)=\min(1,|L(x)-Z(x)|)`$ alcanza al menos $`1/2`$. Se puede tomar $`e=1`$ en $`E`$. Multiplicando por el peso de la etiqueta, sumando y aplicando el recuento de parejas se obtiene

```math
 (1+o(1))R_0\le \rho+o(\rho)+(1+o(1))R_0(\rho+2R)+o(\sqrt{\rho R_0}).
```

Aquí los términos con $`M_0 e`$, incluidos los borrados, cuestan $`O(\sqrt{R_0(h+\delta)})`$ por Cauchy. Como $`2a<.007`$ se sigue la afirmación.

En todo sitio fuera de $`E`$ se tiene

```math
 N\le |L-Z|+\sum_{i\,\mathrm{positivo},\ j\,\mathrm{negativo}}
                  \min(r_i,r_j) I_i I_j . \tag{S3}
```

Si hay una positiva de magnitud mayor que uno, sus pares ya pagan $`N`$. En otro caso la suma de los mínimos entre las dos listas de pesos es al menos el mínimo de sus sumas, y la parte de $`N`$ que sobrepasa el total positivo se paga por $`|L-Z|`$. Sobre los borrados, $`\mathbf E[N1_E]=O(\sqrt{\rho\delta})=o(\rho)`$. En (S3) las positivas de magnitud mayor que $`1/2`$ cuestan a lo sumo $`(2R+o(1))\rho`$ en media. Para las demás, las negativas de magnitud menor que $`\rho/100`$ cuestan a lo sumo $`(ST+o(1))\rho/100`$ y las de mayor o igual magnitud cuestan $`(1+o(1))R_0 s_{B_{100}}`$. Por tanto

```math
 1\le 2a+(2+\tau)^2/100+2t,
```

lo que prueba $`t>0`$ incluso en este régimen.

## 4. La dicotomía de soportes

Con los dos límites indicados,

```math
 \Pr(B_k>0,A_k=0)\longrightarrow0,\qquad
 \Pr(d>0,A_k>0,B_k=0)\longrightarrow0. \tag{S4}
```

Para la primera, si $`B_k>0`$ y $`A_{k^2}=0`$, fuera de $`E`$ y de los sitios con $`|L-Z|\ge\rho/(2k)`$ se necesitan al menos $`k/2`$ términos positivos para compensar el negativo, pues $`Z\ge0`$. Las excepciones cuestan $`o(1)`$ a $`k`$ fijo y $`\Pr(A\ge k/2)=O(1/k)`$. El paso de $`A_{k^2}`$ a $`A_k`$ cuesta a lo sumo la diferencia de sus masas salvo $`o(1)`$. Para la segunda se intercambian los signos usando $`Z=0`$ sobre $`d>0`$. En (S4) basta tomar límites superiores interiores.

Fuera de la primera excepción de (S4), se cumplen $`A_kB_k\ge B_k`$ y $`A_k B_k\ge A_k+B_k-1_{A_k>0}`$. El coste de la excepción en esas desigualdades tiende a cero por Cauchy y los segundos momentos de §2. Por el recuento de parejas,

```math
 st\ge t,\qquad
 \limsup_{k\to\infty}\limsup_{n\to\infty}\Pr(A_k=0)
 \le (s-1)(t-1). \tag{S5}
```

Por $`t>0`$ se tiene $`s\ge1`$. Si $`t<1`$, (S5) obliga a $`s=1`$ y a que $`A_k`$ ocupe casi todo en el límite. Por (S4) casi todo $`d>0`$ tendría $`B_k>0`$. Pero $`\mathbf E(d B_k)\to\sigma t`$ por (S2), y se necesitaría al menos $`\sigma`$. Luego $`t\ge1`$ también.

Hasta aquí ya se excluye cualquier subsucesión con soporte total $`\le2-\epsilon`$ para $`\epsilon>0`$ fijo. Queda tratar el entorno del coste dos.

## 5. Por qué el coste dos tampoco basta para mantener signos

Como $`S+T\le2+\tau`$, los límites de $`S,T`$ están entre uno y $`1+\tau`$. De (S4)–(S5) y la monotonía de los recuentos se obtiene

```math
 \Pr(A=0)\le\tau^2+o(1),\qquad
 \Pr(B=0,d>0)\le\tau^2+o(1).
```

Aquí y en adelante regresamos a los recuentos **completos** $`A,B`$. Sea $`r=1/100`$. En los sitios $`d>0`$, salvo $`o(1)`$ de probabilidad, se cumple $`|L|\le r`$. Sea $`J`$ el evento $`d>0,A=B=1,|L|\le r`$. El coste de $`A>1`$ en $`d>0`$ es a lo sumo $`\sigma(S-1)+\tau^2+o(1)`$ por (S2) al restar la masa de $`A>0,d>0`$. Lo mismo vale para $`B`$. Así

```math
 \Pr(J)\ge\sigma-\sigma\tau-4\tau^2-o(1),\qquad
 \mathbf E(dA)-\Pr(J),\ \mathbf E(dB)-\Pr(J)\le 1.1\tau+o(1).
```

La última cota usa $`\sigma=.534923\ldots`$. En $`J`$ las magnitudes de las dos etiquetas distan a lo sumo $`r`$.

Para un conjunto $`U`$ de magnitudes positivas, llamemos $`S(U)`$ a la masa nominal de sus etiquetas positivas y $`T(U_r)`$ a la masa de etiquetas negativas cuyas magnitudes distan a lo sumo $`r`$ de $`U`$. En $`J`$ se cuenta su coincidencia. De (S2) y de la cota por parejas resulta, uniformemente en $`U`$,

```math
 S(U)T(U_r)\ge \sigma S(U)-1.1\tau-o(1). \tag{S6}
```

En efecto las apariciones de la positiva dentro de $`J`$ se cuentan sin peso y la pérdida respecto a la media con peso $`d`$ es a lo sumo $`\mathbf E(dA)-\Pr(J)`$. Si $`S(U)\ge\kappa=5\cdot10^{-7}`$, (S6) exige $`T(U_r)>.51`$ para $`n`$ grande. Dos conjuntos de magnitudes positivas separados por más de $`2r`$ no pueden tener ambos esa masa, pues $`T\le1+\tau+o(1)`$.

Sea $`x`$ la primera magnitud positiva acumulando al menos $`\kappa`$ de masa en orden creciente. Aplicar lo anterior a las magnitudes $`\le x`$ y $`>x+2r`$ muestra que fuera de $`[x,x+2r]`$ se pierde menos de $`2\kappa`$ de masa positiva. En las negativas se pierde a lo sumo $`2\kappa+3\tau+o(1)`$ fuera de $`[x-r,x+3r]`$. En efecto, en $`J`$ una negativa exterior necesita una positiva exterior, de masa ponderada por $`d`$ a lo sumo $`2\sigma\kappa+o(1)`$ por (S2). Al restituir los sitios restantes se pierde a lo sumo $`1.1\tau+o(1)`$ antes de dividir por $`\sigma`$.

Fuera de un conjunto $`R_*`$ de probabilidad $`\le4\kappa+5\tau+o(1)`$ tenemos $`A=1`$, todas las magnitudes en los intervalos indicados y $`|L-Z|\le r`$. Se usó $`\Pr(A\ne1)\le S-1+2\Pr(A=0)+o(1)`$. Como $`a>4\kappa+5\tau`$, existe allí algún sitio libre. En todo sitio libre de este resto se necesita $`B=0`$, ya que con al menos una negativa se tendría $`L\le3r`$. Por ello $`1-3r\le x\le1+r`$. Ahora, donde $`Z=0`$ fuera de $`R_*`$, se exige $`B=1`$. En efecto, $`B=0`$ daría $`L\ge x`$ y $`B\ge2`$ daría $`L\le-x+4r`$. Hemos probado $`B=1-Z`$ en todo el resto.

Finalmente $`\mathbf E B^2\le2.01`$ para $`n`$ grande. Por Cauchy,

```math
 1-o(1)\le\mathbf E B\le1-a+\sqrt{2.01(4\kappa+5\tau)}+o(1)<1-.0009+o(1),
```

contradicción. Esto demuestra (S1). El argumento no proporciona una constante efectiva para $`C`$ o $`w_0`$. El papel de $`\sigma>1/2`$ está en (S6), donde prohíbe dos grupos separados de magnitudes. No se ha usado una estimación espectral de grado alto ni la recuperación de las clases para demostrar esta reducción.
