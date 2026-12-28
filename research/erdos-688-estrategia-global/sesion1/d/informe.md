# D · Selección de una fracción de las clases y dos certificados coincidentes

Sesión del 28 de diciembre de 2026. **Resultado parcial de método.** La [condición R3](../../d/relleno.md) exige mantener peso uno en cada posición cubierta por las altas. Para el objetivo de Erdős basta permitir una fracción fija de ese peso. Se puede hacer la selección con **primos enteros**, conservando el paso exacto de cada uno. En el [modelo adversario de C](../c/informe.md) la versión inicial falla y la selección nueva obtiene el margen óptimo. Ese ejemplo es artificial. La desigualdad uniforme para las progresiones auténticas sigue abierta.

## 1. Dos cambios de peso de distinta fuerza

Conservar la notación de R1. Los primos bajos son $`P=(n^{.368},n^{.39}]`$, los altos $`H=(n^{.50},n^{.60}]`$, $`a=\log(.39/.368)`$, $`b=\log(.60/.50)`$ y $`L=1-a`$. Todas las medias $`E`$ son sobre $`[1,n]`$. Sea $`D`$ el grado alto, $`U=1_{\{D\gt0\}}`$, $`Z=1-U`$, $`w=E(D-U)`$, $`d_0`$ el grado bajo auténtico y $`W`$ el exceso total en todo el intervalo. Con $`e(t)=\exp(2\pi i t)`$, $`\widehat Y(t)=E Y(x)e(-tx)`$, usar los mismos polinomios reales

```math
 V(x)=\sum_{p\in P}\sum_{j=1}^{p-1} c_{p,j}e(jx/p),\qquad
 |c_{p,j}|\le1/p,\qquad c_{p,p-j}=\overline{c_{p,j}},
 \qquad
 \mathcal B(Y)=\max_V E(YV)=\sum_{p,j}\frac{|\widehat Y(j/p)|}{p}.
```

El coste de R1 produce una ganancia $`a E U-C(U)`$. Para $`0\le\theta\le1`$ y $`0\le h\le Z`$ poner $`Y=\theta U+h`$. Considerar la ganancia con peso común y su ampliación

```math
 \begin{aligned}
 g_\theta(U)&=\max_{0\le h\le Z}
     \{\theta a E U-L E h-\mathcal B(\theta U+h)\},\qquad g(U)=\max_{0\le\theta\le1}g_\theta(U),
 \\ s(U)&=\max_{0\le Y\le1}
      \{a E Y-E(ZY)-\mathcal B(Y)\}.
 \end{aligned}
```

Entonces $`g_1(U)=a E U-C(U)`$ y $`0\le g(U)\le s(U)`$. La comparación útil es

```math
 W/n\ \ge\ w+s(U)-o(1).\tag{D6}
```

En cada sitio de $`U`$, el exceso paga $`D-1+d_0\ge D-1+Yd_0`$. Fuera de $`U`$, paga $`(d_0-1)_+\ge Y(d_0-1)`$. La suma da $`w+E(Yd_0)-E(ZY)`$. Expandir el grado bajo en sus fases da $`E(Yd_0)\ge a E Y-\mathcal B(Y)-o(1)`$ con error uniforme. Esto explica por qué se puede rebajar una posición ocupada sin pagar por ella. Una cota inferior fija para $`g`$ o $`s`$ en toda sucesión genuina con $`w\to0`$ implicaría una mejora estricta en el problema por el mismo argumento de extracción de R3. No implicaría R3 para la banda entera.

Por minimax finito como en [R4](../../d/relleno.md), con los mismos discos de coeficientes,

```math
 \begin{aligned}
 g_\theta(U)&=\min_V \left\{\theta E U(a-V)+E Z(-V-L)_+\right\},
 \\ g(U)&=\min_V\left\{(E U(a-V))_++E Z(-V-L)_+\right\},
 \\ s(U)&=\min_V\left\{E U(a-V)_++E Z(-V-L)_+\right\}.
 \end{aligned}
```

En la segunda línea se maximiza en un escalar, en la tercera por separado en cada sitio. En particular, si $`s(U)\to0`$ deben existir ondas de las frecuencias autorizadas que satisfagan

```math
 E\big(U-L-V\big)_+\to0. \tag{D7}
```

En las posiciones ocupadas se pide $`V\ge a`$ salvo un déficit medio despreciable y en los huecos $`V\ge -L`$ en el mismo sentido. Esta es una restricción más fuerte que la de una sola media en R4. Para una cobertura crítica la onda $`a_n-d_0`$, con $`a_n=\sum_{p\in P}1/p`$, sería un testigo. Esa observación sirve para comprobar los signos y no descarta su existencia.

## 2. Seleccionar primos enteros de una familia genuina

Si $`w\to0`$, para todo $`\theta\in[0,1]`$ existe una subfamilia $`J\subset H`$ con

```math
 \sum_{q\in J}1/q=\theta b+o(1),\qquad
 |E U_J-\theta E U|+\mathcal B(U_J-\theta U)
 \ll \sqrt w+n^{-.115}. \tag{D8}
```

Aquí $`U_J`$ es la unión real de las clases que se conservan. Se puede seleccionar tras conocer todas las fases altas. **Se usa el mismo $`J`$ para todos los pesos bajos y todos los rellenos.**

Asignar cada sitio de $`U`$ a una sola clase alta presente, arbitrariamente. Sea $`T_q`$ la indicadora de los sitios asignados a $`q`$, $`X_q`$ la clase completa. Son disjuntos los $`T_q`$, suman $`U`$ y $`\sum_q E |T_q-X_q|^2=w`$. Añadir la frecuencia cero a $`\Lambda`$ y denotar por $`\mathcal F`$ la transformada restringida a dichas frecuencias. Por la gran criba $`\|\mathcal F f\|_2^2\le(1+o(1)) E|f|^2`$.

Por suma geométrica, para cada $`q,p`$,

```math
 \sum_{j=1}^{p-1}|\widehat X_q(j/p)|^2
 \le \frac{1}{4n^2}\sum_{j=1}^{p-1}\|jq/p\|^{-2}
 \ll p^2/n^2.
```

El paso exacto de la progresión y la permutación de los restos por $`q`$ son esenciales aquí. En la frecuencia cero $`\sum_q |E X_q|^2\ll n^{-.5}`$ por $`E X_q\le 2/q`$. Por tanto

```math
 \sum_q\|\mathcal F T_q\|_2^2
 \ll w+n^{.60+3\cdot .39-2}=w+n^{-.23}.
```

Elegir cada primo con probabilidad $`\theta`$ independientemente. La esperanza del cuadrado de la norma de $`\mathcal F(\sum_{q\in J}T_q-\theta U)`$ es $`\theta(1-\theta)\sum_q\|\mathcal F T_q\|_2^2`$. Una elección concreta no supera esa media. La diferencia entre $`\sum_{q\in J}T_q`$ y $`U_J`$ es cero salvo donde $`D\ge2`$, de proporción a lo sumo $`w`$. Aplicar otra vez la gran criba y $`\mathcal B(f)\le\sqrt{a_n}\|\mathcal F f\|_2`$. La masa recíproca seleccionada difiere de $`E U_J`$ en $`O(w+\#H/n)`$. Así se obtiene (D8).

Para todo $`0\le h\le Z`$ también $`0\le h\le1-U_J`$. La prueba original de R1 sobre $`J`$ da por tanto

```math
 a E U_J-C(U_J)\ge g_\theta(U)-O(\sqrt w+n^{-.115}).
```

En particular, una ganancia fija con peso común autoriza volver a una unión auténtica con la misma ganancia asintótica, retirando primos enteros de la prueba. No hace falta que el conjunto seleccionado sea un intervalo de primos. Tampoco se requiere modificar la cobertura original.

## 3. Un adversario resuelto exactamente en el modelo de C

Tomar [el modelo C1–C3](../c/informe.md). Para evitar confundir los grados, $`d`$ cuenta ahora tres clases bajas por primo y $`d_0`$ sigue reservado al grado bajo con una sola clase. Sean $`P_j=e^{-3a}(3a)^j/j!`$, $`T=\sum_{j\ge4}P_j`$ y $`P_{-1}=0`$. El ejemplo tiene $`E U=b+o(1)`$. Salvo una masa $`o(1)`$ sus sitios cubiertos tienen $`d=0`$. Uniformemente en todas las ondas autorizadas,

```math
 E U V=-b E d V+o(1),\qquad
 E 1_{\{d=j\}} V=(P_{j-1}-P_j)E d V+o(1)
 \quad(0\le j\le3).
```

Se usan además $`E1_{\{d=j\}}=P_j+o(1)`$, $`E U d=o(1)`$, $`E d=3a+o(1)`$ y $`E d^2=O(1)`$. La última relación procede de la aritmética de las clases pequeñas. La segunda se deduce por Cauchy del segundo momento y la masa de las excepciones. El perfil completo no es una familia de progresiones altas.

**Certificado por pesos.** Poner

```math
 \theta=P_3/b=.0040592\ldots,\qquad
 h=Z\,1_{\{d\ge4\}},\qquad Y=\theta U+h.
```

Se tiene $`E h=T+o(1)`$. Las excepciones en $`U`$ solo alteran la norma dos del indicador en $`o(1)`$. Por la gran criba $`E V^2\le a+o(1)`$ y $`E V=o(1)`$ por suma geométrica. Restar los primeros cuatro niveles a la constante uno y telescopar da $`E hV=P_3 E dV+o(1)`$. Por tanto $`\mathcal B(Y)=o(1)`$. Si las marcas no fuesen conocidas, el argumento sigue siendo válido como prueba de existencia de un peso en la optimización.

**Certificado opuesto.** Elegir $`V=a_n-d/3`$, admisible porque el promedio de tres fases tiene módulo a lo sumo uno. El término $`E U(a-V)_+`$ es $`o(1)`$. El de los huecos queda acotado por $`E(d/3-1)_++o(1)`$. Para su límite basta conocer la media de $`d`$ y las frecuencias de los niveles cero a tres. Resulta $`\sum_{j\ge4}(j/3-1)P_j=a P_3-L T`$, ya que $`jP_j=3aP_{j-1}`$. Las dos direcciones dan

```math
 g_\theta(U)=g(U)+o(1)=s(U)+o(1)
 =a P_3-L T+o(1)=.0000115252\ldots+o(1). \tag{D9}
```

El coste inicial excede su umbral en más de $`.0005`$ para el mismo ejemplo. La mejora de D9 es en una ganancia auxiliar tras cambiar el peso. No se puede sumar al margen de otro ejemplo ni deducir una nueva cota para el problema.

## 4. Rellenos que también añaden peso en la unión ocupada

La construcción de [B](../b/informe.md) sugiere una extensión aritmética. Ahora $`Y=\theta U+h`$ con $`0\le h\le1-\theta U`$. Se acepta pagar $`L E h`$ incluso por lo añadido en $`U`$. Para una familia genuina existe $`J\subset H`$ con $`E U_J=\theta E U+O(\sqrt w+n^{-.11})`$ y

```math
 a E U_J-C(U_J)
 \ \ge\ \theta a E U-L E h-\mathcal B(Y)-O(\sqrt w+n^{-.11}). \tag{D10}
```

El conjunto ahora puede depender de $`h`$. Sea $`F=h/(1-\theta U)`$ donde el denominador sea positivo y cero en los demás sitios. Entonces $`0\le F\le1`$, $`Y=F+(1-F)\theta U`$. Proponemos $`Y_J=F+(1-F)U_J`$, que es admisible para R1 sobre $`J`$.

Para un multiplicador cualquiera $`|A|\le1`$ fijado antes del sorteo se tiene

```math
 \sum_{q\in H}\|\mathcal F(A T_q)\|_2^2\ll n^{-.22}.
```

En cada progresión parametrizar $`x=x_q+kq`$, con a lo sumo $`n^{.5}+1`$ índices consecutivos y coeficientes nulos donde se retiró la etiqueta para formar $`T_q`$. Las frecuencias transformadas son $`q\lambda\bmod 1`$ para $`\lambda\in\Lambda\cup\{0\}`$. Son distintas, pues $`q`$ es coprimo con los denominadores y sus productos. La separación circular sigue siendo al menos $`n^{-.78}`$. Por la [gran criba](https://arxiv.org/pdf/1311.6176v1#page=8) en el índice de la progresión,

```math
 \|\mathcal F(A T_q)\|_2^2
 \le \frac{n^{.5}+1+n^{.78}}{n^2}\sum_{x=1}^n |A(x)T_q(x)|^2 .
```

Sumar usando la disjunción de los $`T_q`$. Aplicar ahora el sorteo de (D8) a la suma de los errores cuadráticos para $`A=1`$ y $`A=1-F`$. Se puede usar el mismo conjunto $`J`$ en las dos. Sustituir los representantes por $`U_J`$ cuesta $`O(\sqrt w)`$ por el mismo argumento de (D8). Se obtienen

```math
 |E U_J-\theta E U|+|E Y_J-E Y|+\mathcal B(Y_J-Y)\ll \sqrt w+n^{-.11}.
```

Como $`Y_J-U_J`$ es el peso añadido sobre los huecos nuevos, su media vale $`E h+O(\sqrt w+n^{-.11})`$. Se sigue D10. La selección usa el paso exacto de cada primo aun con pesos que oscilan arbitrariamente dentro de la progresión. No afirma la cota del coste para el bloque alto completo.
