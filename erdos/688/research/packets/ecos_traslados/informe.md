# B-211 · Autocorrelaciones del exceso y restricciones sobre las clases desplazadas

Codex, `ecos_traslados`, 26 de diciembre de 2026. Argumento de autor para revisión. Base científica `d0118ce90a496fc6f1634b4fb2d1d7e3705b5975`, copia `b88628d1c27ddd141b19f5700f0ca5d3e56018e1`, versiones **49/7/78**. Reserva de productor `efcc534636d6b4833dc41c0920b9e6b0afc2c5bd284686f35b657805a79bfc64`. Solo referencia local.

**Pregunta inicial.** En una banda fija de exponentes $1/e<u<v<1/2$, una clase por primo, ¿la pérdida normalizada $w=o(1)$ obliga a un presupuesto sumable para las autocorrelaciones del exceso en traslaciones elegidas tras ver el perfil? Ensayo con el resto chino y la varianza de promedios trasladados de la unión. Compruebo los dos trozos al envolver, las diagonales divisibles y las colisiones en las cajas. Busco una contradicción en el límite $1/e$ o una condición adicional que descarte concentraciones. Como prueba en sentido contrario intento conservar los recuentos en filas sin paso prescrito.

**Antecedente decisivo.** La [ronda 5, §1, (2) y (5)](../../../concentracion/ronda5/afinidad.md), con [revisión favorable](../../../concentracion/ronda5/revisiones/afinidad.md), ya obtiene la suma para cardinal acotado en el corte límite y el tope individual $0{,}75938470\ldots$ para $0<|h|=o(n)$. Reconstruyo y amplío ese argumento. Los nuevos resultados principales son los siguientes.

* Para cualquier elección libre en la banda, el error de la suma en $d$ direcciones, contando ambos signos, es $O_d((w+\rho)^{2/(d+2)})$ para $d$ fijo. La suma sigue siendo $\le s+o(1)$ si $d=o(\log(1/(w+\rho)))$, con $s$ la suma de recíprocos y $\rho$ el error de recuento de §1. En progresiones se admite una longitud $o(1/(w+\rho))$. Hay una versión conjunta para reflexiones y pendientes racionales.
* Una desigualdad local de tres retardos y la integralidad de las sumas parciales bajan el tope de $R(h)/s^2$ a **$0{,}75935$** cuando $s\to1-\log 2$ y el orden cíclico de $h$ es al menos 3297. La prueba usa una ventana de 1649 sitios y aritmética racional. Las transformaciones afines con puntuaciones superiores a $0{,}7594$ se restringen a un único subgrupo de orden a lo sumo tres, con las hipótesis de §5.
* Se transfiere el control individual a las filas, simultáneamente para $o(1/w)$ consultas por primo de un repertorio común. El error excepcional se mide en masa recíproca. En las traslaciones pequeñas son puntuaciones de clases enteras. Para traslaciones cíclicas generales intervienen dos partes de clase.
* En un modelo de incidencia sin paso prescrito, incluso con parejas exactas, ternas únicas y control simultáneo de parejas desplazadas con error relativo de potencia, el presupuesto $s+o(1)$ **puede fallar ya con $O(\log(1/w))$ desplazamientos**. En consecuencia la escala general no se puede ampliar solo con esos datos.

Queda abierto si para clases aritméticas se fuerza alguna de las violaciones suficientes de §6. No obtengo una mejora incondicional de $1/e$.

## 1. Normalización y errores uniformes

Trabajo en $I=\{1,\ldots,n\}$ identificado por sus restos con $G=\mathbb Z/n\mathbb Z$. Escribo $E=n^{-1}\sum_{x\in I}$ y tomo las normas con esta probabilidad. Para cubrir también el caso límite basta que $P$ sea cualquier conjunto de $M$ primos en $(n^{u_0},\sqrt n]$ con $u_0>1/3$ fijo y $s=\sum_{p\in P}1/p$ separado de cero. Para cada $p$ se escoge una sola clase $a_p$, sin restricción de dependencia. Un subíndice de familia en el grado, el indicador o el exceso restringirá su cálculo a esa familia. Defino
$$
 X_p(x)=1_{x\equiv a_p\bmod p},\quad D=\sum_{p\in P}X_p,\quad U=1_{D>0},
 \quad g=D-U,\quad w=Eg,\quad \rho=M^2/n+n^{-u_0},\quad \epsilon=w+\rho .
$$
En la banda de la ficha se toman $P=(n^u,n^v]\cap\mathbb P$ y $u_0=u$. Para una permutación $T$ del ciclo escribo $R(T)=E g(x)g(Tx)$ y $C(T)=R(T)/s^2$. En las traslaciones por $h$ uso $R(h),C(h)$, incluida la identidad $h=0$. Siempre $R(T)=R(T^{-1})\ge0$. Las constantes pueden depender de $u_0$ y de una cota inferior positiva de $s$.

Para fijar los insumos analíticos reproduzco [B-72 §1](../adversaria/informe.md). Para $\Lambda(p^j)=\log p$ y $\Lambda=0$ fuera de las potencias primas, $\sum_{m<d\le2m}\Lambda(d)\le\log\binom{2m}m\le 2m\log2$ por la valoración del factorial. Sumando en bloques diádicos se obtiene $\sum_{d\le X}\Lambda(d)=O(X)$ y $\pi(X)=O(X/\log X)$ al separar en $\sqrt X$. Al expandir $\log(\lfloor X\rfloor!)$ y sustituir los pisos por $X/d$ se pierde $O(X)$. La comparación con la integral de $\log t$ y la convergencia de $\sum_{j\ge2}\log(j)/(j(j-1))$ para retirar las potencias superiores dan $\sum_{p\le X}(\log p)/p=\log X+O(1)$. La sumación parcial contra $1/\log t$ da $s=\log(v/u)+O_{u_0}(1/\log n)$ en una banda completa, uniformemente para $u_0\le u<v\le1$. En particular $s=O(1)$ y $\rho=o(1)$.

Una clase tiene $n/p$ sitios con error absoluto $\le1$. Dos clases de distintos primos fijan una clase módulo su producto porque el paso de una es invertible en la otra. Por tanto
$$
 |ED-s|\le M/n,\qquad
 |R(0)+w-s^2|\le M^2/n+\sum_Pp^{-2}.
 \tag{1}
$$
La segunda usa $g^2+g=D(D-1)$. Para $1\le h<n$, las partes $x\le n-h$ y $x>n-h$ suman respectivamente $h$ y $h-n$. El error de los pares de primos distintos es $\le 2M^2/n$. Cada parte admite coincidencias de un mismo primo solo entre los divisores del salto entero de esa parte, a lo sumo dos por $3u_0>1$. Contando las clases diagonales y suprimiendo la diagonal en $s^2$ se obtiene
$$
 \big|E D(x)D(x+h)-s^2-s1_{h=0}\big|
 \le e_1:=\frac{2M^2+M}n+(4+s)n^{-u_0}+4/n
 \qquad (h\in G).
 \tag{2}
$$
La identidad se incluye por (1). Siempre $0\le E[D(D\circ T)]-E[U(U\circ T)]-R(T)\le2w$ por los dos términos mixtos, de modo que
$$
 \left|\operatorname{Cov}(U,U\circ T)-s1_{T=\mathrm{id}}+R(T)\right|
 \le E_0:=e_1+2w+(2s+M/n)(w+M/n)
 \tag{3}
$$
para traslaciones. Además $\sum_{h\in G}R(h)=nw^2$ exactamente. Una cota de tamaño constante en el ciclo entero requeriría $nw^2=O(1)$.

### 1.1. Mapas afines y coste de un centro

Sea $T(y)=(Ay+B)/C$ **módulo $n$**, con $A,C$ unidades módulo $n$, $1\le |A|,C\le H\le n^{u_0}$ y $0\le B<n$. El cociente se evalúa con el inverso de $C$ en $G$. Si $T$ es distinto de la identidad, se tiene, uniformemente,
$$
 |E D(y)D(Ty)-s^2|\ll w+H\rho . \tag{4}
$$
En efecto, para cada levantamiento $Cz=Ay+B+kn$, con $y,z\in I$, el parámetro $y$ describe una progresión de paso $C/\gcd(A,C)$ y $z$ otra de paso firmado $A/\gcd(A,C)$, cuando hay soluciones. Los valores de $k$ son $O(H)$ y las longitudes suman $n$. Los dos pasos son invertibles en cada primo de $P$. En cada progresión las parejas de primos distintos cuestan un redondeo por pareja. Para el mismo primo, la coincidencia requiere
$$
 F_k(a_p)\equiv0\bmod p,\qquad F_k(y)=(A-C)y+B+kn.
$$
Esta forma es no nula como polinomio, pues de lo contrario $T$ sería la identidad. Para la familia $J$ de esos primos, de masa $t$, vale $D_J(y)\le3$ fuera de la posible raíz entera, ya que $|F_k(y)|\ll n^{1+u_0}<n^{4u_0}$ eventualmente. Ahora
$$
 st\le E D_J(D-1)+M^2/n+\sum_{p\in J}p^{-2}
 \le 3w+2M^2/n+s n^{-u_0}. \tag{5}
$$
Fuera de la raíz, $D_J(D-1)=D_J g\le3g$. La raíz cuesta a lo sumo $M^2/n$ en la media. Esta comparación con **todo** $D$ da error lineal en $w$. Al contar la diagonal en una progresión de longitud $m_k$ se pagan $\le m_k t+M$ incidencias. Sumar demuestra (4). Así (3) se extiende con error $O(w+H\rho)$.

## 2. Cajas con colisiones, suma y espectro

Sean $\gamma_i$ permutaciones distintas y supóngase que (2) vale para cada $\gamma_i^{-1}\gamma_j$ con error $e'$ en vez de $e_1$. Uso las copias $D_i(x)=D(\gamma_i^{-1}x)$ y análogas. Para cualesquiera pesos $b_i\ge0$, el cuadrado de $\sum b_iD_i$ domina la suma de los cuadrados de $\sum b_iU_i$ y $\sum b_ig_i$. Al restar la media al cuadrado de la unión, queda
$$
 \sum_{i,j}b_i b_j R(\gamma_i^{-1}\gamma_j)
 +\operatorname{Var}\Big(\sum_i b_iU_i\Big)
 \le s\sum_i b_i^2 + \eta\Big(\sum_i b_i\Big)^2,\quad
 \eta=e'+2s(w+M/n).
 \tag{6}
$$
Para pesos enteros se puede descontar al menos $\{z\}(1-\{z\})$ por la varianza, con $z=EU\sum b_i$. Basta promediar $(Y-\lfloor z\rfloor)(Y-\lfloor z\rfloor-1)\ge0$ para la suma entera $Y$.

La matriz $\mathcal R=(R(\gamma_i^{-1}\gamma_j))$ es de Gram, con entradas no negativas. En (6) se pueden usar los módulos de un vector complejo para acotar su forma cuadrática. Por Cauchy, en $k$ mapas,
$$
 0\le\mathcal R\le(s+k\eta)\mathrm{Id},\qquad
 \sum_i R(\gamma_i^{-1}\gamma_j)^2\le(s+k\eta)R(0).
 \tag{7}
$$
La segunda sale de $\mathcal R^2\le(s+k\eta)\mathcal R$. Para un subgrupo finito de traslaciones de tamaño $k$ el autovalor máximo es la suma de $R$ en el subgrupo, por las sumas de filas. Si $k$ es fijo y $s\to s_0$, $w\to0$, esa suma es $\le s_0-\{ks_0\}(1-\{ks_0\})/k+o(1)$ por (6). Con esos mismos límites de masa y pérdida, para un desplazamiento de orden creciente cualquier límite simultáneo $r_j=\lim R(jh)$, $j\in\mathbb Z$, tendrá por §2.1
$$
 \sum_j r_j\le s_0,\qquad
 0\le \sum_{j\in\mathbb Z} r_j e^{ij\theta}\le s_0
 \quad\text{para todo }\theta .
$$
En efecto, el límite de las formas sobre los vectores $e^{il\theta}/\sqrt m$, $1\le l\le m$, da al ampliar $m$ la serie absoluta con pesos triangulares que tienden a uno. La densidad espectral de la covarianza límite de $U$ es $s_0-\sum r_j e^{ij\theta}$ según (3). No se está intercambiando el límite con la suma en todo $G$.

### 2.1. Traslaciones

Tómese un conjunto $J$ de traslaciones **distintas**, contenido en $\{0,\pm h_1,\ldots,\pm h_d\}$. El conjunto $J$ puede variar con $n$ y con la elección de las clases. Para cada entero $L\ge2$,
$$
 \boxed{R(0)+\cos\frac{\pi}{L+1}\!
       \sum_{h\in J\setminus\{0\}}R(h)
 \le s+\eta\min(n,L^d),\qquad \eta=e_1+2s(w+M/n).}
 \tag{8}
$$

En $\{0,\ldots,L-1\}$ normalizo $v_j\propto\sin(\pi(j+1)/(L+1))$ para que $\sum v_j^2=1$ y extiendo por cero. La identidad para $v_{j-1}+v_{j+1}$ da $\sum v_jv_{j+1}=\cos(\pi/(L+1))$. En la caja producto pongo la probabilidad $\prod_i v_{j_i}^2$. Proyectándola por $j\mapsto\sum_i j_i h_i$ obtengo una probabilidad $\mu$ en el ciclo. Los pesos de (6) son $b_x=\sqrt{\mu(x)}$ **después** de agrupar las fibras. La suma $\sum b_x^2$ vale uno y $(\sum b_x)^2\le\min(n,L^d)$. Para cada generador,
$$
 \sum_x b_x b_{x+h_i}\ge \cos\frac{\pi}{L+1}.
$$
En cada fibra se aplica Cauchy a los pares de preimágenes separados por el vector coordenado, un emparejamiento parcial entre las dos fibras. Se suma sobre las fibras y se usa el cálculo del seno. Esto trata las relaciones aditivas y las vueltas sin ninguna hipótesis de inyectividad. Agrupar (6) por diferencia, retener cada diferencia pedida una sola vez y omitir las restantes por positividad prueba (8).

Tomando $L\asymp\epsilon^{-1/(d+2)}$ para $d$ fijo, la suma con el cero es $\le s+O_d(\epsilon^{2/(d+2)})$ cuando $\epsilon\to0$. Si $d=o(\log(1/\epsilon))$, se puede elegir $L\to\infty$ con $\epsilon L^d\to0$. El error sigue siendo $o(1)$. En una progresión $\{jh:|j|\le m\}$, el telescopado en norma dos da $\sum_i v_i v_{i+j}\ge1-j^2(1-\cos(\pi/(L+1)))$. Basta una caja de una dimensión, aunque se pidan todos los saltos. El error queda en $O((m\epsilon)^{2/3})$ para $m\ge1$, $m\epsilon\to0$, tomando $L\asymp(m^2/\epsilon)^{1/3}$. Las repeticiones se suprimen. El §7 contrasta la escala logarítmica para conjuntos sin estructura adicional.

### 2.2. Una sola suma para traslaciones, reflexiones y más pendientes

Sean $T_j(x)=r_j x+t_j$ ($1\le j\le d$) permutaciones distintas, con cada $r_j$ de signo arbitrario y magnitud racional representada por una de las fracciones positivas $a_l/c_l$ de una lista de longitud $r$, o por $1$. Todos los numeradores y denominadores son unidades módulo $n$. El término $t_j$ es arbitrario módulo $n$. Para $L\ge4$ pongo
$$
 B=\prod_{l=1}^r\max(a_l,c_l)^{L-1},\quad D_*=\prod_l c_l^{L-1},
 \qquad N_*=2L^r(LB)^d .
$$
Si $B\le n^{u_0}$, se tiene
$$
 (1-\pi^2/L^2)\sum_{j=1}^d R(T_j)
 \le s+O\big(N_*(w+B\rho)\big).
 \tag{9}
$$
Para la prueba considero el mapa de una caja de índices al grupo afín
$$
 \gamma(x)=D_*^{-1}\left(\sigma A(i)x+\sum_j z_j t_j\right),\quad
 A(i)=\prod_l a_l^{i_l}c_l^{L-1-i_l}.
$$
Uso signo $\sigma$ uniforme, índices $0\le i_l<L$ y $0\le z_j<LB$ con las probabilidades del seno al cuadrado de sus longitudes respectivas, todos independientes. Las pendientes relativas de dos imágenes tienen altura a lo sumo $B$, pues se cancela $D_*$. Por (4) se aplica (6) con $\eta\ll w+B\rho$ y soporte a lo sumo $N_*$.

Al componer por la derecha con $T_j$ se ajusta el signo, se incrementa en uno el índice de su fracción si procede y se suma $\sigma A(i)$ al $z_j$. Esta regla, donde cabe, es inyectiva porque del destino se recuperan primero el signo y los índices de las pendientes. El solapamiento de las raíces de las dos probabilidades se estima como en (8). Para cada signo y cada $i$ el coste de trasladar $z_j$ es $\le B^2(1-\cos(\pi/(LB+1)))$ por telescopado. El posible incremento de pendiente cuesta $\le1-\cos(\pi/(L+1))$. La suma de los dos costes es $\le\pi^2/L^2$. La agrupación por $\gamma^{-1}\gamma'$ en (6) da (9).

Con alfabeto **fijo** de pendientes, $d=o(\log(1/\epsilon))$ basta de nuevo, ya que $\log(N_*B)=O((d+1)L)$ y se elige $L\to\infty$ despacio. Para traslaciones y reflexiones basta $r=0$, $B=1$. No se asume aquí que toda pendiente fija sea invertible en todo tamaño.

## 3. Una desigualdad local para una dirección

Sean $\lambda=\cos(2\pi/5)=(\sqrt5-1)/4$ y $\kappa=(1-\lambda)/5$. Para $a_i\ge0$ de soporte finito en la recta, $A_j=\sum_i a_i a_{i+j}$, obtengo
$$
 A_1\le\lambda A_0+\kappa(A_0+2A_1+2A_2+2A_3).
 \tag{10}
$$
La ronda 5 tiene $(\sum_i a_i)^2$ en lugar del paréntesis. El ahorro de los pares a distancia $\ge4$ permite medir el defecto de igualdad.

**Prueba.** Fijando un intervalo que contiene el soporte, maximizo $F=A_1+2\kappa\sum_{j\ge4}A_j-\lambda A_0$ en el símplex $\sum a_i=1$. No puede haber cinco valores positivos consecutivos. En esos sitios la perturbación $v=(1,1,0,-1,-1)$ tiene suma cero y
$$
 F(v)=2-2\kappa-4\lambda>0.
$$
Los cambios de ambos signos con magnitud pequeña son admisibles y en media elevan $F$. Cada racha positiva restante cabe en cuatro sitios, y al completarla a cinco con ceros su $A_1$ es el del ciclo de cinco. En ese ciclo el promedio de los dos vecinos tiene autovalores $\cos(2\pi j/5)$, por las cinco exponenciales. Al separar la constante queda $A_1-\lambda A_0\le\kappa(\sum a_i)^2$ en la racha. Entre rachas no hay términos adyacentes y el pago adicional es a lo sumo $2\kappa$ por producto de masas de dos rachas. Así $F\le\kappa$, equivalente a (10) por homogeneidad.

Tomando $a_i=g(x+ih)$ en una ventana y promediando en $x$, al dividir por la longitud y ampliarla **para $n$ fijo** resulta
$$
 R(h)\le\lambda R(0)+\kappa\big(R(0)+2R(h)+2R(2h)+2R(3h)\big).
 \tag{11}
$$
Si el orden de $h$ es al menos siete, los siete desplazamientos del paréntesis son distintos al contar ambos signos. Con (8) se recupera el tope $\lambda+\kappa/s_0$ para $\limsup C(h)$ si $s\to s_0$ y $w\to0$. En el caso de casi igualdad (11) obliga a gastar casi todo el presupuesto en los tres primeros retardos de cada signo.

Para ciclos de longitud $m\ge5$ también usaré
$$
 \sum_{i\bmod m} a_i a_{i+1}\le\lambda\sum_i a_i^2+\kappa(\sum_i a_i)^2.
 \tag{12}
$$
Para cinco vale la diagonalización anterior. Para $m\ge6$ en el máximo sobre el símplex de la diferencia de los dos primeros términos no caben cinco positivos consecutivos, por la misma perturbación, ahora con ganancia $2-4\lambda$. Se puede cortar por un cero y aplicar la cota de cada racha.

## 4. La integralidad reduce el máximo individual

**Proposición.** Supóngase $w=o(1)$ y $s\to s_0\in[0{,}30685281,0{,}30685282]$. Para traslaciones de orden al menos 3297, elegidas incluso en función del perfil,
$$
 \boxed{\limsup C(h)<0{,}75935.} \tag{13}
$$
El intervalo contiene $1-\log 2$. Para ese valor $\lambda+\kappa/s_0=0{,}75938470\ldots$. Aquí la diferencia estricta proviene del indicador $U$. Se puede comprobar que la sola positividad y la cota espectral admiten el valor anterior. Para $s_0=1-\log 2$ tómense
$$
 a_j=\frac{1-\cos(2\pi j/5)+\sqrt{10s_0-3}\sin(2\pi j/5)}5
 \quad(0\le j\le4)
$$
y cero fuera. Son no negativos, pues fuera de cero el término $1-\cos$ es al menos $1-\lambda>0{,}69$ y la raíz menor que $0{,}27$. Por ortogonalidad $\sum a_j=1$, $\sum a_j^2=s_0$. Solo hay frecuencias $0,1,-1$ en el ciclo de cinco y $a_0=0$, por lo que la suma adyacente en la recta es $\lambda s_0+\kappa$. Así $r_k=s_0\sum_j a_j a_{j+k}$ satisface $r_0=s_0^2$, $\sum_k r_k=s_0$, tiene serie de Fourier entre cero y $s_0$ y da $r_1/r_0=\lambda+\kappa/s_0$. El paso que lo excluye usa el indicador.

### 4.1. Varianza por arriba

Tomo $L=1649$, $p_*=506$, $\xi=p_*/L$ y supongo por contradicción que en una subsucesión $C(h)$ tiende a un valor $\ge0{,}75935$. Paso a otro límite para la ley en $\{0,1\}^L$ de $(U(x+ih))_{0\le i<L}$ y las $L$ cifras $R(jh)$, posibles por compacidad en dimensión finita y (1). En esta sección $U_i$ son las variables límite, $s=s_0$, $r_j=\lim R(jh)$ y $v=s-s^2$. Por (1), (3) y (8),
$$
 EU_i=s,\quad \operatorname{Cov}(U_i,U_k)=s1_{i=k}-r_{|i-k|},
 \qquad r_0=s^2,\quad 0\le 2\sum_{j=1}^{L-1}r_j\le v .
 \tag{14}
$$
Para la última desigualdad se han pedido $2L-1$ traslaciones distintas, incluido el cero. La matriz de entradas $r_{|i-k|}$ es positiva semidefinida por ser límite de matrices de Gram. Probándola en $((-1)^i)$ y usando (14) resulta
$$
 4\sum_{\substack{1\le j<L\\ j\ \mathrm{impar}}}(1-j/L)r_j\le s.
$$
Por (11) el resto $\delta=v-2(r_1+r_2+r_3)$ satisface
$$
 0\le 2\sum_{4\le j<L}r_j\le\delta
 \le s-(0{,}75935-\lambda)s^2/\kappa<0{,}000024 .
 \tag{15}
$$
Los otros redondeos que usaré son
$$
 v<0{,}212695,\quad r_1>0{,}071499,\quad
 r_3\le\frac{s/4-(1-1/L)r_1}{1-3/L}<0{,}005268,
 \quad 0<s-\xi<2\cdot10^{-7}.
$$

Sean
$$
 Y_j=\sum_{i=0}^{j-1}(U_i-\xi),\quad
 \bar Y=\frac1L\sum_{j=0}^{L-1}Y_j,\quad X_j=Y_j-\bar Y,\qquad
 V=E\frac1L\sum_j X_j^2 .
$$
Por (14), para $l=|j-k|$,
$$
 \operatorname{Var}(Y_j-Y_k)
 =lv-2\sum_{d<l,\ d\ge1}(l-d)r_d
 \le l\delta+2(r_1+2r_2+3r_3).
$$
Se conservan los términos de los tres primeros retardos, usando $\min(d,l)\le d$. Promediar las diferencias al cuadrado con factor $1/(2L^2)$ y añadir la deriva de la media da
$$
 V\le v-r_1+r_3+\delta L/6+(s-\xi)^2 L^2/12 <0{,}1531 .
 \tag{16}
$$
Se usó $r_1+2r_2+3r_3=v-\delta-r_1+r_3$.

### 4.2. Varianza por abajo

Para $t$ real pongo
$$
 f_j(t)=\{-j\xi-t\},\quad b_j(t)=2f_j(t)-1,\quad
 Z(t)=\frac1L\sum_j b_j(t) X_j .
$$
La parte fraccionaria de $Y_j-t$ es $f_j(t)$ por la integralidad. Para un real $z$ con parte fraccionaria $f$ vale $z^2\ge(2f-1)z+f(1-f)$ porque $(z-f)(z-f+1)\ge0$. Escribo $d=t-\bar Y$. Al aplicar la desigualdad a $z=Y_j-t=X_j-d$ y promediar en $j$ obtengo
$$
 \frac1L\sum_j X_j^2\ge \frac16-\frac1{6L^2}+Z(t)-|d|/L-d^2 .
 \tag{17}
$$
En efecto, $p_*$ y $L$ son coprimos. Los $f_j$ recorren una malla $(i+\beta)/L$, $0\le i<L$, $0\le\beta<1$. Así $|\bar b|\le1/L$ y la media de $f_j(1-f_j)$ es $1/6-1/(6L^2)+\beta(1-\beta)/L^2$.

Para $a=3/25$ doy a $d\in[-a,a]$ densidad $\tau(d)=3(1-d^2/a^2)/(4a)$. Integra uno, su segundo momento es $a^2/5$ y $\int\tau^2=3/(5a)=5$. Aunque la fase $t=\bar Y+d$ mira la ventana, $Z$ es periódica de período uno y de integral cero para cada ventana. Periodizando la densidad desplazada y restándole uno en el período, su norma dos es $2$ por $2a<1$. Al integrar (17) y aplicar Cauchy en el producto de ventanas y fases **uniformes** se sigue
$$
 V\ge\frac16-\frac1{6L^2}-a/L-a^2/5
       -2\sqrt{E\int_0^1 Z(t)^2\,dt}. \tag{18}
$$

Para acotar el último término centro $b$ en los $L$ índices, escribiendo $b^\circ_j=b_j-\bar b$, y lo extiendo por cero. Pongo $A_i=\sum_{j>i} b^\circ_j$ para $i\in\mathbb Z$, nulo fuera de $[0,L-2]$. Entonces
$$
 L Z(t)=\sum_i A_i(U_i-\xi)
$$
sobre ese soporte. Por (14) y (15), para cada $t$,
$$
 L^2\operatorname{Var} Z(t)
 \le\sum_{d=1}^3 r_d\sum_i(A_i-A_{i+d})^2+2\delta\sum_i A_i^2 .
 \tag{19}
$$
Se expande el cuadrado con los tres primeros retardos y se paga $\delta\sum A_i^2$ de diagonal restante. Los retardos desde cuatro cuestan a lo sumo otro tanto por Cauchy y (15).

Para que los datos numéricos sean reproducibles, sean
$$
 u_j=2((-p_*j)\bmod L)+1-L,\qquad
 F_d=L^{-3}\sum_{j\bmod L}\left(\sum_{i=0}^{d-1}u_{j+i\bmod L}\right)^2 .
$$
Al integrar en $t$, el vector $b^\circ$ recorre uniformemente las rotaciones de $(u_j/L)$, pues la malla cambia de origen por un paso cuando $t$ aumenta $1/L$. El rango de las sumas prefijas de $u$ es 7448, menor que $5L$, y la suma total es cero. Así $|A_i|\le5$ para cualquier rotación. Como $A_i-A_{i+d}$ suma $d$ términos seguidos de $b^\circ$ con extensión por cero,
$$
 B_d:=\frac1L\int_0^1\sum_i(A_i-A_{i+d})^2\,dt
   =\frac{(L-d+1)F_d+2\sum_{1\le j<d}F_j}{L}.
$$
Hay $L-d+1$ bloques completos y dos de cada largo inferior en los extremos. Por suma entera, $B_1<0{,}334$, $B_2<0{,}484$, $B_3<0{,}352$. Es una lista de longitud 1649, recorrida directamente en [el control](verificar.py), función `phases`. Usando $r_2+r_3\le v/2-r_1$ y $|EZ(t)|\le 5|s-\xi|$, (19) da
$$
 E\int Z(t)^2\,dt\le
 \frac{0{,}334r_1+0{,}484(v/2-r_1)+50\delta}{L}
    +25(s-\xi)^2<0{,}00002544.
$$
De (18) resulta $V>0{,}1536$, contradictorio con (16). Esto prueba (13). El cálculo de las cotas usa solo desigualdades estrictas y racionales, con $\sqrt5$ entre dos múltiplos consecutivos de $10^{-12}$. Para encerrar $\log2$ uso los primeros quince términos de $2\sum_{i\ge0}3^{-(2i+1)}/(2i+1)$, con cola acotada por la geométrica tras extraer el denominador 31.

## 5. Qué mapas pueden repetir una puntuación grande

Supongo $w=o(1)$, $s\to s_*=1-\log2$. Todas las pendientes en este apartado se toman de una lista fija de racionales no nulos, en los tamaños en que las fracciones usadas tengan numerador y denominador invertibles. Los términos independientes siguen libres.

**Subgrupo.** Para todo $n$ suficientemente grande, todos los mapas de esa familia con $C(T)\ge0{,}7594$ están contenidos en un mismo subgrupo del grupo afín de orden a lo sumo tres. No hace falta que la familia sea cerrada por composición. Si contiene solo traslaciones $h$ con $\min(h,n-h)=o(n)$ uniformemente, de los mapas distintos de la identidad ninguno alcanza siquiera $0{,}75935$ eventualmente, por (13).

Para verlo, tomo una cadena $\gamma_0,\ldots,\gamma_{m-1}$ de mapas distintos, con $m$ fijo, cuyas pendientes pertenecen a una lista fija. Los productos de longitud acotada de una lista fija también sirven. Las variables $g_i=g(\gamma_i^{-1}x)$ satisfacen $E g_i g_j=R(\gamma_i^{-1}\gamma_j)$. Si cierran un ciclo con todos los pasos derechos de puntuación $\ge0{,}7594$, para $m\ge5$ se aplica (12) y luego (6) con pesos uno. Esto daría, al tomar límite,
$$
 0{,}7594\le\lambda+\kappa/s_*=0{,}75938470\ldots ,
$$
imposible. Para $m=4$, $\sum_i g_i g_{i+1}=(g_0+g_2)(g_1+g_3)\le(\sum_i g_i)^2/4$. La varianza entera de (6) da
$$
 0{,}7594\le (s_*-\{4s_*\}(1-\{4s_*\})/4)/(4s_*^2)<0{,}70 ,
$$
otra contradicción. Los números se encierran con las mismas series y raíces de §4.

Si un mapa de puntuación grande tiene orden $\ge4$ acotado, sus potencias dan uno de estos ciclos. Si el orden crece, las primeras $m$ potencias dan una cadena para cada $m$ fijo. Cortando la secuencia por fuera y usando (10) con el cuadrado de la suma en lugar del paréntesis, el lado izquierdo pierde solo el factor $1-1/m$. Al hacer crecer $m$ tras el límite en $n$, se obtiene la misma contradicción. Este razonamiento por subsucesiones cubre órdenes que varían con $n$.

Quedan las involuciones y los elementos de orden tres. Dos involuciones distintas $S,T$ de puntuación grande producen el ciclo alternante
$$
 1,S,ST,STS,(ST)^2,\ldots
$$
de longitud $2\operatorname{ord}(ST)\ge4$. En efecto, $\langle ST\rangle$ y $\langle ST\rangle S$ son disjuntos, pues un grupo cíclico contiene a lo sumo una involución. Para longitudes crecientes sirven de nuevo las cadenas iniciales. Un mapa de orden tres de pendiente fija $A/C$ tiene $n\mid A^3-C^3$, así que eventualmente es una traslación. Tales traslaciones pertenecen al único subgrupo aditivo de orden tres, cuando existe. Si además hay una involución $S$ de puntuación grande, esta normaliza ese subgrupo por unicidad. Para $T$ de orden tres el ciclo $1,T,T^2,T^2S,TS,S,1$ usa solo $S,T,T^{-1}$ como pasos derechos. Los seis mapas son distintos y llegamos a la contradicción anterior. Se prueba el enunciado.

### 5.1. Excepciones simultáneas entre los primos

Sea $S\subset P$ de masa $\alpha$ separada de cero, $f=g/s$, $f_S=g_S/\alpha$. Para $q\in P\setminus S$ y cualquier permutación $T$ de $I$ uso
$$
 Z_q(T)=q E X_q(x) f_S(Tx).
$$
En este párrafo $C(T)$ sigue siendo $E f(x)f(Tx)$ y **no** se necesita que la permutación sea afín. Para cada $\gamma>0$ fijo y cualquier repertorio común $\mathcal H$ de permutaciones, si $w=o(1)$, se tiene
$$
 \sum_{\substack{q\in P\setminus S\\ \exists T\in\mathcal H:\ |Z_q(T)-C(T)|\ge\gamma}}\frac1q
 \ll_{\gamma,\alpha,s} |\mathcal H| w+1/\log n .
 \tag{20}
$$
El último sumando se puede suprimir en la banda fija estrictamente inferior a la raíz. Las constantes usan las cotas inferiores fijas de las masas, y la elección de $\mathcal H,S$ puede depender de todas las clases. En particular para $|\mathcal H|w=o(1)$ la desviación máxima tiende a cero en medida recíproca.

Para probarlo refino [B-102 §1](../distancia/informe.md) reteniendo el tamaño de un subconjunto $J$ de masa $t$. El mismo cálculo que (5) y $U_J g\le g$ dan
$$
 E g_J g\ge ts-w-t n^{-u_0}-|J|M/n,\qquad
 \|g_J-tf\|_2^2
 \le (|J|+tM/s)^2/n+2(t/s)(w+t n^{-u_0}).
 \tag{21}
$$
Para la segunda se usan (1) y su versión en $J$, omitiendo los términos negativos de las normas. En particular $\|f_S-f\|_2\ll\sqrt{\epsilon}$ y ambas normas son acotadas. Para cualquier $J\subseteq P\setminus S$,
$$
 \left|\sum_{q\in J}\frac{Z_q(T)-C(T)}q\right|
 \le w/\alpha+\|f_S\|_2\|g_J-tf\|_2+t\|f\|_2\|f_S-f\|_2 .
$$
Aquí el pago de $U_J$ usa $0\le U_J\le1$ y $E f_S\le w/\alpha$.

Retiro una sola vez $q>\beta\sqrt n$ con $\beta>0$ fijo suficientemente pequeño en función de $\gamma$ y las masas. Cuestan $O_\beta(1/\log n)$ por la cota para $\pi$, y no hay ninguno en la banda fija de la ficha eventualmente. Entre los restantes, para cada $T$ separo por signo los que se desvían al menos $\gamma$. En cada conjunto $|J|/\sqrt n\le\beta t$, y (21) permite absorber todos los términos proporcionales a $t$ salvo $O(\sqrt{tw})$. Queda $\gamma t/2\ll w+\sqrt{tw}$ y por tanto $t\ll_\gamma w$, incluidas las masas nulas. Sumando resulta (20).

Para una traslación $0\le h<n$, $Z_q(h)$ usa en $y>h$ la clase $a_q+h$ y en $y\le h$ la clase $a_q+h-n$. Para un representante firmado $|h|=o(n)$, la puntuación de la **clase entera**
$$
 H_q(a_q+h)=\frac qn\sum_{\substack{y\in I\\y\equiv a_q+h\bmod q}} f_S(y)
$$
difiere de $Z_q(h)$ en $O(|h|/n+q|S|/(n\alpha))=o(1)$ uniformemente. Se mayoran las dos partes discrepantes por el grado de $S$ y se cuentan por resto chino, usando $q\notin S$. Por tanto, si $s\to s_*$ y $|\mathcal H|w=o(1)$ para traslaciones no nulas de tamaño uniformemente $o(n)$, fuera de masa $o(1)$ las puntuaciones de todas esas clases son $\le0{,}75935+o(1)$. La clase real tiene puntuación $1+o(1)$ fuera de masa $o(1)$ aplicando (20) a la identidad. Una tolerancia que tienda a cero se obtiene por diagonalización sobre tolerancias fijas. Para mapas afines generales, fuera de masa $o(1)$ todos los $Z_q(T)$ que superen $0{,}7594+\gamma$ con $\gamma>0$ fijo se restringen al mismo subgrupo del apartado anterior. No se identifica una unión de trozos con una clase completa fuera del régimen de borde pequeño.

## 6. Dos criterios aritméticos para mejorar $1/e$

Si $w$ está uniformemente separado de cero por $c>0$ en una banda fija interior a $(1/e,1/2)$ para todo $n$ grande, entonces
$$
 \limsup_n\varepsilon_n\le \exp(-1-c).
$$
En efecto, para cualquier corte fijo $\theta$ estrictamente entre $\exp(-1-c)$ y el extremo inferior de la banda, la capacidad normalizada es $\log(1/\theta)+o(1)<1+c$ por §1 y un redondeo por primo. Una cobertura requeriría al menos $1+c$ porque la pérdida crece al añadir clases. Se usa monotonía para el supremo, sin dar por supuesto que se alcance.

1. **Suma de solapamientos.** Fijemos $w_0,\zeta>0$ y un entero $d$. Bastaría que, para todo $n$ grande y todo perfil en la banda con $w\le w_0$, hubiera $d$ traslaciones junto con sus opuestas y el cero, tomadas sin duplicar, en las que la suma de $R$ fuera $\ge s+\zeta$. Para explicitar el ahorro, sea $S_0$ una cota superior fija de $s$ y elíjase $L\ge2$ con $(1-\cos(\pi/(L+1)))(S_0+\zeta)\le\zeta/2$. Entonces (8) da eventualmente $w\ge\min(w_0,\zeta/(8S_0 L^d))$, pues $e_1+2sM/n=o(1)$. Esta condición solo pide solapamientos del exceso. La identidad $\sum R=nw^2$ extendida a todos los desplazamientos no proporciona tal concentración.
2. **Poda de listas.** Se puede fijar una banda con $s\to s_0$ en el intervalo de (13). Por ejemplo, tomar $u=e^{-1}\exp(10^{-9})$ y $v=\tfrac12\exp(-10^{-9})$. Se parte en $S$ y $P\setminus S$ de masas separadas de cero. Para cada elección de las clases de $S$ se calcula $H_q(z)$ en todos los residuos de cada $q\notin S$ de la banda. Con $\tau>0$ fijo y una lista común de hasta $K$ enteros $0<|h|\le b_n=o(n)$, se conservan solo los residuos con
   $$
       H_q(z)\ge1-\tau,\qquad
       H_q(z+h)\le0{,}75935+\tau\quad\text{para todos los }h\text{ de la lista}.
   $$
   Bastaría que para **cada** elección en $S$ y todo $n$ grande se pudiera escoger una de esas listas que dejara sin residuo una masa de primos $\ge\beta>0$ fija. En caso contrario a la conclusión de pérdida positiva habría una sucesión con $w\to0$, y (20) junto con (13) conservaría la clase real fuera de masa $o(1)$ para la lista escogida, contradicción. La lista puede depender de $S$. Tampoco se necesita extender la prueba a todas las clases de $P$ antes de escogerla.

Estos criterios no establecen sus antecedentes. La [proyección por listas de la ronda 3](../../../concentracion/ronda3/listas.md), [B-196](../choque_entre_bandas/informe.md) y el [alcance de B-204](../../reviews/entera_cuarta/alcance.md) tratan el coste de todas las opciones. Aquí se prohíbe un segundo valor grande en desplazamientos relacionados entre primos, con un umbral estrictamente menor que uno. Una primera opción aislada puede pasar esta prueba. Si hay una sola diferencia adversa por primo y son todas distintas, (20) no da pérdida positiva sin otro argumento. El [ejemplo de B-97](../trasladofila/informe.md) advierte además que prescribir todos los retornos de una única raíz puede costar masa despreciable.

## 7. Obstrucción a ampliar la escala solo con los momentos

Fijo $0<s_0<1$, un entero $K>1/s_0$, y hago crecer un primo impar $q$. Construyo en el ciclo de tamaño $n=q^{19}$ indicadores $X_e$ con $P_*=q^7$ como tamaño formal de cada módulo y $m q^6$ etiquetas, $m=\lfloor s_0 q\rfloor$. La masa es $s=m/q$. Cumplen las siguientes propiedades.

* Cada fila tiene $n/P_*$ sitios, dos distintas se cortan en $n/P_*^2$ y ninguna terna se repite. Se tiene $w\asymp1/q$.
* Para toda traslación no idéntica y también para todo mapa $T(x)=ax+b$ con $a$ y $a-1$ unidades módulo $n$,
  $$
     \begin{aligned}
     E D(x)D(Tx)&=s^2+O(q^{-5}),\\
     E D_A(x)D_F(Tx)&=|A||F|/P_*^2+O(q^{-5}),\\
     E X_e(x)X_f(Tx)&=P_*^{-2}(1+O(q^{-2})).
     \end{aligned}
     \tag{22}
  $$
  Las cotas son simultáneas para cualesquiera dos subfamilias $A,F$ y dos etiquetas $e,f$, incluida $e=f$. El error agregado es del orden de $(m q^6)^2/n$. Estos mapas contienen eventualmente todas las pendientes racionales no nulas de cualquier lista fija, con las traslaciones no idénticas cuando la pendiente es uno.
* Existe un conjunto $J$ de $O(\log q)$ traslaciones, incluido el cero, con
  $$
      \sum_{h\in J} R(h)=K s_0^2+o(1)>s_0
      \quad\text{eventualmente}. \tag{23}
  $$

Por ejemplo $K=4$ sirve cerca de $1-\log 2$. El exponente $7/19$ está entre $1/e$ y $1/2$. El ejemplo preserva las hipótesis **de momentos** que llevan a (8), con error de potencia. Se tratan filas del mismo tamaño sin los pasos ni los orígenes aritméticos. En (22) el error para cada pareja puede superar un sitio y la diagonal no tiene la estructura de divisibilidad de los primos. Tampoco se construyen aquí particiones completas de todos los residuos.

### 7.1. Las cuotas que hay que realizar

Reproduzco la parte de incidencias del [modelo de la ronda 8](../../../concentracion/ronda8/campoTernas.md), usado también en [B-70](../armonicosp/informe.md) y [B-196 §6.1](../choque_entre_bandas/informe.md). Sobre $\mathbb F_q$, sean $U',V,W\in\mathbb F_q^6$ con $U'_6=0$ y $Y,Z\in\mathbb F_q$. Sea $B$ una matriz alternante invertible de tamaño seis, por ejemplo tres bloques de tamaño dos con filas $(0,1)$ y $(-1,0)$. Tomo $m$ valores distintos no nulos de $t$ y todas las etiquetas $(t,z)$ con $z\in\mathbb F_q^6$. La fila exige
$$
 U'+tV+t^2W=z,\qquad Y+tZ=z^\mathsf{t}BW .
$$
Quedan libres las primeras cinco coordenadas de $V$, las seis de $W$ y $Z$. Para $t\ne r$, dos primeras ecuaciones dan $U'=z-t(z'-z)/(r-t)+trW$ y fijan $V$ dado $W$. Así $W_6$ queda fijada y las segundas ecuaciones fijan $Y,Z$. Hay $q^5$ encuentros. Tres etiquetas con parámetros distintos fijan $U',V,W$ por interpolación y luego $Y,Z$, y dos del mismo parámetro son disjuntas.

Por alternancia la condición tras sustituir $z$ es lineal en $t$ con coeficientes $Y-U'^\mathsf{t}BW$ y $Z-V^\mathsf{t}BW$. Ambos se anulan en un conjunto de $n/q^2$ sitios, de grado $m$ y con $q^{11}$ sitios por etiqueta por la libertad de $Z$. Fuera, el grado es cero o uno. Para las parejas de cada mismo parámetro se añaden $q^5$ sitios de grado dos por pareja en huecos exclusivos, un total
$$
 J_2=m\binom{q^6}{2}q^5=O(n/q).
$$
Caben porque al inicio hay al menos $(1-s)n$ huecos. A cada etiqueta se quitan de sus sitios simples $(q^6-1)q^5<q^{11}$, disponibles entre $q^{12}-q^{11}$. Así las parejas y ternas tienen los recuentos indicados. En **cada nivel de grado** $l$, todas las etiquetas tienen el mismo número de incidencias. Se obtiene el perfil de exceso
$$
 g=(m-1)1_{\mathcal C}+1_{\mathcal J},\qquad
 |\mathcal C|=n/q^2,\quad|\mathcal J|=J_2,\quad \mathcal C\cap\mathcal J=\varnothing.
 \tag{24}
$$
La unión $U$ ha de contener los dos conjuntos y tener tamaño $n(s-w)$. Basta realizar estas cuotas y permutar luego los sitios de cada grado.

### 7.2. Bloques de aciertos múltiples y compensación exacta de la covarianza

Tomo $d=\lceil A\log q\rceil$ con $A$ una constante suficientemente grande en función de $K,s_0$. Usaré $h_1,\ldots,h_d$ de forma que los $2d(K-1)$ residuos $\pm j h_i$, $1\le j<K$, sean distintos y no nulos. Llamo $J$ a su conjunto más el cero. Se fijan tras el cálculo del espectro.

Para que una fila elegida al azar dentro del modelo pueda tener los recuentos de §7.1, empiezo por imponer las proporciones de grados en esperanza. Para cada par $(x,i)$ activo, independientemente, el bloque $\{x+jh_i:0\le j<K\}$ con probabilidad $p$ tal que
$$
 (1-p)^{dK}=1-q^{-2}=:b .
$$
Sea $P_x$ el indicador de pertenencia a algún bloque. Tiene media $q^{-2}$. Para $x\ne y$, la covarianza $\omega(y-x)$ de $P_x,P_y$ es cero salvo en $\pm j h_i$. En tal caso los dos conjuntos de decisiones comparten $K-j$ índices y
$$
 \omega_j=b^2\big(b^{-(1-j/K)/d}-1\big)
        = q^{-2}(1-j/K)/d+O_K(q^{-4}/d).
$$
Se calcula con los indicadores de ausencia y se expande en $q^{-2}$ con derivada segunda $O(1/d)$, por ejemplo escribiendo $b^{2-(1-j/K)/d}-b^2$.

Tomo otros indicadores $J_x$ independientes entre sí y de los bloques, con media $\nu=J_2/(nb)$. Usaré además indicadores $B_x$ obtenidos de una normal conjunta independiente de ambos grupos. El grado propuesto es
$$
 D_x=m P_x+(1-P_x)(2J_x+(1-J_x)B_x),\qquad
 g_x=(m-1)P_x+(1-P_x)J_x.
$$
Para $q$ grande $m>2$. Fijo la media $\beta$ de $B_x$ mediante
$$
 2\nu+(1-\nu)\beta=\mu=(s-m/q^2)/b .
$$
Es posible pues $\nu=O(1/q)$ y $\beta\to s_0\in(0,1)$. Entonces $\mathbf E D_x=s$ y $\mathbf E g_x=w=(m-1)/q^2+J_2/n$ como en (24). Las cuatro proporciones de los grados $0,1,2,m$ son las prescritas. Escribo $\mathbf E$ para esperanza aleatoria y $E$ para media de sitios.

Con $x\ne y$ y $\omega=\omega(y-x)$, el condicionamiento en los bloques da
$$
 \begin{aligned}
 \operatorname{Cov}(D_x,D_y)
   &=(m-\mu)^2\omega+(1-\nu)^2(b^2+\omega)\operatorname{Cov}(B_x,B_y),\\
 \operatorname{Cov}(g_x,g_y)&=(m-1-\nu)^2\omega .
 \end{aligned} \tag{25}
$$
La primera fórmula usa $\Pr(P_x=P_y=0)=b^2+\omega$. Así se puede compensar la covarianza del grado y conservar la del exceso.

Para dos normales estándar de correlación $t$, fijo el umbral $z$ con $\Pr(G_1>z)=\beta$ y pongo $\Psi(t)=\Pr(G_1>z,G_2>z)-\beta^2$. Se tiene $\Psi(0)=0$ y $\Psi'(0)=\phi(z)^2>0$ con $\phi$ la densidad normal. La derivada en cero de la densidad conjunta en $(x,y)$ es $xy\phi(x)\phi(y)$. Para $|t|\le1/2$ las derivadas primeras están dominadas por un polinomio en $|x|+|y|$ por $\exp(-(x^2+y^2)/4)$, directamente de la fórmula de la normal bivariante. La derivada de $\Psi$ es continua conjuntamente en $t,z$, y $z$ tiene límite finito. Para $q$ grande se pueden elegir números $c_j=O(1/d)$ con
$$
 \Psi(c_j)=-\frac{(m-\mu)^2\omega_j}{(1-\nu)^2(b^2+\omega_j)}
 \qquad(1\le j<K).
$$
Los $c_j$ no dependen de la elección de las direcciones.

Para escoger estas últimas uso el espectro
$$
 S(k)=1+2\sum_{i=1}^d\sum_{j=1}^{K-1} c_j\cos(2\pi kjh_i/n).
$$
Con $h_i$ uniformes independientes, para cada $k\ne0$ la contribución de cada $i$ es centrada, pues $q>K$ implica $kj\ne0\bmod n$. Está acotada en módulo por $C/d$. Por tanto $\Pr(S(k)<1/2)\le e^{-c d}$ con $c>0$ fijo. Para esta cota y los usos de diferencias acotadas más abajo basta observar que para una variable centrada de rango de longitud $u$, el logaritmo de su momento exponencial tiene segunda derivada a lo sumo $u^2/4$, por ser una varianza bajo cambio de pesos y comparar con el punto medio. Integrando dos veces y aplicando Markov se obtiene $\exp(-2t^2/\sum u_i^2)$ para una cola de tamaño $t$ en una suma de incrementos de media condicional cero. Si se revelan variables independientes y cambiar la $i$-ésima altera la función en a lo sumo $u_i$, las diferencias de medias condicionales tienen ese rango por acoplamiento de las continuaciones.

Contando también $k=0$, la fracción esperada con $S(k)<1/2$ es $\le 1/n+e^{-cd}$. Aumento $A$ para que sea $o(q^{-7})$. La probabilidad de colisión o cero en $J$ es $O_K(d^2/n)$, porque los coeficientes no nulos de módulo $\le2K$ son unidades para $q>2K$. Por Markov se fijan las direcciones con las distinciones pedidas y fracción excepcional $\le q^{-7}$.

La media de $S$ es uno. Reemplazo cada valor menor que $1/2$ por $1/2$ y divido el espectro por su nueva media. El cambio medio absoluto es $O(q^{-7})$ pues $S=O(1)$. Por inversión de Fourier en el ciclo, esto cambia cada coeficiente en $O(q^{-7})$. El nuevo espectro, real, par y acotado entre $1/3$ y una constante fija, da una matriz de covarianza circulante $Q$ de diagonal uno con esas mismas cotas de autovalores. La entrada a diferencia $h$ es el promedio de los valores del espectro por $e^{2\pi i kh/n}$, y las exponenciales diagonalizan la matriz. Para $h\ne0$ la entrada es $c_j+O(q^{-7})$ en $\pm jh_i$ y $O(q^{-7})$ en los demás. Doy a $B_x$ el valor uno cuando la coordenada $x$ de una normal centrada de covarianza $Q$ supera $z$. Por (25) y la derivada acotada de $\Psi$, para $x\ne y$ queda $|\operatorname{Cov}(D_x,D_y)|\ll q^{-7}$.

### 7.3. Una realización común y ajuste de las cuotas

Requiero error $O(q^{-7})$ en las proporciones de los cuatro grados, en $E D_xD_{Tx}$ para todos los mapas de (22) y en $E g_x g_{x+h}$ para $h\in J$, respecto de sus esperanzas. Estas medias son promedios en $x$. El número de pruebas es $O(n^2)$. Para el grado, los mapas permitidos tienen a lo sumo un punto fijo y por ello $\mathbf E E D_xD_{Tx}=s^2+O(q^{-7}+q^2/n)$.

Para lograr la precisión requerida sin aplicar una desigualdad de concentración a funciones discontinuas de una normal, escribo la normal conjunta como
$$
 V+\tfrac12 G',\qquad V=(Q-\tfrac14\mathrm{Id})^{1/2}G,
$$
con $G,G'$ normales estándar en $\mathbb R^n$ independientes. Condicionalmente en $V$, las marcas de bloque, las $J_x$ y las $B_x$ son independientes, y $\Pr(B_x=1\mid V)$ es una función de $V_x$ de constante de Lipschitz acotada. Cambiar una decisión afecta a lo sumo $K$ grados y cada prueba varía en $O_K(q^2/n)$. Hay $O(dn)$ decisiones. Por las diferencias acotadas de §7.2, la probabilidad condicional de desviación $>q^{-7}$ respecto de la media condicionada es
$$
 \le 2\exp(-c_K n q^{-18}/d)=2\exp(-c_K q/d).
$$
Esto basta para sumar todas las pruebas.

La media condicionada de cada prueba, como función de $G$, tiene constante de Lipschitz $\ll q/\sqrt n$. En efecto, al variar solo $V_x$, se acoplan las dos marcas $B_x$ con una uniforme común. La probabilidad de cambio es $\ll|\Delta V_x|$ y el grado varía a lo sumo en uno, lo que cuesta $O(q/n)$ en la prueba. Sumar, aplicar Cauchy y usar la norma acotada del operador que da $V$ prueba la afirmación. Estas funciones de $G$ son suaves, por ser sumas de productos de probabilidades normales.

Para tal función $F$ con constante $u$ vale
$$
 \mathbf E|F(G)-\mathbf EF(G)|^{32}\le C u^{32}.
$$
Por Jensen se introduce una copia independiente $\widetilde G$ y se integra la derivada a lo largo de $G\cos t+\widetilde G\sin t$, $0\le t\le\pi/2$. El vector velocidad es normal estándar e independiente del punto por la rotación ortogonal, así que la derivada condicionada en el punto tiene momento de orden 32 a lo sumo $u^{32}$ por el momento finito de la normal unidimensional. Jensen en la integral da la cota. Para desviación $q^{-7}$, la suma de las probabilidades en las $O(n^2)$ consultas es $O(n^2(q^8/\sqrt n)^{32})=O(q^{-10})$. Se obtiene una realización común.

Corrijo los grados de $O(n q^{-7})$ sitios para ajustar los cuatro tamaños enteros a los de §7.1, transfiriendo de cada nivel con superávit a los de déficit. El coste en cada producto medio es $O(q^{-5})$ por la cota de grado. Así se logra la afirmación del grado de (22). En los excesos, por (25),
$$
 R(\pm jh_i)=w^2+(m-1-\nu)^2\omega_j+O(q^{-5})
 =\frac{s_0^2}{d}(1-j/K)+O(q^{-2}+1/(qd)).
$$
Con $R(0)=s_0^2+O(1/q)$, sumar sobre $J$ demuestra (23) pues $1+2\sum_{1\le j<K}(1-j/K)=K$.

### 7.4. Subfamilias de etiquetas elegidas después de la permutación

Permuto uniformemente, de modo independiente en cada nivel de grado, los sitios del modelo de §7.1 entre los sitios prescritos. Pongo $M_*=m q^6$. Fijados dos subconjuntos de etiquetas $A,F$ y un mapa $T$ de (22), miro
$$
 Z=E D_A(x)D_F(Tx).
$$
Para cada nivel de grado $l$ y cada sitio de ese nivel, la media de $D_A$ es $l|A|/M_*$ por la regularidad de §7.1. Si los extremos de una arista pertenecen a niveles distintos, las dos variables son independientes. En un mismo nivel con $N_l$ sitios distintos, para dos sitios sin reemplazo la diferencia con el producto de medias es la covarianza de las dos funciones en un sitio uniforme, dividida por $-(N_l-1)$, por suma sobre pares distintos. Cuesta $\le l^2/(N_l-1)$ por arista si $N_l\ge2$. Hay a lo sumo $N_l$ de esas aristas y también a lo sumo un punto fijo en total. Sumando en los cuatro niveles y usando (22) para el grado,
$$
 \mathbf E Z=\frac{|A||F|}{M_*^2} E D(x)D(Tx)+O(q^2/n)
 = \frac{|A||F|}{P_*^2}+O(q^{-5}) .
$$

Es importante ahorrar en la suma de cuadrados de los cambios antes de pedir todas las subfamilias. Revelo las permutaciones de sitios en orden decreciente de
$$
 u_x=D(x)\big(D(Tx)+D(T^{-1}x)\big).
$$
Dos opciones al revelar el sitio $x$ se acoplan intercambiando en las continuaciones ese sitio y otro $y$ aún no revelado del mismo nivel, con $u_y\le u_x$. Los cambios en $Z$ se limitan a las aristas tocadas y cuestan $\le(u_x+u_y)/n$. Incluso para una arista que toca ambos, cada uno de sus dos posibles productos está entre cero y el mismo producto de grados. Por ello el rango de la diferencia condicional es $\le2u_x/n$. Además
$$
 \sum_x u_x^2\le 4m^2 \sum_x D(x)D(Tx)=O(q^2 n).
$$
Por la cota de §7.2, una desviación de $C q^{-5}$ cuesta $\le 2\exp(-c C^2 q^7)$. Se puede tomar $C$ fijo suficientemente grande para sumar sobre $4^{M_*}$ parejas de subconjuntos y $O(n^2)$ mapas, pues $M_*\le q^7$. Esto da la segunda estimación de (22).

### 7.5. Precisión relativa en cada pareja desplazada

Compruebo además el último enunciado de (22) en la misma aleatorización. Para cada $T$ dejo aparte su posible punto fijo. Las aristas $(x,Tx)$ restantes se parten en a lo sumo tres emparejamientos, alternando dos colores en cada ciclo y reservando otro color para la última arista de un ciclo impar. Las dos aristas dirigidas de un ciclo de dos usan colores distintos. Separo además por los grados $l,l'$ de sus extremos. En una parte con $b'$ aristas, las cantidades de orígenes con etiqueta $e$ y de destinos con $f$ son hipergeométricas de medias $u=b' l/M_*$ y $v=b' l'/M_*$. **Condicionadas en esas dos cantidades**, sus posiciones entre las aristas son dos subconjuntos uniformes independientes, incluso si $l=l'$ o $e=f$. Esto resulta de la invariancia bajo dos permutaciones arbitrarias de los orígenes y destinos, conjuntos disjuntos por el emparejamiento.

Para una hipergeométrica $X$ de media $u$ uso
$$
 \Pr(|X-u|\ge t)\le2\exp(-t^2/(4(u+t)))\qquad(t>0).
$$
Si se toman $b'$ elementos sin reemplazo, $\mathbf E e^{v'X}$ es el promedio de productos de $b'$ entradas de una lista de unos y $e^{v'}$, con índices distintos. Es a lo sumo la potencia $b'$ de la media. En efecto, igualar dos entradas conservando su suma no disminuye la suma de productos elementales, agrupando por cuántas de esas dos entradas se usan. Iterar con un máximo y un mínimo lleva a la lista constante porque la suma de cuadrados baja en la mitad del cuadrado del rango. Por tanto el momento está acotado por $\exp(u(e^{v'}-1))$. Markov con $v'=\pm t/(2(u+t))$ y $e^{v'}\le1+v'+v'^2$ para $|v'|\le1$ da ambas colas.

Las dos cantidades anteriores se desvían de sus medias en $O(\sqrt{u}\log q+\log^2 q)$ y $O(\sqrt v\log q+\log^2 q)$ con probabilidad de fallo menor que cualquier potencia inversa de $q$. Para $b'>0$, el producto de ambas cantidades dividido por $b'$ difiere de $b'll'/M_*^2$ en $O(\sqrt n\,q^{-9}\log q+\log^4 q)=o(q^3)$. En efecto $u,v=O(b' q^{-6})$, y se expanden los dos errores. Ese producto dividido por $b'$ es la media condicional del número de aristas con ambas etiquetas, también hipergeométrico. La cifra $b'll'/M_*^2$ es $O(q^5)$ porque la suma sobre las partes está acotada por $\sum_xD(x)D(Tx)/M_*^2=O(n/M_*^2)$. Una desviación adicional $q^3$ cuesta $\le2e^{-c q}$. Hay solo un número polinómico de mapas, parejas de etiquetas individuales y partes. Así se logra, con probabilidad tendente a uno y junto con §7.4, un error $O(q^3)$ frente a $\sum_xD(x)D(Tx)/M_*^2$ en todas las cuentas de parejas. Como $s=M_*/P_*$ y $n/P_*^2=q^5$, se obtiene el error relativo $O(q^{-2})$.

La permutación no cambia el grado, los recuentos sin trasladar ni la unicidad de ternas. La escala $d\asymp\log q$ es la de $\log(1/(w+q^{-5}))$. No se afirma que falle (8) en esa escala con su término de error explícito. Falla la sustitución incondicional del error por $o(1)$ para todos los conjuntos de ese tamaño bajo los solos datos del modelo.

### 7.6. Una frontera exacta del ejemplo

No se puede exigir en este ciclo independencia **exacta** entre todas las parejas distintas bajo toda traslación. De hecho con esas cuotas solo cabrían dos etiquetas. Para verlo, sea $F_e(X)=\sum_{x\text{ en la fila }e}X^x$. Los caracteres no constantes se agrupan por orden $q^r$, $1\le r\le19$. Si $F_e$ se anula en una raíz primitiva de orden $q^r$ se anula en todas, pues el polinomio
$$
 \Phi_r(X)=\sum_{j=0}^{q-1} X^{j q^{r-1}}
$$
es irreducible. En efecto $\Phi_r(1+X)$ es mónico, módulo $q$ es $X^{(q-1)q^{r-1}}$ por Frobenius, y tiene término constante $q$. Por el criterio de Eisenstein, una factorización mónica entera no trivial forzaría dos constantes divisibles por $q$ y, por tanto, un término constante divisible por $q^2$. Basta considerar factores mónicos enteros por el lema de Gauss, que aquí se obtiene despejando denominadores y usando que el producto de polinomios primitivos es primitivo por reducción en cada primo.

El producto de los $\Phi_r$ correspondientes a órdenes anulados divide $F_e$ en $\mathbb Z[X]$ por ser distintos y mónicos. Evaluar en uno da a lo sumo doce órdenes anulados, ya que cada factor vale $q$ y $F_e(1)=q^{12}$. Cada etiqueta necesita al menos siete de los 19 órdenes. La correlación exactamente constante de dos etiquetas fuerza el producto de sus coeficientes de Fourier, uno conjugado, a anularse en cada frecuencia no constante, por expansión de la correlación. Así los órdenes usados por las etiquetas tendrían que ser disjuntos y $3\cdot7>19$. Esta observación deja abierto el caso de un error acotado en número de sitios, que es el relevante para el intervalo.

## 8. Procedencia, comprobaciones y relevo

Leí en la copia las instrucciones, el estado, el obstáculo, las seis fuentes de B-211 y el programa de control heredado de B-204. Revisé también la comparación de §1 de B-72, las listas de la ronda 3, la afinidad y su dictamen de la ronda 5, y el modelo de ternas de la ronda 8. Consulté selectivamente las fichas y relevos relacionados, el diario, los intentos y otras discusiones. No usé como premisas los cálculos de caracteres de B-196 ni las afirmaciones más allá del alcance de B-204. Para los resultados de esta entrega se incluyen los recuentos, las desigualdades y el ajuste probabilístico. La idea inicial de aplicar promedios convexos de traslaciones proviene del encargo del orquestador y de la ronda 5. El ejemplo utiliza la construcción de incidencias de la ronda 8. La parte de espectro cíclico en §7.6 usa los criterios clásicos de Eisenstein y Gauss.

Al inicio `main` coincidía con la copia y no había remoto. La única diferencia de la base a la copia era la reserva del lote. En el cotejo posterior con `main` en `59e0664344c3d129240586ed8e3007f991145342`, versiones **49/7/81**, seguían idénticas la ficha y la reserva de B-211. Las diferencias atañían a B-208, B-210 y B-213 y a sus controles. Mantuve la copia encargada. Cotejé los siguientes SHA-256 en base, copia y esa referencia posterior.

~~~text
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
5150527b0713870482d6b841c6b902fc3c630d9df33ad577cca4dc7f8b23d4eb  research/packets/trasladofila/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
7a259986d83504e94ac2e99fd1e1015d407ce06e0ca20dc9c2b410fa9f21e701  research/reviews/entera_cuarta/alcance.md
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
ec8c9c9028ae6dbe8a09f4d385aa17ebbb62fcf77b87f887bb0ea769737dedf9  research/reviews/entera_cuarta/informe.md
f2642f4d879f6eefc658998ddd05d2498b4d418e5332de41bfb204d1b5a888b2  research/reviews/entera_cuarta/control.py
5a008a5af449b404ea3ed229c9f3262a14369f47a0adbe55f2ddf61371adbd1b  concentracion/ronda5/afinidad.md
56f5c8210f32b65dff1ed38bf7acedefaba3dad616d3d4619dbb8ec7d53bfd5f  concentracion/ronda5/revisiones/afinidad.md
b53fdea97fa359106aa8902bc38bf9e8fd1be74f6d5ab407fbe4154790dcd3f2  concentracion/ronda3/listas.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes controles.

~~~sh
dir=research/packets/ecos_traslados
for f in research/reviews/entera_cuarta/control.py "$dir"/verificar.py
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$dir"/verificar.py
python3 -B tools/verification/packet_gate.py run --script "$dir"/verificar.py --out "$dir"/gate0_receipt.json --timeout 10 --mem 2G
python3 -B tools/verification/packet_gate.py check --packet-dir "$dir" --require-receipt --strict-warnings
git diff --check
git diff --no-index --check /dev/null "$dir"/verificar.py
git diff --no-index --check /dev/null "$dir"/informe.md
git diff --no-index --check /dev/null "$dir"/gate0_receipt.json
python3 -B tools/check_public.py
~~~

En ambos programas las salidas normales sin y con `-O` fueron idénticas, código 0, y las dos falsaciones también coincidieron, código 10. En B-204 se reprodujeron los 404 bytes de SHA-256 `0e4c92d7bb4a1477a9c85e51a9189778834b4c98fe2aff65cb6c2d5610528e85` y el fallo del término $1/4$. En el [control propio](verificar.py), SHA-256 `1464685e334be69ed2d314d1f1b7d997f2a1953c8a0b5af1993bde523510e5b5`, las dos salidas distintas fueron

~~~text
CONTROL_OK perfiles (142, 12185, 8983, 1132) afines (186, 52) cajas (16, 35300) ciclos 29403 margen ('15187/20000', 1649, '7448/1649') enteros 2208 modelos [(3, 18, 216, 0), (5, 75, 4500, 3125)] puntas 19 covarianzas (58, 8) emparejamientos 23
VIOLATION: diagonal cíclica 17 [(3, 0), (5, 0)] 5 5 4
~~~

* Las 142 asignaciones y 12 185 traslaciones incluyen diagonales no vacías en 8983 casos de salto no nulo, y se ensayan 1132 subfamilias en (21). La falsación suprime la diagonal en el trozo que da vuelta. Para $n=17$, salto cinco y clases cero en 3 y 5, el punto 15 llega al 3, y se pierde una contribución. Se comprueban 186 trozos afines, incluidas 52 raíces enteras. Hay tamaños pequeños fuera de las bandas asintóticas.
* En las 16 cajas se permiten colisiones y se comparan las sumas por fibras con pesos enteros de forma $j(L+1-j)$ en lugar del seno, usando el defecto exacto de cada vector y el telescopado. Se agotan 29 403 ciclos de valores $0,1,2$ y longitudes de cinco a nueve en (10) periodizada y (12), con el signo de $a+b\sqrt5$ por cuadrados.
* La función `phases` comprueba el certificado de §§4–6 con fracciones y raíces enteras. En mallas de tamaño 5, 7 y 11 se comparan 2208 casos de la desigualdad puntual en (17). Las miniaturas de cuerpo finito usan dos coordenadas en vez de seis, con $n=q^7$, $P_*=q^3$ y $q=3,5$. Se comprueban el tamaño de las filas, los recuentos de parejas, la unicidad de ternas y la regularidad por grado tras la reparación.
* Se contrasta el soporte de diferencias de tres bloques, se verifica (25) por enumeración de las dos decisiones de cada tipo en 58 diferencias de un ciclo de 59 puntos y se comprueba la ley hipergeométrica condicional de §7.5 sobre las permutaciones de seis sitios. Para las decisiones se imponen directamente las leyes bivariantes de compensación. La existencia de una ley conjunta normal, la elección de direcciones y la concentración son argumentos escritos, no inferencias de esos ensayos.

El [recibo](gate0_receipt.json) de SHA-256 `e380b67e1d331573513c02e1b7e964d98f7950d4b9e8fff537bd7064b23befb5` registra 2,334 segundos y salida ordinaria de 244 bytes de SHA-256 `af65a90b9fb92a4ac53182ed18bebe64e320d55b6fee81d1ab98dda2edd07243`. Los controles de compuerta pasaron sin errores ni avisos. Las comparaciones directas de ficheros nuevos devolvieron 1 por diferencia sin diagnósticos de espacios. El control local dio «1970 archivos, 370 módulos, 198 lemas y objetivos, 70 investigaciones y 5 reservas. Control local OK.». Sin ejecución de Lean, auditoría global ni revisión independiente de autor.

**Primer paso siguiente.** Aislar el efecto de los **dos sitios** de error máximo por pareja de primos distintos al trasladar cíclicamente. Con la transformada normalizada por $1/n$, la cuenta por trozos de §1 y Parseval dan
$$
 \sum_{k\ne0}|\widehat X_p(k)|^2|\widehat X_r(k)|^2\le4/n^2\qquad (p\ne r).
$$
En efecto los coeficientes no constantes de la correlación son los productos con un factor conjugado, y se puede centrar restando $1/(pr)$ para acotar la suma. En §7.5 la precisión individual solo da $O(q^6/n^2)$. El ensayo sería imponer la cota $4/n^2$ en las parejas distintas de un modelo con los mismos recuentos y estudiar si aún admite (23). La obstrucción de §7.6 solo zanja el error cero en ese ciclo auxiliar. Incluso excluir (23) para primos reales sería una ampliación del presupuesto, y seguiría haciendo falta forzar alguna violación de §6. Las dos preguntas originales del #688 quedan abiertas.
