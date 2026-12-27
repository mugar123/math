# C-24 · Centros exteriores próximos

Codex-Orca C-24, 26 de diciembre de 2026. Argumento escrito del autor para revisión.

## Resultado

Sean $L=\log n$, $t=\log L$, $\rho(u)=1/L$ con $\rho$ de Dickman, $r=1/u$, $y=n^r$ y $Z=n^{251/1000}$. Para todo $B\ge0$ fijo y para todo centro entero $b\notin[0,n]$ con
$$
0\le a\le nL^B,\qquad
a=\begin{cases}-b&b<0,\\ b-n-1&b>n,\end{cases}
$$
se elige una clase por primo $y<p\le n$, obligada a ser la de $b$ solo si $Z<p\le n/4$. El número de posiciones de $[1,n]$ sin cubrir satisface uniformemente
$$
h\ge (1/3-o_B(1))n/L.
$$

Tomamos $m=\sigma(i-b)$, con $\sigma=1$ para $b<0$ y $-1$ para $b>n$. Así $m$ recorre exactamente $(a,a+n]$ en enteros y el residuo $c_p$ en posiciones pasa a $\sigma(c_p-b)$ en distancias. Sean $S$ los primos de $(y,Z]$ cuyo nuevo residuo es no nulo y $M=\sum_{p\in S}1/p$. Podemos suponer $h\le n/L$. Probaremos $M\ll_B u/t=o(1)$ usando **todo** $S$ de una vez. En efecto, la ganancia $1/u$ de la criba de [C-20, §§4–6](../polimath/informe.md) ya basta con el incremento $\rho(u-1)/\rho(u)\sim t$ de un único factor. No se requiere la serie de productos de C-17.

## 1. Masa en una ventana interior

Pongamos
$$
X=a+n/2,\quad x=2X,\quad V=\exp(\sqrt L),\qquad
I=(X,X+n/4],\quad I_0=(X+n/16,X+3n/16].
$$
Para cada $p\in S$ buscamos $pm\in I_0$ con $P^+(m)\le y$, donde $P^+$ es el mayor factor primo y $P^+(1)=1$. Denotemos $W=(X+n/16)/p$, $F=n/(8p)$. Entonces $F/W\gg L^{-B}$, $F/W\le 2/9$, $n^{0.74}\le W\le 2nL^B$ eventualmente.

Por [C-14, §2](../frontera_centro/informe.md) con [sus precisiones](../frontera_centro/alcance.md) y [C-17, §2](../desplazados/informe.md) con [su alcance](../desplazados/alcance.md), $u\sim t/\log t$, $\rho(u-1)\sim t/L$. En los prefijos $zW$ para $1/3\le z\le 2$ y con $Y=y$ o $y/4$ se tiene
$$
\Psi(zW,Y)=(1+o_B(1))zW\rho(u-\log_y p).
$$
En efecto, en (1.6) y la proposición A.5 de Gorodetsky usadas en C-14 tomamos exponente $1/3$ y parámetro $1/4$. Aquí $\log Y\sim L/u\gg(\log\log(zW))^{3+1/4}$, $Y/(zW)=o(1)$, y el argumento $\log(zW)/\log Y$ difiere de $u-\log_y p$ en $O_B((t+u)/\log y)$. En toda la franja entre ambos argumentos, contenida en $[0.7u,1.1u]$, la derivada logarítmica de $\rho$ es $O(\log u)$, de modo que el cambio relativo es $o(1)$ y el factor $K$ de C-14 tiende a 1. Esto justifica también el cambio de umbral a $y/4$.

Cuando $B=0$ basta restar los prefijos en $W+F,W$ para obtener $\gg F\rho(u-\log_y p)$ lisos. Para $B$ grande los errores relativos anteriores no justifican esa resta. Damos una cota local que funciona para todo $B$ fijo.

* Tomamos los lisos hasta $y/4$ en $(W/3,W/2]$. Hay $\gg W\rho(u-\log_y p)$ por los prefijos. Quitamos los lisos hasta $V$, que cuestan $\ll W\exp(-c\sqrt L)$ por Rankin con exponente $1-1/\sqrt L$. En efecto el logaritmo del producto de Euler es $O(\log L)$ por Mertens, pues $q^{1/\sqrt L}\le e$ para $q\le V$, y $W\ge n^{0.74}$. Esta pérdida es despreciable porque $\rho(u-\log_y p)\ge\rho(u-1)$.
* Escribimos cada entero restante como $l\ell$ con $\ell=P^+(l\ell)>V$. Para cada $l$ que aparece, sea $T=W/l$. Hay a lo sumo $O(T/\log T)$ elecciones antiguas de $\ell$, pues $T/3<\ell\le T/2$. Además $2V<T<3y/4$. Sustituimos el primo por **todos** los primos $q\in(T,T+F/l]$. Hay $\gg (F/W)T/\log T$ por el teorema de los primos con error $O_D(T/\log^D T)$ para todo $D$ fijo, usando $\log T\ge\sqrt L$ y $D>2B+4$. Estos primos son $\le y$ ya que $(1+2/9)3/4<1$, y superan estrictamente $P^+(l)$.
* Se cuenta una sola vez cada base $l$ distinta. Los nuevos productos $lq$ son distintos incluso entre bases, pues $q$ se recupera como el mayor primo. Comparando para cada base las dos cantidades y sumando obtenemos $\gg F\rho(u-\log_y p)$ lisos en $(W,W+F]$.

Así, por unicidad del factor mayor que $y$, hay en $I_0$ al menos
$$
c_B ntM/L \tag{1}
$$
productos distintos. No imponemos paridad en esta etapa.

## 2. Cajas independientes dentro de la ventana

Adaptamos [C-20, §§2–3](../polimath/informe.md) con [las precisiones de uniformidad](../polimath/alcance.md). Fijamos $C=\lceil B\rceil+12$, $\eta=L^{-C}$. Empezando por $p$, añadimos los factores primos de $m$ en orden decreciente con repeticiones hasta cruzar $\sqrt x$ por primera vez. Es necesario añadir al menos uno, pues $p\le Z<\sqrt x$, y se cruza porque $pm>X=x/2$. Escribimos $pm=Ak$, con $j$ el último primo añadido. Entonces
$$
\sqrt x\le A<j\sqrt x,\quad j\le y,\quad P^+(k)\le j.
$$
Si $j\le V$, $k$ es liso hasta $V$. Sumando la cota de Rankin anterior para $k\le x/A$ sobre $A\in[\sqrt x,y\sqrt x)$, donde $x/A\ge n^{0.4}$, se pierden $\ll xL\exp(-c'\sqrt L)$ productos.

Dividimos $[\sqrt x,y\sqrt x)$ en celdas $[R,U)$ y $(V,y]$ en celdas $(J,J']$, ambas de razón $1+\eta$ salvo la última truncada. Para cada par formamos dos indicadoras.

* $\alpha(A)$ exige $R\le A<U$, exactamente un factor $p\in S$ con $A/p>1$ liso hasta $y$, $j=P^-(A/p)\in(J,J']$ y $A/j<\sqrt x$, con $P^-$ el menor primo.
* $\beta(k)$ exige $X/R<k\le (X+n/4)/U$ y $P^+(k)\le J$.

Cada producto de la convolución cae en $I$. Se recuperan $p,A,j,k$ por el primer cruce, ya que $P^+(k)\le J<j$. Así la suma de las convoluciones es la indicadora de un conjunto $\mathcal B'$ sin repeticiones. Para los productos iniciales en $I_0$, $Rk\ge Ak/(1+\eta)>X$ y $Uk\le(1+\eta)Ak\le X+n/4$ eventualmente, pues $\eta x=o(n)$. Si se pierden por $P^+(k)>J$, hay dos factores en la misma celda de primos, tal vez iguales. El coste es a lo sumo
$$
 x\sum_J\left(\sum_{J<q\le J',\ q\ \mathrm{primo}}1/q\right)^2
 \ll x(\eta+1/V)\log L,
$$
por la suma sobre enteros para un factor y Mertens para el otro. Como $n\le x\le3nL^B$, obtenemos
$$
 |\mathcal B'|\ge c_B ntM/L-O_B(nL^{-9}). \tag{2}
$$
Hay $O_B(L^{2C+2})$ pares de celdas.

## 3. Distribución y criba

Para $q\in S$ prohibimos su clase en distancias. Completamos con una clase no nula cualquiera por cada primo restante de $(y,Z]$ solo para la criba. Sea $a_0$ la clase reducida simultánea módulo el producto $P$ de esos primos de $(y,Z]$. Para $d\mid P$ ponemos
$$
 E(d)=\left|\#\{m\in\mathcal B':m\equiv a_0\pmod d\}-|\mathcal B'|/\varphi(d)\right|.
$$
Con $H=1/2-r^2$, $\omega=3/500$, $\delta=21/500$ afirmamos, para todo $D$ fijo positivo,
$$
 \sum_{d\mid P,\ d\le n^H}E(d)+
 \sum_{\substack{d\mid P,\ d\le n^{H+2\omega}\\
 d\text{ con divisores }n^\delta\text{-densos}}}E(d)
 \ll_{B,D}nL^{-D}. \tag{3}
$$

Usamos las definiciones 2.1, 2.5, 2.6(ii) y los teoremas 2.8(iv), 2.9 de D. H. J. Polymath, *New equidistribution estimates of Zhang type*, texto local `mpz.txt`. Las escalas son $R,N=x/R$, $RN=x$, con $\sqrt x/y\le N\le\sqrt x$. Los soportes están en $[R,2R]$ y $[N/2,3N/4]$. Esto vale incluso para las celdas truncadas. Los coeficientes están acotados por uno.

Para comprobar Siegel–Walfisz de $\beta$, fijamos un módulo $Q$, una clase reducida $c$ y la condición adicional $(k,h_0)=1$. Se requiere error $\ll_A\tau(Qh_0)^{O(1)}NL^{-A}$ frente a la cuenta coprima con $Q$ dividida por $\varphi(Q)$, con la condición adicional en ambas cuentas. Si $Q>L^{2A+10}$ bastan $N/Q+1$ y $N/\varphi(Q)$ con $\varphi(Q)\gg\sqrt Q$. Para $Q$ menor, los lisos hasta $V$ tienen coste despreciable por Rankin. En el resto escribimos $k=l\ell$ con $\ell=P^+(k)>V$, $(l,Qh_0)=1$, $l\le N/V$. Para cada $l$ las restricciones son un intervalo por intersección de
$$
 (V,J],\qquad [P^+(l),\infty),\qquad (X/(Rl),(X+n/4)/(Ul)].
$$
Antes de excluir $\ell\mid h_0$, como $Q<V$, el error es la diferencia entre la cuenta de primos en la clase $c\bar l$ y la cuenta de todos los primos del intervalo dividida por $\varphi(Q)$. Los dos términos tienen la misma integral logarítmica dividida por $\varphi(Q)$. Siegel–Walfisz y el teorema de los primos dan $O_A((N/l)L^{-A-3}+1)$ por resta de prefijos, independientemente de la longitud, porque los extremos efectivos están entre $V$ y $N/l$, y $Q$ es a lo sumo una potencia fija de $\log V$. Excluir los divisores de $h_0$ cuesta $O(\tau(h_0))$ por base. Sumando resulta la propiedad pedida, sin pérdida inversa en la anchura.

Aplicamos ambos teoremas con exponente de ahorro $D'=D+2C+\lceil B\rceil+6$. En el primero de los dos rangos, $n^H\le\sqrt x/(\log x)^{C(D')}$ eventualmente por $L/u^2\gg\log L$ con cociente divergente. En el segundo, $68\omega+14\delta=249/250<1$, $N=x^{1/2-o(1)}\le\sqrt x$ y $n^{H+2\omega}\le x^{1/2+2\omega}$. La densidad con parámetro $n^\delta$ implica la de parámetro $x^\delta$ porque $x\ge n$ (para $R_0$ entre $d$ y $x^\delta d$ basta el divisor $d$). Se conserva una sola clase simultánea para todos los módulos. La uniformidad sobre cajas y elecciones se sigue como en el alcance de C-20, pues seleccionar una peor caja para cada escala todavía da secuencias con idénticas cotas de soporte y Siegel–Walfisz, y $\log x\sim L$. Por suma y desigualdad triangular el coste es $O_{B,D}(L^{2C+2}x(\log x)^{-D'})$.

El principal de Polymath cuenta solo productos coprimos con $d$. Todo primo prohibido es mayor que $y$, así que no puede dividir $k$ ni $A/p$. Si divide al producto, necesariamente es $p$, y la clase reducida no lo alcanza por ese primo. Para pasar al principal de (3) se paga en cada rango a lo sumo
$$
 \sum_{p\in S}\frac{x}{p(p-1)}\sum_{e\le n}\frac1{\varphi(e)}
 \ll xL/y,
$$
como en C-20. Esto da (3).

Ahora usamos únicamente el polinomio de criba de C-20, §§4–6, con los §§3–5 de [C-19](../nivel/informe.md) y [sus precisiones](../nivel/alcance.md). Es un minorante puntual de la evitación de todas las clases, independiente del soporte de la sucesión. Recordamos por qué su aplicación conserva los prefijos. Hasta $n^{1/6}$ se toma el minorante de C-19. Por cada primo posterior $q\le Z$ se resta su acierto multiplicado por el mayorante de Selberg para evitar **todos** los anteriores. Con $v=\log_n q$ y $T=(H-v)/2$, los divisores hasta $n^T$ tienen sus primos por debajo de $q$ porque $T<v$. En la ampliación hasta $n^{T+\omega}$ con divisores $n^{\delta-\omega}$-densos, el mayor primo tiene exponente a lo sumo $(T+\delta)/2<v$, también para los divisores heredados. Los módulos $q[d,e]$ del cuadrado están en los rangos de (3) por C-20 §4, sin repetirlos entre distintos $q$ por unicidad del mayor primo. Toda esta parte conserva la base $n$, incluidos $y,Z,H$.

Los coeficientes son $L^{o(1)}$ y la media con probabilidades $1/(q-1)$ es $\gg 1/u$ por el margen de C-20 §6 para $s=251/1000$, $A_0=63/125$,
$$
 2\log 2-A_0^{-1}\log\frac{s(A_0-1/6)}{(1/6)(A_0-s)}>3/1000.
$$
La prueba de esa media no usa el corte $p>y^2$ de la familia inicial de C-20. Aplicando (3) con $D=7$ y (2), sobreviven al menos
$$
 c'_B\frac nL\frac tu M-O_B(nL^{-5})
$$
productos. Ninguna clase centrada hasta $n/4$ puede cubrirlos, pues su único primo mayor que $y$ pertenece a $S$. Los primos $>n/4$ tienen a lo sumo cuatro plazas cada uno sin paridad. Por tanto los supervivientes son a lo sumo $h+4\pi(n)=O(n/L)$, de donde $M\ll_B u/t=o(1)$.

## 4. Recuento final en una orientación

En las distancias impares cada primo $p>n/4$ cubre a lo sumo dos posiciones si $p\le n/2$ y una si $p>n/2$, pues la separación es múltiplo de $2p$. Su capacidad total es
$$
 2(\pi(n/2)-\pi(n/4))+\pi(n)-\pi(n/2)=(1+o(1))n/L.
$$
Como en [C-18](../exterior/informe.md), usamos distancias $dq\in(a,a+n]$ con $d=1,3$ y $q>n/4$ primo, incluso $q>n$. Las dos listas son disjuntas y evitan los primos centrados hasta $n/4$. Para $p\in S$, eventualmente $p>3$, luego $p\nmid d$ y cada prohibición induce una clase reducida para $q$. Brun–Titchmarsh en el intervalo completo de longitud $n/d$ da $O(n/(d(p-1)L))$ por clase porque $p\le Z$. La pérdida total es $O(Mn/L)=o(n/L)$.

* Si $0\le a\le n$, por el teorema de los primos las cuentas $\pi((a+n)/d)-\pi(\max(a/d,n/4))$ aportan como mínimo $3/4$ y $1/12$ en unidades de $n/L$, salvo $o(1)$ uniforme. Añadimos los lisos impares, disjuntos de ambas listas. Aportan $1/2+o(1)$ por la resta de $\Psi(z,y)-\Psi(z/2,y)$ en los dos extremos $z=a,a+n$, usando los prefijos uniformes hasta $2n$ de C-18. Para acotar las pérdidas basta el total de lisos hasta $2n$. Aplicamos (1) de C-19 sin factor marcado con parámetro base $n'=2n$ y $u'=\log(2n)/\log y\sim u$ (no exige la ecuación de Dickman). Así $X'=2n$ cae en el rango enunciado, $Z\le\sqrt{2n}/(\log(2n))^{C(4)}$, y la suma de pérdidas es a lo sumo $\Psi(2n,y)\sum_{p\in S}1/(p-1)+O(nL^{-4})=o(n/L)$. Esto incluye $a=0$ sin aplicar distribución a prefijos diminutos.
* Si $n<a\le nL^B$, ya $a/d>n/4$ para ambos $d$. Los dos intervalos de primos aportan $1+1/3+o_B(1)$ en las mismas unidades. En efecto todos los extremos están entre $n/3$ y $2nL^B$, los errores de prefijo del teorema de los primos con potencia $B+4$ son $o(n/L)$ y la integral tiene integrando $(1+o_B(1))/L$. No se cuentan lisos aquí.

En ambos casos quedan al menos $(4/3-o_B(1))n/L$ candidatos antes del tramo alto. Restando su capacidad se obtiene el resultado. Para $B=0$ solo se necesita el primer caso. La prueba no trata $a>nL^B$ para todo $B$ fijo ni las clases generales de Erdős 688.

## Control y alcance

En `verificar.py` se ensayan ambas orientaciones para $21\le n\le63$, $a=0,\ldots,2n,n^2,n^2+1$, y todas las capacidades altas. El intercambio se contrasta para $y=28,52,124$, $W=120,401,2000,10001$ y longitudes enteras por defecto de $W/100,W/8,W/3$, con corte auxiliar 3. El cruce se ensaya con $n=256,511,1024$, $a=0,n,4n,16n$, $y=7$, primos marcados 11 y 13 y celdas racionales alrededor del cruce. La salida normal da `CONTROL_OK 7482 1568 35` y margen $1/3$. Con `--self-test` se limita falsamente a una plaza toda la banda alta y se obtiene `VIOLATION: capacidad 21 0 7 2 1`, código 10. Son ensayos discretos, sin verificación de los teoremas asintóticos, revisión independiente ni prueba Lean de C-24.
