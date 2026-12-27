# C-18 · Distancias a un centro exterior

Codex-Orca C-18, 26 de diciembre de 2026. Argumento escrito del autor, pendiente de revisión independiente. Sin Lean. Las referencias externas se especifican sin consulta de red.

## Resultado

Sean $L=\log n$, $t=\log L$, $\rho$ la función de Dickman ($\rho=1$ en $[0,1]$ y $v\rho'(v)=-\rho(v-1)$ para $v>1$), $\rho(u)=1/L$ e $y=n^{1/u}$. Para cada primo $y<p\le n$ se elige una clase módulo $p$. Sea $h$ el número de enteros de $[1,n]$ en ninguna clase.

Fijado $A<40/21$, uniformemente para enteros $b\notin[0,n]$ con $|b|\le n^A$, si cada clase de $y<p\le n/4$ es la de $b$, entonces
$$
 h\ge (1/3-o(1))n/L.
$$
Además existe una constante absoluta $K>1$ tal que, aunque se liberen **todas** las clases de $y<p\le y^K$, se mantiene $h\ge n/(6L)$ para $n$ suficientemente grande en función de $A$. Al final se da la elección de $K$. En ambos casos las clases por encima de $n/4$ son arbitrarias. Puede sustituirse $A$ por $\max(1,A)$.

## Entradas analíticas y alcance de las citas

1. Uso el teorema de los números primos, Mertens para la suma de recíprocos de primos y las consecuencias de [C-14, §2](../frontera_centro/informe.md) con [sus precisiones](../frontera_centro/alcance.md). Solo hacen falta $u\sim t/\log t$ y, para cada $B$ fijo,
$$
 \Psi(zn,y)=(z+o(1))n/L\qquad(0\le z\le B),
$$
donde $\Psi$ cuenta positivos con todos los factores primos $\le y$, incluido 1. Para extender a $z>1$ basta la misma fórmula de Saias y Gorodetsky allí citada (ecuación (1.6), proposición A.5 y estimación de la derivada logarítmica de $\rho$, con exponente $1/3$ y parámetro $1/4$). Para cada $z>0$ fijo, $v=u+\log z/\log y$ cumple $\rho(v)/\rho(u)=\exp(O_z(\log u/\log y))=1+o(1)$ y el factor $K(s)$ de esa referencia tiende a 1. La uniformidad se sigue por monotonía en una malla fija de paso arbitrariamente pequeño desde cero. Igual argumento para $\pi(zn)$. En particular $y=n^{o(1)}$ supera cualquier potencia fija de $L$.
2. De R. C. Baker, G. Harman y J. Pintz, *The difference between consecutive primes, II*, Proc. London Math. Soc. 83 (2001), 532–562, uso la **estimación cuantitativa de la demostración** para $\theta=0.525=21/40$. Basta que existan $c_0>0$ y $x_0$ tales que para todo real $x\ge x_0$
$$
 \pi(x)-\pi(x-x^\theta)\ge c_0 x^\theta/\log x. \tag{P}
$$
Se puede reducir $c_0$ para absorber extremos. La mera existencia de un primo sería insuficiente. No he cotejado el original en esta sesión. Para auditar la dependencia, todo lo que sigue funciona con cualquier (P) con $1/2<\theta<1$ y $A<1/\theta$. En particular, el teorema clásico de Huxley de asintótica en intervalos de longitud $x^{7/12+\epsilon}$ para cada $0<\epsilon<5/12$ basta para todo $A<12/7$, escogiendo $\epsilon$ con $A(7/12+\epsilon)<1$.
3. Solo para la extensión uso Brun–Titchmarsh (Montgomery y Vaughan) en la forma $\pi(X+H;p,r)-\pi(X;p,r)\le 2H/((p-1)\log(H/p))$ para $X\ge0$, $H>p$, $p$ primo y $p\nmid r$. Se admiten redondeos de longitud en $O(1)$. La estimación para lisos se demuestra abajo.

## Distancias y capacidad

Póngase $a=-b$ si $b<0$ y $a=b-n-1$ si $b>n$. Las distancias de las posiciones a $b$ recorren **una sola vez** los enteros de $(a,a+n]$, con $0\le a\le n^A$. Elegimos solo distancias impares. Sus posiciones tienen paridad opuesta a $b$. Una clase de primo impar $p$ alcanza dos de ellas solo con separación múltiplo de $2p$. Por tanto la capacidad superior del tramo alto es
$$
 C=2(\pi(n/2)-\pi(n/4))+\pi(n)-\pi(n/2)=(1+o(1))n/L.
$$
Contamos lisos impares y distancias $dq$ con $d$ impar positivo de una lista fija y $q>n/4$ primo, incluso si $q>n$. Para $n$ grande, $d\le y<n/4$, así que ningún primo del tramo centrado divide esas distancias. Las familias son disjuntas, pues $q$ es el único factor primo mayor que $y$ y determina $d$ dada la distancia. Si hay $T$ candidatos y las clases liberadas abajo alcanzan a lo sumo $E$ de ellos, entonces $h\ge T-C-E$.

**Zona acotada, $0\le a\le Bn$ con $B$ fijo.** Los lisos impares hasta $x$ son $\Psi(x,y)-\Psi(x/2,y)$. Restando extremos obtenemos $(1/2+o(1))n/L$. Para $d=1,3$ la cuenta exacta es
$$
 \pi((a+n)/d)-\pi(\max(a/d,n/4)).
$$
Con $s=a/n$ el coeficiente de $n/L$ es $\min(1/d,(s+1)/d-1/4)+o(1)$, creciente en sentido amplio. Los mínimos respectivos son $3/4$ y $1/12$. Así $T\ge(4/3-o(1))n/L$. En esta zona se prescinde de (P).

**Zona lejana.** Fijemos $\beta=\min(1,c_0/2)$ y elijamos un entero impar fijo $D$ con $S=\sum_{1\le d\le D,\ d\ \mathrm{impar}}1/d\ge4/\beta$, posible por divergencia. Tomamos $B=D$ también en la zona anterior. Si $a>Dn$, para cada uno de esos $d$ todo primo de $(a/d,(a+n)/d]$ supera $n/4$. Desde $X=(a+n)/d$ encajamos sucesivamente intervalos $(x-x^\theta,x]$ hacia la izquierda mientras quepan. La longitud perdida es a lo sumo $X^\theta\le (2n^A)^\theta=o(n/d)$ uniformemente por ser $D$ fijo. Los extremos derechos superan $n$ y $\log X\le 2L$ para $n$ grande. Sumando (P) se obtienen al menos $\beta n/(d\log X)\ge\beta n/(2dL)$ primos. Por tanto $T\ge (\beta S/2)n/L\ge2n/L$ sin contar lisos. Esto prueba el primer resultado con $E=0$. El argumento no cubre $A=40/21$.

## Libertad adicional

Tomemos $K=\exp(\beta/32)$ y $\mathcal P=\{p:y<p\le y^K\}$. Por Mertens,
$$
 M=\sum_{p\in\mathcal P}1/(p-1)=\beta/32+o(1).
$$
Una clase en posiciones equivale a una clase en distancias por la orientación constante. Para $dq$ induce una clase de $q$ pues $p>d$. La clase cero no alcanza primos $q>n/4$. Para cualquier otra, Brun–Titchmarsh en el intervalo completo de longitud $n/d$ da a lo sumo $(2+o(1))n/(d(p-1)L)$ aciertos, pues $\log(n/(dp))\sim L$ uniformemente. Así en la zona lejana el margen en unidades de $n/L$ es al menos
$$
 (\beta/2-2\beta/32)S-1-o(1)\ge3/4-o(1).
$$
En la zona acotada el lema siguiente permite cargar por los lisos impares como máximo $(M/2+o(1))n/L$. El margen es entonces al menos
$$
 1/3-(2(1+1/3)+1/2)/32-o(1)=15/64-o(1)>1/6.
$$
La suma de cotas por primo admite elecciones simultáneas adversarias.

## Lema de distribución usado en la zona acotada

Para $0\le x\le (B+1)n$ sea $U(x)$ el conjunto de lisos impares positivos hasta $x$. Uniformemente en $x$,
$$
 \sum_{p\in\mathcal P}\max_{r\ne0\bmod p}
 \left|\#\{m\in U(x):m\equiv r\bmod p\}-|U(x)|/(p-1)\right|=o(n/L). \tag{1}
$$
Restar dos prefijos prueba la estimación usada, pues la clase cero no contiene lisos.

Damos los detalles para evitar suponer equidistribución individual. Para $P<p\le2P$ en $\mathcal P$ y conjuntos $F,G$ de enteros positivos hasta $N_1,N_2$ respectivamente, sin múltiplos de esos primos, contamos pares por su producto. La suma de los máximos de discrepancia respecto de $|F||G|/(p-1)$ es
$$
 \ll P^{-1}\sqrt{(N_1+P^2)(N_2+P^2)|F||G|}. \tag{2}
$$
En efecto, para cada $p$ se resta la media de las dos funciones de conteo sobre las unidades. La discrepancia es el producto escalar de la primera función centrada con la segunda centrada permutada por $v\mapsto r/v$. Se aplica Cauchy dos veces. Para $F$ la suma de cuadrados sobre unidades es a lo sumo la varianza sobre todos los residuos con media $|F|/p$ (la media sobre unidades minimiza los cuadrados allí). Por Parseval esta última suma es $p^{-1}\sum_{j=1}^{p-1}|f(j/p)|^2$, donde $f(w)=\sum_{m\in F}e^{2\pi i m w}$. Las fracciones están separadas en el círculo por $1/(4P^2)$. En arcos disjuntos de esa longitud centrados en ellas se acota el valor de $|f|^2$ en el centro por su promedio más la integral de $2|ff'|$. Sumando y usando Parseval y Cauchy resulta $(4P^2+4\pi N_1)|F|$ antes del factor $1/P$. Igual para $G$, lo que prueba (2).

Sea $R=\lfloor\sqrt n\rfloor$. Los $m<R$ cuestan a lo sumo $O(R y^K)=o(n/L)$ en (1). Para $m\ge R$ ordenar los factores primos con multiplicidad de menor a mayor y cortar cuando su producto alcanza por primera vez $R$. Se obtiene exactamente un par $m=vw$ de lisos impares con
$$
 R\le v<Ry,\quad v/P^+(v)<R,\quad P^+(v)\le P^-(w),\qquad P^-(1)=+\infty,
$$
donde $P^+$ y $P^-$ son el mayor y menor factor primo. Estas condiciones bastan por concatenación, también con factores iguales.

Dividir $v$ en bandas $V\le v<2V$ desde $R$ doblando $V$. Hay $O(L)$ bandas. En cada una dividir en $J=\lceil L^4\rceil$ subintervalos iguales $[l,h)$ y sustituir $vw\le x$ por $w\le x/h$. Los productos omitidos están en $(x/(1+1/J),x]$ porque $h/l\le1+1/J$. Por unicidad, el coste agregado de la omisión en (1) es $O_B((n/J)\sum_{p\in\mathcal P}1/(p-1)+|\mathcal P|)=o(n/L)$ contando todos los enteros del intervalo por clase y para la media.

Solo queda separar la comparación entre los factores extremos. Codificar el infinito por $\lfloor y\rfloor+1$ y completar el rango a una potencia de dos. En el árbol de bisecciones, cada par de índices ordenados distintos pertenece una única vez al hijo izquierdo y al derecho de un mismo nodo, respectivamente. Añadir las hojas diagonales para la igualdad. En cada nivel los conjuntos $F$ de valores $v$ son disjuntos entre nodos, e igualmente los $G$ de valores $w$. Aplicando (2) con $N_1=2V$, $N_2=\lceil (B+1)n/V\rceil$ y sumando por Cauchy se obtiene $O_B(n/P)$ por nivel y subintervalo, pues $P^2=o(\min(N_1,N_2))$ y $N_1N_2=O_B(n)$. Hay $O(L)$ niveles. Sumando las bandas y los bloques $P=y,2y,4y,\ldots$ resulta $O_B(nL^6/y)=o(n/L)$. Esto prueba (1).

## Control y límites

Desde este directorio, `python3 verificar.py` agotó 12 576 intervalos con $13\le n\le68$, $y\in\{3,5,9\}$, $4y<n$ y $a\in[0,2n]\cap\mathbb Z$ o $a=n^2,n^2+1$, alternando orientación. Comprueba los cortes estrictos, la disjunción, la divisibilidad y las capacidades por paridad. También contrasta el corte de factores hasta $3n$ para $n=64,101,1000,4096$ y tres umbrales, el árbol hasta 64 y los márgenes racionales. Resultado `CONTROL_OK`, código 0. Con `--self-test` impone un solo acierto en toda la banda alta y detecta `VIOLATION: capacidad 13 5 0 2 1`, código 10. El recibo local documenta la ejecución limitada a 10 segundos y 2 GB. Son comprobaciones finitas de los pasos discretos. No comprueban los teoremas analíticos.

La altura es esencial para esta deducción. Sin restricción un entero puede realizar cualquier sistema de clases por el teorema chino de los restos. No se resuelven las preguntas generales de Erdős 688 ni se formula aquí un resultado para centros interiores.
