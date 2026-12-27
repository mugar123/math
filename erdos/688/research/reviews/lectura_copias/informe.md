# B-253 · Revisión independiente de la prueba por copias de filas

Codex, `lectura_copias`, 27 de diciembre de 2026 UTC. Reviso la [prueba del orquestador](../../packets/copias_filas/informe.md), SHA-256 `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1`. Reserva `3e084c7e5b25c4ea0a0314ae79b75a4e37c0d84e`, copia `5cf9e19a4bfcca0db3f532a95992e04090904d82` en `r20/lectura_copias`, versiones 84/13/146.

**Dictamen favorable para (1)–(9) y la aplicación escrita del §7.** La primera precisión concierne al resumen del §1, línea 28. Los bloques de $K$ traslaciones están garantizados para los factores del **máximo común divisor** que dependen de $Y$. Una relación $G$ puede tener además factores aislados. El §4 usa exactamente la versión válida. El ejemplo del §3 de este dictamen distingue ambas lecturas en una fila alta real. La segunda precisión afecta a las unidades de recuento en los ensayos del §8.

| Paso del informe | Dictamen |
|---|---|
| (1), (2) | Válidas. (1) admite cualquier $s$. Para (2) se mantiene $s\le K^2$. |
| (3)–(5) | Válidas con a lo sumo una marca por tercer primo y fila, incluso cuando $z_e=M_e$ o $t-j\le0$. |
| (6) y existencia de $G$ | Válidas. Los defectos de rango se suman sobre primos distintos. Hay que admitir hasta $2K-1$ índices. |
| M.c.d., Bézout y (7) | Válidos con los $K$ polinomios. El índice del factor buscado es $b-j$. |
| Altura y (8) | Válidas sin exigir que el nuevo polinomio entero sea primitivo. |
| (9) y balance | Válidos con una copia elegida por fila. Una raíz puede representar varias parejas. |
| §7 | Se cumplen todas las premisas de `Edge.from_triples`. Quedan fuera de la formalización la nueva prueba finita y su sustitución en ese teorema. |
| §8 | Se reproducen las salidas. Las 50.270 ocurrencias negativas son copias de marcas, repartidas en 10.473 copias de fila. |

**Pregunta y prueba de falsación.** Fijé $P\ge2$ real, $1\le n<P^3$ entero, $S\subset(P,2P]$ de $s$ primos, una clase $a_p$ por primo y $x_i$ su grado en cada $i\in[1,n]\cap\mathbb Z$. Con $K=\lceil n/P^2\rceil$ y $B=\sqrt{sK}$ comprobé si siempre se cumple
$$
 U_*=\sum_i x_i(x_i-1)\min((x_i-2)_+,2K)\le24s^2B.
$$
Mi primer ensayo fue buscar una familia con copias del mismo producto y calcular el determinante, incluidas las direcciones negativas. Un fallo de divisibilidad, de la selección simultánea de factores o del recorte de Lean invalidaría el paso correspondiente. El criterio de cierre era aislar el primer fallo o reconstruir la deducción de la brecha entre los dos supremos del #688. La cobertura no figura entre las hipótesis.

## 1. De los sitios al determinante

Cada par no ordenado $e=\{p,q\}$ tiene producto $M=pq$ distinto por factorización única y representante común $1\le z\le M$ por el teorema chino del resto. Para un sitio $i$ de la pareja,
$$
 t=\lfloor(i-1)/M\rfloor,\quad z=i-tM,\quad 0\le t<n/P^2\le K.
$$
La fórmula incluye el residuo cero. Elijo $\min(x_i-2,2K)$ de los otros primos en cada visita. Si una fila trajera dos veces el mismo $r$, la diferencia de sitios sería múltiplo positivo de $pqr>n$. Así $m_e\le s$ y cada índice cuesta a lo sumo $2K$. En un sitio con $x_i\ge2$ hay $\binom{x_i}2$ parejas. Recupero $U_*=2\sum_e m_e$, con aportes nulos en grados cero y uno.

Para $s=0$ la suma es cero. En los casos $K\ge s>0$ o $0<B<5$, $U_*\le s^3$ basta porque $s/B\le1$ o $s/B=B/K<5$, respectivamente. En adelante $K<B<s\le P$ y $B\ge5$. Los primos de la franja son impares, de modo que $2(s-1)<P$ y $s\le P/2+1\le P$.

Si $m_e>23B$, introduzco los $K$ puntos $(M,z+jM)$, $0\le j<K$. Son distintos aun dentro de una fila. Pueden salir de $[1,n]$ y satisfacen $0<X,Y\le4P^2K\le P^5$. Para una marca de la fila se tiene sobre los enteros $Y+(t-j)X=i$. Por tanto la copia está en la recta $Y=a_r-\tau X\bmod r$, con $\tau=t-j\in[1-K,K-1]$. El tamaño del conjunto de etiquetas admisibles pasa de $sK$ a $s(2K-1)$. Esta comparación de tamaños se refiere a las etiquetas **posibles**. La cantidad efectivamente observada puede multiplicarse por $K$.

La identidad de la pendiente corresponde a [B-218, §§1 y 6](../../packets/incidencias_altas/informe.md). En [B-239, (1)](../../packets/listas_dobles/informe.md) se desplazan las clases y después se normaliza el origen de cada fila, de ahí el signo positivo de aquel índice. En B-253 permanece fijo el sitio marcado y se cambia su representante. No hacen falta ni la poda del primer trabajo ni la concentración crítica o las probabilidades del segundo.

Sean $\ell=\lfloor B/5\rfloor\ge1$, $H(u)=(u+1)(u+2)/2$ y $J=H(\ell)$. Si la evaluación de todos los monomios de grado a lo sumo $\ell$ tiene rango $J$ sobre $\mathbb Q$, extraigo $J$ filas con determinante entero $\Delta\ne0$. Como $J\le3\ell^2\le P^4$, la expansión por permutaciones da
$$
 |\Delta|\le J!P^{5\ell J}\le P^{(5\ell+4)J}.
$$
Para un $r$ fijo hay $v_r$ filas marcadas. En cada recta las filas son combinaciones de los $\ell+1$ vectores de coeficientes de las potencias de $X$ tras la sustitución. Incluir todas las demás filas da rango
$$
 j_r\le J-v_r+(2K-1)(\ell+1).
$$
Tomando una base de filas módulo $r$, resto a cada fila restante una combinación entera de las de la base. El determinante se conserva y salen $J-j_r$ factores $r$. Las operaciones se pueden escoger de nuevo para cada primo porque se prueba la divisibilidad del mismo entero. Así
$$
 \frac{\log_P|\Delta|}{J}\ge\frac{\sum_r(J-j_r)}J
 >23B-\frac{2s(2K-1)}{\ell+2}
 >23B-\frac{4B^2}{\ell+2}>3B.
$$
Cada copia cuenta $m_e$ primos diferentes. La cota superior da $5\ell+4\le B+4<3B$. La contradicción deja una relación racional no nula $G$ de grado $\le\ell$. También existe si hay menos de $J$ puntos. Si faltan filas altas basta ya la cuenta de filas bajas.

**Contrastes exactos del rango.** En estos dos ensayos locales tomo todos los primos de la franja. Los extremos de las parejas son disjuntos y reciben las clases de su $z$. A los primos indicados como marcas les doy clase uno y prioridad en el recorte. Los demás pueden tomar clase cero. Estos menores prueban el paso de rango sobre filas reales sin pedir que sean altas.

* Con $P=1000$, $n=P^2$, $\ell=2$, agrupo los doce primeros primos en seis parejas consecutivas y tomo $z=(1,1,1,1998,3995,2000)$. Para $r=1997,1999$ hay cinco y cuatro filas marcadas, con rangos cuatro y cinco. El determinante vale $28542763578315775408360153661952$. Sus valoraciones son dos y uno, justo los dos defectos.
* Con $P=3000$, $n=2P^2$, $s=353$, $\ell=5$, $r=5987$, agrupo por parejas los ocho primeros primos y los catorce inmediatamente anteriores a $r$. Para $0\le i\le10$ pongo $t_i=1$ si $i<4$ y cero en otro caso, $z_i=((1-t_iM_i)\bmod r)+(i^2+1)r$. Tomo ambas copias de cada fila salvo la segunda de la última. Las 21 copias, seis exteriores, aportan $6,11,4$ marcas de índices $-1,0,1$. Obtengo rango 15 y $\Delta/r^8\equiv1289\bmod r$ con las columnas ordenadas por grado total y luego por potencia creciente de $X$. Reemplazar $2K-1$ por $K$ exigiría $21-2\cdot6=9$ factores. Este es el mutante del control.

## 2. Intersecciones, órbitas, altura y raíces

Pongo $T^j h(X,Y)=h(X,Y+jX)$ y $H_*=\gcd_{0\le j<K}T^jG$ sobre $\mathbb Q$. En cada base alta se anulan todos los $T^jG$. Donde $H_*\ne0$ se anulan todos los $Q_j=T^jG/H_*$. El máximo común divisor de estos cocientes es uno, incluidas las multiplicidades. Un $Q_0$ constante ya excluye tales puntos. En otro caso, para cada factor irreducible de $Q_0$ hay un $Q_j$ no divisible por él. Reducida módulo ese factor, $\sum_j u^jQ_j$ es un polinomio no nulo en $u$ sobre un dominio, con finitas raíces enteras. Hay un mismo $u$ que evita todos esos ceros y da una combinación coprima con $Q_0$.

**Bézout.** Reconstruí el argumento de [B-241, §3.1](../../packets/curvatura/informe.md) y [su lectura, §2.1](../lectura_curvatura/informe.md). Para dos polinomios coprimos de grados positivos $a,b$, supónganse $ab+1$ puntos racionales comunes distintos. En $X'=X+cY,\ Y'=Y$ cada par de puntos excluye a lo sumo un $c$ para separar sus abscisas. Las formas principales evaluadas en $(-c,1)$ solo excluyen finitos $c$ adicionales. Así los coeficientes líderes en $Y'$ son constantes no nulas y por Gauss los polinomios siguen coprimos en $\mathbb Q(X')[Y']$. El mapa $(U,V)\mapsto Uf+Vg$ en grados menores que $b,a$ es inyectivo pues $g\mid U$ obliga a $U=0$, luego $V=0$. Su determinante no nulo se anularía en cada abscisa, ya que entonces todos los elementos de la imagen se anulan en la raíz común. Para la columna de $(Y')^j f$ y fila $i$ la cota de grado de una entrada no nula es $a+j-i$, e igual con $b$ para $g$. En cada término del determinante suman $2ab+\binom b2+\binom a2-\binom{a+b}2=ab$. Imposible. Una constante no nula no tiene ceros.

Esto aparta a lo sumo $\ell^2$ filas altas. Los factores de $H_*$ que solo dependen de $X$ cuestan a lo sumo $\ell$ filas más, usando sus raíces y la distinción de los productos. Los ensayos incluyen un caso de igualdad en Bézout. Para $P=201/2$ las curvas
$$
 (Y-1)(Y-13)=0,\qquad
 \prod_{b\in\{11008,22486,24510\}}(X-Y-b)=0
$$
se cortan en seis puntos. Las seis abscisas $M$ son productos de doce primos distintos de la franja. El control calcula la matriz de Sylvester en esas abscisas y en ocho abscisas más, donde contrasta su determinante con $\prod_M(X-M)$.

**Selección.** $T$ es invertible, conserva irreducibilidad y grado total. Si $h$ tiene grado $m>0$ en $Y$ y coeficiente superior $h_m(X)$, de $T^a h=\lambda h$ se infiere primero $\lambda=1$ y después $maXh_m=0$. Luego $a=0$. Esto usa característica cero. En cada órbita de factores no verticales de $G$, fijo un representante $h$ e índices $A_h=\{a:T^ah\mid G\}$. Sin multiplicidad,
$$
 \sum_h |A_h|\deg h\le\ell,\qquad
 T^b h\mid H_*\ \Longrightarrow\ b-j\in A_h\quad(0\le j<K).
$$
La segunda afirmación se obtiene aplicando $T^{-j}$ a $T^b h\mid T^jG$. Elijo en cada $A_h$ una clase módulo $K$ con ocupación mínima. Puede estar vacía si la órbita no tiene un bloque completo. El producto $F_0$ de los factores elegidos tiene grado $d\le\ell/K$. Cada base alta restante anula algún $T^b h\mid H_*$. El intervalo $[b-K+1,b]$ contiene un único $c$ de la clase elegida para esa órbita. Con $j=b-c$,
$$
 (T^ch)(M,z+jM)=(T^b h)(M,z)=0 .
$$
Se conserva una sola copia por fila, también si se podía elegir entre varios factores. Si queda alguna fila se tiene $d\ge1$. Si no queda ninguna, se salta al balance.

**Palomar.** Con $J'=H(2d)$, los $H(d)$ múltiplos de $F_0$ por monomios de grado $\le d$ son independientes por integridad del anillo y pertenecen al núcleo de evaluación. El rango $m$ cumple
$$
 \frac{m}{J'-m}\le\frac{H(2d)-H(d)}{H(d)}=\frac{3d}{d+2}<3.
$$
Como $d\le\sqrt{s/K}/5$, se tiene $J'\le6d^2\le6P$ y $3J'\le18P\le P^6$. Para $N=\lfloor P^{48d}\rfloor$, las evaluaciones de la caja entera $[0,N]^{J'}$ en $m$ filas independientes son enteras. Su número es a lo sumo
$$
 (2J'NP^{10d}+1)^m\le(N+1)^mP^{16dm}<(N+1)^{J'}
$$
por $16dm<48d(J'-m)$ y $P^{48d}<N+1$. La diferencia de dos entradas con igual imagen da $F\ne0$ entero, de altura $\le N$ y grado $1\le D\le2d$. Una constante no nula quedaría excluida por cualquier fila. Todas las filas son combinaciones racionales de las elegidas. Aquí no se exige $F_0\mid F$. Como contraste, con el mismo $P=201/2$ y diez parejas de extremos distintos, cinco puntos en cada horizontal anterior dan rango nueve módulo 1009 en grado cuatro. Los seis múltiplos del producto de las horizontales fijan el rango racional en nueve. El control verifica la desigualdad del palomar con el piso racional no trivial.

**Excepciones y contabilidad.** La parte principal $F_D$ se transforma en un polinomio no nulo $Z_\tau=F_D(1,-\tau)$ porque los distintos exponentes de $Y$ siguen siendo distintos. Para $|\tau|<K<P$,
$$
 |Z_\tau|\le(2d+1)P^{48d+2d}\le P^{52d}
$$
por $2d+1\le4^d$. Los ceros enteros son a lo sumo $2d$ y cada uno cuesta $\le2K$ marcas en una fila con $j$ fijado. Para cada valor no nulo hay a lo sumo $52d$ divisores primos distintos mayores que $P$, cada uno usado a lo sumo una vez en esa fila. Esto cubre incluso una reducción nula de $F$. El coste combinado por fila es
$$
 4dK+(2K-1)52d\le108dK\le108\ell<23B .
$$
Para $r\nmid Z_\tau$, la sustitución $F(X,a_r-\tau X)$ módulo $r$ conserva grado $D$. Una marca hace raíz a $M\bmod r$. Dado el residuo y un extremo $p\ne r$, el otro queda determinado módulo $r$ y por ello en el intervalo de longitud $P<r$. Las parejas de una misma raíz son disjuntas, como máximo $\lfloor(s-1)/2\rfloor$. La copia elegida no introduce multiplicidad. El coste global de las etiquetas regulares es $\le s(2K-1)2d(s/2)\le(2/5)s^2B$.

La multiplicidad puede ser real. Con $P=40$, $K=4$, $n=6400$, $S=\{41,47,59,61,67,73,79\}$, doy clase $-3000$ a los seis últimos y $28-3000$ al 41. Las parejas $(47,73),(59,79),(61,67)$ tienen $M\equiv28\bmod41$, $z=M-3000$ y marca $t=0$. Para $j=2$ las tres copias caen fuera de $[1,n]$ y anulan $Y-3X+3000$. La etiqueta $(41,-2)$ da una única raíz 28, compartida por las tres parejas.

Las filas apartadas al principio cuestan $\le(\ell^2+\ell)s\le2s^2B/25$, usando $\ell\ge1$ y $B\le s$. Las bajas y las excepciones de las altas supervivientes juntas consumen $\le23B\binom{s}{2}$. Así
$$
 U_*/2\le(23/2+2/25+2/5)s^2B=11{,}98s^2B.
$$
Esto prueba (1). Si $s\le K^2$, $x_i^2\le4s$ implica $x_i\le2K$. Hasta grado $2K+2$ se conserva el sumando completo de ternas ordenadas y los demás sumandos de $U_*$ son no negativos. Resulta (2).

## 3. Una única fila alta y tres relaciones diferentes

Construí una asignación que sirve a la vez para contrastar la frase sobre los factores del §1 del informe, el orden del m.c.d. y los tres tipos de direcciones. Sean
$$
 P=6\,000\,000,\quad K=600,\quad n=KP^2,\quad s=330\,000,\quad
 p=6\,000\,011,\quad q=6\,000\,023,\quad M=pq=36\,000\,204\,000\,253.
$$
Se cumple $K\le s\le K^2$ y $\ell=2814$. Adjunto a $p,q$ los $s-2$ primeros primos de $(1{,}1P,2P]$. Una criba hasta $2P$ comprueba su disponibilidad. Tomo $a_p=a_q=1$ y reparto los restantes entre los centros $1+tM$ para $0\le t\le274$. Lleno en orden $1,0,2,3,\ldots,274$ con 1200 primos por centro, salvo 1198 en el último, dando a cada primo la clase de su centro. El menor primo añadido, $r_0=6\,600\,001$, está en $t=1$. Todos los centros caen en $[1,n]$.

Cada primo añadido acierta solo en su centro entre los términos de la fila de $p,q$, pues $r\nmid M$ y $r>K$. Por tanto la fila tiene $329\,998$ marcas. Su cuadrado $108\,898\,680\,004$ supera $23^2sK=104\,742\,000\,000$. Toda otra pareja contiene un primo añadido, visita a lo sumo un centro y tiene a lo sumo $1+\lfloor(n-1)/(p r_0)\rfloor=546$ términos. En cada sitio distinto de los centros aciertan a lo sumo dos primos de cada grupo, pues tres darían un producto mayor que $n$ dividiendo una diferencia no nula menor que $n$. Sumando $p,q$ y restando los dos extremos quedan a lo sumo 550 marcas por término. El coste total de esa fila es $\le545\cdot550+1200=300\,950<23B$. Esto acredita la unicidad sin enumerar el intervalo.

Las tres relaciones siguientes se anulan en **todas** las copias altas y tienen grado $\le\ell$.

1. $X-M$ permanece fijo bajo $T$. La fila se descarta como vertical.
2. Sea $A=\{0,\ldots,K\}\setminus\{K/2\}$ y tómese
$$
 G=\left(\prod_{a\in A}(Y+aX)
       \prod_{j=0}^{K-1}(Y-1-jM)\right)^2 .
$$
El grado es $4K=2400$. Las horizontales tienen interceptos distintos y forman órbitas separadas. En el conjunto de índices $A$ de la órbita de $Y$ no hay $K$ enteros consecutivos, así que $H_*=1$. La base $(M,1)$ queda entre las excepciones de Bézout. En cambio, cualesquiera **dos** trasladados de los $K$ tienen factor común, pues $A-A$ contiene todos los enteros entre $1$ y $K-1$. Para la combinación racional sirve $\sum_{u=0}^{K-1} T^uG$. Sobre cada recta de $G$ alguna de las restricciones es un cuadrado no nulo, y se puede evaluar en un punto racional donde sea positivo.
3. Sea
$$
 G=(Y-2)\prod_{u=0}^{K-1}(Y-1-uX).
$$
El factor $Y-2$ está aislado en su órbita, refutando la lectura de la línea 28 que exigiría un bloque para cada factor. En la órbita de $Y-1$ aparecen los índices $1-K,\ldots,0$, y $H_*=Y-1$. Puedo escoger $c=-137$ con $b=0$, por lo que corresponde $j=137$. La copia $(M,1+137M)$ anula $F_0=Y-1-137X$. El signo contrario falla.

Para comprobar la necesidad de ambos descartes del §6 en este tercer caso tomo el polinomio admisible de grado dos
$$
 F=(Y-1-jX)(Y+(r_0+1-j)X-1-M).
$$
Su altura queda por debajo de $P^{48}$ y $d=1$. Para $\tau=t-j$, $Z_\tau=-t(r_0+1-t)$. Hay 1200 marcas de cero entero en $t=0$. En $t=1$, $r=r_0$, el segundo factor tras especializar es $a_{r_0}-1-M+r_0X$, idénticamente nulo módulo $r_0$ aunque $Z_\tau=-r_0\ne0$. Las demás marcas de $t=1$ y todas las de $2\le t\le274$ son regulares, 328.797 en total. El ejemplo usa únicamente clases enteras. No requiere que el palomar devuelva este $F$ en particular.

## 4. Aplicación al tipo de Lean

En [RealBridge](../../../RealBridge.lean) y [FractionalBand](../../../FractionalBand.lean) los supremos entero $E$ y fraccionario $F_n$ se definen sobre todos los reales. Para $n>1$ coinciden con los supremos positivos de [GapProof](../../../GapProof.lean) y [FractionalCut](../../../FractionalCut.lean), usando cero en el vacío. En la versión entera una única función $a:\mathbb N\to\mathbb N$ sirve para todo $[1,n]$. Sus valores se reducen módulo cada primo. [GapHoles](../../../GapHoles.lean) y `Fractional.mem_primes` dan el conjunto de huecos para los primos $n^c<p\le n$.

Para $P=n^{F_n}$ se tiene `Mobile.lower n` igual a [`dyadic P`](../../../MobileCount.lean) por [MobileSupport](../../../MobileSupport.lean). La resta de los dos conjuntos de primos hasta los pisos da exactamente $(P,2P]$. Si $P$ es primo queda excluido. El grado de [Energy](../../../Energy.lean) es $x_i$, [MixLarge](../../../MixLarge.lean) lo conserva con $x_i^2\le4s$ y lo pone a cero en otro caso. [MixTest](../../../MixTest.lean), `trimmed_eq`, cuenta entonces $U$ mediante `pairs` de [Overlap](../../../Overlap.lean). Las restas en naturales dan el mismo cero que el producto entero para $x_i=0,1,2$. Así se recupera $U=\sum_{1\le i\le n,\ x_i^2\le4s}x_i(x_i-1)(x_i-2)$, sin grados de otras franjas ni pesos. Toda elección de residuos se puede extender a una función total. Esto cubre las clases trasladadas que usa [MixTrim](../../../MixTrim.lean).

En una prueba local del recorte, sin imponer $P=n^{F_n}$, el control toma $P=43$, $s=9$, $n=3699$, $K=3$. Doy clase cero a los seis primeros primos, uno a los demás. Al sumar uno a todas las clases, $U$ pasa de 12 a 132. En el primer sitio aparece grado seis, justo $x_i^2=4s$. Para $n=1$ con las clases desplazadas se tiene $K=1$, $U=120$ y $U_*=60$. La primera desigualdad de (2) fallaría si se retirase sin más la hipótesis $s\le K^2$.

**Sustitución.** Con $u=\log n$, $\delta=3/e-1$, $R=n/P^3$, [`base_bounds`](../../../MobileBounds.lean), `dyadic_lower` y [`numerical_scale`](../../../CutEstimateScale.lean) implican eventualmente
$$
 n^{9/25}\le P\le n^{3/8},\qquad
 s\ge P/(4\log P)\ge P/(4u),\qquad
 n^{-\delta}/4\,000\,000<R\le n^{-2/25}.
$$
En particular $P\ge2$, $n<P^3$, $K\ge n^{1/4}$, $s\le P\le K^2$ y $K\le2n/P^2$. De $K/s\le8Ru=o(1)$ sale también $K\le s$. La cota (2) sobre la franja completa da, para el mismo $s$ del teorema,
$$
 U\le24s^3\sqrt{K/s}\le72s^3\sqrt{Ru}=:L,\qquad
 L/n\ge\frac{72}{64\sqrt R\,u^{5/2}}\longrightarrow\infty .
$$
En [`Edge.from_triples`](../../../EdgeTrim.lean), líneas 14–35, el umbral en $n$ precede a la elección de $L,V$. Por eso sirven este $L$ y $V=10^{-19}n^{-\delta/2}/\sqrt u$. Se satisface [`Pass.Admits`](../../../PassWindow.lean) porque $0<\delta/2<3/20$, de modo que $Vn^{3/20}\to\infty$ y $12Vu\to0$. El margen de la última premisa se obtiene calculando
$$
 \frac{2\cdot10^{13}VP^3L}{ns^3}
 =2\cdot10^{13}\cdot72\cdot10^{-19}
     \frac{n^{-\delta/2}}{\sqrt R}
 <2\cdot10^{13}\cdot72\cdot10^{-19}\cdot2000
 =\frac{36}{125}.
$$

Seguí las dos ramas de la prueba de la interfaz. Escribiendo $H=1000nV$ y $Q=n^2/(2\cdot10^{10}P^3)$, si $H<Q$ basta [MobileHoles](../../../MobileHoles.lean). Si $Q\le H$, se tiene $H\le n$ para $u\ge1000$ por `Admits`. Multiplicar la última premisa por $n$ da el coste exacto de [MobileTrim](../../../MobileTrim.lean). Ambos casos dan más de $1000nV$ huecos en $F_n$. [PassStep](../../../PassStep.lean) y [SieveSlice](../../../SieveSlice.lean) pagan $\le640n(3V/2)=960nV$ al bajar el corte conservando las clases. Si $P$ es primo, se incorpora al bajar el corte. Por inclusión quedan más de $40nV$ huecos para toda elección en todo $c\ge F_n-3V/2$, y $E\le F_n-3V/2<F_n-V$ sin suponer alcanzado el supremo.

Esto concuerda con la [interfaz de B-252, §3](../../packets/potencia_limite/informe.md) y su [contraste](../../statement_checks/lectura28b/contraste.md). En [B-241, (4)](../../packets/curvatura/informe.md) se usa $8s^2B$ en $(P,1{,}21P]$ para $\log n\ge1000$. Esa franja por sí sola no acredita la premisa para `lower n`. Las separaciones escritas de [B-228](../../packets/brecha_entera/alcance.md) y [B-241](../../packets/curvatura/alcance.md) ya tienen la misma escala $n^{-\delta/2}/\sqrt u$ con coeficientes mejores. B-253 no transfiere un umbral efectivo.

## 5. Límite y ensayo siguiente

Hay una limitación adicional de la aplicación. Incluso con $U=0$, las premisas $n\le L$ y $2\cdot10^{13}VP^3L\le ns^3$ exigen
$$
 V\le\frac{1}{2\cdot10^{13}}\left(\frac{s}{P}\right)^3
 =O((\log n)^{-3})
$$
por $s\le\pi(2P)$ y el teorema de los números primos. Además `Admits` ya impone $V\le1/(12\log n)$. Una mejora de la constante de (1) no puede producir una separación fija por esta interfaz.

**Ensayo abierto de primer orden.** Tomar $A=(n^{0{,}37},n^{0{,}38}]\cap\mathbb P$, $C=(n^{0{,}39},n^{0{,}40}]\cap\mathbb P$ y $I=[n/2,3n/4]\cap\mathbb Z$. Fijar solo las clases de $A$, con grados $x_i$. Para $f_i=x_i(x_i-1)\mathbf 1_{x_i^2\le4|A|}$, intentar acotar uniformemente
$$
 \sum_{r\in C}\max_{b\bmod r}\left(
   \sum_{\substack{i\in I\\i\equiv b\bmod r}} f_i
   -\frac1r\sum_{i\in I}f_i\right)=O(n).
$$
El primer cálculo sería separar el sumando por los índices de las filas de cada pareja de $A$ manteniendo un solo máximo por $r$ para todas ellas. El término medio ya es $O(n)$ por el recuento de parejas por congruencias y la masa recíproca acotada de $C$.

Para ver el efecto, sean $y_i$ los grados de cualquier elección en $C$ y $m_D=\sum_{p\in D}1/p$. En $I$ la suma de $x_i y_i$ vale $nm_A m_C/4+o(n)$ por el teorema chino del resto, con error $O(|A||C|+1)=o(n)$. Ambas masas tienen límite positivo. Al restringir a $\Omega=\{i\in I:0<x_i,\ x_i^2\le4|A|\}$ se pierde $o(n)$ por Cauchy, `Mix.removed_squares` y $\sum_{i\in I} y_i^2=O(n)$ por la misma cuenta de parejas y la diagonal. En efecto los grados excluidos de $A$ tienen suma de cuadrados $\le2|A|^2=o(n)$. Si $J=\sum_{\Omega}x_i y_i$, el tope propuesto daría $\sum_{i\in I} f_i y_i=O(n)$ y
$$
 J^2\le\left(\sum_{\Omega} y_i\right)
           \left(J+\sum_{i\in I} f_i y_i\right)
 \le W\big(J+O(n)\big).
$$
Aquí $W$ es el exceso de cualquier familia que incluya ambas franjas. En $\Omega$ se tiene $x_i+y_i-1\ge y_i$ porque ya incide un primo de $A$. Resultaría $W\ge\eta n$ con $\eta>0$ fijo y, por capacidad, se excluiría un corte fijo inmediatamente inferior a $1/e$. La dificultad pendiente es el máximo agregado. La cota de B-253 para una sola franja no controla este término de ternas mixtas.

## 6. Fuentes y reproducción

Leí íntegramente el informe y el verificador de B-253, el informe de B-241, el de B-252 y los tres módulos de Lean de la ficha. Para los antecedentes históricos de B-218, B-239 y la revisión de B-241 hice lectura parcial de las secciones pertinentes a las filas, los índices, el determinante y Bézout. Verifiqué las definiciones y demostraciones de las entradas directas de la aplicación en los módulos enlazados. La lectura es parcial en sus dependencias transitivas. No ejecuté Lean, no reaudité Mathlib y no cambio el estado matemático.

Comprobé los ocho SHA-256 de la [ficha de B-253](../../../docs/research/priority-state.json), además de los dos del relevo de producción. Coinciden. Al inicio `HEAD` y `main` correspondían a la copia reservada, con árbol limpio y sin remoto. Entre la reserva y la copia solo cambió el registro de asignaciones. Frente a la copia del productor `498c44d40ce52cb4384f29f6c74243b22cb346b2` no cambian los módulos de Lean. Al cotejar `main` en `fff1a153e34dfc04d402e82d3948660b807e65be` solo diferían respecto a esta copia el registro y un log de integración. El análisis se mantuvo sobre las fuentes reservadas.

| Fuente | SHA-256 |
|---|---|
| [Verificador del autor](../../packets/copias_filas/verificar.py) | `aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4` |
| [Control del lector](control.py) | `a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48` |
| `EdgeTrim.lean` | `ac9b82da436342e07dc39eed45da90d01fa35b2aa5397d64e1b1e2f17aa77930` |
| `MixTest.lean` | `842bbb973ea2304437c5b2d0079e9391c28d47fc7e3a75d3e5dd2051713eb733` |
| `MobileSupport.lean` | `8014324792806716e254e58a48a7e491d12b62bce467d9842b87e659694dea0a` |
| `MobileBounds.lean` | `31271af03bd9df7ff65d094b8458363e893e9f689044eeaacad067322635e709` |
| `MobileCount.lean` | `f850ed23a212700d0c583eeddc18d4b2482fa98219c4318b349158c8787805cc` |
| `CutEstimateScale.lean` | `3caa52dc1b0b523f642e64c9e82cca956c262c899d69c0293cfcf024df412d52` |
| `PassWindow.lean` | `87b0f03a743a17159b39e7e24b4ceddf75133907795fc5ed3ee2e9eca734829b` |

El control recorre directamente los sitios de los ejemplos del autor. Para cada pareja de un sitio con $m$ marcas, la contribución al contador negativo es $m(K-1-t)$. Para contar copias de fila se toma la unión de los $(M,j)$ con $j>t$ dentro de cada ensayo. Resultan 267 ensayos, 241 datos distintos $(P,n,a)$, 22 con recorte efectivo, 489 representantes iguales al módulo, 4249 marcas originales, 50.270 copias de marcas con índice negativo en 10.473 copias de fila y 33.728 copias de marcas exteriores. Los bloques de la prueba de órbitas suman $\sum_{K=1}^7(12-K)2^{11-K}=20\,432$. Las 75 matrices son $5\cdot5\cdot3$. Para las pendientes del autor, en $-9\le\tau\le9$ módulo 13 el cambio de $-10$ a $-11$ introduce $Z_{-2}=-13$, antes ausente como dirección mala de valor no nulo.

Desde la raíz, en Python 3.12.14, ejecuté los dos programas con y sin `-O`, en modo normal y con `--self-test`.

~~~sh
python3 -B research/reviews/lectura_copias/control.py
python3 -B research/reviews/lectura_copias/control.py --self-test
python3 -B research/packets/copias_filas/verificar.py
python3 -B research/packets/copias_filas/verificar.py --self-test
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_copias --allow-no-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/copias_filas --strict-warnings
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Los dos controles normales dan `CONTROL_OK` y código 0. Los mutantes dan código 10 y las mismas salidas con o sin optimización.

~~~text
VIOLATION: r = 5987 rango = 15 valoración = 8 mínimo exigido = 9 con 2 direcciones
VIOLATION: signo 221 1 19 0 1
~~~

Pasaron ambos análisis estáticos sin avisos, `git diff --check` y `git diff --no-index --check` contra `/dev/null` para cada fichero nuevo, sin errores de espacios. El control público de esta copia registró 2443 archivos, 482 módulos, 256 lemas y objetivos, 117 investigaciones y siete reservas. Los cálculos finitos discriminan pasos locales. El dictamen sobre los cuantificadores y los límites es una revisión matemática escrita.

## Anexo independiente del lector · Qué datos locales no bastan para el ensayo

Esta construcción es una propuesta separada del dictamen de B-253, pendiente de su propia revisión. Adapta la interpolación y la reparación por parejas de [campoTernas, §§1–2](../../../concentracion/ronda8/campoTernas.md). La novedad que se ensaya es mantener los tamaños de las clases y de las intersecciones de dos franjas reales de primos en muchos intervalos a la vez. **Las clases construidas son subconjuntos arbitrarios**. Su tamaño coincide con el de clases de congruencia en los bloques especificados. No se afirma que sus posiciones satisfagan las congruencias.

### A.1. Enunciado

Para $k\ge1$ fijo, $q$ primo impar suficientemente grande, sean
$$
 n=q^{15k+2},\qquad R=4\lfloor q^{3k-2}/4\rfloor,\qquad
 b_j=\lfloor jn/R\rfloor,\qquad I_j=(b_{j-1},b_j]\cap\mathbb Z
 \quad(1\le j\le R).
$$
En el anexo $R$ designa el número de intervalos. Vale $R\sim n^{1/5-12/(5(15k+2))}$. Escribo $D=A\cup C$ para las dos franjas del §5 y $\mathcal P=(n^{1/e},n]\cap\mathbb P$. Existen conjuntos $E_p\subseteq[1,n]\cap\mathbb Z$, uno por $p\in\mathcal P$, y residuos $a_p$ tales que se cumplen simultáneamente las siguientes propiedades.

1. En cada $I_j$ el tamaño de $E_p$ coincide con el número de enteros en la clase $a_p\bmod p$. En $D$ tomo $a_p=0$.
2. Para $p,r\in D$ distintos, en cada $I_j$ el tamaño de $E_p\cap E_r$ coincide con el número de múltiplos de $pr$.
3. Toda terna de primos distintos tiene a lo sumo un encuentro en el intervalo entero. El exceso y los huecos de la familia completa son $o(n)$. El exceso de $D$ es $O(n/q)$.
4. Si $x_i,y_i$ son los grados de $A,C$ en esos conjuntos, se cumple $x_i^2\le4|A|$ en todo sitio y $\sum_{i\in I}x_i(x_i-1)y_i\gg nq$ en el intervalo del §5.

En particular, los datos de las dos primeras propiedades y la unicidad de ternas, incluso con cobertura de $n-o(n)$ sitios, permiten un tamaño superlineal para ese momento mixto. La propiedad 2 solo se exige dentro de $D$.

### A.2. Asignación de las etiquetas

Por el teorema de los números primos y sumación parcial, $m_D=\sum_{p\in D}1/p\to m=\log(38/37)+\log(40/39)<0{,}06$. Escribo $a=5k$ y $b=k+1$. Cada $p\in D$ recibirá un parámetro $t_p\in\mathbb F_q^*$, un vector $u_p\in\mathbb F_q^a$ y un conjunto $Z_p\subseteq\mathbb F_q^b$ de tamaño
$$
 h_p=\left\lfloor (1-1/q)\frac{q^{6k+2}}p\right\rfloor,\qquad
 1-1/q-q^{-6/5}\le\theta_p:=\frac{ph_p}{q^{6k+2}}\le1-1/q.
$$
La desigualdad usa $p\le n^{0{,}40}=q^{6k+4/5}$. Por el otro extremo, $h_p\le q^{0{,}45k+1{,}26}=o(q^b)$. Para cada pareja $(t,u)$ los conjuntos asignados deben ser disjuntos. Caben por asignación sucesiva. Hay $(q-1)q^a$ cajas de $q^b$ posiciones cada una y $\sum h_p\le q^{6k+2}m_D$. Pasar a otra caja solo cuando no cabe el siguiente conjunto deja menos de $\max h_p$ sitios sin usar en cada caja cerrada. La capacidad utilizable supera la suma solicitada. Para cada $t$ queda además
$$
 \sum_{p:t_p=t}\frac1p
 \le\frac{\sum_{p:t_p=t}h_p}{q^{6k+2}\min_{p\in D}\theta_p}
 \le\frac{1}{q\min_{p\in D}\theta_p}=O(1/q).
$$

### A.3. Sitios comunes e intersecciones exactas

Tomo triples $(U,V,W)\in(\mathbb F_q^a)^3$. Fijo para cada $I_j$ un valor distinto de las $a-2b=3k-2$ últimas coordenadas de $W$. Hay $q^{3k-2}$ valores posibles. El conjunto $H_j$ de triples con esa cola tiene $q^{12k+2}$ elementos, que se colocan en posiciones distintas de $I_j$ porque $|I_j|\ge n/R-1$. Para $t\ne0$ defino
$$
 u_t=U+tV+t^2W,\qquad z_t=(W_i+tW_{b+i})_{1\le i\le b}.
$$
En $H_j$ asigno $p$ si $u_{t_p}=u_p$ y $z_{t_p}\in Z_p$. A cada posición le corresponde a lo sumo un primo por parámetro. Para $t\ne t'$ la aplicación a $(u_t,z_t,u_{t'},z_{t'})$ es biyectiva sobre dos copias de $\mathbb F_q^a\times\mathbb F_q^b$. Las dos $z$ recuperan las $2b$ coordenadas libres de $W$ y las dos $u$ recuperan $U,V$. Tres $u$ de parámetros distintos determinan $U,V,W$ por interpolación cuadrática, incluso antes de fijar la cola. Por tanto las ternas son únicas en **todos** los bloques juntos.

En cada $H_j$ hay $h_p q^{6k+1}$ sitios de $p$. El número de encuentros de $p,r$ es cero para un parámetro común y $h_ph_r$ en otro caso. Sea
$$
 L_j(v)=\lfloor b_j/v\rfloor-\lfloor b_{j-1}/v\rfloor
       =n/(Rv)+O(1).
$$
Si $t_p\ne t_r$, entonces
$$
 h_p h_r
 = \theta_p\theta_r\frac{R}{q^{3k-2}}\frac n{Rpr}
 =(1-O(1/q))\frac n{Rpr}
 \ \le\ (1-1/q)^2\frac n{Rpr}.
$$
El margen supera el redondeo pues $n/(Rpr)\ge q^{12/5}$. Para cada pareja se puede completar hasta $L_j(pr)$ con sitios nuevos de grado exactamente dos, todos distintos. La suma de los déficits de parámetros distintos es $O(n/q)$, ya que cada déficit es $O(n/(qRpr))$. Para los parámetros iguales el coste total se acota por
$$
 \sum_t\sum_{\substack{p<r\\t_p=t_r=t}}\left\lfloor\frac n{pr}\right\rfloor
 \le\frac n2\sum_t\left(\sum_{p:t_p=t}\frac1p\right)^2=O(n/q).
$$
La contribución de los $H_j$ al exceso también es $O(n/q)$ por tener a lo sumo $n/q^2$ sitios de grado menor que $q$.

Falta justificar que caben todas las incorporaciones. Para un primo dado, la ocupación después de las parejas es a lo sumo
$$
 h_p q^{6k+1}+\sum_{r\in D\setminus\{p\}} L_j(pr)
 \le (1/q+m_D)\frac n{Rp}+O(|D|)<L_j(p).
$$
En efecto $|D|\le n^{0{,}40}$ y $n/(Rp)\ge q^{12/5} n^{0{,}40}$. Añado sitios simples hasta $L_j(p)$. El total de posiciones necesarias, aun reservando todo $H_j$, no excede
$$
 q^{12k+2}+\sum_{p\in D}L_j(p)\le(q^{-2}+m_D)n/R+O(|D|)<|I_j|.
$$
Esto prueba conjuntamente la capacidad por primo y por bloque. Ningún sitio añadido contiene una terna.

### A.4. Extensión a los restantes primos y tamaño del momento

En cada $I_j$ hay $M_j=(m+o(1))|I_j|$ incidencias del núcleo $D$, uniformemente. Para cada $p\in\mathcal P\setminus D$ sorteo un único residuo uniforme, independientemente entre primos, solo para fijar el número de incidencias requerido en cada bloque. Su suma $T_j$ tiene media $(1-m+o(1))|I_j|$ por $\sum_{\mathcal P}1/p\to1$. La varianza es $O(|I_j|)$ porque cada longitud es la suma de un entero fijo y una variable de Bernoulli cuya varianza no excede la media de la longitud. Por Chebyshev y unión, la probabilidad de desvío mayor que $n^{-1/5}|I_j|$ en algún bloque es $O(R^2n^{2/5}/n)=o(1)$. Fijo residuos que satisfacen todas las cotas.

Coloco las $T_j$ incidencias adicionales en sitios distintos de cada bloque, primero en los vacíos y luego en los de grado uno de $D$. Hay al menos $|I_j|-M_j/2>T_j$ sitios disponibles. Repartirlos entre los primos según sus longitudes no crea ternas. Si $W_j$ es el exceso de $D$ en $I_j$, antes de añadirlos hay $|I_j|-M_j+W_j$ huecos. Después, tanto los huecos como el exceso están acotados por $W_j+\bigl|\,|I_j|-M_j-T_j\,\bigr|$, donde las barras exteriores denotan valor absoluto. La suma sobre los bloques es $o(n)$.

Por último $I$ es la unión de los bloques del tercer cuarto, pues $n$ es impar y $4\mid R$. Dentro de $D$ todos los grados son $\le q$, así que $x_i^2\le4|A|$ para $q$ grande por el recuento de primos. La propiedad 2 da $J=\sum_I x_i y_i\sim nm_A m_C/4$, con $m_A,m_C$ de límites positivos. El argumento de Cauchy del §5, aplicado solo a $D$, obliga a $\sum_I x_i(x_i-1)y_i\gg nq$. El término medio de las parejas de $A$ sigue siendo $O(n)$ por la propiedad 2. Incluso se pueden completar las etiquetas $E_p$ a particiones abstractas de cada bloque con los tamaños de todos los residuos, asignando por separado las plazas sobrantes de cada primo. Entonces el máximo agregado análogo al del §5 excede todo múltiplo fijo de $n$.

**Límite del ejemplo.** La construcción no da progresiones de paso $p$ ni encuentros espaciados por $pr$. Tampoco asegura el recuento de parejas con un primo fuera de $D$ ni en intervalos arbitrarios que corten los bloques. No refuta una estimación aritmética para clases verdaderas ni produce una cobertura del problema 688.

**Control finito del anexo.** Con $q=5$, $k=1$ hay cuatro bloques y 759 y 1239 primos en $A,C$. Para este ensayo se alternan $t=1,2$ en $A$ y $t=3,4$ en $C$, con $u$ distintos dentro de cada $t$. El programa comprueba los seis rangos 14 de las proyecciones y las cuatro matrices de interpolación. Procesa 7.980.012 recuentos de pareja y bloque, verifica capacidad por cotas enteras, obtiene un margen mínimo 34 usando la longitud del bloque menor y cuenta 669.814.165 posiciones de reparación. El cálculo comprueba el núcleo para esos parámetros. La extensión probabilística y el límite son argumentos escritos.
