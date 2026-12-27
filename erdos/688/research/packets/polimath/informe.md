# C-20 · Primos libres hasta una potencia fija superior a un cuarto

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Objetivo y alcance

En [C-17](../desplazados/informe.md), leída con la [corrección del rango de los productos](../desplazados/alcance.md), se puede sustituir el tope de los primos libres de la parte baja por
$$
 Z=n^{s},\qquad s=251/1000.
$$
Así, para $L=\log n$, $t=\log L$, $\rho(u)=\kappa/L$ con $\kappa$ en un compacto de $(0,\infty)$, $r=1/u$, $y=n^r$, imponemos un centro común $0\le b\le n$ solo a las clases en
$$
 \boxed{n^{0{,}251}<p\le n/4.}
$$
Hay una clase por primo en $(y,n]$, y fuera de la franja se eligen libremente. En particular, si $\kappa=1$, las clases dejan al menos $(0{,}16974726\ldots-o(1))nt/L^2$ huecos. Se conservan (1) y (2) de C-17 con la suma $M$ definida usando el nuevo $Z$. Todo es asintótico. La ganancia en el exponente frente a $1/4+3/(4u)$ aparece a partir de $u>750$. No se deduce una cota para clases arbitrarias en Erdős 688.

Solo hace falta reemplazar el paso de criba inicial de C-17. Lo hacemos en un subconjunto de las distancias. Sea $\mathcal P$ cualquier conjunto de primos en $(y^2,Z]$ y
$$
 \mathcal B=\{pm\le n/3:\ p\in\mathcal P,\ P^+(m)\le y\},\qquad
 M_>=\sum_{p\in\mathcal P}1/p .
$$
Aquí $P^+$ es el mayor factor primo, con $P^+(1)=1$. Prohibimos para cada primo $q$ en $(y,Z]$ una clase no nula arbitraria. Se pueden completar prohibiciones faltantes. Vamos a probar que quedan como mínimo
$$
 c\frac{n}{L}\frac{t^2}{u}M_>-O(nL^{-4}) \tag{1}
$$
elementos de $\mathcal B$, con $c>0$ uniforme salvo el compacto de $\kappa$.

Se usan los apartados 3 a 5 de [C-19](../nivel/informe.md), sus [precisiones](../nivel/alcance.md), el teorema clásico de Siegel–Walfisz para primos y dos teoremas de D. H. J. Polymath, [New equidistribution estimates of Zhang type](https://arxiv.org/abs/1402.0811v3), definiciones 1.2, 2.1, 2.2, 2.5 y 2.6, teoremas 2.8(iv) y 2.9. No se presupone que los primos de $\mathcal P$ estén regularmente distribuidos.

## 2. Un subconjunto que admite convoluciones de tipo II

Usamos los parámetros fijos
$$
 \omega=3/500,\qquad \delta=21/500,\qquad
 d_0=\delta-\omega=9/250,\qquad 68\omega+14\delta=249/250<1.
$$
Tomamos además $H=1/2-r^2$, $z_0=1/6$ y $V=\exp(\sqrt L)$. Para $Y\ge1$ diremos que un entero $d$ tiene divisores $Y$-densos si para todo $1\le R\le Yd$ hay un divisor en $[R/Y,R]$. Esta es la condición simple de la definición 2.1.

Construimos un subconjunto $\mathcal B'\subset\mathcal B$. Primero consideremos $n/6\le pm\le n/5$. Por la estimación (3) de C-17 y la variación de $\rho$ bajo un factor constante, estos productos suman
$$
 \gg n\rho(u-2)M_>\gg n t^2 M_>/L. \tag{2}
$$
Los extremos de los intervalos en $m$ están por encima de $n^{7/10}$ para $n$ grande, y $p>y^2$. No hay multiplicidades.

Comenzando por $p$, incorporamos en orden decreciente los factores primos de $m$ con repetición, hasta formar por primera vez un producto $a\ge\sqrt n$. Sea $j$ el último primo incorporado. Tenemos
$$
 \sqrt n\le a<j\sqrt n,\qquad j\le y,\qquad pm=ak,\qquad P^+(k)\le j.
$$
Eliminamos los cruces con $j\le V$. En efecto $k\ge\sqrt n/(6y)$ tendría todos sus factores $\le V$. Para $K\ge n^{2/5}$ la cuenta de tales $k\le K$ es $\ll K\exp(-c_1\sqrt L)$, con $c_1>0$. Basta Rankin con exponente $1-1/\sqrt L$. En el producto de Euler el logaritmo es $O(\log L)$ por Mertens y $\ell^{1/\sqrt L}\le e$ para todo primo $\ell\le V$. Sumando para $K=n/a$ el coste es $\ll n L \exp(-c_1\sqrt L)$.

Dividimos el rango $\sqrt n\le a<y\sqrt n$ en intervalos semiabiertos de razón $11/10$, con extremo inferior $R$. Dividimos $(V,y]$ en intervalos $(J,J']$ de razón $1+L^{-10}$, truncando al final. Para cada par de intervalos tomamos dos indicadoras.

* $\alpha(a)=1$ si $a$ está en su intervalo, contiene exactamente un factor $p\in\mathcal P$ con el resto liso hasta $y$, el menor factor primo $j$ de $a/p>1$ está en $(J,J']$ y $a/j<\sqrt n$.
* $\beta(k)=1$ si $n/(8R)\le k\le n/(4R)$ y $P^+(k)\le J$.

En los demás casos valen cero. Sea $1_{\mathcal B'}$ la suma de $\alpha*\beta$ sobre todos los pares. En cada producto $ak$ se recupera $a$ por el primer cruce del algoritmo anterior, ya que $P^+(k)<j$. Por unicidad de la factorización solo aporta un par de intervalos y una factorización por producto. Además $ak\le11n/40<n/3$. Los productos iniciales con $j>V$ satisfacen el intervalo requerido para $k$, ya que $1/(6\cdot1{,}1)>1/8$ y $1/5<1/4$. Si se pierden por el corte en $J$, hay dos factores primos en la misma celda $(J,J']$, tal vez iguales. El número de enteros perdidos se acota por
$$
 n\sum_{(J,J']}\left(\sum_{J<\ell\le J',\ \ell\ {\rm primo}}\frac1\ell\right)^2
 \ll n(L^{-10}+1/V)\log L,
$$
acotando una suma por la de todos los enteros del intervalo y sumando la otra por Mertens. Por tanto
$$
 |\mathcal B'|\ge c_2(n/L)t^2 M_> - O(nL^{-8}), \tag{3}
$$
para una constante $c_2>0$. Hay $O(L^{12})$ convoluciones.

## 3. Dos niveles de distribución para las mismas clases

En cada convolución las escalas son $R,N=n/R$, con $\sqrt n/y\le N\le\sqrt n$. La segunda secuencia tiene la propiedad de Siegel–Walfisz de la definición 2.5(ii). Damos los detalles para cualquier clase reducida módulo $Q$ y la condición adicional $(k,h)=1$. Pedimos error $O_A(\tau(Qh)^{O(1)} N L^{-A})$ frente a la cuenta coprima con $Q$ dividida por $\varphi(Q)$. Para $Q>L^{2A+10}$ valen las cotas triviales $O(N/Q+1)$ y $O(N/\varphi(Q))$, usando $\varphi(Q)\gg\sqrt Q$.

Para $Q$ menor, los $k$ con $P^+(k)\le V$ cuestan $O_A(NL^{-A})$ por la misma cota de Rankin. En el resto escribimos $k=l\ell$, con $\ell=P^+(k)>V$. Solo hay que sumar sobre $(l,Qh)=1$. Se requiere $P^+(l)\le\ell\le J$ y $\ell\in[N/(8l),N/(4l)]$. Para cada $l\le N/(4V)$ se aplica Siegel–Walfisz para primos en el intervalo resultante, pues los extremos que se usan son $\ge V$ y $Q$ está acotado por una potencia fija de $\log V$. Se tratan las igualdades de extremos con error $O(1)$ si hace falta. Para cualquier $B$ fijo se obtiene error $O_{A,B}((N/l)L^{-B}+1)$, tomando en el teorema una potencia suficientemente grande. Es la clase original multiplicada por $l^{-1}$ módulo $Q$, y el término principal se puede escribir como la cuenta coprima con $Q$ dividida por $\varphi(Q)$, por la misma estimación y el teorema de los primos. Excluir $\ell\mid h$ cuesta a lo sumo $2\tau(h)$ por $l$. Sumando, con $B=A+3$, se obtiene la propiedad deseada uniformemente en todas las cajas.

Sea $I=(y,Z]$ y $P_I$ el producto de sus primos. Por el teorema chino de los restos las prohibiciones definen una sola clase reducida $a_0\bmod P_I$. Solo consideramos $m\mid P_I$ y escribimos
$$
 E(m)=\left|\#\{b\in\mathcal B':b\equiv a_0\bmod m\}-\frac{|\mathcal B'|}{\varphi(m)}\right|.
$$
Entonces para todo $A>0$ fijo
$$
 \sum_{m\le n^H}E(m)
 +\sum_{\substack{m\le n^{H+2\omega}\\m\text{ con divisores }n^\delta\text{-densos}}}E(m)
 \ll_A nL^{-A}. \tag{4}
$$
La primera suma sale del teorema 2.9, pues $n^H\le\sqrt n/L^C$ para toda constante fija $C$ eventualmente. La segunda usa el teorema 2.8(iv) y la definición 2.6(ii) con $x=n$, $N=n^{1/2-o(1)}\le\sqrt n$, $RN=n$ y $n^{H+2\omega}\le n^{1/2+2\omega}$. Los coeficientes están acotados por uno. Se usan ambas estimaciones con $A+15$ para sumar todas las cajas. No se maximiza sobre clases diferentes en los distintos módulos de la segunda suma.

Los teoremas dan el término coprimo. Para pasarlo al de (4) observamos que un producto de $\mathcal B'$ solo puede compartir con $m$ el primo marcado $p$. El coste agregado por cada suma se acota por
$$
 \sum_{p>y}\frac{n}{p(p-1)}
 \sum_{m'\le n}\frac1{\varphi(m')}\ll nL/y.
$$
Aquí la última suma es $O(L)$, por ejemplo expandiendo $m'/\varphi(m')=\sum_{d\mid m'}\mu^2(d)/\varphi(d)$. No queda condición de coprimalidad sin contabilizar.

## 4. Ampliar el soporte de los cuadrados de Selberg

Para cada primo $n^{z_0}<q\le Z$ ponemos
$$
 v=\log_n q,\qquad T=(H-v)/2,\qquad Y=n^\delta,\quad Y'=n^{d_0}.
$$
Queremos una cota superior para la evitación de todas las clases de los primos de $(y,q)$ que se pueda multiplicar por el indicador de la clase de $q$. Los módulos considerados son libres de cuadrados y tienen todos sus factores primos en $(y,q)$. Formamos la familia de divisores $\mathcal D_v$ con

* todos los módulos hasta $n^T$,
* los módulos en $(n^T,n^{T+\omega}]$ que tengan divisores $Y'$-densos, junto con todos sus divisores.

En el primer tramo $T<v$. En el segundo, incluso permitiendo inicialmente primos arbitrarios mayores que $y$, la condición de densidad obliga a que el mayor factor primo $p$ cumpla $p\le Y'd/p$ para el módulo $d$. En efecto, por debajo de $p$ todo divisor divide a $d/p$ y podemos acercar $R$ a $p$ por abajo. Así $\log_n p\le(T+\omega+d_0)/2<v$ pues $T\le1/6$ y $\delta<1/6$. La condición de prefijo no resta peso en ninguno de los dos tramos.

La familia es cerrada bajo divisores. Cada $e\in\mathcal D_v$ por encima de $n^T$ tiene divisores $Y$-densos. Si $e\mid d$ procede de la segunda parte, $d/e\le n^\omega$. Para $1\le R\le e$ tomamos un divisor $l\mid d$ en $[R/Y',R]$. Entonces $(l,e)$ está en $[R/Y,R]$, ya que $l/(l,e)\le d/e$. Para $e\le R\le Ye$ basta $e$.

El cuadrado de Selberg de C-19 §4 sirve para cualquier familia cerrada bajo divisores. Con $g(p)=1/(p-1)$ y $\nu(p)=1/(p-2)$ extendidos por multiplicatividad, su media en el modelo independiente de aciertos con probabilidad $g(p)$ vale
$$
 \frac1{G_v},\qquad G_v=\sum_{d\in\mathcal D_v}\nu(d).
$$
En efecto la inversión y $\sum_{j\in\mathcal D_v,\ d\mid j}\nu(j)\le\nu(d)G_v$ solo usan ese cierre. Conservamos la cota $4\cdot3^u$ para los coeficientes del cuadrado.

Tras multiplicar por el acierto en $q$, todo módulo es $m=q[e,d]$ para $e,d\in\mathcal D_v$, con $[e,d]$ su mínimo común múltiplo. Tenemos $m\le n^{H+2\omega}$. Para aplicar (4) basta probar que si $m>n^H$ entonces $m$ tiene divisores $Y$-densos. Suponemos $e\ge d$, con lo que $e>n^T$ y ya tiene esa propiedad. Si $D$ la tiene y $l\le YD$, también la tiene $Dl$. En los intervalos $[1,YD]$ y $[l,YDl]$ usamos respectivamente divisores de $D$ y sus múltiplos por $l$. Primero tomamos $D=e$, $l=[e,d]/e\le d\le e$. A continuación $D=[e,d]>n^{H-v}$ y $l=q$, pues $2v\le 2s<H+\delta$ eventualmente. Esto da la densidad requerida. El mayor primo de $m$ es $q$, así que al sumar los cuadrados multiplicados por un acierto ningún módulo se repite por distintos $q$.

## 5. Peso que aporta la ampliación

Escribimos $B_0$ y $\ell$ como en C-19 §3. Para $0\le t'\le1$ la masa de todos los módulos libres de cuadrados con primos $>y$ se expresa como
$$
 \sum_{d\le n^{t'}}\nu(d)=B_0(t'/r)+O(u^2/L).
$$
Aquí y en este apartado se sobreentiende la restricción a dichos módulos. La fórmula es la estimación de Mertens de C-19 §4 aplicada sin restricción de prefijo, con $x=t'/r\le u$. Por $B_0(x)/(x+1)\to 2\ell$, la medida de masas $r\nu(d)/(2\ell)$ en $\log_n d$ tiene función acumulada $t'+o(1)$ uniformemente, incluso cerca de cero. En particular la masa normalizada completa en $(T,T+\omega]$ es $\omega+o(1)$.

Para un módulo sin divisores $Y'$-densos escribimos sus primos en orden creciente. Algún primo debe superar $Y'$ por el producto de todos los anteriores, pues en otro caso el argumento de multiplicación del apartado 4 construye la densidad desde 1. Por tanto se puede escribir $d=AB$ con $B>1$ y todos los primos de $B$ mayores que $Y'A$. Contamos todas estas factorizaciones para mayorar la pérdida.

Para $a=\log_n A$, el peso sin normalizar de los $B$ admisibles con $d$ en la ampliación es
$$
 B_0\left(\frac{T+\omega-a}{a+d_0}\right)
 -B_0\left(\frac{T-a}{a+d_0}\right)+O(1/L),
$$
extendiendo $B_0(x)=1$ para $x\le1$. Se vuelve a usar la estimación de Mertens con límite inferior $n^{a+d_0}$ y argumento acotado pues $d_0>0$. El término vacío se cancela incluso si un extremo es negativo. Los factores de $A$ y $B$ son disjuntos automáticamente. La diferencia es continua en $a,T$ en los compactos considerados. Integrándola respecto a la medida normalizada en $A$ se obtiene la integral ordinaria en $0\le a\le1$ más $o(1)$ uniforme en $T$, por la convergencia de las acumuladas y aproximación uniforme por particiones. La integral vale
$$
 \int_T^{T+\omega} I(t')\,dt',\qquad
 I(t')=\int_0^{(t'-d_0)/2}
 B_0'\left(\frac{t'-a}{a+d_0}\right)\frac{da}{a+d_0}.
$$
Se aplica la fórmula fundamental del cálculo por tramos y Tonelli. Para $x>1$ tenemos $B_0'(x)=B_0(x-1)/x$, igual a $1/x$ si $x\le2$ y a lo sumo $57/100$ si $x\ge2$ por C-19 §3. Como $t'\ge 2d_0$ para $n$ grande, separando en $a=(t'-2d_0)/3$ resulta
$$
 I(t')\le\frac{57}{100}\log\frac{t'+d_0}{3d_0}+\log(4/3)
 \le\frac{57}{100}\log\frac{1/6+\delta}{3d_0}+\log(4/3)<\frac23.
$$
Para la segunda integral se ha integrado $1/(t'-a)$. En consecuencia
$$
 G_v\ \ge\ \frac{2\ell}{r}(T+\omega/3-o(1)),\qquad
 \frac1{G_v}\ \le\ \frac r\ell\left(\frac1{A_0-v}+o(1)\right),
 \quad A_0=\tfrac12+2\omega/3=63/125 . \tag{5}
$$
Todos los restos de (5) son uniformes para $z_0\le v\le s$. Las desigualdades estrictas con logaritmos aquí y en el siguiente apartado se comprueban con extremos racionales en el control adjunto. Para $x>1$ se usa $z=(x-1)/(x+1)$ y la suma $2\sum_{j=0}^{k-1}z^{2j+1}/(2j+1)$, con error positivo a lo sumo $2z^{2k+1}/((2k+1)(1-z^2))$.

## 6. Primer acierto y aplicación

Empezamos con el polinomio inferior de C-19 §5 hasta $n^{z_0}$, de nivel $H$. En la notación de ese apartado, su media independiente es al menos
$$
 \frac r{z_0} f((H+\lambda r)/z_0)-O(u^3/L)
 =\frac r\ell(2\log 2+o(1)).
$$
Se usa la continuidad y $f(3)=\log2/(3\ell)$. Para pasar a $Z$ se resta, por cada $n^{z_0}<q\le Z$, el indicador de acierto en $q$ por la cota superior del apartado 4 de haber evitado **todos** los anteriores. Es la identidad del primer acierto con los signos correctos. La media del término restado es $g(q)/G_v$. Por (5) y Mertens queda una media de al menos
$$
 \frac r\ell\left(2\log2-\int_{z_0}^{s}\frac{dv}{v(A_0-v)}+o(1)\right).
$$
El margen constante entre paréntesis es positivo, pues
$$
 2\log 2-\frac1{A_0}\log\frac{s(A_0-z_0)}{z_0(A_0-s)}>\frac3{1000}.
$$
Al pasar a la cuenta sobre $\mathcal B'$ se aplica (4) una sola vez. Los coeficientes de los polinomios valen $L^{o(1)}$ en módulo por C-19 §5 y la unicidad del mayor primo en el apartado 4. Los módulos del polinomio inicial están dentro del primer nivel y los terminales dentro de la unión de los dos niveles. Se obtiene $\gg r|\mathcal B'|$ con error aditivo $O(nL^{-5})$. Con (3) se sigue (1).

En C-17 tomamos $\mathcal P=S\cap(y^2,Z]$, donde $S$ son los primos de la parte baja que han abandonado la clase del centro. En una dirección desde $b$ caben todas las distancias hasta $n/3$. Las prohibiciones de $S$ son no nulas y ninguna clase que siga en el centro cubre las distancias $pm$ consideradas. Si $w=Lh/n$ es acotado, (1) y la capacidad $4\pi(n)$ de la banda final dan
$$
 M_>=O(u/t^2)=o(1),\qquad M\le\log 2+o(1)<1.
$$
El resto de C-17 vale literalmente con su corrección y el nuevo $Z$. En concreto $Z\le n^{29/100}$, $Z\le\sqrt X/L^C$ para $X\ge n^{7/10}$ y $C$ fijo, y $\log(n/Z)\gg L$. Son los requisitos para los productos, la distribución de los prefijos de lisos y el recuento en una clase prima. Por tanto se conservan también el término exponencial y la constante de segundo orden.

## 7. Control finito

El programa comprueba las dos desigualdades logarítmicas con racionales y los parámetros del teorema externo. Ensaya la separación por cruce con multiplicidades, la regla de los saltos de divisores, las clausuras y los niveles de los cuadrados con exponentes discretos, además de la identidad del primer acierto. Los controles finitos no demuestran (4) ni prueban las estimaciones asintóticas.
