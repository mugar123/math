# Liberar todos los primos hasta una potencia menor que un cuarto

Esta adenda extiende [dos_extremos](dos_extremos.md) sustituyendo $1/1000$ por **cualquier** $0<\delta<1/4$ fijo. Conservamos todo el enunciado de (1), con las mismas constantes, si las únicas clases que se exigen centradas son las de
$$
 n^\delta<p\le n/J,\qquad 1\le J\le(\log n)^A.
$$
Seguimos escribiendo $S$ para los desplazados de $(y,n^\delta]$, $M=\sum_{p\in S}1/p$, $T=tM$. Además, para todo $0<r<\delta$ fijo, la masa de los desplazados en $(n^r,n^\delta]$ es $o(1/t)$. Esto último se sigue también de la versión final de (7) de aquella nota. En esta extensión se usan los mismos resultados externos de primos y lisos. Incluimos la prueba de las estimaciones de criba adicionales para precisar las pérdidas de nivel al pasar de $n$ a $n/p$.

## 1. Distribución a nivel casi raíz

Para $n^{0,7}\le X\le n$, cualquier $\epsilon>0$ fijo y $B>0$,
$$
 \sum_{\substack{1<d\le X^{1/2-\epsilon}\\d\text{ libre de cuadrados}\\p\mid d\Rightarrow p>y}}
 \max_{(a,d)=1}\left|\Psi(X,y;d,a)-\Psi(X,y)/\varphi(d)\right|
 \ll_{B,\epsilon} X L^{-B}. \tag{1}
$$
La reducción a conductores de dos_extremos §2 permanece válida. En una franja $Q<r\le2Q$ de conductores se pagan $O(L/Q)$ por carácter primitivo, y $Q>y/2$ si hay alguno.

Para coeficientes $c_j$ en un intervalo de longitud $H$ se tiene la forma multiplicativa de la criba grande
$$ \sum_{Q<r\le2Q}\sum_{\chi\bmod r}^{*}\left|\sum_j c_j\chi(j)\right|^2
 \ll (H+Q^2)\sum_j |c_j|^2, \tag{2}$$
donde basta restringirse a conductores libres de cuadrados y al carácter primitivo indicado por el asterisco. En efecto, por CRT cada componente prima es no principal, de modo que la transformada aditiva sin normalizar de $\overline\chi$ es cero en no unidades y vale $\tau(\overline\chi)\chi(j)$ en unidades, con $|\tau|^2=r$ por Parseval. Por ortogonalidad de caracteres al ampliar la suma a todos ellos tras esa transformación, el coste para $r$ está acotado por $\varphi(r)/r$ veces la suma de $|C(a/r)|^2$ en las fracciones reducidas, donde $C(z)=\sum_j c_j e(jz)$. Todas las fracciones están separadas por $1/(4Q^2)$. En los intervalos disjuntos de esa longitud centrados en ellas se acota el valor central de $|C|^2$ por su media más la integral del valor absoluto de su derivada. Se trasladan las frecuencias a $[0,H]$ sin cambiar el módulo. Parseval y Cauchy dan en total $O(Q^2+H)\sum|c_j|^2$.

Para los lisos hasta $X^{0,9}$ se aplica directamente (2) y Cauchy con $O(Q^2)$ caracteres. Sumado el factor $O(L/Q)$, el coste es
$$ \ll L(X^{0,9}+Q X^{0,45}),$$
despreciable incluso tras sumar todas las franjas. Para los demás usamos el mismo corte por primo de cruce $j$ de dos_extremos §2, ahora en $X^{1/2}$ y no en $X^{0,4}$. En las cajas de $h,k$ los lados diádicos $H,K$ cumplen $HK\ll X/j$ y $\min(H,K)\gg X^{0,4}/y$. En rectángulos de lados $H',K'$ se aplica (2) a las franjas completas con los indicadores de los rectángulos. La suma de $\sqrt{H'K'}$ en cada nivel de la descomposición del corte hiperbólico es $O(\sqrt{HK})$ como antes. El coste por nivel incluyendo $O(L/Q)$ es a lo sumo
$$
 \ll L\, HK\left(1/Q+1/\sqrt H+1/\sqrt K+Q/\sqrt{HK}\right).
$$
Los primeros tres factores dentro del paréntesis dan ahorro de toda potencia de $L$. El último se acota en valor total por $O(LQ\sqrt{X/j})$. Sumando sobre todos los posibles primos de cruce cuesta $O(LQ\sqrt{Xy})$ por la suma de $j^{-1/2}$, aparte de los factores polilogarítmicos por los niveles y las franjas. Basta $Q\le X^{1/2-\epsilon}$ y $y=X^{o(1)}$. Esto prueba (1).

## 2. Criba inferior cuando ya se ha eliminado un intervalo inicial

Escribimos $r$ para un exponente inferior, sin relación con los conductores anteriores. Sea $1/u\le r\le z\le 1/2$ y $0\le H\le1/2$, con $n^H\le X^{1/2-\epsilon}$. Se prohíbe una clase reducida arbitraria de cada primo en $(n^r,n^z]$. Si interesa una subfamilia se pueden añadir prohibiciones artificiales para obtener una cota inferior. El número de lisos $m\le X$ que evitan las clases es por lo menos
$$
 \Psi(X,y)\left(\frac rz f\left(\frac{H+r}{z}\right)-O\left(\frac{u^{C_0}}{L}\right)\right)-O_{B,\epsilon}(X L^{-B}),\tag{3}
$$
con una constante absoluta $C_0$ y $f(s)>0$ para $s>2$, no decreciente. Lo importante es la suma $H+r$, en vez de solo $H$.

**Funciones auxiliares.** Inicialmente ponemos $F_0(s)=1/s$, $f_0(s)=0$ para $0<s\le2$. Extendemos por intervalos de longitud uno usando
$$
 (sF_0(s))'=f_0(s-1),\qquad (sf_0(s))'=F_0(s-1)\qquad(s>2).
$$
En particular $F_0=1/s$ hasta tres. Se tiene $s(F_0-f_0)=\rho(s-1)>0$ para $s\ge1$, por la ecuación de Dickman y el dato inicial. Se sigue que $F_0$ decrece y $f_0$ crece para $s>2$. En efecto mientras se mantienen estas dos monotonías se cumple $F_0(s)>f_0(s)\ge f_0(s-1)$ y $f_0(s)<F_0(s)\le F_0(s-1)$, por lo que las dos derivadas tienen los signos estrictos y no cabe un primer fallo. Los límites son iguales y positivos porque $f_0(3)>0$. Dividiendo por ese límite obtenemos $F,f$ con $0\le f\le1\le F$.

Pongamos
$$
 U_H(v)=\frac rv F((H+r)/v),\qquad D_H(v)=\frac rv f((H+r)/v),\qquad r\le v\le z.
$$
Son no crecientes, $D_H(r)\le1\le U_H(r)$ y $U_H(r)\ll1$ para $H\ge0$. Se cumplen las siguientes identidades de derivadas casi por doquier, integrables también al cruzar el valor dos del argumento.
$$
 -U_H'(v)=D_{H-v}(v)/v\quad(v\le H),\qquad -U_H'(v)=0\quad(v>H).
$$
En efecto si $H+r\le2v$ ambos lados se anulan interpretando el de la derecha como cero fuera del nivel. Si $D_H(z)>0$, entonces $H+r>2z$, $H>z$ y
$$ -D_H'(v)=U_{H-v}(v)/v\qquad(r\le v\le z).$$

**Pesos discretos.** Denotemos por $E_p$ el indicador de la clase prohibida para $p$. El indicador de evitar todas hasta $n^z$ es uno menos la suma, sobre $p$, de $E_p$ por el indicador de evitar los primos anteriores. Para una cota superior se restan solo términos con $v_p=\log_n p\le H$ y se usa en cada uno una cota inferior del prefijo de primos estrictamente menores, con nivel $H-v_p$. Para una cota inferior, si $D_H(z)=0$ se toma cero. En otro caso se restan todos los términos usando cotas superiores de los prefijos con nivel $H-v_p$. Los prefijos se evalúan en $v_p$ como extremo abierto, permitiendo siempre la misma elección de corte continuo para $D,U$. Un prefijo vacío puede evaluarse exactamente. Estas reglas son desigualdades puntuales por la identidad del primer acierto. Los productos de indicadores que aparecen llevan módulos $\le n^H$ y coeficientes de módulo a lo sumo uno porque cada lista de factores se genera en orden estrictamente decreciente.

En el modelo de Bernoulli independiente con probabilidades $g(p)=1/(p-1)$, las medias de esos pesos superiores e inferiores quedan acotadas por $U_H(z)$ por arriba y $D_H(z)$ por abajo, respectivamente, con error $O(u^{C_0}/L)$. Para verlo se sustituyen las integrales de las identidades de derivadas por sumas con $g(p)$. Mertens da discrepancia acumulada $O(1/(rL))$ respecto de $dv/v$, uniformemente en todo prefijo abierto o cerrado. Las funciones a integrar $D_{H-v}(v)$ o $U_{H-v}(v)$ son acotadas y de variación $O(1)$ en $r\le v\le\min(H,z)$. En la primera, el argumento $(H+r)/v-1$ decrece y $r/v$ también. En la segunda, que solo se necesita si $H+r>2z$, el argumento es mayor que uno, $F$ está acotada y los dos factores son monótonos en sentidos opuestos. Por tanto el coste local es $O(1/(rL))$. Los errores de inserción de las cotas para prefijos se multiplican por $g(p)$ en cada paso. Sumando sobre todas las ramas se obtiene a lo sumo
$$
 O((rL)^{-1})\prod_{n^r<p\le n^z}(1+g(p))\ll z/(r^2L)
$$
por Mertens, de modo que basta $C_0=2$. La inducción usa $U_H(r)\ge1$ para las ramas superiores y $D_H(r)\le1$ para las inferiores. Finalmente cada producto de indicadores es una clase reducida para el producto de sus módulos. Se usa (1) una sola vez sobre el peso desarrollado, obteniendo (3).

## 3. Avance por franjas

Como en dos_extremos §5 aplicamos Bombieri–Vinogradov a los primos finales. Los módulos $p\le n^\delta$ aún están dentro del nivel de ese teorema. Por tanto (6) de aquella nota permanece válida. Con pesos uno, el presupuesto para las obligaciones de la forma $d m$ de su §4 que hayan evitado los desplazados es
$$ O_A(1+t M)=O_A(1+t\log u)\tag{4}$$
en unidades de $n/L$, antes de usar ninguna conclusión sobre $M$. El último paso usa Mertens. Los factores de $d$ proceden de $S$ y $m$ es liso. Nunca entran aquí los primos finales.

Escogemos $r_0\in(0,\delta)$ fijo tan pequeño que $4\delta+3r_0<1$. Si $d$ es producto de hasta tres desplazados distintos $\le n^{r_0}$ y $X=n/(3d)$, podemos tomar $2\delta<H<(1-3r_0)/2$ fijo y $\epsilon>0$ pequeño en (1). En efecto $X\ge n^{1-3r_0}/3$, por lo que $n^H\le X^{1/2-\epsilon}$ para $n$ grande, y reducimos $r_0$ si hace falta para tener $1-3r_0>0,7$. En un sentido desde el centro hay espacio para todas esas distancias. Para cada $p\in S$ que no divide a $d$ se prohíbe una clase reducida de $m$ y para el resto nada, así que se puede aplicar (3) con $r=1/u$, $z=\delta$, añadiendo prohibiciones si es preciso. Se obtiene una proporción $\gg_\delta 1/u$ de supervivientes entre los lisos, pues $u^{C_0+1}=o(L)$ y $\Psi(X,y)\gg X/L$ por Hildebrand. El factor constante puede depender de $r_0,H$.

Sea $M_0=\sum_{p\in S,\,p\le n^{r_0}}1/p$. Tomando exactamente tres factores de $d$ y usando dos_extremos (4), las obligaciones sobrevivientes tienen masa
$$
 \gg_\kappa (t^3/u)\left(M_0^3/6-O((1+M)^3/y)\right).
$$
La comparación con (4) fuerza $M_0=o(1)$, pues $u\sim t/\log t$.

Supongamos ahora que la masa desplazada hasta $n^r$ es $o(1)$ con $r\ge r_0$ fijo y $r<\delta$. Sea $r'=\min(3r/2,\delta)$. Para cada desplazado $p\in(n^r,n^{r'}]$ tomamos $d=p$, $X=n/(3p)$. Se puede escoger
$$
 2\delta-r < H <(1-r')/2.
$$
En efecto $4\delta<1$ y $r'<2r$. Esto deja margen fijo para un $\epsilon>0$ y asegura $X\ge n^{0,7}$, $n^H\le X^{1/2-\epsilon}$. Se aplica (3) solo en $(n^r,n^\delta]$, con $z=\delta$. Como $(H+r)/\delta>2$, resulta una proporción positiva fija, ahora **sin** el factor $1/u$. Las clases desplazadas anteriores de módulo $\le n^r$ se restan por la cota de unión y (1) a coste de $o(\Psi(X,y))$, pues $r\le\delta<(1-r')/2$ y su masa es $o(1)$. Esta nueva aplicación de (1) puede usar un nivel mayor que $H$ cambiando $\epsilon$.

En esta franja $p\ge n^r>y^3$ para $n$ grande. De nuevo por Hildebrand y dos_extremos (4) las obligaciones que sobreviven tienen masa $\gg t^3\sum_{p\in S,\ n^r<p\le n^{r'}}1/p$. Por (4) el último sumatorio es $o(1)$. La inducción se completa en un número finito de pasos dependiente solo de $r_0,\delta$, y resulta $M=o(1)$.

## 4. Recuperación del límite cuantitativo

Con $M=o(1)$ ya basta la unión sobre todos los desplazados para cada $d$ de interés. Para $d$ de uno o dos factores pequeños $\le n^{r_0}$ o un solo factor arbitrario de $S$, $X=n/(3d)$ sigue permitiendo usar (1) hasta $n^\delta$ pues $\max(2r_0,\delta)<1-2\delta$ al escoger $r_0$ pequeño. Se preserva una fracción $1-o(1)$ de los lisos. Los desplazados $p>n^{r_0}$ aportan por tanto masa $\gg t^3$ veces su suma de recíprocos, y los productos de dos desplazados $\le n^{r_0}$ aportan $\gg t^2 M_0^2-o(1)$. Por ello
$$
 t^3(M-M_0)+t^2 M_0^2\ll_{\kappa,A}1+tM.
$$
Se absorbe $t(M-M_0)$ en el primer sumando de la izquierda y se deduce $T=tM=O_{\kappa,A}(1)$. Con un solo factor $p>y^2$ se recupera ahora dos_extremos (7).

Para los productos de un número fijo de factores $\le y^2$, se tiene $d=n^{o(1)}$ y (1) también cubre los módulos de los desplazados en el paso de pesos de dos_extremos §6. Por tanto la conclusión de aquella sección se mantiene íntegra, incluido el caso de $J$ acotado y la transferencia de los pesos de coste.

La barrera de esta prueba está en **la primera franja**. El nivel disponible allí se acerca a $1/2$ pero el umbral inicial de la criba pide sobrepasar $2\delta$. El avance posterior sí tolera niveles por debajo de $2\delta$, al aprovechar el extremo inferior $r>0$ ya controlado. No se ha establecido aquí la igualdad $\delta=1/4$.
