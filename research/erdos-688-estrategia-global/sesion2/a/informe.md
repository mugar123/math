# A · Emparejamiento determinista del producto de D11 con el exceso

Sesión 2. Prueba escrita para la [hipótesis de D11](../../sesion1/d/fases.md), en sus franjas originales y **sin trasladar aleatoriamente los factores**. La identidad (A13) controla la contribución cruzada de una parte de los armónicos, incluida una selección posterior a las fases. Localiza el resto en otra onda explícita. No demuestro que ese resto tienda a cero.

## 1. Restricción en todas las progresiones completas

Sean $`P=(n^{.368},n^{.39}]`$, $`H=(n^{.50},n^{.60}]`$ en primos, con masas recíprocas de límites $`a,b`$. En $`I=[1,n]\cap\mathbb Z`$ se usa la media $`E`$, $`e(x)=\exp(2\pi i x)`$ y $`\widehat Y(\lambda)=E(Y(x)e(-\lambda x))`$. Para una clase $`X_q`$ de cada $`q\in H`$, escribo

```math
 D=\sum_{q\in H} X_q,\qquad U=1_{\{D>0\}},\qquad G=D-U,\qquad w=E G.
```

Sea $`W(x)=\sum_{\lambda\in\Gamma} c_\lambda e(\lambda x)`$, con $`\Gamma`$ una colección finita de frecuencias distintas de separación circular al menos $`1/n`$. Entonces

```math
 \boxed{E D|W|^2\ll \|c\|_2^2+\frac{\#H}{n}\|c\|_1^2.}
 \tag{A9}
```

**Demostración.** En $`X_q`$ escribir $`x=z_q+qk`$, con $`1\le z_q\le q`$, $`0\le k\lt K_q`$. Tomar $`M_q=2\lceil n/q\rceil`$ y $`b_q(j)=(1-|j|/M_q)_+`$ en los enteros. Sobre los índices usados $`b_q(k)\ge1/2`$. La suma $`\sum_j b_q(j)e(j\theta)`$ es el cuadrado del módulo de $`\sum_{j=0}^{M_q-1}e(j\theta)`$ dividido por $`M_q`$. Por tanto, al abrir el cuadrado se puede reemplazar cada $`c_\lambda e(\lambda z_q)`$ por $`|c_\lambda|`$ para mayorar la suma ponderada. Con $`W_+(x)=\sum_\lambda |c_\lambda|e(\lambda x)`$ queda

```math
 \sum_{x\in X_q}|W(x)|^2
 \le 2\sum_{j\in\mathbb Z} b_q(j)|W_+(qj)|^2.
```

El índice cero cuesta $`2\|c\|_1^2`$ por primo. Los demás dan enteros no nulos de módulo menor que $`4n`$. Cada uno aparece a lo sumo dos veces para $`n`$ grande, pues tres primos mayores que $`\sqrt n`$ no pueden dividirlo. Por [gran criba, proposición 3.1](https://arxiv.org/pdf/1311.6176v1#page=8) en ese intervalo, el resto cuesta $`O(n\|c\|_2^2)`$ sumado sobre todas las clases. Esta prueba usa un mayorante común de Fejér, como en la [propuesta previa de C, §4](../../c/revision_a.md), aquí aplicado al cuadrado de cualquier onda.

Por Cauchy respecto de $`G`$ y dualidad euclídea,

```math
 |E G W|\ll\sqrt w(\|c\|_2+\sqrt{\#H/n}\|c\|_1),
 \qquad
 \sum_{\lambda\in\Gamma}|\widehat G(\lambda)|^2
       \ll w(1+\#\Gamma\,\#H/n).
 \tag{A10}
```

Escribo $`\Lambda=\{j/p:p\in P,1\le j\lt p\}`$, de separación al menos $`n^{-.78}`$. La [cota para el grado entero](../../a/informe.md) da $`\|\widehat D\|_{\ell^2(\Lambda)}\ll n^{-.01}\log n`$. En particular, si $`w=o(1)`$,

```math
 \sup_{\substack{\Gamma\subset\Lambda\\ \#\Gamma\le n^{.40}\log n}}
   \sum_{\lambda\in\Gamma}|\widehat U(\lambda)|^2
       \ll w+n^{-.02}\log^2 n .
 \tag{A11}
```

Se usa $`\#H\ll n^{.60}/\log n`$. No se supone pequeña la proyección en toda $`\Lambda`$. Por ejemplo se pueden retirar, a este coste, los $`\lfloor n^{.01}\rfloor`$ coeficientes de mayor módulo en cada primo simultáneamente.

## 2. Interpolación del producto sin truncar los perfiles

Conservo sin cambios $`\beta=8/(ab)`$, $`f_p(z)=pE(U1_{x\equiv z\bmod p})-EU`$ y $`A_p=1-\beta f_p`$ de D11. Se tiene $`A_p\ge1/2`$ eventualmente, $`E_p f_p=0`$ y $`\sum_p E_p f_p^2\le2`$, donde $`E_p`$ es la media en $`\mathbb Z/p`$. Esto se deduce de [B1](../../sesion1/b/informe.md) y gran criba.

Para $`|t|\le\tau`$ escribo $`B_p=A_p^{it}`$, $`m_p=E_p B_p`$. En $`\mathcal T=\prod_{p\in P}\mathbb Z/p`$, con media uniforme $`\mathbb E`$, pongo

```math
 H_{p,s}=m_p+s(B_p-m_p),\qquad
 H_s=\prod_p H_{p,s},\qquad H_{-p,s}=\prod_{\ell\ne p}H_{\ell,s}
 \qquad(0\le s\le1).
```

Todos estos productos tienen módulo a lo sumo uno. La evaluación en el intervalo usa $`z_p=x\bmod p`$. La discrepancia $`\rho(t)`$ de D11 es el supremo de $`|E(VH_1)-\mathbb E(VH_1)|`$ sobre los tests complejos

```math
 V(z)=v_0+\sum_{p,j}v_{p,j}e(-jz_p/p),\qquad
 |v_0|\le1,\quad |v_{p,j}|\le1/p.
```

No se impone simetría conjugada porque $`H_1`$ es complejo. También consideraré el supremo alternativo $`\rho_2(t)`$ sobre $`|v_0|^2+\sum|v_{p,j}|^2\le1`$, es decir, la norma euclídea de la misma diferencia de vectores. Por Cauchy $`\rho\le\sqrt{1+\sum_p1/p}\,\rho_2`$. En ambas familias las dos normas cuadráticas de $`V`$ están acotadas por gran criba y Parseval.

Defino las proyecciones centradas sobre un solo módulo

```math
 I_p F(z)=pE(F(x)1_{x\equiv z\bmod p})-EF,\qquad
 P_p F(z)=\mathbb E(F\mid z_p=z)-\mathbb E F .
```

Para el test y los datos fijados, formar

```math
 \begin{aligned}
 T_{p,s}&=(I_p-P_p)(V H_{-p,s}),
 \\ \psi_p&=(B_p-1)/f_p \quad\text{con valor }-it\beta
                       \text{ donde }f_p=0,
 \\ S_p&=\int_0^1\big(\psi_pT_{p,s}-E_p(\psi_pT_{p,s})\big)\,ds,
 \qquad S=\sum_{p\in P}S_p .
 \end{aligned}
```

El argumento de $`I_p`$ usa la evaluación física y el de $`P_p`$ la función en el producto. Las constantes en las cotas siguientes pueden depender de $`\tau`$. Escribo $`S(x)=\sum_{\lambda\in\Lambda}s_\lambda e(\lambda x)`$.

**Norma de la onda.** Se tiene

```math
 \sum_\lambda |s_\lambda|^2
   =\sum_p E_p|S_p|^2\ll_\tau 1 .
 \tag{A12}
```

En efecto $`\|\psi_p\|_\infty\le 2\beta|t|`$ por la derivada a lo largo del segmento real. Para la parte común $`V H_s`$ en lugar de $`V H_{-p,s}`$, la suma de las energías de las proyecciones está acotada por $`O(1)`$ por el Gram de $`\Lambda`$ y Parseval en el producto. En la diferencia el factor que falta cuesta

```math
 |H_{-p,s}-H_s|\le |1-H_{p,s}|
       \ll_\tau |f_p|+E_p|f_p|.
```

Antes de centrar, la media física de la diferencia multiplicada por $`V`$ está por tanto acotada en módulo por

```math
 C_\tau (|f_p(z)|+E_p|f_p|)
              \big(E|V|+|I_p(|V|)(z)|\big).
```

El sumando con $`E|V|`$ tiene energía total acotada por $`\sum_p E_p f_p^2\le2`$, salvo un factor constante. En el otro sumando basta $`|f_p|\le1`$ y la cota $`\sum_p E_p|I_p(|V|)|^2\ll E|V|^2`$ por gran criba. Lo mismo vale en el producto independiente usando $`P_p`$. Centrar es una contracción en norma dos e integrar preserva la cota. Se obtiene (A12) sin suponer una cota puntual del test.

**Identidad.** Derivar contra $`s`$ da

```math
 \frac{d}{ds}\left[E(V H_s)-\mathbb E(V H_s)\right]
 =\sum_p E_p\big((B_p-m_p)T_{p,s}\big)
 =\sum_p E_p(f_p\psi_p T_{p,s}).
```

La primera igualdad sigue de la media nula de $`B_p-m_p`$. La segunda usa $`E_p T_{p,s}=0`$. Al integrar, el término en $`s=0`$ es $`O(n^{-.22}\log n)`$ porque $`H_0`$ es constante y el Gram da $`EV-\mathbb E V=O(n^{-.22}\log n)`$. El término integrado vale

```math
 \sum_p E_p(f_p S_p)=E(U S)=E(D S)-E(G S).
```

Esta última identidad usa los perfiles reales de la máscara. El término con $`D`$ cuesta $`O_\tau(n^{-.01}\log n)`$ por (A12) y separación del grado.

Ordenar los $`s_\lambda`$ por módulo decreciente, con desempate arbitrario, y anular los primeros $`\lfloor n^{.40}\log n\rfloor`$. Llamo $`S^\circ`$ al resto y $`s^\circ`$ a sus coeficientes. Por (A10) la parte retirada cuesta $`O_\tau(\sqrt w)`$ en el emparejamiento con $`G`$. He probado

```math
 \boxed{\left|\rho(t)-\sup_V|E(G S^\circ)|\right|
 \ll_\tau \left(\sqrt w+n^{-.01}\log n\right).}
 \tag{A13}
```

La misma conclusión vale para $`\rho_2`$ y sus tests. Antes de anular coeficientes el residuo es **lineal** en $`V`$ y contiene las diferencias entre los promedios en cada clase física y en el producto de un test común con un factor omitido.

## 3. Necesidad de una contribución distribuida

Por (A12) y el orden de retirada,

```math
 \|s^\circ\|_\infty\ll_\tau n^{-.20}/\sqrt{\log n}.
```

Si en una sucesión $`\rho(t)\ge\epsilon>0`$, con $`|t|\le\tau`$ y $`w=o(1)`$, existen tests $`V`$ para los que $`|E(G S^\circ)|\ge\epsilon/2`$ eventualmente.

### 3.1. Coste de representar la parte repetida sobre el intervalo

Definir $`g=G/D`$ en $`U`$ y cero fuera, y $`b_n=\sum_{q\in H}1/q`$. Es necesario que

```math
 \sum_{j=0}^{n-1}|\widehat g(j/n)|
       \gg_{\epsilon,\tau} n^{.01}/\log n .
 \tag{A14}
```

En efecto, la separación de las fracciones no triviales $`j/q`$ da para todo $`\alpha`$

```math
 |\widehat{(D-b_n)}(\alpha)|\ll n^{-.40}\log n .
```

Es el [argumento de C17](../../../erdos-688-dos-franjas/retornos/c/espectro.md) en estas franjas. En $`Q\le q\lt 2Q`$ se expande cada clase omitiendo su frecuencia cero. La suma geométrica normalizada, con el factor $`1/q`$, cuesta $`O(1/Q)`$ en la fracción más próxima y $`O(Q\log n/n)`$ en las demás por separación $`1/(4Q^2)`$. Se suman los bloques diádicos.

Ahora $`|E(g S^\circ)|\ll_\tau \sqrt w`$ por $`E|g|^2\le w`$ y gran criba. Por otra parte, $`\sum_\lambda |s^\circ_\lambda|\ll_\tau n^{.39}`$. Expandir $`g`$ en los caracteres de $`\mathbb Z/n`$ da

```math
 |E(G S^\circ)|
 \le b_n|E(g S^\circ)|
     + O_\tau\left(n^{-.01}\log n
                  \sum_{j=0}^{n-1}|\widehat g(j/n)|\right).
```

Esta cota también admite una expansión exacta de $`g`$ en frecuencias reales arbitrarias, con la suma de módulos correspondiente.

### 3.2. Coste de representar las restricciones en progresiones completas

Tomar $`L\to\infty`$ con $`Lw=o(1)`$ y una constante $`C_{\tau}`$ mayor que el doble de la cota de $`\|s^\circ\|_2`$ en (A12). En cada fila, con $`x_q(k)=z_q+qk`$, poner

```math
 g_q(k)=g(x_q(k))
  1_{\{L\lt |S^\circ(x_q(k))|\lt C_{\tau} n^{.195}\}}.
```

Sea $`\mathcal A`$ cualquier lista de hasta $`n^{.003}`$ pares reales, elegida incluso a la vista de las ondas, clases y tests. Llamo admisible para un primo $`q`$ toda aproximación

```math
 m_q(k)=\sum_{(\alpha,\gamma)\in\mathcal A}
                b_{q,\alpha,\gamma}e((\alpha q+\gamma)k),
 \qquad
 \sum_{(\alpha,\gamma)\in\mathcal A}|b_{q,\alpha,\gamma}|
     \le n^{.0002}.
```

Sea $`J`$ el conjunto de primos de $`H`$ para los que **ninguna** aproximación admisible verifica

```math
 \frac1{K_q}\sum_{k\lt K_q}|S^\circ(x_q(k))|
                   |g_q(k)-m_q(k)|\le 1/\log n .
```

Entonces en la sucesión con discrepancia se tiene

```math
 \boxed{\sum_{q\in J}\frac1q\gg_{\epsilon,\tau}1.}
 \tag{A15}
```

En particular se permite un presupuesto de coeficientes que crece como potencia fija, por lenta que sea la convergencia de $`w`$. El corte de frecuencias en (A13) es lo que permite esa uniformidad.

**Demostración.** En el emparejamiento $`E G S^\circ`$ los sitios de amplitud hasta $`L`$ cuestan $`Lw`$, y los de amplitud al menos $`C_{\tau} n^{.195}`$ cuestan $`o(1)`$ por [C3](../../c/revision_a.md), normalizando los coeficientes. Los dos errores son absolutos, aun reteniendo solo algunas filas. Por [A2 de la primera sesión](../../sesion1/a/informe.md), la contribución con los $`m_q`$ elegidos fuera de $`J`$, sumada en módulo por fila y dividida por $`n`$, está acotada por

```math
 \ll_{\tau} n^{.0002}
    (n^{-.20}/\sqrt{\log n}+n^{-.0003})=o(1).
```

El error ponderado de esas filas es $`O(1/\log n)`$, pues $`\sum_q K_q=O(n)`$. Restableciendo los dos extremos de amplitud en $`J`$, queda $`|E D_J g S^\circ|\ge\epsilon/2-o(1)`$ para $`D_J=\sum_{q\in J}X_q`$.

Pero $`D_Jg=D_J-Y_J`$, con $`Y_J=D_J/D`$ en $`U`$ y cero fuera. La cota de proyección del grado entero vale uniformemente para $`D_J`$, ya que se suman módulos por primo. Por tanto

```math
 |E D_Jg S^\circ|
 \le o(1)+\|S^\circ\|_{L^2(E)}\sqrt{E Y_J^2}
 \ll_{\tau} o(1)+\sqrt{\sum_{q\in J}1/q+\#H/n}.
```

He usado $`Y_J^2\le D_J`$. Esto da (A15) incluso con todas las elecciones auxiliares dependientes entre sí.

## 4. Dos retiradas sucesivas y una limitación

El mismo operador permite una retirada **anterior** a la multiplicación por $`\psi_p`$. Para cada $`p`$ escoger $`\Gamma_p`$ como en [(C4) o (C5) de C](../c/informe.md), y anular en $`T_{p,s}`$ los armónicos de índices en $`-\Gamma_p`$. Pueden elegirse a la vista del test, por ejemplo sobre $`\int_0^1 T_{p,s}\,ds`$. Por la primera identidad de la derivada y Cauchy, el coste en el término integrado está acotado por

```math
 \left(\sum_p\sum_{j\in\Gamma_p}|\widehat B_p(j)|^2\right)^{1/2}
 \left(\sum_p E_p\left|\int_0^1T_{p,s}\,ds\right|^2\right)^{1/2}
 =o(1).
 \tag{A16}
```

El primer factor es pequeño por (C4) o (C6), el segundo está acotado por la prueba de (A12). Se mantiene la media nula, así que las identidades posteriores valen para la nueva onda salvo este error. Se pueden aplicar después (A13)–(A15), con el error adicional $`o(1)`$. Se han mantenido intactos todos los factores de $`H_{-p,s}`$.

La restricción sobre el número de frecuencias en (A10) no se puede suprimir allí. Si las clases altas pasan por un mismo entero $`x_0`$, tomar $`c_\lambda=e(-\lambda x_0)/\sqrt{\#\Lambda}`$ en toda $`\Lambda`$. Entonces $`E D|W|^2\ge\#H\#\Lambda/n\to\infty`$, aun con $`w=o(1)`$. En el mismo ejemplo $`|E G W|/\sqrt w=\sqrt{(\#H-1)\#\Lambda/n}\to\infty`$. Ese ejemplo sí satisface D11 por su pequeña energía inicial. Las condiciones (A14)–(A16) tampoco fuerzan por sí solas el control del emparejamiento denso. El paso pendiente consiste en usar que las discrepancias locales que definen $`S`$ proceden de los mismos perfiles que $`G`$.

## 5. Control reproducible

El [control](control.py) verifica en ejemplos pequeños el mayorante de Fejér y la identidad integrada exacta del §2, conservando el término inicial y el término con $`D`$. Usa tres primos bajos para que la regla de Simpson integre sin error algebraico el polinomio de grado dos, y $`\beta=1/2`$ para mantener positivos los factores en los ejemplos. Se emplea aritmética de punto flotante con tolerancia explícita. Ejecutar Python 3 con `python3 control.py` o `python3 -O control.py`. La opción `--self-test` altera intencionadamente la identidad y debe dar código 10. El control no verifica los límites asintóticos.
