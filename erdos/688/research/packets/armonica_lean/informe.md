# B-219 · Tres familias y el déficit de la media armónica

Orquestador, 26 de diciembre de 2026. Base `b81c7463d7c896fa1b36cb570940fb94e4adb5cf`, copia `ed8654886fd104af173be3df69ae87719f291e0e`, versiones 55/8/90. Quince módulos y 55 teoremas nuevos en `Erdos688.Harmony`. Parto de [B-210](../primera_lean/informe.md) y de [B-214](../../reviews/equilibrio/alcance.md). Se admiten **todas** las clases. Esta vez se estudian todos los sitios a la vez. A efectos de la puntuación se permite optimizar los primos superiores uno a uno.

## 1. Qué se pretende separar de cero

Sean $X,Y,T$ tres conjuntos finitos y disjuntos de primos. Fijada una clase por primo, cada $i$ de $[1,n]$ tiene grados $x=D_X(i)$, $y=D_Y(i)$, $b=D_T(i)$, y escribimos $d=x+y$. Para repartir los cruces de $T$ con la unión inferior se usan los dos sumandos
$$
r(x,y)=\left(\frac{4xy}{d}-1\right)_+,\qquad
k(x,y)=\min\left(d,1+\frac{(x-y)^2}{d}\right),\qquad r+k=d.
$$
Para $d=0$ ambas funciones valen cero. El perfil que da puntos es $r$. Es positivo exactamente cuando aparecen los dos grupos inferiores. Si $x=y>0$, cada acierto superior recibe $d-1$ puntos. Cualquier desequilibrio cuesta y, si un grupo falta, no queda recompensa. Así,
$$
V=\sum_i b\,r(x,y),\quad C=\sum_i b\,k(x,y),\quad
M=\sum_i b\,1_{d>0},\quad W=\sum_i(d+b-1)_+.
$$
Usamos **sumas**. Se cumple $M\le C$ y $V+C=\sum_i bd$. Véanse [HarmonySite](../../../HarmonySite.lean), [HarmonySum](../../../HarmonySum.lean) y [HarmonyScore](../../../HarmonyScore.lean).

Para $X,Y$ fijos con sus clases, definimos la puntuación máxima por primo superior como el máximo de $\sum_{i\equiv t\bmod p}r(x,y)$ entre $0\le t<p$. La suma de los máximos se puede alcanzar a la vez, ya que las clases de $T$ no modifican $r$. [HarmonyPick](../../../HarmonyPick.lean) lo expresa con un selector de residuos en rango. Un techo válido para todos los selectores maximizadores vale también para las clases iniciales de cualquier tamaño. Se conservan las clases inferiores y se reemplazan solo las superiores. No se presupone que eso mejore su cobertura.

## 2. Cota finita y constante óptima para una desigualdad puntual

Para dos enteros no negativos sea $P(i,j)=(i-j)^2-i-j$. [HarmonyUpper](../../../HarmonyUpper.lean) da
$$
2b\,k(x,y)\le5(d+b-1)_+ +3P(x,y)+P(d,b).\tag{1}
$$
Para $d\ge2$ ponemos $t=(x-y)^2$, $a=t/d\in[0,d]$. Se tiene $2ba\le3da+(b-d)^2$ porque si $2b>3d$ basta usar $a\le d$ y completar $(b-2d)^2$. El lado derecho de (1) es $d+4b-5+3t+(b-d)^2$. Para $b\ge2$ alcanza $2b(1+a)$ por la desigualdad anterior. Para $b=1$ se usa $a\le t$ y para $b=0$ basta $d+d^2\ge5$. Si $d=0$ el segundo término de corrección es $b(b-1)$ y si $d=1$ el lado derecho es $2b+b^2$.

[HarmonySharp](../../../HarmonySharp.lean) fija la familia exacta de comparaciones
$$
b\,k(x,y)\le c(d+b-1)_+ + pP(x,y)+qP(d,b)
$$
para **todos** los triples de grados naturales, con $c,p,q$ reales libres. Se exige $c\ge5/2$. En efecto $(x,y,b)=(m,0,2m)$ fuerza $p+q\ge2$ al comparar los términos cuadráticos. El término lineal a controlar es $-(p+3q)m$. En $(1,1,1)$ queda $1\le 2c-2p-2q$. En (1) se consigue la igualdad con $p=3/2,q=1/2$. Esto no impide una mejora al sumar sobre los sitios, con correcciones distintas o mediante información aritmética.

Pongamos $s_B=\sum_{p\in B}1/p$, $A=X\cup Y$ y $E(B,F)=n(s_B-s_F)^2+(\#B+\#F)^2$. Por el recuento de parejas de [FirstRound](../../../FirstRound.lean), $\sum_iP(D_B,D_F)\le E(B,F)$ para conjuntos disjuntos. De aquí
$$
M\le C\le \frac52 W+\frac32 E(X,Y)+\frac12 E(A,T),\qquad
|V+C-ns_As_T|\le\#A\,\#T.\tag{2}
$$
En particular, no se ha supuesto independencia de los grados.

## 3. Comparación de márgenes y alcance para el exponente

Fijamos $0<u<j<z<v\le1/2$. Tomamos las bandas consecutivas $(u,j],(j,z],(z,v]$ en la escala $\log p/\log n$. Se pide
$$
 \log(j/u)=\log(z/j),\qquad \log(z/u)=\log(v/z).
$$
Por ejemplo $u,ua,ua^2,ua^4$ para $a>1$ con $ua^4\le 1/2$. [HarmonyTarget](../../../HarmonyTarget.lean) comprueba también el ejemplo $u=37/100,\ a=21/20$. Las masas tienden a $s,s,2s$ con $s=\log(j/u)$. Los términos de error de (2) son $o(n)$ **uniformemente en las clases** por [HarmonyBands](../../../HarmonyBands.lean) y [HarmonyFrame](../../../HarmonyFrame.lean).

Escribimos $G=\log(z/u)\log(v/z)$ y decimos que vale el margen $\rho$ si, para cada $w<\rho$, para todo $n$ suficientemente grande y todas las elecciones inferiores, la suma de las puntuaciones máximas no supera $n(G-w)$. En el sentido de límites inferiores uniformes, [HarmonyLimit](../../../HarmonyLimit.lean) prueba las tres implicaciones
$$
 M/n\ge\rho\ \Longrightarrow\ G-V/n\ge\rho
 \ \Longrightarrow\ W/n\ge2\rho/5,\qquad
 W/n\ge\rho\ \Longrightarrow\ G-V/n\ge\rho/3.
$$
La última usa B-210 con cociente uno. Por tanto conseguir **algún** margen positivo para la puntuación equivale a forzar pérdida positiva en la banda. La eliminación de la elección superior reemplaza el problema por un máximo sobre las clases inferiores.

Según [HarmonyCut](../../../HarmonyCut.lean) y [HarmonyTarget](../../../HarmonyTarget.lean), si el margen es $\rho$ y $e^{-1-2\rho/5}<u$ entonces
$$
 \limsup_n\varepsilon_n\le e^{-1-2\rho/5}.
$$
Para $u\ge 1/e$ bastaría demostrar cualquier $\rho>0$. [HarmonyRange](../../../HarmonyRange.lean) también verifica el **límite de esta deducción**. Puesto que $V\ge0$, el margen satisface $\rho\le G$. Para $u\ge9/25$, $G\le\frac14\log^2(25/18)<11/400$ y la expresión $e^{-1-2\rho/5}$ es mayor que $0{,}3638$. Para $u<9/25$ nuestra deducción exige todavía $e^{-1-2\rho/5}<u$, condición que no se obtiene por desplazar la banda sin volver a justificar los márgenes. En particular el mecanismo directo en un solo tramo sobre el corte objetivo no alcanza $0{,}36$.

## 4. Una restricción independiente y el límite de esta vía

¿Qué pasa si dejamos empezar la banda antes de $0{,}36$? Hay una obstrucción general. Sea $0<u<v\le1$ y sea $\sigma$ cualquier margen uniforme de pérdida en $(u,v]$, en el sentido de B-210. Poniendo $t=u/v$ y $R=\log(v/u)$ se tiene
$
 1+\sigma\le R+t,\qquad t\exp(-t)\le\exp(-1-\sigma).
$
En efecto, [HarmonyGreedy](../../../HarmonyGreedy.lean) aplica la elección sucesiva de [RepairGreedy](../../../RepairGreedy.lean) al intervalo entero. Hay una elección que deja como máximo $(t+o(1))n$ huecos. En esa elección la pérdida es a lo sumo la capacidad nominal menos la unión cubierta. Dividir por $n$ y aplicar [RepairScale](../../../RepairScale.lean) da la primera desigualdad. Si $v\le 1/2$ y el corte resultante es **menor que $u$**, entonces $\exp(-t)<v\le 1/2$ y $t>\log 2$. Para $t<1$ se obtiene
$
 \frac{\log 2}2<t\exp(-t)\le\exp(-1-\sigma).
$
[HarmonyReach](../../../HarmonyReach.lean) usa $\exp(\log 2-t)\ge 1+\log 2-t$ y $(t-\log 2)(1-t)>0$. Todo el argumento hasta aquí se aplica a una única banda de pérdida uniforme sin exigir tres familias ni equilibrio.

Ahora volvemos a $\sigma=2\rho/5$. Por la no negatividad de $V$ y el producto de dos cantidades de suma $R$, $\sigma\le R^2/10$. De $t>\log 2$ sale $R<1/2$. La exigencia de que el corte sea menor que $u$ fuerza a la vez
$
 R<1-\log 2+\sigma\le 1-\log 2+R^2/10.
$
Así $R<0{,}3169$. Entonces
$
 \boxed{0{,}3642<\exp(-1-0{,}3169^2/10)<\exp(-1-2\rho/5)} .
$
[HarmonyBarrier](../../../HarmonyBarrier.lean) comprueba las cifras por desigualdades racionales, incluida $\exp(-a)\ge(1-a/16)^{16}$ para el pequeño $a=0{,}3169^2/10$. El techo alcanzable por esta fórmula no puede llegar a $0{,}36$ con **ninguna** elección de los cuatro extremos. Es una restricción de la deducción por (1) en un solo tramo. No da una cota inferior sobre $\limsup\varepsilon_n$, ni invalida que un margen positivo en un tramo adecuado pueda mejorar $1/e$.

## 5. Controles y siguiente prueba

Se ejecutó Lean 4.36.0 con avisos como errores, una vez por módulo con sus dependencias, seguido de las comprobaciones del árbol y del formato. Cada teorema tiene consulta de axiomas. El contraste puntual de optimalidad detectó en la primera versión la omisión de $2qm$ en el error lineal. Se corrigió antes de la integración. Las comprobaciones de entrega y el dictamen independiente se registran aparte.

El primer problema pendiente es demostrar un déficit **positivo** para el máximo por primo. La criba más barata de B-210 solo distingue entre $d=0$ y $d>0$. Con el nuevo perfil importa también cómo se reparte $d$ entre las dos bandas. El ensayo inmediato es buscar una incompatibilidad entre las puntuaciones máximas de cortes distintos, manteniendo la misma clase por primo de $T$ en cada comparación. No se ha reducido la cota general.
