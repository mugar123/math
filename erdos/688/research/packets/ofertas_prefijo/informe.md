# B-172 · Cuánta información del prefijo necesitan las ofertas

Codex, productor «ofertas_prefijo», 26 de diciembre de 2026. Prueba escrita de autor pendiente de revisión independiente.

**Resultado.** En la banda $(0{,}37,0{,}495]$ sí se puede imponer la pérdida de Poisson al observar la unión de las filas ya jugadas y renovar los menús en lotes de masa máxima $o(1)$. Para impedir la ganancia $\alpha/70$ con $\alpha=9/10$ bastan **mil lotes fijos y $n^{0{,}149+o(1)}$ bits** en total. Una variante aleatoria consulta solo $n^{0{,}149+o(1)}$ clases anteriores, sin recibir la unión de las filas. Estas dos últimas cotas admiten respuestas arbitrarias.

En sentido inverso, si la pérdida libre normalizada tiende a cero, **$O(\log n)$ bits no bastan para imponer Poisson contra todas las reglas**. Para impedir $\alpha/70$ hacen falta al menos $2a_\alpha\log_2 n$ bits en primer orden, donde $a_\alpha>0{,}37$ se da en (13). Esto vale incluso midiendo información mutua. En $\alpha=9/10$ tampoco bastan tres consultas adaptativas a respuestas anteriores. Para experimentos concretos de prioridades obtengo umbrales exactos de bits y de consultas. El intervalo entre las cotas generales sigue abierto. No he obtenido una mejora de $1/e$.

**Dos precisiones.** Si solo se leen respuestas en un árbol determinista, bajo la misma hipótesis imponer Poisson requiere $n^{0{,}495+o(1)}$ consultas en primer orden, por §8. El §9 trata por separado la densidad $n^{-1/300}$ y las omisiones del criterio de ternas de B-171. Da condiciones suficientes de transferencia para pocos menús posibles o pocas consultas. También se obtiene una política que impone el criterio con más información.

## 1. Juego y recuentos

Fijo $u=37/100$, $v=99/200$, $P=\{p\text{ primo}:n^u<p\le n^v\}$, $I=\{1,\ldots,n\}$. Se ofrece un menú $M_p\subseteq\mathbb Z/p\mathbb Z$ de tamaño $\ge m_p=\lfloor\alpha p\rfloor$ por primo, con **una** densidad $0<\alpha<1$ fija y $n$ suficientemente grande para tener $m_p\ge1$. Todas las respuestas eligen **una** clase del menú por primo. El adversario fija los lotes disjuntos y ordenados que particionan $P$. Al llegar un lote muestra simultáneamente sus menús antes de recibir cualquiera de sus respuestas. Las respuestas son irrevocables. Las cotas del adversario especifican qué observa del pasado. Las monedas privadas del jugador son independientes de las monedas iniciales del adversario.

Un mensaje de realimentación sale de un codificador del pasado hacia quien prepara los menús siguientes. Contabilizo el mensaje completo, incluida la identidad de las etiquetas si no se conocen de antemano. El cálculo local y la descripción pública de la regla son gratuitos. Se permiten cálculos exhaustivos. Una cota de $B$ bits significa a lo sumo $2^B$ transcripciones posibles una vez fijado el azar del adversario. En particular el número de **sistemas completos de menús** posibles es a lo sumo ese. Esta cuenta distingue lo que lee el codificador y lo que comunica. La versión con consultas de §3 restringe además lo que se lee.

Para una selección parcial en $A\subseteq P$ pongo
$$
 X_{p,z}(x)=1_{x\equiv z\bmod p},\quad D=\sum_{p\in A}X_{p,b_p},\quad
 U=1_{D>0},\quad g=D-U,\quad w=E g,\quad s_A=\sum_{p\in A}\frac1p.
$$
$E$ promedia posiciones de $I$ y $\mathbb E$ promedia el azar. La unión observada se identifica con $U$. Uso $s_n=s_P$, $s=\log(v/u)=\log(99/74)$, $G(t)=t-1+e^{-t}$. Los logaritmos sin base son naturales. $w_*$ minimiza $w$ en $P$ con **todas** las clases disponibles. La ganancia en el juego completo es $G(s)-w$. El exceso de incidencias es $nw$ y la proporción de huecos es $1-E D+w$.

**Ensayo y refutación.** El primer ensayo era ofrecer las clases que más chocan con $U$ y después congelar las ofertas por lotes. La prueba contraria debía reutilizar un único perfil libre en muchos primos sin revelar la traslación actual. El criterio de parada era una cota por lotes o por información que distinguiera las direcciones. Los §§3 y 5 dan cotas opuestas para reglas arbitrarias. Los §§6–7 aíslan el efecto de saber qué regla se intenta neutralizar. No se presupone que una misma cota pase de un juego al otro.

### Recuentos uniformes

Reconstruyo las herramientas de [B-166, §§1 y 6.1](../poisson_minimo/informe.md) y de [su revisión, §1](../../reviews/prioridades/informe.md). Para exponentes fijos $0<a<b\le1$ la masa en $(n^a,n^b]$ es $\log(b/a)+O_a(1/\log n)$. En efecto, cada potencia prima en $(m,2m]$ aporta al menos el logaritmo de su primo a $\log\binom{2m}m$ por las diferencias de suelos. La suma diádica da $\sum_{p^k\le y}\log p=O(y)$ y, separando en $\sqrt y$, $\pi(y)=O(y/\log y)$. En $\log(\lfloor y\rfloor!)=y\log y+O(y)$ por integración, reemplazar los suelos por $y/p^k$ cuesta $O(y)$. Tras dividir por $y$, las potencias $k\ge2$ cuestan $O(1)$ por $\sum_{m\ge2}\log m/(m(m-1))<\infty$. Queda $\sum_{p\le y}(\log p)/p=\log y+O(1)$ y basta sumar por partes contra $1/\log y$.

Con $N=|P|\ll n^v/\log n$ y $\rho=n^{2v-1}/\log n+n^{-u}=o(1)$, uniformemente en todas las clases, por un redondeo por fila y por pareja de primos distintos mediante el resto chino,
$$
 ED=s_A+O(N/n),\qquad E\binom D2=s_A^2/2+O(\rho),\qquad
 E D^2=O(1).
 \tag{1}
$$
Para un primo nuevo $q$ y cualquier clase $z$, $q E(D X_{q,z})=s_A+O(qN/n)=s_A+O(\rho)$. En (1) el redondeo de las parejas cuesta $\le N^2/n$ y la diagonal omitida $\le n^{-u}s_n$. Así $\rho=o(n^{-1/100})$ incluso en esta banda. El factor logarítmico será necesario en §9. En particular, los cruces tienen masa prescrita aun cuando el coste en exceso sea pequeño.

Para una función real $f$ defino $T_{p,z}f=pE(f X_{p,z})$, $\Delta_{p,z}f=T_{p,z}f-E f$ y $V_p(f)=p^{-1}\sum_z|\Delta_{p,z}f|^2$. Para primos hasta un entero $Q$ se tiene
$$
 \sum_{p\le Q}V_p(f)\le(1+3Q^2/n)E f^2 .
 \tag{2}
$$
Por Parseval en cada módulo, a la izquierda aparecen los cuadrados de $|E_x f(x)e(xj/p)|$ para $0<j<p$, con $e(t)=\exp(2\pi i t)$. Las frecuencias están separadas en el círculo al menos por $1/L$, $L=Q^2$. Para la desigualdad dual en cualquier intervalo $J$ de $l$ enteros se mayora $1_J$ por la convolución del indicador de $J$ ampliado $L$ por ambos lados con $1_{[-L,L]}/(2L+1)$. La masa es $l+2L$. Las dos sumas geométricas dan módulo de Fourier $\le1/(4(2L+1)\|y\|^2)$ para frecuencia no entera $y$, con distancia $\|y\|$ al entero más próximo. Desde una frecuencia fija, la $k$-ésima distinta en cada sentido hasta media vuelta dista al menos $k/L$. Como $\sum k^{-2}\le2$, la suma de módulos fuera de la diagonal es $\le L$. Al expandir el cuadrado y usar $2|a b|\le |a|^2+|b|^2$ resulta
$$
 \sum_{h\in J}\left|\sum_\theta c_\theta e(h\theta)\right|^2
 \le (l+3Q^2)\sum_\theta|c_\theta|^2 .
 \tag{3}
$$
Por dualidad de la norma euclídea con $J=I$ se obtiene (2).

## 2. Viendo solo las posiciones cubiertas

Sean $t_j$ las masas recíprocas de los lotes en su orden. Para cualquier partición, incluso si crece el número de lotes, hay una política que usa solo $U$ al comienzo de cada lote y fuerza **para toda respuesta**
$$
 s_n-1+\prod_j(1-t_j)-o(1)
 \ \le w\le\
 s_n-1+\prod_j(1-t_j)+\frac12\sum_j t_j^2+o(1).
 \tag{4}
$$
En particular $|w-G(s)|\le\frac12\sum_j t_j^2+o(1)$, pues $0\le e^{-t}-(1-t)=G(t)\le t^2/2$ y eventualmente $s_n<1$. Con $m$ lotes casi iguales en masa, el error es $\le s^2/(2m)+o(1)$ para $m$ fijo. Para lotes unitarios o de masa máxima $o(1)$ se obtiene la pérdida de Poisson. No afirmo aquí la ley completa del grado.

**Prueba.** Para la desigualdad inferior basta ofrecer las $m_p$ clases de mayor $T_{p,z}U$. Para las dos a la vez se ofrecen las $m_p$ de menor $|\Delta_{p,z} U|$, con empates por residuo creciente. El máximo absoluto ofrecido en esta última política es $\le\sqrt{V_p(U)/(1-\alpha)}$, contando las $p-m_p+1$ clases del último valor o mayores. La primera política da una cota inferior al menos igual para el choque mínimo.

Justifico que el error **sumado** con pesos $1/p$ es $o(1)$ aunque $U$ cambie en cada primo. Agrupo lotes consecutivos cerrando cada grupo en cuanto alcance masa $\delta=1/\log n$ y dejando el eventual resto. Hay $\le1+s_n/\delta$ grupos. Al comenzar cada lote la masa ya jugada desde el comienzo de su grupo es $<\delta$. Si $U_0$ era el indicador al comienzo del grupo, la diferencia $0\le U-U_0$ está dominada por el grado de esas filas. Por (1) y el recuento frente a un primo nuevo,
$$
 |\Delta_{p,z}U-\Delta_{p,z} U_0|\le 2\delta+O(\rho).
$$
También se cumple esa cota para la diferencia de las raíces de $V_p$, por la desigualdad triangular. Por (2) con $Q=\lceil n^v\rceil$ y Cauchy,
$$
 \sum_{\text{grupos}}\sum_{p\text{ del grupo}}\frac{\sqrt{V_p(U_0)}}p
 \ \ll\ \sqrt{s_n n^{-u}(1+s_n/\delta)}=o(1).
$$
El argumento vale para cada historia. La cota es uniforme.

Al añadir un lote de grado $D_j$ el incremento exacto de $w$ es
$$
 E(U D_j)+E((1-U)(D_j-1)_+).
$$
El primer término es $t_j E U$ con error total absoluto $o(1)$. El segundo está entre cero y $t_j^2/2+\binom{N_j}2/n$, con $N_j$ el número de primos del lote, por (1) antes de acumular los redondeos. Sea $r$ la masa jugada antes del lote. Para $1-r+w$ esto da la multiplicación por $1-t_j$, más los errores citados y $O(t_j N/n)$. Se itera desde uno. La suma de los redondeos de parejas es $O(N^2/n)$, lo que prueba (4).

En sentido opuesto, frente a cualquier adversario el jugador puede ordenar los primos recibidos, actualizar $U$ después de cada elección y tomar la clase ofrecida más cercana a la media. Su desviación es $\le\sqrt{pV_p(U)/m_p}$ al promediar en el menú, y $m_p/p\ge\alpha/2$ eventualmente. La misma prueba con lotes unitarios da $w=G(s)+o(1)$. Así se precisa el valor contra ofertas secuenciales sin restricción de observación.

**Coste directo.** Comunicar cada clase en $\lceil\log_2 p\rceil$ bits cuesta $O(n^v)$ en total por el recuento elemental. Basta incluso comunicar los primos hasta $n^v\exp(-\sqrt{\log n})$ en orden creciente y dejar el resto para un solo lote sin realimentación posterior. Su masa es $o(1)$ por la misma suma parcial, y el coste pasa a $O(n^v\exp(-\sqrt{\log n}))$. Estos costes son cotas superiores.

## 3. Una obstrucción con una muestra del prefijo

En $\alpha=9/10$ existe una política con **1000 lotes predeterminados** y realimentación total $O(n^{149/1000}\log^6(2n))$ bits que para toda historia da
$$
 \liminf_{n\to\infty}\ \inf_{\text{respuestas}} w
 \ \ge\ 0{,}02585\ >\ G(s)-\alpha/70+0{,}0001 .
 \tag{5}
$$
La codificación determinista puede tomar como entrada únicamente los conjuntos de posiciones cubiertas en las fronteras de lote. Otra política, aleatoria, lee directamente $O(n^{149/1000}\log^5(2n))$ respuestas anteriores contando repeticiones. Para cualquier jugador causal alcanza la misma cota salvo un error $o(1)$ con probabilidad $1-o(1)$, con tasas uniformes en el jugador. En esta versión el jugador desconoce las futuras consultas. No se toma un suceso común a todos los jugadores después de revelar la muestra.

### 3.1. Palabra transmitida y regla de decisión

Fijo un prefijo de masa $r$ con primos hasta $n^a$, y un lote posterior de primos $q\le n^b$ disjunto de él. Se puede ignorar lo ya jugado entre los dos. En la aplicación $u\le a\le b\le v$ y
$$
 2a+b\le1+2\beta,\qquad \beta=149/1000.
$$
Para $r=0$ no se pide nada y se ofrecen clases arbitrarias. En otro caso, sean $L=\lceil 10\log(2n)\rceil$ y $m=\lceil n^\beta L^5\rceil$. Se forman dos listas de $m$ extracciones cada una. Se sortea cada primo $p$ del prefijo con probabilidad $1/(rp)$, independientemente y con reposición, y se registra su clase. Escribiendo $X_p$ para la fila registrada, defino
$$
 F=\frac{r^2}{m^2}\sum_{\substack{p\text{ en la primera lista},\ l\text{ en la segunda}\\p\ne l}}
 p l X_p X_l,\qquad H=F/2 ,
$$
contando ocurrencias. Para $q$ se ofrecen las $m_q$ clases de **menor** $T_{q,z}H$. La regla usa solo las dos listas, con su identidad de primos, y la masa conocida del prefijo. El signo se debe a $U=D-g$ y a que $T_{q,z}D=r+o(1)$ para todas las opciones. Una estimación **superior** del exceso sirve para conseguir más choque con $U$.

El muestreo adapta [B-166, §5.2](../poisson_minimo/informe.md) y [B-102, §2](../distancia/informe.md). Hay dos diferencias. El tamaño viene dado por el producto de **dos** primos del prefijo y **uno** del lote. Además el receptor desconoce $D$ y por ello no puede ordenar las clases por $F/D$. Se separa la contribución ordinaria de la de los grados grandes para medir el coste de sustituirlo por $H$.

### 3.2. Lo que certifica la muestra

Pongo $Y=\binom D2 1_{D\le L}$ y tomo $0/0=0$. Con probabilidad $1-o(1)$ se tienen simultáneamente
$$
 \begin{split}
 E H&\le r^2/2+o(1),\\
 |T_{q,z}(F/D)-T_{q,z}g|&\le 2/L,\\
 |T_{q,z}(H1_{D\le L})-T_{q,z}Y|&\le 2/L
 \end{split}
 \tag{6}
$$
para todas las clases de todos los primos del lote. Aquí y en la prueba $D$ es el del prefijo escogido. El receptor no necesita saber qué puntos cumplen $D\le L$.

En efecto, $\mathbb E F=D(D-1)$ por independencia de las dos listas. Para las dos últimas pruebas el núcleo en un par de etiquetas distintas es
$$
 K(p,l)=r^2 p l q\,E(X_p X_l X_{q,z}\,c(D)),\qquad
 c(D)=1/D\quad\text{o}\quad c(D)=1_{D\le L}/2 .
$$
En la diagonal se pone cero. Tres primos distintos tienen producto $>n$ porque $3u>1$, así que $0\le K\le B=n^{2a+b-1}$, usando $r\le1$ eventualmente. La media al fijar $p$ y sortear $l$ es $\le r p q E(X_pX_{q,z}D c(D))\le2L$ por el recuento de parejas. Lo mismo al intercambiarlos.

Para una variable en $[0,M]$ de media $d$ el promedio de $m$ copias independientes difiere de $d$ en más de $h>0$ con probabilidad
$$
 \le 2\exp\left(-\frac{m h^2}{4M(d+h)}\right).
$$
Por convexidad entre los extremos, el momento exponencial centrado con parámetro $\pm x/M$ está acotado por $\exp(d x^2/M)$ si $0\le x\le1/2$, usando $e^{\pm x}-1\mp x\le x^2$. Basta Markov con $x=h/(2(d+h))$. Si $M=0$ el error es cero.

En la primera lista se aplica la cota a las medias por fila con $M=2L$ y $h=1/L$. También a cada columna con $M=B$ y $h=2L+8BL/m$. En este último caso $d\le h$ y el exponente en módulo es $\ge L$. Con estos aciertos la media de cada columna muestreada es $\le M'=4L+8BL/m$. Condicionando en la primera lista, la segunda promedia esas columnas con media $\le2L+1/L$ y $h=1/L$. El exponente en módulo es al menos una constante positiva por $\min(m/L^4,m^2/(BL^4))$, que supera $L$ eventualmente pues $m\ge\sqrt B L^5$ y $B\ge n^{3u-1}$. Hay $O(n^3)$ pruebas en total. El error conjunto tiende a cero. Para $E H$ los sumandos $r^2p l E(X_p X_l)/2$ son acotados por uno fuera de la diagonal. Solo comparten una extracción $O(m^3)$ parejas de sumandos, de modo que la varianza es $O(1/m)$. Su media es $E\binom D2$, y (1) y Chebyshev completan (6).

### 3.3. Coste de ignorar el grado en el receptor

Sea $\mu=E Y$. Por (1), $E Y^2\ll L^2$. Para cada $q$ salvo un conjunto de masa recíproca $O(n^{-u} L^5)=o(1)$, la proporción de clases con $|T_{q,z}Y-\mu|>1/L$ es $\le1/L$. En efecto cada primo excepcional gastaría más de $L^{-3}$ en (2). Así para los demás primos al menos $1-1/L$ de las clases satisfacen $T_{q,z}(H1_{D\le L})\le\mu+3/L$.

Sea $H'=H1_{D>L}$. Su media es $\le r^2/2-\mu+o(1)$ promediando (6) en $z$ para cualquier primo del lote no vacío. En cualquier $q$, la media de $T_{q,z}H'$ sobre sus clases es $E H'$. Por Markov al menos una fracción $\alpha+1/L$ tiene $T_{q,z}H'\le E H'/(1-\alpha-1/L)$, incluyendo el caso de media nula. Queda una fracción $\ge\alpha$ que satisface a la vez las dos cotas. Basta que **existan** esas clases para acotar la puntuación máxima entre las $m_q$ ofrecidas. Como $F/D\le H$ punto a punto, en las clases ofrecidas de cada primo no excepcional,
$$
 T_{q,z}g
 \le T_{q,z}H+2/L
 \le \mu+\frac{r^2/2-\mu}{1-\alpha}+o(1)
 \le \frac{r^2}{2}+\frac{\alpha}{1-\alpha}\left(\frac{r^2}{2}-w\right)+o(1).
 \tag{7}
$$
La última desigualdad usa $\mu\ge E(g1_{D\le L})\ge w-E D^2/L$. Todos los errores son uniformes para la densidad fija y los lotes indicados. El término $r^2/2-w$ mide la diferencia entre las parejas y el exceso. Cobrar $r^2/2$ completo en su lugar empeoraría el resultado.

### 3.4. Mil lotes y certificado

Tomo $x_j=(2960+j)/8000$ para $0\le j\le1000$ y el lote $j$ en $(n^{x_{j-1}},n^{x_j}]$ para $j\ge1$. El prefijo que se consulta al preparar ese lote acaba en $x_{k_j}$, con
$$
 k_j=\min\left(j-1,\left\lfloor(1504-j)/2\right\rfloor\right).
$$
Es el mayor índice anterior con $2x_{k_j}+x_j\le1{,}298$. No se consulta el lote actual. Sean $r_j=\log(x_j/u)$, $c_0=0$ y
$$
 c_j=c_{j-1}+(r_j-r_{j-1})
 \left(r_{k_j}-5 r_{k_j}^2+9 c_{k_j}\right).
 \tag{8}
$$
El exceso normalizado después del lote $j$ es $\ge c_j-o(1)$ por inducción. El choque con la unión anterior al lote es al menos el choque con la del prefijo consultado. Para este último, (7) da $T_{q,z}U\ge r-5r^2+9w-o(1)$ usando (1). Se omiten los primos excepcionales a coste $o(1)$ y se suman los choques con pesos $1/q$. La masa del lote es $r_j-r_{j-1}+o(1)$ y la del prefijo $r_{k_j}+o(1)$. El coeficiente de $w$ es positivo y las pérdidas dentro del lote solo pueden aumentar el resultado. Esto prueba (8) como cota inferior. El número de pasos es fijo antes de pasar al límite.

En el [verificador](verificar.py), «certificate» encierra cada $r_j$ entre múltiplos de $10^{-18}$. Con $y=(x_j-u)/(x_j+u)$ usa $2\sum_{i=0}^{11}y^{2i+1}/(2i+1)$ y resto entre cero y $2y^{25}/(25(1-y^2))$. En (8) se redondean los términos positivos por abajo y el cuadrado restado por arriba. Se comprueba el signo de cada factor y se redondea hacia abajo cada incremento. El resultado es
$$
 c_{1000}\ge 25852823089327943\cdot10^{-18}>0{,}02585,\qquad
 s-1+74/99-9/700 < 0{,}02575.
$$
Esto certifica el margen de (5).

Para la política determinista el codificador guarda $U$ en las fronteras. En la frontera que se consulte puede escoger **cualquier** perfil de ese prefijo que dé el mismo $U$, pues $T_{q,z}U$ no cambia y por (1) su $w$ difiere del real en $O(N/n)$. Se elige una palabra satisfaciendo (6) por existencia, por ejemplo minimizando el máximo de los tres errores respecto de sus medias exactas. Las tres medias se calculan con el perfil representante. El tercer error, como los otros, puede exigirse $\le 2/L$ eventualmente por la prueba anterior. Se transmiten $2m$ pares de enteros de $O(\log n)$ bits por lote.

Para la política con consultas se extraen directamente las listas del prefijo real, con azar fresco **después** de haberse fijado las respuestas consultadas. En cada historia (6) falla con probabilidad condicional $o(1)$ uniforme. La unión sobre mil lotes basta. Se ofrecen las clases de menor puntuación aun si ha fallado la muestra. Así se evita tanto observar $D$ como verificar el éxito en tiempo de juego.

## 4. Qué puede pasar con poca información

Para las cotas inversas fijo una sucesión en la que $w_*=o(1)$ y, para cada $n$, un perfil libre $b$ que lo realiza. Es una **hipótesis**, que se usa desde aquí hasta las implicaciones de §8. El §9 es independiente de esa hipótesis. Se puede publicar $b$ antes del juego. En una subbanda designada $A$, el jugador toma en cada primo el primer $b_p+h_i$ ofrecido, $1\le i\le K$. Las $K$ traslaciones son comunes a los primos, independientes y uniformes en $[0,H)\cap\mathbb Z$ con $H=\lfloor n^\gamma\rfloor$, $0<\gamma<1$. $K$ es fijo antes de tomar $n\to\infty$. Si no acierta ninguna, o si $p\notin A$, el jugador escoge un elemento uniforme del menú con una moneda privada independiente por primo. Todo ello se puede hacer al recibir cada menú, sin conocer el futuro. Aun trasladado, el exceso de cualquier subperfil es $\le w_*+O((H+N)/n)=o(1)$, pues los intervalos extremos de longitud $H$ aportan $\le Hs_n+N$ incidencias cada uno.

### 4.1. Sistema de menús fijado de antemano

En los cálculos siguientes se fija el sistema completo de menús, sin prescribir cómo se produjo. Sean $S\subseteq P$ unos primos todavía sin asignar para una prioridad y $h$ la traslación de esa prioridad, uniforme y por el momento independiente de $S$ y los menús. Para $p\in S$, $A_p(h)=1_{b_p+h\bmod p\in M_p}$. Escribo
$$
 t(h)=\sum_{p\in S} A_p(h)/p,\qquad
 \bar t=\sum_{p\in S}|M_p|/p^2\ge\alpha s_S-o(1),\qquad
 D_h=\sum_{p\in S}A_p(h)X_{p,b_p+h}.
$$
Si $S$ está en $(n^a,n^d]$ con $u\le a<d\le v$, entonces
$$
 \mathbb E_h|t(h)-\bar t|^2
 \ll\frac{n^{-a}+n^d/H}{\log n}.
 \tag{9}
$$
También se cumple para $h$ uniforme en una progresión de $l$ términos de paso coprimo con los primos de $S$, reemplazando $H$ por $l$. En efecto, en un bloque $Q<p\le2Q$ el término centrado de cada $p$ tiene frecuencias no nulas de denominador $p$, permutadas por el paso de la progresión. La suma de cuadrados de coeficientes del bloque es $\le\sum p^{-2}\ll 1/(Q\log n)$ por Parseval y el recuento elemental. Se aplica (3) y se divide por $l$. Al sumar las raíces de las cotas por bloques diádicos, las sumas de $Q^{-1/2}$ y $Q^{1/2}$ se acotan cada una por una serie geométrica desde su extremo. El redondeo de $2Q$ al entero superior solo afecta a la constante.

Para una prueba fija $|f|\le1$ también vale
$$
 \mathbb E_h\big|E(f D_h)-t(h)E f\big|^2
 \ \ll\ n^{-a}+1/l
 \tag{10}
$$
con $l=H$ o en la misma progresión. Por Cauchy el cuadrado es $\le s_S\sum_{p\in S}|\Delta_{p,b_p+h}f|^2/p$. Cada residuo aparece con probabilidad $\le 1/p+1/l$. Se concluye por (2). Basta que $S,f$ sean fijos al condicionar en las traslaciones anteriores. Así se trata el indicador de los huecos que dejan las prioridades previas, aun cuando las ofertas de un mismo primo para las distintas prioridades sean el mismo conjunto.

Para $H\ge n^{2v}$ y el intervalo completo hay una cota más fuerte **después de centrar**. Pongo $C(h)=E(fD_h)-t(h)E f$ y $c=\sum_{p\in S}p^{-2}\sum_{z\in M_p}\Delta_{p,z}f$. Entonces
$$
 |c|\le\left(\sum_{p\in S}p^{-2}\sum_{l\in S}V_l(f)\right)^{1/2}=o(1),\qquad
 \mathbb E_h|C(h)-c|^2\ll n^{-2a}.
 \tag{10a}
$$
La primera cota es Cauchy sobre las medias por módulo y (2). Para la segunda, $C(h)=\sum_{p\in S}A_p(h)\Delta_{p,b_p+h}f/p$. Se quita la constante de cada término en su período y queda una suma de frecuencias distintas con suma de cuadrados de coeficientes $\le\sum_{p\in S}V_p(f)/p^2\ll n^{-2a}$ por Parseval y (2). La desigualdad (3) con $Q=\lceil n^v\rceil$ da el resultado. No se necesita que el centro $c$ sea la media sobre $[0,H)$.

**Relleno.** Una vez fijadas todas las traslaciones, sea $t$ la masa total elegida mediante prioridades y $w_T$ el exceso normalizado de esas elecciones. Para los primos restantes $R$ pongo $V_p(x)=1_{x\bmod p\in M_p}/|M_p|$ y $V=\sum_{p\in R}V_p$. En cada fila el error de $E V_p$ respecto de $1/p$ es $\le1/n$ y en cada pareja distinta el de $E V_p V_q$ respecto de $1/(pq)$ también, por el promedio del resto chino. Como $\sum E V_p^2\le\sum (1/p+1/n)/m_p=o(1)$, queda $E(V-s_R)^2=o(1)$. La probabilidad de no impactar en $x$ con el relleno es $\prod_{p\in R}(1-V_p(x))=e^{-V(x)}+o(1)$ uniformemente por $\sum m_p^{-2}=o(1)$. Su distancia media a $e^{-(s_n-t)}$ tiende a cero. Multiplicando por el indicador de huecos de las prioridades y usando (1), se obtiene, como en [B-166, §5.1](../poisson_minimo/informe.md),
$$
 w=s-1+e^{-s+t}(1-t+w_T)+o_{\mathbb P}(1),\qquad
 G(s)-w=e^{-s+t}(G(t)-w_T)+o_{\mathbb P}(1).
 \tag{11}
$$
Para cada tolerancia fija la probabilidad de error del relleno es menor que cualquier potencia inversa de $n$, uniformemente en los datos fijos, para $n$ grande. En efecto al variar la moneda de $p$ se cambia $w$ en $\le c_p=2(1/p+1/n)$. Revelándolas sucesivamente, los incrementos de la esperanza condicionada tienen media condicional cero y módulo $\le c_p$. Por convexidad en los extremos y $\cosh x\le e^{x^2/2}$ su momento exponencial condicional en $\lambda$ es $\le e^{\lambda^2 c_p^2/2}$. La iteración, Markov en ambos signos y la optimización dan cola $\le2\exp(-h^2/(2\sum c_p^2))$ a distancia $h$ de la esperanza. Se usa $\sum c_p^2=O(n^{-u})$.

### 4.2. Paso a un árbol causal

Sea $Y$ el conjunto de las monedas privadas del jugador, incluidas las traslaciones y una moneda de relleno por primo, usada o no. Pueden tomarse finitas, con denominador común múltiplo de $1,\ldots,n$ para los rellenos. Sea $\mathcal M$ la tupla completa de menús que se termina viendo. La pérdida de esta regla es función de $(Y,\mathcal M)$ incluso si la tupla se eligió en respuesta al pasado. Los cálculos de §4.1 son **para la ley producto** de un $Y$ nuevo y cualquier tupla fijada. No se condiciona en la hoja real fingiendo que las monedas sigan independientes.

Si un suceso $E_0$ de estas dos variables tiene probabilidad $\le z$ para toda tupla fija con un $Y$ nuevo, en un árbol de $T$ posibles tuplas su probabilidad real es $\le Tz$, por unión. Se pueden fijar primero todas las monedas del adversario, independientes inicialmente de $Y$. Para un canal más general, escribo $\pi$ para la probabilidad real y $\mathcal I$ para la información mutua en bits entre $Y$ y $\mathcal M$. Entonces
$$
 \mathcal I \ \ge\ \pi\log_2(1/z)-1 .
 \tag{12}
$$
En efecto $\mathcal I$ es la divergencia entre la ley conjunta y el producto de sus marginales. Agrupar $E_0$ y su complemento da por convexidad de $x\log x$ una cota inferior por la divergencia binaria. La probabilidad producto de $E_0$ es $\le z$ y la entropía binaria es $\le1$, de donde (12), con la convención usual para sucesos nulos. Si la realimentación tiene $B$ bits, $\mathcal I\le B$. Añadir las monedas iniciales del adversario a la observación solo aumenta la información por la misma convexidad. Condicionando en ellas, la entropía de las posibles tuplas es $\le B$ y esas monedas solas no aportan información sobre $Y$.

## 5. Información necesaria frente a todas las decisiones en línea

### 5.1. Para impedir $\alpha/70$

Para cada $\alpha$ fija pongo
$$
 a_\alpha=v\exp\left(-\sqrt{\frac4\alpha
            \left[-\log(1-e^s\alpha/70)\right]}\right).
 \tag{13}
$$
Se tiene $u<a_\alpha<v$. En efecto, por derivación $\log y>2(y-1)/(y+1)$ para $y>1$, luego $s>50/173>2/7$. Con $e^s<11/8$ y $1-e^{-x}\ge x/(1+x)$,
$$
 e^{-s}\big(1-e^{-s^2\alpha/4}\big)
 > (8/11)\alpha/(49+\alpha)\ge4\alpha/275>\alpha/70.
$$
Esta comparación retoma el margen del [dictamen sobre prioridades, §6](../../reviews/prioridades/informe.md).

Sea $u\le a<a_\alpha$. El jugador usa $A=(n^a,n^v]\cap P$ y $2v<\gamma<1$. Hay $K$ fijo y margen $\epsilon>0$ tales que, para **cada tupla fija**, la probabilidad de
$$
 G(s)-w\le\alpha/70+\epsilon
 \tag{14}
$$
es $O_{a,\alpha}(n^{-2a})$ en la sucesión supuesta. Por tanto en un árbol con $o(n^{2a})$ hojas se supera el tope con probabilidad tendente a uno. Para imponer (14) con probabilidad $1-o(1)$ frente a esta regla se requieren al menos $(2a-o(1))\log_2 n$ bits incluso por (12). Frente a todas las reglas se obtiene $\liminf B/\log_2 n\ge 2a_\alpha$ haciendo subir $a$. Esto último se refiere a imponer $G(s)-w\le\alpha/70+o_{\mathbb P}(1)$ como cota superior, es decir, con parte positiva del exceso sobre el tope tendiendo a cero en probabilidad.

**Prueba.** Sean $r_i$ las masas todavía disponibles antes de la prioridad $i$, y $t_i=r_i-r_{i+1}$ las aceptadas. Al condicionar en las anteriores, (9) da probabilidad $O_\delta(n^{-a}/\log n)$ de que $t_i<\alpha r_i-\delta$ para cada $\delta>0$ fijo. La probabilidad de **dos** fallos cualesquiera es $O_{K,\delta}(n^{-2a}/\log^2 n)$ por condicionamiento sucesivo y unión sobre pares. Por (10a) con $f$ el indicador de los huecos anteriores, el choque de $D_{h_i}$ con esos huecos es $t_i E f$ con error $\le\delta$, salvo probabilidad $O_\delta(n^{-2a})$ por prioridad. Se usó que $c=o(1)$ uniformemente. Sustituir ese grado por su indicador cuesta $o(1)$ por $w_*=o(1)$ y el coste de los extremos.

Así, fuera de sucesos de probabilidad $O_{K,\delta}(n^{-2a})$, todas las pruebas de choque tienen éxito y se puede permitir **una** aceptación por debajo del umbral. La proporción de huecos después de las prioridades es $\prod_i(1-t_i)+O_K(\delta)+o(1)$. Por (11) tras el relleno queda $e^{-s+t}\prod_i(1-t_i)$ con la misma precisión, con $t=\sum t_i$.

Escribo $c_0'=\alpha/(2-\alpha)$. Para una aceptación ordinaria,
$$
 t_i^2-c_0'(r_i^2-r_{i+1}^2)
 =(1+c_0')t_i(t_i-\alpha r_i)\ge-O(\delta).
$$
Para la posible excepción se minimiza $(1+c_0')t_i^2-2c_0' r_i t_i$, que es $\ge-(c_0')^2r_1^2/(1+c_0')$. Sumando y usando $c_0'/(1+c_0')=\alpha/2$,
$$
 \sum_i t_i^2\ge \frac{\alpha r_1^2}2-c_0' r_{K+1}^2-O_K(\delta),
 \qquad r_{K+1}\le(1-\alpha)^{K-1}r_1+O_K(\delta).
$$
Como $r_1\to\log(v/a)$ y $\log(1-t_i)\le-t_i-t_i^2/2$, el ahorro queda acotado inferiormente, salvo $O_K(\delta)+o(1)$, por
$$
 e^{-s}\left(1-\exp\left\{-\log^2(v/a)
 \left[\frac{\alpha}4-\frac{c_0'}{2}(1-\alpha)^{2K-2}\right]\right\}\right).
$$
Por (13) su límite en $K$ supera $\alpha/70$. Se elige primero $K$ con margen, después $\epsilon$ y $\delta$ suficientemente pequeñas, y al final $n$ grande. Esto prueba la cota de probabilidad de (14).

### 5.2. Para imponer la pérdida de Poisson

**Ningún presupuesto $B=O(\log n)$ basta**, siempre bajo $w_*=o(1)$. Más precisamente, para cualquier entero fijo $K\ge1$ sea $A=(n^u,n^b]\cap P$ con $u<b\le v$, $r=\log(b/u)<3/K$, y $H=\lfloor n^{2u}\rfloor$. Para obligar a que esta regla de $K$ prioridades cumpla $G(s)-w\le o_{\mathbb P}(1)$ se necesita
$$
 \liminf_{n\to\infty}\frac{\mathcal I}{\log_2 n}\ge Ku .
 \tag{15}
$$
Si el número de tuplas es $\le n^R$ con $R<Ku$, la regla consigue una ganancia fija positiva con probabilidad tendente a uno. El tamaño de la ganancia puede depender de $R,K,b,\alpha$.

En efecto, para una tupla fija, sean $t_i$ las masas aceptadas y $t$ su suma. El exceso de las prioridades es a lo sumo la suma de sus excesos individuales más los cruces entre prioridades distintas. Utilizan primos disjuntos, así que por (1)
$$
 w_T\le\sum_{i<j}t_i t_j+o(1)\le \frac{t^2}{2}(1-1/K)+o(1).
$$
Por (11) y $G(t)\ge t^2/2-t^3/6$, si $t\ge\eta>0$ se gana al menos $e^{-s}\eta^2(1/(2K)-r/6)-o(1)$, con el error de concentración del relleno para cualquier tolerancia fija. Se restringió la subbanda para tener un margen positivo incluso cuando $K$ es grande.

Fijo $0<\delta<\min(u,b-u)$ y miro solo $(n^u,n^{u+\delta}]$. Si todas las aceptaciones anteriores suman menos de $\eta$, queda aquí masa al menos $\log((u+\delta)/u)/2$ para $n$ grande, eligiendo $\eta$ bastante pequeño. Hago $\eta$ además menor que $\alpha\log((u+\delta)/u)/4$. Al condicionar en las traslaciones previas, (9) en estos primos con $H=\lfloor n^{2u}\rfloor$ da probabilidad $O(n^{-u+\delta}/\log n)$ de aceptar menos de $\eta$ en esta prioridad. Para que $t<\eta$ deben repetirse los $K$ fracasos con suma parcial siempre menor que $\eta$. Su probabilidad es $\ll(n^{-u+\delta}/\log n)^K$ por iteración condicional.

El suceso de que la ganancia no alcance la mitad del margen anterior tiene esa misma cota, incluyendo el fallo del relleno. Aplicar (12) y luego $\delta\downarrow0$ prueba (15) si la probabilidad real del suceso tiende a uno. La unión sobre tuplas prueba el aserto para $R<Ku$ eligiendo $\delta$ suficientemente pequeño. Como $K$ puede ser cualquier entero **fijo**, un mismo adversario que imponga Poisson frente a todas las decisiones debe tener $B/\log_2 n\to\infty$ en la sucesión. No se ha afirmado uniformidad para $K$ creciente.

## 6. Cuándo unos pocos residuos bastan contra prioridades conocidas

La regla del jugador y su perfil $b$ se conocen. Los experimentos siguientes distinguen la filtración directa de una traslación y la observación de respuestas reales.

### 6.1. Una o dos clases filtradas por traslación

Sea $2v<\gamma<1$ como en §5.1. Antes de ofertar, supóngase que se revela $h_i\bmod l_i$ para cada prioridad, donde los $l_i\in P$ se han fijado de antemano. Si los menús solo dependen de estos datos y de azar independiente, persiste el ahorro de §5.1 con probabilidad tendente a uno. Al condicionar en todos los residuos, las traslaciones siguen independientes, cada una uniforme en una progresión de longitud $\ge H/n^v-1$. Se retiran de los cálculos los $l_i$, de masa total $o(1)$ para $K$ fijo. El paso es invertible en todos los módulos restantes. En (9) el cociente $n^d/l$ es ahora $O(n^{2v-\gamma})=o(1)$ y en (10) se conserva el error $o(1)$. Estas dos convergencias bastan para la prueba con tupla fija condicional. No se reclama aquí el exponente de fallo de (14).

Si se revelan dos residuos por prioridad en **primos distintos** $l_i,l_i'\in P$, quedan a lo sumo $1+H/(l_i l_i')\le1+n^{\gamma-2u}=o(n^u)$ candidatos por traslación por el resto chino y $3u>1$. En cada primo se pueden excluir todas las propuestas de los candidatos, pues $K$ es fijo y $1-\alpha>0$. Solo queda el relleno, de pérdida $G(s)+o_{\mathbb P}(1)$ por (11). Esta cota superior ni siquiera necesita $w_*=o(1)$. La distinción se refiere a **estos** residuos filtrados. Un índice de intervalo de igual o menor longitud en bits puede tener un efecto distinto.

### 6.2. Recuperar las traslaciones sin filtración directa

En el experimento de §5.2 hay una política que alcanza la cota $Ku\log_2 n+O_{K,\alpha}(1)$ bits y fuerza $w=G(s)+o_{\mathbb P}(1)$ contra **esa regla**. Solo usa $U$ en las fronteras de $K$ lotes iniciales de dos primos cada uno. Elige $2K$ primos distintos de $A$ con exponente $>(u+b)/2$, que existen eventualmente por el recuento de §1. Después viene un único lote con todos los demás primos.

Particiono $[0,H)$ en intervalos enteros de longitud $L_0=\lfloor(1-\alpha)n^u/(2K)\rfloor$ salvo el último. Antes de la pareja de prueba $i$ se excluyen todas las propuestas compatibles con los intervalos ya comunicados, y se ofrece todo lo restante. En cada primo se excluyen $\le K L_0\le (1-\alpha)p/2$ clases. Lo mismo se hace en el lote final con todos los intervalos comunicados.

Suponiendo bien identificadas las prioridades anteriores, estas no pueden acertar en la prueba $i$. La traslación $h_i$ sigue independiente y uniforme al condicionar en el éxito de las anteriores y en sus valores. En efecto, en esos éxitos cada pareja anterior fue contestada por su prioridad y la prueba de éxito no consultó las posteriores. La probabilidad de exclusión de la nueva propuesta en uno de los dos primos $p$ es $\le K L_0(1/p+1/H)=o(1)$. Con probabilidad $1-o(1)$ las dos respuestas usan $h_i$.

El codificador recupera todas las clases de las pruebas hasta entonces a partir de $U$. Para cualquier primo $p$ ya probado, una clase distinta a la elegida tiene $\ge n/p-1$ puntos y los demás primos probados cubren en ella a lo sumo $\sum_{q\ne p}(n/(pq)+1)<n/p-1$ eventualmente, por ser $\le2K$ primos. La clase elegida es la única íntegramente contenida. Quitando $b_p$ de cada respuesta de la pareja, su producto de módulos es $>n^{2u}\ge H$ y se obtiene $h_i$ unívocamente por el resto chino en el caso de éxito. Se comunica **solo el índice del intervalo**. Para una pareja incompatible se usa un índice por defecto, sin presuponer que el codificador pueda detectar todos los fallos.

Con probabilidad $1-o(1)$ las $K$ identificaciones son correctas por inducción. El lote final impide todas las propuestas. Las pruebas tienen masa $o(1)$ y se concluye por (11) con monedas de relleno nuevas en el lote final. Hay $\lceil H/L_0\rceil$ índices por prueba y $H=\lfloor n^{2u}\rfloor$, como se requería. También funcionaría leyendo las $2K$ respuestas, aunque comunicar todas las clases costaría más. El resultado es una igualdad en primer orden para **esta familia concreta de reglas** bajo la hipótesis de pérdida libre sublineal usada en (15).

### 6.3. Tres respuestas observadas y dos prioridades

Hay una diferencia entre recibir una función arbitraria del prefijo y consultar los residuos efectivamente elegidos en unos pocos primos. En este párrafo el adversario tiene acceso **solo** a consultas de esta segunda clase. Puede escoger cada primo ya jugado a partir de sus monedas y las contestaciones anteriores, sin recibir información adicional del jugador. En particular la identidad del siguiente primo consultado no la elige un codificador que haya visto el resto del prefijo.

Para $\alpha=9/10$, $K=2$, $A=P$, $2v<\gamma<1$, tres consultas en total dejan una ganancia que supera $\alpha/70$ con probabilidad $1-o(1)$ bajo $w_*=o(1)$. **Cuatro consultas bastan** para imponer la pérdida $G(s)+o_{\mathbb P}(1)$ contra esas dos prioridades concretas.

Para la primera parte, el exceso de los aciertos prioritarios es $\le t_1 t_2+o(1)$ por (1) y el coste individual $o(1)$ de cada traslación. Fijadas las monedas del adversario, hay a lo sumo $(1+\lceil n^v\rceil)^3$ transcripciones, pues se puede registrar un símbolo vacío si se hacen menos consultas. La concentración exponencial del relleno de (11) vale tras unir sobre todas ellas. De aquí
$$
 G(s)-w\ge e^{-s}\big[1-e^{t_1+t_2}(1-t_1)(1-t_2)\big]-o_{\mathbb P}(1)
 \ge e^{-s}\big[1-e^{-(t_1^2+t_2^2)/2}\big]-o_{\mathbb P}(1).
$$
Si $t_1\ge\alpha s-o(1)$ o $t_2\ge\alpha(s-t_1)-o(1)$, se tiene $t_1^2+t_2^2\ge s^2\alpha^2/(1+\alpha^2)-o(1)$, minimizando en $t_1$ en el segundo caso. El ahorro supera $\alpha/70$ con margen fijo, pues para $\alpha=9/10$
$$
 \frac8{11}\cdot\frac{x}{1+x}>\frac\alpha{70},\qquad
 x=\frac{(2/7)^2\alpha^2}{2(1+\alpha^2)}.
$$

Justifico que al menos una de esas cotas de masa vale con probabilidad $1-o(1)$ para cualquier tolerancia fija. Entre tres respuestas consultadas, alguna de las dos prioridades es la fuente de a lo sumo una de ellas, contando solo el primer acierto y dejando aparte los rellenos. Para cada $i\in\{1,2\}$ simulo cuatro posibilidades, que sea fuente en la consulta 1, 2, 3 o en ninguna. Fijo las monedas del adversario, la otra traslación y todas las monedas de relleno. En las consultas no designadas se responde omitiendo la prioridad $i$. Si se llega a la consulta designada en $p$, se da $b_p+h_i$ y se continúa la simulación. Para una respuesta imposible puede completarse la rama de forma arbitraria, con menús legales. Hasta esa consulta todo queda fijado sin usar $h_i$, y después basta $h_i\bmod p$. La simulación correcta reproduce toda la tupla real.

En cada simulación se condiciona solo en ese residuo si se llegó a consultarlo. Se aplica (9) como en §6.1 a $h_i$ sobre su progresión, omitiendo el único primo $p$ si lo hubo. Para $i=1$ se toman todos los demás primos y para $i=2$ los que no acertó la primera prioridad, ya determinados en la simulación. Se obtiene $t_i\ge\alpha r_i$ salvo la tolerancia, con $r_1=s_n$, $r_2=s_n-t_1$, con probabilidad $1-o(1)$ para cada simulación. Se calcula $t_i$ en la tupla simulada con ambas prioridades reales. La unión sobre ocho posibilidades basta. No se condiciona en haber adivinado bien la fuente.

Para la segunda parte se juega primero una pareja de primos con menú completo. Sus dos respuestas acotan los posibles $h_1$ a $\le1+n^{\gamma-2u}$ valores. Se excluyen todos en los menús siguientes y se ofrece el resto. En una segunda pareja la probabilidad de excluir $h_2$ es $O((1+n^{\gamma-2u})(n^{-u}+1/H))=o(1)$ por independencia. En caso de éxito se acota $h_2$ con otras dos respuestas y se excluyen ambos conjuntos de candidatos en el lote final, dejando suficientes opciones por $3u>1>\gamma$. Las cuatro pruebas cuestan masa $o(1)$ y se concluye por (11). Se puede fijar de antemano el orden de las parejas y del lote final.

## 7. Umbral exacto para una prioridad y una ganancia prefijada

Sea ahora $K=1$, $A=P$, y
$$
 A_1(t)=e^{-s}\big[1-e^t(1-t)\big].
$$
Es estrictamente creciente para $t>0$. Por (11) y $w_T=o(1)$ la ganancia con masa aceptada $t$ es $A_1(t)$ salvo error pequeño para ofertas fijas, con el control de colas ya dado. Fijo
$$
 0\le\tau<\alpha s,\qquad d_*=u\exp(\tau/\alpha)<v,\qquad
 d_*<\gamma\le u+d_* .
$$
Con $H=\lfloor n^\gamma\rfloor$, el coste mínimo en primer orden de imponer
$G(s)-w\le A_1(\tau)+o_{\mathbb P}(1)$ como cota superior a esta regla es
$$
 \boxed{(\gamma-d_*)\log_2 n+o(\log n).}
 \tag{16}
$$
La cota inferior vale en información mutua. La superior se realiza con una sola comunicación sobre el conjunto cubierto en un primer lote de tres primos. Siempre se supone $w_*=o(1)$ para la necesidad. Para $\alpha=9/10$ existe $\tau$ que da exactamente $\alpha/70$. En efecto $A_1(t)=e^{-s}\int_0^t x e^x\,dx\ge e^{-s}t^2/2$ y $A_1(\alpha s)>\alpha/70$ usando $s>2/7$. Si $A_1(\alpha s)\le\alpha/70$ la comparación con ese tope mediante una prioridad deja de necesitar este cálculo.

**Necesidad.** Fijo $d>d_*$ tan cercano como se quiera con $d<\min(v,\gamma)$. En $(n^u,n^d]$ el centro de (9) es $\ge\alpha\log(d/u)-o(1)>\tau$ con margen fijo. Para cada tupla fija la probabilidad de aceptar en total menos que $\tau$ más la mitad de ese margen es $O((n^{-u}+n^{d-\gamma})/\log n)$, que es $O(n^{d-\gamma}/\log n)$ por la elección de $\gamma$. Por (11) y monotonía, la misma cota vale para la probabilidad de no superar $A_1(\tau)$ por un margen positivo suficientemente pequeño. Aplicar (12) y hacer bajar $d$ a $d_*$ prueba la necesidad.

**Suficiencia.** En el primer lote se eligen tres primos distintos de $P$ con menús completos. Las tres respuestas corresponden a $h$. El codificador las deduce de $U$ como en §6.2. El producto de los tres primos supera $n$, por lo que recupera $h$ y transmite el índice de un intervalo entero de longitud $\lfloor(1-\alpha)n^{d_*}/2\rfloor$ con posible último intervalo corto. Cuesta $(\gamma-d_*)\log_2 n+O(1)$ bits. En los demás primos $p>n^{d_*}$ se prohíben todas las propuestas compatibles, dejando al menos $m_p$ clases.

Para los restantes $p\le n^{d_*}$ se prefijan menús de tamaño $m_p$ donde **simultáneamente para todo $h$** la masa aceptada sea $\le\tau+o(1)$. Existen por el siguiente sorteo auxiliar. Menús uniformes independientes dan, para cada $h$, indicadores independientes de medias $m_p/p$. La masa media es $\le\alpha\log(d_*/u)+o(1)=\tau+o(1)$, también si el intervalo está vacío. El argumento exponencial de §4.1 con $c_p=1/p$ da probabilidad $\le\exp(-\Omega(n^u/\log^2 n))$ de exceder la media en $1/\log n$. Se hace la unión sobre $H<n$ valores y se fijan los menús. El lote de prueba cuesta $o(1)$ en masa. El resto de los menús depende solo del índice aprendido y no de las monedas de relleno. Se concluye por (11) condicionando en $h$. Para esta superior basta $w_T\ge0$. El adversario bloquea lo que la regla propone. No bloquea con ello otras selecciones del mismo menú.

## 8. Cuántas respuestas anteriores hay que leer

Vuelvo a **todas** las reglas del jugador y al modelo de consultas de §6.3. Denoto por $m$ el máximo de consultas a clases anteriores en toda la partida. Se puede consultar una respuesta una vez cerrado su lote y no se recibe ningún otro dato del pasado. Se cuentan consultas, no bits. El principio que cambia la escala es que un árbol determinista que no lee una respuesta admite cualquier modificación legal de ella en el mismo camino.

Para $0<\alpha\le1$ y $0\le r\le s$ pongo
$$
 \lambda_j=\alpha(1-\alpha)^j,\qquad
 A_\alpha(r)=e^{-s}\left(1-e^r\prod_{j\ge0}(1-r\lambda_j)\right).
 \tag{17}
$$
Para $\alpha=1$ solo cuenta $\lambda_0=1$, lo que recupera $A_1$ de §7. La función es continua y estrictamente creciente en $r$, pues
$$
 \log\left(e^r\prod_{j\ge0}(1-r\lambda_j)\right)
 =-\sum_{k\ge2}\frac{r^k}k\sum_{j\ge0}\lambda_j^k
$$
por series absolutamente y uniformemente convergentes para $r\le s<1$. Para $0<\alpha<1$ se tiene $A_\alpha(r)\le A_1(r)$ y $A_\alpha(s)>\alpha/70$ por el término $k=2$, ya que $\sum\lambda_j^2=\alpha/(2-\alpha)\ge\alpha/2$ y vale el margen de §5.1.

Para una ganancia objetivo $0\le g_0<A_\alpha(s)$ defino
$$
 A_\alpha(r_-)=g_0,\qquad A_1(r_+)=g_0,\qquad
 d_-=v e^{-r_-},\qquad d_+=v e^{-r_+}.
 \tag{18}
$$
Así $u<d_-\le d_+\le v$. Los subíndices ordenan los exponentes, con $r_-\ge r_+$. Se obtienen las siguientes cotas.

* Para que un adversario **determinista** imponga $G(s)-w\le g_0+o(1)$ en todas las historias, bajo $w_*=o(1)$ es necesario $\liminf\log(1+m)/\log n\ge d_-$. Sin hipótesis sobre $w_*$ existe una estrategia con $m=O(n^{d_+}/\log n)$.
* Para $g_0=0$ ambos exponentes son $v$. En particular, el mínimo de consultas deterministas para imponer la pérdida de Poisson tiene exponente **exactamente $0{,}495$** bajo $w_*=o(1)$, entendiendo la igualdad como cota inferior para cualquier sucesión de políticas con error $o(1)$ y una superior alcanzable.
* Para $g_0=\alpha/70$ y $\alpha=9/10$, el verificador certifica
$$
 0{,}407907<d_-<0{,}407908,\qquad
 0{,}415573<d_+<0{,}415574 .
$$
Al hacer $\alpha\uparrow1$ los dos límites coinciden por la serie de (17), la continuidad y la monotonía estricta. No se toma $\alpha=1$ en el juego.
* Con consultas **privadas aleatorias**, si $m\le n^d$ para algún $u<d<d_-$ fijo, bajo $w_*=o(1)$ existe un jugador causal que para ciertas constantes $\eta,\epsilon>0$ con $\eta<1$ consigue
$$
 \mathbb P\{G(s)-w>g_0+\epsilon\}\ \ge\ (1-o(1))\eta^m .
 \tag{19}
$$
En particular con un número acotado de consultas ni siquiera se puede imponer el tope con probabilidad tendente a uno contra todas las reglas. Cuando $m$ crece, la probabilidad de (19) puede tender a cero. Esto permite la garantía de §3 y explica por qué no basta fijar una semilla de las consultas de ese apartado.

### 8.1. La cota suficiente

Si $d_+<v$ se juegan primero los primos hasta $n^{d_+}$ en lotes unitarios con la política de §2, leyendo cada respuesta. Para la cola, de masa $r_++o(1)$, se ofrece un único lote por la misma política. Las clases de la cola no se consultan. Por (4),
$$
 w\ge s-1+e^{-s+r_+}(1-r_+)-o(1)=G(s)-g_0-o(1).
$$
El producto para los unitarios converge a la exponencial porque $\sum p^{-2}=o(1)$. Si $d_+=v$ se usan todos los lotes unitarios y se tienen las dos cotas de (4). El coste se sigue de §1.

### 8.2. Simulación del camino observado

Para la necesidad y (19), en cada menú se usan solo los primeros $m_p$ residuos en orden creciente. Denoto por $Z_p$ las monedas independientes que seleccionan uniformemente de esos residuos. Se consideran primero unas respuestas auxiliares que usan siempre $Z_p$. Se simula el adversario con sus monedas normales, inicialmente independientes de todas las del jugador. Aunque la respuesta se fija al llegar el menú, **su moneda se puede revelar en el momento de la primera consulta** a ese primo. Hasta entonces no afecta al camino. Una consulta repetida no aporta información nueva.

Sean $Q$ los primos consultados alguna vez en esta simulación, $s_Q$ su masa y $z_Q$ la proporción de huecos que dejan sus respuestas. El menú está fijado antes de revelar la moneda del primo consultado, aunque se hayan jugado otros primos con posterioridad. En particular, condicionando en la simulación observada y en las monedas del adversario, las monedas $Z_p$ de los no consultados siguen siendo independientes con su ley original. Esto se ve paso a paso, pues decidir la próxima consulta y cuándo parar solo usa monedas ya leídas. Se tiene
$$
 z_Q=e^{-s_Q}+o_{\mathbb P}(1).
 \tag{20}
$$
Para probarlo ordeno por **primera consulta**. Si $z$ es el valor anterior y $p$ el nuevo primo, la variación respecto de $(1-1/p)z$ tiene media condicional en módulo $\le\sqrt{p V_p(1-U)/m_p}/p$, con $U$ la unión en este orden. En efecto la nueva proporción es $z-E((1-U)X_{p,Z})$, con $Z$ la clase sorteada. La cota sale de promediar $\Delta_{p,Z}(1-U)$ y aplicar Cauchy. La suma de esas cotas es $o(1)$ en cada camino por la agrupación de §2 aplicada a los unitarios consultados y a los indicadores de huecos. La prueba allí era uniforme en orden, subfamilia y respuestas. Para los errores centrados se divide la recurrencia por el producto acumulado de $1-1/p$, incluido el factor actual. Ese producto se conoce antes de la nueva moneda y es $\ge1-s_n>1/2$ eventualmente. Los incrementos centrados divididos son ortogonales, de módulo $O(1/p+1/n)$. Se completa con ceros tras la última consulta, y por $\sum p^{-2}=o(1)$ su suma tiende a cero en probabilidad. El producto es $e^{-s_Q}+o(1)$ uniformemente, lo que prueba (20).

Si $m\le n^d$ con $u<d<d_-$, se tiene $s_Q\le\log(d/u)+o(1)$ uniformemente. Basta contar todos los primos hasta $n^{d+\delta}$ para $\delta>0$ arbitrariamente pequeño y acotar el coste de los demás por $n^{-\delta}$. La masa no consultada es por tanto al menos $\log(v/d)-o(1)>r_-+c$ para cierto $c>0$ y $n$ grande.

### 8.3. Un jugador causal y el coste de las consultas privadas

Antes de jugar, el jugador marca independientemente cada primo con probabilidad $\eta\in(0,1)$, tan pequeña que $(1-\eta)\log(v/d)>r_-$. En los marcados usa la elección auxiliar $Z_p$. En los demás usa $K$ prioridades de §4 con $2v<\gamma<1$ y $Z_p$ como relleno cuando faltan todas. Se mantiene la restricción a los $m_p$ primeros residuos. Las marcas, las traslaciones y las monedas $Z_p$ son independientes. No se necesita saber qué se consultará.

Acoplo la partida con la simulación anterior usando las mismas monedas $Z_p$ y del adversario. Dada la simulación observada, la probabilidad de que todos los primos de $Q$ estén marcados es $\eta^{|Q|}\ge\eta^m$. En ese suceso el camino es el de la simulación por inducción en las consultas. Las marcas en los demás primos siguen independientes. La masa $r$ de los no marcados es
$$
 r=(1-\eta)(s_n-s_Q)+o_{\mathbb P}(1)
$$
por varianza $\le\sum p^{-2}$. Así $r$ supera $r_-$ con margen fijo salvo probabilidad $o(1)$, uniformemente en la simulación observada.

Fijo ahora una simulación buena para (20), ese suceso de marcas y una realización de las demás marcas con dicho margen. Los menús y las elecciones en $Q$ están fijos. Las traslaciones y las monedas de los no consultados siguen frescas. Por (9) en cada prioridad, la masa aceptada es $t_i=r\lambda_{i-1}+o_{\mathbb P}(1)$ para $1\le i\le K$, pues el tamaño de menú usado es exactamente $m_p$. Por (10) se puede partir de los huecos de $Q$. Como en §5.1, tras las prioridades su proporción es $z_Q\prod_{i=1}^K(1-t_i)+o_{\mathbb P}(1)$. Al rellenar solo los primos restantes fuera de $Q$, la cuenta de §4.1 multiplica esa proporción por $e^{-s+s_Q+\sum_i t_i}$ salvo error $o_{\mathbb P}(1)$. Por (20) la ganancia es entonces
$$
 e^{-s}\left[1-\exp\left(\sum_{i=1}^K t_i\right)\prod_{i=1}^K(1-t_i)\right]
 +o_{\mathbb P}(1).
$$
La expresión con $t_i=r\lambda_{i-1}$ converge a (17) uniformemente en $0\le r\le s$ al aumentar $K$, por $\sum_{j\ge K}r\lambda_j\le s(1-\alpha)^K$. Se puede reemplazar $r$ por $\min(r,s)$ con error $o(1)$ porque $r\le s_n$. Se fija primero $K$ con margen sobre $g_0$, después $\epsilon$ menor que ese margen y por último $n$ grande. En (20) basta exigir un error fijo suficientemente pequeño, o escoger una tolerancia que tienda a cero lentamente.

Las simulaciones buenas tienen probabilidad $1-o(1)$ **antes** de condicionar en las marcas requeridas. En cada una se paga al menos $\eta^m$ y la ganancia supera $g_0+\epsilon$ con probabilidad condicional $1-o(1)$ uniforme. Multiplicar y sumar prueba (19). En un árbol determinista basta la existencia de una de estas historias, por pequeña que sea su probabilidad, para refutar una garantía sobre todas las respuestas. Si $\liminf\log(1+m)/\log n<d_-$ se elige $d$ intermedio mayor que $u$ y se aplica esta contradicción en una subsucesión. Así se demuestra la necesidad.

## 9. Extensión independiente al criterio de ternas de B-171

**Cambio de juego.** Se usa exclusivamente en este apartado $\alpha=n^{-1/300}$ y se permite contestar a cada primo con una clase ofrecida o con una omisión irrevocable. No se supone $w_*=o(1)$. Si $A$ son los primos retenidos, se exige $t=s_A\le3\alpha/10$. Escribo
$$
 B(k)=\binom{k}{2}-(k-1)_+=\binom{(k-1)_+}{2},\qquad
 J_A=E B(D_A).
$$
El objetivo del adversario, adaptación de (13) de B-171, es forzar para todas las respuestas legales
$$
 d_0 J_A\le\alpha^3,\quad\text{equivalentemente}\quad
 d_0\sum_{x\in I} B(D_A(x))\le n^{99/100}.
 \tag{21}
$$
Se mantienen el orden de revelación de §1 y el mínimo de $\lfloor\alpha p\rfloor$ clases en cada menú. El jugador puede conocer la política, sin conocer el azar privado del adversario. La posición que se traslada en la prueba es un entero de $I$. Una omisión se refiere al primo entero, no a alguno de los puntos de su fila. La fuente es B-171, §§1–4 y 7, de la revisión local indicada en §11. Aquí se reconstruye el recuento y se acota su error **incluso sobre un conjunto pequeño de traslaciones**.

### 9.1. Transferencia con pocas tuplas de menús

Sea $0\le\lambda<2(v-u)$ fijo y $d=v-\lambda/2$. Si para todo $n$ grande hay un adversario con a lo sumo $n^\lambda$ tuplas posibles que impone (21), entonces
$$
 \boxed{\quad \liminf_n w_*
 \ \ge\ \frac{s^2}2-\frac12\log^2(v/d)-\frac1{d_0} .\quad}
 \tag{22}
$$
El resultado se extiende a $O(n^\lambda)$ tuplas, e incluso a ese límite tras fijar las monedas iniciales del adversario, cuando la garantía contra cada jugador causal tiene probabilidad $1-o(1)$. Si el número de tuplas es $n^{o(1)}$, basta dejar $\lambda\downarrow0$ para recuperar la cota sin el término de la cola.

Para demostrarlo se fija primero cualquier familia estática de menús, recortados a $m_p=\lfloor\alpha p\rfloor$ clases, y un perfil libre sobre una familia $R\subseteq P$ fijada. Se permitirá $R\ne P$ para §9.2. Sean $H=\lfloor n^{(1+2v)/2}\rfloor$, $h$ uniforme en $[0,H)\cap\mathbb Z$ y
$$
 F_p(h)=1_{b_p+h\bmod p\in M_p},\quad
 \theta_p=m_p/p,\quad g_p=F_p-\theta_p,\quad A_h=\{p\in R:F_p(h)=1\}.
$$
Retenemos $b_p+h$ en cada $p\in A_h$. $\mathbb E_h$ promedia los desplazamientos. Se tiene $\theta_p=\alpha(1+o(1))$ uniformemente. Por (3) en $h$ y Parseval, para cualesquiera coeficientes reales,
$$
 \mathbb E_h\left|\sum c_p g_p\right|^2\ll\alpha\sum c_p^2,\qquad
 \sum_p|\mathbb E_h V g_p|^2\ll\alpha\,\mathbb E_h V^2
 \tag{23}
$$
para cualquier prueba real $V$, la segunda por dualidad. Se usó $n^{2v}=o(H)$. Así
$$
 \mathbb P_h\{s_{A_h}>3\alpha/10\}
 \ll n^{-u}/\alpha=o(n^{-\lambda}/\log n)
$$
por aplicar (23) con pesos $1/p$, centrar en $\sum_{p\in R}\theta_p/p\le\alpha s_n$ y usar $s<3/10$. Este último margen se certifica en §11.

**Ternas que se conservan.** En cada posición $x\in I$ con al menos tres aciertos del perfil original en $R$, elijo como primero el primo menor $p$. Por cada pareja de otros aciertos $q<l$ tomo $(p,q,l)$. Hay exactamente $nJ_R$ ternas. Cada terna identifica una única posición por $3u>1$. Pongo $L=\lceil 10\log(2n)\rceil$, $R_0=\{p\in R:p\le n^d\}$ y $D_0=D_{R_0}$. Hago tres descartes.

1. Si $x>n-H$, se descartan sus ternas. En un tramo de $H$ posiciones las parejas cuestan $\le Hs_n^2/2+N^2=o(n)$.
2. Si $q>n^d$, tanto $q$ como $l$ están en la cola. A cada posición y pareja $(q,l)$ corresponde un único primer primo. Se pierden a lo sumo $n\log^2(v/d)/2+o(n)$ por (1).
3. Si $D_R(x)>L D_0(x)$, las ternas que quedaban allí son $\le D_0(x)D_R(x)<D_R(x)^2/L$. Se pierden $o(n)$ por (1).

Sea $\mathcal E$ la familia restante. Para cada $p,q\in R_0$, sean $a_{pq}$ el número de terceras etiquetas en $\mathcal E$ y $a_p=\sum_q a_{pq}$. Con $M=\lceil C n^d/\log n\rceil$ para una constante $C$ suficientemente grande, $|R_0|\le M$. Las restricciones anteriores dan
$$
 |\mathcal E|\ge n(J_R-\log^2(v/d)/2-o(1)),\quad
 \max a_{pq}\ll LM,\quad \max a_p\ll LM^2 .
 \tag{24}
$$
En efecto, para cada pareja distinta $p,q$ se suma $L D_0$ sobre su intersección. Aparte de esas dos etiquetas, cada primo bajo aparece allí a lo sumo una vez, por unicidad de la intersección triple. El coste es $\le L[2(n/(pq)+1)+M]\ll LM$ porque $1-2u<d$. También $\sum a_{pq}=\sum a_p=|\mathcal E|\ll n$.

**Criba condicionada.** Para cualquier conjunto de traslaciones de proporción $\pi\ge n^{-\lambda}/\log n$ sea $Y$ su indicador. Escribo $S=\sum_{p\in R_0}F_p$. Por (23),
$$
 \mathbb E_h Y S^2\ll\pi\alpha^2 M^2+\alpha M\ll\pi\alpha^2 M^2,\qquad
 \mathbb E_h Y S\ll\pi\alpha M,
$$
usando $\pi\alpha M\to\infty$ por $d-\lambda>1/300$. La segunda cota es Cauchy. Afirmo
$$
 \mathbb E_h Y\sum_{(p,q,l)\in\mathcal E} F_p F_q F_l
 = \pi\alpha^3|\mathcal E|+o(\pi n\alpha^3)
 \tag{25}
$$
uniformemente. En cada sumando se sustituyen los factores por sus medias de período en el orden $l,q,p$. Las tres cotas siguientes se dan para los **cuadrados de los errores totales**.

* Al sustituir $F_l$ se suman $\mathbb E_h(Y F_p F_q g_l)$. Por Cauchy sobre las $O(n)$ ternas y (23) en $l$ para cada pareja, el cuadrado es $\ll n\alpha\,\mathbb E_h Y S^2\ll n\pi\alpha^3 M^2$. No hay ternas repetidas.
* Al sustituir $F_q$, cada $\mathbb E_h(Y F_p g_q)$ lleva peso $\sum_{l:(p,q,l)\in\mathcal E}\theta_l\le\alpha a_{pq}$. La suma de los cuadrados de los pesos es $\ll\alpha^2 LM n$ por (24). Cauchy y (23) en $q$ dan un cuadrado de error $\ll\alpha^2 LM n\cdot\alpha\,\mathbb E_h Y S\ll n\pi\alpha^4 LM^2$.
* Para $F_p$ el peso es $\le\alpha^2 a_p$. Por el mismo argumento contra $Y$ el cuadrado del error es $\ll n\pi\alpha^5 LM^2$.

Dividiendo sucesivamente por $(\pi n\alpha^3)^2$ quedan cotas
$$
 O\left(\frac{M^2}{\pi n\alpha^3}\right),\quad
 O\left(\frac{LM^2}{\pi n\alpha^2}\right),\quad
 O\left(\frac{LM^2}{\pi n\alpha}\right).
$$
La primera es $O(1/\log n)$ porque $2d=99/100-\lambda$ y $n\alpha^3=n^{99/100}$. Las demás tienden a cero por el factor adicional $L\alpha$ o $L\alpha^2$. El producto de los tres $\theta$ es uniformemente $\alpha^3(1+o(1))$, lo que concluye (25).

Cada terna que sobrevive tiene su posición trasladada en $I$. En un punto solo se cobran ternas si se retuvo al primer primo original. En ese caso se cuentan parejas de otros aciertos retenidos, a lo sumo $B$ del grado nuevo. Trasladar no identifica posiciones distintas. Luego
$$
 nJ_{A_h}\ge\sum_{(p,q,l)\in\mathcal E} F_p F_q F_l .
$$
Por (24)–(25), para toda $\epsilon>0$ fija el suceso
$$
 J_{A_h}<\alpha^3\left(J_R-\log^2(v/d)/2-\epsilon\right)
 \tag{26}
$$
tiene probabilidad $<n^{-\lambda}/\log n$ eventualmente. De lo contrario se toma su propio indicador como $Y$ y se contradice (25). Es esencial usar la criba también en los otros dos factores cuando se condiciona en un conjunto de desplazamientos.

Para (22) uso $R=P$ y un perfil minimizante. Entonces $J_R=s^2/2-w_*+o(1)$ por (1). En cada primo el jugador intenta retener la clase trasladada si se ofrece en el menú recortado y omite siempre que faltaría la clase o que excedería la masa permitida. Dentro de un lote se fija un orden previo. Ante una tupla fija, si la masa de todos los aciertos está dentro del límite, nunca actúa el recorte de masa. Por unión sobre $O(n^\lambda)$ tuplas las excepciones de (26) y de masa tienen probabilidad $o(1)$ incluso en la tupla que resulta del juego. En particular se responde legalmente en cada camino. Si (22) fallara con margen fijo en una subsucesión, la regla violaría (21) con probabilidad $1-o(1)$ en ella. Esto prueba la implicación.

También basta $\limsup \mathcal I(h\,;\mathcal M)/\log_2 n\le\lambda$ en esta prueba, donde $\mathcal I$ se calcula en la partida real. En efecto, si falla (22) con margen, también falla sustituyendo $\lambda$ por alguna $\lambda'>\lambda$ suficientemente próxima. Para cada tupla fija la probabilidad de **cumplir** (21) con ese jugador es entonces $O(n^{-\lambda'}/\log n)$ en la subsucesión. Por (12), una probabilidad real $1-o(1)$ de cumplimiento exigiría al menos $(\lambda'-o(1))\log_2 n$ bits de información mutua. Es una contradicción.

### 9.2. Consultas de respuestas con posibles omisiones

Supongo que la **única** información del pasado proviene de consultar lo contestado en algún primo de un lote cerrado. La lista de primos consultados, el momento de cada consulta, el número de consultas y los menús siguientes pueden depender de todas las consultas anteriores y del azar privado del adversario. El orden de lotes se fija al principio. La contestación consultada incluye si se omitió el primo.

Para política determinista y un máximo $m\le n^a$ de consultas con $u\le a<v$, imponer (21) para toda respuesta implica
$$
 \boxed{\quad\liminf_n w_*\ \ge\ \frac12\log^2(v/a)-\frac1{d_0} .\quad}
 \tag{27}
$$
Se simula la política contestando **omisión en toda consulta**. Esto fija su camino, los menús y el conjunto $Q$ de etiquetas leídas. No se preasigna ninguna clase u omisión en los primos no leídos del prefijo. Basta que haya una continuación legal con esas observaciones, por ejemplo omitir todo. Una vez conocido el camino, en $R=P\setminus Q$ se decide la respuesta final de cada primo con los menús de ese camino. Al jugarla en el orden original y omitir en $Q$, se reproducen por inducción todas las consultas y ofertas. Es una respuesta válida incluso si una etiqueta se lee con retraso. Se usa aquí que el adversario es determinista y que se pretende una garantía sobre **todas** las historias.

Por la cota de masa de §8.2, $s_R\ge\log(v/a)-o(1)$. Restrinjo a $R$ un perfil óptimo de $P$. Su pérdida es $\le w_*$ y por (1) tiene $J_R\ge s_R^2/2-w_*-o(1)$. Aplico la prueba estática de (26) con $\lambda=0$ y $d=v$ en $R$. Hay un $h$ con masa legal y $J_{A_h}\ge\alpha^3(J_R-\epsilon)$. Esto da (27) haciendo $\epsilon\downarrow0$.

Para un adversario con consultas privadas hay una versión probabilística. Si (27) falla con margen fijo en una subsucesión, existe una respuesta causal aleatoria que viola (21) en ella con probabilidad al menos
$$
 c\exp(-C m\alpha)
 \tag{28}
$$
para constantes positivas que solo dependen del margen y de los parámetros fijos. Por tanto con $m=O(1/\alpha)$ y garantía de probabilidad $1-o(1)$ se recupera (27) con $a=u$. Para probarlo, el jugador elige un único $h$ uniforme como antes y, con probabilidad fija pequeña $\delta>0$ independiente por primo, decide omitir incluso una propuesta ofrecida. En los demás intenta retener y siempre respeta la cota de masa.

Fijadas las monedas del adversario, simulo de nuevo el camino de omisiones. Para su tupla fija, con probabilidad $1-o(1)$ en $h$ la masa de **todos** los aciertos en $P$ respeta el límite y en $R$ las ternas cobradas a la derecha de la desigualdad anterior a (26) superan $(1+c_1)n\alpha^3/d_0$ para algún $c_1>0$. Para esta última afirmación se aplica (25) con $\lambda=0$ directamente al suceso de que esa suma sea pequeña. Los aciertos en $Q$ tienen número esperado $\le m(\alpha+O(n^v/H))\le2m\alpha$. Por Markov, con probabilidad al menos $1/2$ se tienen a la vez los éxitos anteriores y $\le8m\alpha$ aciertos en $Q$, tratando $m=0$ aparte. Omitir todos estos cuesta probabilidad $\ge\delta^{8m\alpha}$ y fuerza el mismo camino. En $R$ las omisiones adicionales son independientes de ese suceso. La fracción esperada de ternas cobradas que se pierden por alguna omisión es $\le3\delta$ por unión sobre sus tres etiquetas. Por Markov, escogiendo $\delta$ suficientemente pequeña, con probabilidad al menos $1/2$ queda estrictamente más que $n\alpha^3/d_0$. No se recorta por masa porque ya la respetaban todos los aciertos. Esto prueba (28) uniformemente en la semilla del adversario, sin que el jugador conozca $Q$.

### 9.3. Un adversario que sí impone (21) con mayor información

Con acceso a $U$ en cada paso basta la política centrada de §2. Al agrupar para la prueba se usa ahora $\delta=n^{-1/50}$ en lugar de $1/\log n$. El error total de las pruebas centradas se acota por
$$
 O\left(\delta+\rho+\sqrt{n^{-u}/\delta}\right)=o(\alpha^3),\qquad
 \rho=n^{-1/100}/\log n+n^{-u}.
$$
Las omisiones no cambian $U$ y reducen los términos de la suma de errores. En lotes unitarios la misma recurrencia de §2 da $w_A=G(t)+o(\alpha^3)$, usando $t=s_A$ real y $\sum p^{-2}=o(\alpha^3)$. Así, por (1),
$$
 J_A\le t^3/6+o(\alpha^3)\le(9/2000+o(1))\alpha^3 .
 \tag{29}
$$
En particular hay margen estricto incluso para $d_0=222$ pues $222\cdot9/2000=999/1000<1$. Se usa el exceso a masa real, nunca un error de Mertens de orden $1/\log n$ a escala $\alpha^3$.

**Reducir la observación.** También se puede lograr (29) deterministamente con $n^{299/1200+o(1)}$ bits de un codificador de las uniones $U$, o con $n^{101/400+o(1)}$ consultas aleatorias privadas a respuestas anteriores con probabilidad $1-o(1)$ para cada jugador causal. Detallo los cambios respecto de §3 porque $m_q/q$ ahora tiende a cero.

Agrupo en orden creciente cerrando lotes en cuanto alcancen masa $\alpha^2/L$. Cada lote tiene masa $\le\alpha^2/L+n^{-u}$, hay $O(L/\alpha^2)$ lotes. La población accesible en §3 es ahora el prefijo anterior entero. Sea $r$ su masa efectivamente retenida, $r\le3\alpha/10$. En la versión determinista, dado solo $U$, se elige un perfil parcial compatible de **máxima masa** $r'$ entre los de masa legal. En la prueba para esa versión se usa ese perfil y $r'$ en lugar de $r$. Como $r'\ge r$ y $x-x^2/2$ es creciente en $[0,1]$, la cota de choque que sigue vale para el prefijo real. En la versión aleatoria se usa el perfil real. En lo que resta, $r$ denota la masa del perfil utilizado.

Se hacen dos listas independientes ponderando por $1/(Rp)$ con $R$ la masa de la población muestreada. En la versión determinista solo se muestrean los primos retenidos, $R=r\le\alpha$. En la privada se muestrea entre **todos** los primos jugados, $R\le1$, y se asigna $X_p=0$ para una omisión. En la definición de $F$ de §3 se sustituye el prefactor $r^2$ por $R^2$. Una población vacía no requiere consulta. Sean $B_0=n^{3v-1}$ y
$$
 k=\left\lceil \sqrt{B_0} L^5 R_*/\alpha\right\rceil,\qquad
 R_*=\alpha\ \text{en la versión determinista},\quad R_*=1\ \text{en la privada}.
$$
Aquí $k$ es la longitud de cada lista y $R_*$ acota $R$. Con probabilidad $1-o(1)$ simultáneamente en todos los lotes y consultas necesarias se obtiene
$$
 E(F/2)\le r^2/2+o(\alpha^2),\qquad
 T_{q,z}g\le(1+o(1))T_{q,z}(F/D)+o(\alpha^2).
 \tag{30}
$$
En la versión determinista se escoge una palabra que satisfaga estas estimaciones para el representante. Solo se transmiten las listas o el símbolo de población vacía. El factor común $R^2$ no influye en la ordenación de las clases, por lo que tampoco hace falta transmitir $R$.

Para el primer control de (30) la media esperada es $E\binom D2\le r^2/2+O(\rho)$, con varianza $O(1/k)$ como en §3. La probabilidad de superar la media en $\alpha^2/L$ es $O(L^2/(k\alpha^4))$, que sigue siendo $o(1)$ sumada sobre los lotes. Para el segundo, en el núcleo de §3.2 con $c(D)=1/D$ se reemplaza $r^2$ por $R^2$. El máximo es $\le B_0 R^2$ y las medias de filas y columnas son $\le2R$, con media global $b=T_{q,z}g$. Se promedian primero las medias por fila a precisión $(b+\alpha^2)/L$. En la segunda aplicación, condicionada en la primera lista, se usa precisión $(b'+\alpha^2)/L$ para la media condicional $b'$. Entre ambas se acotan todas las columnas por $M'=4R+8B_0R^2L/k$ con el mismo argumento de §3.2. Los exponentes en módulo de las dos cotas de concentración de medias son, respectivamente,
$$
 \gg \frac{k\alpha^2}{R L^2},\qquad
 \gg \min\left(\frac{k\alpha^2}{R L^2},
                  \frac{k^2\alpha^2}{B_0R^2 L^3}\right).
$$
En efecto $(b+\alpha^2)^2/(b+(b+\alpha^2)/L)\ge \alpha^2/2$ y lo mismo vale para $b'$. Ambos superan $L$ eventualmente por $R\le R_*$ y $\sqrt{B_0}\,\alpha\to\infty$. Las dos precisiones relativas dan la segunda cota de (30), uniformemente, sumando los posibles fallos de probabilidad $\le2e^{-L}$ sobre $O(n^4)$ pruebas. Los casos con $R=0$ son triviales.

Ofreciendo las $m_q$ puntuaciones más bajas de $T_{q,z}(F/2)$, cada puntuación ofrecida es $\le E(F/2)/(1-\alpha)$ por el argumento de orden de §3. Como $F/D\le F/2$, se deduce $T_{q,z}g\le r^2/2+o(\alpha^2)$, sin el recorte por grados de (7). El choque con la unión es $\ge r-r^2/2-o(\alpha^2)$ por el redondeo de (1). La pérdida aumenta al menos el producto de esa cota por la masa retenida en el lote. Al sumar hasta $t$ se obtiene
$$
 w_A\ge\int_0^t(x-x^2/2)\,dx-o(\alpha^3)
        =t^2/2-t^3/6-o(\alpha^3).
$$
Se pagó a lo sumo $t(\alpha^2/L+n^{-u})$ por la malla, usando que la función integrada es 1-Lipschitz. Esto da (29). El coste de listas es $O(k L/\alpha^2)$ símbolos, cada uno de $O(\log n)$ bits. Los exponentes son $(3v-1)/2+2/300=299/1200$ y $(3v-1)/2+3/300=101/400$. La versión aleatoria mantiene las consultas de cada lote ocultas hasta estar fijado el prefijo.

### 9.4. Márgenes y límites

El control de §11 verifica los siguientes minorantes estrictos para las expresiones a la derecha de (22) y (27). La consecuencia para el corte se justifica en §10.

| Hipótesis de (21) para cada tamaño grande | $d_0$ | Minorante | Implicación condicional para $\limsup\varepsilon_n$ |
|---|---:|---:|---:|
| (22) con $\lambda=0{,}03$ | 24 | $0{,}00021$ | $<1/e$ |
| (22) con $\lambda=0{,}02$ | 49 | $0{,}02173$ | $<0{,}36$ |
| (22) con $\lambda=0{,}005$ | 49 | $0{,}021935$ | $<0{,}3599$ |
| (27) con $a=0{,}3708$ | 24 | $0{,}00006$ | $<1/e$ |
| (27) con $a=0{,}3703$ | 49 | $0{,}02171$ | $<0{,}36$ |

No he construido árboles o políticas que cumplan las hipótesis de esta tabla. La política determinista de §9.3 admite un resumen arbitrario de todas las posiciones cubiertas. La de consultas privadas no da la garantía determinista de (27). Ninguna de ellas produce automáticamente una familia estática de B-171. No uso una hipótesis sobre menús que sean intervalos.

## 10. Implicaciones y primera cuestión pendiente

En el problema original se permite una clase arbitraria por cada primo $n^c<p\le n$. Si para alguna $\alpha$ fija y todo $n$ suficientemente grande se logra imponer la cota superior de ganancia $\alpha/70+o(1)$ contra todas las reglas con $\limsup B/\log_2 n<2a_\alpha$, (14) da $\liminf w_*>0$ por contradicción en una subsucesión. Lo mismo vale si se impone Poisson con $B=O(\log n)$ por (15), o si se impide $9/700$ con tres consultas en $\alpha=9/10$ por §6.3. Bastaría una garantía en probabilidad uniforme en el sentido de valer para cada sucesión de jugadores. Para una garantía determinista el argumento es inmediato escogiendo una realización buena del jugador. También basta una cota sobre la información mutua en las pruebas específicas con los cuantificadores de §§5.1–5.2.

Para ver la consecuencia aritmética, $u>1/e$ porque $e>65/24>100/37$. Si $\liminf w_*\ge w_0>0$, para todo $0<c<u$ fijo y $h$ huecos de la selección completa se tendría
$$
 1-h/n+w_*\le E D_{\rm total}\le-\log c+o(1).
$$
A la izquierda se usa la monotonía del exceso al añadir primos y a la derecha §1 y el error $O(\pi(n)/n)$. Cada $e^{-1-w_0}<c<u$ quedaría excluido para coberturas en todo tamaño suficientemente grande. Por monotonía en el corte, también se excluyen los exponentes mayores y se obtiene $\limsup\varepsilon_n\le e^{-1-w_0}<1/e$, sin exigir que el supremo finito se alcance.

**Límite.** (4) y (5) no llevan las cotas de información que activarían estas implicaciones. En (5) la potencia $0{,}149$ actúa sobre el **número de bits**, mientras que en (14) el exponente $2a$ actúa sobre el **número de tuplas**. Tener $0{,}149<u$ no autoriza a compararlos como dos exponentes del mismo recurso. En (16) hay una sola regla conocida y en (15) cada $K$ fijo exige su propio experimento. Tampoco se pueden congelar las ofertas finales de una historia, conservar todas las garantías sobre las respuestas alternativas y aplicar después una prioridad secreta. El ejemplo de §11 prueba un fallo finito de esa congelación. Quedan abiertas la transferencia al caso libre y ambas preguntas del #688.

**Primer ensayo siguiente.** Aislar el conjunto de clases nuevas con $T_{q,z}g$ grande que quedan fuera de los menús por (7). Intentar cubrir esas clases, salvo primos de masa $o(1)$, con una familia prefijada de menos de $n^{2a_\alpha-\eta}$ patrones de exclusión **para la historia entera**, con $\eta>0$ fijo y dejando $\lfloor\alpha q\rfloor$ opciones por primo. Las decisiones deben poder tomarse causalmente dentro de esa familia. Para que (14) sea aplicable el coste de todos los lotes se mide conjuntamente. Como falsación se deben probar prefijos que sean traslaciones de un mismo perfil y separar si el patrón se fija antes de conocer $h$ o se escoge tras varias respuestas. La estimación actual del número de palabras de §3 no da esa familia.

Para el criterio de B-171 el primer ensayo es distinto. En la política de §9.3 se cobra toda la diferencia entre el grado y el indicador de la unión. Estudiar si unos pocos mensajes, manteniendo el producto de los tamaños de sus alfabetos por debajo de $n^{0{,}02}$, permiten imponer (21) con $d_0=49$. Se puede aumentar la malla hasta una constante pequeña por $\alpha^2$, pero con ese tamaño aún hay demasiados lotes para gastar siquiera un bit en cada uno. Una primera prueba discriminante es congelar el mensaje durante varios lotes y medir el coste simultáneo de toda la masa retenida durante la congelación. Esta sugerencia no es una política demostrada.

## 11. Fuentes, controles y relevo de autor

Encargo B-172, productor «ofertas_prefijo», clave «bf1fc852e7bed8c64cea1e4180e1e68e4c5928c2ab16746b82f9e683216650b2». Base de reserva «ed055cb49ccfca121e7b4e541a08698858a9cf74», copia asignada «7ef117ddfc8ae1ad2253f07284592b9beada61e6» en «r20/ofertas_prefijo», versiones 19/5/29. Solo cambió el registro de reserva entre ambas revisiones. Sin remoto. Al inicio la referencia local «main» coincidía con la copia. Al cotejarla en «284335a04ca0a47b559d651b4c24766a68dce0e7», versiones 23/6/36, se conservaban el encargo y las fuentes de la ficha. Las nuevas decisiones de B-166, B-168, B-171 y B-174 no alteran las hipótesis utilizadas. El §9 se añadió a petición del orquestador al aparecer la integración de B-171. Para ese apartado usé la referencia local exacta «d618f0bfb31dc5bd25f9acdeb508db9bac785503», versiones 21/6/33. Se cotejó que sus tres ficheros seguían iguales en la referencia posterior.

**Crédito y lectura.** El ensayo inicial de apartar clases según el prefijo y la pregunta por el coste de la información proceden del orquestador. Leí las tres entradas de la ficha, los programas de B-166 y de su [dictamen sobre prioridades](../../reviews/prioridades/informe.md), y [B-102](../distancia/informe.md). Delimitan los antecedentes [B-162](../marcas_exactas/ley.md), que no se usa como premisa, y [B-166](../poisson_minimo/informe.md), del que proceden las prioridades, el producto de (17), los umbrales de contraste y el muestreo con dos listas a partir de B-102. La idea de aplicar prioridades a listas fijas sin azar en las ofertas fue comunicada por el orquestador y está desarrollada en B-171. Leí su informe, alcance y programa en la referencia indicada. La extensión de §9 parte de sus ternas con primer primo y su criterio (13). No se emplea su afirmación auxiliar sobre la ley del grado. La lectura del diario, mapa, intentos, otras fichas y relevos fue selectiva. No se usó ningún resultado de B-176.

Huellas SHA-256 de las entradas y del control entregado. Las tres rutas de «ofertas_fijas» pertenecen a la referencia de §9. Las demás son de la copia asignada.

~~~text
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b  research/packets/poisson_minimo/verificar.py
8e4aabadb90f8edcb53cbeeb9f70c602caf4f8bf73603f99918ea4e864f133ec  research/reviews/prioridades/informe.md
b47e6eba98a1ba761174301ba2ab2b902366e4f829913c417b7350e30d380e99  research/reviews/prioridades/control.py
93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6  research/packets/marcas_exactas/ley.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0  research/packets/ofertas_fijas/alcance.md
9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203  research/packets/ofertas_fijas/verificar.py
eacc11121c99ba58416cae2b46c5474af94a7a7e8da0b7a6395a19e9b7489053  research/packets/ofertas_prefijo/verificar.py
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes controles. Para cada uno repetí con la opción «-O» después de «-B», con el mismo resultado. El de B-171 se leyó de la referencia indicada sin cambiar los ficheros de la copia.

~~~sh
python3 -B research/packets/poisson_minimo/verificar.py
python3 -B research/packets/poisson_minimo/verificar.py --self-test
python3 -B research/reviews/prioridades/control.py
python3 -B research/reviews/prioridades/control.py --self-test
git show d618f0bfb31dc5bd25f9acdeb508db9bac785503:research/packets/ofertas_fijas/verificar.py | python3 -B -
git show d618f0bfb31dc5bd25f9acdeb508db9bac785503:research/packets/ofertas_fijas/verificar.py | python3 -B - --self-test
python3 -B research/packets/ofertas_prefijo/verificar.py
python3 -B research/packets/ofertas_prefijo/verificar.py --self-test
~~~

Códigos 0 y 10 en cada par. Las salidas se imprimieron en la salida estándar.

~~~text
CONTROL_OK grados=205 menús=17325 grupos=54 rellenos=64 traslaciones=216 colisiones=120 palabras=243 redondeos=1239 mitades=243
VIOLATION: igualdad cúbica en grado 4 7/16 3/8
CONTROL_OK menús=30030 grupos=60 gram=16290 traslaciones=512 colisiones=351 retenciones=3069 colas=45 pendientes=150
VIOLATION: intercambio de mínimo y conservación 48809/1851850 110543/3703700
CONTROL_OK máscaras=16383 ternas=95 interiores=50 traslaciones=4520 discrepancias=1008 renovaciones=1142
VIOLATION: independencia de tres éxitos 0
CONTROL_OK historias=2160 palabras=243 criba=256 sondas=100489 fallos_previstos=12793 prioridades=243 simulaciones=3362 marcas=192 ternas=36 cota_1e18=25852823089327943
VIOLATION: menú común para los 77 prefijos 0 6
~~~

El SHA-256 de la última salida positiva con su salto de línea es «bc49aade3eb205a1da24dafb825edd3dd667a51e14f3d04d9beb8ca34b6abc4e». El [programa](verificar.py) usa aritmética entera y racional. Los márgenes de (8), (13), §6.3, (18), §9.4 y $222$ se certifican con operaciones exactas y restos explícitos. Para (18) se retienen catorce factores del producto con resto entre $1-r(1-\alpha)^{14}$ y uno como factor multiplicativo, y se usa $e^{\log(v/d)}=v/d$. Para los cortes de §9.4 se usa la suma positiva hasta grado doce de $\exp(1+w_0)$.

**Controles de comportamiento.** En $n=185$ se prueban los órdenes y particiones por lotes de $7,11,13$ para los menús centrados. Tras las 77 respuestas posibles en $7,11$, para cada prefijo se ordenan los trece choques de las clases siguientes. La intersección de las clases que al menos igualan el sexto mejor choque de su prefijo es vacía. El fallo provocado exige seis comunes. El control de palabras enumera dos listas de dos etiquetas con repeticiones, compara la elección con el estimador sin dividir por el grado y reconstruye ambas medias ponderadas de (6). También se ensayan la criba en progresiones, el segundo centrado de (10a), una aceptación excepcional, las sondas en $n=2401$ y la predicción de una consulta en un árbol adaptativo. Los 12 793 fallos previstos son casos en que una segunda traslación chocaría con un intervalo ya excluido. El programa comprueba su cota por unión. Se prueba el acoplamiento de marcas en órdenes de consulta con retraso. En $n=1409$ y siete primos se cuentan las ternas tras los tres descartes, se verifica el cobro por posición y se reconstruyen las tres sustituciones de (25) con sus cotas de cuadrados para varios indicadores de traslaciones. Estos ensayos finitos no demuestran las afirmaciones asintóticas.

Pasaron «git diff --check» y «python3 -B tools/check_public.py» con «1661 archivos, 322 módulos, 157 lemas y objetivos, 30 investigaciones y 4 reservas. Control local OK.» Se comprobaron también ambos ficheros nuevos contra el fichero vacío. Se entregan únicamente este informe y el programa. Sin ejecución de Lean ni verificación global. Quedan pendientes el dictamen matemático independiente, la integración y la decisión sobre el estado.
