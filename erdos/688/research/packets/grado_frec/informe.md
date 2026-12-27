# B-288 · Cuándo un salto en el peso de los denominadores alcanza el máximo de concentración

Orquestador, producción `grado_frec`, lote 158. 27 de diciembre de 2026 UTC. Base de reserva `45760e08a34976b5b96aa5c323bca6d8477c3450`, copia `9e0c6c52b6f25ec80d1ed3b6afcfc6f40c1ccb16`, versiones 103/13/204. Prueba escrita de autor.

**Pregunta.** ¿Se puede aislar la banda de primos de [B-270](../multiplicador_primos/alcance.md) con un filtro que no envíe una cantidad fija de energía a un conjunto de densidad decreciente? Ensayo la operación de multiplicar cada entrada de una matriz por un peso de la diferencia de frecuencias, y la correspondiente operación escalar sobre señales. La comparación principal es entre un corte abrupto y una transición gradual. Como prueba de fallo admito en la entrada una sola frecuencia portadora modulada por una tabla de período pequeño. También separo las entradas que se obtendrían de una asignación de clases. Se busca una pérdida fija, una premisa menos o una obstrucción con una construcción que distinga estos casos.

**Resultado.** Para pesos decrecientes, el máximo asintótico en cinco pruebas restringidas es exactamente **la mitad del mayor salto local** medido en §1, en norma cuadrática, o **un cuarto del cuadrado de ese salto**, en energía. Se permiten pesos que cambian con el tamaño. En particular, recortar de golpe por un denominador, incluso incorporando todos los compuestos hasta él, produce la máxima concentración posible $1/4$ en energía. Una transición cuya anchura en exponentes tiende a cero alrededor de un exponente fijo positivo puede costar lo mismo. La falsación usa una partición por un código binario de Hamming y se consigue incluso con entradas reales acotadas por uno. Se adapta a los productos de Schur sobre matrices. La coincidencia del valor en los modelos periódico y de intervalo requiere las condiciones de período de §2.

Un peso continuo fijo en el exponente supera las cinco pruebas. Queda abierta la cota superior para entradas y conjuntos de prueba simultáneamente irrestrictos con ese peso. Las señales que alcanzan el máximo en este trabajo llevan denominadores compuestos. No se ha producido una cobertura ni un ejemplo de pérdida decreciente con clases de primos. La estimación general de $\limsup\varepsilon_n$ sigue siendo $1/e$.

## 1. El parámetro que se calcula

Fijo $b>0$. Para cada tamaño entero $n\to\infty$ se da una función
$$
          1\ge W_n(1)\ge W_n(2)\ge\cdots\ge0,\qquad
                   W_n(q)=0\quad(q>n^b).
$$
Por decreciente se entenderá no creciente. Defino
$$
 \Omega_n(\delta)=
  \sup_{\substack{q,q'\in\mathbb N,\ 2\le q\le q'\le q^{1+\delta}}}
                        \big(W_n(q)-W_n(q')\big),
 \qquad
 \omega=\lim_{\delta\downarrow0}\limsup_{n\to\infty}\Omega_n(\delta).
                                                                         \tag{1}
$$
La existencia del límite exterior se sigue de la monotonía en $\delta$. El mismo resultado se obtiene si se permiten pares con $q=1$, pues entonces $q'=1$. Un salto en un entero acotado no afecta a (1).

Se obtienen los siguientes casos.

* Para $W_n(q)=1_{q\le X_n}$, $X_n\le n^b$ y $X_n\to\infty$, se tiene $\omega=1$. Se comparan $\lfloor X_n\rfloor$ y el entero siguiente.
* Un descenso de $1$ a $0$ entre $q\le n^{c-\epsilon_n}$ y $q>n^{c+\epsilon_n}$, con $0<c\le b$ fijo y $\epsilon_n\to0$, también tiene $\omega=1$, sin requisito de brusquedad entre dos enteros consecutivos.
* Si $W_n(q)=F(\log q/\log n)$ con $F$ continua fija y nula para argumentos $\ge b$, entonces $\omega=0$ por continuidad uniforme. El control de §4 para este ejemplo es válido aunque $F$ no sea monótona, mediante aproximación directa.
* Para cualquier $0<\lambda<1$, el intervalo $X_n^\lambda\le q\le X_n$ puede tener longitud decreciente en la escala $\log q/\log n$ si $\log X_n=o(\log n)$. Una transición lineal de 1 a 0 en $\log q/\log X_n$ a lo largo de ese intervalo con $X_n\to\infty$ da $\omega=0$. No bastaría definir (1) por distancia aditiva en los exponentes.

## 2. Cinco pruebas y el intervalo sin restricciones

Escribo $e(t)=\exp(2\pi i t)$, $\mathbb T=\mathbb R/\mathbb Z$ con medida de probabilidad y $\operatorname{den}(t)$ para el denominador reducido positivo de un racional módulo uno, con $\operatorname{den}(0)=1$. En cada prueba defino primero un supremo $U_n(h)$ de **normas** para $0<h<1$. Escribo
$$
                  U=\lim_{h\downarrow0}\limsup_{n\to\infty} U_n(h).
                                                                         \tag{2}
$$
La energía en el mismo orden es $U^2$. No se exige que el conjunto o el subespacio se escoja antes de la entrada.

### 2.1. Denominadores exactos

1. **Grupos cíclicos.** En $\mathbb Z/Q$ con cualquier $Q\ge1$ y media de probabilidad, tomo el multiplicador $W_n(\operatorname{den}(\lambda+l/Q))$ en cada frecuencia $l\bmod Q$, con $\lambda\in\mathbb Q/\mathbb Z$ arbitraria. Se optimiza la norma dos de la salida restringida a $\le hQ$ sitios cuando $|f|\le1$. Se puede exigir $\lambda=0$ sin cambiar (2).
2. **Matrices.** En tamaño $d\times d$, $d$ cualquiera, tomo $\xi_1,\ldots,\xi_d,\zeta_1,\ldots,\zeta_d\in\mathbb Q/\mathbb Z$. Para cada contracción $X$ en la norma de operador euclídea formo
$$
 Y_{ij}=W_n(\operatorname{den}(\xi_i-\zeta_j))X_{ij}.
$$
Se optimiza $\|P Y\|_{2,d}$ con $P$ una proyección ortogonal de rango $\le hd$, donde $\|Y\|_{2,d}^2=d^{-1}\sum_{ij}|Y_{ij}|^2$. En particular es la suma de los cuadrados de los mayores $\lfloor hd\rfloor$ valores singulares dividida por $d$ lo que se optimiza para la energía. En efecto, al diagonalizar $YY^*$ se eligen pesos en $[0,1]$ con suma $\le hd$ entera, y los primeros ejes dan el máximo. Se admiten frecuencias repetidas.

### 2.2. El filtro efectivo

En el resto fijo
$$
       2b<\alpha<1,\quad 0<\eta<\alpha-2b,\quad
       N=\lfloor n^\alpha\rfloor,\quad I=[1,n]\cap\mathbb Z,\quad
       J=[N,n+1-N]\cap\mathbb Z.
$$
Para $x\in\mathbb Z$ y $\theta\in\mathbb T$ uso el núcleo, la función triangular en coeficientes y el símbolo
$$
 \begin{split}
 K_n(x)&=\frac{(N-|x|)_+}{N^2}
       \sum_{\substack{\lambda\in\mathbb Q/\mathbb Z\\
                        \operatorname{den}(\lambda)\le n^b}}
                    W_n(\operatorname{den}(\lambda))e(\lambda x),\\
 F_N(\theta)&= N^{-2}\Big|\sum_{j=1}^N e(j\theta)\Big|^2,\qquad
 m_n(\theta)=\sum_{\lambda}W_n(\operatorname{den}(\lambda))F_N(\theta-\lambda),\\
 T_n f(x)&=\sum_{y\in\mathbb Z} K_n(y)f(x-y).
 \end{split}                                                            \tag{3}
$$
El sumatorio de la segunda línea lleva los límites de la primera. Solo se cuenta una vez cada fracción. Para todo $V\subset I$ pongo $\|u\|_{2,V}^2=n^{-1}\sum_{x\in V}|u(x)|^2$. Se prolongan por cero las entradas fuera de $I$.

3. **Matrices sobre una malla corta.** En la prueba 2 se sustituye el peso por $m_n(\xi_i-\zeta_j)$ y se supone que todas las diferencias pertenecen a una misma clase $\xi+Q^{-1}\mathbb Z$ módulo uno, con $\xi\in\mathbb T$, $1\le Q\le n^\eta$. Tanto $d$ como las multiplicidades siguen libres.
4. **Entradas moduladas por períodos cortos.** Se optimiza $\|T_n f\|_{2,E}$ sobre $E\subset J$, $|E|\le hn$, con $f(x)=e(\xi x)f_0(x\bmod Q)$ en $I$, $|f_0|\le1$, $Q\le n^\eta$, $\xi\in\mathbb T$.
5. **Objetivos periódicos por tramos.** Se admiten todas las entradas $|f|\le1_I$. Se optimiza la misma norma sobre $E\subset J$, ahora exigiendo que para una partición de $I$ en tramos consecutivos $I_l$ de longitud $\ge N$ y datos $Q_l\le n^\eta$, $B_l\subseteq\mathbb Z/Q_l$,
$$
       E\cap I_l\subseteq\{x:x\bmod Q_l\in B_l\},
       \qquad\sum_l |I_l|\, |B_l|/Q_l\le hn .
$$
No hace falta imponer simultáneamente la cota de cardinal de la prueba 4. En efecto $|E|\le(1+n^\eta/N)hn$.

**Teorema.** En cada una de las cinco pruebas se tiene
$$
                  \boxed{\quad U=\omega/2 .\quad}                       \tag{4}
$$
Para las pruebas 1, 2 y 5 se mantienen las cotas inferiores con modelos reales, según §5. En la prueba 4 la portadora única puede ser compleja. En las pruebas 4 y 5 la cota inferior se consigue exigiendo **a la vez** las dos restricciones con un solo tramo y período $n^{o(1)}$. Las dos afirmaciones de realidad y portadora única son por separado.

Si se elimina la restricción de malla de la prueba 3 o si se admite cualquier entrada de módulo $\le1$ en la prueba 4 y cualquier $E$ de la misma densidad, queda
$$
                         \omega/2\ \le U\le1/2 .                         \tag{5}
$$
Cuando $\omega=1$ ambas pruebas libres tienen por tanto energía máxima $1/4$. También se alcanza en el intervalo con entradas **reales de valores $\pm 1$**. Si se restringe a entradas indicadoras en el intervalo libre, la energía máxima para $\omega=1$ es $1/16$. Para las cotas inferiores de (4)–(5) se usa el límite superior de (1). Si una caída de tamaño $a$ a distancia relativa decreciente en la escala logarítmica se da para cada $n$ suficientemente grande, las minoraciones $a/2$ en las normas también valen con límite inferior en $n$.

## 3. La prueba que reduciría el exponente y la cota absoluta

### 3.1. La matriz sobre la malla completa

La prueba 3 sin la restricción del período incluye a las entradas del intervalo aunque solo se exija en las mallas equiespaciadas. En tamaño $d=2n$ se toma $f$ prolongada por cero y la matriz
$$
          X_{ij}=\widehat f((i-j)/d),\qquad
          \widehat f(k/d)=d^{-1}\sum_{x\bmod d} f(x)e(-kx/d)
$$
con la normalización de este grupo finito. Es la conjugación de la diagonal de $f$ por la matriz de Fourier unitaria. Es contracción si $|f|\le1$. Con $\xi_i=\zeta_i=i/d$, la salida es la conjugación de la diagonal de la convolución cíclica con (3) periodizado, que coincide con $T_nf$ en $I$. Tomando $P$ la conjugada de la diagonal de $1_E$ se recupera $\|T_nf\|_{2,E}/\sqrt2$. Basta el tamaño $d=n$ y $\sqrt2$ se sustituye por uno cuando se mide solo en $J$. No se pierde ningún término de la convolución porque el radio es $N-1$. El mismo argumento en grupos de orden $d=Q$ inserta la prueba 1 en la 2 tomando $\xi_i=\lambda+i/Q$, $\zeta_i=i/Q$.

### 3.2. Cota absoluta

Las fracciones de (3) tienen separación al menos $n^{-2b}$ y
$0\le F_N(t)\le\min(1,1/(4N^2\|t\|_{\mathbb T}^2))$ por suma geométrica, con cota uno en cero. Tras dejar aparte la más próxima, el resto en orden de distancia tiene la $j$-ésima distancia $\ge j/(2n^{2b})$. Se obtiene
$$
                0\le m_n(\theta)\le1+O(n^{4b}/N^2)=1+o(1).             \tag{6}
$$
Restar la constante $1/2$ al símbolo cuesta como máximo $\sqrt h/2$ en las pruebas libres, por la norma de la entrada en los sitios de prueba o por la norma de $PX$ en la traza normalizada. El símbolo restante tiene supremo a lo sumo $1/2+o(1)$. Por Parseval para entradas y por suma de cuadrados de las entradas de la matriz para el producto de Schur, resulta la cota superior de (5). Para $f=1_A$ se escribe en $I$ como $(1_I+f_\pm)/2$ con $f_\pm=\pm1$ en $I$. La salida de $1_I$ es constante $m_n(0)$ en $J$. En el límite se paga como máximo la mitad de la norma anterior.

### 3.3. Qué norma bastaría para el #688

La aplicación siguiente es la de [B-279 §1](../operador_suave/informe.md), ahora incluyendo la prueba matricial, entradas muy concretas y pesos que pueden depender de $n$. Fijo
$$
       1/e<u<v<b<c<d_0<\alpha/2<1/2 ,
$$
y tomo $A,C$ los primos en $(n^u,n^v]$ y $(n^c,n^{d_0}]$. Exijo que $W_n$ valga uno en los primos de $A$. Se puede prescindir aquí de la monotonía. En $I$ se elige una clase $X_p$ por primo, identificada con su indicadora. Para $B\subseteq A\cup C$ sean $s_B=\sum_{p\in B}1/p$, $D_B=\sum_{p\in B} X_p$, $D=D_{A\cup C}$, $H=\{D\ge2\}$ y $w=n^{-1}\sum_I (D-1)_+$. Se tiene $s_A\to\log(v/u)$ y $s_C\to\log(d_0/c)$ por Mertens. Para recordar el insumo, $\sum_{p\le x}\log p=O(x)$ por los divisores primos de $\binom{2k}k$ entre $k$ y $2k$ y suma diádica. Se deduce $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$, las potencias de orden $\ge2$ cuestan $O(x\sum_{m\ge2}\log(m)/m^2)=O(x)$ y el redondeo de los cocientes por primos cuesta $O(x)$. Comparando con la integral del logaritmo queda $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La suma parcial con $1/\log x$ da los límites anteriores.

Pongo $a_n=\min(s_A,s_C)$, $a=\lim a_n>0$. Si $w\to0$, la entrada
$$
 f_0=a_n (D_A/s_A-D_C/s_C),\qquad f=f_0 1_{I\setminus H}
$$
satisface $|f|\le1_I$, $\|f-f_0\|_{2,I}=o(1)$. En efecto para cualesquiera coeficientes reales $|\alpha_p|\le1$ y cualquier subintervalo $J'$ de $I$,
$$
 \frac1n\sum_{H\cap J'}\left(\sum_p\alpha_p X_p\right)^2
    =\frac{|J'|}{n}\left(\sum_p\frac{\alpha_p}p\right)^2
                                   +O(w+n^{2d_0-1}+n^{-u}).             \tag{7}
$$
La diagonal cuesta $\le2w$ por $D\le2(D-1)$ en $H$. Cada producto de dos clases distintas se anula fuera de $H$ y se cuenta con error $\le1$ por el resto chino. Esto da (7) tras reponer la diagonal en el principal.

La clase $X_p$ tiene expansión $p^{-1}\sum_{j=0}^{p-1}e(j(x-b_p)/p)$ con $b_p$ su residuo. Se aplica (3) a esa expansión sin efectos de borde en $J$. Los términos constantes de $f_0$ se cancelan. Por separación, en las fracciones no nulas con $p\in A$ el valor de $m_n$ es $1+O(n^{4d_0}/N^2)$ y para $p\in C$ es $O(n^{4d_0}/N^2)$. El error en norma dos es $o(1)$. En efecto el cuadrado de la norma de la síntesis de exponenciales en $I$, con frecuencias separadas por $\Delta$, es a lo sumo $1+O((n\Delta)^{-1}\log(2/\Delta))$ desde los coeficientes en norma dos de conteo. Basta expandir el cuadrado, usar la cota de suma geométrica $1/(2n\|t\|_{\mathbb T})$ fuera de cero y sumar por filas, con $2|uv|\le |u|^2+|v|^2$. Aquí $\Delta=n^{-2d_0}$ y los coeficientes de $f_0$ tienen suma de cuadrados acotada. Por (6) la sustitución por $f$ tampoco afecta al límite. Se obtiene
$$
  \|T_n f-a_n(D_A/s_A-1)\|_{2,J}=o(1),\qquad
                 \|T_n f\|_{2,H\cap J}=a+o(1),                           \tag{8}
$$
por (7) y $|H|\le wn$.

Así, **una cota estrictamente menor que $a$** para el $U$ libre de (5) en cualquiera de las versiones sería suficiente. En la forma matricial basta incluso la malla $i/n$, $X$ de la forma de §3.1 con la entrada real anterior y la proyección conjugada de $1_{H\cap J}$. Si el límite inferior de la mínima pérdida fuese cero se obtendría (8) en una subsucesión. Excluida esta, hay $\epsilon>0$ con $w\ge\epsilon$ para todas las asignaciones y $n$ grande. En el corte $\exp(-1-\epsilon/2)$ se dispone de ambas franjas y la capacidad total en $I$ es a lo sumo $n(1+\epsilon/2+o(1))$ por la cuenta de primos y el error de redondeo $\le\pi(n)$. El exceso no disminuye al añadir clases. Quedan huecos, lo que da $\limsup\varepsilon_n\le \exp(-1-\epsilon/2)<1/e$. La deducción es condicional. Aquí $a\le \log(e/2)/2<1/2$, así que el corte brusco falla ampliamente en la prueba sobre entradas libres.

## 4. La mitad del salto es una cota superior para las cinco pruebas

### 4.1. Aproximación con coeficientes controlados

Para todo $\epsilon>0$ y todo $n$ suficientemente grande existe una suma finita
$$
      P_n(q)=\sum_j a_{n,j}\,q^{-t_{n,j}},\quad t_{n,j}\ge0,
      \quad \sum_j|a_{n,j}|\le C_\epsilon,\qquad
      \sup_{q\ge1}|P_n(q)-W_n(q)|\le \omega/2+\epsilon .                \tag{9}
$$
La constante $C_\epsilon$ no depende de $n$. El número de coeficientes y los exponentes se pueden elegir dependiendo de $n$. Para el uso en la prueba 5 necesitaremos además un paso intermedio, descrito a continuación.

Elijo $b'>b$ con $\eta+2b'<\alpha$ y $\delta>0$ fijo tan pequeño que $b(1+\delta)<b'$ y $\Omega_n(\delta)\le\omega+\epsilon$ para $n$ suficientemente grande. Escribo el descenso como suma de los saltos de las funciones escalón,
$$
            W_n(q)=\sum_{m\le n^b} d_m1_{q\le m},\qquad
          d_m=W_n(m)-W_n(m+1)\ge0,\quad\sum d_m\le1 .
$$
En la recta de $x_q=\log\log q$ para $q\ge2$ defino el extremo de cada escalón $m\ge2$ como $z_m=(x_m+x_{m+1})/2$. Sustituyo el escalón por una rampa continua no creciente de $x_q-z_m$, con valor uno para $x_q-z_m\le-\lambda$, cero para $x_q-z_m\ge\lambda$, lineal entre ambos y $2\lambda<\log(1+\delta)$ fijo. En $q=1$ mantengo el valor uno de cada escalón y no cambio el escalón $m=1$. Denoto la suma resultante por $V_n(q)$.

Para controlar el coste de sustituir cada salto de forma simétrica conviene escoger los extremos de las rampas con cuidado cuando los enteros están separados en la escala $x_q$. Fijo $M$ tan grande que
$$
            2\lambda+\sup_{m\ge M}(x_{m+1}-x_m)<\log(1+\delta).
$$
Para $m<M$ mantengo el escalón original. Para los demás, dado $q\ge2$, solo cambian escalones con $|z_m-x_q|<\lambda$. Si forman un conjunto no vacío de índices desde $l$ hasta $r$, se tiene $x_{r+1}-x_l<\log(1+\delta)$. Por tanto $\sum_{l\le m\le r}d_m\le\Omega_n(\delta)$. La desviación individual entre el valor antiguo y el nuevo es como máximo $1/2$ antes de los pesos. Resulta
$$
        \|W_n-V_n\|_\infty\le(\omega+\epsilon)/2,\qquad
        0\le V_n\le1,\qquad V_n(q)=0\quad(q>n^{b'})
                                                                          \tag{10}
$$
para $n$ grande, pues la rampa de mayor índice termina antes de $\log\log(n^{b'})$.

Cada rampa es la misma función continua fija de $q^{-1/\exp z_m}$ en $[0,1]$, incluyendo los extremos por continuidad. En efecto $x_q-z_m=\log(-\log(q^{-1/\exp z_m}))$ para $q>1$. Los $M-1$ escalones fijos son funciones continuas de $q^{-1}$ sobre los valores que se usan, extendidas linealmente entre ellos. Para aproximar estas finitísimas funciones con error $\le\epsilon/2$ basta un número fijo de polinomios. Se puede usar Bernstein, pues la variable binomial dividida por el grado tiene varianza a lo sumo el recíproco del cuádruple del grado, y las funciones son uniformemente continuas. Al desarrollar en potencias se obtiene un coeficiente de masa total acotada para cada polinomio, de modo que la suma de las aproximaciones con pesos $d_m$ satisface
$$
            \sup_{q\ge1}|P_n(q)-V_n(q)|\le\epsilon/2,
            \qquad \sum_j |a_{n,j}|\le C_\epsilon .                       \tag{11}
$$
Esto prueba (9). Para el ejemplo continuo fijo sin monotonía se usa directamente el polinomio que aproxima $F(-\log x)$, con valor cero en $x=0$. En ese caso $V_n=W_n$ y el error del primer paso es cero.

### 4.2. Contracciones sobre matrices y grupos

Para cada $t\ge0$, el multiplicador de la tabla
$$
           l\bmod Q\ \longmapsto\ \operatorname{den}(l/Q)^{-t}
$$
es la transformada de una probabilidad $\nu_{Q,t}$ en el grupo cíclico, donde la transformada de una medida usa suma sin divisor. Para $Q=p^m$ se toma la combinación de las uniformes sobre los múltiplos de $p^i$ con coeficientes $\beta^i-\beta^{i+1}$ para $0\le i<m$ y $\beta^m$ para $i=m$, $\beta=p^{-t}$. La transformada de cada uniforme es el indicador de que el orden divide $p^i$. Para $Q$ general se toma el producto en las coordenadas del resto chino. Esto incluye $Q=1$ y, si $Q\mid L$, la proyección de $\nu_{L,t}$ a $\mathbb Z/Q$ es $\nu_{Q,t}$ por unicidad de la transformada.

Más aún, la tabla $\operatorname{den}(\lambda+l/Q)^{-t}$ es la transformada de una medida compleja dominada en módulo por $\nu_{Q,t}$, con el **mismo mayorante para todas las portadoras racionales** $\lambda$. Basta tomar $L$ múltiplo común de $Q$ y del denominador de $\lambda$ y proyectar $e(-\lambda x)\nu_{L,t}(x)$. De (11) se obtiene que los núcleos correspondientes a $P_n$ en cada malla tienen el mayorante común de masa $\le C_\epsilon$
$$
                       \rho_Q=\sum_j |a_{n,j}|\nu_{Q,t_{n,j}} .           \tag{12}
$$
En la prueba 1 el aproximante tiene salida de módulo a lo sumo $C_\epsilon$. Paga $C_\epsilon\sqrt h$ en los sitios de prueba. Por Parseval (9) da el resto de la cota.

En la prueba 2 se elige $L$ múltiplo de todos los denominadores. Multiplicar entrada a entrada por $\operatorname{den}(\xi_i-\zeta_j)^{-t}$ es promediar
$$
 X\ \longmapsto\
     \operatorname{diag}(e(-x\xi_i))\,X\,
     \operatorname{diag}(e(x\zeta_j))
$$
contra $\nu_{L,t}(x)$. Ambos factores son unitarios. Para $P_n$ la norma de operador de la salida es a lo sumo $C_\epsilon$. Con rango $\le hd$ se paga $C_\epsilon\sqrt h$ en norma de traza dos normalizada. El error de (9) cuesta $\le\omega/2+\epsilon$ por el producto de Schur en esa misma norma dos, ya que $\|X\|_{2,d}\le1$. Esto da la cota superior tras (2) y $\epsilon\downarrow0$. No se deduce una norma acotada en un exponente fijo mayor que dos.

### 4.3. Pasar de las tablas a los picos del intervalo

En lo que sigue, la diferencia del símbolo de (3) con el de $V_n$, calculado hasta $n^{b'}$, tiene supremo a lo sumo $(\omega+\epsilon)(1+o(1))/2$ por (6) con $b'$ y (10). Se paga este error **una sola vez globalmente**, incluso en la prueba 5. Llamo $m^V$ al nuevo símbolo.

Para $Q\le n^\eta$ y $\xi\in\mathbb T$, elijo la fracción del listado hasta $n^{b'}$ más cercana a $\xi$ al identificar múltiplos de $1/Q$. Se ajusta esa fracción añadiendo un múltiplo de $1/Q$, obteniendo una racional $\lambda$ con $\|\delta'\|_{\mathbb T}\le1/(2Q)$, $\delta'=\xi-\lambda$. En un empate se usa un orden fijo. Se obtiene, **simultáneamente** para los $l\bmod Q$,
$$
    m^V(\xi+l/Q)=F_N(\delta') V_n(\operatorname{den}(\lambda+l/Q))
                  +O((Q n^{2b'}/N)^2).                                  \tag{13}
$$
En efecto, en el círculo de longitud $1/Q$ dos clases distintas tienen separación $\ge1/(Q n^{2b'})$ por diferencia de fracciones. Los centros de otras clases distan de la frecuencia al menos la mitad de esa cota. Los de la clase más próxima distintos de $\lambda+l/Q$ distan al menos $1/(2Q)$. Si se omite $\lambda+l/Q$ del listado, el coeficiente $V_n$ es cero. Se cobra el primer centro restante por la distancia anterior y los demás como en (6). Todos los errores de (13) son $o(1)$ uniformemente ya que $\eta+2b'<\alpha$.

En la prueba 3, fijar un índice común de fila y otro de columna muestra que las dos listas, por separado, están en trasladados de la malla de paso $1/Q$. Todas las diferencias son $\xi+(r_i-s_j)/Q$. Para el primer término de (13) se puede usar el argumento de la prueba 2 con $\lambda+r_i/Q$ y $s_j/Q$, pues $0\le F_N(\delta')\le1$. El error de la aproximación por $P_n$ cuesta $\le\epsilon/2$ por (11).

En la prueba 4, la aplicación de $T_n$ en $J$ solo consulta el interior de $I$. Para $V_n$ se modula la salida de la tabla $m^V(\xi+l/Q)$ sobre $f_0$, como se ve desarrollando su serie finita. Al aproximar el primer miembro de (13) por $F_N(\delta')P_n(\operatorname{den}(\lambda+l/Q))$ se obtiene un error de norma dos normalizada en el grupo $\le\epsilon/2+o(1)$. En $J$ el coste se multiplica a lo sumo por $(1+Q/n)^{1/2}$. La parte aproximada está acotada punto a punto por $C_\epsilon$ por (12). Como antes, cuesta $C_\epsilon\sqrt h$.

### 4.4. Objetivo por tramos y una sola pérdida global

Para completar la prueba 5 fijo primero $Q$. Sobre cada malla $\xi+l/Q$, $0\le \xi<1/Q$, sustituyo $m^V$ por el aproximante del párrafo anterior. La elección de $\lambda$ es medible por la regla de empates. El error en norma dos de la operación en $\mathbb Z$ es $\le\epsilon/2+o(1)$ por Parseval. Escribo $R_Q$ para el operador aproximado.

Defino $V_g(y)=(\sum_z |g(y+Qz)|^2)^{1/2}$ para $0\le y<Q$. Por (12),
$$
                    V_{R_Qg}\le \rho_Q * V_g .                         \tag{14}
$$
Para verlo se desarrolla cada sucesión $g(y+Qz)$ en la variable $z$, multiplicando además por $e(-y\theta/Q)$. A cada $\theta\in[0,1)$ la transformada en $y$ de este vector tiene componentes $\widehat g((\theta+l)/Q)$. La operación sobre el vector es convolución con un núcleo dominado por $\rho_Q$ en cada $\theta$. Por la desigualdad triangular en norma dos de $\theta$ y Parseval en $z$ se obtiene (14). Se justifica primero con soporte finito y luego por densidad.

En cada tramo $I_l$ de la prueba 5 se corta la entrada al intervalo ampliado en $N$ sitios a cada lado, de longitud $M_l=|I_l|+2N$. La operación de $m^V$ no necesita datos exteriores, pues su radio es $N-1$. El operador aproximado se aplica a la entrada ya cortada. Por (14), en el tramo $l$ la norma $\ell^2$ de su salida sobre $E$ sin dividir es $\le C_\epsilon\sqrt{|B_l|(1+M_l/Q_l)}$. El error allí es $\le(\epsilon/2+o(1))\sqrt{M_l}$. Como $M_l\le3|I_l|$, al reunir las cotas por suma de cuadrados y aplicar la desigualdad triangular se obtiene
$$
 \|T_n f\|_{2,E}
    \le (\omega+\epsilon)(1+o(1))/2
             +\sqrt3\,(\epsilon/2+o(1))
             + C_\epsilon\sqrt{(3+n^\eta/N)h}.
$$
Se aplica (2) y se envía $\epsilon$ a cero. Esto completa la cota superior de (4). Las pruebas 3–5 no permiten enviar $\eta$ hasta el exponente de los primos de $A$ sin verificar la restricción de §2.

## 5. Una entrada con concentración igual a la mitad del salto

### 5.1. El código y la malla de denominadores

Si $\omega=0$ la cota inferior es automática. Si $\omega>0$, por diagonalización en (1) se toma una subsucesión con enteros
$$
     2\le q<q',\qquad q\longrightarrow\infty,\qquad
     \log q'/\log q\longrightarrow1,\qquad
                W_n(q)-W_n(q')\longrightarrow\omega .                  \tag{15}
$$
Puede elegirse $q\le n^b$ porque la diferencia es positiva, y $q$ tiende a infinito ya que ningún par fijo distinto satisface las condiciones con $\delta\downarrow0$. En la versión con límite inferior basta una caída de al menos $a-o(1)$ en cada tamaño, bajo la misma condición de escala y con $q\to\infty$.

Fijo primero $r\ge2$ y $k=2^r-1$. Elijo la escala
$$
            R=\max\{\log(2q),(q'/q)^4\}=q^{o(1)},\qquad R\to\infty .
$$
Tomo $k$ primos distintos $p_i\in[R,R^{11/10}]$ para $1\le i\le k$. Existen por la cuenta de masas de §3.3 cuando $n$ es suficientemente grande para $k$ fijo. No son las etiquetas de $A,C$. Sean
$$
          M=\prod_{i=1}^k p_i^2=q^{o(1)},\qquad
          B=L M,\qquad q R^{8/5}\le B< 2 q R^{8/5},
$$
con $L$ una potencia de dos. Esta elección es posible y $L\to\infty$. Pongo $B_i=B/p_i^2$. Se tiene
$$
          B_i\le 2q R^{-2/5}<q,\qquad
          p_i B_i\ge q R^{1/2}> q',\qquad B\le n^{b+o(1)} .             \tag{16}
$$
Basta por tanto provocar una variación del denominador de $B_i$ a $p_i B_i$. Incluso con $k$ muy grande, pero fijo antes del límite en $n$, se cruza la caída completa en cada una de las $k$ coordenadas.

Para $x\bmod M$ uniforme, escribo
$$
     x=y_i+p_i z_i\bmod p_i^2,\qquad 0\le y_i,z_i<p_i .
$$
Todos los $2k$ dígitos son independientes y uniformes en sus respectivos alfabetos por el resto chino. Extraigo de $y_i$ el bit $b_i=1_{y_i<p_i/2}$ y de $z_i$ un signo $\sigma_i$ con $(p_i-1)/2$ valores positivos, otros tantos negativos y uno cero. Así $\mathbb E\sigma_i=0$, $\mathbb E\sigma_i^2=1-1/p_i$. Los bits tienden conjuntamente a bits independientes justos para $k$ fijo.

Enumero por $h_1,\ldots,h_k$ los vectores no nulos del espacio binario $\mathbb F_2^r$. La partición en síndromes del código de Hamming es
$$
          S(x)=\sum_i b_i h_i,\qquad
          E=\{S=0\},\qquad f_i=1_{\{S=h_i\}} .
$$
Las sumas son en $\mathbb F_2^r$. Los $h_i$ incluyen una base, de modo que cada síndrome tiene probabilidad límite $2^{-r}=1/(k+1)$. Fuera de $E$ hay exactamente un $f_i$ igual a uno. Si $x\in E$, al cambiar solo el bit $i$ se llega al síndrome $h_i$. Denotando por $\mathbb E_i$ la media en $y_i$ con el resto fijado se tiene, **a la vez en todo $E$**,
$$
                     \mathbb E_i f_i=\frac12+O(1/p_i).                  \tag{17}
$$

### 5.2. La acción exacta sobre las frecuencias

Escribo $\chi_i=\prod_{j\ne i}\sigma_j$, $f_0=\sum_i \chi_i f_i$. Se tiene $|f_0|\le1$ y $f_0=0$ sobre $E$. En la prueba 1 uso período $M$ y portadora $\lambda=1/L$. Afirmo que la salida de esta tabla es
$$
       Y=\sum_i\chi_i\big[
              W_n(p_i B_i) f_i+
                   (W_n(B_i)-W_n(p_i B_i))\mathbb E_i f_i\big].          \tag{18}
$$
En la coordenada $j\ne i$, para todo valor de $y_j$ la entrada $\chi_i f_i$ promedia cero en $z_j$. Se anulan todos los caracteres de orden divisor de $p_j$, pues esos caracteres no dependen de $z_j$. Los únicos órdenes restantes son $p_j^2$. En la coordenada $i$ la función no depende de $z_i$, y sus componentes tienen orden uno o $p_i$ según se tome $\mathbb E_i f_i$ o la diferencia. En la tabla modulada se añade a todas las frecuencias una fracción de orden $L$, coprimo con $M$. El orden total es por tanto $B_i$ o $p_i B_i$, lo que da (18). No se asigna un valor especial al caso de varios armónicos con el mismo orden.

En $E$ el primer término desaparece. Condicionadas las $y_i$, las variables $\chi_i$ son ortogonales dos a dos, ya que cada producto con índices distintos lleva un signo independiente de media cero a la primera potencia. Sus segundos momentos son $\prod_{j\ne i}(1-1/p_j)=1+o(1)$ para $k$ fijo. Por (15)–(17) y monotonía,
$$
      \liminf \mathbb E\,1_E |Y|^2
             \ \ge\ \frac{1}{k+1}\cdot\frac{k\omega^2}4                 \tag{19}
$$
a lo largo de la subsucesión. Con una caída de tamaño $a$ en la variante inferior se sustituye $\omega$ por $a$. La cota es compatible con los dos órdenes límite porque primero se fija $h>0$, se toma cualquier $r$ tal que $1/(k+1)<h$, después se hace crecer $n$ y finalmente se permite $r$ arbitrariamente grande.

Para una entrada **real sin portadora** de período $B$ añado el signo $c(x)$ que vale uno en la primera mitad de los residuos módulo $L$ y menos uno en la segunda mitad. Por el cambio de signo al sumar $L/2$, solo aparecen caracteres de orden $L$ en esa coordenada. La entrada $c f_0$ da exactamente $cY$. La forma matricial real de la prueba 2 se alcanza también. Basta realificar las matrices complejas de §3.1, duplicando las listas de frecuencias para las dos copias y usando los bloques
$$
                    \begin{pmatrix}\Re X&-\Im X\\
                                    \Im X&\Re X\end{pmatrix}
$$
y análogamente para la proyección. Los multiplicadores son reales. Se conservan la norma de operador, la norma dos normalizada y la proporción de rango.

### 5.3. Un intervalo auténtico y una malla corta

Para toda fracción racional $\theta$ de denominador divisor de $B$ en §5.1,
$$
                 m_n(\theta)=W_n(\operatorname{den}(\theta))+o(1)       \tag{20}
$$
uniformemente. Si su denominador excede de $n^b$, el término de la derecha antes del error es cero. Frente a los centros distintos de ella la separación es al menos $1/(B n^b)$. Para el resto de centros se usa la argumentación de (6). El coste $O((B n^b/N)^2+(n^{2b}/N)^2)$ tiende a cero por (16), incluso si no hay pico en $\theta$.

En la prueba 3 tomo la malla $i/M$ en las columnas y $1/L+i/M$ en las filas. El tamaño $M=n^{o(1)}$ cabe en el presupuesto $n^\eta$. La comparación (20) cuesta $o(1)$ en norma dos normalizada del producto de Schur, por lo que las matrices circulantes de (18) y §3.1 dan la cota inferior.

En la prueba 4 se toma $e(x/L) f_0(x)$ en $I$, con el período modulador $M$. En $J$ no hay efecto del truncamiento a $I$. Aplicar (20) y Parseval en el período muestra que la salida en $J$ es $e(x/L)Y(x)+o_{L^2}(1)$, con divisor $n$ porque cada residuo de $M$ se visita a lo sumo $n/M+1$ veces. El conjunto de prueba son los sitios de $J$ en las clases de $E$ módulo $M$. Cada clase aporta $|J|/M+O(1)$ sitios, con $|J|/n\to1$, $M/n\to0$. Se obtiene (19) y vale también la restricción de la prueba 5 con un solo tramo.

Para la prueba 5 con entrada real uso $c f_0$ en $I$ y calculo el error en el período $B=o(n)$, manteniendo el período $M$ para $E$. El cálculo anterior da la misma cota. Se puede rellenar con unos todos los ceros de la entrada para tener valores $\pm1$. Su proporción en $I$ es a lo sumo
$$
                   1/(k+1)+o(1)+\sum_i 1/p_i ,
$$
pues fuera de $E$ solo se anula la entrada si algún signo se anula. En norma dos el coste en la salida es a lo sumo $(1+o(1))(1/(k+1)+o(1))^{1/2}$ por (6). Al hacer crecer $k$ después del límite en $n$ no afecta a la conclusión. Pasar de esa entrada a la indicadora de sus unos divide por dos la norma límite, por el cálculo de §3.2. Esto completa (4) y (5).

Es importante que la tabla modulada use el mismo denominador de portadora para todos los términos. La anchura relativa de la zona de transición decide si se puede atravesar de una sola vez en cada coordenada con $\log M=o(\log n)$. La prueba no asigna un signo diferente en cada uno de los picos del filtro.

## 6. Perfiles fijos y muchas condiciones de residuos simultáneas

### 6.1. Oscilaciones y saltos de ambos signos

Supongo ahora $W_n(q)=F(\log q/\log n)$, con $F:[0,\infty)\to[0,1]$ continua por la derecha y con límites por la izquierda para todo $t>0$, nula para $t>b$. No exijo monotonía. En (4) y (5) vale la misma conclusión reemplazando $\omega$ por
$$
                       \omega_F=\sup_{t>0}|F(t)-F(t-)|.                \tag{21}
$$
La minoración vale incluso en límite inferior.

En efecto, para cada $\epsilon>0$ existe una función escalonada finita $G$, constante en intervalos semiabiertos por la derecha y nula para $t\ge b$, con $\|F-G\|_\infty\le\epsilon$. Para verlo, a cada $x$ le corresponde un semientorno derecho de oscilación $\le\epsilon$ y, salvo en cero, otro izquierdo que no incluye $x$ con la misma cota. Se pueden encadenar hasta $b$ en finitos pasos. Si el supremo alcanzable con particiones finitas es positivo, el semientorno izquierdo del supremo permite alcanzar el mismo supremo, y el derecho permite avanzar si es menor que $b$. La continuidad a derecha da $F(b)=0$. Se toman los valores al inicio de cada intervalo. Cada salto de $G$ mide a lo sumo $\omega_F+2\epsilon$.

Fijado $b'>b$ como en §4.1, extiendo $G$ por la izquierda de cero con su valor inicial y suavizo cada salto mediante una convolución real en la variable $t$ con una probabilidad par de soporte tan corto que ni dos transiciones se toquen ni se extiendan hasta cero o $b'$. Se puede tomar suave con todas las derivadas, como precisaré abajo. Llamo $V$ al resultado. Por la simetría, en cada punto se toma como máximo media masa del otro lado de un solo salto. Así
$$
         \|V-F\|_\infty\le\omega_F/2+2\epsilon,\quad
                       0\le V\le1,\quad V=0\text{ en }[b',\infty).
                                                                         \tag{22}
$$
Ahora se usa (22) como en (10) y se aproxima $V(-\log x)$ uniformemente por un polinomio como al final de §4.1. Esto prueba las cotas superiores de (4) para las cinco pruebas.

Dado un salto en $t>0$, en lugar de (15) tomo $q=\lfloor n^t\exp(-\sqrt{\log n})\rfloor$, $q'=\lceil n^t\exp(\sqrt{\log n})\rceil$. Por (16) los exponentes de $B_i$ y de $p_i B_i$ se acercan a $t$ por la izquierda y por la derecha respectivamente. Así en (18) las diferencias de pesos tienden a $F(t-)-F(t)$. La estimación (19) usa el cuadrado de este valor. Sirve sin cambios (20). El supremo sobre los saltos y las cotas de §3.2 prueban lo afirmado. En particular una banda abrupta de denominadores con dos extremos da la misma concentración máxima que con un único extremo. Para perfiles con valores arbitrarios en los puntos de discontinuidad no se afirma (21).

### 6.2. Distintos períodos en un mismo tramo

En la prueba 5 de §2.2 permito ahora para cada $I_l$ una colección finita de parejas $(Q,B)$ con $B\subset\mathbb Z/Q$, reemplazando la condición por
$$
 E\cap I_l\subseteq\bigcup_{(Q,B)\ {\rm en}\ l}\{x:x\bmod Q\in B\},
   \qquad \sum_l |I_l|\sum_{(Q,B)\ {\rm en}\ l}|B|/Q\le hn .             \tag{23}
$$
Además de $Q\le n^\eta$ exijo de cada período
$$
       \sum_{p^a\parallel Q}
          \left(\frac{a\log p}{\log n}\right)^\gamma\le C               \tag{24}
$$
para dos constantes arbitrarias $0<\gamma<1$ y $C>0$. Aquí $p^a\parallel Q$ significa que el exponente exacto del primo $p$ es $a>0$. Por ejemplo se admiten todas las potencias de primos si $C\ge\eta^\gamma$, y también todos los productos con un número acotado de primos distintos al aumentar $C$. Ni el número de parejas ni el mínimo común múltiplo tienen otra restricción.

**Afirmación.** En esta ampliación de la prueba 5 sigue valiendo exactamente
$$
                             U=\omega_F/2.                             \tag{25}
$$
La minoración del §6.1 se conserva, ya que el único período $M$ usado allí para el conjunto de prueba tiene $k$ factores primos distintos, con $k$ fijo en el límite en $n$, y $\log M=o(\log n)$. Para la mayoración doy los detalles, porque no se puede multiplicar un error uniforme $o(1)$ por el número de períodos.

### 6.3. Un mayorante común exacto

Elijo $1<r<1/\gamma$. Se puede tomar $V$ en (22) con
$$
                \|V^{(s)}\|_\infty\le C_0 C_1^s(s!)^r
                      \qquad(s\ge0),                                   \tag{26}
$$
con constantes que dependen del suavizado. En detalle, sea $m$ un entero con $1+1/m\le r$. Para $\phi(t)=\exp(-t^{-m})$ en $t>0$ y cero en $t\le0$, en el círculo complejo de radio $c_m t$ centrado en $t>0$, se tiene $\Re z^{-m}\ge t^{-m}/2$ si $c_m>0$ es suficientemente pequeño. La fórmula de Cauchy da
$$
 |\phi^{(s)}(t)|\le s!(c_m t)^{-s}\exp(-t^{-m}/2).
$$
Cada derivada tiende a cero en cero, con lo que la extensión es suave. Maximizando en $t$ y usando $s!\ge(s/e)^s$ por integración de $\log x$ se obtiene (26). Por la regla de Leibniz también el producto $\phi(1+t)\phi(1-t)$ cumple esa cota, con nuevas constantes, pues $i!(s-i)!\le s!$. Este producto normalizado y reescalado proporciona la densidad par usada en (22). Su convolución con $G$ cumple (26) tomando la norma integral de cada derivada del núcleo.

Fijo $Q$ y escribo las coordenadas del resto chino como grupos de orden $p_i^{a_i}$, $1\le i\le d$. En la malla de paso $1/Q$ con portadora racional $\lambda$, considero la tabla
$$
                l\bmod Q\ \longmapsto\
                  V\left(\frac{\log\operatorname{den}(\lambda+l/Q)}
                                  {\log n}\right).                       \tag{27}
$$
Descompongo la portadora en sus componentes de orden potencia de primo, lo que se hace por el resto chino en un múltiplo común de los denominadores. Si su componente $p_i$ tiene orden mayor que $p_i^{a_i}$, sumar cualquier elemento de orden divisor de $p_i^{a_i}$ no cambia ese orden mayor. Es una coordenada inactiva. En cada otra coordenada el efecto de la portadora es trasladar el carácter por un carácter fijo. El resto de los órdenes contribuye un factor fijo. El argumento de $V$ es entonces
$$
                   t_0+\sum_{i\text{ activa}} j_i u_i,\qquad
 u_i=\log p_i/\log n,\quad 0\le j_i\le a_i,
$$
donde el carácter trasladado en la coordenada $i$ tiene orden $p_i^{j_i}$.

En cada coordenada uso la identidad para una tabla cualquiera $v$
$$
   v(j)=v(a_i)+\sum_{b_i=0}^{a_i-1}(v(b_i)-v(b_i+1))1_{j\le b_i}.
$$
Iterando en las activas se obtienen diferencias mixtas en conjuntos $S$ de coordenadas, con las demás evaluadas en sus extremos superiores. La magnitud de cada coeficiente para un vector $(b_i)_{i\in S}$ es a lo sumo
$\|V^{(|S|)}\|_\infty\prod_{i\in S}u_i$, por integración repetida de la derivada. El núcleo inverso de cada indicador es la probabilidad uniforme sobre los múltiplos de $p_i^{b_i}$ en la coordenada espacial correspondiente, multiplicada por un carácter de módulo uno por la traslación. En las coordenadas no usadas el núcleo es la masa puntual en cero. Luego el núcleo de (27) está dominado por una medida positiva $\rho_Q$ **independiente de $\lambda$**, sumando esos productos de probabilidades sin modulación con las cotas de coeficientes, para todos los subconjuntos incluso si se vuelven inactivos. Su masa es a lo sumo
$$
 \sum_{S\subseteq[1,d]}
    \|V^{(|S|)}\|_\infty\prod_{i\in S} a_i u_i
 \le C_0\sum_{s\ge0} C_1^s(s!)^r
                  \left(\frac{C^s}{s!}\right)^{1/\gamma}<\infty.         \tag{28}
$$
En efecto, elevar a $\gamma$ la suma de los productos no negativos de $s$ factores cuesta a lo sumo la suma de las potencias $\gamma$. Esta es a lo sumo $(\sum_i(a_iu_i)^\gamma)^s/s!$. Para la convergencia uso $r<1/\gamma$. Esto incluye $Q=1$ por el producto vacío.

### 6.4. Un solo recorte para todos los períodos

Tomo el símbolo $m^V$ del §4.3 con los pesos $V(\log q/\log n)$ hasta $n^{b'}$. En cada pico con centro $\lambda$ conservo solo $\|\theta-\lambda\|_{\mathbb T}<n^{-\eta-2b'}/4$, usando **el mismo ancho para todos los períodos**. Llamo $m^*$ al resultado. Por el recuento de (6) desde el segundo pico, y para el primero por la cola de $F_N$, se tiene
$$
                   \|m^*-m^V\|_\infty\ll n^{2(\eta+2b'-\alpha)}
                                    =o(1).                              \tag{29}
$$
Para todo $Q\le n^\eta$, las diferencias de centros de clases distintas módulo $1/Q$ distan de $Q^{-1}\mathbb Z$ al menos $1/(Q n^{2b'})$. Por ello cada malla $\xi+l/Q$ del §4.3 o bien da cero en todas las entradas de $m^*$ o bien, eligiendo $\lambda$ con el ajuste de (13), da **exactamente** la tabla (27) por un único escalar $F_N(\xi-\lambda)\in[0,1]$. En particular se incluyen con valor cero los denominadores fuera del soporte de $V$. La operación $T^*$ de símbolo $m^*$, donde la estrella indica recorte y no adjunción, satisface (14) simultáneamente para cada $Q$ con (24), con el mayorante de (28).

En cada tramo se corta primero la entrada al intervalo ampliado del §4.4. La operación $m^V$ admite este paso y (29) cuesta $o(1)$ en norma normalizada tras sumar los cuadrados sobre **tramos**, porque $\sum_l M_l\le3n$. Solo entonces estimo la salida recortada sobre la unión por suma de sus energías para cada pareja $(Q,B)$. La cota (14) da en total a lo sumo
$$
 \frac{C_2^2}{n}\sum_l\sum_{(Q,B)\ {\rm en}\ l}|B|(1+M_l/Q)
                 \le C_2^2(3+n^\eta/N)h ,
$$
donde $C_2$ es el segundo miembro de (28). El error de (22) se había pagado una sola vez en el intervalo entero. Primero se hace tender $h$ a cero tras el límite superior en $n$, después $\epsilon$ a cero. Esto prueba (25).

Este argumento no permite sustituir (24) por la suma de primeras potencias, ni el coste de (23) por la densidad de la unión sin contar multiplicidades. Tampoco alcanza por sí mismo los períodos del tamaño de los primos de $A$ en §3.3, ya que $\eta<\alpha-2b<1-2/e<1/e$.

## 7. Alcance, siguiente ensayo y reproducción

**Alcance.** En el modelo de tablas exactas el resultado se aplica a todos los órdenes de grupo y matrices de tamaños arbitrarios. En el intervalo (4), (5) y (25) distinguen el tamaño de la malla, la restricción a entradas moduladas y la estructura del conjunto de prueba. En particular la hipótesis de una constante fija en un exponente mayor que dos, descartada en [B-278](../todos_denominadores/alcance.md), es mucho más exigente que estas cinco pruebas. En el extremo libre solo se ha demostrado una clasificación completa cuando $\omega=1$ o $\omega_F=1$. La afirmación para $\omega=0$ de (4) en el intervalo con objetivo periódico por tramos es el caso de período corto de [B-279](../operador_suave/informe.md) para el perfil fijo continuo. Lo nuevo en esa prueba es el valor exacto para saltos y perfiles variables y en (25) el control simultáneo por muchos períodos. El ejemplo ideal con caída unitaria concentra la cuarta parte de la energía de referencia $n$ y no corresponde a una configuración de las clases de §3.3.

En el caso particular de $D_A$ de §3.3 se puede ver directamente el límite de este tipo de objetivos. Para todo $Q\le n^\eta$ y $B$ como en (23), como $\eta<1/e<u$, las clases de $A$ son coprimas con $Q$. Para dos etiquetas distintas el coste de sus cruces en $B$ sobre un tramo $I_l$ es a lo sumo $|B|(|I_l|/(Qpp')+1)$. Hay una cota análoga para las simples. Al sumar
$$
      \frac1n\sum_{x\in E} D_A(x)^2
            \le (s_A+s_A^2+O(n^{\eta+2v}/N))h .                         \tag{30}
$$
Se usan $|I_l|\ge N$ y $\eta+2v<\alpha$. No se necesita (24) para (30). Por tanto el conjunto que sostendría (8) no admite una cubierta de coste decreciente como en (23) ni para el grado aritmético por sí solo. Es esencial exigir en (25) entradas libres para apreciar la diferencia entre filtros. No he obtenido el margen fijo.

**Siguiente ensayo.** Para la prueba libre de matrices con $F$ continuo conviene buscar una obstrucción en mallas que no quepan en (13), comprobando si las diferencias de frecuencias próximas a fracciones racionales admiten simultáneamente dos alturas distantes en la escala logarítmica. Una prueba concreta es tomar una matriz ortogonal de signos divididos por $\sqrt d$, con $d$ fijo antes de hacer crecer $n$. Buscar $\xi_i,\zeta_j$ tales que $m_n(\xi_i-\zeta_j)$ esté a distancia $\le\epsilon$ de uno en los signos positivos y de cero en los negativos. Se probaría la obstrucción máxima para $d\to\infty$ y $\epsilon\to0$, pues el vector constante de norma uno en filas y columnas cobra al menos $1/2-1/(2\sqrt d)-\epsilon$ en norma dos normalizada tras proyectar a rango uno. Por (4) esto no puede lograrse con las alturas exactas cuando $\omega_F=0$. En la dirección del #688 la cota solo se necesita para las matrices circulantes y entradas de (8), por lo que un ejemplo libre dejaría esa parte por resolver.

**Procedencia.** Las referencias internas para el criterio, el caso suave de objetivo periódico y la obstrucción a la condición fuerte son B-270, B-279 y B-278. Los desarrollos §§3–6 reconstruyen el paso al intervalo y las hipótesis aritméticas necesarias. No se requiere ningún resultado del caso de frecuencias primas sin compuestos, B-273, ni se usa el criterio de B-285 como premisa. La partición en síndromes usa el código binario de Hamming. El suavizado en §6.3 es el argumento elemental para funciones de Gevrey. No intervienen supuestos nuevos sobre la distribución de los primos. Entrega de autor, a la espera de dictamen independiente. Sin cambio ni ejecución de Lean.

**Control finito.** El [programa](verificar.py) usa enteros y fracciones racionales. Para $p_i=3,5,7$ y $L=4$ comprueba (18) en las 44 100 posiciones del grupo. Para obtener por separado la acción espectral usa que el promedio $E_d$ en cada clase módulo $d\mid B$ conserva los caracteres de orden divisor de $d$. La proyección al orden exacto $d$ es $\sum_{j\mid d}\mu(d/j)E_j$ por inversión. Compara los cuadrados en los 12 600 sitios de $E$ con el cálculo condicionado. Ensaya un corte en $B/9$, su complemento, una banda y una tabla irregular de pesos enteros de cero a 28. La energía de la última tabla no tiene cota $1/4$, pues los pesos no se han dividido por 28. El modo negativo omite la diferencia de pesos de la primera coordenada en la predicción, conservando el filtro.

Se comprueban además los conteos de síndromes ideales con $r=2,\ldots,10$, el desarrollo de diferencias mixtas en 8 640 casos con $Q=360$ y los órdenes ausentes o presentes del recorte de (29) para denominadores hasta 13 y períodos hasta 11. Las pruebas finitas no demuestran las afirmaciones límite.

~~~text
CONTROL_OK Hamming (44100, 12600, ['856/8575', '856/8575', '856/8575', '112136/25725']) síndromes (1396052, 1023, '1023/4096') diferencias 8640 recorte (58, 11484, 7548)
VIOLATION: altura 0 0 36540 51240
~~~

Con Python 3.12.14 y Git 2.56.1, en la raíz de la copia aislada se ejecutaron los modos equivalentes a

~~~bash
for k in multiplicador_primos ventanas_farey todos_denominadores operador_suave cuadrado_uniforme ley_cotangente grado_frec
do
  f=research/packets/$k/verificar.py
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/grado_frec --allow-no-receipt --strict-warnings
~~~

En los programas los positivos devolvieron 0 y los negativos 10, con idéntica salida en los dos modos del intérprete. Pasaron los controles públicos y el de paquete sin recibo. Este último no valida la prueba matemática. Las fuentes y antecedentes de la ficha se cotejaron sin cambios con main local a4720f5d5a38638b6c25a0df90fcc58318cd8fca, versiones 104/13/208, sin remoto. Siguen sus SHA-256 y el del programa nuevo.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219  research/packets/ventanas_farey/alcance.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc  research/packets/todos_denominadores/alcance.md
3f0942e52353f1958ea71a02968033673fa831ffcc8e2f9bb7714a10956b0f2c  research/packets/operador_suave/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1  research/packets/cuadrado_uniforme/alcance.md
4ff8d487a1c80e26dc7b4b067b28f6e9a070d2690f1a4ef3f5f1c3612031127a  research/packets/ley_cotangente/informe.md
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9  research/packets/todos_denominadores/verificar.py
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7  research/packets/operador_suave/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
f216c227b524d8e3bc84dca4ded57ff542c7305b4749caa361a5bd2f44dc857b  research/packets/ley_cotangente/verificar.py
0f0430da0396ac37ff316b3578174c240d4f01d94aaf35d151b3cb03fd3a74ad  research/packets/grado_frec/verificar.py
~~~
