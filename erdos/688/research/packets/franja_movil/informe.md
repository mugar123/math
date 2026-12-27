# B-248 · Dos franjas en el corte fraccionario

Orquestador, 27 de diciembre de 2026 UTC. Base de reserva e34fca380878c11c21025a31ad3d6cbb5fd0d59f, rama r20/franja_movil en 515e0d6286c1e7ca03494dea6a8a7c3370182e7d. Versiones 77/11/129. Prueba en Lean a partir del [cruce B-242](../cruce_lean/informe.md) y el [precio B-243](../precio_salto/informe.md). La escala objetivo procede de [B-240](../efectivo/informe.md).

## 1. Objetivo y conclusión

Sea $F=\varepsilon_n^*$ el supremo de los cortes fraccionarios factibles, con valor cero para el conjunto vacío, y $P=n^F$. Para cada primo $p\in(P,n]$ se elige una clase $a_p\bmod p$. Escribo $g(F,a)$ para el número de sitios de $\{1,\ldots,n\}$ fuera de todas las clases. El [teorema sobre los huecos](../../../MobileHoles.lean) demuestra
$$
 \exists N\ \forall n\in\mathbb N,\ n\ge N\quad\Longrightarrow\quad
 \forall a\colon\mathbb N\to\mathbb N,\quad
 g(F,a)>H_0:=\frac{n^2}{2\cdot10^{10} P^3}.
$$
Cada función $a$ da una elección de clases y toda elección en la franja tiene una extensión de este tipo. La potencia real $P$ se utiliza tal cual, sin redondearla. El primo $P$, si lo hay, queda excluido. El umbral $N$ es independiente de $a$. La prueba no calcula $N$.

**Ensayo y posible fallo.** Emplear dos franjas a la derecha del corte con una ventana de traslaciones de longitud $h=\lceil n^{0{,}83}\rceil$. Se necesita que quepan a la vez el redondeo de $h$ y las dos familias en las cotas de B-242. El ensayo falla si, tras elegirlas, $h>H_0$ o el coste de los extremos del intervalo supera el margen. La ficha termina en la desigualdad anterior y en un corolario que permite sustituir la estimación de las ternas.

## 2. Datos para el cruce

Sean $S=(P,2P]\cap\mathbb P$, $T=(n^{0{,}38},n^{0{,}43}]\cap\mathbb P$, $s=|S|$, $t=|T|$. Todas las propiedades siguientes valen simultáneamente para $n$ suficientemente grande.

1. Por [B-236](../../../GapRange.lean), $9/25<F\le3/8$. El [recuento de $S$](../../../MobileCount.lean) usa el teorema cualitativo de los números primos en ambos extremos reales. Para $P$ grande,
$$
 s\ge\frac{9}{10}\frac{2P}{\log(2P)}
       -\frac{11}{10}\frac{P}{\log P}
 \ge \left(\frac32-\frac{11}{10}\right)\frac P{\log P}
 \ge \frac P{4\log P}.
$$
Para la segunda desigualdad basta $\log P\ge5\log2$. Como $\log n=o(n^{9/25-1/3})$ y $n^{9/25}\le P\le n$, se sigue que [se cumple $s^3\ge n$](../../../MobileBounds.lean). La cota es uniforme para el corte móvil.

2. Tenemos $2P\le n^{0{,}38}$. [Las dos franjas](../../../MobileSupport.lean) son disjuntas y su unión está contenida en $(P,n]\cap\mathbb P$. Los primos de $S$ cumplen la condición exacta de admisibilidad de B-242, incluida $p^{25}>n^9$. El peso $\sum_{p\in T}1/p$ tiende a $\log(43/38)$, estrictamente entre $1/10$ y $1$ por $1-38/43\le\log(43/38)\le43/38-1$. Además $t^2\le n^{0{,}86}\le n$.

3. Las [cotas para la ventana](../../../MobileWindow.lean) se siguen de
$$
 40Pt\le40 n^{0{,}805}\le n^{0{,}83}\le h\le2n^{0{,}83}
 \le\frac{n^{0{,}875}}{2\cdot10^{10}}\le H_0\le n .
$$
La última desigualdad usa $P^3\ge n$ independientemente del recuento de primos. También $1\,740\,800 P^2\le n$, pues $P\le n^{3/8}$. El argumento absorbe toda constante fija mediante una desigualdad estricta de exponentes.

4. El [certificado en el extremo](../../../DualCut.lean) se toma para todo el conjunto de primos en $(P,n]$. Por [B-243](../../../JumpPrice.lean), cada sitio pesa como máximo $8/n$. Al [reunir los datos](../../../MobileInput.lean), la última hipótesis del [teorema de cruce](../../../MixTransfer.lean) es $2\cdot10^{10} H_0 P^3\le n^2$, aquí una igualdad. La conclusión es estricta.

## 3. Variante con las ternas truncadas

Para $d_i$ el número de aciertos de $S$ en $i$, defínase
$$
 U(a)=\sum_{\substack{1\le i\le n\\d_i^2\le4s}}d_i(d_i-1)(d_i-2).
$$
La [identidad con el recuento formal](../../../MixTest.lean) incluye las ternas ordenadas y vale cero para $d_i<3$. El [corolario con ternas](../../../MobileTrim.lean) establece que, para todo $n$ suficientemente grande, cualesquiera reales $L,H$ tales que
$$
 n\le L,\qquad H_0\le H\le n,\qquad
 \forall a\ U(a)\le L,\qquad
 2\cdot10^{10}HP^3 L\le n^2s^3
$$
dan $g(F,a)>H$ para toda elección. Los parámetros $L,H$ pueden depender de $n$. Una cota para una sola asignación no satisface la hipótesis universal de esta versión. **La familia aquí llega a $2P$.** La cota de [B-241](../curvatura/informe.md) se probó para el extremo $1{,}21P$. La incorporación de ese resultado exige adaptar y comprobar una de las dos familias. No se usa en la afirmación de §1.

## 4. Comprobaciones y alcance

Dos pasadas locales de los siete módulos con Lean 4.36.0 y avisos como errores, la segunda en orden de dependencias. Los 17 teoremas públicos declaran solo propext, Classical.choice y Quot.sound. Pasaron git diff --check y python3 tools/check_public.py. Quedan la lectura independiente y la reproducción global. Las huellas de los módulos constan en el relevo de productor.

Este recuento mide la pérdida en el mismo corte donde ya falla la relajación fraccionaria. Para obtener una separación hay que mover el corte. El siguiente paso es acotar $P$ por un múltiplo constante de $n^{1/e}$ y descontar el coste de las clases que se incorporan al bajar $F$, incluido el posible primo $P$. Hacen falta ambos controles. Sin ellos no se deduce una nueva cota para $\varepsilon_n$ de §1.
