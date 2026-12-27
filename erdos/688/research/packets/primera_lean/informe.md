# B-210 · La opción más barata de cada primo y el exponente

Orquestador, 26 de diciembre de 2026. Base `d0118ce90a496fc6f1634b4fb2d1d7e3705b5975`, copia `b88628d1c27ddd141b19f5700f0ca5d3e56018e1`, versiones 49/7/78. Parto del [§1 de B-196](../choque_entre_bandas/informe.md) y del [uso de la integralidad en B-204](../../reviews/entera_cuarta/informe.md). Hay 55 declaraciones de teorema en trece módulos nuevos, en el espacio `Erdos688.First`. Los módulos reutilizan la cuenta por parejas, la elección de clases, los límites de las bandas y las definiciones originales del problema.

**Alcance.** Se prueba una equivalencia cuantitativa entre dos posibles resultados sobre solapamiento. Las conclusiones sobre el exponente son condicionales. No se afirma una cota positiva uniforme para ninguna de las dos cantidades.

## 1. Dos conjuntos disjuntos de primos

Sea $I=\{1,\ldots,n\}$. Tomo conjuntos finitos y disjuntos de primos $A,T$, una clase por primo y las funciones de conteo $D_A,D_T$ en $I$. Defino
$$
g=(D_A-1)_+,\quad f=(D_A+D_T-1)_+-g,\quad
m=1_{D_A>0}D_T.
$$
Uso aquí **sumas** en $I$, sin dividir por $n$. Así $W=\sum(f+g)$ es la pérdida en la unión de las bandas, $w_A=\sum g$ la pérdida inferior y $M=\sum m$ el coste de atravesar los sitios ocupados por $A$, con multiplicidades de $T$. En los sitios ocupados $m=f$. En los restantes $m=g=0$. Siempre $M+w_A\le W$. Véase [FirstSite](../../../FirstSite.lean).

Para cualquier real $r$, [FirstIdentity](../../../FirstIdentity.lean) prueba
$$
\sum(f-rg)^2+W-w_A+r^2 w_A
=2(r+1)M+R,\qquad
R=\sum (D_T(D_T-1)+r^2D_A(D_A-1)-2rD_A D_T).
$$
Para $r\ge0$, con $s_B=\sum_{p\in B}1/p$, el recuento por parejas en [FirstRound](../../../FirstRound.lean) da
$$
R\le E_r=n(s_T-rs_A)^2+(\#T+r\#A)^2.
$$
Se usan límites superiores en las dos parejas internas y el inferior en las cruzadas. La diagonal interna descartada disminuye el resultado. No hay requisito de que los productos de primos estén por debajo de $n$ en estas identidades finitas.

## 2. Un coeficiente menor por integralidad

Pongo $\beta=\min(1,r^2)$. Olvidando el cuadrado se obtendría $\beta W\le 2(r+1)M+E_r$. La nueva cota, [First.compare_loss](../../../FirstRatio.lean), es
$$
\boxed{\quad\beta W\le C(r)M+\tfrac12 E_r,\qquad
C(r)=\begin{cases}
r^2+r+1 & 0\le r\le 1,\\
3 & 1\le r\le 2,\\
r+1 & 2\le r.
\end{cases}\quad}
$$
La comparación usa **las mismas elecciones** en $M$ y $W$. En particular, para $r=1$ el factor pasa de cuatro a tres. Para $r\ge2$ también se retiene el término $r(r-2)w_A/2$ en el lado izquierdo.

* Para $r\ge2$, $f\le(f-rg)^2+(2r-2)g$. Si $f\le 2g$ basta el segundo sumando. Si $f\ge 2g+1$, se usa $(f-rg-1)^2\ge0$. Después se suma y se aplica la identidad. Véase [FirstBound](../../../FirstBound.lean).
* Para los otros dos tramos se verifica en cada sitio
  $$
  2\beta(f+g)\le(f-rg)^2+f+r^2g+b\,m,\qquad b=2C(r)-2(r+1).
  $$
  Cuando $D_A=0$ basta $f^2\ge f$. Si $D_A>0$ se sustituye $m=f$. Véase [FirstCost](../../../FirstCost.lean).
* En $0\le r\le1$ basta $r^2g\le(f-rg)^2+f$. Para $f\ge g$ es directo. Para $f<g$, $g=1$ implica $f=0$. Si $g>1$, al multiplicar la diferencia por $g-1$ resulta $g(rg-r-f)^2+f(g-1-f)\ge0$.
* En $1\le r\le2$ hay que comprobar $(f-rg)^2+(r^2-2)g+(3-2r)f\ge0$. Si $g\le f\le2g$, los términos después del cuadrado son $(2g-f)(r-1)^2+(f-g)(r-2)^2$. Si $f<g$ se minora el cuadrado por $(g-f)^2\ge g-f$. Si $f>2g$ se usa $(f-2g)^2\ge f-2g$. El resto es no negativo en cada caso. Ambas comprobaciones aparecen en [FirstInteger](../../../FirstInteger.lean).

## 3. Qué significa minimizar

Para cada elección inferior $a$ póngase
$$
M_*(a)=\sum_{q\in T}\min_{0\le z<q}
\#\{x\in I:D_A(x)>0,\ x\equiv z\bmod q\}.
$$
[FirstChoice](../../../FirstChoice.lean) construye una elección superior simultánea de mínimos, conservando las clases inferiores y sin aumentar $M$. El resto $E_r$ es independiente de las clases. Por tanto, para $r>0$,
$$
M_*(a)+w_A(a)\le \min_{\text{clases de }T}W
\le \frac{C(r)M_*(a)+E_r/2}{\beta}.
$$
A la derecha basta evaluar $W$ en una extensión que minimice $M$. No se precisa que esa elección minimice también $W$. A la izquierda se usa $M\ge M_*$ para cada extensión. [FirstFinite](../../../FirstFinite.lean) formula las barreras uniformes mediante cuantificadores sobre funciones. [FirstRatio](../../../FirstRatio.lean) contiene la recíproca con el coeficiente mejorado. La posibilidad de empates no altera la afirmación.

## 4. Bandas y exponente

Fijados $0<u<z<v\le1/2$, sea $A=(n^u,n^z]$, $T=(n^z,n^v]$ en primos. Tomo **la razón límite** $r=\log(v/z)/\log(z/u)>0$. Por [FirstLoss](../../../FirstLoss.lean), $E_r/n\to0$, también para $v=1/2$. Llamo `FirstMargin` a la afirmación de que para todo $w<\rho$, para todo $n$ suficientemente grande en función de $w$ y para todas las elecciones inferiores, $M_*\ge wn$. `LossMargin` usa la pérdida total de toda elección. [FirstLimit](../../../FirstLimit.lean) demuestra
$$
\mathrm{FirstMargin}(u,z,v,\rho)\ \Longrightarrow\
\mathrm{LossMargin}(u,v,\rho)\
\Longrightarrow\ \mathrm{FirstMargin}(u,z,v,\beta\rho/C(r)).
$$
Esto prueba la equivalencia de la existencia de márgenes positivos en esa banda. No da la equivalencia de estos márgenes con una mejora cualquiera de la cota del 688.

Para $0<c\le u$, el margen de la primera opción implica que la proporción de huecos usando todos los primos en $(n^c,n]$ tiene límite inferior al menos $1+\rho-\log(1/c)$ uniformemente en las elecciones. Se usa monotonía de la pérdida y capacidad nominal. Si $e^{-1-\rho}<u$, [FirstBands](../../../FirstBands.lean) obtiene $\limsup\varepsilon_n\le e^{-1-\rho}$ pasando por cortes estrictamente intermedios. [FirstTarget](../../../FirstTarget.lean) verifica además las siguientes consecuencias.

* Si $u\ge 1/e$, **cualquier margen positivo** en la primera opción daría $\limsup\varepsilon_n<1/e$.
* Si $u\ge9/25$ y el margen es $21651248/10^9$, entonces $\limsup\varepsilon_n<3599999999/10^{10}<9/25$ y, al corte $9/25$, toda elección deja más de $4n/10^{10}$ huecos para todo $n$ suficientemente grande. Esas holguras usan sumas racionales de la exponencial.

Las hipótesis tienen que comprobarse en las bandas concretas. Con $u=0{,}368$, $z=0{,}390$, $v=0{,}499$ el producto de masas límite es inferior a $0{,}021651248$, por lo que promediar cada clase sobre sus residuos ya excluye ese margen. Esas bandas sirven para intentar mejorar $1/e$. Para el objetivo $0{,}36$ conviene por ejemplo estudiar $u=0{,}36$, $z=0{,}425$, $v=1/2$, con producto de masas próximo a $0{,}026976$. Que el producto supere el umbral da solo una comprobación necesaria de escala. No es una cota inferior.

## 5. Qué queda

La existencia de una primera clase barata para cada primo permite que sean caras la segunda y las sucesivas. El [control de la cuarta clase](../../reviews/entera_cuarta/alcance.md) no demuestra la hipótesis. El siguiente paso consiste en forzar un coste en la **primera** clase, o bien obtener una pérdida directa en otro conjunto de primos. Sigue abierta la reducción incondicional del exponente.
