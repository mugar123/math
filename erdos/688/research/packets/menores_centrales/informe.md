# B-364 · Qué parte de los cocientes viene de las clases completas

Codex, producción `menores_centrales`, lote 275 del 28 de diciembre de 2026 UTC. Base de reserva `bac8440a9a049df43f97f18f3af19cbf43539f4c`, rama `r20/menores_centrales` en `8e86976025e5bccb32e4ae88d04079a79448e179`. Estado, prioridad y catálogo **162/15/337**. Prueba escrita de autor. En §3 compruebo por separado el anexo A del [dictamen de B-360](../../reviews/lectura_paridad360/informe.md).

## 1. Pregunta, resultados y límite

Trabajo en $I=\{1,\ldots,M\}$ con
$$
 a=7/12,\qquad b=59/100,\qquad
 \mathcal P=(M^a,M^b]\cap\mathbb P,\qquad T=\lceil M^{9/50}\rceil .
$$
En un conjunto alternante $A=\{x_1<\cdots<x_n\}\subseteq I$ los saltos sucesivos son impares. Para los menores positivos de B-360 (47) pongo $Q_j=H_{j-1}/H_j$. El problema es aislar el peso de las clases completas en los numeradores de los $Q_j$ y atacar un ahorro fijo frente a $(b-a)M\log M$. Ensayé primero el mínimo común múltiplo del dictamen. Lo puede inflar la cancelación en el menor anterior, como en el empate de 5. Mi criterio de cierre fue obtener el margen o eliminar la hipótesis de separación y localizar con una prueba el siguiente fallo.

* **Sin modificar los nodos**, en (8)–(13) separo exactamente dos contribuciones en cada cociente para todos los primos. La parte que procede de los divisores de la matriz completa se puede leer con solo los $H_i$, por una envolvente convexa. Los otros factores miden las cancelaciones en los menores principales. Si hay una clase completa de tamaño máximo $k$ y $p$ es impar con $p^2>M$, la primera parte aporta entre $k+1-2j$ y $k-1$ en el exponente para cada $1\le j\le k$. Los máximos empatados están permitidos.
* **En los cocientes originales de un mismo conjunto ampliado** se puede trabajar, cuando hay al menos $T$ nodos, incluso con el **máximo común divisor**
$$
                 G_T(A)=\gcd_{1\le j\le T}\operatorname{num} Q_j(A).
                 \tag{1}
$$
Para $n=o(M)$ doy una ampliación alternante $A'\supseteq A$ de tamaño $n+O(M^{49/50})$. En cada primo de la franja con clase completa en $A$, salvo una familia de coste $o(M)$ en (15), **a la vez en los $T$ índices**, se cumple
$$
         \lfloor M/p\rfloor-74j\le v_p Q_j(A')\le\lfloor M/p\rfloor+72(j-1).
         \tag{2}
$$
Esto incluye toda sucesión hipotética que impida el margen. La demostración necesita acotar valuaciones altas incluso cuando algún determinante se anula módulo $p$ tras la normalización. El §6 trata ese punto. El §7.1 muestra que se puede incluir en el máximo común divisor una familia de variaciones por pares y, en un régimen, añadir solo $o(n)$ nodos a un conjunto alternante que contenga una clase por primo de toda la franja.
* Para productos consecutivos de $\beta$ cobro en §7.2 el término principal entre un inicio cualquiera de los $T$ primeros y un **mismo extremo** a lo sumo $\lceil M^b\rceil$, con (24c) para la parte exacta y (24d) para los productos reducidos en la ampliación. En (24e) se puede prescribir además cualquier extremo en una ventana alrededor del centro por la izquierda. En (24f) la ampliación puede evitar cualquier lista prefijada de hasta $M^{61/100}$ primos mayores que $M$ en los primeros cocientes. En (24h) y (24k) obtengo una cota $o(M\log M)$ sin fijar una lista para la suma de los costes de los factores mayores que $M$ compartidos por denominadores vecinos en un prefijo creciente.
* Para un intervalo de índices, sumar logaritmos reales y acotar el denominador reducido del producto sin distinguir los primos tiene una obstrucción en los propios nodos alternantes. En §8 construyo $A$ con $\log D(A,h)=O(M)$ y $J=\lfloor M^{1/100}\rfloor<T$ donde el **denominador de $\prod_{j=1}^J Q_j=1/H_J$**, ya reducido, tiene logaritmo que supera todo múltiplo de $M\log M$. Los primos responsables quedan fuera de $\mathcal P$. En esa franja el coste de interpolación es pequeño y hasta los dos menores finales del producto tienen las valuaciones esperadas.

El §7 prueba la equivalencia del margen para (1) con la densidad positiva de B-357. **Falta la cota superior para (1)**. El resultado actual no mejora $1/e$.

## 2. Premisas aritméticas y cuantificadores

Para $A\ne\varnothing$ uso
$$
 F(X)=\prod_{x\in A}(X-x),\quad w_x=1/|F'(x)|,\quad
 \mu_i=\sum_{x\in A}w_x x^i,\quad
 H_j=\det(\mu_{r+s})_{0\le r,s<j},\quad H_0=1 .
$$
Pongo $h(x)=(-1)^x$, $D=D(A,h)$ el menor entero positivo que hace interpolable $Dh$ en $A$ por un polinomio de **coeficientes** enteros. Es el mínimo común denominador de los coeficientes del interpolante $P$ de grado $<n$, por división mónica por $F$. Para $A=\varnothing$ se toma $D=1$. Si $A$ es alternante, $w_x=\epsilon h(x)/F'(x)$ con un mismo signo $\epsilon$, pues $F'(x_i)$ tiene signo $(-1)^{n-i}$. Por Cauchy–Binet en los monomios, el Vandermonde al cuadrado cancela las distancias internas de las masas y queda
$$
 H_j=\sum_{\substack{Z\subseteq A\\ |Z|=j}}
       \prod_{x\in Z,\ y\in A\setminus Z}|x-y|^{-1}
      =H_{n-j}>0,\qquad H_n=1 .
      \tag{3}
$$
Escribo $\beta_j=H_{j-1}H_{j+1}/H_j^2=Q_j/Q_{j+1}$ para $1\le j<n$. Para un racional positivo, numerador y denominador son los reducidos. Para un entero positivo $B$, $\log B_{\mathcal P}=\sum_{\mathcal P}v_p(B)\log p$.

Sean $L_r,k_r$ las poblaciones de $I,A$ en el resto $r\bmod p$. Pongo $K_p=\lfloor M/p\rfloor$ y $g_p=\min_r(L_r-k_r)$. Una clase completa tiene los $L_r$ sitios del intervalo. Para $p^2>M$, las distancias entre nodos congruentes tienen valuación exactamente uno. Lagrange da
$$
 e_p=v_pD\le\max_r(k_r-1)_+\le K_p-g_p .
 \tag{4}
$$
Para $p$ impar, si alguna clase está completa y $k=\max k_r$, también está completa alguna de tamaño $k$ porque $L_r\in\{K_p,K_p+1\}$. Se tiene entonces $e_p=k-1$. En efecto, en los $k$ nodos $c+pt$, $0\le t<k\le p$, la diferencia de orden $k-1$ con paso $p$ del polinomio entero que da $Dh$ es múltiplo de $p^{k-1}$ por expansión en monomios. El valor de esa diferencia es $(-1)^c(-2)^{k-1}D$. Esto recupera directamente el caso necesario de B-357 (8)–(11).

Usaré las estimaciones elementales
$$
 \vartheta(x)=\sum_{p\le x}\log p\ll x,\qquad
 \sum_{p\le x}\frac{\log p}p=\log x+O(1),\qquad
 \sum_{x^u<p\le x^v}1/p=\log(v/u)+O_u(1/\log x)
 \tag{5}
$$
para $0<u<v\le1$ fijos. El producto de los primos de $(m,2m]$ divide $\binom{2m}m\le4^m$. La suma diádica prueba la primera y separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ las partes enteras del primer nivel cuestan $O(x)$ y los niveles superiores $O(x\sum_{d\ge2}\log d/(d(d-1)))$. Comparar con la integral de $\log t$ y sumar por partes contra $1/\log t$ da el resto.

Sea $f_M$ la mínima fracción de $I$ ocupada por una clase de cada primo de $\mathcal P$. **Solo si** $\liminf f_M=0$ puedo tomar, en una sucesión de tamaños, uniones óptimas de tamaño $o(M)$ con clase completa por primo. Insertando el sucesor del extremo izquierdo en cada salto par se obtienen conjuntos alternantes aún con esas clases, de tamaño como máximo doble. Es la primera ampliación de B-360 §8.5. Por (4)–(5) en esa sucesión $\log D_{\mathcal P}=(b-a)M\log M+O(M)$, también en todo superconjunto. En el sentido opuesto, si $f_M\ge\delta>0$ eventualmente, para **todo** $A$ se tiene $\sum_{\mathcal P}g_p\ge\delta M-|A|$ completando una clase minimizante por primo. Esto da el ahorro en (4) al sumar, como en B-357 §5. En esta vía se trabaja con el coste ordinario. La elección $\lambda=1/2$ del dictamen se recupera en §7.

## 3. Segunda lectura del anexo A de B-360

Verifico (R1), (R2) y (R3) para el conjunto alternante no vacío fijado arriba. La primera parte admite cualquier primo $p$. El funcional $L(g)=\sum w_x g(x)$ es, por Lagrange, $\epsilon$ veces el coeficiente de grado $n-1$ del resto de $Pg$ módulo $F$. Sobre $R=\mathbb Z_{(p)}$, $p^{e_p}P$ tiene coeficientes en $R$. Por la división mónica $p^{e_p}L(g)\in R$ para $g\in R[X]$. De aquí $v_pH_i\ge-i e_p$.

Si $e_p>0$, la reducción de $p^{e_p}P$ tiene algún término no nulo. Si su grado es $n-j$, entonces $p^{e_p}\mu_i$ se anula módulo $p$ antes de $i=j-1$, donde es unidad. Para esos índices basta multiplicar el polinomio reducido por $X^i$, sin necesidad de división en el cuerpo residual. Invirtiendo las columnas en el determinante de orden $j$ ya escalado queda una matriz triangular módulo $p$ con diagonal invertible. Así $v_pH_j=-j e_p$ y (3) con la cota en $n-j$ obliga a $j\le n/2$. Cuando $e_p=0$ basta la integridad. Quedan comprobadas la primera identidad de (R1) y, para el índice anterior, (R2),
$$
 \begin{split}
 e_p&=\max\big(\{0\}\cup\{-v_pH_i/i:1\le i\le\lfloor n/2\rfloor\}\big),\\
 \prod_{i=j}^{n-j}\beta_i&=Q_j^2,\qquad v_p Q_j\ge -(j-1)e_p+j e_p=e_p .
 \end{split}
 \tag{6}
$$
El producto telescópico usa $Q_{n+1-j}=1/Q_j$. Aunque $j$ dependa del primo, el producto de todos los numeradores de $\beta_i$ es múltiplo de $D^2$. Esto completa (R1). Si $n=1$, $D=H_1=1$ y el producto vacío vale uno.

Finalmente $\prod_{i=1}^{n-1}\beta_i=1/H_1^2$ y $H_1\ge M^{-(n-1)}$. Para **cualquier** subconjunto $\mathcal Q$ de los primos impares de la franja con una clase completa, (4) y su caso de igualdad dan $e_p\ge M/p-2$. Por tanto
$$
 \sum_{i=1}^{n-1}\log\operatorname{den}\beta_i
 \ge 2\log D+2\log H_1
 \ge 2M\sum_{p\in\mathcal Q}\frac{\log p}p-4\vartheta(M^b)-2(n-1)\log M .
 \tag{7}
$$
Es (R3) con su coeficiente dos. La lectura del anexo es favorable en esos dominios. La primera igualdad de B-360 (50) para todos los índices del prefijo sí puede fallar en un empate. Para $M=11$, $p=5$ y $A=\{1,2,3,6,7,10\}$, el control independiente obtiene $H_1=4/189$, $Q_2=75/7$ y las alturas $(0,0,-2,-2,-2,0,0)$. El primer índice del anexo es dos aunque $e_5=1$.


## 4. La parte de cada cociente que sobrevive a todos los menores

### 4.1. Divisores y puntos de cambio de pendiente

Sea $\mathcal H=(\mu_{i+j})_{0\le i,j<n}$. Defino $d_0=1$ y $d_j$ como el mínimo común múltiplo de los denominadores de **todos** los menores de orden $j$ de $\mathcal H$. Para un primo fijo, diagonalizo esta matriz racional por operaciones invertibles de filas y columnas en $R=\mathbb Z_{(p)}$. Escribo $p^{-s_1},\ldots,p^{-s_n}$ para la diagonal, con $s_1\ge\cdots\ge s_n$. Basta elegir una entrada de valuación mínima en cada paso, quitar su unidad y limpiar su fila y columna. El mínimo de la valuación de los menores de cada orden se conserva por multilinealidad. La suma de los $s_i$ es cero por (3), de modo que sus sumas iniciales son no negativas. En particular
$$
     v_p d_j=h_j:=\sum_{i=1}^j s_i,\qquad
     C_j:=d_jH_j\in\mathbb Z_{>0},\qquad
     c_j:=v_p C_j\ge0.
     \tag{8}
$$
La letra minúscula $h_j$ denota una suma de exponentes locales, no la función $h$.

En $E=R[X]/(F)$ considero la matriz $J$ de la forma que toma el coeficiente de grado $n-1$ del resto del producto. Es unimodular por sus ceros antes de la antidiagonal y los unos en ella. La matriz racional $U$ de multiplicación por $P$ en la base de monomios satisface $U^2=1$ porque $P^2=1$ en los nodos. Así $\mathcal H=\epsilon JU$, $\mathcal H^{-1}=J^{-1}\mathcal H J^{-1}$ y
$$
 s_i=-s_{n+1-i},\qquad s_1=e_p,\qquad
 d_{n-j}=d_j,\qquad d_1=D .
 \tag{9}
$$
En efecto, para hacer integral $U$ basta y hace falta hacer integral $P$, por la primera columna y la división mónica. La simetría se lee invirtiendo la diagonal local. En concreto $d_i/d_{i-1}$ es entero para $i\le n/2$ y cada uno divide al anterior.

**Lema de los índices sin empate.** Si $s_j>s_{j+1}$, entonces $c_j=0$. En particular la envolvente convexa inferior de $(i,v_pH_i)$, $0\le i\le n$, es exactamente la línea de alturas $-h_i$. Recupera los divisores de (8) sin calcular ningún menor adicional.

Para demostrarlo, incluso si hay empate, fijo $1\le j\le n$, $s=s_j$ y considero
$$
 B(f,g)=L(fg),\qquad
 U_s=\{f\in E:B(f,E)\subseteq p^{1-s}R\},\qquad
 V_s=E/(U_s+pE)\simeq\mathbb F_p[X]/(R_s).
 \tag{10}
$$
El submódulo $U_s$ es un ideal porque $B(af,g)=B(f,ag)$. El polinomio $R_s$ se toma mónico. En las bases de la diagonalización la dimensión de $V_s$ es $r=\#\{i:s_i\ge s\}$. En la coordenada $i$ del primer argumento se exige divisibilidad por $p^{\max(0,1-s+s_i)}$ para pertenecer a $U_s$. Lo mismo vale en el segundo argumento, pues $B$ es simétrica.

La expresión
$$
   p^{h_j}\det(B(f_i,g_l))_{1\le i,l\le j}\pmod p
   \tag{11}
$$
es una forma multilineal no nula en las dos listas de $V_s$, alternada en cada lista. La integridad y la no anulación como forma siguen del mínimo de los menores. Un argumento en $pE$ da cero. En $U_s$ se expande por esa fila o columna y se usa $h_j+1-s-h_{j-1}=1$. Si hay salto tras $j$, $r=j$, y las dos listas $1,X,\ldots,X^{j-1}$ son bases de $V_s$. Por tanto (11) no se anula en ellas. La línea de alturas $-h_i$ es convexa, está debajo de los puntos y los toca en todos sus vértices, incluidos los extremos. Queda probado el lema.

Resulta una separación exacta primo a primo y también entera. Para $1\le j<n$, sea $\Delta_j=d_j^2/(d_{j-1}d_{j+1})$. Entonces
$$
 \begin{split}
 v_p Q_j &= s_j+c_{j-1}-c_j,\\
 \Delta_j &\in\mathbb Z_{>0},\qquad
      \gcd(C_j,\Delta_j)=1,\qquad
 \Delta_j=\frac{\operatorname{num}\beta_j}
                  {\gcd(\operatorname{num}\beta_j,C_{j-1}C_{j+1})},
 \qquad \prod_{j=1}^{n-1}\Delta_j=D^2 .
 \end{split}
 \tag{12}
$$
En efecto $v_p\Delta_j=s_j-s_{j+1}$ y $\beta_j=\Delta_j C_{j-1}C_{j+1}/C_j^2$. El lema da la coprimalidad, que permite recuperar exactamente $\Delta_j$ con el máximo común divisor indicado. El producto telescópico usa (9). Para el empate de §3 las pendientes con signo cambiado son $(1,1,0,0,-1,-1)$ y los $c_i$ son $(0,1,0,0,0,1,0)$. Uno de los dos factores de 5 en $75/7$ procede de $c_1$.

### 4.2. Un bloque entero por clase completa

Si $p^2>M$ y $p$ es impar, las diferencias entre nodos de clases distintas son unidades en $R$. El teorema chino descompone $E$ en los cocientes por los productos de factores de cada clase no vacía. La descomposición es ortogonal para $B$, al ser cero los productos en clases distintas. Así las listas de $s_i$ locales se reúnen y se ordenan. Para una clase completa de largo $k$, **toda su lista**, aun si otra clase la supera o empata, es
$$
                    k-1,\ k-3,\ \ldots,\ 1-k .
 \tag{13}
$$

En la clase $c+pt$ uso la base $(X-c)^i$, $0\le i<k$. El bloque tiene entradas $p^{i+l-k+1}b_{i+l}$, donde $b_u$ es el momento de orden $u$ en $t$ de los pesos $p^{k-1} w_{c+pt}$. En el cuerpo residual estos pesos son una unidad común por $\binom{k-1}t$. En efecto, en $\epsilon h/F'$ los factores ajenos a la clase son unidades constantes módulo $p$, y el producto interno con signo es $p^{k-1}(-1)^{k-1-t}t!(k-1-t)!$. Queda la misma unidad por la alternancia de $h$ en el índice $t$.

Reproduzco el cálculo binomial de B-360. Para $l=k-1<p$, los polinomios $P_i(t)=[Z^i]\, (1+Z)^t(1-Z)^{l-t}$ tienen coeficiente principal $2^i/i!$ al escribir el generador como $(1-Z)^l(1+2Z/(1-Z))^t$. La suma de los productos de dos generadores en $Z,W$ con pesos $\binom lt$ es $2^l(1+ZW)^l$. Así el determinante de los momentos de orden $j$ en monomios, $1\le j\le k$, vale para esos pesos $\prod_{i<j}2^l\binom li(i!/2^i)^2$, unidad. En el bloque original, el mínimo de la valuación de los menores de orden $j$ es $-j(k-j)$ porque los $j$ primeros índices minimizan las dos sumas de exponentes y el menor correspondiente alcanza la cota. Las diferencias sucesivas prueban (13).

Por (4), (9) y (13), si alguna clase está completa y $k$ es el máximo de las poblaciones,
$$
  k+1-2j\le s_j\le k-1\quad (1\le j\le k),\qquad
  0\le s_j-s_{j+1}\le2 \quad(1\le j<n).
 \tag{14}
$$
La segunda desigualdad usa que ya se recorren ambos extremos por pasos de dos en una sublista. En particular en al menos $k-1$ índices **distintos**, el primo divide el numerador de $\beta_j$, por (12). El exponente mínimo que se recupera dividiendo por las cancelaciones vecinas nunca supera dos en esos primos.

Hay otro control global de (8). En el retículo $\mathcal L\subset\mathbb Z^A$ de evaluaciones enteras de polinomios en $\mathbb Z[X]$, multiplicar los valores por $h$ corresponde a $U$. Por la diagonal local, el índice de $\mathcal L$ en $\mathcal L+h\mathcal L$ tiene valuación $\sum_i(s_i)_+=h_{\lfloor n/2\rfloor}$. En el retículo $\mathcal L_+\oplus\mathcal L_-$ de evaluaciones separadas en pares e impares, $\mathcal L+h\mathcal L$ contiene el doble del retículo, usando $1\pm h$. El índice de $\mathcal L$ en el retículo separado es impar porque por Vandermonde vale $\prod_{x\ {\rm par},\,y\ {\rm impar}}|x-y|$. Luego $\mathcal L+h\mathcal L$ coincide con el retículo separado y ese producto es $d_{\lfloor n/2\rfloor}$. Esto muestra también que las potencias de dos no aparecen en los $d_j$.

### 4.3. Lectura desde el centro con determinantes enteros

Este mismo cálculo da una forma entera de (1) que permite comprobar la cancelación en el otro extremo de una sucesión de menores. Sean $m=\lfloor n/2\rfloor$, $X_0$ la parte de una paridad de tamaño $m$ e $Y_0$ la restante, con polinomios mónicos $F_X,F_Y$ de raíces respectivas. Las dos listas se intercalan. Pongo
$$
 \nu_x=\left|F_Y(x)/F'_X(x)\right| \quad(x\in X_0),\qquad
 R_j^*=\det\left(\sum_{x\in X_0}x^{u+v}\nu_x\right)_{0\le u,v<j},\qquad R_0^*=1.
$$
Para $0\le j\le m$ se cumple
$$
 H_m=\frac{2^m}{d_m},\qquad
 R_j^*=2^j\frac{H_{m-j}}{H_m}
       =\frac{d_m}{d_{m-j}}\frac{C_{m-j}}{2^{m-j}}\in\mathbb Z_{>0},\qquad
 R_j^*\le M^{j(j+n-2m)}.
 \tag{14a}
$$
En particular $2^i\mid C_i$ para $i\le m$, $R_m^*=d_m$ y $Q_{m-j+1}=R_j^*/(2R_{j-1}^*)$ para $1\le j\le m$.

En efecto, en los momentos de grado $\le2m-2<n-1$ se puede restar de $h$ su valor en $Y_0$ por Lagrange. Queda el doble de las masas $w_x$ restringidas a $X_0$. Para el determinante de orden $m$ esto da la primera fórmula por Vandermonde y la identificación de $d_m$ de §4.2. Para el de orden $m-j$ se divide cada sumando de Cauchy–Binet por la contribución completa de orden $m$. Si se han omitido $j$ sitios $Z\subseteq X_0$, después de multiplicar por $2^j$ queda el Vandermonde al cuadrado de $Z$ por $\prod_{x\in Z}1/(w_x F'_X(x)^2)=\prod_{x\in Z}\nu_x$. Esto prueba la fórmula de $R_j^*$. Por la intercalación el cociente sin valor absoluto tiene signo fijo. Cada momento de las $\nu_x$ es por tanto, salvo signo, el coeficiente de grado $m-1$ del resto de $X^uF_Y(X)$ módulo $F_X$, entero. La divisibilidad de $C_i$ usa que $d_m/d_i$ es entero impar.

Si $n=2m$, la masa total es $|\sum_{x\in X_0}x-\sum_{y\in Y_0}y|\le M$, por el mismo resto y la intercalación. Si $n=2m+1$, escribo $y_1<x_1<\cdots<x_m<y_{m+1}$. Para $m\ge1$ el signo del cociente es negativo. Los dos primeros pasos de la división dan masa
$$
  \frac12\left(\sum y_i^2-\sum x_i^2-\left(\sum y_i-\sum x_i\right)^2\right)\le M^2,
$$
ya que $y_1^2+\sum_{i=1}^m (y_{i+1}^2-x_i^2)\le M^2$. Multiplicando la potencia $j$ de la masa por $M^{j(j-1)}$ para el Vandermonde al cuadrado sale la cota. Para $m=0$ solo hay un determinante vacío.

Hay una identificación entera de todos los divisores de §4.1. Si $I_j$ es el máximo común divisor de los menores de orden $j$ de la matriz de $R_m^*$, $I_0=1$, entonces
$$
 I_j=d_m/d_{m-j},\qquad R_j^*/I_j=C_{m-j}/2^{m-j}.
 \tag{14b}
$$
La matriz es, salvo signo, la de multiplicación por $F_Y$ módulo $F_X$ premultiplicada por la matriz unimodular de extracción del último coeficiente del producto, como en (9). Su conúcleo es $\mathbb Z[X]/(F_X,F_Y)$. Este grupo se identifica con $(\mathcal L_+\oplus\mathcal L_-)/\mathcal L$ mediante la diferencia de los dos polinomios de evaluación. En efecto, cambiar un representante añade un múltiplo de $F_X$ o $F_Y$. El mapa es sobreyectivo y si la diferencia es $u F_X+v F_Y$ se corrigen los representantes restando $u F_X$ al primero y sumando $v F_Y$ al segundo para obtener uno común. En la diagonalización de (9) los exponentes locales de ese grupo son precisamente los $s_i$ positivos, pues corresponde a sumar la imagen por $U$ al retículo de partida y tomar el cociente por este. Completando con ceros hasta $m$ y ordenando de menor a mayor quedan $s_m,\ldots,s_1$. La lista está determinada por el grupo al contar, para cada $u\ge1$, la dimensión de $p^{u-1}$ veces el grupo módulo $p^u$ veces el grupo. El mínimo de las valuaciones de los menores de orden $j$ es $s_m+\cdots+s_{m-j+1}$. Esto demuestra (14b). En particular $D$ es el exponente del grupo y $d_T$ es el producto de los $T$ factores mayores si $T\le m$.

En particular el cociente central $Q_m$ a lo sumo tiene numerador $M^2$. Si se pudiera prolongar hasta allí la cota inferior de (2), habría una contradicción. La lista (13) explica el fallo de ese intento. Un solo bloque puede dejar de aportar exponentes positivos ya en la mitad de **su propio** tamaño.

## 5. Qué se lee ya en el prefijo y qué primos se apartan

Vuelvo a $\mathcal P$ y $n=o(M)$. Llamo $\mathcal Q$ a **cualquier** subconjunto de $\mathcal P$ con una clase completa en $A$ por primo. Pongo $l_p=\#\{r:k_r>M/(4p)\}$, referido a $A$. Si $\mathcal E$ contiene exactamente los primos de la franja con $l_p>M^{19/100}$, se tiene
$$
              \sum_{p\in\mathcal E}K_p\log p
               \ll n M^{-1/100}\log M=o(M).
 \tag{15}
$$
Doy la prueba elemental. En un bloque $P_0<p\le2P_0$, $M^a/2\le P_0\le M^b$, las frecuencias $h/p$ con $0<h<p$ se separan por $1/(4P_0^2)$ en el círculo. Sean $\rho=n/M$ y $Z(t)=\sum_{x\in I}(1_A(x)-\rho)e^{2\pi i x t}$. En cada arco centrado en una de las frecuencias de longitud $1/(4P_0^2)$, el valor de $|Z|^2$ en el centro se acota por la media más la integral del valor absoluto de la derivada. Parseval y Cauchy dan $\int|Z|^2\le n$ y $\int |Z'||Z|\le 2\pi M n$. Como $Z(0)=0$, resulta
$$
 \sum_{P_0<p\le2P_0}p\sum_r(k_r-\rho L_r)^2\ll P_0^2 n .
$$
En un resto contado en $l_p$ la discrepancia es $\gg M/P_0$ eventualmente. Luego $\sum l_p\ll n P_0^3/M^2$. Multiplicando por $(M/P_0)M^{-19/100}\log M$ y sumando geométricamente sale (15), pues $2b-1=9/50$.

La observación final del dictamen de B-360 es correcta también con el corte exacto $T$. Si $e_p>0$ en $\mathcal Q$, tomando $s=e_p$ en (10) se tiene $r=\#\{i:s_i=e_p\}\le\#\{r':k_{r'}=k\}\le l_p$ eventualmente. En efecto, en cada bloque de tamaño $k_{r'}$, $(X-c)^i$ emparejado con cualquier polinomio local tiene valuación al menos $i-k_{r'}+1$. Por tanto solo el término constante de un bloque de tamaño $k$ puede contribuir a la dimensión en (10). La última posición de la pendiente inicial es un vértice, así que hay un índice de (6) antes de $T+1$ salvo si $l_p>T$. Para estos últimos la versión recortada de B-360 (22) da coste $O(n)$, como se comprueba a continuación.

En dicha estimación se toma $\lambda=1/2$, $\rho\le1/16$, $0<20\eta<\min(2a-1,1-b)$ y $D_0=P_0^2/M$. La primera cota de (22) es $\sum\min(l_p,D_0 M^\eta)\ll\rho P_0D_0/\log M$. Se usa su prueba de §§6.1–6.3, con el soporte de hasta $D_0 M^\eta$ restos **seleccionados en cada primo**. En particular la cota para pocos inversos de B-339 §6.2 interviene en la parte excepcional de la suma de Fourier, no se usa una conclusión de densidad con muchas copias para una sola. En $l_p>T$ se gana el divisor $\min(T,D_0M^\eta)$ en la cuenta. Multiplicando por $(M/P_0)\log M$ se paga en el bloque a lo sumo un múltiplo de $n((P_0/M^b)^2+M^{-\eta})$. La suma es $O(n)$. Para (2) solo precisaré (15).

Así se puede truncar la envolvente de §4 al leer el primer exponente, con ese coste de excepciones. En cambio la igualdad de **cada** valuación con $s_j$ en unos índices fijados de antemano exigiría tratar $c_{j-1}-c_j$. Ni el máximo de (6) ni la parte estable (14) lo acotan.


## 6. Una misma ampliación controla todas las cancelaciones del prefijo

Demuestro (2) para cualquier sucesión alternante de tamaño $n=o(M)$ y todos los $p\in\mathcal Q\setminus\mathcal E$ de (15). Si $\mathcal Q$ no es vacío, $n\ge M^{1-b}-1>2T$ eventualmente. Cuando sea vacío la estimación local es vacua. Las constantes y los errores no requieren una tasa de decrecimiento de $n/M$.

### 6.1. Elección de las posiciones y reducción local

Tomo
$$
      N=\lceil M^{49/50}\rceil,\qquad L_0=\lceil M^{3/8}\rceil .
$$
En algún tramo de $N$ enteros consecutivos de $I$ hay $o(N)$ sitios de $A$, por partición en tramos y descarte del resto. Relleno el tramo y, si un nuevo salto exterior es par, inserto un nodo junto al extremo del salto. Esto añade a lo sumo dos nodos más. Sea $B_0$ el conjunto resultante, alternante, y $\Omega$ el conjunto de comienzos $y$ de pares $y,y+1$ del tramo libres de $A$. Hay $N-o(N)$ de ellos. Elijo $L_0$ comienzos independientes y uniformes en $\Omega$. La probabilidad de dos pares solapados es $O(L_0^2/N)=o(1)$. Si son disjuntos, retirarlos de $B_0$ da $A'\supseteq A$ alternante, porque cada grupo de nodos consecutivos retirados entre dos supervivientes tiene tamaño par.

Para cada $p$ considerado y **solo para analizar la misma elección**, llamo elevados a los restos de población en $B_0$ mayor que $K_p-2T$. Hay a lo sumo $l_p$ de ellos, ya que el aumento de cada población es $\le N/p+3=o(M/p)$ uniformemente y $T=o(M/p)$. Un comienzo se aparta si él o su sucesor pertenece a un resto elevado. La probabilidad de apartarlo es $O(l_p/p)=o(1)$ por $N\gg p$. Salvo probabilidad $o(1)$, en todos los primos se apartan a lo sumo $L_0/4$ comienzos. En efecto, por primo basta sumar sobre las sublistas de $\lceil L_0/4\rceil$ índices, con cota $2^{L_0}(C M^{19/100-a})^{L_0/4}$ para una constante $C$.

Fijo $p$, condiciono por los índices y valores apartados y supongo sus pares disjuntos. Los demás comienzos, en número $m\ge3L_0/4$, siguen siendo independientes uniformes en $\Omega_p$, donde se han excluido los restos indicados. Se tiene $|\Omega_p|\gg N$ y probabilidad $O(1/p)$ en cada resto. No se condiciona por la ausencia de otras intersecciones. Sea $B$ el resultado de retirar de $B_0$ **solo** los pares apartados. Contiene $A$ y conserva alguna clase completa en $p$.

Tomo $1\le j\le T$ y aplico (8)–(11) a $B$. En particular $s=s_j(B)\ge K_p+1-2j$. Por la valuación de las potencias de $X-c$ en cada bloque de $B$, el polinomio $R_s$ de (10) divide
$$
        \prod_{v\bmod p}(X-v)^{(k_v(B)-s)_+}.
$$
En efecto, la potencia indicada en el bloque empareja en $p^{1-s}R$, y se reduce en el cociente por $p$. Por tanto $R_s$ solo tiene raíces elevadas y
$$
                 j\le r=\dim V_s\le 2T l_p=O(M^{37/100})=o(L_0).
                 \tag{16}
$$
Para $y\in\Omega_p$ el polinomio $P_y=(X-y)(X-y-1)$ actúa como unidad en $V_s$.

Escribo $g=\prod_{\nu=1}^m P_{Y_\nu}$ con variables libres. Defino sobre $R$ el polinomio
$$
       \Phi(Y_1,\ldots,Y_m)=
          p^{h_j(B)}\det\big(L_B(g X^{i+l})\big)_{0\le i,l<j}.
          \tag{17}
$$
El funcional $L_B$ usa las masas de $B$. La integridad de cada coeficiente se obtiene expandiendo en la segunda lista de (11). El grado por variable es $\le2j$. Tras sustitución por comienzos de pares disjuntos, (17) es exactamente $p^{h_j(B)}H_j(A')$. El producto $g$ anula los sitios retirados y en los demás da el producto **positivo** de las distancias a esos sitios. Hay que controlar la valuación de (17), y para ello primero pruebo que su reducción es un polinomio no nulo.

### 6.2. El contenido exacto del polinomio de las retiradas

Demuestro un lema que también servirá fuera de la franja. Sean $1\le j\le |B|$, $m\ge0$, $j+2m\le p$ y
$$
     A_{j,m}=(L_B(X^{i+k}))_{0\le i<j,\ 0\le k<j+2m}.
$$
Sea $-u$ la menor valuación de sus menores de orden $j$. Entonces el mínimo de las valuaciones de los coeficientes del polinomio
$$
      \det\left(L_B\left(X^{i+l}\prod_{\nu=1}^m
                        (X-Y_\nu)(X-Y_\nu-1)\right)\right)_{0\le i,l<j}
      \tag{18}
$$
es **exactamente** $-u$. Además, si $j+2m\ge r$ para el $r$ de (10), se tiene $u=h_j(B)$. En la aplicación a (17) se cumplen ambas condiciones por (16), $3L_0/4\le m\le L_0$ y $3/8<a$.

Para la primera afirmación tomo las $j$ columnas de un menor de valuación mínima y premultiplico toda la matriz por la inversa de ese bloque. Queda una matriz sobre $R$ por Cramer, de rango $j$ módulo $p$ porque contiene la identidad. El determinante (18) se multiplica por un factor de valuación $u$. Basta que su reducción tras el cambio sea un polinomio no nulo.

Identifico las columnas de argumentos con polinomios de grado $<j+2m$ en $X$. El núcleo de la matriz reducida tiene dimensión $2m$. Imponer a sus elementos que se anulen en $Y_1,Y_1+1$ baja la dimensión en dos sobre el cuerpo de funciones de $Y_1$, si $m>0$. En efecto, dos polinomios independientes se pueden elegir de grados distintos $d<e<p$. Para ellos
$$
            f(Y)g(Y+1)-f(Y+1)g(Y)
$$
tiene en grado $d+e-1$ coeficiente $(e-d)$ por el producto de los coeficientes principales, no nulo. Repito con cada pareja usando en cada paso el cuerpo de funciones de las variables anteriores. Al final el núcleo no contiene ningún polinomio no nulo divisible por el producto de los $2m$ factores, que tienen raíces distintas en el cuerpo de funciones. Precisamente los $j$ polinomios $X^l$ por ese producto forman una base del espacio de múltiplos de grado $<j+2m$. La matriz sobre esta base es la de (18) tras el cambio de filas. Queda probada la igualdad de las valuaciones mínimas, incluido $m=0$.

Para la segunda afirmación siempre $u\le h_j(B)$ por reducción mónica de potencias y (8). En las bases de la diagonalización local, las coordenadas del primer argumento que sobreviven en $V_s$ son las $r$ primeras, con $s=s_j$. Las primeras $l=\#\{i:s_i>s\}$ sobreviven en $V_{s+1}$. La lista fija $1,X,\ldots,X^{j-1}$ tiene rango $j$ en el primer cociente y rango $l$ en el segundo, por (10) y $l<j\le r$. En su matriz de coordenadas módulo $p$ se pueden pues escoger $j$ columnas independientes entre las $r$ primeras incluyendo las $l$ iniciales. Tomando para segunda lista los vectores coordenados correspondientes de la otra base de la diagonalización, (11) es no nula. Los exponentes de las columnas escogidas suman $h_j(B)$. En esa segunda lista solo importan las imágenes en $V_s$, que admiten representantes de grado $<r$. Al expandir en monomios se alcanza la valuación mínima en $A_{j,m}$ si $j+2m\ge r$. Esto prueba la afirmación y en particular que (17) tiene algún coeficiente unidad.

Hay otro criterio útil si $p$ es impar y $j\le m_0=\lfloor |B|/2\rfloor$. Basta $j+2m\ge m_0$ para que $u=h_j(B)$. En efecto, si $s_j>0$, entonces $r\le m_0$. Si $s_j=0$, se tiene $h_j=h_{m_0}$. En este caso $1,X,\ldots,X^{j-1}$ generan $E/U_1$ sobre $R$. Lo generan módulo $p$ por (10), pues hay a lo sumo $j$ exponentes positivos. Repitiendo la aproximación en potencias de $p$ se obtiene generación exacta porque $p^{e_p}E\subseteq U_1$. En la matriz principal de orden $m_0$ se pueden pues restar a las últimas $m_0-j$ filas combinaciones enteras locales de las primeras $j$ para que queden entradas en $R$. Expandiendo por las primeras $j$ filas, algún menor suyo ha de alcanzar valuación $-h_{m_0}$ porque $H_{m_0}=2^{m_0}/d_{m_0}$ por (14a). Las columnas están entre las de $A_{j,m}$. Esto demuestra el criterio.

### 6.3. De pocas variables libres a una proporción de las sublistas

Fijo $d=36$ en este apartado. Dada la muestra de los $m$ comienzos y una sublista de índices, la llamo activa cuando, fijando todas las demás variables en la muestra, la reducción de (17) es un polinomio no nulo en esa sublista. En la primera pasada dejo variables sin sustituir solo cuando sea necesario. Al intentar sustituir la variable siguiente, hay a lo sumo $2j$ restos que anulan el polinomio entero en las variables que siguen libres. Basta mirar un coeficiente no nulo como polinomio de una variable. Si ocurre esa anulación, conservo la variable libre y paso a la siguiente. La probabilidad condicional de conservarla es $O(j/p)$. Por la independencia y la unión sobre listas de $d+1$ índices, salvo probabilidad
$$
                 O\big((C L_0 j/p)^{d+1}\big)
                 \tag{19}
$$
queda una sublista activa de a lo sumo $d$ variables. La puedo ampliar a $d$ variables porque una especialización no nula implica que su polinomio de partida es no nulo.

La probabilidad de que en algún primo haya diez comienzos del sorteo inicial en un mismo resto es $\ll M^b L_0^{10} M^{-9a}=o(1)$. Se eligen los diez índices y, fijado el primero, cada otro comienzo acierta su resto con probabilidad $O(1/p)$. Desde aquí, para deducir una **implicación por muestra**, supongo que ningún resto se repite más de nueve veces. Esta restricción no se impone en las leyes condicionales de los sorteos.

Si hay una sublista activa de tamaño $d$, entonces al menos la mitad de las sublistas de ese tamaño son activas, para $M$ grande. Para verlo, sea $g_0$ el producto $g$ de la muestra en $V_s$. Al cambiar $d$ factores, (11) se aplica con la segunda lista obtenida de $1,X,\ldots,X^{j-1}$ por multiplicación por
$$
                   g_0\prod_{i=1}^{d}P_{Z_i}^{-1}P_{W_i}.
$$
Los $Z_i$ representan los comienzos antiguos y los $W_i$ los nuevos. Multiplico esta expresión **determinantal** por los $d$ determinantes de multiplicación por $P_{Z_i}$ en $V_s$. Queda un polinomio de grado $\le2(r-j)$ por variable $Z_i$. En efecto, por multilinealidad alternada en la segunda lista basta multiplicar matrices de menores de orden $j$ de los operadores individuales, por Cauchy–Binet. Los menores de orden $j$ de la inversa, multiplicados por el determinante, son salvo signo los complementarios de orden $r-j$. Esta identidad se obtiene expandiendo con $j$ columnas reemplazadas por vectores coordenados, antes y después de multiplicar por la inversa. Cada entrada de la matriz de $P_{Z_i}$ tiene grado a lo sumo dos.

Algún coeficiente en las $W_i$ es un polinomio no nulo en las $Z_i$, por la existencia de una sublista activa y la invertibilidad en las posiciones antiguas. Elijo $d$ índices distintos al azar en orden. La probabilidad de anular ese coeficiente es a lo sumo
$$
                 \frac{18d(r-j)}{m-d+1}=o(1).
$$
Se sustituyen los antiguos valores sucesivamente, contando a lo sumo $2(r-j)$ raíces que anulen el polinomio en las variables restantes y a lo sumo nueve apariciones por raíz. Así se obtiene la proporción anunciada. El grado $2(r-j)$ de los menores complementarios es importante aquí.

### 6.4. Valuaciones altas

Condiciono ahora solo por las variables exteriores a una sublista fija de $d$ índices, además de los datos apartados en §6.1. La actividad ya está determinada. Si es activa, se parte de un polinomio con un coeficiente unidad. Al sustituir una variable el mínimo de las valuaciones de los coeficientes sube en a lo sumo $2j$, salvo probabilidad $\le 2j/|\Omega_p|$. En efecto, tras quitar la potencia común antes de sustituir, se toma un coeficiente en las variables restantes que sea primitivo como polinomio de la variable actual. Un polinomio primitivo local de grado $\le2j$ no puede tener valores divisibles por $p^{2j+1}$ en $2j+1$ puntos distintos de $I$. En la interpolación de Lagrange cada producto de $2j$ diferencias tiene valuación a lo sumo $2j$ por $p^2>M$. Todos los coeficientes serían divisibles por $p$. La cota cubre también la sustitución que da el polinomio cero.

Repitiendo, la probabilidad conjunta de actividad de la sublista y $v_p\Phi>2jd$ es $O(dj/N)$, con $v_p(0)=+\infty$. Promedio sobre una sublista independiente. Cuando falla la cota de valuación y hay al menos la mitad de sublistas activas, el suceso conjunto se observa con probabilidad al menos $1/2$ en ese promedio. Sumando (19), salvo las excepciones de muestra ya contadas, basta por primo e índice la cota
$$
                  O\big(dj/N+(C L_0 j/p)^{d+1}\big).
                  \tag{20}
$$
Esta cuenta evita multiplicar el primer sumando por $L_0$. Es uniforme al descondicionar los datos apartados y solo se usa cuando dichos pares son disjuntos.

La suma sobre $\mathcal Q\setminus\mathcal E$ y $j\le T$ tiende a cero. Las dos potencias de $M$ que bastan son
$$
 b+2(9/50)-49/50=-3/100,\qquad
 b+9/50+37(3/8+9/50-a)=-167/600 .
$$
Con probabilidad $1-o(1)$ hay una misma elección sin solapamientos ni excepciones y, para cada primo considerado, un único $B$ de §6.1 independiente del índice tal que
$$
      0\le v_pH_j(A')+h_j(B)\le72j\quad(0\le j\le T).
      \tag{21}
$$
Restar índices contiguos y aplicar (14) en $B$ da (2), pues $K_p-2j\le s_j(B)\le K_p$. En particular el control no presupone que todo menor normalizado sea unidad, y no separa las dos clases más grandes.

## 7. El ahorro que bastaría

De (1) se deduce $G_T(A)\mid\operatorname{den}H_1(A)\mid D(A,h)$ por (6). Si se quiere evitar el coste de todos los menores para el caso sin modificar, también se puede recortar $v_p Q_j$ en $s_j$ usando (12). El máximo de esos exponentes recortados y cero en el prefijo da $e_p$ cuando la pendiente inicial termina allí. Lo que cambia en (1) es que se toma el **mínimo** y se usan directamente los cocientes ordinarios.

En la ampliación de §6, para $\mathcal Q$ como en §5, (2), (5) y (15) dan
$$
 \log G_T(A')_{\mathcal Q}
    = M\sum_{p\in\mathcal Q}\frac{\log p}p
      +O\big(T M^b+n M^{-1/100}\log M\big).
 \tag{22}
$$
Los primos de $\mathcal E$ solo se cobran por arriba con (4), gracias al primer cociente. Además $G_T^j$ divide $\operatorname{den}H_j$ para $1\le j\le T$ por telescopado en cada primo del máximo común divisor. Para $m=\lfloor M/2\rfloor$, en esa misma ampliación el logaritmo en $\mathcal Q$ de $G_T/\gcd(G_T,m!)$ es $\frac12 M\sum_{\mathcal Q}(\log p)/p$ con el mismo error, porque $v_p(m!)=\lfloor m/p\rfloor$. Este es el tamaño de B-360 (7) para $\lambda=1/2$ en una hipotética unión escasa de toda la franja. Aquí no se afirma igualdad exacta con el multiplicador en la base de binomiales.

Resultan equivalentes
$$
 \begin{split}
 &\liminf_{M\to\infty} f_M>0,\\
 &\exists\alpha,\gamma>0\quad
 \log G_T(A)_{\mathcal P}\le (b-a-\gamma) M\log M
 \quad\text{para todo }M\text{ grande y todo }A\text{ alternante con }
                      2T\le |A|\le\alpha M.
 \end{split}
 \tag{23}
$$
La primera implica la segunda por (4)–(5) y el argumento de completar de §2, tomando $\alpha$ menor que la mitad de la densidad eventual. Si falla la primera, las uniones óptimas de §2 admiten el completado alternante y luego la misma ampliación de §6. La franja tiene primos para $M$ grande por (5) y una clase ya contiene más de $2T$ sitios. Se conserva el tamaño $o(M)$. (22) para $\mathcal Q=\mathcal P$ contradice la segunda.

**Traslado al #688.** Sea $N_0$ el tamaño del problema original. Una clase por primo $N_0^c<p\le N_0$ da multiplicidades $D(x)$ y exceso $W=\sum_x(D(x)-1)_+$. Supóngase probada (23) con densidad auxiliar eventualmente al menos $\delta>0$. Como $a>1/(e-1)$, elijo $1/e<u<v<a/(1+a)$, que es posible ya por la suma de la serie de $e$ hasta $1/5!$. Para $0<c\le1/e$ fijo recorro los primos en orden decreciente. Cada clase de un primo $N_0^u<p\le N_0^v$ es $x_0+(i-1)p$, $1\le i\le M=N_0/p+O(1)$. Uniformemente $M^a>p$ eventualmente por $a(1-v)>v$. Para cada primo auxiliar $M^a<q\le M^b\le N_0$, su clase ya elegida de resto $a_q$ actúa sobre los índices en el resto $1+(a_q-x_0)p^{-1}\pmod q$. Se cobran al menos $\delta M$ **sitios distintos** antes acertados en esta fila.

Cada acierto salvo el primero en un sitio se cuenta una vez al considerar todas las filas. Por (5), $W/N_0\ge\delta\log(v/u)-o(1)$. Los huecos divididos por $N_0$ valen $1+W/N_0+\log c+o(1)$, pues la capacidad tiene error de redondeos $O(\pi(N_0))$. Para cada $c>\exp(-1-\delta\log(v/u))$ hasta $1/e$ habría huecos en toda elección eventualmente. Aumentar el corte solo retira primos. Tomando el límite superior de los supremos finitos y después el ínfimo sobre esos $c$ se obtendría
$$
               \limsup\varepsilon_{N_0}\le\exp(-1-\delta\log(v/u))<1/e .
               \tag{24}
$$
Es la implicación de B-357 (19). Sigue siendo condicional.


### 7.1. El máximo común divisor puede incluir muchas variaciones de los nodos

Se puede pedir en (23) el máximo común divisor también sobre varias configuraciones que comparten todos sus nodos salvo pares en un tramo corto. Preciso dos regímenes con pruebas comunes,
$$
 (\nu,\kappa)=(4/5,21/50)\qquad\text{o}\qquad (49/50,3/5).
$$
Uso $N=\lceil M^\nu\rceil$ en §6.1. Después de rellenar el tramo, fijo **cualquier** familia $\Sigma$ de hasta $M^\kappa$ configuraciones de pares para retirar. En cada configuración los pares son consecutivos, disjuntos, del tramo y libres de $A$. La unión de las posiciones de todas las retiradas tiene tamaño $o(N)$. Incluyo la configuración vacía. Entonces en todas ellas puedo hacer una **misma** retirada adicional de $L_0$ pares y obtener conjuntos $A'_\sigma$ alternantes que contienen $A$, con
$$
 \log\left(\gcd_{\sigma\in\Sigma}G_T(A'_\sigma)\right)_{\mathcal Q}
    =M\sum_{p\in\mathcal Q}\frac{\log p}p+
       O\big(T M^b+n M^{-1/100}\log M+M^{49/50}\log M\big).
 \tag{24a}
$$
También se cumple (2) a la vez en esas configuraciones excepto en primos de coste total $\ll n M^{-1/100}\log M+M^{49/50}\log M=o(M)$. Se admite por ejemplo toda subcolección de $\lfloor\kappa\log_2 M\rfloor$ pares fijados. En el segundo régimen cabe también la lista de retiradas de un único par en cada comienzo libre de un subtramo de $\lfloor M^{3/5}\rfloor$ sitios. Este subtramo se puede elegir con $o(M^{3/5})$ sitios de $A$ por partición. En cada primo de $\mathcal P$ estos comienzos cubren entonces todos salvo $o(p)$ restos, pues cada resto aparece $(1+o(1))M^{3/5}/p$ veces antes de imponer la libertad.

Para la prueba, excluyo de $\Omega$ también los comienzos de pares que se solapen con alguna retirada fijada. Quedan $N-o(N)$ opciones. En cada configuración tomo como $B_0$ el relleno con sus retiradas fijadas ya hechas. La definición de resto elevado, el condicionamiento de §6.1 y los polinomios auxiliares pueden depender de la configuración. Las posiciones aleatorias son comunes. Los solapamientos y la repetición de diez comienzos en algún resto se controlan una sola vez, pues $2(3/8)<\nu$. La excepción de más de $L_0/4$ comienzos apartados sigue siendo despreciable al multiplicar por $M^{b+\kappa}$. Para todo lo demás aplico (20) a cada configuración, sin condicionar por los sucesos globales favorables. En las muestras globalmente favorables el coste esperado de los primos fuera de $\mathcal E$ que fallen para algún índice y alguna configuración, contando cero en las demás muestras, es a lo sumo
$$
 \ll\sum_{p\in\mathcal P} K_p\log p\
       M^\kappa\left(T^2/N+T(C L_0T/M^a)^{37}\right)
   \ll M^{49/50}\log M .
$$
En ambos casos $\kappa+2(9/50)-\nu=-1/50$ y $\kappa+9/50+37(3/8+9/50-a)\le-161/600$. Hay una muestra favorable con ese coste y se procede como en (22). Esto prueba (24a). El término adicional es $o(M)$ aun eligiendo la peor configuración por primo.

Para $\mathcal Q=\mathcal P$ el primer régimen solo añade $o(n)$ nodos. En efecto, por (5) hay $\gg M^a/\log M$ primos en $(M^a,C M^a]$ con una constante $C$ grande, y cada uno tiene $l_p\ge1$. Sumando la cuenta de §5 para esos bloques se deduce $n\gg M^{2-2a}/\log M=M^{5/6}/\log M$. Se conserva pues la densidad asintótica relativa del conjunto alternante dado. En el segundo régimen solo se afirma $|A'_\sigma|=o(M)$. La comparación con B-360 (41) requiere cuidado. Allí se permiten adiciones y borrados individuales trasladados sobre el conjunto original y $\kappa<1-b$. Aquí se controlan los **menores** tras llenar un tramo, con pares libres elegidos dentro de él. Ninguna de las dos conclusiones incluye la otra.

### 7.2. Un intervalo de índices común a todos los primos

Se puede cobrar casi todo el término buscado con productos de $\beta$ hasta **un solo extremo común** de orden a lo sumo $\lceil M^b\rceil$. Explico la parte exacta que se recupera con (12), y después la versión con productos reducidos ordinarios. Sea $U=\lceil M^b\rceil$ y supongamos $2U\le n$. Para $p\in\mathcal P$ uso $h_U(p)$ de (8). Se cumple para todo conjunto alternante
$$
 \sum_{p\in\mathcal P}h_U(p)\log p\ll U n\log M .
 \tag{24b}
$$
En efecto, para cada resto de tamaño $k_r$, todas las pendientes con signo cambiado de su bloque son $\le k_r-1$ por la valuación de sus masas. Los bloques de población a lo sumo $2\rho(K_p+1)$ aportan como máximo $2\rho(K_p+1)U$ al seleccionar los $U$ términos. En los demás basta $\sum k_r^2\le4\sum_r(k_r-\rho L_r)^2$. El primer término se suma por (5) y el segundo por la desigualdad de §5, con coste $\ll nP_0\log M$ por bloque diádico. Como $M^b\le U$, resulta (24b).

Si $A$ contiene una clase completa por primo de $\mathcal Q$, sin modificación de nodos se tiene
$$
 \log\left(\gcd_{1\le i\le T}\prod_{l=i}^{U-1}\Delta_l\right)_{\mathcal Q}
    = M \sum_{p\in\mathcal Q}\frac{\log p}p+O(T M^b+n\log M).
 \tag{24c}
$$
El exponente de la izquierda es $s_T-s_U$. Se usa (14) en $s_T$, y $0\le s_U\le h_U/U$ por monotonía y simetría. Incluso se puede sustituir $T$ en (24c) por cualquier entero entre uno y $o(M^{1-b})$ con el error correspondiente. La condición de tamaño $2U\le n$ es automática para $\mathcal Q=\mathcal P$ por §7.1 en el caso $n=o(M)$.

Paso a los cocientes ordinarios en la ampliación de §6. Escribo $n'=|A'|$, que supera $2U$ eventualmente por el tramo rellenado, y $\mathcal Q'=\mathcal Q\setminus\mathcal E$. Para $i\le T<t\le U$ pongo
$$
 B_{i,t}=\prod_{l=i}^{t-1}\beta_l=\frac{H_{i-1}H_t}{H_i H_{t-1}},\qquad
 Z_i=\prod_{t=T+1}^{U} B_{i,t}=Q_i^{U-T}H_U/H_T .
$$
Todas estas cantidades se calculan en $A'$. Si $u_p=\min_{i\le T} v_pQ_i$, en $\mathcal Q'$ se tiene $u_p\ge K_p-74T>0$. Por tanto
$$
 \begin{split}
 v_p\left(\gcd_{i\le T}\operatorname{num} Z_i\right)
 &\ge\big((U-T)u_p-h_U(p)\big)_+,\\
 v_p\operatorname{den} Z_i &\le h_U(p).
 \end{split}
$$
Se usa que $v_pH_T\le0$, de modo que incluso las cancelaciones en $H_U$ ayudan en la primera línea. Así se cobra el término principal hasta un error $o(M\log M)$ tras dividir por $U-T$, **aun si se recorta el exponente cobrado en $(U-T)K_p$**. Por (24b), en los mismos primos el coste normalizado de los denominadores es $O(n'\log M)=o(M\log M)$.

Hay también algún $t$ común tal que
$$
 \log\left(\gcd_{i\le T}\operatorname{num} B_{i,t}\right)_{\mathcal Q'}
       \ge M\sum_{p\in\mathcal Q}\frac{\log p}p-o(M\log M).
 \tag{24d}
$$
En efecto, para cada primo la suma sobre $t$ de los exponentes del máximo común divisor es $\sum_t(u_p-v_pQ_t)_+\ge ((U-T)u_p+v_pH_U-v_pH_T)_+$. Se suma sobre los primos y se toma la media. En (24d) la cota es agregada y pueden aparecer exponentes excesivos en el extremo $t$. El recorte anterior se garantiza para los $Z_i$.

El contraste con la altura real es explícito. Para los polinomios mónicos ortogonales respecto de las masas $w_x$, el mínimo de la norma cuadrática entre mónicos de grado $l$ es $H_{l+1}/H_l$, por eliminación de los grados inferiores en la matriz de Gram. Multiplicar el minimizante de grado $l-1$ por la variable da $\beta_l\le M^2$. Así $\log B_{i,t}\le2U\log M$. Si existiera una unión escasa de toda la franja, el mismo $t$ de (24d) exigiría
$$
       \log\operatorname{den} B_{i,t}\ge(b-a-o(1))M\log M
                \qquad(1\le i\le T)
$$
en **cada** inicio, para cocientes de solo cuatro menores. Este ataque elimina la separación de B-360 (50) y el requisito de escoger el extremo por primo para esa conclusión agregada. No acota superiormente las alturas racionales. Tampoco determina que el extremo pertenezca a una escala diádica prefijada.

Hay un segundo régimen en el que incluso el extremo se puede **prescribir**. Sea $A'$ la ampliación de §6, o cualquiera de las $A'_\sigma$ de §7.1, y sea $m_\sigma=\lfloor |A'_\sigma|/2\rfloor$. En el primer caso se usa una sola configuración. Por (14a), tanto el numerador como el denominador de $Q_{m_\sigma-j}$ son $\le 2 M^{(j+1)(j+2)}$ para $0\le j\le T$. Por tanto para cada $p\in\mathcal P$,
$$
             \sup_{\sigma,\,0\le j\le T}|v_p Q_{m_\sigma-j}(A'_\sigma)|
                    \ll T^2 .
$$
No se suma el error sobre las configuraciones ni sobre los índices. En los primos de $\mathcal Q$ favorables en (2), para **todos** los $i\le T$, $j\le T$ y $\sigma$,
$$
    v_p B_{i,m_\sigma-j}(A'_\sigma)=K_p+O(T^2)>0 .
    \tag{24e}
$$
La última desigualdad usa $2(9/50)<1-b$. Así, en los primos favorables, el logaritmo del máximo común divisor de los numeradores de todos esos productos de intervalos es $M\sum_{\mathcal Q}(\log p)/p+o(M)$ ya que $T^2 M^b=O(M^{95/100})$. Sus denominadores son coprimos a todos esos primos. Aquí los intervalos pueden ser considerablemente más largos que en (24d). En una hipotética unión escasa de toda la franja, la positividad de (24e) y la cota real $2|A'_\sigma|\log M=o(M\log M)$ exigen denominadores de logaritmo $\ge(b-a-o(1))M\log M$ exclusivamente en los demás primos, para todos los intervalos indicados.

### 7.3. Se puede evitar una lista de primos grandes en todos los primeros cocientes

Otra forma de atacar los denominadores es intentar encontrar sus factores forzosos fuera de la franja. El lema de §6.2 deja excluir **cualquier lista prefijada** $\mathcal R$ de hasta $M^{61/100}$ primos mayores que $M$. Para cada lista hay una ampliación alternante $A'\supseteq A$ de tamaño $O(n+M^{49/50})$ que sigue cumpliendo (2) en $\mathcal Q\setminus\mathcal E$ y además
$$
     v_q H_i(A')=v_q Q_i(A')=0
             \qquad(q\in\mathcal R,\ 1\le i\le T).
     \tag{24f}
$$
La lista puede depender de $A$. La ampliación puede depender de la lista. La conclusión vale también para $B_{i,m}$ en el caso $m=|A'|/2$ entero, pues $Q_m$ es entonces la mitad de una suma alternada no nula de módulo $\le M$ por (14a).

Demuestro una versión que también trata primos menores. Tomo **cualquier** entero $N=o(M)$ con $N\ge M^{49/50}+4n$. Dada una lista de primos $q\ge N$ y longitudes $1\le J_q\le T$ con $\sum_q J_q(J_q+1)=o(N)$, puedo exigir a la vez que
$$
          v_q Q_i(A')\ge0 \qquad(1\le i\le J_q),
          \qquad\text{con igualdad si }q>M,
          \qquad |A'|\le n+N+2 .
          \tag{24g}
$$
La lista será $\mathcal R$ en la prueba. Para (24f) basta tomar $N=\lceil M^{49/50}\rceil+4n$ y todos los $J_q=T$, pues $61/100+2(9/50)=97/100$. Para un intervalo completo tomo $N=\lceil M/(\log M)^{1/4}\rceil+4n$, todos los primos
$$
                      N\le q\le M(\log M)^{1/2}
$$
y $J_q=\lfloor(\log M)^{1/16}\rfloor$. La suma exigida es $O(M/(\log M)^{3/8})=o(N)$ por (5). En particular puedo eliminar de los denominadores de estos primeros cocientes **toda** una zona alrededor de $M$. Aún cabe añadir la lista de (24f) con longitudes $T$.

Relleno como en §6.1 con $o(N)$ sitios del conjunto de partida en el tramo. En él reservo una colección de $N/2-o(N)$ pares consecutivos disjuntos libres de $A$, agrupando de dos en dos desde un extremo y descartando los pares que toquen $A$. Sea $B_0$ el relleno con los ajustes exteriores ya hechos, $m_0=\lfloor |B_0|/2\rfloor$ y $m_1=\lceil m_0/2\rceil\le 5N/16+2$. Primero voy a retirar $m_1$ de los pares reservados.

Para todo $q\in\mathcal R$ y $1\le i\le J_q$ uso el polinomio (18) con $B=B_0$, $j=i$, $m=m_1$, multiplicado por $q^{h_i(B_0)}$, donde las valuaciones se toman en $q$. Se cumple $m_0\le i+2m_1<N\le q$. Por el último criterio de §6.2 el polinomio normalizado es entero local y no nulo módulo $q$. Para cada $q$ multiplico estos polinomios para $1\le i\le J_q$, con grado por variable a lo sumo $J_q(J_q+1)$. Fijo sucesivamente los comienzos de los $m_1$ pares manteniendo este producto no nulo como polinomio para cada $q$. En cada paso basta evitar como máximo $\sum_q J_q(J_q+1)=o(N)$ valores entre $\gg N$ posiciones distintas, por el argumento del coeficiente no nulo y la inyectividad módulo $q$ en el tramo. Tras las retiradas los menores de los órdenes indicados tienen las valuaciones $-h_i(B_0)$ en esos primos.

Ahora tomo para $\Omega$ los comienzos de los pares reservados restantes y elijo una lista ordenada de $L_0$ de ellos, uniforme entre las que tienen entradas distintas y mantienen las valuaciones indicadas. Esta ley existe. Los polinomios de las $L_0$ retiradas con la misma normalización $q^{h_i(B_0)}$ siguen siendo enteros locales. Esto se ve en (18) con $B=B_0$ y $m=m_1+L_0$, fijando los primeros $m_1$ valores y usando (11). El coeficiente de grado $2i$ en cada variable restante es el menor normalizado tras las primeras retiradas, una unidad. Se puede aplicar el mismo argumento sucesivo de antes porque $L_0+\sum_q J_q(J_q+1)=o(N)$.

Justifico por qué las conclusiones de §§6.1–6.4 siguen valiendo para esta ley, que ya no es independiente. Dadas todas las otras entradas en una lista de probabilidad positiva, una entrada es uniforme entre al menos
$$
          |\Omega|-L_0-\sum_q J_q(J_q+1)\gg N
$$
valores. En efecto, por primo el producto en esa sola variable no es el polinomio cero, puesto que se ha partido de una lista admisible. Una vez fijados los índices y valores apartados de §6.1 para $p\in\mathcal Q\setminus\mathcal E$, la misma cota para cada variable restante vale reemplazando $\Omega$ por $\Omega_p$. Este conjunto sigue teniendo tamaño $\gg N$ porque en cada resto el aumento inicial fue $\le N/p+3=o(M/p)$, de modo que sirven los $l_p$ iniciales.

Por promedio, las cotas condicionales $O(1/N)$ para cada valor y $O(1/p)$ para cada resto subsisten al conocer solo parte de las demás variables. Son suficientes para multiplicar cotas al revelar una lista de índices, tanto para el número de comienzos apartados y las repeticiones de restos como para (19) y la interpolación de §6.4. No se condiciona por el éxito en otros primos de la franja. El argumento de los menores complementarios de §6.3 es determinista una vez dada la muestra, y la sublista de comprobación se sigue eligiendo independientemente de ella. Los pares son disjuntos por construcción. Así la probabilidad de las conclusiones de §6 sigue siendo $1-o(1)$. Puesto que para la lista $v_qH_i(A')=-h_i(B_0)$, se obtiene $v_q Q_i(A')=s_i(B_0)\ge0$. Para $q>M$ todas las pendientes son cero. Esto demuestra (24g) y (24f).

Una consecuencia finita es que el máximo común divisor sobre esas ampliaciones admisibles de $\prod_{i\le T}\operatorname{den}Q_i$ **no tiene factor primo mayor que $M$**. Si hubiera uno se pondría en una lista de un elemento. Esto impide atribuir el eventual exceso de denominador común a tales primos. Sigue siendo posible que cada ampliación tenga denominadores grandes en primos distintos.

### 7.4. Un ahorro de orden menor para los factores grandes compartidos

Demuestro ahora una estimación sin lista previa. Pongo $N=\lceil M/\log M\rceil+4n$ y uso el relleno de §7.3. Hay un conjunto ampliado $B\supseteq A$ de tamaño $O(N)$ que satisface (2) en $\mathcal Q\setminus\mathcal E$ y además
$$
     \mathcal C_2(B)=o(M\log M),\qquad
     \mathcal C_r(B):=\sum_{q>M}\min_{0\le i<r}v_q\mu_i(B)\log q .
     \tag{24h}
$$
La suma es sobre primos. Todas las masas son enteras locales en ellos y los momentos son positivos. En particular la parte de los primos mayores que $M$ en el máximo común divisor de los **denominadores** de $Q_1(B),Q_2(B)$ tiene logaritmo $o(M\log M)$. En efecto, si $a_0=v_q\mu_0>0$ y $Q_2=\mu_0/(\mu_0\mu_2-\mu_1^2)$ tiene denominador divisible por $q$, se cumple $2v_q\mu_1\ge a_0$. La contribución al máximo común divisor es a lo sumo $2\min(v_q\mu_0,v_q\mu_1)\log q$.

La prueba necesita una cota para órdenes variables. Uniformemente en cualquier alternante $B_*$ de tamaño $n_*\le2N$, para $1\le j\le n_*$,
$$
  \log\operatorname{num}H_j(B_*)\ll
     j\big((N+\sqrt{MN})\log M+M\log(eM/j)\big).
     \tag{24i}
$$
Por (3) basta acotar $\log d_j+n_*\log 2$. Para $p\le\sqrt M$ uso $h_j(p)\le j e_p$ y la cuenta de §8.6 por debajo de la raíz, que vale para todo conjunto con su propio tamaño. Para $\sqrt M<p\le j$ repito la prueba de (24b) con $U=j$ y bloques diádicos hasta $j$. El coste es $\ll j n_*\log M$. Para $p>\max(j,\sqrt M)$ basta $h_j(p)\le j M/p$ hasta $M$ y cero después, sumando por (5). Esto prueba (24i).

Tomo $B_0$ y los pares disjuntos como en §7.3, y retiro $L=\lceil\lfloor |B_0|/2\rfloor/2\rceil$ pares uniformes sin reposición, uno a uno. En cada paso hay $\gg N$ pares disponibles. Para un paso dado escribo $B_*$ para el conjunto actual, $B_y$ para el resultado de retirar la pareja $y,y+1$ y $\mu_i$ para los momentos actuales. Los nuevos son
$$
                P_i(y)=y(y+1)\mu_i-(2y+1)\mu_{i+1}+\mu_{i+2}.
$$
Fijados $q>M$ y $r\ge2$, sea $g=\min_{i<r+2}v_q\mu_i$. El mínimo de las valuaciones de $P_i(y)$ para $i<r$ es al menos $g$. Solo puede excederlo en dos de los comienzos disponibles, pues después de dividir por $q^g$ queda algún polinomio no nulo módulo $q$. Se usa que el paso de tres momentos a los coeficientes es invertible para $q$ impar y los comienzos son distintos módulo $q$.

Para $r\ge3$ tomo $j=\lfloor(r+3)/2\rfloor$, siempre con $j\le |B_*|$ en la iteración siguiente. Si en un comienzo ese mínimo nuevo es $f$, entonces
$$
                  (j-2)f\le v_q H_j(B_*).
$$
En la matriz de orden $j$ sustituyo las columnas de los monomios de grados $2,\ldots,j-1$ por las de $X^k(X-y)(X-y-1)$ para $0\le k\le j-3$. El cambio triangular tiene determinante uno. Todas las entradas de esas $j-2$ columnas nuevas son momentos $P_i(y)$ con $i\le2j-4<r$. De ahí, condicionalmente al historial,
$$
       \mathbb E_y\mathcal C_r(B_y)
           \le\mathcal C_{r+2}(B_*)+
             \frac{C\log\operatorname{num}H_j(B_*)}{N(j-2)}
             \qquad(r\ge3).
      \tag{24j}
$$

Para $r=2$ uso en su lugar el resultante de $D_*P_0,D_*P_1$, con $D_*=D(B_*,h)$. Estos polinomios cuadráticos tienen coeficientes enteros por §3 y el resultante no se anula. En efecto, una raíz común daría un cuadrático mónico $(X-y)(X-y-1)$ ortogonal a $1,X$ para las masas de $B_*$. Dicho cuadrático tiene coeficientes reales por la unicidad dada por $H_2>0$, luego $y$ sería real. La ortogonalidad a uno exige media cero en **cada** paridad por la reducción de §4.3, válida pues $|B_*|\ge4$. El cuadrático solo es negativo entre sus raíces, donde hay a lo sumo un entero. En una de las paridades todos los valores serían no negativos y alguno positivo, pues hay al menos dos nodos y los dos ceros no pueden tener la misma paridad. Es una contradicción.

El logaritmo del valor absoluto del resultante es $O(M\log M)$. Por Lagrange $D_*$ divide $(M-1)!$ porque el producto de las distancias desde cada sitio $x$ divide $(x-1)!(M-x)!$. Además $\mu_i\le |B_*| M^i$ para $0\le i\le3$. Basta el determinante de Sylvester de orden cuatro. Su adjunta expresa el resultante como combinación de los dos polinomios con coeficientes enteros polinómicos, de modo que toda potencia común de $q>M$ en $P_0(y),P_1(y)$ lo divide. Solo dos comienzos por primo pueden dar un incremento. Se obtiene (24j) para $r=2$ reemplazando el último sumando por $O(M\log M/N)$.

Para estimar $\mathbb E\mathcal C_2$ después de las $L$ retiradas aplico estas desigualdades hacia atrás con $r=2,4,\ldots,2L$. El término inicial $\mathcal C_{2L+2}(B_0)$ es cero por (14a), pues la primera fila del determinante central, que es unidad en cada $q>M$, tiene a lo sumo $2L+2$ entradas. Los órdenes $j$ de (24j) van de tres a $L+1$, y el tamaño de cualquier conjunto intermedio es al menos $|B_0|/2-2>L+1$ eventualmente. De (24i), $L\asymp N$ y la comparación de $\log(L!)$ con su integral resulta
$$
 \mathbb E\mathcal C_2
    \ll M\log M/N+(N+\sqrt{MN})\log M+M\log(eM/N)
    =o(M\log M).
$$
En el último paso se usa $M/\log M\le N=o(M)$. La estimación permite exigir (24h) con probabilidad $1-o(1)$ por Markov, tomando por umbral la media geométrica de una cota positiva de la esperanza y $M\log M$.

Condicionando por las primeras $L-L_0$ retiradas, quedan $\gg N$ pares posibles para las $L_0$ finales. Se aplica §6 como en §7.3 con lista vacía. El aumento en cada resto sigue acotado por $N/p+3$ y todas las cotas condicionales de una posición son uniformes. Por tanto se puede imponer a la vez (2), como se quería.

También puedo reservar un subtramo de $\lfloor M^{3/5}\rfloor$ sitios con $o(M^{3/5})$ ocupados de $A$ y excluirlo de la colección de pares inicial. El argumento de (24h) no cambia. Como en §7.1 se puede exigir simultáneamente (2) para cada retirada adicional de un par libre en ese subtramo, con la excepción adicional allí indicada de coste $O(M^{49/50}\log M)$. Para cualesquiera tres comienzos distintos en él, la parte de los primos $q>M$ en el máximo común divisor de los tres denominadores de $Q_1$ tras las retiradas tiene logaritmo exactamente $\mathcal C_3(B)\le\mathcal C_2(B)$. Esto se ve interpolando el cuadrático $P_0$ en esos tres sitios, cuyas diferencias son unidades. Cada potencia que exceda el contenido de los tres momentos solo puede aparecer en dos comienzos.

### 7.5. Denominadores vecinos en un prefijo creciente

La misma elección aleatoria de §7.4 permite una versión para más cocientes. Con $J_0=\lfloor(M/N)^{1/10}\rfloor\to\infty$ se puede exigir a la vez que
$$
     \sum_{j=1}^{J_0}\log
       \gcd(\operatorname{den}Q_j(B),\operatorname{den}Q_{j+1}(B))_{>M}
              =o(M\log M).
     \tag{24k}
$$
El subíndice indica la parte de los primos mayores que $M$. De hecho obtendré la misma conclusión reemplazando ambos denominadores por los numeradores de $H_j,H_{j+1}$, respectivamente. La afirmación para los cocientes se deduce porque en esos primos $v_qH_{j-1},v_qH_j\ge0$.

Sea $w_{j,m}(B_*;q)$ el mínimo de las valuaciones de los menores máximos de la matriz rectangular $A_{j,m}$ de §6.2 y $W_{j,m}$ su suma sobre $q>M$ con pesos $\log q$. En las $L-1$ primeras retiradas tomo sucesivamente $m=L-1,\ldots,1$. En cada paso $j+2m+2\le M<q$ para $j\le J_0$. El contenido del polinomio (18) con $m+1$ parejas es $w_{j,m+1}$ en exponente. Al fijar la primera en $y$ se obtiene precisamente el polinomio para las $m$ restantes en $B_y$. Así $w_{j,m}(B_y;q)\ge w_{j,m+1}(B_*;q)$, con desigualdad estricta en a lo sumo $2j$ comienzos por primo, usando un coeficiente de valuación mínima en las demás variables.

Para $k=j+m+1$ se tiene la cota
$$
       \left\lfloor\frac{k-2}{j}\right\rfloor w_{j,m}(B_y;q)
                   \le v_q H_k(B_*).
$$
En la matriz de orden $k$ reemplazo las filas de grados $2+uj+i$ por las de $X^{uj+i}(X-y)(X-y-1)$, con $0\le i<j$ y $0\le u<\lfloor(k-2)/j\rfloor$. La transformación triangular deja el determinante fijo. Cada grupo de $j$ filas queda formado por columnas de la matriz rectangular de $B_y$, porque $uj+k-1\le 2k-j-3=j+2m-1$. En el desarrollo de Laplace por esos grupos se recoge al menos el exponente indicado. Es admisible $k\le L+J_0$ por los tamaños en §7.4.

Por consiguiente el error al acotar la media de $W_{j,m}$ tras la retirada por $W_{j,m+1}$ antes de ella es a lo sumo
$$
       \frac{Cj\log\operatorname{num}H_k(B_*)}
                {N\lfloor(k-2)/j\rfloor}.
$$
Se parte de $W_{j,L}(B_0)=0$ por las columnas hasta el centro, como en §7.3. Usando $k/\lfloor(k-2)/j\rfloor\le 4j$ y sumando (24i), justo antes de la última retirada se tiene
$$
    \mathbb E W_{j,1}\ll j^2 R_0,\qquad
    R_0=(N+\sqrt{MN})\log M+M\log(eM/N).
$$

Para esa última retirada necesito que los dos polinomios (18) de órdenes $j,j+1$ con una pareja no tengan raíz común. Doy la prueba. Sean $p_i$ los polinomios mónicos ortogonales para las masas de $B_*$. La anulación en $y$ del polinomio de orden $j$ equivale a que algún polinomio no nulo de grado $<j$, multiplicado por $(X-y)(X-y-1)$, sea ortogonal a los grados $<j$. Esto equivale a
$$
      V_j(y)=p_j(y)p_{j+1}(y+1)-p_{j+1}(y)p_j(y+1)=0
$$
porque en el espacio de grado $\le j+1$ los dos polinomios ortogonales indicados generan el complemento y las dos evaluaciones comprueban la divisibilidad. La prueba vale sobre $\mathbb C$ extendiendo la forma bilineal. La recurrencia
$$
      p_{i+1}=(X-a_i)p_i-\beta_i p_{i-1}
$$
para $i\ge1$ se obtiene proyectando $X p_i$ en la base ortogonal. Las componentes de índice $\le i-2$ son cero por simetría y la de $i-1$ es el cociente de las normas cuadráticas mínimas de §7.2. Como $\beta_i>0$ y $p_0=1$, dos consecutivos no tienen raíz común. Además
$$
          V_{j+1}(y)=p_{j+1}(y)p_{j+1}(y+1)+\beta_{j+1}V_j(y).
$$
Una raíz común de $V_j,V_{j+1}$ obligaría a que $y,y+1$ fueran raíces de $p_{j+1}$. Sus raíces son reales. En efecto, el producto de los factores lineales de sus raíces reales de multiplicidad impar tiene grado $j+1$, pues si tuviera grado menor su producto con $p_{j+1}$ tendría signo constante y no sería cero en todos los nodos, contra la ortogonalidad. Ahora $p_{j+1}/((X-y)(X-y-1))$ sería un polinomio de grado $j-1$ ortogonal a $p_{j+1}$ en **cada paridad**, usando §4.3 porque $2j<|B_*|-1$. En la paridad sin nodos estrictamente entre $y,y+1$ el producto tiene signo no negativo y es positivo en algún nodo, pues hay más de $j+1$ nodos de esa paridad. Esto es imposible.

Multiplico los polinomios de órdenes $j,j+1$ por $D_*^j,D_*^{j+1}$, respectivamente. Son enteros y su resultante no nulo tiene logaritmo en valor absoluto $O(j^2 M\log M)$. En efecto, sus grados son $2j,2j+2$, los coeficientes tienen logaritmos de módulo a lo sumo $O(j M\log M)$ por expansión y $D_*\mid(M-1)!$, y la matriz de Sylvester tiene orden $4j+2$. Como en §7.4, la potencia común en cada $q>M$ divide ese resultante y solo puede exceder el exponente $w_{j,1}$ en $2j$ comienzos. El coste esperado de las potencias comunes es por tanto
$$
                \ll j^2 R_0+j^3 M\log M/N .
$$
Al sumar en $j$ basta $J_0^3 R_0+J_0^4 M\log M/N=o(M\log M)$ porque $R_0/(M\log M)\ll\sqrt{N/M}$ y $N\ge M/\log M$. Markov permite imponer (24k) junto con (24h) y los controles en la franja. Esto ahorra en los **factores compartidos**. Los que solo afectan a uno de dos cocientes contiguos aún pueden tener coste grande.

## 8. Por qué las alturas reales y el producto inicial no cierran (23)

Ensayé el siguiente paso. Para cualquier $1\le J\le T$, el entero $G_T^J$ divide el numerador de $R_J:=\prod_{j=1}^J Q_j=1/H_J$. Se tiene $|\log R_J|\le Jn\log M+n\log 2$ por (3). Si se pudiese pagar una sola vez $o(M\log M)$ por el denominador reducido de ese producto, se obtendría el ahorro en (23) para $n=o(M)$. El ejemplo de B-360 (19) variaba una matriz de interpolación. Aquí se refuta el pago indicado para un producto de los **menores positivos fijados por los propios nodos**, sin libertad de cambiar la matriz.

### 8.1. Enunciado del ejemplo

Para $J=\lfloor M^{1/100}\rfloor$ construyo, en cada $M$ suficientemente grande, un conjunto alternante $A\subseteq I$ con $n\asymp M^{999/1000}$ tal que
$$
 \begin{split}
 \log D(A,h)&=O(M),\\
 \log\operatorname{den} R_J
       =\log\operatorname{num}H_J
       &\ge (1/25-o(1)) J n\log M,\\
 v_p H_i&=-i(k_p^*-i)
    \quad\big(i=J-1,J,\quad M^{51/100}<p\le M^{95/100}\big),
 \end{split}
 \tag{25}
$$
donde $k_p^*$ es la población máxima y en la última línea $p$ es primo. Así el denominador excesivo de $R_J$ no toca siquiera esa franja más ancha. La segunda línea supera todo múltiplo de $M\log M$. No refuta una cota $o(JM\log M)$ ni una cota en la sola franja. Tampoco da una unión escasa de una clase por primo.

Para explicar la construcción uso $P_0=M^{9/10}$ y una constante fija $C_0$ suficientemente grande. Escojo $\lfloor M^{899/1000}\rfloor$ primos distintos de $(P_0,C_0P_0]$ y llamo $\mathcal D$ a esa lista. Hay suficientes por (5), tomando $\log C_0$ mayor que el error acotado al restar las sumas. Escribo
$$
 \mathcal S=\big((M^{51/100},M^{95/100}]\cap\mathbb P\big)\setminus\mathcal D,
 \qquad
 \rho=\sum_{\mathcal D}1/q\asymp M^{-1/1000},\quad
 \tau=\rho/\log M,\qquad K(p)=M/p .
$$
En $\mathcal D$ quiero una clase completa por primo con las demás mucho menores. En $\mathcal S$ quiero una clase de tamaño $(1+o(1))n/p$ por primo que aventaje a todas las demás en al menos $2J$, con el menor local no nulo para los dos órdenes de (25). Aquí es crucial que esa segunda clase puede ser incompleta.

### 8.2. Una estimación elemental de concentración

Doy el detalle para las elecciones simultáneas. Si una suma de variables independientes entre cero y una constante $C$ tiene media $\mu$, su desviación en valor absoluto supera $t>0$ con probabilidad $\le 2\exp(-c_C\min(t^2/\mu,t))$, con la convención inmediata para $\mu=0$. Usaré también esta variante para ventanas dependientes.

Sea $E$ una clase de un primo $p$ en $I$ o una parte fija de ella. Sean $\xi_q$ restos uniformes independientes de otros primos con $pq>M$. A cada $x\in E$ se le asigna una función entre cero y uno que depende de esos restos solo por los aciertos en $[x-w,x+w]$, con posible información adicional ya fija. Para la suma de las funciones, la probabilidad de desviación en valor absoluto de al menos $t$ respecto a su media se acota por
$$
    2\exp\left(-c\min\left(\frac{t^2}{w^3 |E|\sum_q1/q},\,\frac t w\right)\right)
       \quad(w\ge1)
       \tag{26}
$$
con constante absoluta positiva, para datos no triviales.

En efecto, para cada desplazamiento de la ventana los centros son distintos módulo $q$, por $pq>M$. Una elección de $\xi_q$ afecta a lo sumo $2w+1$ centros, redondeando $w$ a entero. Respecto a omitir los aciertos de $q$, la esperanza condicional sobre los restos aún libres cambia en $O(w)$ y solo para una proporción $O(w|E|/q)$ de elecciones. Al revelar los restos uno a uno el incremento centrado de la esperanza condicional tiene módulo $O(w)$ y varianza condicional $O(w^3 |E|/q)$, usando la omisión como referencia para el segundo momento. Para incrementos centrados de módulo $\le B$ y suma de varianzas condicionales $\le V$ con cotas deterministas, expandir $e^z\le1+z+2z^2$ en $|z|\le1$ y condicionar sucesivamente da una cota $\exp(2u^2 V)$ para la media de la exponencial de $u$ por la suma si $|u|\le1/B$. Con $u=\pm\min(t/(4V),1/B)$ y Markov salen (26) y el caso independiente, pues en este último $V\le C\mu$.

### 8.3. Clases completas y alternancia con coste medio a lo sumo tres medios

En toda la recta entera elijo para cada $q\in\mathcal D$ un resto uniforme independiente. Sea $S$ su unión. Si entre dos aciertos sucesivos de $S$ hay un salto par, inserto el sucesor del primero. El resultado $A_0$ es alternante y está contenido en $S\cup(S+1)$. Agrupo los sitios libres en pares consecutivos empezando desde el sitio ocupado anterior. Cualquier selección de estos pares puede añadirse conservando la alternancia. En $I$ solo uso pares totalmente contenidos, perdiendo a lo sumo dos sitios de borde. Las elecciones son estacionarias en la recta antes de ese recorte.

La probabilidad de que un sitio esté en $S$ es $\rho+O(\rho^2)$ por independencia. Sea $d$ su probabilidad de estar en $A_0$. Se cumple
$$
                       \rho-O(\rho^2)\le d\le 3\rho/2 .
                       \tag{27}
$$
En efecto, condicionado a que un primo $q$ acierte en el sitio, la distancia al siguiente acierto es el mínimo de $q$ y variables independientes uniformes en $\{1,\ldots,q'\}$ para $q'\ne q$ en $\mathcal D$. La masa puntual del mínimo de las uniformes es decreciente en sentido amplio. Basta sumar sobre qué variable da el mínimo, rompiendo los empates por un orden fijo. Cada término es una constante por productos de probabilidades de cola decrecientes mientras el índice es admisible. Al cortar en $q$ solo se agrega masa en un índice impar. La probabilidad de salto par es a lo sumo $1/2$. Se suma sobre los posibles primos del acierto inicial para obtener (27). Por estacionariedad la probabilidad de ser el primer sitio de un par libre y la de ser el segundo son ambas $(1-d)/2$.

Tomo $w=\lceil M^{2/1000}\rceil$. La ocupación y la orientación del par libre en un sitio se leen en la ventana de radio $w$ si hay aciertos de $S$ a ambos lados dentro de ella. El fallo tiene probabilidad $O(e^{-c\rho w})$, también al condicionar por un solo primo de $\mathcal D$ porque la masa de los demás es $(1+o(1))\rho$. Para verlo se multiplica $1-\lfloor w\rfloor/q$ en los primos libres de $\mathcal D$, todos mayores que $w$. Puedo definir los indicadores truncados como cero al fallar, con ese error en las medias. Con probabilidad $1-o(1)$ no falla ninguna ventana de $I$.

Aplico (26) en todas las clases de $\mathcal S$ a la ocupación y las dos orientaciones, con $t=\rho K(p)/(\log M)^2$. El exponente domina una potencia positiva de $M$ porque $K(p)\ge M^{1/20}$ y $w^3=O(M^{6/1000})$. En cada clase obtengo simultáneamente
$$
 \# A_0=(d+o(\tau))K(p),\qquad
 \#\{\text{sitios libres de cada orientación}\}
                  =((1-d)/2+o(\tau))K(p).
 \tag{28}
$$
Aquí y en adelante las cuentas en una clase se restringen a $I$. Aplicando el mismo cálculo a los sitios pares e impares de cada clase, hay $\gg\rho K(p)$ ocupados de cada paridad. Se usa que el paso $p$ es impar y esos subconjuntos tienen tamaños $K(p)/2+O(1)$. Los errores de borde son $O(1)$.

Para $q\in\mathcal D$ fijo su resto y uso (26) con los demás. En el resto inmediatamente siguiente, la media de la ocupación de $A_0$ es a lo sumo $1/2+O(\rho)$ por el cálculo del salto par y la posibilidad de acierto propio de otro primo. Fuera de estos dos restos la media es $O(\rho)$ por la inclusión en $S\cup(S+1)$. Así todas las clases distintas de la completa tienen a lo sumo $(1/2+o(1))K(q)$ sitios. Las cotas son uniformes en el resto condicionado y admiten unión sobre todas las clases y primos, de número polinómico.

### 8.4. Una ventaja pequeña pero simultánea en los otros primos

Fijada una elección anterior admisible, escojo ahora en cada $p\in\mathcal S$ un resto distinguido $z_p$ uniforme e independiente. Un par libre es admisible si alguno de sus sitios está en algún resto distinguido. Cada sitio libre emparejado de un resto distinguido pertenece a un par admisible. Llamo privado para $p$ al par que toca el resto distinguido de $p$ y no toca ningún otro resto distinguido.

En una clase de $p$, condicionado por $z_p$, la probabilidad de que un par concreto evite las distinciones de los otros primos es
$$
                     \prod_{q\in\mathcal S\setminus\{p\}} (1-2/q)\ge c_0>0
$$
por (5). En el resto distinguido esto deja $\gg K(p)$ sitios con par privado en media. En otro resto, incluso si es vecino de $z_p$, al menos una de las dos orientaciones de (28) evita la distinción de $p$, dejando $\gg K(p)$ sitios de pares no admisibles en media. Aplico (26) con $w=1$ a estos dos recuentos, usando las orientaciones ya fijadas. Para alguna constante $c_1>0$, con probabilidad $1-o(1)$ las dos cotas inferiores $c_1 K(p)$ valen simultáneamente. Se fija una elección así.

Añado cada par admisible de forma independiente con probabilidad $\tau$. Al contar dentro de una clase, cada par aporta a lo sumo un sitio. La estimación independiente de §8.2, por ejemplo con tolerancia $\tau K(p)/\log M$, sirve en todas las clases. El conjunto resultante $A_1$ conserva las separaciones en $\mathcal D$. En cada $p\in\mathcal S$ el resto distinguido alcanza $(d+\tau+o(\tau))K(p)$ y en los demás el tamaño está acotado por $(d+(1-c_1)\tau+o(\tau))K(p)$. Quedan $\gg K(p)$ sitios disponibles de pares privados en el distinguido y se conservan los sitios ocupados de ambas paridades de (28). Hasta aquí, contando en las clases de un solo primo de $\mathcal S$ se tiene $|A_1|=(d+O(\tau))M$.

### 8.5. Imponer dos determinantes sin anular la ventaja

En cada $p\in\mathcal S$ elijo $J$ pares privados más para conseguir las valuaciones de (25). Describo primero la elección local. Escribo los sitios ya ocupados del resto distinguido como $c+pt$ con $t\in B$, $1\le c\le p$. Hay $k=|B|\asymp \rho K(p)\gg J$ y todos los índices del intervalo son distintos módulo $p$. De los candidatos libres de par privado en esa clase, al menos la mitad tiene un mismo signo $\delta=(-1)^t$ que fijo. El conjunto $E_0=\{t\in B:(-1)^t\ne\delta\}$ tiene tamaño $\gg \rho K(p)$.

Sean $Y=\{y_1,\ldots,y_J\}$ los nuevos índices, todos de ese signo. Para $i=J-1,J$ busco que sea unidad módulo $p$ el determinante de los momentos de orden $i$ de las masas
$$
             \frac{(-1)^t}{F'_{B\cup Y}(t)},\qquad
             F_B(X)=\prod_{t\in B}(X-t).
$$
Puedo restar $\delta$ en todos los numeradores. La contribución restada es cero en los momentos de grado $\le2J-2<k+J-1$ por Lagrange. Quedan solo $t\in E_0$ con pesos $b_t/\prod_{y\in Y}(t-y)$, donde $b_t=-2\delta/F'_B(t)$ es unidad. Tras multiplicar el determinante por $\prod_{t\in E_0,y\in Y}(t-y)$ queda el polinomio
$$
 \sum_{\substack{U\subseteq E_0\\ |U|=i}}
     \prod_{x<x',\ x,x'\in U}(x'-x)^2\prod_{x\in U}b_x
     \prod_{x\in E_0\setminus U,\ y\in Y}(x-y).
     \tag{29}
$$
No es nulo en $\mathbb F_p[Y]$. Se pueden evaluar las $J$ variables usando los $i$ sitios de un $U$ fijo, repitiendo uno si $i=J-1$, para que sobreviva solo ese sumando. Se trata de una prueba de no anulación del polinomio, no de una selección de nodos repetidos.

El producto de los dos polinomios tiene grado por variable a lo sumo $2k=o(K(p))$. Elijo los índices sucesivamente y al azar entre los candidatos aún libres que dejen un polinomio no nulo en las variables restantes. Se excluyen por vez a lo sumo $2k$ raíces de un coeficiente no nulo y $J$ índices ya usados. Hay siempre $\gg K(p)$ opciones y por tanto cada una tiene probabilidad condicional $O(1/K(p))$. Hago independientes las selecciones de primos diferentes. Los pares privados correspondientes son disjuntos y los de otro primo no afectan al resto distinguido de $p$.

Para ver que la separación persiste, considero una clase cualquiera de primo $q\in\mathcal D\cup\mathcal S$. La elección propia de $q$, si existe, añade a lo sumo $J=o(\tau K(q))$ sitios. En las demás elecciones, un sitio de la clase solo puede venir de un par privado de **un** primo $p$, con probabilidad $O(J/K(p))=O(M^{-4/100})$. La media total es $O(M^{-4/100}K(q))$. Cada primo $p\ne q$ aporta a lo sumo tres sitios, pues en la clase de $q$ solo pueden aparecer nodos de $z_p,z_p-1,z_p+1$ módulo $p$ y $pq>M$. Por la concentración para variables independientes, con probabilidad $1-o(1)$ los aumentos de otros primos son $o(\tau K(q))$ simultáneamente, usando de nuevo la tolerancia $\tau K(q)/\log M$. La diferencia entre los dos tamaños mayores en cada primo es así $\gg\tau K(q)\gg J$. El conjunto final $A$ es alternante y $n=(d+O(\tau))M$ porque se han añadido a lo sumo $2J M^{95/100}$ sitios en este paso.

Queda comprobar la valuación. En (3) si un resto tiene tamaño $k_p^*$ y los demás a lo sumo $k_p^*-2i$, el máximo de $\sum_v t_v(k_v-t_v)$ para $\sum t_v=i$ obliga a tomar todos los sitios en ese resto. Mover allí un sitio gana al menos $k_p^*-2i+1$ y pierde a lo sumo $k_p^*-2i-1$ en el otro. Cada sumando de (3) tiene valuación opuesta a esa suma para sus ocupaciones $t_v$, porque $p^2>M$. Tras extraer $p^{-i(k_p^*-i)}$, los términos de la clase máxima dan, salvo una unidad, precisamente el determinante local de momentos. Esto se ve como en §4.2, usando la alternancia para quitar los valores absolutos, la constancia de los factores ajenos módulo $p$ y el cuadrado de Vandermonde en los índices. En $\mathcal D$ vale el cálculo binomial y en $\mathcal S$ vale (29). Queda probada la última línea de (25). En $\mathcal S$ los tamaños dominantes son $(1+o(1))n/p$ **uniformemente**, mientras en $\mathcal D$ son $M/p+O(1)$.

### 8.6. Coste ordinario y coste del producto

Compruebo que se puede exigir $\log D=O(M)$ en esta construcción. Elijo las realizaciones de §§8.3–8.5 con las propiedades adicionales siguientes, que en cada etapa se cumplen con probabilidad $1-o(1)$.

* Para cualquier primo $\sqrt M<q\le M$ ajeno a $\mathcal D$, la población de $S$ en cualquier clase suya está acotada por una suma de indicadores independientes de media total $\le\rho(K(q)+1)$. Cada primo de $\mathcal D$ aporta a lo sumo uno. El mismo argumento se aplica al traslado $S+1$.
* Para las adiciones independientes de §8.4 la media por clase es $\le\tau(K(q)+1)$. Para las privadas de §8.5 de primos distintos de $q$ es $O(M^{-4/100}(K(q)+1))$, con sumandos independientes acotados por tres. Las propias, cuando existen, ya están cubiertas por el control de §8.5.

Por consiguiente para $\sqrt M<q\le M^{1-1/2000}$ fuera de $\mathcal D$ basta $O(\rho K(q)+\log M)$ en cada clase. Se toma una constante grande ante el logaritmo en la cota independiente para admitir la unión sobre $O(M^2)$ clases. Para $M^{1-1/2000}<q\le M$ las medias anteriores son $O(M^{-1/2000})$, sin adiciones propias. En cada suma, la probabilidad de que al menos $l$ sumandos sean no nulos es $\le(C M^{-1/2000})^l/l!$ por independencia, dado que los sumandos son enteros no negativos. Con $l=6000$ basta una constante absoluta en todas esas clases. Aplicando (4) y (5) y usando en $\mathcal D$ la cota $K(q)$ se obtiene coste $O(M)$ por encima de la raíz, pues $\rho M\log M+M^{1-1/2000}\log M=O(M)$.

Por debajo de la raíz reproduzco la cuenta de B-357 (21). La separación de las frecuencias $h/q$ es ahora $1/M$ y el argumento de §5 da $\sum_{q\le\sqrt M}q\sum_r(k_r-(n/M)L_r)^2\ll Mn$. Cauchy con $\sum_{q\le\sqrt M}(\log q)^2/q\ll\log^2 M$ y el término de la media dan $\sum_{q\le\sqrt M}(\max_r k_r)\log q\ll(n+\sqrt{Mn})\log M$. En cada producto de distancias de Lagrange, los niveles $q^v$ con $v\ge2$ cuentan a lo sumo $\lfloor M/q^v\rfloor$ otros nodos por nivel, con coste total $O(M)$ como en (5). Los primos mayores que $M$ no dividen ninguna distancia entre nodos. Puesto que $n\asymp M^{999/1000}$ se obtiene la primera línea de (25).

Finalmente (5) y la última línea de (25) dan
$$
 \begin{split}
 \log\operatorname{den}H_J
 &\ge J\left((0.44-o(1))n+(0.90-o(1))\rho M\right)\log M\\
 &\ge (1.04-o(1)) Jn\log M .
 \end{split}
$$
En efecto, quitar $\mathcal D$ de la franja ancha cuesta $O(\rho\log M)=o(\log M)$ en la suma ponderada de recíprocos. En su propia suma $\log q=(0.90+o(1))\log M$. Los errores de tamaños y el término $J$ en $k_p^*-J$ cuestan $O(J(J+1)M^{95/100})=o(Jn\log M)$ aparte de los errores relativos ya indicados. Se usa $n\le(3/2+o(1))\rho M$ por (27). Por (3), $H_J\ge M^{-J(n-J)}$. De ahí la segunda línea de (25), con $0.44+0.90\cdot2/3-1=1/25$.

Hay una consecuencia para los productos de cuatro menores de §7.2. Sean $m=\lfloor n/2\rfloor$ y $t_i=m-j_i$ con **cualesquiera** $0\le j_i\le J$ para $1\le i\le J$. Incluso se pueden tomar los $t_i$ distintos. Entonces
$$
       \prod_{i=1}^{J} B_{i,t_i}=R_J\prod_{i=1}^{J}Q_{t_i}^{-1}.
$$
Por (14a) el coste máximo perdido en el logaritmo del denominador reducido es $O(J^3\log M)=o(Jn\log M)$, ya que multiplicar por una fracción solo puede cancelar del denominador un divisor de su numerador. Por ello la cota inferior de (25) sobrevive en el producto de estos intervalos. Para los primos de la franja ancha, $k_p^*\gg\rho M^{1/20}\gg J^2$ mientras $|v_p Q_{t_i}|\ll J^2$. Así el denominador del producto también queda fuera de la franja ancha. Los intervalos se solapan y esta observación no refuta una cota específica para intervalos disjuntos como los sugeridos al final de B-360.

El producto inicial $R_J$ acumula muchos factores repetidos. Su numerador supera todo presupuesto de logaritmo $O(M\log M)$ por la cota de $\operatorname{den}H_J$ de §8.6, y lo mismo ocurre en su denominador por (25). El ejemplo deja abierta una cota tras dividir por $J$ y también la cota para el máximo común divisor (1). Sus clases completas ocupan una familia de primos de masa recíproca decreciente.


## 9. Fuentes, comprobaciones y relevo

### 9.1. Dependencias y versiones

La ficha B-364 del [catálogo](../../../docs/research/priority-state.json), reserva del 28 de diciembre de 2026 a las 06:54:53 UTC, tiene clave `b30f1413f7b5f7dcb52f8d758bdec84df673fcec55f771180e3ac6068ab955c0`. Entre la base y la cabeza del encabezado solo cambia la reserva. No hay remoto en esta copia. Durante la comprobación en `main` local, cabeza `24dacd6219c011b92f2abe2c123434f6e93cbb29`, versiones **164/15/343**, seguían idénticas la ficha, sus siete fuentes y sus tres programas. Los cambios de estado por B-361 y B-362 no alteran las premisas usadas. La entrega conserva la cabeza y las versiones de la reserva.

Leí las instrucciones de entrada, el procedimiento y el estado, los relevos y las evidencias del encargo, incluidos los pasos pertinentes de las discusiones y de los intentos previos. La lectura del diario, del historial general y de los programas auxiliares fue selectiva. Cotejé los SHA-256 de las siete fuentes fijadas y leí sus textos completos.

| Fuente | SHA-256 |
|---|---|
| [Obstáculo actual](../../../docs/research/bottleneck-brief.md) | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| [B-360, alcance](../paridad_simultanea/alcance.md) | `68631e3ab6f5757aefd9a2dc01d3f57e9643560df117b00a976e1005e234544e` |
| [B-360, informe](../paridad_simultanea/informe.md) | `06af799b0aabce68fc5f9f3e9f3fae0247fc5162441263e4bd74b07f3aeafa77` |
| [B-360, dictamen y anexo](../../reviews/lectura_paridad360/informe.md) | `bdbd82ef55be509b7d8498311e2f1c64224d2e7599ea2cfc09c50f90a247ddc4` |
| [B-357, alcance](../denominadores_intervalos/alcance.md) | `e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d` |
| [B-357, informe](../denominadores_intervalos/informe.md) | `c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c` |
| [B-339, alcance](../union_escalas/alcance.md) | `e5b2446dd6d41dbff2722825c63565f435c0a1570c078221c6379202fd5287c5` |

Como antecedentes adicionales usé el [dictamen de B-357](../../reviews/lectura_divisor357/informe.md), SHA-256 `dc7763317ac2315d9b2dc0229a5017baf77cca747afdedff7439783e5f1924d4`, el [informe de B-339](../union_escalas/informe.md), `6c00c92c8e8e6194e138cc21bebaad9b42820737284b073b987e51e3225f31f7`, y el §1 del [informe de B-336](../umbral_filas/informe.md), `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756`. En el último la lectura del resto fue parcial. Los informes de B-336, B-339 y B-357 corresponden al orquestador de Codex en los lotes 227, 230 y 260. Los menores y la truncación del dictamen de B-357 se deben al lector de Codex del lote 264. La producción de B-360 es de Codex, lote 266. El anexo A y el empate de 5 proceden de su lector de Codex, lote 271.

La criba recortada de B-360 (22) se emplea solo en §5 para comprobar la propuesta del extremo inicial. El control de (2), (23) y los desarrollos de §§7–8 usan la versión elemental demostrada aquí. B-357 da la transferencia por filas y la equivalencia de un ahorro de interpolación con una condición de densidad. B-360 da el paso a nodos alternantes, el control de una diferencia dividida y el cálculo de los primeros menores con una clase suficientemente separada. El cambio aquí es la separación exacta por (12), el control de todos los cocientes de un prefijo con el mismo conjunto de nodos ampliado en (2) y el tratamiento de los intervalos y de los primos exteriores en §7.

### 9.2. Controles reproducidos

Desde la raíz de la copia con Python 3.12.14 ejecuté

~~~sh
TMPDIR="$PWD" PYTHONDONTWRITEBYTECODE=1 python3 -B research/comprobar.py --kit paridad_simultanea denominadores_intervalos union_escalas umbral_filas
git diff --check
PYTHONDONTWRITEBYTECODE=1 python3 tools/verification/packet_gate.py check --packet-dir research/packets/menores_centrales --allow-no-receipt --strict-warnings
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El registro reprodujo los cuatro paquetes y sus controles adversarios. Además ejecuté los nueve programas de la tabla, en ambos modos de Python y con ambos casos por modo, con `subprocess.run`, tiempo máximo de 7 segundos por hijo y `resource.RLIMIT_AS` de 2 000 000 000 bytes. El siguiente bucle permite reproducir las ejecuciones en Linux.

~~~sh
for f in research/packets/{paridad_simultanea,denominadores_intervalos,union_escalas,umbral_filas,menores_centrales}/verificar.py research/reviews/{lectura_paridad360,lectura_divisor357,lectura_criba339,lectura_septima}/control.py
do
  for opt in '' -O
  do
    timeout 7s prlimit --as=2000000000 python3 -B $opt "$f" || exit 1
    timeout 7s prlimit --as=2000000000 python3 -B $opt "$f" --self-test
    test "$?" -eq 10 || exit 1
  done
done
~~~

Los 18 positivos dieron código 0 y comenzaron por `CONTROL_OK`. Los 18 negativos dieron código 10 y comenzaron por `VIOLATION:`. Se cotejaron los bytes de ambas modalidades, sin diferencias ni salida de error. El máximo de memoria residente de los hijos de la serie fue 52 908 KiB. La tabla da los SHA-256 de las fuentes y los primeros 16 dígitos hexadecimales de ambas salidas.

| Programa | SHA-256 | Positivo | Negativo |
|---|---|---|---|
| [B-360](../paridad_simultanea/verificar.py) | `ba75ed30de1aab4527c79deb56d063bcc6a12ba1b5fee267fdd89569e29b4cc7` | `aae19e10b6573205` | `bcd064f72a1ab565` |
| [B-357](../denominadores_intervalos/verificar.py) | `2bb8a669247e71b851d1bc43d952b2ae706c59f7d5981254dd4ed7bef6ecf7e0` | `7a90c9932d89c979` | `ad97bb25eea1393b` |
| [B-339](../union_escalas/verificar.py) | `6b7d434d2df8a91f020c94b71761074618a45455a1df0b76ae275b21d381e793` | `6ac669925184ec61` | `ac050ef74f4cd77a` |
| [B-336](../umbral_filas/verificar.py) | `9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692` | `5e9399b39b74ef81` | `179a8d123499e3ee` |
| [Lector de B-360](../../reviews/lectura_paridad360/control.py) | `90a4bb0f2e7a0cd7af80048500d61ac9d35a6c7c624e745934a578738d83d170` | `4100134bf3a51ba5` | `bb954f8147bd21cf` |
| [Lector de B-357](../../reviews/lectura_divisor357/control.py) | `b1cf35be695c8c600391567150337ff7f1229292ad58c72124610874c4c2c576` | `f59f87d3d126d27b` | `a95f956d7cd374fc` |
| [Lector de B-339](../../reviews/lectura_criba339/control.py) | `edabeab5a749a094a9eea8be5c65ae343e961cfd7a4c6a2507189f927d753d61` | `ffe33766e0347eeb` | `964400b6060a6a23` |
| [Lector de B-336](../../reviews/lectura_septima/control.py) | `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86` | `53158865d07588b3` | `7f4d12f62f7dde80` |
| [B-364](verificar.py) | `f7acf7563677858670d154b8ccd220b91a99e2c9d075bf9fb8504dc009e17b07` | `e212cb73fe3aaf5b` | `c417018ad6275329` |

El control propio tardó 1,850 y 1,611 segundos en las positivas, y 0,150 y 0,108 en las negativas. Los SHA-256 completos de sus salidas fueron `e212cb73fe3aaf5bbd2d83880cddb62ad4a8588ef4c6408784e00832355880dc` y `c417018ad62753290f76723219950a5d1b2e8b008d1ca37bd24dff73be71c6e0`.

~~~text
CONTROL_OK [608, 1251, 478, 3040, 3156, 1453, 783, 30, 3461, 5212, 2, 2] ([0, 0, -2, -2, -2, 0, 0], [0, 1, 0, 0, 0, 1, 0]) (806, 448, 82) (286, 12, [10, 45], (241, 330), 249, 237) 83 (152, 25) [([-12, -15], [7, 5, 3]), ([-11, -15], [7, 4, 4])] (145, 56, [(26, 77), (22, 55), (14, 35)]) (16, 195, 2437, 0) (['-1/200', '-23/100', '-3/100', '-167/600', '-91/100', '-1/100', '-1/20', '-1/50', '-269/600', '-23/100', '-1/50', '-161/600', '-1/30', '-1/100', '-1/20', '-1/100', '-5/24'], '1/25')
VIOLATION: menor central, polígono de los menores, producto de R2, simetría de Smith, divisores sucesivos, polos de una clase
~~~

* Para los 608 alternantes no vacíos en $[1,12]$ se calcula $D$ por diferencias de Newton, los $H_i$ por eliminación entera de Bareiss y los divisores de la matriz por operaciones locales. Se cotejan 1 251 menores también por su suma sobre cortes en $[1,10]$. Se enumeran todos los menores de la matriz dual de (14b) y los menores con filas iniciales hasta el centro para el último criterio de §6.2. En 478 casos el máximo común divisor ordinario de los cocientes hasta el centro queda por debajo de $D$, señal de que no se debe confundir con el coste exacto sin ampliación.
* En las 3 040 parejas de conjunto y primo $\le12$ se comprueban la envolvente y el anexo. Se observan 3 156 índices de cancelación $c_i>0$ contando multiplicidad de las parejas. Hay 1 453 parejas con una clase completa para primo impar por encima de la raíz, 783 de ellas con $e_p>0$ y 30 con fallo de igualdad para $H_1$. La expansión del empate de 5 aparece explícita. Se comprueba la desigualdad local de los productos de §7.2 para 3 461 intervalos con mínimo inicial positivo.
* En §6.2 se ensayan las 806 matrices escalonadas reducidas de rango dos en cuatro columnas sobre $\mathbb F_5$. El núcleo generado por $1,X^3-X$ en característica tres muestra la precaución con el grado. En 448 comparaciones con momentos enteros tras multiplicar por el denominador común se cotejan los contenidos de los menores rectangulares y de las retiradas con uno o dos pares, en 82 casos con valuación positiva. La malla de cinco puntos recupera los coeficientes localmente por interpolación para grado cuatro y primos al menos cinco.
* En $M=61$ y $p=29$ uso $[1,32]\cup\{59,60,61\}$ con tres clases completas de tamaño tres. De las 286 retiradas de diez pares probadas, 12 anulan el menor normalizado de orden dos módulo 29. En una de ellas resultan activas las diez sublistas de un elemento y las 45 de dos. Hay 241 de 330 elecciones que conservan las dos valuaciones en las cuatro configuraciones ensayadas. En la primera prueba, 249 de las 286 retiradas dan los dos exponentes dos en 29 evitando a la vez $67,71,73$, y 237 preservan además los dos exponentes uno en 31. Los ensayos de interpolación en potencias de primos cuentan 83 sitios excepcionales.
* En (29) hay 152 elecciones que preservan los dos órdenes y 25 que fallan en al menos uno. En $M=143$, $p=13$, se usan nodos $2+13t$ con $t\in\{0,1,2,3,5\}$, añadiendo los índices $4,6,8$ o $4,8,10$ e insertando sucesores en saltos pares. La valuación de $H_3$ se mantiene en $-15$, mientras la de $H_2$ pasa de $-12$ a $-11$. Aquí cambia también la lista de pendientes. En (27) se comprueban los 145 aciertos y 56 saltos pares en el periodo de los primos $5,7,11$. El final de la salida positiva registra las holguras de los exponentes por aritmética racional.
* Para (24j) se comprueban 5 212 divisibilidades tras retirar un par, con dos casos de incremento en los factores de primos mayores que 12. Se contrasta también el producto de todos los incrementos con el cuadrado de la cota entera por el límite de dos comienzos. En cuatro conjuntos de 12 o 14 nodos se construyen los polinomios de retirada de órdenes uno a cinco. Euclides da grado cero para sus 16 máximos comunes divisores entre vecinos y se cotejan 195 valores directamente con los menores después de retirar los pares. En el ensayo a distancia dos, para los alternantes con mínimo uno y máximo hasta 17 y los órdenes $1\le j\le3$ con $2j+6\le n$, se comprueban 2 437 casos y no se encuentra raíz común.
* Los seis fallos deliberados cambian el menor central, la diagonal local, un extremo de (R2), el coste de interpolación, un divisor determinantal y un numerador de (29). Se exige la detección en la comprobación concreta indicada. Alterar $H_1$ dividiéndolo por cinco en el empate deja intacta la envolvente, pero falla la identidad del producto central. Ese es el diagnóstico que exige el control.

Pasaron `git diff --check`, la revisión de espacios de los dos ficheros nuevos, la puerta de control sin recibo con cero errores y cero avisos y el control público con 3 184 archivos, 531 módulos, 334 lemas y objetivos, 222 investigaciones y cuatro reservas en esta copia. Comprobé los enlaces y cotejé las huellas de las dos tablas contra los ficheros.

### 9.3. Alcance y siguiente ensayo

La aportación es una prueba escrita de autor con controles finitos. Requiere revisión matemática independiente, especialmente del lema de §6.2, del promedio sobre sublistas de §6.4, de la ley condicionada de §7.3, de los contenidos y resultantes de §§7.4–7.5 y de las elecciones en §8. No se ha modificado ni ejecutado Lean. Los controles de formato y los cálculos no establecen las afirmaciones asintóticas. No he obtenido el ahorro superior fijo en (23) ni una mejora de $1/e$.

**Primer paso siguiente.** En §7.5 comprobaría primero si los dos polinomios de retirada de órdenes $j$ y $j+2$ pueden compartir una raíz para nodos alternantes con $|B_*|\ge 2j+6$. Hay una prueba discriminante concreta. En una raíz de $V_j$, los valores $p_{j+1}(y),p_{j+1}(y+1)$ son no nulos, pues de anularse uno se anularía el otro, caso descartado en §7.5. Si $z=p_{j+2}(y)/p_{j+1}(y)$, la recurrencia da
$$
   p_{j+2}(y+1)/p_{j+1}(y+1)=z+1,\qquad
   V_{j+2}(y)=0\ \Longleftrightarrow\ z(z+1)+\beta_{j+2}=0 .
$$
Tras los 2 437 casos finitos de §9.2, estudiaría la identidad en familias de conjuntos simétricos de huecos impares desiguales y en los bloques alternantes tras retirar un par. Un resultante no nulo permitiría aplicar la misma media de §7.5 a los factores compartidos a distancia dos. Si se anula, hay que aislar el factor polinómico común antes de sumar. Todavía faltarían los primos menores y, sobre todo, una cota para factores que aparecen en un único orden. Ni la cota real ni la suma de los costes de los intervalos sin normalizar justifican ese paso, por (25).
