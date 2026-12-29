# Ajuste de una máscara por clases con pesos arbitrarios

[Pregunta C](../../erdos-688-revision-estrategia/c/informe.md) · [Coste y paridad](../coste/informe.md) · [Pesos con signo](../espectro/signos.md) · [Aplicación a la brecha](mixto.md)

**29 de diciembre de 2026. D, prueba escrita.** El redondeo vale para cualquier máscara binaria. Basta controlar los productos de dos períodos **uno de los cuales corresponde al grupo que se quiere redondear**. Esto permite que entre los otros períodos haya primos mayores que la raíz.

## 1. Pesos pequeños en una parte de los períodos

Sea $`P`$ un conjunto finito de primos a lo sumo $`B`$, $`P_0\subseteq P`$ una parte cuyos primos son a lo sumo $`A`$. Para cada $`p`$ fijamos una función periódica no negativa $`f_p`$ de período $`p`$. Usamos un intervalo de $`h`$ enteros consecutivos, con ley uniforme, o cualquier mezcla de esas leyes. También se puede elegir un sitio $`i`$ con una ley de probabilidad y luego evaluar las funciones en $`i-j`$ con $`1\le j\le h`$ uniforme. Todos los coeficientes son fijos antes del sorteo. Ponemos

```math
 F(x)=\sum_{p\in P} f_p(x),\qquad
 g_p=\frac{1}{p}\sum_{a\bmod p} f_p(a),\qquad g=\sum_{p\in P}g_p.
```

Para $`0\lt\theta\lt1`$, sea $`r_p=f_p1_{f_p\le\theta}`$ si $`p\in P_0`$ y cero en los demás casos. Escribimos $`u_p`$ para su media en un período, $`u=\sum_p u_p`$ y $`R=\sum_p r_p`$. Sea $`Z`$ cualquier variable de valores cero y uno, incluso dependiente de todos los datos del sorteo. Entonces

```math
 \boxed{\quad
 \left[(1-\theta)(1-A/h)-(1+AB/h)g\right]u
 \le E\min(1,|F-Z|).
 \quad} \tag{D1}
```

Se puede sustituir la derecha por $`E\min(1,|F+H-1|)`$ si $`H`$ es cualquier variable entera no negativa. Basta tomar $`Z=1_{H=0}`$ y usar $`|F-Z|\le |F+H-1|`$. Incluso alcanza con que $`H`$ sea cero o al menos uno.

**Prueba.** La identidad decisiva antes de promediar es

```math
 (1-\theta)R\le\sum_p r_p(1-f_p)
 =R(1-F)+\sum_{p\ne q} r_p f_q. \tag{D2}
```

Si $`F\ge1`$, el primer término es no positivo. Si $`F\le1`$, está entre cero y $`F(1-F)`$, que es a lo sumo $`\min(1,|F-Z|)`$ para cualquiera de los dos valores de $`Z`$. Por recuento en un período $`ER\ge(1-A/h)u`$. Para $`p\ne q`$ el producto $`r_p f_q`$ tiene media exacta $`u_p g_q`$ en un período de longitud $`pq`$ por el resto chino. Como sus valores son no negativos, su media en cualquier intervalo de longitud $`h`$ es a lo sumo $`(1+pq/h)u_p g_q`$. Sumar y aplicar (D2) prueba (D1).

### Si cada primo tiene una unidad de presupuesto

Supongamos $`\sum_{a\bmod p} f_p(a)=1`$ para cada $`p`$ y $`\theta\ge 1/2`$. Cada primo tiene a lo sumo un coeficiente mayor que $`\theta`$. En $`P_0`$ elijamos un residuo de peso máximo $`a_p`$. Para los primos sin peso mayor que $`\theta`$ toda la unidad contribuye a $`u`$. Para los demás solo se excluye el máximo. Por tanto

```math
 \sum_{p\in P_0}\frac{1-\max f_p}{p}\le u,\qquad
 \sum_{\substack{p\in P_0\\\max f_p\le\theta}}\frac1p\le u. \tag{D3}
```

La suma de las distancias en media absoluta entre $`f_p`$ y la indicadora de $`a_p`$ en el sorteo original cuesta a lo sumo $`2(1+A/h)u`$. Esto procede de la distancia $`2(1-\max f_p)/p`$ en un período. En particular, si $`g`$ está separado de $`1/2`$ por debajo y $`AB=o(h)`$, el redondeo con $`\theta=1/2`$ solo cuesta una constante por el error truncado. Se permite que el error original esté concentrado por completo en unos pocos sitios.

## 2. Borrados y ausencia de presupuesto por primo

En este apartado $`P`$ es cualquier subconjunto de los primos de $`(n^{.367},n^{.369}]`$, $`E`$ es la media en $`[1,n]`$ y $`E Z\le .0032`$. Sean $`f_p`$ no negativas, sin límite de magnitud ni de tamaño de soporte. Si

```math
 \delta=E\min(1,|F-Z|)\le 10^{-6},
```

existen conjuntos de residuos $`B_p`$ tales que, para $`n`$ suficientemente grande,

```math
 D(x)=\sum_p1_{x\bmod p\in B_p},\qquad
 \sum_p |B_p|/p\lt .0041,\qquad
 \Pr(D\ne Z)\le 7\delta. \tag{D4}
```

Se puede tomar $`B_p=\{a:f_p(a)\gt1/2\}`$. Se respetan cualesquiera cotas de tamaño de soporte impuestas al principio. En particular la misma conclusión vale si hay acuerdo exacto fuera de $`\delta n`$ sitios, sin importar qué ocurra en ellos. También se admite error medio absoluto adicional fuera de los sitios borrados al sumarlo a su proporción.

**Recorte y control del coste.** Recortamos cada coeficiente a uno. Como $`Z\in\{0,1\}`$ y todos los sumandos son no negativos, el error truncado no aumenta y los $`B_p`$ no cambian. Nos referimos en adelante a las funciones recortadas. El recuento por períodos y parejas usado en (D1) da, uniformemente en la tabla,

```math
 (1-o(1))g\le E F,\qquad E F^2\le (1+o(1))(g+g^2).
```

No hay una cota previa para $`g`$. En los sitios donde $`F-Z\le1`$ se paga a lo sumo $`\delta`$ en correcciones positivas de la media. En los demás, Cauchy da

```math
 E F\le E Z+\delta+\sqrt{\delta E F^2}.
```

Por ello $`g\lt .004`$ para $`n`$ grande. En efecto, si $`g\ge .004`$, al dividir por $`g`$ el lado derecho es a lo sumo $`.003201/.004+.001\sqrt{251}+o(1)\lt .82`$. Con $`P_0=P`$, $`\theta=1/2`$, $`h=n`$ y $`A=B=n^{.369}`$, (D1) da $`u\le 2.1\delta`$ y $`ER\le 2.11\delta`$.

**Defecto de las entradas grandes.** Sea $`v_p=(1-f_p)1_{f_p\gt1/2}`$, con media en un período $`l_p`$, y $`l=\sum_p l_p`$. Sea $`g'=\sum_p|B_p|/p`$. De entrada $`g'\le2g\lt .008`$. En un sitio donde $`D=1`$, el único déficit de una entrada grande vale a lo sumo $`\min(1,|F-Z|)+R`$. Para $`Z=1`$ se usa $`1-f_p=1-F+R`$ y $`1-f_p\le1`$, y para $`Z=0`$ basta $`1-f_p\le f_p`$ y $`1-f_p\le1`$. En los sitios con $`D\ge2`$ se carga cada déficit a las parejas ordenadas con las otras entradas grandes. Así

```math
 (1-o(1))l\le E\sum_p v_p
 \le\delta+ER+(1+o(1))l g'.
```

Aquí los errores relativos solo dependen de $`n`$. Se deduce $`l\le3.2\delta`$, $`g'\le g+l\lt.0041`$ y $`E\sum_p v_p\le 3.21\delta`$. La distancia truncada al entero $`Z`$ para el grado entero $`D`$ es exactamente $`1_{D\ne Z}`$. La desigualdad triangular truncada cuesta a lo sumo $`\delta+E R+E\sum_p v_p\le7\delta`$.

**Conexión con los primos altos.** Si $`Z`$ es la máscara de los huecos de los altos y $`w\le10^{-5}`$ en [la notación de B](../coste/informe.md), la hipótesis $`E Z\le.0032`$ vale para $`n`$ grande. Por (D4) la paridad de $`D`$ tiene error a lo sumo $`7\delta`$. La cota (B5) de la misma nota permite incluso sustituir el error de Hamming por el error absoluto medio del grado entero, a coste $`O(\delta+w+n^{-.01})`$. La afirmación (D4) no exige esa última hipótesis sobre el origen de la máscara.
