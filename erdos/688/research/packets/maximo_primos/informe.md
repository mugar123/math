# B-289 · Energía máxima con cuadrado uniforme y elección entre muchas mitades

Codex, `maximo_primos`, 27 de diciembre de 2026 UTC. Lote 159, encargo directo. Reserva `7af5baf5002e47095935fa5a02c7cae8e219118d`, copia `fda4e42653174103c41f5d44e85d8203ffd00c5b` en `r20/maximo_primos`, versiones 103/13/205. Prueba escrita de autor. Pendiente de revisión independiente.

**Resultado principal.** En el interior de [B-273](../energia_breve/informe.md) se puede exigir toda la precisión admisible del cuadrado y seguir alcanzando el máximo asintótico de energía $1/4$ sobre conjuntos de densidad decreciente. Bastan entradas reales de módulo uno. En el problema dual sirven señales positivas o nulas. Cualquier selección previa de primos de masa fija admite el ejemplo.

También se puede elegir la peor mitad **después** de ver la señal dentro de cualquier lista previa de tamaño $\exp(o(n^{1-\alpha}))$. Incluso exigiendo a la vez la energía de las ventanas de B-273 (27), una misma señal supera en toda esa lista el umbral necesario de B-273 (3) si $u>1/e$. La familia de **todas** las mitades derrota las señales construidas. Y el exponente más fuerte de B-273 (4) en el intervalo entero queda fuera del ejemplo. No se obtiene una asignación de clases ni se mejora $1/e$.

**Ensayo y crédito.** El orquestador sugirió progresiones cortas, signos cuadráticos y bloques de longitud apenas superior al radio de convolución. Partí de la obstrucción de B-273 (24). El ensayo podía fallar por interferencia entre frecuencias del cuadrado o porque la portadora cambiara el signo en el punto de concentración. Uso dos coordenadas y signos de rectas de un plano finito para tratar la portadora dentro de la transformación. La separación entre bloques se consigue cambiando el numerador. Una distribución sobre progresiones y una mezcla de cuadrados permiten imponer las condiciones simultáneas. El segundo sumando de la mezcla adapta el [anexo A de la lectura de B-273](../../reviews/lectura_energia_breve/informe.md). El criterio de parada era separar una exigencia de (3) con margen fijo o identificar la primera que impide la construcción.

## 1. Cuantificadores y cotas

Fijo
$$
 1/3<u<v<1/2,\qquad 2v<\alpha<1,\qquad N=\lfloor n^\alpha\rfloor,
 \qquad 0<\delta<1-\alpha .
$$
Sean $I=[1,n]\cap\mathbb Z$, $J=[N,n+1-N]\cap I$, $\mathcal P=\mathbb P\cap(n^u,n^v]$, $s_A=\sum_{p\in A}1/p$, $s=s_{\mathcal P}\to s_0=\log(v/u)$. Una mitad es un $A\subseteq\mathcal P$ con $|s_A-s/2|\le n^{-u}$. Hay alguna, por suma sucesiva de pesos menores que $n^{-u}$. Escribo $E=n^{-1}\sum_{x\in I}$, $\|g\|_2^2=E|g|^2$, $e(t)=\exp(2\pi it)$. Prolongo por cero las entradas de $I$ y uso en $\mathbb Z$ el núcleo real y par
$$
 K_A(j)=\frac{(N-|j|)_+}{N^2}\sum_{p\in A}(p1_{p\mid j}-1),\qquad
 T_Ag=K_A*g,\qquad L_A(g)=E|T_Ag|.
 \tag{1}
$$
Para $0<h<1$ la clase $\mathcal G_n(h,\delta)$ consta de las $g\ge0$ de norma $L^2$ igual a uno, soportadas en $J$ en a lo sumo $hn$ sitios, con
$$
 \Delta(g)=\sup_{\theta\in\mathbb T}|E(g^2-1)e(\theta x)|\le n^{-\delta}.
$$
Pongo $U_{A,\mathbb F}(h)^2=\sup E1_D|T_A f|^2$ para $D\subseteq J$, $|D|\le hn$, $f:I\to\mathbb F$, $|f|\le1$. Se usa $\mathbb F=\mathbb R$ o $\mathbb C$.

**Teorema 1.** Para todo $0<\zeta<s_0$ fijo y toda sucesión $A=A_n\subseteq\mathcal P$ con $s_A\ge\zeta$, existen $g_n\ge0$ de norma $L^2$ igual a uno con soporte de tamaño $o(n)$ en $J$, $\Delta(g_n)\le n^{-\delta}$ y entradas $f_n:I\to\{-1,1\}$ tales que
$$
 E g_n T_A f_n=1/2+o(1).
 \tag{2}
$$
Las estimaciones son uniformes en esas selecciones. Si $X_A(h)$ denota $\sup_{g\in\mathcal G_n(h,\delta)} L_A(g)$ o cualquiera de los dos $U_{A,\mathbb F}(h)$, entonces
$$
 \lim_{h\downarrow0}\liminf_{n\to\infty}\inf_{s_A\ge\zeta}X_A(h)
 =\lim_{h\downarrow0}\limsup_{n\to\infty}\sup_{s_A\ge\zeta}X_A(h)
 =1/2.
 \tag{3}
$$
Así el valor extremo en el límite para los **cuadrados** de las normas es $1/4$. No se afirma igualdad a tamaño finito ni con $h$ fijo.

**Teorema 2.** Fijemos para cada $n$ una familia no vacía $\mathcal L_n$ de mitades con $\log|\mathcal L_n|=o(n^{1-\alpha})$. Hay una misma $S\ge0$ de norma $L^2$ igual a uno, soporte $o(n)$ en $J$ y $\Delta(S)\le n^{-\delta}$ para la cual
$$
                \min_{A\in\mathcal L_n} L_A(S)\ge 1/4-o(1).
 \tag{4}
$$
Hay además otra señal $g$ con las mismas restricciones de norma, signo, soporte y cuadrado que satisface a la vez
$$
 \min_{A\in\mathcal L_n} L_A(g)\ \ge\ \frac{\sqrt{1-s_0}}4-o(1),
 \qquad
 \sum_{p\in\mathcal P}\sum_{a=1}^{p-1}
       \left(\frac1{p^2}-e_{p,a}(g)\right)_+=o(1).
 \tag{5}
$$
Aquí $e_{p,a}(g)$ es la suma de $|\widehat g(j/n)|^2$ sobre $0\le j<n$ con $\|j/n-a/p\|_{\mathbb T}\le R/n$, $R=(\log n)^3$, $\widehat g(\theta)=E g(x)e(-\theta x)$. La segunda condición implica B-273 (27), aun borrando centros de peso total $o(1)$ con peso $1/p^2$ cada uno, porque $\sum_p p^{-2}=o(1)$. Si $u>1/e$, entonces $s_0<1-\log 2\le1/3$ y $\sqrt{1-s_0}/4>1/6>s_0/2$. Basta $\log 2\ge2/3$, por integración o derivando $\log t-2(t-1)/(t+1)$ en $t\ge1$.

El §6.5 prueba (4)–(5) para la misma señal en todos los intervalos macroscópicos, con sus respectivas mallas. En el intervalo entero el §6.4 logra $\Delta(g)\le C N/n$ con una constante fija y permite listas de tamaño $\exp(a_* n^{1-\alpha})$ con $a_*>0$ fijo suficientemente pequeño si solo se busca superar $s_0/2$ con margen fijo para $u>1/e$. En (2), (4) y (5) puede limitarse la **salida** a $J$. En el §7 detallo por qué tanto $S$ como $g$ pierden la cota ante una mitad sin la lista previa. En el §8 comparo su cuadrado con el de la señal aritmética genuina.

### 1.1. El techo para entradas reales y complejas

La ortogonalidad aditiva y la cuenta de diferencias dan el símbolo
$$
 m_A(\theta)=\sum_{p\in A}\sum_{a=1}^{p-1} F_N(\theta-a/p),
 \qquad F_N(t)=N^{-2}\left|\sum_{j=0}^{N-1}e(jt)\right|^2 .
$$
Los centros están separados por $n^{-2v}$. Al ordenar por distancia, tras el más próximo, la distancia del término siguiente de índice $i\ge1$ es al menos $i n^{-2v}/2$. Por la serie geométrica $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$. Por tanto, con $\gamma=n^{4v}/N^2=o(1)$,
$$
 0\le m_A\le 1+O(\gamma),\qquad
 \|T_A-\tfrac12\mathrm{Id}\|_{\ell^2\to\ell^2}\le1/2+O(\gamma).
 \tag{6}
$$
La segunda cota es Parseval en la recta. A distancia $\gg n^{-2v}$ de todos los centros el símbolo es $O(\gamma)$. A distancia $o(1/N)$ de uno es $1+o(1)$, pues la media de sus exponenciales es $1+o(1)$.

Para $U$ basta aplicar (6) a $f$ y sumar $\|1_D f\|_2/2\le\sqrt h/2$. Para $L_A(g)$ se aplica a $g$ y se suma $E g/2\le\sqrt h/2$. Los dos techos son $1/2+\sqrt h/2+O(\gamma)$. Recortar la salida en $O(N)$ sitios de $I$ cuesta $O(\sqrt{N/n})$ en $L_A$ por Cauchy. En (2) la pareja ya está recortada por $g_n$. Por simetría y Cauchy, (2) minora tanto $L_A(g_n)$ como $U_{A,\mathbb R}(h)$ al tomar $D=\operatorname{supp}g_n$. Eso probará (3).

## 2. Un patrón finito de primos y compuestos en una progresión muy corta

**Lema.** Sean $0<\tau<1$, $c>0$, $B_0\ge1$ fijo y $D_+,D_-$ dos conjuntos finitos disjuntos de enteros. Si $\mathcal Q$ contiene al menos $cQ/\log Q$ primos de $[Q,2Q]$, existen para todo $Q$ suficientemente grande enteros $P,d$, $0<|d|\le Q^\tau$, tales que $P\in[Q,2Q]$ y
$$
 \begin{aligned}
 P+jd&\in\mathcal Q\cap\mathbb P &&(j\in D_+),\\
 P+jd&\text{ es compuesto} &&(j\in D_-).
 \end{aligned}
 \tag{7}
$$
Todos los números exigidos están en $[Q,2Q]$ y son coprimos con los enteros $1,\ldots,B_0$. Se permite paso negativo. El umbral es uniforme en $\mathcal Q$ y puede depender de todos los parámetros fijos.

La entrada externa especializada es el [teorema 3.1 de Conlon, Fox y Zhao, *A relative Szemerédi theorem*, arXiv:1305.5440v2](https://arxiv.org/pdf/1305.5440v2), 25 de noviembre de 2014, p. 8, (8), con la definición 2.8 en p. 5, (4), y las convenciones de pp. 3–4. En particular la hipótesis es una lista finita de **formas lineales**. Escribo y pruebo las estimaciones que hacen falta para un intervalo corto con origen grande. La idea de quitar primos pequeños y usar una suma de divisores al cuadrado sigue a [Green y Tao, *The primes contain arbitrarily long arithmetic progressions*, arXiv:math/0404188v6](https://arxiv.org/pdf/math/0404188v6), 23 de septiembre de 2007, pp. 35–37 y 42–43. Aquí uso un peso suave y deduzco su estimación directamente.

### 2.1. La versión relativa y el intervalo

Tomo enteros $a,b$ tales que $a+2\le\min(D_+\cup D_-\cup\{0\})$ y $b>\max(D_+\cup D_-\cup\{0\})$. Añado $a,a+1,b$ a $D_+$ formando $\mathcal D$. Escribo $k=|\mathcal D|\ge3$, $l=b-a$. Usaré el siguiente caso del teorema citado en $Z=Z'=\mathbb Z/M\mathbb Z$ con $M\to\infty$ y $\phi_j(t)=jt$ para $j\in\mathcal D$. Las diferencias generan $Z'$ por $a,a+1$. Para una función $\nu:Z\to[0,\infty)$ se requiere que el promedio del producto de $\nu$ en **cualquier subfamilia** de las formas
$$
 \sum_{i\in\mathcal D\setminus\{j\}}(i-j)x_i^{(\omega_i)},
 \quad j\in\mathcal D,\quad
 \omega\in\{0,1\}^{\mathcal D\setminus\{j\}}
 \tag{8}
$$
sea $1+o(1)$ con las $2k$ variables $x_i^{(0)},x_i^{(1)}$ uniformes independientes en $Z$. Son exactamente las aristas de tamaño $k-1$ y sus dos copias por variable de la definición 2.8. Entonces, si $0\le f\le\nu$, $\mathbb E_Z f\ge\eta>0$ con $\eta$ fijo, se tiene
$$
 \mathbb E_{x,t\in Z}\prod_{j\in\mathcal D} f(x+jt)\ge c(\mathcal D,\eta)>0
 \tag{9}
$$
eventualmente. Cada forma de (8) tiene parte lineal no nula y dos distintas tienen soportes de variables diferentes, así que no son proporcionales. También necesitaremos el mismo promedio $1+o(1)$ para $\nu$ en $x+jt$ con $j\in\mathcal D\cup\{j_0\}$, para cada $j_0\in D_-$. Sus vectores $(1,j)$ tampoco son proporcionales.

Tomo $M=\lfloor Q^{\tau/2}\rfloor$, $w=\log\log M$, $W=\prod_{p\le w}p=M^{o(1)}$, usando $W\le w^w$. Trabajo en una clase reducida módulo $W$ que contenga al menos $cQ/(\varphi(W)\log Q)$ de los primos dados, por el palomar. En su progresión de enteros de $[Q,2Q]$ tomo tramos consecutivos completos de longitud $m=\lfloor M/(4l+4)\rfloor$ en índices. Perder menos de $m$ primos al final es despreciable y quedan $O(Q/(Wm))$ tramos. En alguno hay $\gg_{c,l} MW/(\varphi(W)\log Q)$ primos dados. Lo escribo $C+Wy$, $0\le y<m$, con $(C,W)=1$. Extiendo esta fórmula a $0\le y<M$ para definir $\nu$ usando los representantes de $Z$. Los números de la extensión son positivos. No necesito densidad de primos en **cada** tramo.

### 2.2. Mayorante en cajas con origen arbitrario

Fijo una función real $\chi\in C_c^\infty((-1,1))$ con $\chi(0)>0$ e $\int_0^\infty\chi'(t)^2\,dt=1$, normalizando una función de prueba. Sean $m_0=\max(k2^{k-1},k+1)$, $R_0=M^{1/(100m_0)}$, $L=\log R_0$. Con $\mu$ de Möbius pongo
$$
 \nu(y)=\frac{\varphi(W)}W L
       \left(\sum_{d\mid C+Wy}\mu(d)\chi(\log d/L)\right)^2,\qquad
 A_0=\frac{\varphi(W)}W L\chi(0)^2 .
 \tag{10}
$$
Si $C+Wy$ es primo, supera $R_0$ y $\nu(y)=A_0$. Además $A_0\to\infty$ pues $W/\varphi(W)\le\prod_{2\le j\le w}(1-1/j)^{-1}\le w$. Tomo $f=A_0$ en los índices del tramo que dan primos de $\mathcal Q$ y cero en los demás. Tenemos $\mathbb E f\gg_{c,\mathcal D,\tau}1$.

Demuestro la media $1+o(1)$ de los productos mencionados tras (9). Primero tomo $1\le h\le m_0$ formas enteras afines $\psi_i$ sin reducción módulo $M$, con partes lineales fijas no nulas y no proporcionales dos a dos. Las constantes pueden variar. En una caja de índices enteros de lados $\ge M^{1/2}$ considero el producto de (10) con argumentos $C+W\psi_i$ positivos. Al abrir cada cuadrado hay $2h$ divisores $\le R_0$. Para cada tupla se reemplaza la proporción que cumple sus divisibilidades por la probabilidad módulo el m.c.m. $D\le R_0^{2h}$. El error es $O(D/M^{1/2})$ por la distancia a la uniforme en cada coordenada. Tras sumar y multiplicar por los factores de (10) cuesta
$$
               O(L^h R_0^{4h}/M^{1/2})=o(1).
 \tag{11}
$$
La probabilidad modular se factoriza por el teorema chino. Los primos $p\le w$ no pueden dividir los argumentos. Para $p>w$, una sola forma se anula con probabilidad $1/p$ y dos con probabilidad $1/p^2$. En efecto, eventualmente $p$ no divide un menor no nulo fijado para cada vector o pareja, y $W$ es invertible. Para más de dos índices basta la cota $1/p^2$.

Para calcular la suma modular escribo por inversión de Fourier
$$
 \chi(t)=\int_{\mathbb R}\rho(z)e^{-(1+iz)t}\,dz,
$$
con $\rho$ de decrecimiento más rápido que cualquier potencia, aplicando la inversión a $e^t\chi(t)$. Para cada par de divisores uso $s_i=(1+iz_i)/L$, $s_i'=(1+iz_i')/L$. Se puede sumar sobre todos los divisores cuadrados libres antes de integrar. En efecto el producto de Euler de los valores absolutos se acota por
$$
 \prod_p(1+C_h p^{-1-1/L})\ \le\ \zeta(1+1/L)^{C_h}\ll_h (1+L)^{C_h}.
$$
Cada selección local no vacía aporta como máximo $1/p$ de probabilidad y al menos un factor $p^{-1/L}$, con a lo sumo $2^{2h}-1$ selecciones. Tras integrar se recupera el corte. Por la misma cota, incluyendo el prefactor de (10), el coste de restringir todos los $|z_i|,|z_i'|$ a $\le\sqrt L$ es $o(1)$.

Para $p>w$ el factor local con signos vale
$$
 1-\sum_{i=1}^h\big(p^{-1-s_i}+p^{-1-s_i'}-p^{-1-s_i-s_i'}\big)
       +O_h(p^{-2}).
$$
Los tres términos para $i$ son las tres selecciones que solo lo usan a él. El cociente por
$\prod_i(1-p^{-1-s_i})(1-p^{-1-s_i'})/(1-p^{-1-s_i-s_i'})$
es $1+O_h(p^{-2})$. En consecuencia el producto total es
$$
 (1+O_h(1/w))\prod_i\left[
 \frac{\zeta(1+s_i+s_i')}{\zeta(1+s_i)\zeta(1+s_i')}
 \prod_{p\le w}
 \frac{1-p^{-1-s_i-s_i'}}{(1-p^{-1-s_i})(1-p^{-1-s_i'})}\right],
 \tag{12}
$$
donde el producto sobre $p\le w$ es, para cada $i$ en el rango truncado, $(1+o(1))W/\varphi(W)$. En logaritmo el error de sustituir los exponentes por cero es $O(L^{-1/2}\sum_{p\le w}(\log p)/p)=o(1)$ por integración sobre los segmentos desde cero. Para $\Re s>0$, $|s|=o(1)$, la suma de $j^{-1-s}$ difiere de su integral desde uno en $O(1)$ por integración de la derivada. Así $\zeta(1+s)=1/s+O(1)$ uniformemente.

Tras multiplicar por $((\varphi(W)/W)L)^h$ queda por cada pareja el factor
$$
          \frac{(1+iz)(1+iz')}{2+i(z+z')}
$$
con error relativo uniforme $o(1)$. Tiene crecimiento polinómico, así que la integral del error absoluto contra las $\rho$ tiende a cero y se puede extender de nuevo al dominio completo. Escribiendo el recíproco del denominador como $\int_0^\infty e^{-(2+i(z+z'))t}\,dt$, la integral contra $\rho(z)\rho(z')$ es $\int_0^\infty\chi'(t)^2\,dt=1$. Se justifican el intercambio y la derivación por el decrecimiento de $\rho$. Esto prueba la afirmación para cajas, uniformemente en el origen y en las constantes de las formas.

### 2.3. Reducción cíclica, retirada de compuestos fallidos y paso a enteros

Divido cada coordenada de $[0,M)$ en $\lfloor M^{1/4}\rfloor$ tramos enteros de tamaños casi iguales. En las cajas donde ninguna forma cruza un múltiplo de $M$ basta ajustar las constantes y aplicar §2.2. En las otras acoto el producto positivo sumando sobre todas las posibles reducciones de cada forma en la caja, en número acotado pues los coeficientes son fijos. Cada argumento reducido con una de estas constantes sigue siendo $O(M)$ en toda la caja y $C+W\psi_i>0$ pues $C\ge Q\gg WM$. La media queda acotada por §2.2. Para cada forma las cajas malas tienen proporción $O(M^{-1/4})$, fijando los demás intervalos y variando una coordenada de coeficiente no nulo. Solo $O(1)$ intervalos de esa coordenada pueden tocar uno de los $O(1)$ múltiplos posibles. Esto prueba todas las condiciones de (8) y las medias adicionales.

Por (9) hay $\gg M^2/A_0^k$ pares $x,t$ con todos los índices de $\mathcal D$ en la parte prima elegida. Los $t=0$ cuestan a lo sumo $M$, despreciable. Para $j_0\in D_-$, que $C+W((x+j_0t)\bmod M)$ sea también primo cuesta junto con lo anterior a lo sumo $(1+o(1))M^2/A_0^{k+1}$ por (10) y la media de $k+1$ formas. Se excluyen todos esos fallos y aún queda un par.

Sean $y_a,y_{a+1}$ los representantes en $[0,m)$ y $t'=y_{a+1}-y_a\ne0$. El entero $y_a+(b-a)t'$ es congruente con $y_b$ y difiere de él en valor absoluto en menos de $(l+1)m<M$. Por tanto son iguales. Todos los índices intermedios se levantan sin vuelta por interpolación, incluido cero. Tomar $P=C+W(y_a-at')$, $d=Wt'$ da (7) porque $Wm\le Q^\tau$ eventualmente y todos los valores son $>1$. La coprimalidad se sigue de $w\to\infty$. Esto prueba el lema, sin prescribir por adelantado el paso ni invocar una conjetura de tuplas de primos.

## 3. Una entrada acotada que concentra en una celda con signo positivo

Fijo un primo impar auxiliar $q$. En $\mathbb F_q^2$ asigno signos $+1,-1$ a las $q+1$ rectas por cero, por mitades. Sea $\sigma(\xi)$ el signo de la recta generada por $\xi\ne0$, y $\sigma(0)=0$. En $\mathbb T^2$ divido cada eje en $q$ intervalos semiabiertos de longitud $1/q$. La celda $(i,j)$ empieza en $(i/q,j/q)$. Defino
$$
 F\big|_{(i,j)}=\sigma(-j,i),\qquad Y=q\,1_{\text{celda }(0,0)} .
$$
En particular $F$ es real, $|F|\le1$, $FY=0$, $\int Y^2=1$. Para el vector entero $\xi=(r,l)$ escribo $\bar\xi$ para su reducción módulo $q$. Se cumple exactamente
$$
             \widehat F(\xi)=\sigma(\bar\xi)\widehat Y(\xi).
 \tag{13}
$$
En efecto, la suma discreta de Fourier de los valores de $F$ se obtiene sumando sobre cada recta de posiciones sin el origen. Para una recta la suma de las exponenciales es $q1_{\bar\xi\perp\mathrm{recta}}-1$. El $-1$ desaparece al sumar los signos de las rectas ortogonales. Si $\bar\xi\ne0$ queda $q\sigma(\bar\xi)$ y si $\bar\xi=0$ queda cero. Multiplicar por la integral del carácter en la primera celda da (13). La suma sobre la recta ortogonal usa el producto escalar usual, también cuando alguna recta coincide con su ortogonal. El signo es el mismo en dos vectores enteros proporcionales con reducciones no nulas, pues su determinante se anula módulo $q$.

En lo que sigue hago pequeño un parámetro fijo $\eta>0$. Elijo primero $q$ suficientemente grande en función de $\eta$. La energía de $\widehat Y$ donde $\bar\xi=0$ es $1/q^2$, pues los múltiplos de $q$ distintos de cero integran a cero en un escalón. Por (13), Parseval y $\int FY=0$,
$$
 \sum_{\sigma(\bar\xi)=+1}|\widehat Y(\xi)|^2=(1-q^{-2})/2 .
$$
La energía en toda la fila $r=0$ es $1/q$, por integración de $Y$ en la primera coordenada. Podemos prescindir de esa fila. Sea $F_K$ la media de Fejér producto de $F$, de pesos
$$
 b_\xi=(1-|r|/(K+1))_+(1-|l|/(K+1))_+ .
$$
Es real de módulo $\le1$ por positividad y masa uno. Para $K$ fijo suficientemente grande después de $q$, la lista
$$
 \mathcal V=\{\xi=(r,l):0<|r|\le K,\ |l|\le K,\ \sigma(\bar\xi)=+1\},
 \qquad t_\xi=b_\xi|\widehat Y(\xi)|^2
$$
tiene
$$
            1/2-\eta\ \le\ t_*=\sum_{\xi\in\mathcal V}t_\xi\ \le\ 1/2.
 \tag{14}
$$
Se usa convergencia dominada en la suma de cuadrados. Pido también $q^{-1}\le\eta$. Por último tomo $W_*\ge0$ suave periódico, soportado dentro de la primera celda, de norma $L^2$ igual a uno y $\|W_*-Y\|_{L^2(\mathbb T^2)}\le\eta$. Basta suavizar un cuadrado algo menor y normalizar. Para toda sublista $V\subseteq\mathcal V$ estable por negación,
$$
 \left|\int W_*(z)\sum_{\xi\in V}\widehat F_K(\xi)e(\xi\cdot z)\,dz
                    -\sum_{\xi\in V}t_\xi\right|\le\eta .
 \tag{15}
$$
Con $Y$ la igualdad es exacta por (13). La norma $L^2$ de la suma parcial es $\le1$, lo que limita el cambio. Esta pareja incluye la portadora $r$ y concentra con signo positivo sin dividir por la energía de su parte real positiva.

## 4. Realización simultánea en bloques

### 4.1. De las pendientes a los denominadores

Para cualquier $P_*\subseteq\mathcal P$ de masa $\ge\zeta'>0$ hay un intervalo diádico $[Q,2Q]$, $n^u/2\le Q\le n^v$, con $\gg_{\zeta',u,v}Q/\log Q$ primos de $P_*$. Se reparten los pesos en $O(\log n)$ intervalos y cada primo del elegido pesa a lo sumo $1/Q$. Tomo $D=\operatorname{mcm}(1,\ldots,K)$. En (7) pido las posiciones $j=-Dl/r$ para $0<|r|\le K$, $|l|\le K$, $\bar\xi\ne0$, con signo $+$ o $-$ según $\sigma(\bar\xi)$, y $B_0=K$. No hay conflicto por la proporcionalidad comprobada en §3. Así, con $H=Dd$, quedan
$$
 \begin{aligned}
 p_\xi=P-lH/r\in[Q,2Q],\qquad
 p_\xi\in P_* &\quad\text{si }\sigma(\bar\xi)=+1,\\
 p_\xi\text{ compuesto} &\quad\text{si }\sigma(\bar\xi)=-1.
 \end{aligned}
 \tag{16}
$$
Escribo $p_\xi$ aun en el segundo caso. Siempre $(r,p_\xi)=1$. Llamaré patrón a estos datos $Q,P,H$ con las condiciones indicadas, admitiendo en general $P_*=\mathcal P$. Su existencia para cualquier subfamilia de masa fija será útil en el §5.

Escojo constantes positivas $\beta_1,\beta_2,\tau,\kappa$ con
$$
 1-\alpha+4\kappa<\beta_1<\beta_2,\qquad
 \beta_2+\kappa<u,\qquad
 \alpha+\beta_2<u(3-2\tau),\qquad \kappa+v\tau<u,\qquad 0<\tau<1 .
 \tag{17}
$$
Es posible pues $1-\alpha<\min(u,3u-\alpha)$, por $\alpha>2u$ y $3u>1$. Primero se intercalan los dos $\beta_i$ con margen, luego se toman $\tau,\kappa$ pequeños. Uso ese $\tau$ en (7), de modo que $0<|H|\le DQ^\tau$.

### 4.2. Un numerador por bloque

Para un entero fijo $C_*>4$ divido $J$ en $B=\lfloor |J|/(C_*N)\rfloor$ bloques consecutivos $I_b$ de tamaños iguales salvo una unidad. Elijo **cualquier** patrón por bloque, con posibles repeticiones. Por ahora omito el subíndice $b$ en $P,H,Q$. Escojo un primo $R_b\in (n^{\beta_1},n^{\beta_2}]$ y evalúo en el bloque la variable del toro
$$
 z_b(x)=\left(R_bx/P,\ R_bHx/P^2\right)\bmod1,\qquad
 \theta_{b,\xi}=R_b(rP+lH)/P^2 .
$$
Exijo coprimalidad de $R_b$ con los denominadores de (16). Exijo además que **todas** las frecuencias $\theta_{b,\xi}$, para todos los bloques y $0<\|\xi\|_\infty\le n^\kappa$, estén separadas entre sí y de cero por al menos $n^{-2v}/8$ en el círculo.

Para comprobarlo, incluso con $2n^\kappa$ en el tope, el entero $rP+lH$ es no nulo salvo en $(0,0)$ por (17). Y $|\theta_{b,\xi}|=o(1)$ por (17). Dentro del bloque hay separación $\ge1/P^2\ge n^{-2v}/4$ incluyendo las diferencias. Para una frecuencia previa y un nuevo $\xi$ no nulo, al variar $R_b$ entre enteros consecutivos el paso en valor absoluto es $\ge1/P^2$. Todo el recorrido queda cerca de cero en la recta. La proximidad prohibida elimina $O(1)$ opciones. En un paso codicioso se pierden $O(Bn^{4\kappa})$ opciones, junto a $O_K(1)$ primos grandes divisores de los denominadores, pues cada denominador es $\le2n^v$. Hay $\gg n^{\beta_1}$ primos candidatos por la masa recíproca en el intervalo, que tiende a $\log(\beta_2/\beta_1)>0$. Por (17) se puede elegir en todos los bloques. Se pueden prohibir también los $R_b$ usados antes, a coste $O(B)$. No se requiere disociación adicional entre progresiones.

### 4.3. El símbolo visto por cada onda

En un modo de (16),
$$
 \frac{R_b r}{p_\xi}-\theta_{b,\xi}
          =\frac{R_b r(p_\xi-P)^2}{P^2p_\xi}
          =O_K(n^{\beta_2}Q^{2\tau-3})=o(1/N).
 \tag{18}
$$
Es suficiente esta precisión, pues (1) tiene radio $N-1$. La fracción de la izquierda está reducida por las dos coprimalidades, y $0<|R_b r|<p_\xi$ eventualmente. Cuando $p_\xi$ sea compuesto, o primo ausente de $A$, la distancia de esa fracción a cualquier centro de $A$ es al menos $1/(2n^{2v})$, también en el círculo. Para $r=0$ y $|l|\le K$, la frecuencia $R_b lH/P^2$ es $O_K(n^{\beta_2}Q^{\tau-2})=o(n^{-v})$, pues $\beta_2+v-u(2-\tau)<u+v-\alpha-u\tau<0$ por (17). Por separación de cero el símbolo allí es $O(\gamma)$. Los modos con $\bar\xi=0$ tienen coeficiente $\widehat F_K(\xi)=0$.

Por tanto, fuera de la fila $r=0$, sobre los modos no nulos de $F_K$ se tiene, uniformemente en $A$,
$$
             m_A(\theta_{b,\xi})
       =1_{\{\xi\in\mathcal V,\ p_\xi\in A\}}+o(1).
 \tag{19}
$$
La uniformidad en patrones y numeradores usa (6) y (17)–(18).

### 4.4. La señal y el cuadrado

Pongo $S'=W_*(z_b(x))$ y $f=F_K(z_b(x))$ en cada $I_b$, y cero fuera de $J$. En cada bloque y en todo tramo suyo de longitud $\ge N/2$ las variables $z_b(x)$ se distribuyen según Haar en el límite para parámetros fijos. Para cada carácter fijo no constante, la suma geométrica da una media $O(n^{2v}/N)=o(1)$ por la separación. Se aplica aproximación trigonométrica, también con cotas superior e inferior para el indicador de la celda de frontera nula. Es uniforme en bloques, patrones y tramos. En particular $E(S')^2=1+o(1)$ y el soporte tiene proporción $\le1/q^2+o(1)$.

Para la precisión de potencia fijo $\theta$ y desarrollo $W_*^2-1$ en el toro. El término constante es cero. El coste uniforme de omitir $\|\xi\|_\infty>n^\kappa$ es $O_{W_*,\kappa}(n^{-2})$ por integración por partes de orden suficientemente alto. Cada coeficiente de $W_*^2$ tiene módulo $\le1$ por la normalización. Las frecuencias no constantes de todos los bloques están separadas como en §4.2 tras trasladar por $\theta$. En la suma sobre $I$ la más cercana a cero cuesta a lo sumo $\max_b|I_b|$, y todas las demás juntas $O(n^{2v}\log n)$ por la serie geométrica y la suma armónica. Se agregan los $2(N-1)$ sitios de $I\setminus J$. De ahí
$$
 \sup_{\theta}\left| E\big((S')^2-1\big)e(\theta x)\right|
 \ll \frac{\max_b|I_b|+N+n^{2v}\log n}{n}+O_{W_*,\kappa}(n^{-2}).
 \tag{20}
$$
Lo mismo, con factor dos, vale al poner $S=S'/\|S'\|_2$, pues el cambio medio absoluto de los cuadrados es $|1-E(S')^2|$. Así $\Delta(S)=O(C_*N/n)$ eventualmente con parámetros fijos, y en particular $\Delta(S)\le n^{-\delta}$ con todo el margen estricto de §1. El primer término de (20) mide el coste de la onda más cercana. En B-273 (24) una misma onda podía afectar a todo el intervalo.

### 4.5. Ganancia en las parejas

Sea $\mathcal B_b$ el patrón del bloque $b$ y
$$
       Y_A(\mathcal B_b)=\sum_{\xi\in\mathcal V}t_\xi\,1_{p_\xi\in A},
                 \qquad 0\le Y_A(\mathcal B_b)\le1/2.
$$
Para las posiciones que distan al menos $N$ sitios de los dos extremos del bloque, $T_A f$ se calcula con las ondas completas de **ese** bloque. Por (19) se obtiene allí la suma de (15) con $V=\{\xi\in\mathcal V:p_\xi\in A\}$ más un error uniforme $o(1)$, pues $K$ está fijo. La lista es simétrica. La media del producto por $W_*$ se evalúa por la equidistribución anterior.

El borde de longitud $2N$ por bloque tiene masa total de $S^2$ a lo sumo $O(1/C_*)+o(1)$ por la misma equidistribución en cada extremo. Para la pareja con la salida efectiva se paga allí $O(1/\sqrt{C_*})+o(1)$ por (6). Los tamaños de los bloques permiten sustituir sus pesos por $1/B$ con coste $O(N/n+B/n)$ al reponer el largo completo de $J$. En conjunto
$$
 E S T_A f\ \ge\
 \frac1B\sum_{b=1}^B Y_A(\mathcal B_b)
       -\eta-O(C_*^{-1/2})-o(1).
 \tag{21}
$$
Las constantes del $O$ son absolutas. El $o(1)$ para parámetros fijos es uniforme incluso sobre todas las selecciones $A$. También $L_A(S)\ge E S T_A f$ por simetría y $|f|\le1$.

## 5. Selección previa y listas de mitades

**Una selección.** Tomo $P_*=A$ en §4.1 y repito un mismo patrón en todos los bloques, con los distintos numeradores de §4.2. Cada sumando de la media en (21) es $t_*\ge1/2-\eta$. Elijo $C_*$ suficientemente grande tras $\eta$ y uso (21). La función que toma en cada $x\in I$ el signo de $T_A S(x)$, eligiendo uno en los ceros, es una entrada de módulo uno que consigue la pareja $L_A(S)$ por simetría. Esto da (2)–(3) al pasar a los límites como se precisa abajo. Así se alcanza el mismo extremo con entradas reales y complejas. Si se pidieran entradas indicadoras, el máximo límite de la energía sería $1/16$, pues $1_D=(1_I+(2\,1_D-1_I))/2$ y sobre $J$ se tiene $T_A1_I=m_A(0)=O(\gamma)$.

**Una misma señal para la lista.** Sea $\pi$ cualquier probabilidad sobre $\mathcal L_n$ y $\lambda_p=\pi\{A:p\in A\}$. Se cumple
$$
                  \sum_p\lambda_p/p\ \ge\ s/2-n^{-u}.
$$
Para $0<\eta<1/4$, el conjunto $P_*=\{p\in\mathcal P:\lambda_p\ge1/2-\eta\}$ tiene masa $\ge(\eta s-n^{-u})/(1/2+\eta)$, separada de cero. Hay un patrón con todos los $p_\xi$ de $\mathcal V$ en $P_*$. Para él,
$$
             \mathbb E_\pi Y_A(\mathcal B)\ge (1/2-\eta)t_* .
 \tag{22}
$$
Hay una probabilidad sobre patrones que da $\mathbb E Y_A(\mathcal B)\ge(1/2-\eta)t_*$ simultáneamente para cada $A\in\mathcal L_n$. En efecto, la envolvente convexa de sus vectores de ganancias es compacta por finitud. Si fuese disjunta del ortante trasladado de coordenadas $\ge(1/2-\eta)t_*$, un hiperplano los separaría estrictamente. Se obtiene, por ejemplo, con el vector entre dos puntos de mínima distancia, orientado hacia el ortante. La forma lineal tendría coeficientes no negativos para ser acotada inferiormente allí. Normalizarlos con suma uno contradiría (22).

Muestreo $B$ patrones independientes con esa ley. Para cada $A$ la probabilidad de que su media empírica quede más de $\eta$ por debajo de su esperanza es $\le\exp(-2B\eta^2)$. En efecto, para $X=Y_A(\mathcal B)$ el logaritmo de $\mathbb E \exp(t(\mathbb E X-X))$ vale cero y tiene derivada cero en el origen. Su segunda derivada es una varianza bajo cambio de pesos y es $\le1/4$ por estar $X$ en $[0,1]$. Aplicar Markov al producto con $t=4\eta$ da la estimación. Como $\log|\mathcal L_n|=o(B)$ para cada $C_*$ fijo, se consigue una muestra que sirve para toda la lista. Elijo **después** los $R_b$. Los valores de $Y_A$ solo dependen del patrón. (14) y (21) dan $1/4-O(\eta+C_*^{-1/2})-o(1)$ como cota inferior simultánea. Esto prueba (4).

**Orden de límites.** Para $\eta\downarrow0$ en una sucesión elijo $q\to\infty$, luego $K,W_*$ como en §3 y $C_*\to\infty$ con $C_*^{-1/2}\le\eta$. Los otros exponentes de (17) se fijan una sola vez. Para cada etapa espero tamaños en que todos los errores $o(1)$ sean $\le\eta$, el soporte quepa en $(q^{-2}+\eta)n$ sitios y (20) tras normalizar sea $\le n^{-\delta}$. En (4) se impone además $\log|\mathcal L_n|< B\eta^2$. Se toman umbrales de etapa estrictamente crecientes, sin imponer ninguna tasa de crecimiento a la longitud del patrón. Para (5) y §§7–8 se añaden las condiciones de error que allí se indican, todas eventualmente válidas a etapa fija. Esta diagonalización produce las señales con soporte $o(n)$. En el teorema 1 todos los umbrales son independientes de $A$ en el rango requerido.

## 6. La energía en las ventanas

### 6.1. Solo pocos denominadores de las ventanas ven a $S$

Para cada etapa aproximo $W_*$ uniformemente a error $\eta$ por un polinomio trigonométrico fijo. Por ejemplo se usa la convergencia absoluta de su serie. Para cada modo del polinomio en cada bloque retiro el primo de cualquier centro de $\mathcal P$ a distancia $\le n^{-2v}/3$ de su frecuencia. Hay como máximo un centro por modo y bloque, por separación. Sea $U$ la colección de los primos retirados y $V=\mathcal P\setminus U$. En particular,
$$
       |U|\ll_{\rm etapa} B,\qquad s_U\ll_{\rm etapa} B n^{-u}=o(1).
 \tag{23}
$$
Aquí $1-\alpha<u$. Para todo $A\subseteq V$ los modos tienen multiplicador $O(\gamma)$, incluso el modo constante. En el interior de cada bloque la salida del polinomio es $o(1)$ con la etapa fija. En lo demás se usa (6) y la proporción $O(1/C_*+N/n)$ del borde para estimar la media absoluta por Cauchy. Para la pareja con $S$ se usa en cambio la masa $O(1/C_*)+o(1)$ de $S^2$ en el borde, ya establecida. Sustituir el polinomio por $S$ cuesta $O(\eta)+o(1)$ en norma $L^2$. Resulta
$$
       \sup_{A\subseteq V} L_A(S)+|E S T_V S|
                   \ll\eta+C_*^{-1/2}+o(1).
 \tag{24}
$$
La convolución cíclica de longitud $n$ y la de la recta coinciden en $J$. Como $S$ está soportada allí, la pareja de (24) es exactamente $\sum_{0\le j<n}m_V(j/n)|\widehat S(j/n)|^2$ por Parseval. Es una suma no negativa. Las ventanas son disjuntas por $R n^{2v-1}=o(1)$ y en las de $V$ el símbolo es $\ge1-o(1)$ porque $NR/n=o(1)$. Así
$$
               \sum_{p\in V}\sum_{a=1}^{p-1}e_{p,a}(S)=o(1)
 \tag{25}
$$
en la diagonalización. Se retiran todos los centros cercanos, sin restringir el barrido a los dos índices más próximos de una malla.

Hay una mejora útil cuando $C_*$ se deja **fijo**. En (24) se puede omitir el término $C_*^{-1/2}$ y se tiene incluso
$$
          \sup_{A\subseteq V}\|T_A S\|_2\ll\eta+o(1).
 \tag{24a}
$$
Tomo como aproximante un truncamiento de la serie absolutamente convergente de $W_*$. Su modo constante tiene módulo $\le1/q$ por el tamaño del soporte y Cauchy. Pido $1/q\le\eta$ y lo suprimo. Las demás frecuencias en todos los bloques son distintas y separadas por $n^{-2v}/8$ por §4.2 para $n$ grande, pues la truncación de etapa es fija. La suma de los cuadrados de sus coeficientes es $\le B$ por Parseval en el toro.

En la malla de $n$ sitios conservo por el momento los índices que distan $\le n^{-2v}/6$ de un centro de $V$. Todos distan al menos $n^{-2v}/6$ de las frecuencias del aproximante por (23). La columna de cada onda $\theta$ sobre su bloque $I_b$ tiene entradas $E1_{I_b}e((\theta-j/n)x)$. Por la serie geométrica, los módulos suman $O(\log n)$ por columna y $O(n^{2v-1}\log n)$ por fila, en el segundo caso por separación entre las ondas. Por Cauchy con esos módulos como pesos, la norma $\ell^2$ al cuadrado de la transformada del aproximante en los índices conservados es $O(Bn^{2v-1}\log^2 n)=o(1)$. Fuera de esos índices el símbolo de todo $A\subseteq V$ es $O(\gamma)$. El aproximante por bloques tiene norma $L^2$ acotada pues está a distancia $O(\eta)+o(1)$ de $S$. Parseval cíclico y (6) prueban (24a), ya que con entrada soportada en $J$ no hay contribución de vuelta a ningún sitio de $I$ para un núcleo de radio $N-1$. Este argumento usa la separación de las frecuencias de **todos** los bloques y la hipótesis $2v<\alpha$.

### 6.2. Una señal que distribuye energía sin dar una salida grande

Reconstruyo aquí la versión en $I$ del anexo A de la lectura de B-273. Basta activar cada grupo una vez. Tomo $k_0=\lfloor(\log n)^{1/3}\rfloor$ y parto $\mathcal P$ en $k_0$ grupos $A_i$ de masas $s/k_0+O(n^{-u})$, cortando al cruzar cada múltiplo de $s/k_0$. Parto $I$ en $k_0$ intervalos $B_i$ de tamaños iguales salvo una unidad. En $B_i$ uso
$$
      D(x)=\sum_{p\in A_i}1_{p\mid x},\qquad r_0=ED,\qquad
      H_0=\sqrt{D/r_0}.
$$
Esto es una activación **por tramos**. No representa una elección de clases completas de la banda. Contando una vez por primo y por pareja en su intervalo se obtiene
$$
 r_0=s/k_0+O(n^{-u}+n^{v-1}),\qquad
 E D(D-1)\ll k_0^{-2}+n^{2v-1}.
 \tag{26}
$$
En efecto los errores de redondeo cuestan $\le1$ por primo o pareja ordenada distinta y cada uno aparece como máximo en un intervalo. El soporte de $H_0$ tiene proporción $\le r_0$. La diferencia entre $D$ y $\sqrt D$ tiene cuadrado $\le D(D-1)$. En consecuencia
$$
 \|H_0-F_0\|_2=O(k_0^{-1/2}),\qquad
 F_0(x)=\frac{D(x)-s_{A_i}}{\sqrt{r_0}}\quad(x\in B_i).
 \tag{27}
$$

Para $\Delta(H_0)$ separo las constantes $s_{A_i}/r_0$ de $D/r_0$. Su error frente a uno es $O(k_0(n^{-u}+n^{v-1}))$. Las ondas no constantes de $D$ tienen frecuencias $a/p$, coeficientes $1/p$, cada una en un intervalo. En una escala $T\le p<2T$ hay separación $\ge1/(4T^2)$. La onda más próxima a cualquier frecuencia dada cuesta $\le1/T$ en la media, las restantes juntas $O(T\log n/n)$ por el orden de las distancias. Sumando las escalas geométricas y dividiendo por $r_0$ se obtiene
$$
  \Delta(H_0)\ll k_0(n^{-u}+n^{v-1}\log n)=o(N/n).
 \tag{28}
$$
El último paso usa $1-\alpha<u$ y $v<\alpha$. Las mismas cotas para las sumas con divisor $n$ valen al insertar el indicador de cualquier intervalo, pues cada onda sigue sobre un tramo.

Para usar las ondas en la salida, observo que sobre $I$ o cualquier subintervalo $B'$ se cumple
$$
 E1_{B'}\left|\sum_\xi c_\xi e(\xi x)\right|^2
   =\left(\frac{|B'|}{n}+O(n^{2v-1}\log n)\right)\sum_\xi |c_\xi|^2
 \tag{29}
$$
para centros distintos $a/p$ de la banda. La suma de los módulos fuera de la diagonal en cada fila de Gram es $O(n^{2v-1}\log n)$ por la separación y la serie geométrica. Basta $2|cd|\le |c|^2+|d|^2$. La cota superior para $I$ también acota por dualidad la norma del muestreo de $\widehat f$ en los centros exactos, con norma de conteo en los centros.

En el interior de cada $B_i$ tras perder $N$ sitios por extremo, $T_A F_0$ se calcula con las ondas de $A_i$. Sustituir sus multiplicadores por $1_{p\in A}$ cuesta en norma $L^2$ $O(\sqrt{k_0}\gamma)$ en la unión de interiores. En efecto el error es $O(\gamma)$ por centro, y la suma de cuadrados de coeficientes en todos los bloques es $\le s/r_0=O(k_0)$, de modo que basta (29) para cada uno. La respuesta principal queda acotada en módulo por $(D+s_{A_i})/\sqrt{r_0}$, de media $O(k_0^{-1/2})$. En los bordes se paga $O(\sqrt{k_0N/n})$ por Cauchy y (6), y (27) cuesta $O(k_0^{-1/2})$. Así
$$
               \sup_{A\subseteq\mathcal P} L_A(H_0)=o(1).
 \tag{30}
$$

### 6.3. Comprobación por numerador y contraste con el centro exacto

Escribo $B_p=B_i$ si $p\in A_i$. Las columnas de $F_0$ en la malla global son
$$
 M_{j,\xi}=E1_{B_p}e((\xi-j/n)x),\qquad
 c_\xi=(p\sqrt{r_0})^{-1},\qquad \xi=a/p,\quad a\ne0 .
$$
Se tiene $\sum |c_\xi|^2\le s/r_0=O(k_0)$ y
$|M_{j,\xi}|\ll(1+n\|\xi-j/n\|_{\mathbb T})^{-1}$.
Recorto cada columna a su propia ventana. La matriz retirada tiene sumas de módulos por columna $O(\log n)$ y por fila $O(1/R+n^{2v-1}\log n)$ por separación, contando por separado el centro más próximo que se retira de esa fila. Por Cauchy con los módulos como pesos la norma $\ell^2$ al cuadrado es a lo sumo el producto de esas cotas. Por eso el coste de todas las retiradas juntas en el vector es
$$
        O\left(\sqrt{k_0\log n\,(1/R+n^{2v-1}\log n)}\right)=o(1).
$$
Las columnas restantes son disjuntas. La energía original de cada columna sin su coeficiente era $|B_p|/n=1/k_0+O(1/n)$ por Parseval y pierde $O(1/R)$ por la cola de los recíprocos de cuadrados. Tras multiplicar por $|c_\xi|^2$ queda $(1+o(1))/(s p^2)$ uniformemente. La distancia $o(1)$ en norma $L^2$ entre vectores de normas acotadas cambia sus listas de energías en norma uno en $o(1)$, por Cauchy aplicado a la diferencia de cuadrados. Con (27) se concluye
$$
          \sum_{p,a}\left|e_{p,a}(H_0)-\frac1{s p^2}\right|=o(1).
 \tag{31}
$$

En las fracciones exactas la matriz análoga para $F_0$ tiene diagonal $|B_p|/n=O(1/k_0)$ y las sumas de módulos fuera de la diagonal por fila y columna son $O(n^{2v-1}\log n)$. Multiplicando por $\|c\|_2=O(\sqrt{k_0})$ y usando (27) y la dual de (29) para el cambio de señal, resulta
$$
           \sum_{p,a}|\widehat H_0(a/p)|^2=o(1).
 \tag{32}
$$
En (31)–(32) y en adelante $p,a$ recorren $p\in\mathcal P$, $1\le a<p$.

### 6.4. Mezcla de cuadrados

Recorto $H_0$ a $J$ y normalizo, obteniendo $H_1$. La masa $\mu_0$ de $H_0^2$ retirada es $O(N/n)$ por (28) en los dos extremos. La distancia cuadrática $\|H_1-H_0\|_2^2=2-2\sqrt{1-\mu_0}$ es $o(1)$. Se conservan (30)–(32) por (6), Parseval y (29). El cambio en la discrepancia cuesta a lo sumo $2\mu_0$. Tomo
$$
           g=\sqrt{(1-s_0)S^2+s_0 H_1^2}.
 \tag{33}
$$
Se cumple $0<s_0<1$ incluso con $u>1/3$ solamente. La norma es uno y el soporte es la unión de los dos soportes. La discrepancia está acotada por la combinación convexa de ambas, de modo que $\Delta(g)\le n^{-\delta}$ eventualmente a etapa fija. A la vez
$$
       \left\|g-\sqrt{1-s_0}\,S-\sqrt{s_0}\,H_1\right\|_2=o(1).
 \tag{34}
$$
En efecto la diferencia en valor absoluto es $\le S1_{\operatorname{supp}H_1}$, cuya norma $L^2$ es $o(1)$ porque a etapa fija $S$ está acotada y $|\operatorname{supp}H_1|/n\to0$. Se incorpora este error al orden de límites de §5. Es fundamental tomar (33) para conservar la precisión de potencia. (34) solo se usa para los límites sin tasa.

Por (4), (6), (30) y (34) se obtiene la primera parte de (5). En las ventanas de $V$ la transformada de $g$ dista en norma $L^2$ $o(1)$ de la de $\sqrt{s_0}H_1$ por (25), (34) y Parseval. Por (31), $s\to s_0$ y el paso de vectores a energías, esto da la segunda parte de (5) sobre $V$. La suma de déficits sobre $U$ es $\le s_U=o(1)$ aun atribuyéndoles energía cero. Queda probado el teorema 2.

**Tamaño de la lista con margen fijo en $I$.** Si $u>1/e$, hay constantes $a_*,b_*>0$ que permiten $|\mathcal L_n|\le \exp(a_* n^{1-\alpha})$ en (5) reemplazando la cota inferior por $s_0/2+b_*$. En efecto elijo primero un margen menor que $\sqrt{1-s_0}/4-s_0/2$. Dejo $C_*$ suficientemente grande **fijo** para que el coste de (21) sea menor que un cuarto de dicho margen. Uso una tolerancia fija suficientemente pequeña $\eta_0>0$ en (22) y en la desviación de la media, conservando margen positivo, y tomo $a_*<\eta_0^2/C_*$. El argumento de unión del §5 sigue funcionando con $B\sim n^{1-\alpha}/C_*$. Para aproximación, soporte y ventanas dejo tender a cero $\eta$ como antes. (24a) da (25) sin pérdida fija y las demás estimaciones de §6.2–§6.4 son independientes de $C_*$. En esta versión se logra $\Delta(g)\le C N/n$ con $C$ fijo independiente de la etapa, por (20), (28) y el recorte de $H_0$. La constante implícita de (20) para los modos retenidos es absoluta y el error de truncación puede hacerse $\le N/n$ en cada etapa. Esta ampliación se refiere al intervalo global.

### 6.5. La misma señal en todos los intervalos macroscópicos

Con una modificación de §6.2 se pueden pedir (4)–(5) para **todos** los intervalos $I'\subseteq I$ de $m\ge c n$ sitios, para cada $c>0$ fijo, además del intervalo entero. Se restringe la señal, se normaliza en $I'$ con divisor $m$ y se prolonga por cero. Se conservan las etiquetas de primos de $n$ y se usa la malla de $m$ puntos con radio $(\log m)^3/m$. En (1) sirve $N$ o $\lfloor m^\alpha\rfloor$. La discrepancia local es $\le m^{-\delta}$ y el soporte es $o(m)$. Las conclusiones también valen si al restringir se retiran hasta $N$ sitios por extremo antes de normalizar. Detallo los cambios.

* **Muestra común.** En §5 exijo para cada mitad la estimación empírica en todas las series de bloques consecutivos de al menos $\eta B$ bloques. La probabilidad de fallo es $\le B^2|\mathcal L_n|\exp(-2\eta^3 B)=o(1)$ a etapa fija. En $I'$ hay al menos $cB-O(1)$ bloques completos y a lo sumo dos fragmentos. Las longitudes omitidas, incluidos los extremos de $I\setminus J$, son $O(C_*N)$. A etapa fija $S$ está acotada, de modo que la pérdida de masa de $S^2$ en esas omisiones es $o_c(1)$. (20) sigue valiendo con divisor $m$ pues solo se acortan tramos en las sumas geométricas. En particular la norma local de $S$ tiende a uno. En los bloques completos sirven (18)–(21) porque el radio de convolución está entre $(c^\alpha/2)N$ y $N$ eventualmente y el coste relativo de los bordes de esos bloques sigue siendo $O(1/C_*)$. Esto da (4) local al usar la restricción de $f$ y, para el mismo conjunto $V$, da (24) por idéntico recorte. Para (25) puedo quitar $N$ sitios en los extremos de $I'$ con error $o_c(1)$ en norma $L^2$, garantizando coincidencia cíclica en el soporte, y volver a incluirlos por Parseval. El coste en la discrepancia de quitarlos es $O_c(C_*N/m)$ aplicando (20) también en esos dos tramos con divisor $m$.
* **Ciclos para $H_0$.** Ahora divido $I$ en $k_0^2$ piezas de tamaño igual salvo una unidad, con extremos $\lfloor jn/k_0^2\rfloor$. Activo cíclicamente los grupos $A_1,\ldots,A_{k_0}$ una vez por ciclo y conservo la misma clase cero en cada aparición. Para cada primo, su tiempo de actividad relativo en $I'$ es $1/k_0+O_c(k_0^{-2}+k_0/n)$. En los ciclos completos se paga $O(1)$ de redondeo por ciclo. En los dos ciclos parciales tanto el tiempo real como el esperado en cada uno son $O(n/k_0^2+1)$. Ahora $B_p\cap I'$ es unión de hasta $k_0$ tramos.
* **Medias y discrepancia.** Sea $r_m$ la media de $D$ en $I'$. Contando por piezas como en (26) se obtiene $r_m=s/k_0+O_c(n^{-u}+k_0 n^{v-1})$ y una media de $D(D-1)$ de orden $O_c(k_0^{-2}+k_0n^{2v-1})$, pues cada primo o pareja se cuenta a lo sumo $k_0$ veces. Por ello la norma local de $H_0$ tiende a uno, su soporte tiene proporción $o_c(1)$ y se conserva la aproximación (27) con $r_m$. La misma $r_m$ sirve para normalizar su restricción. Para $D/r_m$ la discrepancia respecto de uno es $O_c(k_0 n^{-u}+k_0^2 n^{v-1}\log n)$, aun con cortes adicionales y divisor $m$. Basta en (28) usar la longitud total para el centro más próximo y hasta $k_0$ sumas geométricas para cada otro. Sigue siendo $o(N/m)$ con margen de potencia.
* **Salidas y ventanas.** En (29) para $I'$ se sustituye $n$ por $m$ en los divisores, manteniendo la separación $n^{-2v}$. La prueba de (30) cobra $O_c(\sqrt{k_0^2N/n})$ por bordes y $O_c(k_0\gamma)$ al sustituir los multiplicadores, porque la suma de las energías de coeficientes sobre las piezas es $O_c(k_0^2)$. En §6.3 las columnas ahora se acotan por $O(k_0/(1+m\|\xi-j/m\|_{\mathbb T}))$. Multiplicar por $k_0$ la cota de la norma de las colas sigue dando $o_c(1)$ porque $k_0^3\log n/(\log m)^3\to0$. La energía perdida por una columna antes de su coeficiente es $O(k_0^2/(\log m)^3)=o_c(1/k_0)$. Su energía inicial es el tiempo de actividad relativo calculado arriba. Esto prueba (31). En (32) la diagonal sigue siendo $O_c(1/k_0)$ y el coste fuera de ella se multiplica a lo sumo por $O_c(k_0)$, todavía despreciable. Se conservan (30)–(32) en cada $I'$.
* **Normalización.** Los recortes de $H_0$ a $J$ y eventualmente al interior local cuestan $O_c(N/m)$ de masa de cuadrados por la cota anterior en los extremos. Para la mezcla (33) las dos normas locales tienden a uno, así que los pesos de los cuadrados tras normalizar tienden a $1-s_0,s_0$. Para la discrepancia se usan los pesos exactos, que siguen dando una combinación convexa de cuadrados normalizados. Para (34) basta la acotación de $S$ a etapa fija y el soporte de la otra señal de proporción $o_c(1)$. Se concluye como en §6.4 y se puede imponer en cada etapa todo lo anterior a $c=2\eta$ para obtener una sola sucesión que funcione para todo $c>0$ fijo. La pérdida de cuota exacta de (35) también se conserva por la misma prueba con divisor $m$.

## 7. Dos maneras de excluir estas señales

**Mitad libre y centros exactos.** Por (23) existe una mitad $A\subseteq V$, elegida tras ver los bloques. Basta agregar primos de $V$ hasta alcanzar $s/2$. (24), (30) y (34) dan $L_A(S)+L_A(g)=o(1)$. Esta mitad puede estar fuera de la lista. Además, para $G=S$ y $G=g$,
$$
  \sum_{p\in\mathcal P}\left(\frac1p-
         \sum_{a=1}^{p-1}|\widehat G(a/p)|^2\right)_+=s_0+o(1).
 \tag{35}
$$
Para verlo, la identidad de la lectura de B-273, anexo B (B1), queda aquí
$$
 E S T_V S
 =\frac1n\sum_{\xi=a/p,\ p\in V}\sum_{y=2-N}^n
     \left|\frac1N\sum_{j=0}^{N-1}S(y+j)e(-\xi(y+j))\right|^2
 \ge \frac n{n+N-1}\sum_{\xi=a/p,\ p\in V}|\widehat S(\xi)|^2.
 \tag{36}
$$
Las sumas de centros son sobre los numeradores no nulos. Al abrir cada cuadrado, cada pareja de puntos a distancia $l$ se cuenta $(N-l)_+$ veces. Para la desigualdad aplico Cauchy a los $n+N-1$ promedios de cada frecuencia, cuya suma es $n\widehat S(\xi)$. Por (24) la energía exacta de $S$ en $V$ es $o(1)$. Se transmite a $g$ por (32), (34) y la dual de (29). Como $s_V=s_0+o(1)$ resulta (35). Así (5) puede coexistir con la pérdida de prácticamente toda la cuota de los centros exactos.

**El extremo de la precisión en $J$.** El §3 de la lectura de B-273 ya excluye $\delta=1-\alpha$ en $J$ por un triángulo. Registro una versión con margen fijo. Toda señal de soporte en $J$ satisface
$$
 \Delta(G)\ \ge\
 \left(\frac{1+\sqrt2}{1+4/\pi}-o(1)\right)\frac Nn
                 >1{,}06\,\frac Nn
 \quad\text{eventualmente}.
 \tag{37}
$$
Sea $m=\lfloor(N-1)/2\rfloor$ y $P_m(t)=m^{-1}|\sum_{j=0}^{m-1}e(jt)|^2$. Sobre la malla $t=j/n$ pongo $D(t)=E(1-G^2)e(tx)$. Las medias en la malla de $D P_m$ y $D P_m\cos(2\pi m t)$ valen ambas $m/n$. Por ortogonalidad corresponden a un triángulo de radio $m$ centrado en cero y a la semisuma de los trasladados a $\pm m$ en $\mathbb Z/n$. Cada uno tiene suma $m$ y solo vive en sitios excluidos de $J$.

La medida de pesos $P_m(j/n)/n$ tiene masa uno y, al enviarla por $t\mapsto mt\bmod1$, converge a la uniforme. Para cada entero fijo $k\ne0$, eventualmente ningún múltiplo de $n$ es de la forma $km+l$ con $|l|<m$. Así desaparece su coeficiente de Fourier y se usa aproximación trigonométrica. La media ponderada de $|1+\sqrt2\cos(2\pi mt)|$ tiende por tanto a $1/2+2/\pi$, integrando por el signo en $[3/8,5/8]$ y su complemento. Al combinar las dos medias de $D$ con pesos $1,\sqrt2$ se obtiene (37) porque $m/N\to1/2$. Para el decimal basta $\sqrt2>1{,}414$ y $\pi>3{,}14$.

## 8. Qué dato adicional aporta una elección de clases

### 8.1. Una prueba por tramos separa los ejemplos de la señal auténtica

Sea $\mathcal I$ una familia de a lo sumo $\lfloor n/N\rfloor$ intervalos disjuntos de $I$. Defino
$$
 \mathcal D_N(G)=\sup_{\mathcal I,\,(\theta_B)}
      \sum_{B\in\mathcal I}|E1_B(G^2-1)e(\theta_B x)|.
 \tag{38}
$$
Las frecuencias en $\mathbb T$ y los tramos se pueden elegir tras ver la señal. Para señales no negativas de norma $L^2$ igual a uno,
$$
 \mathcal D_N(G)\ll(n/N)\log(2n)\Delta(G),\qquad
 |\mathcal D_N(G)-\mathcal D_N(G')|\le2\|G-G'\|_2.
 \tag{39}
$$
La primera desigualdad se obtiene desarrollando cada $1_B$ en los caracteres de la malla de $n$ puntos. La suma de los módulos de sus coeficientes es $O(\log(2n))$ por la serie geométrica. Para la segunda se suman los cambios en intervalos disjuntos y se aplica Cauchy a $(G-G')(G+G')$.

En los bloques de $S$ elijo $\theta_{I_b}=-R_b/P$. Sobre el soporte la primera coordenada de $z_b(x)$ está en $[0,1/q)$, de modo que la parte real del carácter es $\ge\cos(2\pi/q)$ para $q\ge3$. La contribución total de las constantes restadas cuesta $O(Bn^v/n)=o(1)$ por $R_b<P/2$ y la serie geométrica. Para $H_0$ la primera cota de (39) y (28) dan $o(1)$ con ahorro de potencia, y para $H_1$ se usa la segunda cota de (39). Resulta
$$
              \mathcal D_N(S)\ge1-o(1),\qquad
              \mathcal D_N(g)\ge1-s_0-o(1).
 \tag{40}
$$
Se usó (33) para la segunda desigualdad. En cambio, toda señal del intervalo entero con $\Delta\le n^{-\delta'}$ y $\delta'>1-\alpha$ fijo da $\mathcal D_N=o(1)$ por (39).

En concreto, fijo ahora $1/e<b_0<b_1<u$ y $\mathcal B=\mathbb P\cap(n^{b_0},n^{b_1}]$. Para una clase cualquiera por primo, con indicadores $X_p$, sea $D_L=\sum_{p\in L}X_p$. La señal de [B-273 (5)](../energia_breve/informe.md) es
$$
        G_*=\sqrt{Z/EZ},\qquad Z=D_{\mathcal B}(D_{\mathcal B}-1).
$$
Por el teorema chino de los restos para cada pareja ordenada distinta,
$$
 E1_{B'} Z=\frac{|B'|}{n}\left(s_{\mathcal B}^2-\sum_{p\in\mathcal B}p^{-2}\right)
                 +O(n^{2b_1-1})
$$
para cualquier intervalo $B'\subseteq I$. En particular $EZ$ tiende a $\log^2(b_1/b_0)>0$. En el desarrollo de $Z$ en caracteres, los de denominador reducido $p$ tienen coeficientes de módulo $\le2s_{\mathcal B}/p$ y los de denominador $pq$ de módulo $\le2/(pq)$. En efecto cada $X_pX_q$ tiene todos los coeficientes de módulo $1/(pq)$ en el período $pq$. Los centros de denominador entre $T$ y $2T$ están a distancia $\ge1/(4T^2)$ entre sí, de modo que el mismo argumento de §6.2 da un coste por escala $O(1/T+(T/n)\log n)$. Reemplazar el término constante por $EZ$ cuesta $O(n^{2b_1-1})$. Así
$$
 \Delta(G_*)\ll n^{-b_0}+n^{2b_1-1}\log n,\qquad
                  \mathcal D_N(G_*)=o(1)
 \tag{41}
$$
por (39), $b_0>1/3$ y $2b_1<\alpha$. No se supone pérdida pequeña para (41). Tras recortar a $J$ y normalizar, la segunda conclusión persiste por (39), pues la masa de $G_*^2$ retirada es $O(N/n+n^{2b_1-1})=o(1)$. En particular, incluso tras ese recorte, nuestras señales $g$ de (5) quedan a distancia de norma $L^2$ al menos $(1-s_0)/2-o(1)$ de **todas** esas señales genuinas. Para $S$ la cota es $1/2-o(1)$.

La prueba local también precisa el alcance de B-273 (23). Si $G$ está en a lo sumo $hn$ sitios y $P$ vale en $B\in\mathcal I$ un polinomio de ondas de coeficientes $c_{B,j}$ y es cero fuera de la unión, entonces
$$
 |E G\overline P|^2
 \le h\left(\|P\|_2^2+
       \mathcal D_N(G)\,\max_B\left(\sum_j |c_{B,j}|\right)^2\right).
 \tag{42}
$$
En efecto Cauchy con el soporte da $h E G^2|P|^2$. Para cada bloque se desarrolla el cuadrado y se toma la mayor discrepancia entre las diferencias de frecuencias de ese bloque. No se pagan por separado los supremos globales de los distintos modos. Para $G_*$ de soporte $o(n)$ se anula la pareja si $\|P\|_2=O(1)$ y las sumas de módulos son $O(1)$, aun con elección posterior. Por (39) y (41) se admiten incluso sumas $\le n^{(\alpha-2b_1)/2-\epsilon}$ con $\epsilon>0$ fijo, usando $b_0>1-2b_1$. Esto limita las aproximaciones de baja complejidad por bloque.

### 8.2. Por qué las cotas inferiores no bastan para mejorar el exponente

Para precisar la comparación, sea $\mathcal R=\mathcal B\cup\mathcal P$, $H=\{D_{\mathcal R}\ge2\}$ y supongamos $w=E(D_{\mathcal R}-1)_+\to0$ en una sucesión. Aquí se usa **una clase completa por primo**. Entonces $|H|/n\le w$, $E1_H D_{\mathcal R}\le2w$ y $G_*$ está soportada en $H$. Para coeficientes reales uniformemente acotados, $D_\lambda=\sum_{p\in\mathcal R}\lambda_p X_p$, $s_\lambda=\sum\lambda_p/p$, se tiene
$$
 E1_H D_\lambda^2=s_\lambda^2+O(w+n^{-b_0}+n^{2v-1}).
 \tag{43}
$$
La diagonal cuesta $O(w)$, los cruces solo viven en $H$ y se cuentan por parejas con error total $O(n^{2v-1})$. Completar el cuadrado cuesta $O(n^{-b_0})$. En $H$ se cumple $|D_{\mathcal B}-\sqrt Z|\le1$. Como $EZ=s_{\mathcal B}^2+o(1)$, (43) aplicado a $D_L-s_L D_{\mathcal B}/s_{\mathcal B}$ y a $D_{\mathcal B}$ da
$$
         \|1_H D_L-s_L G_*\|_2=o(1)
                \qquad(L\subseteq\mathcal R)
 \tag{44}
$$
uniformemente. En particular $E G_* (D_L-s_L)=s_L+o(1)$ porque $E G_*\le\sqrt w$. Para $L\subseteq\mathcal P$ la expansión de $D_L-s_L$ tiene coeficientes de módulo $1/p$ en los centros exactos. Por Cauchy se obtiene
$$
   s_L\le\sqrt{s_L\sum_{p\in L}\sum_{a=1}^{p-1}|\widehat G_*(a/p)|^2}+o(1)
       \le\frac12\left(s_L+\sum_{p\in L}\sum_{a=1}^{p-1}|\widehat G_*(a/p)|^2\right)+o(1).
$$
Tomar los primos deficitarios da $o(1)$ en el lado izquierdo de (35), en contraste con el $s_0+o(1)$ de la construcción. También se recupera B-273 (27) porque el argumento de colas de §6.3 con intervalos completos y coeficientes de norma acotada permite restringir la transformada de $D_L-s_L$ a las ventanas de esos mismos centros con error $o(1)$. Se repite Cauchy y se toman los deficitarios de las ventanas.

Finalmente, para **cada** mitad $A$ escribo $C=\mathcal P\setminus A$, $a=\min(1,s_C/s_A)$ y $f_A=1_{I\setminus H}a(D_A-(s_A/s_C)D_C)$. Estos cocientes están bien definidos eventualmente y $a=1+o(1)$. El módulo de $f_A$ es $\le1$ y reponer la parte de $H$ cuesta $o(1)$ en norma $L^2$ por (43) y la masa firmada cero. Sobre $J$ se pueden usar las ondas completas. En los centros de $\mathcal P$ el símbolo es $1_{p\in A}+O(\gamma)$, por (6) y la separación. La suma de los cuadrados de los coeficientes del polinomio de entrada es $O(s)$, así que (29) y (6) dan
$$
          \|1_J(T_A f_A-a(D_A-s_A))\|_2=o(1).
$$
La masa despreciable de $G_*^2$ en los bordes, (29), (44) y la simetría dan
$$
         L_A(G_*)\ge E G_* T_A f_A=s_0/2+o(1)
 \tag{45}
$$
uniformemente en todas las mitades. Se conservan (45) y la energía exacta al recortar y normalizar $G_*$ por (6) y la dual de (29).

Una cota superior estrictamente menor que $s_0/2$ para el mínimo en (45), uniforme sobre esas posibles señales de soporte suficientemente pequeño y para todo $n$ grande, excluiría $w\to0$. Se obtendría $w\ge\epsilon>0$ para toda elección en esas dos franjas eventualmente. Tomando $t<1/e$ fijo tan próximo que $-\log t<1+\epsilon$, al completar las clases en $n^t<p\le n$ el exceso por sitio no disminuye y la capacidad total por sitio es $-\log t+o(1)$ por suma de recíprocos y redondeo de a lo sumo $\pi(n)=o(n)$ posiciones. La unión dejaría una proporción positiva de huecos. Por monotonía eso daría $\limsup\varepsilon_n\le t<1/e$.

Los teoremas 1 y 2 descartan buscar esa cota usando solo la precisión de $J$, las ventanas y una lista previa del tamaño indicado. Queda abierta al permitir todas las mitades, al exigir los centros exactos o al imponer la precisión local de (41). En particular para $(u,v,\alpha,\delta')=(0{,}368,0{,}498,0{,}999,0{,}264)$ de B-273 (4) se tiene $\delta'>1-\alpha=0{,}001$. Los teoremas 1 y 2 no dan esa precisión en $I$. No hay en esta prueba una cota superior que descarte las señales aritméticas.


## 9. Verificación, dependencia y relevo

### 9.1. Dependencias

La única entrada especializada externa usada como teorema es Conlon–Fox–Zhao, en la forma de §2.1. Cotejé en el PDF el enunciado, la condición de formas y su aplicación en las pp. 8–10. Consulté también la demostración de las secciones 4–6. No certifico independientemente esa demostración ni sus dependencias. La lectura de Green–Tao fue parcial, para la criba indicada en §2, sin importar sus estimaciones en un intervalo trasladado. Las huellas SHA-256 de los PDF son

~~~text
653a46b8e4427eff014e5e18f3e8579bb2c9d0e9276621ef445623d97abf342c  1305.5440v2
d03dd6156165fc92e488b3fec35a574c8f7c9df55125cec0f3eebdf95d7256e1  math/0404188v6
~~~

Además de hechos clásicos de Fourier, álgebra lineal y cálculo se usa la masa de una franja. Recuerdo la deducción para precisar los extremos. Para la función de von Mangoldt, $\sum_{l<j\le2l}\Lambda(j)\le\log\binom{2l}l\le2l\log 2$ contando valoraciones de los factoriales con $l$ entero. Sumando en potencias de dos da $\sum_{j\le x}\Lambda(j)=O(x)$ y separando en $\sqrt x$ se obtiene $\pi(x)=O(x/\log x)$. De $\log\lfloor x\rfloor!=\sum_{j\le x}\Lambda(j)\lfloor x/j\rfloor=x\log x+O(x)$ por factorización e integración se deduce $\sum_{p\le x}(\log p)/p=\log x+O(1)$, pues quitar los suelos cuesta $O(x)$ antes de dividir y $\sum_p(\log p)/(p(p-1))<\infty$. Sumación parcial con $1/\log x$ da $\sum_{n^a<p\le n^b}1/p=\log(b/a)+O_{a,b}(1/\log n)$ para $0<a<b$ fijos.

Leí las fuentes de la ficha. Para el enlace utilicé el [informe de B-273](../energia_breve/informe.md), el [contraste de B-273](../../reviews/lectura_energia_breve/informe.md) y la normalización de [B-270 §5.2](../multiplicador_primos/informe.md), reconstruyendo los pasos pertinentes. Los alcances de B-274, B-278 y B-277 son contexto de otras preguntas, sin usar sus conclusiones como premisas. Consulté de forma selectiva los relevos, el diario y los intentos históricos. No se auditó el resto de informes.

En la copia inicial no había remoto. La única diferencia de la reserva a la copia es el registro del encargo. Al cotejar `main` en `f8f1ec9dca088a52a6b0766d1c256d24bf496e84`, las versiones eran 104/13/209. Se incorporó la decisión sobre B-285 y cambiaron registros de otras entregas. Sin cambios en la ficha B-289 ni en su reserva desde la copia. Cotejé con `git show` y SHA-256 los quince archivos siguientes en la base, la copia, el árbol de trabajo y esa cabeza local. Coinciden los quince y las siete fuentes de la ficha dan las huellas declaradas. Las rutas que empiezan por `packets/` o `reviews/` se dan respecto de `research/`.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194 docs/research/bottleneck-brief.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4 packets/energia_breve/alcance.md
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219 packets/ventanas_farey/alcance.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6 packets/multiplicador_primos/alcance.md
2fc746060b0c5c1305f06a7a26f28ab3efb479526446046e7b94117a450273dc packets/todos_denominadores/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1 packets/cuadrado_uniforme/alcance.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb packets/energia_breve/informe.md
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2 packets/energia_breve/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b packets/ventanas_farey/verificar.py
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1 packets/multiplicador_primos/verificar.py
8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9 packets/todos_denominadores/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16 packets/cuadrado_uniforme/verificar.py
74aaffe58ff2b93751488a6196bfe471dc80ca28bf63e40f2f59b8b741b9477c reviews/lectura_energia_breve/informe.md
d24a481a3b0b12339ebda32558a65b017213987412104112e8d106bf14727a93 reviews/lectura_energia_breve/control.py
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9 packets/multiplicador_primos/informe.md
~~~

### 9.2. Controles exactos

El [verificador](verificar.py), SHA-256 `c6b0e706edac94ba48c6789e00eb5f88ac8b0d5a781c8c0e0202e67da2916481`, usa enteros y fracciones de la biblioteca estándar.

* En los siete primos impares de 3 a 19 compara la transformada discreta de los signos con la identidad de (13) y la inversa de su proyección positiva. Son 1 023 puntos en cada sentido. Se agrupan las sumas por potencia de la raíz de la unidad y se verifica la identidad módulo $1+X+\dots+X^{q-1}$. La inversa conserva la corrección por el modo cero. El mutante omite dividir por la primera coordenada no nula al calcular la pendiente. Para $q=3$, $(2,1)$, predice $3$ en lugar de $-3$.
* Para los 32 subconjuntos de $[-2,2]$ con tres anclajes exteriores se contrastan 6 156 formas de (8), hasta 1 024 en un sistema. También se verifican en 84 casos los recuentos locales de una, dos y tres formas en el paso de (11) a (12). El caso de tres incluye la dependencia simultánea y su ruptura por traslación.
* En las tres bases $100000159223$, $100000265483$ y $100000342213$ se prueban los siete desplazamientos $-24,-12,-6,0,6,12,24$ por división entera hasta la raíz. Corresponden a $q=3$, $K=2$, $H=12$, signos positivos en las pendientes $0,1$ del cuerpo, negativos en $2$ y la vertical. Se comprueba (18) con ocho numeradores primos y la separación de 1 344 frecuencias recortadas a seis por coordenada. Con $D'$ el mayor denominador y $N=200(D')^2$ se comprueba por fracciones un error de símbolo menor que $1/1000$ para los modos con $r\ne0$. Se carga el centro mediante $1-\cos x\le x^2/2$, $2\pi<7$, y el resto por $8(D')^4/N^2$. En efecto incluyendo el centro virtual reducido, el $j$-ésimo otro está a distancia $\ge j/(2(D')^2)$ del virtual por separación. Tras el desplazamiento se conserva $\ge j/(4(D')^2)$, usando para $j=1$ la distancia original $\ge1/(D')^2$ y el error $<1/(2(D')^2)$. Basta $\sum_{j\ge1}j^{-2}<2$.
* Con pesos iguales por modo positivo en este último ejemplo, se comparan las 924 elecciones de seis de los doce primos. Todas son mitades respecto de la colección de doce y la tolerancia de su mayor peso. Pueden anular cualquiera de las tres progresiones, pero en conjunto sobreviven al menos 12 de 36 modos. Este contraste usa pesos unitarios y una colección finita. Los pesos de (14) y la garantía del §5 se tratan en la demostración.
* Se cuentan 3 534 triángulos trasladados en el borde y se verifican los márgenes de (37) y (5). Para la cota racional de $\pi$ se usa $\pi=16\arctan(1/5)-4\arctan(1/239)$, que se obtiene por la regla de la tangente de la diferencia y dos duplicaciones, acotando las arcotangentes por su serie alternada.

Ejecuté los controles con Python 3.12.14. Reproducción desde la raíz de la copia, con códigos 10 deliberados en los ensayos negativos.

~~~sh
for f in research/packets/{energia_breve,ventanas_farey,multiplicador_primos,todos_denominadores,cuadrado_uniforme,maximo_primos}/verificar.py research/reviews/lectura_energia_breve/control.py
do
    python3 -B "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f"
    python3 -B -O "$f" --self-test
done
p=research/packets/maximo_primos
python3 -B tools/verification/packet_gate.py check --packet-dir "$p" --allow-no-receipt --strict-warnings
python3 -B tools/check_public.py
git diff --check
sha256sum "$p/informe.md" "$p/verificar.py"
~~~

En la serie ejecutada desde los directorios de los programas, con topes de 8 segundos de CPU y reloj y 2 000 000 000 bytes de direcciones por proceso, los 28 modos dieron 0, 10, 0, 10 por programa, sin salida de error y con salidas idénticas byte por byte entre intérpretes. Se midieron menos de 1,70 segundos por proceso y hasta 19 288 KiB residentes en esa serie. El programa de este paquete produjo las dos salidas siguientes.

~~~text
CONTROL_OK plano 1023 formas 6156 1024 84 progresiones 21 1344 924 12 36 borde 3534
VIOLATION: dirección de Fourier 3 (2, 1) -3 3
~~~

Pasaron la compuerta local sin recibo, el control público y el de diferencias, incluido el cotejo de espacios de los dos ficheros nuevos frente a `/dev/null`. Los ensayos no prueban (7), las estimaciones asintóticas ni el teorema relativo. Sin ejecución de Lean, revisión independiente ni cambio del estado.

### 9.3. Relevo

Para la revisión propongo comprobar especialmente el peso de (10) con origen grande, las formas de (8), la retirada de los primos adicionales, los conflictos de pendientes, la libertad de los numeradores **después** del muestreo y las dos normalizaciones de (33)–(34). Para el problema sigue faltando una contradicción en las condiciones propias de las clases. El primer ensayo útil sería buscar una aproximación de $T_A f_A$ por tramos de longitud comparable con $N$ en (42), o una cota para su resto en pareja con $G_*$. En concreto bastaría, para alguna mitad, un aproximante de norma $L^2$ acotada con suma de módulos de coeficientes por tramo $\le n^{(\alpha-2b_1)/2-\epsilon}$ y un resto cuya pareja con $G_*$ tenga módulo $\le s_0/2-\epsilon$ para algún $\epsilon>0$ fijo. Por (42) y (45) sería imposible bajo $w\to0$. El desarrollo directo de $D_A-s_A$ gasta $\sum_{p\in A}(p-1)/p$ por tramo, mucho más de lo admitido. Esta es una condición pendiente. El ejemplo de §6 muestra el riesgo de sustituir la regularidad local o los centros exactos por ventanas de anchura logarítmica.
