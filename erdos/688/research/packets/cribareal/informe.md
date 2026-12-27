# B-135 · Parejas con diferencias primas en la criba aleatoria

Codex-Orca B-135, 26 de diciembre de 2026. Argumento escrito del autor, pendiente de revisión independiente. Sin comprobación en Lean.

## Resultado

Fíjese un entero $y\ge2$. Para cada primo $y<q\le n/2$ se borra una clase uniforme, con independencia entre primos. Sean $H_0$ los supervivientes de $[1,n]$, $P$ los primos de $(n/2,n]$, $L=\log n$, $Q=n/L$ y
$$
 d=e^{-\gamma}\prod_{q\le y}(1-1/q)^{-1},\qquad
 c=\min(d,2),\qquad m=\frac{c}{2+c}.
$$
Los productos en $q$ son sobre primos. Sea $\nu$ el máximo número de parejas disjuntas de $H_0$ con diferencias distintas de $P$, y $W$ la relajación por pesos no negativos con carga máxima uno por punto y por primo. Entonces, en probabilidad,
$$
 |H_0|/Q\to d,\qquad \nu/Q\to m,\qquad W/Q\to m.
$$
En particular $W-\nu=o_{\mathbb P}(Q)$. Quedan sin emparejar $(d-2m+o_{\mathbb P}(1))Q$ puntos y $(1/2-m+o_{\mathbb P}(1))Q$ primos. Si además los primos libres se usan para puntos sueltos, la pérdida mínima de puntos es $(d-1/2-m+o_{\mathbb P}(1))Q$ por UI §2, pues $d>1$. Para $y=2$ y $y=3,4$ rige $m=d/(2+d)$, y para todo $y\ge5$ se alcanza $m=1/2$. Si se incluye $y=1$, el módulo 2 impide toda pareja para $n\ge4$.

## Insumos

Uso las siguientes formas de los teoremas clásicos, con logaritmos naturales.

* Mertens da $\prod_{q\le x}(1-1/q)\sim e^{-\gamma}/\log x$, con $\gamma=\lim_N(\sum_{j\le N}1/j-\log N)$. En particular $\sum_{q\le x}1/q\le\log\log x+O(1)$ tomando logaritmos.
* El teorema de los números primos en progresiones da, para cada entero **fijo** $k\ge1$ y cada clase reducida $a$, $\pi(x;k,a)\sim x/(\varphi(k)\log x)$. Se incluye $k=1$. Por diferencias, en intervalos $(\alpha n,\beta n]$ de extremos proporcionales fijos positivos hay $((\beta-\alpha)/\varphi(k)+o(1))Q$ primos de esa clase.
* Brun–Titchmarsh en la forma $\pi(x;k,a)\le 2x/(\varphi(k)\log(x/k))$ para $1\le k<x$ y $(a,k)=1$. Solo hace falta una constante absoluta en vez de 2 y $2\le k\le\sqrt n$, $x=n$.
* [UI §3](../aristascoste/informe.md), con su [alcance](../aristascoste/alcance.md), da en todo hipergrafo finito lineal 3-uniforme un emparejamiento de tamaño al menos $(1-\tau)T$ si hay pesos no negativos de masa $T$, grados a lo sumo uno y pesos individuales a lo sumo $(\tau/3)^2(\tau/9)(\tau/72)^2$, para $0<\tau\le1$. UI §2 da cobertura entera máxima $\min(|H_0|,|P|+\nu)$ al elegir una clase por primo alto, y el mismo mínimo con $W$ para la cobertura fraccionaria truncada a uno por punto.

El [modelo independiente de UD](../huecosaltos/alcance.md) no se aplica a los puntos de esta criba. Aquí se necesita concentración agregada y se prueba directamente. No se exige una asintótica de pares de primos ni uniformidad del término principal en módulos crecientes.

## 1. Tres cuentas de segundo momento

Escribo $\mathcal S=\{q:y<q\le n/2\}$,
$$
 V=\prod_{\mathcal S}(1-1/q)\sim d/L,\qquad
 B=\prod_{\mathcal S}(1-2/q)=V^2\prod_{\mathcal S}(1-1/(q-1)^2)\asymp_y L^{-2}.
$$
La última equivalencia de órdenes usa $q\ge3$ y la convergencia de la suma de los cuadrados recíprocos. Dos puntos a distancia $p\in P$ sobreviven con probabilidad $B$, pues $p$ es unidad en cada módulo de la criba.

En la tabla, $i$ recorre el conjunto indicado, $X_i$ es el indicador del suceso y $s$ su media. Se prolonga la definición de supervivencia por las mismas clases a todos los enteros. En la tercera fila se trabaja bajo la ley condicionada indicada.

| Cuenta | Índices | Suceso | $s$ | $N$ |
|---|---|---|---|---|
| Puntos | $1\le i\le n$ | sobrevive $i$ | $V$ | $n$ |
| Grado del primo $p\in P$ | $1\le i\le n$ | sobreviven $i,i+p$ | $B$ | $n$ |
| Grado de $x$ dado que sobrevive | $i\in P$ | sobrevive $x+\sigma i$, con signo fijo $\sigma=\pm1$ | $B/V$ | $Q$ |

Para cada intervalo fijo $J\subset[0,1]$ se cumple
$$
 \mathbb E\left(\frac1N\sum_{i/n\in J}(X_i/s-1)\right)^2=o(1) . \tag{1}
$$
La estimación es uniforme en $p,x,\sigma$. También vale con sumandos multiplicados por $f(i/n)$ para cualquier familia uniformemente acotada y equicontinua en $[0,1]$. En efecto, se aproximan las funciones por escalones en una partición fija. Para el error uniforme $\epsilon$ se mayoran los valores absolutos de los sumandos por $\epsilon(X_i/s+1)$, cuya suma normalizada tiene norma cuadrática $O(\epsilon)$ por (1) en el intervalo entero.

### Cálculo local

Para cada $q$ sea $D$ el conjunto de clases entre las que se sortea la prohibida, y $A_i$ las clases que debe evitar para que ocurra el suceso. En las dos primeras filas $D=\mathbb Z/q$ y $A_i=\{i\}$ o $\{i,i+p\}$. En la tercera, al condicionar, las elecciones siguen siendo independientes, uniformes fuera de $x$ en cada módulo. Tras restar $x$ y multiplicar por $\sigma$, $D=(\mathbb Z/q)^\times$ y $A_i=\{i\}$. Si $h=|A_i|$ y $r=|D|$, el cociente local del segundo momento respecto al cuadrado de la media es
$$
 R_q(i,j)=\frac{1-|A_i\cup A_j|/r}{(1-h/r)^2},
 \quad R_q-1=\frac{r|A_i\cap A_j|-h^2}{(r-h)^2}.
$$
Para $i$ fijo, la media de $R_q$ en $j$ uniforme sobre $D$ es uno, pues cada elemento de $D$ pertenece a $A_j$ con probabilidad $h/r$. En particular, si $q=3$ y se condiciona por $x$, los dos residuos posibles de paso dan cocientes 2 y 0 según coincidan o difieran. Se conserva esa restricción.

En las tres filas,
$$
 |R_q-1|\le 40/q^2+(40/q)\,1_{j\bmod q\in E_q(i)},
$$
donde $E_q(i)$ contiene $i$ y, solo en la segunda fila, también $i\pm p$. Esto resulta de $r-h\ge q/3$, $h\le2$ y la fórmula anterior.

### Suma de los módulos

Por independencia entre módulos, $\mathbb E X_iX_j/s^2-1=\prod_{q\in\mathcal S}R_q-1$. Se expande como suma de $U_k=\prod_{q\mid k}(R_q-1)$ sobre $k>1$ libres de cuadrados con factores en $\mathcal S$. Para $k$ fijo, en las dos primeras filas $U_k$ tiene media cero en las clases de $j$ módulo $k$ por el teorema chino de los restos (las clases se identifican biyectivamente con las tuplas de clases locales). En la tercera tiene media cero en las clases reducidas. Por recuento de enteros o el teorema de los primos en progresiones fijas, la suma en $j/n\in J$ dividida por $N$ tiende a cero uniformemente en $i,p$, pues para $k$ fijo solo hay finitos perfiles locales.

Para justificar la expansión en promedio, la suma de $|U_k|$ sobre **todas** las clases de $j$ módulo $k$ es a lo sumo $160^{\omega(k)}/k$ por multiplicación de las cotas locales ($\omega$ cuenta divisores primos distintos). En la tercera fila basta sumar sobre las reducidas, pues todo $j\in P$ es coprimo con $k$. Para $1<k\le\sqrt n$ cada clase pertinente aporta a lo sumo $4N/\varphi(k)$ índices por conteo directo o Brun–Titchmarsh. La suma normalizada de valores absolutos para $K<k\le\sqrt n$ queda acotada por
$$
 4\sum_{k>K}\frac{320^{\omega(k)}}{k^2}=o_{K\to\infty}(1),
$$
usando $k/\varphi(k)\le2^{\omega(k)}$ y la convergencia por producto de Euler. Para $k>\sqrt n$ se cuentan incluso enteros, a lo sumo $n/k+1$ por clase. El coste normalizado es a lo sumo
$$
 L\sum_{k>\sqrt n}^{*}160^{\omega(k)}
 \left(\frac1{k^2}+\frac1{nk}\right)
 \ll L n^{-1/4}\sum_{k\ge1}\frac{160^{\omega(k)}}{k^{3/2}}
 +\frac L n\prod_{q\in\mathcal S}(1+160/q)=o(1),
$$
donde el asterisco mantiene las restricciones de la expansión y el producto es $O(L^{160})$ por Mertens. La cota incluye la diagonal. Sumando también en $i/n\in J$ y dividiendo por $N$ se obtiene (1), ya que hay $O(N)$ índices. En particular la medida de los puntos supervivientes a escala $1/n$, dividida por $Q$, converge contra cada función continua a $d$ veces la medida de longitud en $[0,1]$ en probabilidad.

## 2. Geometría y cota superior

Para $x+p=z$ pongamos $u=x/n$, $v=1-z/n$, $t=p/n$. Entonces $u,v\ge0$, $t>1/2$ y $u+v+t=1$. Los extremos pertenecen a mitades distintas. Si la masa normalizada de parejas es $s_0$, la distancia total normalizada por $nQ$ es al menos $s_0/2+s_0^2/2-o_{\mathbb P}(1)$ al usar primero los primos más cortos. Es a lo sumo $s_0-s_0^2/d+o_{\mathbb P}(1)$ al usar primero los puntos más cercanos a cada borde. En efecto, cada una de las dos sumas de distancias al borde dividida por $Q$ está acotada inferiormente por
$\int_0^{1/2}(s_0-dw)_+\,dw+o_{\mathbb P}(1)$, integrando la masa a distancia mayor que $w$. Se tiene $s_0\le d/2+o_{\mathbb P}(1)$ por capacidad. Para los primos se aplica lo mismo a $t-1/2$ con densidad uno. La convergencia de las cuentas acumuladas es uniforme por monotonía y partición fija arbitrariamente fina. Así $s_0=1/2+o_{\mathbb P}(1)$ exige $d\ge2$.

Más directamente, para $d\le2$ sean $a=1/(2+d)$ y $b=1/2+m$. Como $2a+b-1=1/2$, en cada arista
$$
 2[(a-u)_++(a-v)_++(b-t)_+]\ge1.
$$
Al sumar contra los pesos y usar las capacidades de vértices, (1) y el recuento de primos dan $W/Q\le 2da^2+m^2+o_{\mathbb P}(1)=m+o_{\mathbb P}(1)$. Para $d\ge2$ basta $W\le |P|$. La obstrucción geométrica vale igualmente para conjuntos deterministas con la misma convergencia espacial.

## 3. Acoplamiento que alcanza las tres capacidades

En todo el rango tomamos $a=1/(2+c)$, $b=1/2+m$. Queremos una medida de masa $m$ con marginales de densidad $c$ en $[0,a]$ para $u,v$ y uno en $[1/2,b]$ para $t$. Se cumple $m=ca\le2a$. Sean
$$
 A=(m/4,\sqrt{a^2/4-m^2/16},0),\qquad
 D=(m/4,-\sqrt{a^2/4-m^2/16},0).
$$
Para $S$ uniforme por área en la esfera unidad de $\mathbb R^3$, ponemos
$$
 u=a/2+A\cdot S,\qquad v=a/2+D\cdot S,\qquad
 t=1-a-(A+D)\cdot S.
$$
La proyección en cualquier dirección unitaria es uniforme en $[-1,1]$ por invariancia bajo rotaciones y porque el elemento de área en longitud azimutal $\theta$ y altura $z$ es $d\theta\,dz$ (el producto de las longitudes de las derivadas ortogonales de $(\sqrt{1-z^2}\cos\theta,\sqrt{1-z^2}\sin\theta,z)$ vale uno). Las normas son $a/2,a/2,m/2$ y $1-a=1/2+m/2$. Multiplicando la ley por $m$ se obtienen las marginales propuestas, incluso si $c=2$ y $u=v$.

Para cualquier $\epsilon>0$ fijo obtenemos una densidad continua $f(u,t)\ge0$ de soporte compacto interior a $u>0$, $t>1/2$, $v=1-u-t>0$, masa $M\ge m-\epsilon$ y cotas
$$
 \int f(u,t)\,dt\le c,\quad
 \int f(1-v-t,t)\,dt\le c,\quad
 \int f(u,t)\,du\le1. \tag{2}
$$
En efecto, retiramos la parte donde $u,v$ o $t-1/2$ valen menos de $3\delta$, de masa total a lo sumo $3\delta(2c+1)$. Sumamos a $(u,t)$ dos ruidos independientes de densidad triangular continua en $[-\delta,\delta]$, independientes de la ley recortada. Cada marginal es un promedio de traslaciones de la correspondiente medida recortada, para $v$ con el negativo de la suma de ruidos. Así se preservan las cotas y la convolución da continuidad incluso en el caso degenerado. Elegimos $\delta$ suficientemente pequeño antes de tomar $n\to\infty$.

## 4. Transferencia y redondeo

En la arista $(x,p,x+p)$ con ambos puntos supervivientes damos peso
$$
 w_{x,p}=\frac{f(x/n,p/n)}{n B}.
$$
Se extiende $f$ por cero fuera de su soporte. Este garantiza que toda contribución corresponde a puntos válidos. El máximo peso es $O_f(L^2/n)$. Denotemos por $G$ los grados antes del recorte.

* Para un primo $p$, la segunda fila de (1) da $G_p=\int f(u,p/n)\,du+o_{L^2(\mathbb P)}(1)$ uniformemente, sustituyendo la suma de Riemann por la integral por continuidad uniforme.
* Dado que sobrevive $x$ en la mitad izquierda, la tercera fila da
$$
 G_x=\frac{1}{LV}\int_{1/2}^1 f(x/n,t)\,dt+o_{L^2(\mathbb P\mid x\in H_0)}(1).
$$
Para $z$ en la mitad derecha se sustituye el integrando por $f(z/n-t,t)$ y se usa el signo negativo. El factor es $Q(B/V)/(nB)=1/(LV)$. La sustitución de la suma sobre primos dividida por $Q$ por la integral es uniforme en la posición por aproximación en una malla fija y el teorema de los primos.

Aquí los errores indican normas cuadráticas tendentes a cero con supremo sobre los parámetros, sin exigir concentración simultánea del máximo. Por (2) y $LV\to d\ge c$, la esperanza de $(G-1)_+$ es $o(1)$ por primo y $o(1)$ por punto condicionado a sobrevivir, por Cauchy–Schwarz. Hay $O(Q)$ primos y la suma de probabilidades de presencia de puntos es $nV=O(Q)$. Por tanto el exceso total es $o_{\mathbb P}(Q)$ por la desigualdad $\Pr(Z>r)\le\mathbb EZ/r$ para $Z\ge0$, $r>0$. Sumando los grados de los primos, la masa inicial es $(M+o_{\mathbb P}(1))Q$ por la misma estimación de errores absolutos y el teorema de los primos aplicado a la marginal continua.

Recortamos sucesivamente peso incidente solo por el exceso actual de cada vértice. Como los grados decrecen, se pierde a lo sumo el exceso total inicial. Las tres partes son disjuntas usando una copia separada para primos, y dos vértices determinan a lo sumo una arista por la ecuación de suma. Para cada $\tau>0$ fijo menor que uno el máximo peso acaba por ser menor que el umbral de UI. Su lema da
$$
 \nu/Q\ge(1-\tau)(m-\epsilon)-o_{\mathbb P}(1).
$$
Se fijan primero $\tau,\epsilon$ según la tolerancia deseada, después se toma $n$ grande. Junto con $\nu\le W$ y el §2 esto prueba el resultado. No hay tasa de error ni conclusión uniforme para cortes crecientes, ni para elecciones adversarias de las clases. El resultado solo describe la criba indicada y deja abiertas I y II.

## 5. Control finito

En esta carpeta, `python3 verificar.py --self-test` exige coste dual al menos dos en vez de uno y termina con `VIOLATION:` y código 10. Con `python3 verificar.py` se recupera el umbral correcto y se obtiene `CONTROL_OK` con código 0. Se usa aritmética racional para decidir las comprobaciones.

* Para $d=i/8$, $1\le i\le32$, se comprueban las identidades de la esfera y las masas, y para $d\le2$ el dual en $u,v$ múltiplos de $1/64$ no negativos con suma a lo sumo $1/2$.
* Para cada primo impar hasta 31 se recorren los residuos de ambas consultas, todos los pasos unitarios en la fila de colores y las tres fórmulas locales. Se comprueban la media y la cota de la cola.
* Para $10\le n\le23$, $y=2,3,5$ y las tres filas se enumeran todas las elecciones de clases. Se cotejan ambos momentos del recuento con las fórmulas de producto en 126 casos. La fila de colores toma el primer primo alto y la de vértices el punto 1 con signo positivo. Se restringen las cuentas al intervalo original.
* Las desigualdades $H_N-\log(N+1)<\gamma<H_N-\log N$ para la suma armónica $H_N$ se siguen por comparación de la cola con integrales de $1/x$. En $N=64$ se encierra $e^{H_N}$ sumando hasta grado 40 y acotando el resto por serie geométrica de razón $H_N/41$. Esto separa los tres valores de $d$ de 1 y 2, y la monotonía da el resto.

El recibo de packet_gate acredita la ejecución acotada del control normal. Los controles finitos no certifican los límites, la revisión entre familias ni una declaración en Lean.
