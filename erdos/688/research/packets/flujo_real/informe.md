# B-237 · A qué escala se distinguen los dos extremos de un salto

Codex, producción `flujo_real` para revisión independiente. Rama `r20/flujo_real`, base `0139d321a6a44bf2773953fadb14ae941e5618de`, copia `c976b2d268ed7c0bdfa193afcbcb95cf702e9c3b`, versiones 70/10/115. Reserva `3986efe1e3b192be8a27cc13c8d157fb5ed03817ceabd44c91a31b6a6d333884` del 26 de diciembre de 2026.

**Dictamen de autor.** El flujo conjunto solicitado en [B-231 §7.1](../marca_alta/informe.md) tiene mínimo $3/16+o(1)$ entre los cortes de masa central en toda hipotética sucesión con $w\to0$. Se alcanza asintóticamente ya con prefijos. Doy una prueba aritmética que prescinde de (19c) de B-227. La aportación principal mide algo más exigente. Después de ver **la posición exacta del segundo extremo**, se permite elegir una unión diferente de intervalos para detectar el primero. Hay mezcla incluso con $n^{1-2v+o(1)}$ intervalos y sin velocidad supuesta para $w\to0$. A resolución más fina, los saltos impuestos por las clases permiten una detección casi perfecta en la banda de B-231. Cuantifico la transición en función del grado y, en un régimen adicional, obtengo su perfil exacto.

Estas son restricciones sobre las asignaciones. No se construye una sucesión aritmética con $w\to0$ ni se excluye su existencia. En particular sigue abierta la mejora de $1/e$ para Erdős 688.

**Ensayo y refutación.** Empecé por los prefijos de masa intermedia. Contar solo que el recorte de B-231 conserva al menos media masa de parejas en el límite no controla el flujo. En una tabla producto con dos mitades de sitios y dos mitades de etiquetas, borrar las dos casillas discordantes conserva media masa y anula el flujo tras renormalizar. La tabla solo ilustra ese recuento. Busqué primero una cota para las medias por etiqueta y después una ley para muchas ventanas de posición. Una posible refutación de esta última consiste en usar, para cada llegada, todas las tiras que aún puede visitar la salida. El criterio de parada era separar cuantitativamente los dos regímenes con un argumento sobre las progresiones verdaderas.

## 1. Enunciados

Fijo $1/3<u<v<1/2$, $\omega=\min(3u-1,1-2v)$ y $0<\theta\le\omega/1000$. Tanto los exponentes como $\theta$ son constantes. En la ficha se toma la igualdad para $\theta$. Sean $I=[1,n]\cap\mathbb Z$, $P=(n^u,n^v]\cap\mathbb P$. Cada $p\in P$ elige una clase con representante $1\le a_p\le p$. Escribo $I_p$ para su indicadora, $t_p=(x-a_p)/p$ en la fila y $j_p=t_p\bmod p$. Uso $\mathbb E=n^{-1}\sum_{x\in I}$, $D_S=\sum_{p\in S} I_p$, $s_S=\sum_{p\in S}1/p$, $D=D_P$, $s=s_P$, $s_0=\log(v/u)$ y $w=\mathbb E(D-1)_+$. Sean
$$
 E=\{D\ge2\},\qquad H\subset E,\qquad Z=\sum_{x\in H}D(x)^2\ge c n
$$
con $c>0$ fijo. No supongo cobertura ni independencia de las clases. El conjunto $H$ se puede escoger a partir de todas ellas.

Cada fila tiene una partición de los residuos en a lo sumo $K_p=\lfloor n^{1-\theta}/p^2\rfloor$ intervalos cíclicos no vacíos. La etiqueta $i=(p,J)$ se activa cuando $I_i=I_p1_{j_p\in J}=1$. Se admiten particiones elegidas al final. Para la **cota inferior de detección** exijo las $K_p$ celdas iguales salvo redondeo de B-231, o más generalmente $|J|\le C p/K_p$ en los primos usados por el detector.

El sitio inicial $X$ tiene ley $\mu(x)=1_H(x)D(x)^2/Z$. Se elige uniformemente una de sus $D(x)$ etiquetas activas, denotada por $i$. Dada esa etiqueta, $Y$ es una segunda muestra independiente de la misma ley condicional que $X$. Con $m_i$ la ley de la etiqueta y $\alpha_i$ su peso de referencia,
$$
 \Pr(X=x,i)=\frac{1_H(x)D(x) I_i(x)}{Z},\qquad
 m_i=\sum_x\Pr(X=x,i),\qquad \alpha_i=\frac{|J|}{s p^2}.
$$
En particular, $Y$ tiene ley $\mu$ y las trayectorias activas $x,i,y$ tienen peso $D(x)D(y)/(Z^2 m_i)$. Se ignoran las etiquetas con $m_i=0$ al condicionar en ellas. Los pasos de vuelta al mismo sitio están incluidos.

### 1.1. El corte común

Para $U\subset H$, $z=\mu(U)$ y $a_i'=\Pr(X\in U\mid i)$ se cumple
$$
 F(U):=\Pr(X\in U,Y\notin U)=\sum_i m_i a_i'(1-a_i')
      =z(1-z)-\operatorname{Var}_m(a').
 \tag{1}
$$
La probabilidad de salir condicionada a empezar en $U$ es $F(U)/z$ si $z>0$. Fijo $0<\epsilon<\theta/2$ y pongo $\rho=w+n^{-\theta+\epsilon}$. Uniformemente en **todos** los subconjuntos,
$$
 \boxed{0\le z(1-z)-F(U)\ll \sqrt{\rho}.} \tag{2}
$$
Las constantes pueden depender de $u,v,\theta,\epsilon,c$ y de $C$ cuando se suponga la cota de tamaño de celda.

Para recuperar el recorte de la ficha se usa
$$
 s=s_0+O(1/\log n),\quad
 \mathbb E D(D-1)=s^2+O(n^{2v-1}+n^{-u}),\qquad \mathbb E D^2\ll1. \tag{3}
$$
En efecto, cada clase tiene $n/p+O(1)$ términos y cada pareja distinta $n/(pq)+O(1)$ por el resto chino. Se quita $\sum p^{-2}\le n^{-u}s$. Para la masa basta el cálculo de [B-231 §1.2](../marca_alta/informe.md). Cada potencia prima en $(l,2l]$ aporta al menos el logaritmo de su primo al logaritmo de $\binom{2l}l$, contando las valoraciones por diferencias de suelos. La suma diádica da $\sum_{p^j\le x}\log p=O(x)$ y $\pi(x)\ll x/\log x$. En el logaritmo de $\lfloor x\rfloor!$ se pueden quitar los suelos a coste $O(x)$ y retirar las potencias superiores por convergencia de $\sum_{d\ge2}\log(d)/(d(d-1))$. Comparar con la integral de $\log t$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. Por sumación parcial sigue la fórmula de masa, válida también con extremos fijos positivos hasta uno.

Por (3) se tiene $w>0$ eventualmente. A lo largo de una sucesión con $w\to0$ tomo
$$
 T=\max(12,\lceil s_0^2/(2w)\rceil),\qquad H=H_T=\{D\ge T\}.
$$
Fuera de $H$ se paga $\mathbb E1_{H^c}D(D-1)\le(T-1)w\le s_0^2/2$ eventualmente. Por tanto $Z/n\ge s_0^2/2-o(1)$ y se puede fijar $c=s_0^2/3$. Ahora $\max_x\mu(x)\le n^{2v}/Z=o(1)$. Al tomar el primer prefijo que alcance $1/4$ de masa se obtiene $z=1/4+o(1)$. Con (1)–(2) el mínimo de $F$ entre $1/4\le z\le3/4$ es $3/16+o(1)$, también restringiendo a prefijos. Un prefijo que alcance por primera vez la mitad tiene flujo $1/4+o(1)$.

En particular un corte con $F\le1/16$ y masa central obligaría a $w\gg1$ si $Z\ge cn$, pues habría varianza al menos $1/8$. La [revisión de B-231 §7](../../reviews/lectura_marcas/informe.md) ya explica cómo excluirlo bajo (19c) y $w\to0$. Las secciones 2 y 3 dan otra prueba para estos presupuestos de celdas. La ley de la sección siguiente pide un supremo dentro de la media sobre $Y$ y no se obtiene del control de un corte común.

### 1.2. Intervalos que pueden depender del destino

Para un entero $B\ge1$ sea $\mathcal A_B$ la familia de uniones de hasta $B$ intervalos enteros de $I$, incluido el vacío. Mido la ventaja
$$
 \mathcal D(B)=
 \mathbb E_{Y\sim\mu}\ \sup_{A\in\mathcal A_B}
 \left|\Pr(X\in A\mid Y)-\mu(A)\right|.
$$
La elección de $A$ puede depender de $Y$, de las clases, de $H$ y de las particiones. Para $u\le a\le b\le v$ escribo $s_{a,b}=\sum_{n^a<p\le n^b}1/p$ sobre primos. Entonces
$$
 \boxed{\mathcal D(B)\le
 \frac{s_{a,v}}s+O\!\left(\sqrt\rho+n^{-\theta/6}+
                       (\rho B n^{2a-1})^{1/3}\right).} \tag{4}
$$
Para la cota opuesta tomo $b>u$ fijo, la condición de tamaño de celda solo en $(n^a,n^b]$ y un número real $L\ge1$. Si $B\ge 6 L n^{1-2a}$, se tiene
$$
 \boxed{\mathcal D(B)\ge \frac{s_{a,b}}s\,\mu\{D\le L\}
     -O_b\!\left(\sqrt{w+n^{2v-1}}+L n^{2b-1+\theta}\right).} \tag{5}
$$
Estas dos estimaciones y (2) son incondicionales bajo las hipótesis finitas indicadas para todo $n$ suficientemente grande. Se demuestra (4) en §4 y (5) en §5. No se exige que el intervalo de exponentes $(a,b]$ tenga masa mínima. La notación $O_b$ permite dependencia adicional del extremo $b>u$.

En particular, para una partición común de la recta en $B$ intervalos, la distancia en variación total entre la ley de $(\text{intervalo de }X,Y)$ y el producto de sus marginales es a lo sumo $\mathcal D(B)$. En efecto, a cada $Y$ le corresponde la unión de los intervalos en que su masa condicional supera la marginal. En (4) se puede tomar $a=v$. Si $w\to0$ no se pide ninguna tasa para llegar a $B=n^{1-2v}$. Incluso con $B=n^{1-2v+o(1)}$ basta aplicar (4) para $a<v$ fijo y después dejar que $a$ suba a $v$.

La diferencia entre (2) y (4) se ve ya en las pruebas permitidas. En (2) hay un mismo $U$ para todos los puntos. En (4) se pueden usar, por ejemplo, ventanas sobre $X-Y$ adaptadas a $Y$. Al crecer $B$ hasta $n$ se obtiene la distancia en variación total entre la ley conjunta exacta y el producto. En §5 se dan escalas donde esa distancia se aproxima a uno aun cuando se cumple (2).

## 2. Media de los valores de las etiquetas en un sitio múltiple

Doy una prueba para los parámetros anteriores de la siguiente variante de [B-227 (19a)](../energia_espectral/informe.md). Para vectores reales $f_i$ de norma a lo sumo uno en cualquier dimensión finita y $\bar f=\sum_i\alpha_i f_i$ se tiene
$$
 \mathbb E 1_E\left\|\sum_i I_i(f_i-\bar f)\right\|^2
       \ll_\epsilon w+n^{-\theta+\epsilon}=\rho. \tag{6}
$$
La pérdida de una potencia arbitrariamente pequeña frente a las cotas logarítmicas de B-227 permite otra cuenta de las frecuencias. Se conservan el uso del paso $pq$, la retirada del complemento de $E$ y la suma ponderada de Schur. El §3 emplea una ventana de Fourier de soporte compacto, un cambio de variable en una malla finita y diferencias cuadráticas sobre un intervalo corto. No se usa la criba en el segundo denominador ni se suponen (19a), (19c) o (19f).

La consecuencia probabilística de (6) es
$$
 \mathbb E_\mu\left\|\frac{\sum_i I_i f_i}{D}-\bar f\right\|^2\ll \rho,
 \qquad \sum_i|m_i-\alpha_i|\ll\sqrt\rho. \tag{7}
$$
La primera desigualdad se obtiene multiplicando por $n/Z$ y restringiendo a $H$. La segunda se deduce con $f_i=\operatorname{sgn}(m_i-\alpha_i)$ y Cauchy. Con $f_i=a_i'$ de (1) se tiene
$$
 \operatorname{Cov}_{\mu}\!\left(1_U,
             D^{-1}\sum_i I_i a_i'\right)
  =\sum_i m_i(a_i')^2-z^2=\operatorname{Var}_m(a').
$$
Es la covarianza de B-231. Al restar la constante $\bar f$ en el segundo argumento, Cauchy y (7) dan (2).

### 2.1. Constantes por primo y error de la fila

Primero observo que para cualesquiera vectores $c_p$ de norma acotada con $\sum c_p/p=0$ se cumple
$$
 \mathbb E1_E\left\|\sum_p I_p c_p\right\|^2\ll w+n^{2v-1}. \tag{8}
$$
La diagonal cuesta $O(\mathbb E1_E D)=O(w)$. Los términos con primos distintos se anulan fuera de $E$. En el intervalo entero suman $-\sum_p\|c_p\|^2/p^2+O(|P|^2/n)$ por el resto chino. Esto cubre las medias de fila menos $\bar f$ en (6). Servirá también para sustituir $D$ por un múltiplo del grado de una subbanda.

Recuerdo el cálculo lineal de [B-152 (4)](../estructura_filas/informe.md). Para $N$ enteros consecutivos, primos $n^u<q\le Q$, clases $r_q$ libres, cualquier subfamilia y una frecuencia $\beta$ se tiene, con $e(t)=\exp(2\pi\mathrm i t)$,
$$
 \sum_q\left|\sum_t(1_{t\equiv r_q\bmod q}-1/q)e(\beta t)\right|
 \ll (N n^{-u}+Q)\log(2n),\qquad Q\le n. \tag{9}
$$
En cada bloque $Q_0<q\le2Q_0$ se abren las clases centradas en caracteres $h/q$, $1\le h<q$, de coeficientes de módulo $1/q$. La separación circular es al menos $1/(4Q_0^2)$. Desde $-\beta$ la más cercana cuesta a lo sumo $N/Q_0$ y al sumar las demás por orden de distancia se paga $O(Q_0\log(2n))$ por la suma geométrica. Basta sumar los bloques diádicos. Se puede aumentar $Q$ hasta el siguiente extremo diádico en el argumento.

### 2.2. Alisado de las máscaras

Escribo $M_p=n/p^2$, $T_p=\lfloor M_p\rfloor$. Entonces $M_p,p/M_p\ge n^\omega$. Para $l\ge1$ entero uso el núcleo
$$
 \Phi_l(y)=l^{-1}\left|\sum_{j=0}^{l-1}e(jy)\right|^2
       =\sum_{|h|<l}(1-|h|/l)e(hy).
$$
En la fila de $p$, $f_p(j)$ es el valor de su etiqueta y $b_p$ su media uniforme sobre la malla. Aliso $f_p$ por convolución con $\Phi_{T_p}$ en la malla con masa $1/p$ por punto. La función resultante $\psi_p$ conserva $b_p$ y tiene norma a lo sumo uno. Para $n$ grande, $2T_p<p$ y
$$
 \psi_p(j)-b_p=\sum_{1\le |h|<T_p}c_{ph} e(hj/p),\qquad
 c_{ph}=(1-|h|/T_p)\widehat f_p(h).
$$
En los coeficientes normalizo por la media y represento las frecuencias por $|h|\le p/2$. Uso la norma euclídea compleja en Fourier.

Para $1\le J\le p/2$ la suma de $\|\widehat f_p(h)\|^2$ en $|h|\ge J$ es $\ll K_p/J$. En efecto, una traslación de $l$ residuos cambia a lo sumo $lK_p$ valores. Por Parseval, al promediar el cuadrado de la diferencia sobre $1\le l\le\lceil p/J\rceil$, cada coeficiente de esa cola tiene multiplicador medio al menos uno, pues la suma de caracteres tiene módulo a lo sumo $p/(2|h|)$. Agrupar ahora en intervalos diádicos y usar $K_p/T_p\ll n^{-\theta}$ da, para $\eta_{ph}=n^{-\theta}+|h|/M_p$,
$$
 \sum_{1\le |h|<T_p}\eta_{ph}\|c_{ph}\|^2
     +\frac1p\sum_{j\bmod p}\|f_p(j)-\psi_p(j)\|^2
 \ll n^{-\theta}\log(2n). \tag{10}
$$
Para la segunda suma basta el multiplicador $\min(1,|h|/T_p)$ en los cuadrados de los coeficientes originales.

Fijo $\xi=\epsilon/20$ y divido $[u,v]$ en un número acotado de bloques de anchura $\le\xi$ en los exponentes. En un bloque $S$ dos primos difieren como máximo por un factor $n^\xi$. Pongo $g_p(j)=\|f_p(j)-\psi_p(j)\|^2$. La variación total cíclica de $f_p$ es $\le2K_p$ y la de su alisado no aumenta. Por la cota de norma, la de $g_p$ es a lo sumo $16K_p$. La suma de módulos de sus coeficientes de Fourier es $\ll K_p\log(2p)$, pues tomar una diferencia cíclica da $|\widehat g_p(h)|\ll K_p/|h|$ para $h\ne0$.

En la fila de $p$ los índices $t_p$ son $n/p+O(1)$ enteros consecutivos y el primo $q\ne p$ impone una clase módulo $q$. Por (9) con $Q=p n^\xi$ y el cálculo de las frecuencias de $g_p$,
$$
 p\,\mathbb E I_p D_S g_p(j_p)
 \ll n^{-\theta}\log(2n)
    +(n^{-u}+p^2 n^{-1+\xi})K_p\log^2(2n)
 \ll n^{-\theta+2\xi}.
$$
El primer término usa (10), contando cada residuo de $j_p$ a lo sumo $M_p+1$ veces, tanto para el propio primo como para las medias retiradas. Para el segundo se usa $n^{-u}M_p\le n^{-\omega}$. Por Cauchy puntual, el cuadrado de la suma de los errores $I_p(f_p-\psi_p)$ en el bloque tiene media $\ll n^{-\theta+2\xi}$ incluso sin recorte. La suma sobre bloques por Cauchy cuesta una constante fija.

## 3. Una cuenta finita de las frecuencias que se encuentran

Para $p\in P$ fijo, $h$ entero y $1\le |h|<T_p$, $n^{-\theta}\le\sigma\le1$ y $1\le l\le 2n^\theta$ afirmo que
$$
 \#\left\{(q,k)\,:\ p n^{-\xi}\le q\le p n^\xi,\ q\text{ primo},\ k\in\mathbb Z,
 \ |k|\le 2\sigma M_q,\ \left\|h q/p-k p/q\right\|_{\mathbb T}\le l p q/n\right\}
 \ll p\,l\,\sigma\, n^{6\xi}. \tag{11}
$$
La distancia $\|\cdot\|_{\mathbb T}$ es al entero más próximo. Este paso trata $k$ mucho menor que $h$, necesario para el coste ponderado de (10).

### 3.1. Reducción a un residuo corto

Escribo $M=M_p$,
$$
 L=\lceil 8\sigma M n^{3\xi}\rceil,\quad
 \delta=l n^{2\xi}/M,\quad A=\lfloor(2\delta)^{-1}\rfloor.
$$
Para $n$ grande, $L,A\ge n^{0{,}9\omega}$ y $L,A<p$. Cada candidato produce un entero $m$ con
$$
 |m-\lfloor h q/p\rfloor|\le L/2,\qquad
 |h(q/p)^2-m q/p-k|\le\delta .
$$
En efecto $|k|p/q\le2\sigma M n^{3\xi}$ y se multiplica el error de (11) por $q/p$. Dados $q,m$ queda a lo sumo un $k$. El peso triangular $1-|m-\lfloor h q/p\rfloor|/L$ es al menos $1/2$, y $\Phi_A$ evaluado en $h(q/p)^2-m q/p$ vale al menos $4A/\pi^2$ por el cociente de senos. Al mayorar por estos pesos positivos extiendo $q$ a todos los enteros $b p+t$ con $0\le b\le\lfloor n^\xi\rfloor$, $0\le t<p$. Ya no aparece $p/q$ y se admite $q=0$ en el mayorante.

Para cada $b$, abrir $\Phi_A$ y sumar los pesos triangulares en $m$ da un coste de $O(pL/A)$ por el modo cero. Los demás modos cuestan, salvo factor absoluto,
$$
 \frac1A\sum_{a=1}^{A-1}|S_a|,\qquad
 S_a=\sum_{t=0}^{p-1}
 \Phi_L(a q/p)\,e\big((a q/p)\{h q/p\}\big),\quad q=bp+t, \tag{12}
$$
donde $\{x\}=x-\lfloor x\rfloor$. Esta identidad usa un centro **entero** de la ventana en $m$. No se ha eliminado el término de la parte fraccionaria.

Para cada $a$ fijo, $z\equiv at\bmod p$, $|z|\le p/2$, es una permutación. Pongo $r=(at-z)/p$ y $Z_0=\lfloor p n^{4\theta}/L\rfloor$. Se cumple $n^{0{,}9\omega}\le Z_0<p/2$. La suma de $\Phi_L(z/p)$ en toda la malla es $p$, y para $|z|>Z_0$ cuesta $O(p n^{-4\theta})$ por la cota $p^2/(4Lz^2)$. Para el resto,
$$
 (a q/p)\{h q/p\}\equiv
 \frac{h r^2}{a}+\frac{h z}{p}\left(b+\frac r a\right)
       +\frac z p\{h q/p\}\pmod1. \tag{13}
$$
En efecto $a q/p=ab+r+z/p$ y el sumando entero $ab+r$ permite quitar las llaves en su producto. Para $z\ge0$, $r$ es el representante de $-\bar p z\bmod a$ en $[0,a-1]$ y para $z<0$ en $[1,a]$, porque $0\le at\le a(p-1)$. Aquí $\bar p$ es el inverso de $p$ módulo $a$, usando cero en módulo uno. En particular el primer sumando de (13) es $h\bar p^2 z^2/a$ módulo uno.

En el último término de (13) basta $|z|/p\le n^{4\theta}/L\ll n^{-4\theta}$. En el segundo, divido $[0,1]$ en $\lceil n^{10\theta}\rceil$ intervalos y reemplazo $r/a$ por el extremo izquierdo correspondiente. El error de fase es $O(n^{-5\theta})$, pues $|h| Z_0/p\ll n^{5\theta}$. Estos dos errores de suma son $O(p n^{-4\theta})$. Separados los dos signos de $z$, cada intervalo para $r/a$ da un intervalo de residuos de $-\bar p z\bmod a$ cuya indicadora tiene norma uno de Fourier $O(\log(2a))$ por la suma geométrica. Su desarrollo solo cambia el término lineal en $z$.

Sea $\mathcal B(a)$ el máximo de
$$
 \left|\sum_{z\in J}e(h\bar p^2 z^2/a+\beta z)\right|
$$
sobre $\beta$ real y los intervalos enteros $J\subset[-Z_0,Z_0]$. El peso $\Phi_L(z/p)$ tiene máximo $L$ y variación $O(L n^{4\theta})$ en esta zona por la cota $O(L^2)$ de su derivada. La sumación por partes da
$$
 |S_a|\ll p n^{-4\theta}
           +L n^{14\theta}\log(2n)\,\mathcal B(a).
$$

### 3.2. Promedio en el denominador

Al cuadrar y agrupar por las diferencias $1\le d\le 2Z_0$ se obtiene
$$
 \mathcal B(a)^2\ll Z_0+
   \sum_{d=1}^{2Z_0}
     \min\big(Z_0,\|2dh\bar p^2/a\|_{\mathbb T}^{-1}\big),
$$
con valor $Z_0$ del mínimo cuando la distancia se anula. Para $0\le y\le1/2$ la condición de distancia $\le y$ exige algún entero $j$, $|j|\le Ay$, con $a\mid 2dh-p^2j$. El entero es distinto de cero, pues $0<|2dh|\ll p n^{5\theta}<p^2$ eventualmente. Su tamaño es $O(n^3)$. Para toda $\nu>0$ el número de divisores de un entero positivo $t$ es $O_\nu(t^\nu)$. Basta multiplicar $k+1\le\ell^{\nu k}$ para los primos $\ell$ grandes y usar un factor acotado para cada primo restante. Así hay $\ll_\nu n^\nu(1+Ay)$ denominadores posibles, reajustando $\nu$.

Sumando por distancias diádicas desde $1/Z_0$, incluida la zona menor, resulta para cualquier $\nu>0$
$$
 A^{-1}\sum_{a<A,\ a\ge1}\mathcal B(a)^2
 \ll_\nu n^\nu(Z_0+Z_0^2/A).
$$
En efecto para cada diferencia la suma de mínimos cuesta
$O_\nu(n^{\nu/2}(Z_0+A\log(2Z_0)))$. Como $Z_0,A\ge n^{0{,}9\omega}$, Cauchy da media de $\mathcal B(a)$ a lo sumo $O(Z_0 n^{-\omega/3})$. En (12) esto deja
$$
 O\big(p n^{-4\theta}+p n^{18\theta-\omega/3}\log(2n)\big).
$$
Sumar en $b$ y añadir los modos cero cuesta $\ll p n^\xi L/A+p n^{-4\theta+\xi}\ll p\,l\,\sigma n^{6\xi}$, como se quería. La diferencia respecto del recuento de B-227 §§3–4 es que se conserva el residuo $z$ después de una permutación finita y se promedia directamente una suma incompleta en ese residuo. Se ha admitido un margen de potencia fijo.

### 3.3. De (11) a (6)

Pongo $R=n^{-1+\theta}$, $l_0=\lceil1/R\rceil$ y, para $t$ entero,
$$
 V(t)=R\left(\frac{\sin(\pi R t)}{\pi R t}\right)^2,\qquad
 W(x)=\sum_{y=1-l_0}^{n+l_0} V(x-y).
$$
En cero se usa $V(0)=R$. La serie $\sum_t V(t)e(\beta t)$ es $(1-\|\beta\|_{\mathbb T}/R)_+$. En efecto, integrar la función triangular da esos coeficientes. La serie converge absolutamente, y la unicidad se deduce convolucionando con $\Phi_l$, que converge a la identidad en funciones continuas por su masa uno y su cota $1/(4l\|y\|_{\mathbb T}^2)$ fuera de cero. Así $0\le W\le1$, y en $I$ se tiene $W\gg1$ por los $|t|\le1/(2R)$. La suma $\sum_x W(x)e(\beta x)$ es nula para $\|\beta\|_{\mathbb T}>R$ y tiene módulo $\ll n/(1+n\|\beta\|_{\mathbb T})$ por la suma geométrica de la ventana.

Extiendo las filas e índices a todos los enteros. En el exterior de $I$ se tiene
$$
 \sum_{x\notin I}W(x)I_p(x)\ll \frac{\log(2n)}{R p}+1.
$$
En efecto, para cada traslación $t$ la parte de $[1-l_0+t,n+l_0+t]$ exterior a $I$ contiene a lo sumo $O(\min(n,l_0+|t|)/p+1)$ términos de la clase. Sumar contra $V(t)\ll R/(1+R^2t^2)$ da la cota.

En el cruce de $p\ne q$ el término de fase $e(h j_p/p-k j_q/q)$ avanza con paso $h q/p-k p/q$ porque las posiciones avanzan de $pq$ en $pq$. Sea $r_{ph,qk}=\frac n{pq}\|h q/p-k p/q\|_{\mathbb T}$. Al abrir la clase común en los $pq$ caracteres se obtiene
$$
 \left|n^{-1}\sum_{x\in\mathbb Z} W(x) I_p I_q e(hj_p/p-kj_q/q)\right|
 \ll \frac{L_{ph,qk}}{p q},\qquad
 L_{ph,qk}=\frac{1_{r_{ph,qk}\le n^\theta}}{1+r_{ph,qk}}.
$$
En efecto, salvo una fase constante, la frecuencia antes de abrir la clase es $h/p^2-k/q^2$. La traslación más próxima a cero está a distancia $r_{ph,qk}/n$ y es la única que puede entrar en el soporte, pues $2Rpq<1$.

En un bloque $S$, (11) implica para cada $(p,h)$ de (10)
$$
 \frac1p\sum_{q\ne p,\ q\in S}\sum_{1\le |k|<T_q}
            \frac{L_{ph,qk}}{\eta_{qk}}
 \ll n^{6\xi}\log^2(2n).
$$
Se agrupan $r_{ph,qk}$ en $[0,1]$ y coronas de extremo superior $l$ diádico hasta $2n^\theta$. Para $|k|/M_q$ se usan el primer tramo hasta $n^{-\theta}$ y después las duplicaciones hasta uno. En cada rectángulo se gana $O(1/(l\sigma))$ sobre el recuento de (11), con $\sigma$ el extremo superior de la segunda escala, recortado a uno en la última. Ahora se usa
$$
 2\|c_{ph}\|\|c_{qk}\|
 \le \frac{q\eta_{ph}}{p\eta_{qk}}\|c_{ph}\|^2
    +\frac{p\eta_{qk}}{q\eta_{ph}}\|c_{qk}\|^2.
$$
Por simetría y (10), la suma cruzada ponderada por $W/n$ entre las filas distintas de $\sum_{p\in S} I_p(\psi_p-b_p)$ cuesta en módulo
$O(n^{-\theta+6\xi}\log^3(2n))$.

Para acotar el cuadrado en $E$ usamos $W\gg1$ allí. La diagonal en $E$ cuesta $O(w)$. Fuera de $E$ dentro de $I$ no hay términos cruzados. En el exterior de $I$ el negativo de la suma cruzada se acota superiormente por la diagonal, de coste $O(n^{-\theta}\log(2n)+n^{v-1})$ tras dividir por $n$ y sumar en los primos. Esto prueba la cota para el bloque. Aplicar Cauchy al número fijo de bloques y recuperar el alisado y las constantes por §2 termina (6). El argumento no paga un factor por la dimensión de los vectores.

## 4. La posición de salida dada la llegada

El punto nuevo es acotar la masa de cada tira de una etiqueta en la fila de $p$. El control debe seguir valiendo si una consulta toma un valor distinto en cada período de $p$ índices. La máscara del §2 era periódica en esos índices. No se le puede añadir sin más una dependencia del período.

### 4.1. Promedios cortos de los compañeros

Fijo $0<\lambda\le\min((v-u)/2,\theta/16)$ y la subbanda $Q=(n^u,n^{u+\lambda}]\cap\mathbb P$. Su masa $s_Q$ está separada de cero. Para $p\in P$ defino en todos los índices enteros
$$
 N_p=n/p,\qquad d_p=\lfloor p^3 n^{-1+\theta/2}\rfloor,\qquad
 A_p(t)=\sum_{q\in Q\setminus\{p\}}1_{t\equiv (a_q-a_p)p^{-1}\bmod q}.
$$
Sea $S_p=s_{Q\setminus\{p\}}$. Se tiene $n^\omega\ll d_p=o(p)$ y $p<N_p$. Afirmo que, para todo $g$ real de módulo $\le1$ nulo fuera de los índices de la fila en $I$, con variación total $V(g)=\sum_{t\in\mathbb Z}|g(t+1)-g(t)|$,
$$
 \frac1{N_p}\left|\sum_t g(t)(A_p(t)-S_p)\right|
 \ll n^{-\theta/6}+\frac{d_p V(g)}{N_p}. \tag{14}
$$

Para verlo promediamos $A_p(t+j)$ en $0\le j<d_p$, obteniendo $A_p^*(t)$. En la expansión de $A_p^*-S_p$ en caracteres de frecuencias $h/q$, $1\le h<q$, la suma de cuadrados de coeficientes es a lo sumo $\sum_{q\in Q\setminus\{p\}}1/(q d_p)$. En efecto, por Parseval en cada $q$ es la varianza, con media uniforme, de los recuentos en una ventana de $d_p$ enteros divididos por $d_p$. Si $r$ es el resto de $d_p$ módulo $q$, la varianza es $r(q-r)/(q^2d_p^2)\le1/(q d_p)$. Esto incluye $d_p>q$.

En cualquier intervalo de longitud $\le 3N_p$ la suma de cuadrados de un polinomio con esas frecuencias es a lo sumo $O(N_p+n^{2(u+\lambda)}\log(2n))$ por la suma de cuadrados de sus coeficientes. Basta desarrollar el cuadrado, usar la separación circular $n^{-2(u+\lambda)}$, sumar la cota geométrica por orden de distancia y aplicar $2|a b|\le |a|^2+|b|^2$ en cada par. Por tanto
$$
 \frac1{N_p}\sum_{\text{intervalo}}|A_p^*(t)-S_p|^2
 \ll \frac{1+n^{2(u+\lambda)}\log(2n)/N_p}{d_p}
 \ll n^{-3\theta/8}\log(2n).
$$
El segundo sumando usa $n^{2(u+\lambda)}/(N_p d_p)\ll n^{2\lambda-\theta/2}$. Elegir compañeros de la parte baja de la banda es importante para que el ahorro sea uniforme en $p$.

Sean $g^+(t)$ y $g^-(t)$ el máximo y el mínimo de $g(t+j)$ en la misma ventana. Por positividad,
$$
 \sum_t g^-(t) A_p^*(t)\le\sum_t g(t) A_p(t)
                      \le\sum_t g^+(t) A_p^*(t).
$$
Se demuestra trasladando el índice en cada sumando de la media. Las dos envolventes tienen soporte en un intervalo de longitud $\le3N_p$ y difieren de $g$ en norma uno a lo sumo $d_p V(g)$ por telescopado. Cauchy da (14).

### 4.2. Dominación por las filas completas

Tomo una partición común de $I$ en $k$ intervalos $J_b'$ de longitudes relativas $\ell_b=|J_b'|/n$, con
$$
 k\le 20 n^{1-2a+2\theta},\qquad u\le a\le v .
$$
En esta sección $b$ indexa intervalos de posición. Para $i=(p,J)$ escribo $P_{ib}=\Pr(i,X\in J_b')$. Hay números $e_{ib}\ge0$ con
$$
 \begin{split}
 P_{ib}&\le C_0\alpha_i(\ell_b+p^2/n)+e_{ib}\qquad(p\le n^a),\\
 \sum_{i:\,p\le n^a}\sum_b e_{ib}&\ll\sqrt w+n^{-\theta/6}.
 \end{split} \tag{15}
$$
La estimación permite los intervalos extremos, incluso de un solo entero.

Para la prueba, por (8) se puede reemplazar $D$ por $(s/s_Q)D_Q$ en $1_H D I_i/Z$ a coste total
$$
 \frac1Z\sum_{x\in H} D(x)|D(x)-(s/s_Q)D_Q(x)|
 \ll \sqrt{w+n^{2v-1}} .
$$
Se ha usado Cauchy con (3). Quitar el propio primo del grado auxiliar cuesta a lo sumo $(s/s_Q)\mathbb E1_H D/(Z/n)\ll w$. Solo **después** de esas operaciones se quita la restricción a $H$ por positividad para mayorar la masa. Así queda $A_p(t_p)$ en toda la fila.

Para cada $p\le n^a$ la suma de errores absolutos al reemplazar $A_p$ por $S_p$ en las piezas $(i,b)$ se obtiene tomando en $g(t)$ el signo del error de la pieza que contiene a $x=a_p+p t$. En la fila, $V(g)\ll K_p(M_p+1)+k+1$ por los cortes de la malla repetida y los de las posiciones. Por tanto
$$
 \frac{d_p V(g)}{N_p}
 \ll n^{-\theta/2}+ k p^4 n^{-2+\theta/2}
 \ll n^{-\theta/2}+n^{2a-1+5\theta/2}\ll n^{-\theta/2}.
$$
Se aplica (14) y se suma con peso $N_p/n=1/p$. Finalmente cada residuo de $j_p$ fija una clase módulo $p^2$, de donde
$$
 \#\{x\in J_b': I_i(x)=1\}\le |J|(n\ell_b/p^2+1).
$$
Con $Z\ge c n$ se obtiene (15). No se ha supuesto reparto proporcional del **recorte** en cada pieza.

### 4.3. Muchas partes sin acumular un error por parte

Sea $\nu_y(b)=\Pr(X\in J_b'\mid Y=y)$, $\nu(b)=\mu(J_b')$. Escribo $\operatorname{TV}$ para la mitad de la suma de diferencias absolutas entre probabilidades. Demostraré
$$
 \mathbb E_\mu\operatorname{TV}(\nu_Y,\nu)
 \le \frac{s_{a,v}}s+
 O\left(n^{-\theta/6}+\sqrt{\rho(1+k n^{2a-1})}\right). \tag{16}
$$
Se puede escoger la partición de posición después de todas las clases. El lado izquierdo es exactamente la distancia conjunta para la pareja de intervalo y punto entero.

Primero se retiran los primos $p>n^a$. Cuestan $s_{a,v}/s+O(\sqrt\rho)$ en masa de etiquetas por (7). Se retiran también las etiquetas de $m_i<\alpha_i/2$ a coste $O(\sqrt\rho)$ por la misma fórmula. Para cada etiqueta restante recorto la probabilidad $P_{ib}/m_i$ por arriba en $2C_0(\ell_b+n^{2a-1})$. Denoto por $v_{ib}$ el valor después de recortar y uso ceros en las retiradas. Por (15) el recorte adicional cuesta en masa a lo sumo $\sum e_{ib}$. Es crucial trabajar con $m_i$ en la ley condicional y con $\alpha_i$ solo como referencia.

Para cada $Y=y$, $\nu_y(b)$ es la media de $P_{ib}/m_i$ sobre las etiquetas activas en $y$. Al reemplazar estos valores por $v_{ib}$ se quita una medida positiva. Si su masa media es $r$, su aportación a la distancia media a la marginal es a lo sumo $r$ por la desigualdad triangular con el factor $1/2$. En particular se paga una sola vez la masa de los primos retirados.

Aplico (7) al vector de coordenadas $v_{ib}/\sqrt{\ell_b+1/k}$, dividiéndolo por una cota común de su norma. Esta norma al cuadrado es
$$
 \sum_b\frac{v_{ib}^2}{\ell_b+1/k}
 \le 2C_0(1+k n^{2a-1})\sum_b v_{ib}
 \le 2C_0(1+k n^{2a-1}).
$$
En (7) el centro de referencia puede reemplazarse por la media bajo $\mu$ de la función de sitio, que minimiza el error cuadrático. Al volver a la norma uno de las coordenadas originales solo cuesta $\sqrt2$ por Cauchy, ya que $\sum_b(\ell_b+1/k)=2$. Esto prueba (16). Una mera suma de $k$ estimaciones escalares no daría esta cota.

### 4.4. Elección separada de intervalos para cada llegada

Si $\rho B n^{2a-1}\ge1$, (4) es trivial. En otro caso elijo $\eta=(\rho B n^{2a-1})^{1/3}$ y $K=\lceil B/\eta\rceil$. Parto $I$ en a lo sumo $4K+1$ intervalos, cada uno de masa $\mu$ a lo sumo $1/K$ o formado por un solo átomo mayor. En efecto, se aíslan los átomos grandes, a lo sumo $K$, y en los tramos restantes se acumula masa hasta que el siguiente entero excedería el cupo. Cada par de partes consecutivas en el mismo tramo supera $1/K$ en conjunto. Emparejándolas dentro de cada tramo queda la cuenta indicada. Puesto que
$$
 B/\eta=\eta^2 n^{1-2a}/\rho\le n^{1-2a+\theta},
$$
se respeta la condición sobre $k$ de (15).

Para cada llegada cualquier unión de $B$ intervalos se sitúa entre dos uniones de partes completas que difieren en a lo sumo $2B$ partes ordinarias. Los átomos grandes aislados se deciden exactamente. Por encaje, la discrepancia absoluta es a lo sumo $\operatorname{TV}(\nu_y,\nu)+2B/K$, aun si la probabilidad condicional da mucha masa a alguna parte del borde. Promediando y usando $\rho k n^{2a-1}\ll\eta^2$ en (16) se obtiene (4).

## 5. Qué revela la forma del salto

### 5.1. Un detector por tiras

Fijo $a,b,L$ como en (5). En una llegada $y$ con $D(y)\le L$, por cada primo activo de $(n^a,n^b]$ incluyo en $A_y$ todos los enteros $x\in I$ tales que
$$
 \operatorname{dist}(x-y,p^2\mathbb Z)\le p(|J|-1),
 \qquad i=(p,J)\text{ activa en }y .
$$
En las demás llegadas uso el conjunto vacío. Un paso real por esa etiqueta satisface $x-y=p(hp+r)$ con $|r|<|J|$ al levantar los dos índices al mismo intervalo de residuos, incluso si cruza cero. La tira rellena los huecos entre los múltiplos de $p$. Tiene a lo sumo $n/p^2+4$ componentes, pues $p(|J|-1)<p^2$. De ahí el requisito sobre $B$ de (5). La probabilidad condicional de la unión es al menos la fracción de primos de esa subbanda entre los activos en $y$, si $D(y)\le L$. Por (8) aplicado a los coeficientes $1_{n^a<p\le n^b}-s_{a,b}/s$ y Cauchy en la ley $\mu$, su media es al menos
$$
 (s_{a,b}/s)\,\mu\{D\le L\}-O(\sqrt{w+n^{2v-1}}).
$$

Para cobrar la masa bajo la ley independiente sea $D'$ el grado de $(n^u,n^b]$ y $s'$ su masa. Uniformemente en la frecuencia real $\alpha$,
$$
 \mathbb E (D')^2 e(\alpha x)
 =\left(s'+(s')^2-\sum_{n^u<p\le n^b}p^{-2}\right)\mathbb E e(\alpha x)
     +O(n^{2b-1}\log(2n)). \tag{17}
$$
Es [B-152 (9)](../estructura_filas/informe.md). Para las parejas distintas se usa (9) aquí en cada fila con $\beta=p\alpha$, $N=n/p+O(1)$ y $Q=n^b$. Así se reemplaza cada compañero por su media. Se usa después (9) en $I$ con los pesos acotados $s'-1/p$ y para la diagonal. El error $n^{-u}$ se absorbe porque $u+2b>1$.

Una tira tiene período $p^2$, proporción $O(|J|/p)=O(n^{2b-1+\theta})$ en el período y norma uno de Fourier $O(\log(2n))$ por la suma geométrica. Su proporción en $I$ tiene un error adicional $O(p^2/n)$. Al desarrollar su indicadora en (17), la media de $(D')^2$ sobre la tira, sin renormalizar, es $O(n^{2b-1+\theta})$. Con a lo sumo $L$ tiras basta sumar. Por último,
$$
 1_H D^2\le 2(s/s')^2(D')^2+2\,1_E(D-(s/s')D')^2 .
$$
El último término cuesta $O_b(w+n^{2v-1})$ por (8) **una sola vez** sobre la unión. Así $\mu(A_y)\ll_b L n^{2b-1+\theta}+w+n^{2v-1}$, y queda probada (5).

### 5.2. Una escala para el grado de llegada

Para la parte numérica solo hacen falta [B-218 (1), (8)](../incidencias_altas/informe.md), con el [alcance revisado](../incidencias_altas/alcance.md), y (8) de esta nota. En particular, para $1/e\le u<v\le0{,}37$, si $w\to0$, entonces para cada $\delta>0$ fijo
$$
 \boxed{\mu\big\{D>n^{(3u-1)/2+\delta}\big\}=o(1).} \tag{18}
$$
La misma conclusión vale para $1/3<u<v<1/2$ fijos. Explico por separado cómo obtener el orden requerido fuera de los parámetros declarados por B-218. La estimación de la cola de una banda con el exponente **superior** es anterior, véase [momento de banda (1)](../../../concentracion/ronda6/momentobanda.md). Para (18) conviene trabajar con una subbanda inferior.

Sea $u<b'\le v$ fijo con $3(b'-u)/2<\delta$. Escribo $d$ para el grado de $(n^u,n^{b'}]$. Lo cubro por bloques $(Q,2Q]$ empezando por $n^u$, duplicando y usando si hace falta $(n^{b'}/2,n^{b'}]$ al final. No importa un solapamiento. En cada bloque sea $s_Q^*$ su número de primos, $d_Q$ el grado y $g_Q=d_Q1_{d_Q\le2\sqrt{s_Q^*}}$. Se necesita solo
$$
 \sum_x (d_Q-g_Q)^2\ll Q^2,\qquad
 \sum_x g_Q^3\ll n^{1/2} Q^{3/2}. \tag{19}
$$
Para el primer dominio, el exponente $\log_n Q$ está en $[1/e,0{,}37]$. En B-218 se toman todas las $\binom{s_Q^*}2=n^{2\log_n Q+o(1)}$ filas de pareja, la carta ordinaria, las marcas con el recorte de (1) y pesos uno. Aquí se usa el teorema de los números primos, uniformemente pues $Q\ge n^u$. El margen $3u-1>0$ asegura el requisito del número de filas. Por (8) de allí la media de marcas es $O(\sqrt{s_Q^*\lceil n/Q^2\rceil})$. El tercer factorial recortado suma el doble del total de marcas y los dos momentos menores cuestan $O(n)$ por (3). Se obtiene (19), incluida la primera cota por (1) de allí. No se usa un tercer momento sin recorte.

Pongo $G=\sum_Q g_Q$. Entonces
$$
 \mathbb E (d-G)_+^2\ll n^{2b'-1}\log^2(2n),\qquad
 \mathbb E G^3\ll n^{(3b'-1)/2}\log^3(2n)
$$
por Cauchy y Hölder. Con $c'=s/s_{u,b'}$, (8) de esta nota da $\mathbb E1_E(D-c'd)^2\ll_{b'} w+n^{2v-1}$. En $H\cap\{D>2c'G\}$ se tiene $D/2\le |D-c'd|+c'(d-G)_+$, y en el resto de $H\cap\{D>L\}$ se tiene $D^2\le(2c'G)^3/L$. Con $L=n^{(3u-1)/2+\delta}$ esto prueba (18).

**Justificación del segundo dominio para (19).** Para no aplicar (8) de B-218 fuera de su enunciado, doy la variante de un solo grado del argumento de [sus §§2–4 y apéndice](../incidencias_altas/informe.md), contrastados en la [revisión §§1–4](../../reviews/lectura_incidencias/informe.md). Es suficiente para este uso y no pretende mejorar la potencia de (19).

Escribo $z=\log_n Q$, $s_*=s_Q^*$, $K=\lceil n/Q^2\rceil$, $B_*=\sqrt{s_*K}$ y $N=\binom{s_*}2$. Los sitios de grado local $>2\sqrt{s_*}$, en número $J$ y con $V$ incidencias, satisfacen $V^2/s_*\le V+2J^2\le V+V^2/(2s_*)$ por contar pares de sitios en las filas. Dos sitios distintos no comparten tres primos. Así $V\le2s_*$ y sus cuadrados de grado suman a lo sumo $2s_*^2$. En el resto, cada fila de pareja $e=\{p,q\}$ tiene primer término $z_e\in[1,pq]$ y puntos $z_e+t p q$ con $0\le t<K<Q$. Un tercer primo $r$ acierta a lo sumo una vez por pareja. Se le llama marca de esa fila si acierta en el recorte. Su recta módulo $r$ en el punto $(pq,z_e)$ es $Y+t X-a_r=0$.

Elijo $0<\kappa<\min(1/100,(3u-1)/12)$ fijo y $R=\lfloor n^{(1-z)/2+\kappa}\rfloor$. Entonces $n^{0{,}16}\le R<Q$ y $B_*/R=o(1)$. Uso la agrupación de B-218 §3 con altura $n$ y pérdida $\kappa$ sobre los $N$ puntos racionales distintos por factorización única. Preciso sus insumos para esta variante.

* Se agotan grupos de evaluación de rango completo en grado $R$ en el plano. El resto está en una curva de grado $\le R$. Para las componentes de grado $d_0$ mayor que una constante fija suficientemente grande, el apéndice de B-218 da $O_\kappa(d_0^2 n^\kappa)$ puntos por componente. Para las que no son proporcionales a su conjugada basta Bézout. En las de grado acotado se agotan grupos de rango completo en el cociente, dejando a lo sumo $d_0R$ por componente por Bézout. La suma de grados es $\le R$. Quedan $O_\kappa(R^2 n^\kappa)$ puntos sin agrupar.
* En las componentes agrupadas la ecuación se puede tomar primitiva entera de altura polinómica por menores de evaluación en grado acotado. Se descartan las marcas cuya recta es factor de la reducción de esa ecuación. En grado $\ge2$ cuesta $O_\kappa(1)$ primos por componente por los resultantes del §3 de B-218. Se usa irreducibilidad absoluta en característica cero y $r>n^u$, lo que limita el número de divisores grandes de enteros no nulos de altura polinómica. Una recta vertical no causa descarte. En una recta $Y=c_1+a_1X$ se retiran los primos de los denominadores y los que dan $a_r\equiv c_1\bmod r$. En cada término real $y\ne c_1$ de la progresión son $O_\kappa(1)$ por el numerador de $y-c_1$. Si $y=c_1$ se retiran a lo sumo $2\sqrt{s_*}$ marcas por el recorte. Aquí el coste por fila se deja en $O_\kappa(K+\sqrt{s_*})=o(B_*)$ porque $3u>1$ y $2v<1$.
* Para un grupo de $j$ filas, $v_{r,t}$ marcas supervivientes de cada clase, el §2 de B-218 da
$$
 \sum_{r,t}(v_{r,t}/j)^2\ll_\kappa
 1+\frac{\sum v_{r,t}}{jR}.
$$
En efecto, la dimensión de las formas evaluadas cae a lo sumo en $D_*=R+1$ por nivel de divisibilidad por la recta, o en $D_*=d_0$ en el cociente, porque allí la recta no es factor. El cambio de base por grupo de recta y la expansión en menores dan al menos $\sum_t(v_{r,t}^2/(2D_*)-v_{r,t})$ factores $r$ en el determinante. El logaritmo en base $n$ del módulo es a lo sumo $Rj+\log_n(j!)$ y $D_*/j\ll1/R$. Es la comparación de B-218 (3)–(4) con $\log_n r\ge u>1/3$ y sin optimizar la constante.

Si $m$ es la media inicial de marcas, el coste en esa media de omitir enteras las filas no agrupadas es
$$
 O_\kappa(R^2n^\kappa s_*/N)
 \le n^{1-2z+3\kappa+o(1)}=o(B_*),
$$
por $s_*=n^{z+o(1)}$ y $B_*=n^{(1-z)/2+o(1)}$. No se necesita una segunda agrupación. Las coordenadas $(r,t)$ son a lo sumo $s_* K$. Promediar la última cota cuadrática con pesos $j/N$, completando con ceros, y usar Cauchy da
$$
 m\le O_\kappa(B_*)\sqrt{1+m/R}+o(B_*).
$$
Como $B_*/R=o(1)$ se sigue $m\ll_\kappa B_*$. Contar los terceros primos como antes da (19). Se han usado los lemas geométricos de B-218 con sus propias hipótesis. No se traslada la constante de (8), la poda final de (2) ni su recuento en sitios distintos al dominio ampliado.

### 5.3. Perfil en exponentes

Para $\alpha$ real escribo
$$
 G(\alpha)=\frac{\log(v/\max(u,\min(v,\alpha)))}{\log(v/u)} .
$$
Supongo las mallas casi iguales, $w\to0$, $Z\ge c n$ y $B=n^{\beta+o(1)}$. Con $d=(3u-1)/2$, si $d+\theta<1-2v$ entonces
$$
 G((1+d-\beta)/2)\ \le\ \liminf \mathcal D(B)
 \ \le\ \limsup \mathcal D(B)\ \le\ G((1-\beta)/2). \tag{20}
$$
Para la izquierda se toma $b=v$ en (5), cualquier $a>(1+d-\beta)/2$ en la banda y $L=n^{d+\delta}$ con $\delta>0$ suficientemente pequeño. Se aplica (18). Para la derecha se usa cualquier $a<(1-\beta)/2$ en (4). Se pasa al borde por continuidad y se usan cero y uno cuando una de las elecciones no es posible. La cota superior no necesita la condición sobre $d$. La inferior admite también $b<v$ con $d+\theta<1-2b$, quedándose solo con la masa límite de $(a,b]$.

En la banda de B-231 con $u=0{,}368$, $v=0{,}3685$, $\theta=0{,}000104$ se tiene $d=0{,}052$. La ventaja tiende a cero para $\beta\le0{,}263$ y a uno para $\beta\ge0{,}316$. Los extremos están incluidos por el paso por exponentes fijos interiores. El intervalo que queda entre esas garantías no se identifica en general.

**Coincidencia de los dos perfiles con información adicional.** Si $0\le r\le\theta$, $w=n^{-r+o(1)}\to0$ y para todo $\delta>0$ fijo se tiene $\mu(D>n^{r+\delta})\to0$, entonces
$$
 \mathcal D(B)\longrightarrow G((1+r-\beta)/2). \tag{21}
$$
En (4) se puede tomar $a<(1+r-\beta)/2$ eligiendo después $\epsilon$ suficientemente pequeño, y en (5) se toma $a>(1+r-\beta)/2$, $b=v$ y $L=n^{r+\delta}$. Aquí $r+\theta<1-2v$. En particular, si $D=n^{o(1)}$ en probabilidad bajo $\mu$ y $w\to0$, se puede tomar $r=0$. En efecto sobre $H$ se tiene $D-1\ge D/2$ y por ello $w\ge (c/2)\mathbb E_\mu(1/D)\ge(c/2)n^{-\delta}\mu(D\le n^\delta)$ para toda $\delta>0$. La demostración de (21) no usa (18) ni el argumento de determinantes.

## 6. Tres contrastes

### 6.1. Clases al azar en la banda verdadera

Para cada $p$ elijo una clase uniforme e independiente, una sola vez. Con este sorteo se obtiene en probabilidad
$$
 w\to w_0=s_0-1+\exp(-s_0)>0,\qquad
 T=12\ \text{con probabilidad tendente a uno},\qquad
 Z/n\to c_*>0 \quad (H=H_T).
$$
Para cada $B=n^{\beta+o(1)}$ prescrito, en las mallas casi iguales,
$$
 \boxed{\mathcal D(B)\ \longrightarrow\ G((1-\beta)/2)
              \quad\text{en probabilidad sobre las clases}.} \tag{22}
$$
La ley de $X,i,Y$ en esta fórmula se calcula **después** de fijar las clases. El ejemplo realiza la transición con los primos verdaderos y el recorte de la ficha. Su pérdida tiene límite positivo.

En una posición fija, los indicadores son independientes de medias $1/p$. Para cada $j$ fijo, la probabilidad de $D=j$ tiende a $e^{-s_0}s_0^j/j!$. Se saca $\prod_p(1-1/p)$ y en la suma sobre $j$ primos distintos con pesos $1/(p-1)$ se pueden admitir repeticiones con error $O_j(\sum p^{-2})$. Por expansión factorial, los momentos hasta orden tres son acotados. La media sobre las clases de $w$ es $s-1+\prod_p(1-1/p)$. Cambiar una clase altera $w$ en a lo sumo $2/p+2/n$. Al revelar las clases sucesivamente, los incrementos de esperanza condicionada tienen media condicional cero y están acotados por esos cambios. Sus productos cruzados tienen media cero, luego la varianza es $O(n^{-u})$. Como $w_0=\int_0^{s_0}(s_0-t)e^{-t}\,dt\ge e^{-s_0}s_0^2/2$ y $v/u<3/2$, el umbral de B-231 es eventualmente 12 con alta probabilidad. En los cálculos siguientes trabajo con el recorte fijo en 12 y al final impongo ese suceso.

Pongo $g(d)=d1_{d\ge12}$ y $\gamma=\mathbf E g(1+\operatorname{Pois}(s_0))>0$, donde $\mathbf E$ indica esperanza auxiliar. Fijada la clase de $p$, en sus posiciones la esperanza de $g(D(x))$ es $\gamma+o(1)$ uniformemente, por las probabilidades anteriores hasta grado diez y la media de $D_{P\setminus\{p\}}$. Para $x\ne y$ de esa fila,
$$
 |\operatorname{Cov}(g(D(x)),g(D(y))\mid a_p)|\ll n^{-u}.
$$
En efecto, para cada $q\ne p$ el par de indicadores tiene covarianza $1_{q\mid x-y}/q-1/q^2$. Se reemplazan de uno en uno los pares por indicadores independientes con las mismas marginales. Condicionando en todos los demás, la diferencia en la esperanza del producto es esa covarianza por el producto de los dos incrementos de $g$, cada uno de módulo $\le12$. Hay a lo sumo dos primos que dividan la diferencia. En la diagonal basta el segundo momento acotado.

Tomo una partición determinista de posición en $k$ intervalos. Para una pieza de $N_i'$ posiciones de una fila, determinada por $a_p$, el error absoluto medio de la suma de $g(D)$ frente a $\gamma N_i'$ es a lo sumo $O(\sqrt{N_i'})+o(1)N_i'$ por la cuenta anterior. En cualquier familia de $J$ piezas de esta forma disjuntas dentro de cada fila, de tamaño total $O(n)$, la suma de los errores absolutos dividida por $n$ es $O(\sqrt{J/n})+o(1)$ en esperanza. Las distintas filas no tienen que ser independientes tras la medición. La cuenta se aplica en dos tamaños.

* Usando la fila entera como única etiqueta por primo y partiéndola por los $k$ intervalos, $J\le k n^v$. Si $k n^v=o(n)$, se obtiene $Z/n\to c_*=s_0\gamma$ y la marginal de posición por intervalos se acerca en variación total a sus longitudes relativas. En efecto al sumar sobre los primos un punto de grado $D$ aporta $Dg(D)$, y en la cuenta de incidencias sin marca se paga a lo sumo $k |P|$ por los redondeos. Se obtiene también que la masa $m$ de los primos $>n^a$ es $s_{a,v}/s+o(1)$ en probabilidad.
* Para $p\le n^a$ uso las $p$ etiquetas de un solo residuo y parto de nuevo por los $k$ intervalos. Hay $J\le k n^{2a}$ piezas. Si $k n^{2a}=o(n)$, cada pieza de una clase módulo $p^2$ se puede reemplazar por la longitud del intervalo dividida por $p^2$ al coste agregado $o(n)$. Tras normalizar por $Z$ y reagrupar las celdas, $\sum_{i:\,p\le n^a}\sum_b |P_{ib}-m_i\ell_b|=o(1)$ en probabilidad. Reagrupar solo reduce la suma de errores.

Si $\beta<1-2a$ elijo $k$ de exponente estrictamente entre $\beta$ y $1-2a$ y uso intervalos de tamaños casi iguales. Se cumplen ambas condiciones pues $2a>v$. Al promediar las probabilidades condicionales por etiqueta, la segunda cuenta paga $o(1)$ para los primos pequeños. Los restantes cuestan a lo sumo su masa en variación total contra las longitudes relativas. La primera cuenta permite sustituir esas longitudes por $\nu$ a coste $o(1)$. Para pasar a las uniones elegidas según $Y$, la masa marginal de cualesquiera $2B$ partes del borde es a lo sumo $2B(1/k+1/n)+o(1)=o(1)$. Esto da la cota superior de (22) por continuidad.

Para la cota inferior uso el detector de §5.1 con $a>(1-\beta)/2$, $b=v$ y $L=\log(2n)$. La media sobre las clases de $n^{-1}\sum_{D>L}D^2$ es $O(1/L)$ por el tercer momento en el sorteo. Así $\mu(D>L)=o(1)$ en probabilidad. El detector recibe la masa real de los primos $>n^a$ salvo ese coste. La masa contra la marginal independiente es $o(1)$ uniformemente por (17) con $D'=D$ y $Z\ge c_*n/2$, sin usar (8). Esto termina (22). No se ha aplicado (4) ni el error en $w$ de (5) como si la pérdida tendiese a cero.

### 6.2. Uno y tres centros

Si $a_p\equiv y_0\bmod p$ para todo $p$ y $y_0\in I$, el grado fuera de $y_0$ es $\le2$ por $3u>1$. El centro aporta $o(n)$ al segundo momento. Por (3), $w\to s_0^2/2$ y para $T=12$ el recorte se reduce al centro con $Z=o(n)$. La hipótesis de masa es real. Si se usa en cambio $H=E$, se tiene $Z/n\to 2s_0^2$ y el detector de §5.1 con todos los primos y $L=2$ da $\mathcal D(\lceil12n^{1-2u}\rceil)\to1$. En efecto fuera del centro recoge todos los pasos y (17) da masa independiente $o(1)$.

**Un corte central pequeño en un tamaño finito.** Para $n=2^{20}$, $u=3/8$, $v=7/16$ y $\theta=1/8000$, hay 40 primos. Tomo los primeros 12 por el centro $1$, los 13 siguientes por $y_1=1+191^2$ y los 15 restantes por $y_2=1+193^2$. Los dos primeros primos son 191 y 193. La diferencia $y_2-y_1=768=3\cdot2^8$ no tiene factores de la banda. Fuera de estos centros el grado es $\le6$ porque cada grupo da a lo sumo dos aciertos. En los centros vale respectivamente $12,14,16$. El recuento exacto del control da $w=591/65536$, luego $24w>1/36>\log^2(7/6)$ y $T=12$.

Para $U=\{y_1\}$ el único cruce es por la fila de 191, y los dos índices coinciden módulo 191. Así $Z=596$, $z=49/149$ y
$$
 F(U)=\frac{14\cdot12}{596(14+12)}=\frac{21}{1937}<\frac1{16},
 \qquad F(U)/z=3/91 .
$$
En este ejemplo $Z/n<s_0^2/3$ porque $\log(7/6)>1/7$. Ni la cota asintótica de masa del §1.1 ni el límite del flujo se deducen de la mera definición de $T$ en un tamaño fijo.

### 6.3. El modelo de B-231 admite un orden distinto de posiciones

En el modelo de [B-231 §6](../marca_alta/informe.md) se tiene $n=q^{19}$, módulo formal $q^7$, grado $\ell=q/4$ en $H$ de tamaño $q^{17}+4q^{16}$ y pérdida $w\sim1/(4q)$. Con masa formal $1/4$ el umbral análogo a $T$ es $\sim q/8$ y selecciona precisamente esos sitios. Las parejas de sitios distintos comparten a lo sumo dos filas por la unicidad de ternas. Con $\lfloor q^{5-19\theta}\rfloor$ celdas por fila hay a lo sumo $O(q^{12-19\theta})$ etiquetas. Solo usaré esas cuentas, sin modificar las incidencias ni los índices dentro de la fila.

Afirmo que, para cada $B=o(q^{7+19\theta})$, una permutación uniforme de las posiciones da $\mathcal D(B)=o(1)$ en probabilidad. Se conservan las pruebas de B-231 §6 que no usan el orden de las posiciones. Sea $N_i$ la cantidad de sitios de $H$ de la etiqueta $i$ y $J$ el número de etiquetas de $N_i>0$. En este modelo $\mu$ es uniforme en $H$ y
$$
 P_y(x)=\Pr(X=x\mid Y=y)
    =\frac1\ell\sum_{i\text{ común a }x,y}\frac1{N_i}.
$$
Por tanto
$$
 \mathbb E_\mu P_Y(Y)=\frac{J}{\ell |H|},\qquad
 \mathbb E_\mu\sum_{x\ne Y}P_Y(x)^2\le
 \frac{2}{\ell^2 |H|}\sum_i\frac{N_i(N_i-1)}{N_i^2}
 \le\frac{2J}{\ell^2 |H|}, \tag{23}
$$
donde se suma solo sobre $N_i>0$. La segunda estimación usa Cauchy con a lo sumo dos sumandos. Incluir la diagonal en ese paso perdería la mejora.

Parto $I$ en $k$ intervalos casi iguales. Para $y$ fijo antes de permutar, la masa de los $x\ne y$ en una parte de longitud relativa $t$ tiene esperanza $t(1-P_y(y))$ y varianza $\le t\sum_{x\ne y}P_y(x)^2$ por el muestreo sin reemplazo, ya que las covarianzas de las indicadoras son no positivas. La diagonal se paga entera en variación total. Sumando con Cauchy y usando (23), el coste medio sobre las permutaciones y la llegada frente a las longitudes relativas es
$$
 O(q^{-6-19\theta}+\sqrt{k q^{-7-19\theta}}).
$$
La marginal de posición cuesta a lo sumo lo mismo por convexidad. Con $B=o(k)$ y $k=o(q^{7+19\theta})$ se termina por el encaje del §6.1 y Markov. En particular, para $\beta=0{,}32$ y la $\theta$ de §5.3 hay órdenes del modelo con ventaja $o(1)$, mientras en la banda real de ese apartado toda sucesión con $w\to0$ exigiría ventaja $1-o(1)$. Los tamaños de módulo y las masas formales del modelo no son los de una banda de primos distintos. La comparación señala qué efecto de los saltos verdaderos se pierde al permutar los sitios.

## 7. Cuánto espacio deben ocupar los saltos y qué falta para Erdős 688

### 7.1. Longitud de las ventanas

Se puede dar una versión de (4) que no requiera conocer la marginal de posición. Para $A\in\mathcal A_B$ sea $\ell(A)=|A|/n$. Con $u<b<v$ fijo y $B$ cualquiera, la masa sin normalizar verifica
$$
 \frac Zn\,\mu(A)\ \le\ s^2\ell(A)
     +O_b\left(\sqrt{w+n^{2v-1}}+B n^{2b-1}\right). \tag{24}
$$
Para $H=E$ hay igualdad con error del mismo tamaño.

En efecto, sean $d$ el grado de $(n^u,n^b]$ y $c'=s/s_{u,b}$. Usando (8), Cauchy y los segundos momentos de (3),
$$
 \mathbb E 1_E|D^2-(c'd)^2|\ll_b\sqrt{w+n^{2v-1}} .
$$
En $E$ la diagonal $d$ tiene media sin renormalizar $\le 2w$. El término $d(d-1)$ se anula fuera de $E$ y en cada intervalo sus parejas se cuentan por resto chino con error a lo sumo uno por pareja ordenada. En la unión de $B$ intervalos disjuntos se paga $O(B n^{2b-1})$ tras dividir por $n$. El término de masa que falta por quitar las parejas iguales es $O(n^{-u})$ y se absorbe. Restringir a $H$ solo disminuye el lado izquierdo de la igualdad sobre $E$. Esto prueba (24).

Tomo $B_0=\lfloor n^{1-2v}\rfloor$. Para **cualquier** elección de $A_y\in\mathcal A_{B_0}$ se sigue
$$
 \boxed{\Pr(X\in A_Y)\ \le\
   \frac{s^2 n}{Z}\,\mathbb E_\mu\ell(A_Y)+
        O\big(w^{1/3}+n^{-\theta/6}+n^{-(v-u)}\big).} \tag{25}
$$
Basta combinar (4) con $a=v$ y (24) con $b=u+(v-u)/2$. En la banda del §5.3 se absorbe el último término en el anterior. En todo caso el error tiende a cero si $w\to0$. El coeficiente es entonces $\le2+o(1)$ para $H_T$ y $1+o(1)$ para $H=E$ por (3) y $\mathbb E1_E D\le2w$. En este último caso (25) vale también en sentido inverso con el mismo error. Para $B=n^{1-2v+o(1)}$ subsiste la conclusión con $o(1)$ si $w\to0$, usando (4) primero con $a<v$.

En particular se pueden marcar por cada $y$ hasta $B_0$ valores enteros de **desplazamiento**, usando todas las clases, y permitir un error de radio $\delta n^{2v}$ en cada uno. Sus ventanas sobre $X$ tienen longitud relativa total a lo sumo $2\delta+n^{-2v}$. En el recorte de la ficha y bajo $w\to0$, incluso el mejor de estos procedimientos acierta con probabilidad $\le4\delta+o(1)$ para $\delta$ fijo. Si $H=E$ la cota baja a $2\delta+o(1)$.

### 7.2. Un criterio pendiente

Para concretar el paso que queda, fijo la banda y las mallas casi iguales del §5.3. Tomo $H_T$ del §1.1. Bastaría dar un $\delta\in(0,1/4)$ y una $\tau>0$ tales que, en toda hipotética sucesión con $w\to0$, para infinitos tamaños se pudieran elegir conjuntos $R_y$ de a lo sumo $B_0$ enteros con
$$
 \frac1{Z^2}
 \sum_{i:\,m_i>0}\frac1{m_i}
 \sum_{\substack{x,y\in H_T\\ I_i(x)I_i(y)=1}}
 D(x)D(y)\,1_{\{\operatorname{dist}(x-y,R_y)\le\delta n^{2v}\}}
 \ \ge\ 4\delta+\tau. \tag{26}
$$
Para $R_y$ vacío el sumando señalado vale cero. Por (25) tal estimación excluiría $w\to0$. La misma estrategia admite una ganancia fija sobre $2\delta$ trabajando con todo $E$. Solo se ensaya una cara de la discrepancia. Tampoco se necesita que dos llegadas usen los mismos centros. En (26) se ve qué peso tiene cada salto que se cuenta, incluso la diagonal.

No he demostrado (26). La selección de todas las tiras de §5.1 gasta del orden de $n/p^2$ ventanas por primo activo antes de agruparlas. Para un exponente $a<v$ fijo el coste de una sola familia de períodos con $p\le n^a$ ya supera $B_0$. Restringirse a $p$ comparables a $n^v$ solo da masa recíproca $o(1)$ por (3) y masa de etiquetas $o(1)$ por (7). Un ensayo posterior sería agrupar, para cada llegada, los valores de $hp^2$ **de primos diferentes** según los retornos de peso alto $D(x)/m_i$ que realmente tengan, y medir la ganancia después de fusionar ventanas solapadas. El ejemplo aleatorio de §6.1 da ventaja $o(1)$ a esta escala pese a tener los saltos verdaderos. Para la banda del ejemplo, su marginal de posición también se acerca a la longitud en esas uniones, por el primer recuento de piezas de §6.1 con $k=n^{1-2v+v/2+o(1)}$ y el encaje de bordes. Por ello un intento de (26) tendría que usar alguna consecuencia del régimen de pérdida pequeña.

Excluir esas sucesiones en una sola banda con $u\ge1/e$ daría algún $c_0>0$ tal que $w\ge c_0$ para toda elección y todo $n$ grande, por extracción. Para un corte fijo $\xi$ entre $\exp(-1-c_0)$ y $1/e$ en [el enunciado original](../../../docs/STATE.md), el número total de incidencias por sitio es $\log(1/\xi)+o(1)$ por (3) y $\pi(n)=o(n)$. El exceso por sitio es al menos el de la banda incluida, así que la proporción cubierta sería a lo sumo $\log(1/\xi)-c_0+o(1)<1$. Por monotonía y paso al extremo se obtendría $\limsup\varepsilon_n\le\exp(-1-c_0)$. Esta implicación es condicional. No obtengo un $c_0$ ni una nueva cota general de primer orden.

## 8. Relevo, procedencia y controles

**Alcance de la entrega.** Prueba escrita de autor y comprobaciones aritméticas en Python. Queda por hacer la lectura matemática independiente de esta versión. No hay cambios en Lean ni en el estado del proyecto. Para revisar primero comprobaría el promedio de (13) con los dos signos de $z$, el orden del reemplazo del grado en (15), la retirada de masa en (16) y el dominio del argumento adicional para (19). Este último solo interviene en la extensión de (18) y de la parte inferior de (20). La pregunta pendiente es (26), con su primer obstáculo en §7.2.

Se usó la ficha B-237, los relevos pertinentes, el estado, el diario y la tabla de intentos en la copia indicada al principio. La pregunta de B-231 §7.1 y la advertencia de su lectura sobre el flujo son el punto de partida. Para comparar con (19c) de B-227 en la banda de B-231 se mantienen $1/e\le u<v<1/2$ fijos y $\theta=\min(3u-1,1-2v)/1000$. No se invoca esa estimación como premisa en ninguna banda. La prueba propia de (6) reutiliza ideas de B-227 y (9) de esta nota reproduce el argumento lineal de B-152. Para §5.2 se cotejaron los apartados citados de B-218, su alcance, la lectura de los pasos geométricos y el antecedente de momento de banda. No se realizó una nueva auditoría completa de esos paquetes.

**Fuentes.** Las cinco primeras huellas SHA-256 son las de la ficha. Las demás documentan las lecturas auxiliares y programas.

```text
71bcfb712205487f9d7e99931e2d74f5a5d4227d3c393a78223eeae5126bfcce  research/packets/marca_alta/informe.md
1336b2b726fa3068e5867b72dfe963904d2c73378769f988723e1fecd42dd8b2  research/reviews/lectura_marcas/informe.md
8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03  research/packets/energia_espectral/informe.md
22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21  research/packets/estructura_filas/informe.md
696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4  research/packets/incidencias_altas/alcance.md
f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d  research/packets/incidencias_altas/informe.md
c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec  research/reviews/lectura_incidencias/informe.md
82723ef8b0938c1e9426e892e8b19b31ea0f5aad88f8bd6c4ccc077940d69ac0  concentracion/ronda6/momentobanda.md
a9735229967bfdcaae66649e0b9b37b591c5d8c5e724b9cf9d5a36d87d50f689  research/packets/marca_alta/verificar.py
77c772bed3e9e9526f73fb42cf52ff5a1c48a64d50ec3d5996968ed12dfa1211  research/reviews/lectura_marcas/control.py
ca53dbae5e9d8e930bd2c3fb29bb68512ae212d6f076577e8d198d211ac056bb  research/packets/flujo_real/verificar.py
```

Al cotejar la referencia local `main` en `e29d1fe2c975536910c4de3301813012010887d2`, versiones 73/10/118, las fuentes y controles anteriores de otros paquetes permanecían idénticos a los de esta rama. Se habían añadido allí los alcances de B-227 y B-231, que reconocen las lecturas previas. No hay remoto configurado. No se cambió la base de producción.

**Reproducción.** Python 3.12.14, biblioteca estándar, sin archivos de entrada en el programa propio. Se ejecutaron los tres programas con y sin `-O` y se repitió el propio pasando su ruta absoluta desde el subdirectorio del paquete. En cada pareja se espera 0 y después 10.

```sh
for opt in '' '-O'; do
  for f in research/packets/marca_alta/verificar.py research/reviews/lectura_marcas/control.py research/packets/flujo_real/verificar.py; do
    python3 -B $opt "$f"
    echo "$?"
    python3 -B $opt "$f" --self-test
    echo "$?"
  done
done
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/flujo_real/verificar.py
git diff --check
python3 tools/check_public.py
```

En los dos controles de partida se obtuvo `CONTROL_OK`, código 0, y en sus mutaciones `VIOLATION: descuento de los extremos` y `VIOLATION: covarianza condicional de (9c)` respectivamente, código 10. En el [programa de esta nota](verificar.py) la salida fue idéntica en ambas modalidades de intérprete y desde los dos directorios.

```text
CONTROL_OK flujo ((157, 170, 40, 66, 1142, 357, 8, 4, 157), ('591/65536', (12, 14, 16), ('21/1937', '49/149', '3/91'))) frecuencias (466, 11208, 11208, 442, 1200) ventanas (135, 160, 45, 95) covarianzas (80, 40, 14, 6) modelo (882, '1/2', '5/72') exponentes (360, '13/125000', '13/250')
0
VIOLATION: marginal de regreso 1 36/149 147/596
10
```

* En los cinco perfiles verdaderos de $(3/8,7/16]$ se comprueban 170 cortes sobre 157 sitios en total. El de $2^{20}$ usa $H_T$ con tres centros y los otros cuatro usan $H=E$ en 4096 y 8192, con un centro o con clases variadas y giro de mallas. Hay 1142 pares ordenados de extremos distintos con salto y 357 caminos diagonales por etiqueta. Se ven ambos signos del resto no nulo en cuatro perfiles. El fallo provocado elige el regreso uniformemente por sitio, olvidando el grado. Conserva masa total pero cambia la marginal de $Y$ en el primer centro.
* El máximo sobre uniones se calcula por programación dinámica, con contraste exhaustivo en los conjuntos de hasta diez sitios. En cuatro perfiles un intervalo deja una ventaja estrictamente menor que la de todas las partes. Se contrasta el encaje de cuantiles con 66 apariciones de átomos grandes y el coste vectorial en 40 recortes de prueba con techos artificiales. En 157 llegadas se contrasta el recuento finito de parejas de una subbanda en (24) y su uso con dos ventanas, una centrada en la llegada y otra en un punto de discrepancia máxima con signo.
* Los controles de las frecuencias incluyen 466 candidatos de redondeo, 11208 expansiones de los pesos de (12) y otras tantas reducciones de (13), preservando los exponentes módulo uno. Hay 442 residuos negativos en el cambio de variable y 1200 comprobaciones del entero divisor. Se prueban 135 perfiles de envolventes, 95 de los signos examinados dan suma negativa y en 45 de las 160 varianzas la ventana supera el módulo.
* Para la comparación de §6.1 se enumeran las clases de 11, 13, 17 y 19 con desplazamientos que comparten hasta dos primos, añadiendo artificialmente de 9 a 12 impactos fijos en cada extremo. Se comprueban 80 reemplazos. En 40 falla la cota que omitiría los incrementos de la marca. Se obtienen 14 covarianzas positivas y 6 negativas. Se prueban (23) y la varianza del muestreo en un ejemplo de siete sitios con 882 muestras de subconjuntos, y se cotejan 360 elecciones racionales de exponentes en varias holguras de la prueba.

El control estricto del verificador dio cero errores y cero avisos. El control de espacios no dio diagnósticos, también comparando los dos archivos nuevos con el archivo vacío. El control público de la copia dio `Control local OK`. Estos cálculos comprueban identidades, ejemplos y errores de implementación. Las estimaciones uniformes y los límites requieren la prueba escrita.
