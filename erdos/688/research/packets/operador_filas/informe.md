# B-266 · Un máximo por primo y el cambio entre tres y cuatro sumandos en dos filas

Orquestador, 27 de diciembre de 2026 UTC. Lote 125. Base de reserva `d0e8f751edc90b140e631c393f666304900fa8ce`, copia `c3a0c307211fca247066c139008e58c1db104987`, versiones 88/13/162. Prueba escrita de autor.

**Pregunta y ensayo.** Para una función de norma cuadrática uno, concentrada en pocos puntos, se estudia el máximo de su media en una clase elegida por cada primo. ¿Puede mantenerse grande? Una pérdida sublineal en una franja fuerza el extremo superior de ese máximo. Busqué separarlo de su cota por el efecto de sumar índices de clases distintas. El ensayo que distingue las dos primeras longitudes relevantes toma dos términos de una fila y uno o dos de otra, pide una igualdad en los enteros y permite elegir el objetivo después de ver las clases.

**Qué se obtiene.** Hay un cambio abrupto en el propio extremo necesario. Con cuatro sumandos, dos y dos, rige una ley común de sumas para casi todas las parejas de primos, **uniforme en todos los objetivos**. Se pueden usar marcas arbitrarias de posición, incluidas marcas del grado, si son comunes a las filas. Con tres sumandos, dos y uno, la densidad de representaciones tendría que divergir en una clase de objetivos para casi todas las parejas, incluso quitando los sitios de grado extremo. En una sola fila tres sumandos sí obedecen a la ley común. La discrepancia que impide suprimir el cuarto sumando es justamente la de las medias en filas de paso $pq$. No se ha refutado ese extremo ni reducido $1/e$.

## 1. Selección de la mejor clase

En $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_I$. Primero basta una franja $\mathcal P$ de primos $n^u<p\le n^v$, con $1/e<u<v<1/2$. Escribo $s=\sum_{\mathcal P}1/p=\log(v/u)+o(1)$ y $\rho=n^{2v-1}+n^{-u}$. Para $f\ge0$ pongo
$$
 A_p f(x)=\frac pn\sum_{y\in I,\ y\equiv x\ (p)}f(y),\quad
 Mf(x)=\max_{p\in\mathcal P} A_p f(x),\quad
 \mathcal L(f)=\sum_{p\in\mathcal P}\frac1p\max_{b\bmod p} A_p f(b).
$$
Una asignación elige una clase $a_p$ por primo. Sean $I_p$ su indicador en $I$, $D=\sum I_p$, $U=1_{D>0}$, $g=D-U$, $w=E g$. Por el teorema chino y un redondeo por pareja distinta,
$$
 ED=s+O(\rho),\qquad Eg^2=ED(D-1)-w=s^2-w+O(\rho).
$$

Para cada $p$ elijo una clase de máximo en $\mathcal L$. El coste es
$$
 \mathcal L(f)=\max_{\rm asignaciones} E Df,\qquad
 EMf\ge(1-s-O(\rho))\,\mathcal L(f).                                    \tag{1}
$$
En efecto, dentro de la fila de $p$ al menos $(n/p)(1-s-O(\rho))$ sitios no pertenecen a ninguna de las demás filas seleccionadas, por la cota de unión y $p|\mathcal P|/n\le n^{2v-1}$. En esos sitios disjuntos se puede cobrar la puntuación completa de $p$.

Si $E f^2=1$ y $E f=o(1)$, en particular si su soporte es $o(n)$, para toda asignación de máximo
$$
 \boxed{\quad 2s(s-\mathcal L(f))=
    \|g-sf\|_2^2+w-2s E Uf +O(\rho).\quad}                               \tag{2}
$$
Se obtiene expandiendo el cuadrado. Así $\mathcal L(f)\le s+o(1)$ y la casi igualdad obliga a la vez a $w=o(1)$ y a $f=g/s+o_{L^2}(1)$. Recíprocamente, si alguna asignación tiene $w=o(1)$, entonces $g/\|g\|_2$ tiene soporte $o(n)$ y consigue $\mathcal L(f)=s+o(1)$, evaluando en sus clases y usando la cota superior. Una separación fija del extremo de $\mathcal L$ en sucesiones de ese tipo, incluso para una franja, daría $\limsup\varepsilon_n<1/e$. En efecto una sucesión de coberturas tendiendo al límite $1/e$ pierde $o(n)$ incidencias en total por la suma de recíprocos de primos, y la pérdida en la franja es aún menor. Una cota $EMf=o(1)$ sería suficiente por (1). No se invierte esa última implicación.

## 2. Enunciado sobre sumas en el extremo

En adelante
$$
        1/e<u<v<3/8,\qquad h=3v-1,\qquad m=1-2v,\qquad
        h/2<\gamma<m/4,\qquad T=n^\gamma .
$$
Se puede escoger $\gamma$ porque $2h<m$. Por ejemplo $u=0{,}368$, $v=0{,}370$, $\gamma=0{,}060$. Separamos $\mathcal P$ en $A,B$ de masas $s_A,s_B$ separadas de cero. Se puede partir la franja en dos intervalos fijos o hacer la partición después de conocer las clases. Denoto por $D_A,D_B$ los grados respectivos. Sigo midiendo $w$ en la unión de ambas familias.

En toda suma se prolongan los pesos por cero fuera de $I$. Defino
$$
 f_0=\frac{D_B}{s_B},\qquad \nu=\frac{D_A D_B}{s_A s_B},
 \qquad f_*=\frac{(D_B-1)_+}{s_B}\,1_{D\le T}.
$$
El peso $f_*$ está soportado en $o(n)$ sitios y tiene norma dos $1+o(1)$ cuando $w=o(1)$, por (2) aplicado a $B$ y el recorte de §3. También $E D_A f_*=s_A+o(1)$ en ese caso. Es por tanto un testigo de la casi igualdad de (2) para $A$, salvo una normalización $1+o(1)$.

Para cada factor $i$ del experimento se toma **una función común** $\phi_i:I\to\mathbb C$, $|\phi_i|\le1$, y se definen los dos pesos
$$
 F_i=f_0\phi_i,\qquad G_i=\nu\,1_{D\le T}\phi_i .
$$
Las marcas $\phi_i$ pueden diferir entre factores y se pueden fijar después de conocer el sistema completo, antes de variar las filas. Se permite en particular $F_i=f_*$, mediante la marca $1_{D\le T}(D_B-1)_+/\max(1,D_B)$. Para $p\in A$ pongo $L_p=\{x\in I:x\equiv a_p\bmod p\}$. Se suman variables ordenadas, permitiendo repeticiones. Para $k\ge2$ defino la suma global
$$
 R_k(d)=\frac1{n^{k-1}}\sum_{x_1+\cdots+x_k=d}\prod_i G_i(x_i).
$$
Para $p,q\in A$ distintos defino
$$
 R_{p;k}(d)=\frac{p^{k-1}}{n^{k-1}}\sum_{\substack{\sum x_i=d\\ x_i\in L_p\ (\forall i)}}\prod_i F_i(x_i),
 \qquad
 R_{p,q;j,k}(d)=\frac{p^j q^k}{n^{j+k-1}}\!
 \sum_{\substack{\sum x_i=d\\ x_1,\ldots,x_j\in L_p\\ x_{j+1},\ldots,x_{j+k}\in L_q}}\prod_i F_i(x_i).
$$
La normalización difiere por el factor forzoso de congruencia en una fila. No hay vuelta cíclica.

### 2.1. Tres en una fila y dos más dos en filas diferentes

Si $w\to0$, entonces, uniformemente en todas las marcas comunes,
$$
 \sum_{p\in A}\frac1p\sup_{d\equiv 3a_p\ (p)}
        |R_{p;3}(d)-R_3(d)|=o(1),                                      \tag{3}
$$
$$
 \boxed{\quad\sum_{\substack{p,q\in A\\p\ne q}}\frac1{pq}
          \sup_{d\in\mathbb Z}|R_{p,q;2,2}(d)-R_4(d)|=o(1).\quad}         \tag{4}
$$
El máximo se toma **dentro** de la media. En particular, el término de la derecha de cada comparación depende solo de las marcas y de la asignación global. Para $F_i=f_0$ o $f_*$ se puede sustituir el correspondiente $G_i$ por $1_I$ en la ley global. Si todos los $F_i$ son $f_0$, (3) y (4) con la ley de $1_I$ se cumplen **sin ninguna hipótesis sobre $w$**.

En (4) se tiene una cota más fuerte antes de reunir los dos pares. Denoto por $C_p(t)$ y $C(t)$ las expresiones $R_{p;2}(t)$ y $R_2(t)$ con los dos primeros factores. Se tiene
$$
 \boxed{\quad
 \sum_{\substack{p,q\in A\\p\ne q}}\frac1{pq}
  \max_{z\bmod q}\frac{pq}n
   \sum_{\substack{2\le t\le2n\\t\equiv2a_p\ (p)\\t\equiv z\ (q)}}|C_p(t)-C(t)|^2=o(1).
 \quad}                                                               \tag{5}
$$
Se permiten residuos distintos para cada pareja. El doble producto de (4) puede incluso multiplicarse antes de sumar por cualquier función acotada por uno de $p,q,d,x_1+x_2$, si se mantiene la comparación en la **misma progresión de paso $pq$** antes de sustituir la suma de dicha progresión por una suma global.

### 2.2. Dos más uno

Supongamos $w\to0$ y tomemos $F_i=f_*$ en los tres factores. Entonces, para toda pareja $(p,q)$ salvo un conjunto de masa $\sum 1/(pq)=o(1)$,
$$
 \boxed{\quad
 \min_{\substack{5n/4\le d\le7n/4\\d\equiv 3a_p\ (p)}}
        R_{p,q;2,1}(d)\longrightarrow+\infty .
 \quad}                                                               \tag{6}
$$
La divergencia es uniforme fuera del conjunto descartado. En una masa de parejas separada de cero hay una minoración $\gg 1/(w+\rho)$. En contraste, $R_3(d)$ es uniformemente acotado y en (3) se controlan hasta esos mismos objetivos. El paso de tres a cuatro en (4) no puede hacerse al revés por un razonamiento de monotonía. En §7 se muestra también una obstrucción sin hipótesis de pérdida, para $f_0$ sin recortar.
## 3. Dos recuentos, uno en las colas y otro en la frecuencia cero

Pongo $H=\{D\ge2\}$. Se tiene
$$
 E1_H D\le2w,\quad ED^2\ll1,\quad E\nu=1+O(\rho),\qquad
 E D^2 1_{D>T}=o(1).                                                   \tag{7}
$$
Las tres primeras afirmaciones siguen de la cuenta inicial. Para la última aplico [B-253, (1)](../copias_filas/informe.md) con los matices de su [alcance](../copias_filas/alcance.md). Parto la franja en $J=O(\log n)$ bloques $P<p\le2P$, $n^u\le P\le n^v$, con el último cortado si hace falta. Para el grado $D_P$ de uno de ellos, $s'\le P$ primos, $K=\lceil n/P^2\rceil$ y $n<P^3$, esa desigualdad da
$$
 E D_P(D_P-1)\min((D_P-2)_+,2K)
 \le 24(s')^2\sqrt{s'K}/n\ll n^{h/2}.
$$
Se usa $\sqrt{s'K}\ll\sqrt{n/P}$. Donde $D>T$ algún bloque máximo tiene $D_P>T/J$ y $D^2\le J^2D_P^2$. Allí la parte truncada es $\gg T/J$ porque $K\ge n^m$ y $\gamma<m$. Al sumar sobre los posibles máximos se obtiene $O(J^4 n^{h/2-\gamma})=o(1)$ en (7). No se invoca una estimación del momento tercero completo. Esta aplicación solo requiere la cota finita de B-253, que usa a lo sumo una aparición de cada tercer primo en la fila $pq$ y retira las $K$ traslaciones con coste de grado $1/K$ antes del recuento final.

Para precisar la comparación con $f_*$, el recorte cuesta $o(1)$ en la media contra $D_A$ y en el cuadrado de la norma de $f_0$ restringido a $D>T$. Además
$$
 0\le E D_A 1_{D_B>0}\le 2w .
$$
Así, bajo $w\to0$, $E D_A f_*=s_A+o(1)$, y $\|f_*\|_2^2=1+o(1)$ por $E(D_B-1)_+^2=s_B^2+O(w+\rho)$.

Usaremos la siguiente forma elemental de la cuenta de caracteres. Pongo $e(t)=\exp(2\pi i t)$. Para toda subfamilia de los primos de la franja, residuos libres $r_q$, un intervalo de $L$ enteros y cualquier real $\alpha$,
$$
 \sum_q\left|\sum_t(1_{t\equiv r_q\ (q)}-1/q)e(\alpha t)\right|
       \ll (Ln^{-u}+n^v)\log(2n).                                     \tag{8}
$$
En cada bloque $Q<q\le2Q$ se expande la clase menos su media en los caracteres de frecuencias $j/q$, $1\le j<q$, con coeficientes de módulo $1/q$. Los puntos son distintos y a distancia $\ge1/(4Q^2)$ en el círculo. Tras sumar cada progresión geométrica, el más próximo a $-\alpha$ cuesta a lo sumo $L/Q$ y los demás en total $\ll Q\log(2Q)$. Sumo las escalas. El mismo argumento con los **productos** $p q$, $p,q\in A$ distintos, permite elegir un residuo por producto. Al ordenar por escala del producto, la parte de frecuencias de denominador completo cuesta $O((Ln^{-2u}+n^{2v})\log(2n))$. En efecto las fracciones reducidas usan denominadores $p$, $q$ o $pq$. Para denominador $pq$ vale la demostración dada, con a lo sumo dos órdenes. Para denominador $p$ se usa la anterior con un peso adicional $1/q$, sumado en $q$ con coste $O(1)$, y lo mismo para $q$. Por tanto la cota que usaremos para **todos** los caracteres de los productos es
$$
 \sum_{p\ne q\in A}\max_{z\bmod pq}
   \left|\sum_{t\in J_0}(1_{t\equiv z\ (pq)}-1/(pq))e(\alpha t)\right|
      \ll (Ln^{-u}+n^{2v})\log(2n)                                     \tag{9}
$$
con $|J_0|=L$. La expansión no usa los residuos una vez tomados módulos.

## 4. Una estimación de Fourier con exponente menor que tres

Para una función $V$ sobre $I$ uso
$$
 \widehat V(\theta)=n^{-1}\sum_x V(x)e(-\theta x),\qquad
 \widehat V_p(\theta)=\frac pn\sum_{x\in L_p}V(x)e(-\theta x).
$$
La segunda transformada está escrita en la coordenada original. Su módulo es periódico de periodo $1/p$. La integral sin subíndice se toma con masa uno en el círculo. Para $x=a_p+pt$ los primos de $B$ seleccionan una clase por primo en los índices consecutivos $t$. Elijo $1\le a_p\le p$. Hay $L=n/p+O(1)$ índices. En una fila, (8) dividido por $s_B n/p$ da error $O(n^{-m}\log(2n))$ al sustituir $f_0$ por uno en cualquier frecuencia. Para $\nu$ vale la misma cota sobre el intervalo completo. Se puede aplicar (9) a $A\times B$ con el residuo simultáneo, pues la prueba vale con ambas familias, o (8) dos veces. Se usa $u>m$.

Se tiene
$$
 E|G_i|^2\ll T^2,\qquad
 \frac pn\sum_{x\in L_p}|F_i(x)|^2\ll 1+n^h.                            \tag{10}
$$
En la primera cota uso $|G_i|^2\ll T^2\nu$. En la segunda, dos primos distintos de $B$ se encuentran en $L_p$ a lo sumo una vez, y la diagonal cuesta $O(1)$, por la masa de recíprocos y $pn^{v-1}=o(1)$.

Elijo $r$ fijo con
$$
                2+4\gamma/m < r < 3 .
$$
Como $2\gamma>h$, vale también $r>2+2h/m$. Uniformemente se tiene
$$
       n\int|\widehat G_i|^r\ll1,\qquad
       \frac np\int|\widehat{(F_i)}_p|^r\ll1 .                         \tag{11}
$$
La notación $\widehat{(F_i)}_p$ significa la segunda transformada con $V=F_i$.

**Prueba de (11).** Trabajo con $L$ sitios consecutivos, normalizando por $L$. En el caso de las filas el cambio de $p/n$ a $1/L$ es un factor $1+O(p/n)$. Se escribe en la coordenada de índice $t$ y la integral es la misma tras el cambio $\theta\mapsto p\theta$. Para cada función $V$ considerada, $|V|\le\mu$ con $\mu=\nu$ o $f_0$ en el dominio correspondiente, con media $1+O(\Delta)$ y coeficientes de la diferencia $\mu-1$ de módulo $\le\Delta=C n^{-m}\log(2n)$.

En una malla $(j+\xi)/L$, $0\le j<L$, $0\le\xi<1$, sean $N_\lambda$ las frecuencias cuyo coeficiente de $V$ tiene módulo al menos $\lambda$. Los vectores $\sqrt\mu\, e((j+\xi)t/L)$ en media cuadrática tienen productos fuera de la diagonal de módulo $\le\Delta$ y cuadrados de normas $\le2$. El vector $V/\sqrt\mu$, cero cuando $\mu=0$, tiene cuadrado de norma $\le2$. Por Cauchy, alineando los $N_\lambda$ productos escalares mediante coeficientes de módulo uno,
$$
      N_\lambda^2\lambda^2\le 2(2 N_\lambda+\Delta N_\lambda^2).
$$
Luego $N_\lambda\ll\lambda^{-2}$ para $\lambda\ge2\sqrt{\Delta}$. Por capas diádicas esta parte de la suma de potencias $r$ es $O_r(1)$. La restante cuesta por Parseval $O(\Delta^{(r-2)/2}n^{2\gamma})=o(1)$ por (10). El cálculo es uniforme en $\xi$. Integrar en $\xi$ da (11). También sirve con el peso $1_I$.

En particular las transformadas están uniformemente acotadas por la masa y las sumas globales de tres o cuatro factores están acotadas en todo objetivo, por inversión y Hölder. El recorte de $G_i$ permite aplicar esta estimación incluso si se marca un foco enorme. Para $F_i=f_0$ se cumple $\|\widehat G_i-\widehat{1_I}\|_\infty=o(1)$ por (7) y (9), y lo mismo para $F_i=f_*$ cuando $w=o(1)$ por §3. Cambiar esos $G_i$ por $1_I$ cuesta $o(1)$ en la suma global de $k=3,4$ factores, por telescopado y
$$
 n\int|\widehat G_i-\widehat{1_I}|^k
     \le\|\widehat G_i-\widehat{1_I}\|_\infty^{k-r}
        n\int|\widehat G_i-\widehat{1_I}|^r=o(1).
$$
## 5. Comparar después de sumar, antes de elegir la segunda fila

Escribo $U_{i,p}=\widehat{(F_i)}_p$, $V_i=\widehat G_i$. El argumento usa dos controles distintos de la fase. En ambos las masas se acotan uniformemente. Primero, bajo $w=o(1)$,
$$
 \sum_{p\in A}\frac1p\,e_{i,p}=o(1),\qquad
 e_{i,p}=\sup_\theta\left|
 |U_{i,p}(\theta)|-\max_{0\le j<p}|V_i(\theta+j/p)|\right| .           \tag{12}
$$
Es [B-152, §1, (1)](../estructura_filas/informe.md) para $A,B$ y $F=\phi_i$, antes del recorte de $G_i$. Se aplica a la frecuencia de índice $\beta=p\theta$ y se divide la suma de B-152 por $s_B$. Allí la masa de cada fila es $1/(ps_A)$ y se usan índices desde cero. El factor $e(-a_p\theta)$ desaparece al tomar módulos. Después el recorte cuesta $o(1)$ uniforme por (7). La prueba de B-152 admite marcas complejas, como se ve en su §5.

El paso crucial de B-152 no es elegir arbitrariamente el más próximo de los $p$ levantamientos a cero. Para una frecuencia por fila, el §3 de esa prueba halla en cualquier familia densa de compatibilidades un grupo de primos de la misma escala con vecinos comunes y levantamientos a distancia $O(R_0/n)$ de una sola frecuencia. Las relaciones cortas (6) allí permiten quitar primero el denominador de un arco aproximado y luego el defecto aditivo por promedio. En el §4 los arcos populares cubren los extremos de las compatibilidades salvo masa $o(1)$. Al añadir los arcos de espectro grande de la marca, dos centros fijos de esa lista admiten a lo sumo un primo con levantamientos diferentes, por la separación $1/(pq)$. Para los levantamientos resultantes el §5 aplica Cauchy en $H$ a la suma de fases centradas por el peso $1/(ps_A)$. Las diagonales cuestan $O(w)$ porque $E1_H D_A\le2w$. Los términos cruzados se pueden contar sobre todo $I$ porque $I_pI_q$ se anula fuera de $H$. La cota (12) **de B-152** controla el producto de las dos fases propias y (8) de esta nota controla los productos mixtos con el promedio. La suma de los términos principales es no positiva al quitar la diagonal centrada. Para la marca se usa $1_{D_A>0} D_B\phi_i$ de norma dos acotada y soportada en $H$. Estos son precisamente los usos del carácter común de $\phi_i$, de la densidad de la franja y de $w\to0$ en esa entrada. Se han cotejado los §§1–5 y el [dictamen](../../reviews/estructura_filas/informe.md).

Segundo, para cada $\theta$ **común**, con error uniforme en su elección,
$$
                 \sum_{p\in A}\frac1p |U_{i,p}(\theta)-V_i(\theta)|=o(1).              \tag{13}
$$
Para verlo sin el recorte, elijo coeficientes $c_p$, $|c_p|\le1$, y $\bar c=\sum c_p/(ps_A)$. Al alinear las diferencias basta acotar
$$
 \left|E f_0\phi_i e(-\theta x)\sum_{p\in A} I_p(c_p-\bar c)\right| .
$$
El integrando está soportado en $H$. El segundo momento de la suma allí es $O(w+\rho)$, pues la diagonal cuesta $\le8w$ y la suma fuera de la diagonal se puede calcular en todo $I$ por el teorema chino. El principal fuera de la diagonal es $-\sum |c_p-\bar c|^2/p^2\le0$. Como $E f_0^2\ll1$, basta Cauchy. Se vuelve a recortar por (7).

En el caso sin marcas $F_i=f_0$ y con $G_i=1_I$, (12)–(13) valen sin pedir $w\to0$. En efecto (8) sustituye $f_0$ en la fila por uno con error $o(1)$ incluso en el máximo. Para $\theta$ fija se usa también (8) en todo $I$ con los primos de $A$ para (13). Para (12), la transformada de la fila de unos es la suma de las $p$ réplicas de $\widehat{1_I}$ con factores de fase de módulo uno. Salvo la frecuencia más cercana a cero, los valores absolutos suman $O((p/n)\log(2p))$ por la serie geométrica. Esto basta incluso si la más cercana no es la de mayor módulo.

### 5.1. Espectro grande en el círculo

Fijo $0<\delta<1$ y tomo $\Omega\subset\mathbb T$ que contiene todas las frecuencias con $|V_i|\ge\delta$ para algún factor y que es una unión de $O_\delta(1)$ intervalos de longitud $O(1/n)$. Para construirla, cubro por los intervalos de la malla de paso $1/n$ que tocan ese conjunto. Cada $V_i$ tiene constante de Lipschitz $O(n)$ por la masa. Así, cada intervalo de los elegidos, ampliado por un intervalo a cada lado, aporta $\gg_\delta 1/n$ a alguna integral de (11). El solapamiento de los intervalos ampliados está acotado y se obtiene la afirmación.

Salvo $O_\delta(1)$ primos, la imagen de $\Omega$ al identificar $\theta$ y $\theta+1/p$ no se solapa consigo misma. Para cada par de intervalos de la lista, la distancia orientada entre dos de sus puntos podría ser $j/p$ no nulo para a lo sumo un primo, pues dos de esas fracciones distintas se separan por $\ge n^{-2v}$. La masa excepcional es $O_\delta(n^{-u})$.

Para un primo restante escojo un conjunto medible $B_p'$ de representantes de módulo $1/p$ que contenga $\Omega$, completando las clases vacías desde $[0,1/p)$. Los extremos de intervalos son irrelevantes para las integrales. Fuera de $\Omega$ en $B_p'$,
$$
       |U_{i,p}|\le\delta+e_{i,p}, \qquad
       n\int_{B_p'} |U_{i,p}|^r\ll1.                                 \tag{14}
$$
La segunda parte usa la periodicidad del módulo. En $\Omega$ se usa (13), conservando la fase compleja. En particular para cada $k=2,3$ se tiene
$$
 \sum_{p\in A}\frac1p\,n\int_\Omega
      \left|\prod_{i\le k}U_{i,p}-\prod_{i\le k}V_i\right|=o_\delta(1)                 \tag{15}
$$
por telescopado, acotación uniforme de los factores y $n|\Omega|=O_\delta(1)$. Aquí $o_\delta(1)$ tiende a cero con $n$ para $\delta$ fijo. Vale también con el integrando al cuadrado. Para $d\equiv3a_p\bmod p$, la inversión da
$$
 R_{p;3}(d)=n\int_{B_p'} U_{1,p}U_{2,p}U_{3,p}e(d\theta)\,d\theta.
$$
Para el global se reemplazan $U$ por $V$ y $B_p'$ por $\mathbb T$. El resto fuera de $\Omega$ cuesta $O((\delta+\max_i e_{i,p})^{3-r})$ localmente y $O(\delta^{3-r})$ globalmente por Hölder y (11), (14). En los primos descartados el total está acotado por (11). Sumando con los pesos, usando (12) y enviando $\delta$ a cero se obtiene (3).

### 5.2. Sumas de dos términos en media cuadrática

Ahora pongo $C^\Omega(t)=n\int_\Omega V_1 V_2 e(t\theta)\,d\theta$ en todos los enteros. Por Parseval,
$$
 \frac1n\sum_{t\in\mathbb Z}|C(t)-C^\Omega(t)|^2
       =n\int_{\mathbb T\setminus\Omega}|V_1 V_2|^2\ll\delta^{4-r}.
$$
Para un primo sin solapamiento, Parseval en la progresión completa $t\equiv2a_p\bmod p$ da
$$
 \frac pn\sum_{t\equiv2a_p\ (p)}|C_p(t)-C^\Omega(t)|^2
       = n\int_{B_p'}|U_{1,p}U_{2,p}-1_\Omega V_1V_2|^2.
$$
En efecto, al escribir $t=2a_p+pj$ se usa la variable $p\theta$ módulo uno y se absorbe $e(2a_p\theta)$ en los dos integrandos. La normalización de la inversión en los dos casos es $n$ en $B_p'$. La parte de la derecha en $\Omega$ cuesta $o_\delta(1)$ en media por (15), la de fuera se trata como en (14) con exponente $4-r$.

Necesitamos ahora restringir el error global a las filas de sumas. Para una función $V$ de los enteros representada por $\int e(t\theta)\,d\tau(\theta)$ escribo $\mathcal N(V)$ para una cota de la variación total de esa representación. Se suman los costes al sumar y se multiplican al multiplicar. Las traslaciones, las reflexiones y la conjugación no aumentan el coste. En particular
$$
 \mathcal N(C),\ \mathcal N(C^\Omega)\ll n^{2\gamma},
 \qquad \mathcal N(C_p)\ll n^h.                                        \tag{16}
$$
Para $C$ y $C^\Omega$ basta $n\int|V_1V_2|\ll n^{2\gamma}$ por (10) y Parseval. Para $C_p$ **en toda la recta**, incluida la anulación fuera de la clase $2a_p$, se usa $(n/p)\int_{\mathbb T}|U_{1,p}U_{2,p}|\ll n^h$ con (10).

Aplicando (8) en $[2,2n]$ a la representación de $|C-C^\Omega|^2$, se obtiene
$$
 \sum_{p\in A}\frac1p\frac pn
 \sum_{\substack{2\le t\le2n\\t\equiv2a_p\ (p)}} |C(t)-C^\Omega(t)|^2
 \ll \delta^{4-r}+ n^{4\gamma}(n^{-u}+n^{v-1})\log(2n).
$$
El último error tiende a cero por $4\gamma<m<u$. Para los pocos primos con solapamiento basta la cota trivial de la inversión (16) al cuadrado, con peso total $O_\delta(n^{-u})$. Juntando las tres estimaciones, tomando primero límite superior en $n$ y después $\delta\downarrow0$, resulta
$$
 \sum_{p\in A}\frac1p\frac pn\sum_{\substack{2\le t\le2n\\t\equiv2a_p\ (p)}}
         |C_p(t)-C(t)|^2=o(1).                                         \tag{17}
$$
## 6. Dos filas con el objetivo elegido al final

En cada fila de sumas $t=2a_p+pj$ de (17), los $j$ forman un intervalo de longitud $O(n/p)$. Cada congruencia $t\equiv z\bmod q$ es una clase de $j$ para $q\ne p$. Por (16) la representación de $|C_p(2a_p+pj)-C(2a_p+pj)|^2$ tiene coste $O(n^{4\gamma})$ ya que $h<2\gamma$. Aplico (8) en esa fila y permito escoger el residuo en cada $q$ después de ver $p$. El miembro izquierdo de (5) es a lo sumo $s_A$ veces el de (17) más
$$
 O\left(\sum_{p\in A}\frac1p n^{4\gamma}
                (n^{-u}+pn^{v-1})\log(2n)\right)=o(1).
$$
Este es el uso de $4\gamma<1-2v$. Queda probada (5).

Escribo $C_q',C'$ para los dos factores finales y
$$
 \mathcal T_{p,q,d}=\{t\in[2,2n]: t\equiv2a_p\bmod p,\quad t\equiv d-2a_q\bmod q\}.
$$
Hay una sola clase de paso $pq$. La cuenta ordenada da exactamente
$$
 R_{p,q;2,2}(d)=\frac{pq}n\sum_{t\in\mathcal T_{p,q,d}} C_p(t) C_q'(d-t).                 \tag{18}
$$
Para retirar los subíndices $p,q$ primero se puede restringir a $d-t\in[2,2n]$ pues ambos segundos factores se anulan fuera. Las normas cuadráticas de $C_p-C$ y de $C_q'-C'$ en esa intersección, con medida $pq/n$ por sitio, tienen cuadrados con suma ponderada $o(1)$ aun tomando el supremo en $d$, por (5) en los dos órdenes. Las normas de $C,C'$ tienen cuadrados de suma ponderada $O(1)$. Por ejemplo para $C$ basta (9) sobre $[2,2n]$ aplicado a $|C|^2$, con coste de error
$$
          O\left(n^{4\gamma}(n^{-u}+n^{2v-1})\log(2n)\right)=o(1).
$$
El término principal usa $n^{-1}\sum |C|^2=O(1)$ por (11). Se intercambian los papeles para $C'$. Así Cauchy, primero en los sitios y después en las parejas, permite retirar los subíndices en (18) con error $o(1)$ en la norma de (4). Este paso es válido con cualquier multiplicador de módulo a lo sumo uno dependiente de $p,q,d,t$.

Para terminar, **sin el multiplicador adicional**, paso de la clase simultánea a la suma completa. Represento $C(t),C'(d-t)$ por dos integrales como en (16), con frecuencias $\theta,\xi$ respectivamente antes de la reflexión. Tras multiplicarlas el carácter en $t$ es $e(t(\theta-\xi))$ y toda la dependencia en $d$ del integrando se reduce al factor $e(d\xi)$. Tomo el módulo antes de integrar, con el máximo sobre el residuo en (9). La representación es válida en todos los enteros, por lo que el intervalo de suma es siempre $[2,2n]$. Así el coste agregado es otra vez $O(n^{4\gamma-m}\log(2n))$, incluso eligiendo $d$ de modo distinto en cada pareja. El término completo es
$$
           \frac1n\sum_t C(t) C'(d-t)=R_4(d)
$$
por la normalización de las dos convoluciones. Esto prueba (4).

## 7. El cuarto factor no se puede suprimir

Tomo primero $F_1=F_2=f_*$ con $w\to0$. En (5) se puede usar como referencia la función triangular
$$
             C_{\rm int}(t)=\frac1n\#\{x,y\in I:x+y=t\}.
$$
En efecto, como en §4, cada $V_i$ está a distancia uniforme $o(1)$ de $\widehat{1_I}$ y se cumple (11). Por Parseval y Hölder con exponentes cuatro, $n^{-1}\sum_t |C-C_{\rm int}|^2=o(1)$. Para pasar a todas las progresiones de (5), uso (9) con $|C-C_{\rm int}|^2$ de coste $O(n^{4\gamma})$ por (16), pues la triangular también tiene coste $O(1)$. Resulta (5) con esta referencia. Con $F_1=F_2=f_0$ ya se obtuvo (5) con esa referencia para toda asignación.

Sea $X_{pq}=L_p\cap L_q$, $K_{pq}=n/(pq)$. Hay $K_{pq}+O(1)$ sitios en cada $X_{pq}$, con $K_{pq}\ge n^m$. Para $d\equiv3a_p\bmod p$,
$$
 R_{p,q;2,1}(d)=\frac1{K_{pq}}\sum_{z\in X_{pq}} C_p(d-z)F_3(z).        \tag{19}
$$
En efecto, $d-z\equiv2a_p\bmod p$ equivale a $z\in L_p$ para $z\in I$. Esta condición distingue los objetivos del enunciado. Si $5n/4\le d\le7n/4$, entonces para cada $z\in X_{pq}$ el valor $C_{\rm int}(d-z)$ es al menos $1/4-1/n$. Por (5) y Markov, salvo parejas de masa $o(1)$, **para cada uno** de estos $d$ se tiene $C_p(d-z)\ge1/8$ en todos salvo $o(K_{pq})$ sitios. El conjunto de sitios descartados puede depender de $d$. La afirmación simultánea usa el máximo en los residuos $d-a_q\bmod q$ de (5).

Para la tercera entrada necesito un control inverso a la media, del tipo de [B-262, §3](../momento_filas/informe.md). Doy su demostración para dos subfamilias y dos filas de la **misma** subfamilia. Con $\alpha=s_B/s$, la cuenta centrada del §5 aplicada a los coeficientes $1_{p\in B}-\alpha$ en toda la banda da
$$
 E1_H(D_B-\alpha D)^2\ll w+\rho .
$$
Sobre $H$ con $D_B\ge\alpha D/2$ se tiene $D^2/(1+D_B)\le 2D/\alpha$. En el resto de $H$ se tiene $D^2/(1+D_B)\le 4(D_B-\alpha D)^2/\alpha^2$. Se deduce
$$
 \sum_{p\ne q\in A}\frac1{pq}
   \frac1{K_{pq}}\sum_{z\in X_{pq}}\frac1{1+D_B(z)}
     = E\frac{D_A(D_A-1)}{1+D_B}\ll w+\rho .                           \tag{20}
$$
Análogamente el mismo miembro izquierdo para el indicador de $D>T$ está acotado por $ED^2 1_{D>T}=o(1)$ por (7). Para casi todas las parejas, con la misma noción de masa, el recorte cuesta $o(K_{pq})$ y la media interior de (20) es $O(\sqrt{w+\rho})$ por Markov. Para una masa separada de cero se puede pedir $O(w+\rho)$, eligiendo una constante suficientemente grande y usando $\sum_{p\ne q\in A}1/(pq)=s_A^2+o(1)$.

Ahora tomo $F_3=f_*$. En los sitios conservados para un $d$ dado, de número $(1-o(1))K_{pq}$, Cauchy da una media de $1+D_B$ con divisor $K_{pq}$ al menos $(1-o(1))$ dividido por la media interior de (20). Como $(D_B-1)_+\ge (1+D_B)-2$, la positividad de los factores y (19) dan (6), incluyendo la minoración cuantitativa en una masa fija.

**Falsación incondicional sin recorte.** Todos los primos pueden elegir la clase de 1. Para $F_i=f_0$ y toda pareja, $z=1$ aporta en (19) el término
$$
        \frac{pq}n\,C_p(d-1)\, |B|/s_B .
$$
Para una pareja fuera de la excepción de (5), existe un $t\in[5n/4,7n/4-1]$ con $t\equiv2\bmod p$ y $C_p(t)\ge1/8$. En efecto se puede imponer además un residuo cualquiera módulo $q$, dejando $K_{pq}/2+O(1)$ candidatos, y la triangular está separada de $1/8$. Tomo $d=t+1$. La contribución es $\gg n^{3u-1}$, pues $|B|\ge s_B n^u$. Las filas de este ejemplo no tienen pérdida sublineal. En el régimen condicional de (6) se han quitado los focos de grado $>T$ y el fenómeno está repartido en los sitios de una fila.

## 8. Interpretación y límite

El contraste es más fuerte que observar unos cuantos valores grandes de la suma de tres. Tras imponer $w\to0$, el testigo $f_*$, aunque soportado en un conjunto de densidad nula, daría en una sola fila la ley usual al sumar tres copias. Dos de una fila y una de otra darían valores arbitrariamente grandes en una clase de objetivos. Al incorporar otra copia de la segunda fila se recuperaría la ley usual en **todos** los objetivos a la vez. Las cuatro copias pueden llevar marcas de posición.

La cota (5) aporta control cuadrático incluso después de elegir la clase del segundo módulo. No se la puede aplicar directamente al peso original $f_*$, pues el coste (16) procede de haber convolucionado dos factores. La prueba de (19) muestra dónde se necesitaría información nueva. La fracción de objetivos de (6) es de orden $1/p$, y una cota por el segundo momento en **todos** los objetivos no contradice esa divergencia. El ensayo siguiente será desacoplar los dos primeros sumandos, estudiando tres filas distintas que parten de un mismo sitio, y medir si reaparece la divergencia cuando no hay dos pasos iguales. La demostración con marcas generales usa la hipótesis de pérdida. Ninguna de (1)–(20) decide las dos preguntas del #688.
## 9. Versión y pruebas reproducibles

Los siete ficheros de entrada de la reserva coinciden con sus huellas. [B-208](../una_opcion/alcance.md) y [B-231](../marca_alta/alcance.md) motivan la selección de una clase y la elección de marcas. Las restricciones se prueban para pasos exactos. El modelo desplazado de [B-263](../columnas_marcadas/informe.md) no se utiliza como premisa ni se ha auditado aquí. En [B-146](../medidafilas/alcance.md) interesa solo su situación lineal, recalculada en (8). No hacen falta resultados de nilsecuencias. De [B-262](../momento_filas/informe.md) se ha rehecho la cuenta en (20). Para las dos entradas adicionales utilizadas, los SHA-256 de los informes fueron

* [B-152](../estructura_filas/informe.md), §§1–5, `22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21`.
* [B-253](../copias_filas/informe.md), §§1–6, `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1`.

Volví a ejecutar los dos programas de autor, con 108 sistemas de B-152 y 267 casos de B-253. No hubo cambios de esas fuentes entre la copia y la integración de v90 en `48c008012c1fa6da9baa971dfa59c11a218a0cc7`.

~~~sh
f=research/packets/operador_filas
python3 "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py"
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

El [programa](verificar.py) reproduce con fracciones el máximo y la identidad exacta detrás de (2) en 1.820 perfiles, la descomposición de (9) en 924 frecuencias distintas y 30.348 comparaciones de (18) con productos directos. Se verificaron 3.282 objetivos admisibles de (19). Fuera de la restricción de congruencia hay 179 discrepancias en esa batería. En $n=4401$, $p=59$, $q=61$ y siete primos de la segunda familia pasando todos por 1, el error cuadrático sobre la clase más costosa de (5) es entre 33,9206 y 33,9207 veces el promedio sobre las 61 clases. El mutante que usa ese promedio como presupuesto para cada clase falla, con código 10. En el objetivo 6198 el foco de 1 aporta las 42 ternas ponderadas en la cuenta entera bruta. Se obtuvieron códigos 0, 10, 0, 10, sin advertencias del filtro estático. Estos casos finitos separan identidades y cuantificadores. No comprueban los límites asintóticos ni constituyen una prueba en Lean.
