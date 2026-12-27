# B-180 · Contar solo el primer acierto con marcas parciales

Orquestador, 26 de diciembre de 2026. Revisión de trabajo `22e2f646081efa8c16f734e6d6a275c2c2cbf0a4`, estado 24/6/40. Argumento de autor sometido a revisión independiente.

## 1. Resultado

En $I=[1,n]\cap\mathbb Z$ escribimos $E$ para media uniforme y $X_{p,z}$ para una clase módulo $p$. Un perfil elige una clase por primo usado. Escribimos $s_A=\sum_{p\in A}1/p$, $D_A=\sum_{p\in A}1_{X_p}$ y $Y_0=\{D_H=0\}$. En esta sección $H$ consta de primos hasta la raíz, $B,C$ de primos de $(\sqrt n,n]$, y los tres conjuntos son disjuntos. El número de huecos es $h=|Y_0\cap\{D_B=D_C=0\}|$.

Se revelan en cualquier orden fijo conjuntos de residuos $\mathcal M_p$ para los primos altos. Para toda banda interior fija $n^a<p\le n^b$ con $1/2<a<b<1$ suponemos, casi seguramente para todo $p,z$ de la banda,
$$
 \mathbb P(z\in\mathcal M_p\mid\text{ofertas anteriores})\le\beta_n n/p^2,\qquad
 0<\beta_n=\beta_n(a,b)\longrightarrow0                                  \tag{1}
$$
con cota determinista. Se eligen después de ver todo los conjuntos $H,B,C$ y sus clases, libres en $H,B$ y ofrecidas en $C$. Se permiten omisiones y menús vacíos. Entonces, **sin ninguna hipótesis adicional sobre el grado de las clases libres**,
$$
 \boxed{\quad h/n\ge e^{-s_C}E1_{Y_0}-\frac{s_B}{1+s_C}-o_{\mathbb P}(1) .\quad}     \tag{2}
$$
Los errores se entienden uniformes. Para toda tolerancia fija positiva, la probabilidad de que exista un perfil que la exceda tiende a cero. No hay tasa uniforme sobre las sucesiones $\beta_n$.

Para el corte $c=9/25$ y todos los primos permitidos, esto exige con probabilidad tendente a uno
$$
 h\le n/50000\quad\Longrightarrow\quad s_C<0.021829366.                    \tag{3}
$$
En particular se puede tomar $C$ como todos los primos altos cuya clase elegida está en la oferta y $B$ como todos los otros altos. La cifra anterior sin condición de momento en el régimen (1) era $0.062107466$ en [B-163 §6](../poisson_altos/informe.md). El factor $1/(1+s_C)$ ya aparece con hipótesis distintas en [B-79](../menus/informe.md). La aportación es obtenerlo para (1) con posibles ofertas polinómicamente grandes y con la ventaja de medir $Y_0$.

**Otra conclusión en una banda fija.** Para el cálculo local tomamos $H$ hasta $n^a$ y las clases de $B,C$ en $(n^a,n^b]$. Allí (2) sigue siendo válida con (1) solo en esa banda. Si para algún $\xi>0$ fijo se tiene además
$$
 \mathbb P(z\in\mathcal M_p\mid\text{ofertas anteriores})
      \le n^{1-b-\xi}/p,                                                   \tag{4}
$$
entonces, también sin condición de momento,
$$
 h/n\ge e^{-s_C}\big(E1_{Y_0}-s_B\big)-o_{\mathbb P}(1).                     \tag{5}
$$
Se admiten por ejemplo menús independientes uniformes de $\lfloor n^{1-b-\xi}\rfloor$ clases con $0<\xi<1-b$. Esta segunda cota es más fuerte. La deducción por (4) no cubre toda la escala de (1). En la franja completa, con la hipótesis (4) en **cada** banda interior para algún $\xi=\xi(a,b)>0$, se obtiene (5) por recorte de extremos.

En ninguna de las dos afirmaciones se prohíbe directamente una cobertura libre. Si siempre están disponibles todas las clases, falla (1). El problema de Erdős permanece abierto.

## 2. Cómo representar el cero con pocas marcas

El ensayo inicial era tapar las posiciones ya acertadas mediante una muestra de los aciertos anteriores. Con tasa $\theta$ el coste de todas las repeticiones puede ascender a $1/\theta$ en lugar de uno, como muestra [B-170 §6](../omisiones2/informe.md). Busco una función, con signo, del número de marcas que se parezca a la indicadora de **ningún** acierto en el promedio sobre las muestras. Es importante controlar la suma de los errores para todos los grados y limitar el tamaño de los coeficientes cuando la tasa de muestreo se acerca a cero.

### 2.1. Inversión binomial aproximada

Dados $0<\eta<1/10$ y $0<\theta\le1/8$, existen números reales $w_j$ para $j\ge0$ con $|w_j|\le M=\exp(O_\eta(1)/\theta)$, $M\ge1$, tales que, para $K\sim\operatorname{Bin}(d,\theta)$,
$$
 q_d=\mathbb E w_K,\qquad q_0=1,\qquad \sum_{d\ge1}|q_d|^2\le\eta.              \tag{6}
$$

Para probarlo sea $A>1$ una constante suficientemente grande en función de $\eta$. Usamos la función entera $h_A(y)=\int_0^1 e^{-Aty}\,dt$, que vale uno en cero. Sea $f(z)=1-h_A(1/(1-z))$, $f_0=f(0)>1-1/A$. Para $|z|<1$ vale $\Re(1/(1-z))>1/2$, de donde
$$
 |1-f(z)|\le 4/A,\qquad f_0>0 .
$$
En efecto $h_A(y)=(1-e^{-Ay})/(Ay)$ para $y\ne0$. Si $q_d$ son los coeficientes de Taylor de $f(z)/f_0$, por Parseval en círculos de radio creciente a uno la suma de los cuadrados para $d\ge1$ es a lo sumo $16/(A^2 f_0^2)$. Fijamos $A$ de modo que esto sea a lo sumo $\eta$.

Definimos $W(w)=\sum_{j\ge0}w_j w^j$ mediante
$$
 y=\frac{1/(1-w)-(1-\theta)}{\theta},\qquad
 W(w)=\left(\theta+\frac{1-\theta}{y}\right)\frac{1-h_A(y)}{f_0}.              \tag{7}
$$
En $y=0$ se quita la singularidad usando $h_A(0)=1$. Para $|w|<1$ tenemos $\Re y>1-1/(2\theta)$. En este semiplano $|h_A(y)|\le e^{A/(2\theta)}$ y $|(1-h_A(y))/y|\le A e^{A/(2\theta)}$ integrando la exponencial sobre el segmento de cero a $y$. Por Cauchy todos los coeficientes reales de $W$ están acotados por $M$ como se pedía. La sustitución $w=\theta z/(1-(1-\theta)z)$ convierte $y$ en $1/(1-z)$ y da
$$
 \frac{W(\theta z/(1-(1-\theta)z))}{1-(1-\theta)z}=\frac{f(z)}{f_0}.
$$
Al leer coeficientes en cero resulta $q_d=\sum_{j\le d}\binom dj\theta^j(1-\theta)^{d-j} w_j$. Esto prueba (6).

### 2.2. Una media positiva con varianza controlada

Sean $K_1,K_2,K_3$ independientes de leyes binomiales de $d$ ensayos con probabilidades $2\theta,2\theta,\theta$ respectivamente. Pongamos
$$
 r=\frac{1-2\theta}{2(1-\theta)},\quad m=\frac{1-2\theta}{1-\theta},\quad
 Z=r^{K_1+K_2}w_{K_1}w_{K_2}+\eta\theta 1_{K_3=0}.
$$
Multiplicar cada término binomial de parámetro $2\theta$ por $r^j$ produce $m^d$ veces el de parámetro $\theta$. Por independencia se obtiene
$$
 k_d=\mathbb E Z=m^{2d}q_d^2+\eta\theta(1-\theta)^d,\quad
 k_0\ge1,\quad k_d>0,\quad\sum_{d\ge0} k_d\le1+2\eta .                         \tag{8}
$$
La doble muestra da un cuadrado. Una sola muestra permitiría medias negativas en los puntos de gran grado de $B$. El tercer término permite controlar la varianza mediante la media **de cada punto**. Como $0<r<1$, $\mathbb E r^{2K_i}\le\mathbb E r^{K_i}=m^d$ para $i=1,2$ y $m\le1-\theta$, tenemos
$$
 |Z|\le 2M^2,\qquad
 \mathbb E Z^2\le4 M^4(1-\theta)^d\le \frac{4M^4}{\eta\theta} k_d .             \tag{9}
$$
El estimador realizado puede tener signo. Solo su media está acotada inferiormente por la indicadora del grado cero.

## 3. Listas que se pueden describir sin conocer el perfil completo

### 3.1. Presupuesto de palabras

En la banda fija dejamos un pequeño hueco en el extremo inferior y trabajamos con $C\subseteq(n^u,n^b]$ para $a<u<b$. No se restringe más $B\subseteq(n^a,n^b]$ salvo $B\cap C=\varnothing$. Ordenamos $C$ por primos crecientes para asignar el primer acierto. No es necesario que el sorteo de ofertas siga este orden. Usamos bloques $P_i<p\le 2P_i$ truncando el último, $P_i=2^{i-1}n^u$. Escribo $C_i$ para la parte de $C$ en el bloque y $L=\log(2n)$. Hay $O(L)$ bloques.

Una lista para cada primo del bloque se determinará por una palabra. El alfabeto, los rangos de índices y las posibles listas están definidos antes de que se sorteen las ofertas. No se pretende que la palabra elegida sea causal. Usaré (4) de [B-170](../omisiones2/informe.md) con un parámetro ligeramente más flexible. Sean $\beta_i$ cotas en (1) válidas en el bloque, $\ell_i>0$ y $r_0>0$. Para listas fijas $\mathcal L_p$ y $W_i=\sum_{p\ \mathrm{del\ bloque}} n|\mathcal L_p|/p^3$,
$$
 \mathbb P\left\{\sum_{p\ \mathrm{del\ bloque}}\frac{1_{\mathcal M_p\cap\mathcal L_p\ne\varnothing}}p
  >\frac{\beta_i e^{\ell_i}}{\ell_i}W_i+\frac{r_0}{L}\right\}
 \le \exp(-\ell_i P_i r_0/L).                                              \tag{10}
$$
En efecto la esperanza condicionada de la exponencial de $\ell_i P_i/p$ por el indicador se acota por $\exp((P_i/p)e^{\ell_i}\beta_i n|\mathcal L_p|/p^2)$, por convexidad, unión y $1+x\le e^x$. Multiplicar por condicionamiento sucesivo y aplicar Markov da (10).

Para (2) fijamos $\beta_i=\beta_n$, $\ell_i=\min(L,\log(1/\beta_n))/2$. Para (5) reducimos $\xi$ si hace falta de modo que $0<\xi<1-b$, y fijamos $\beta_i=2P_i n^{-b-\xi}$, $\ell_i=\xi L/4$. En ambos casos $\min_i\ell_i\to\infty$ y $\ell_i\le L$. Con una constante $0<\rho<1/8$ suficientemente pequeña en función de $a,r_0$ elegimos
$$
 \theta_i=\rho\ell_i/L,\qquad
 \omega_i=P_i n^{-b-\delta},
 \qquad 0<\delta<1-b ,
$$
requiriendo además $\delta<\xi/2$ en el segundo régimen. Para $n$ grande, $0<\omega_i<1$ y $1/\theta_i=o(L)$ uniformemente. Así en (6)–(9) con $\theta=\theta_i$ se tiene $M=n^{o(1)}$ para cada $\eta$ fijo.

La palabra de un bloque puede contener lo siguiente.

* Las filas de $H$ completas, con sus clases. Con esto se conoce $Y_0$.
* Una muestra de las filas de $B$ con sus clases, de tamaño $\le\lceil10\omega_i n^b\rceil$.
* Tres muestras de las filas de $C$ hasta el final del bloque con sus clases. Cada una tiene tamaño $\le\lceil K_a\theta_i P_i/L\rceil$, con $K_a$ fijo suficientemente grande en función de la cota de Chebyshev.
* Un entero que codifica un número de $[0,2]$ redondeado hacia abajo a múltiplos de $\eta$. Tomamos $\eta$ recíproco de un entero.

La verdadera elección de las muestras se justificará en §3.2. Para contar palabras se puede usar un par de enteros $\le n$ por fila y codificar las longitudes. Por tanto el logaritmo de su número es
$$
 O_a\big((n^a+P_i n^{-\delta}+1)L+\theta_i P_i\big)+O_\eta(1)
 \ \le\ \tfrac12\ell_i P_i r_0/L                                          \tag{11}
$$
para $n$ grande y $\rho$ suficientemente pequeño. El margen $u>a$ sirve solo para codificar $H$. La unión de (10) sobre todas las palabras y todos los bloques cuesta $o(1)$ en probabilidad. Esta unión no usa que las diferentes palabras ni las listas correspondan al mismo perfil.

### 3.2. Qué consulta calcula una palabra

Fijemos los perfiles verdaderos de $H,B,C$. Para $p$ en un bloque, sean $d_p(x)$ el número de aciertos de $C$ **solo de primos menores que $p$**, y $F_{-p}(x)$ el grado de $B$ sin la fila de $p$ si la tuviera. Definimos
$$
 G_i(d)=\frac{1-(1-\omega_i)^d}{\omega_i},\quad
 T_{p,z}f=\frac pn\sum_{x\in X_{p,z}}f(x),\qquad
 y_{p,z}=T_{p,z}\big(1_{Y_0}G_i(F_{-p})k_{d_p}\big).                        \tag{12}
$$
En $k_{d_p}$ se usa la función de (8) para $\theta_i$. Para $d$ natural, $1_{d>0}\le G_i(d)\le\min(d,\omega_i^{-1})$. Al aumentar $i$ disminuye $G_i(d)$ en sentido amplio, por la suma geométrica. Este es el peso de muestreo de B-79. La novedad aquí es aplicarlo con la aproximación binomial al primer acierto.

Cada palabra permite calcular $\widehat y_{p,z}$ así. En cada posición de la clase que pertenezca a $Y_0$, se multiplica el indicador de algún acierto de la muestra de $B$ sin el propio $p$, dividido por $\omega_i$, por el estimador $Z$ de §2.2. Para $Z$ se cuentan en cada muestra de $C$ solo los primos menores que $p$ que aciertan allí. Se suma el producto y se multiplica por $p/n$. No hace falta la otra información sobre $H,B,C$.

**Existencia de una palabra buena.** Muestrear para este bloque cada fila de $B$ con probabilidad $\omega_i$ y las de $C$ hasta el final del bloque con probabilidades $2\theta_i,2\theta_i,\theta_i$ en las tres muestras. Todas las monedas son independientes. Se trata de un argumento auxiliar, sin condicionar el sorteo original de ofertas. Por Markov y la cota de Chebyshev $\pi(2P_i)\ll_a P_i/L$, la probabilidad de respetar todos los tamaños de §3.1 es mayor que $1/2$ con $K_a$ suficientemente grande.

La esperanza de la consulta es $y_{p,z}$. Para cada consulta fija los productos de las distintas posiciones son **independientes**. En efecto, cada moneda que interviene corresponde a un primo $q\ne p$ y su clase elegida, y $pq>n$ impide que esa misma clase toque dos posiciones distintas de $X_{p,z}$. En esta afirmación importa suprimir la fila propia y usar en $C$ solo primos anteriores. No se supone independencia entre consultas.

Sea $U_x$ el producto de las dos variables en la posición $x$, incluyendo la restricción a $Y_0$ y antes de normalizar. Por (8)–(9) y la independencia entre las muestras,
$$
 |U_x|\le 2M^2/\omega_i,\qquad
 \mathbb E U_x^2\le\frac{4M^4}{\eta\theta_i\omega_i}\mathbb E U_x.
$$
En particular la varianza de $\widehat y_{p,z}$ es a lo sumo $n^{o(1)}p y_{p,z}/(n\omega_i)$. Cada sumando centrado tiene módulo a lo sumo $n^{o(1)}p/(n\omega_i)$. Por Bernstein para las dos colas, con $0<\eta<1/10$ fijo,
$$
 \mathbb P\{|\widehat y_{p,z}-y_{p,z}|>\eta(1+y_{p,z})\}
 \le 2\exp(-n^{1-b-\delta-o(1)}).
$$
Aquí se usó $p/(n\omega_i)\le2 n^{b+\delta-1}$ y $(1+y)^2/(1+2y)\ge1$ para $y\ge0$. Es válido aun si $y$ crece con $n$. Una unión sobre menos de $n^2$ consultas demuestra que existen las muestras de la longitud permitida con
$$
 |\widehat y_{p,z}-y_{p,z}|\le\eta(1+y_{p,z})                               \tag{13}
$$
simultáneamente en ese bloque. Repetir para cada bloque. Se ha probado la existencia para cualquier perfil, sin pagar una unión probabilística sobre los perfiles.

### 3.3. Usar la criba solo en funciones que quedan por debajo de la consulta

Denotemos por $Y_i$ las posiciones de $Y_0$ no alcanzadas por $C$ antes del bloque $i$, y por $Y_*$ las que quedan al final. Para (2) usamos **una sola función en todos los bloques**, $g_i=1_{Y_*}1_{D_B>0}$. Para (5) usamos $g_i=1_{Y_{i+1}}G_i(D_B)$. En los dos casos $Eg_i\le ED_B\le2$ eventualmente, por redondeo y Mertens. Para cualquier consulta del bloque, salvo la propia clase si $p\in B$, se cumple
$$
 T_{p,z}g_i\le y_{p,z}.                                                     \tag{14}
$$
Esto se debe a $k_0\ge1$ en los supervivientes, $k_d\ge0$ en todos los demás y $F_{-p}=D_B$ sobre la clase consultada salvo la excepción. Las funciones $g_i$ pueden depender de todo el perfil, incluso de futuras decisiones.

En las palabras de §3.1 codificamos $m_i\le Eg_i<m_i+\eta$ por el redondeo indicado. Para cada $p$ del bloque se pone en la lista exactamente a los $z$ tales que $\widehat y_{p,z}<m_i-5\eta$. Esta receta solo usa la palabra. Con las palabras buenas, todo elemento de la lista satisface $y_{p,z}<m_i-\eta$. En efecto, de lo contrario (13) daría $\widehat y_{p,z}\ge(1-\eta)(m_i-\eta)-\eta\ge m_i-4\eta$. Y cuando $z$ queda fuera se tiene $y_{p,z}\ge Eg_i-10\eta$, por la otra dirección de (13) y $m_i\le2$.

La criba (4) de [B-163](../poisson_altos/informe.md) afirma para toda función real $g$ que
$$
 \sum_{n^a<p\le n^b}\frac n{p^3}\sum_{z\bmod p}|T_{p,z}g-Eg|^2
       \le c_a E g^2.                                                       \tag{15}
$$
Gracias a (14), todas las entradas salvo las excepciones propias tienen discrepancia de módulo al menos $\eta$. En el primer régimen se aplica (15) una vez y resulta
$$
 \sum_i W_i\le c_a/\eta^2 + n\sum_{p>n^a}p^{-3}\ll_{a,\eta}1 .
$$
En el segundo se aplica por bloque, con $Eg_i^2\le\omega_i^{-1}Eg_i$, y resulta $W_i\ll_{a,\eta}1/\omega_i$. Las excepciones propias sumadas sobre todos los bloques son $O(n^{1-2a})$. Por ello en el primer régimen $\sum_i W_i\beta_i e^{\ell_i}/\ell_i=o(1)$, pues $\beta_i e^{\ell_i}\le\sqrt{\beta_n}$. En el segundo se obtiene lo mismo porque
$$
 \beta_i e^{\ell_i}/\omega_i\ll n^{\delta-3\xi/4}
$$
y hay $O(L)$ bloques.

En el suceso simultáneo de (10)–(11), toda elección de $H,B,C$ tiene por tanto
$$
 \sum_i s_{C_i} Eg_i
   \le \sum_{p\in C} \frac{y_{p,z_p}}p+O_a(\eta+r_0)+o(1),                  \tag{16}
$$
donde $z_p$ es la clase elegida. En efecto la masa de los primos de $C$ con $z_p$ en la lista de la palabra buena es $O(r_0)+o(1)$, $Eg_i\le2$, $s_C\le2$ y las demás clases cumplen la cota inferior de §3.3. El error se puede distribuir en errores no negativos por bloque, con suma acotada como en (16).

## 4. Contar una sola vez cada posición

Para $p\in C$ se tiene $F_{-p}=D_B$. En un punto de $Y_0$ con $D_C(x)=d$, al recorrer los $d$ primos elegidos de $C$ que aciertan allí, los índices $d_p(x)$ son exactamente $0,\ldots,d-1$. Como $\theta_i$ se ha tomado **idéntico para todos los bloques** en cada uno de los dos regímenes, la sucesión $k_j$ es la misma. Por (8) se puede cargar al primer acierto $G_i(D_B)$ si ocurre en el bloque $i$. La suma de los demás cargos y del sobrante del primero es $\le2\eta D_B$ en cada punto. Si no hay acierto, no hay cargo. Esto da para cada bloque
$$
 s_{C_i} Eg_i \le E(1_{Y_i\setminus Y_{i+1}}G_i(D_B))+e_i,\qquad
 e_i\ge0,\quad\sum_i e_i\le O_a(\eta+r_0)+o(1).                              \tag{17}
$$
Se usó (16) por bloque y $ED_B\le2$. Los errores $e_i$ pueden depender de la elección.

Para (2) ponemos $v=E1_{Y_*}1_{D_B>0}$. Como $G_i(D_B)\le D_B$ y $1_{D_B>0}\le D_B$,
$$
 (1+s_C)v\le E(1_{Y_0}D_B)+O_a(\eta+r_0)+o(1)
           \le s_B+O_a(\eta+r_0)+o(1).                                    \tag{18}
$$
Basta sumar (17) y añadir el coste de los supervivientes finales. En particular se podría usar $E(1_{Y_0}D_B)$ si se conoce mejor que $s_B$.

Para (5) tomamos $v_i=E1_{Y_i}G_i(D_B)$ y para el índice tras el último bloque reutilizamos el último $G_i$. Como $G_{i+1}\le G_i$, (17) implica
$$
 (1+s_{C_i})v_{i+1}\le (1+s_{C_i})E1_{Y_{i+1}}G_i(D_B)\le v_i+e_i.
$$
Al inicio $v_1\le ED_B\le s_B+o(1)$ y al final el valor es al menos $v$. Por la cota de Chebyshev $\max_i s_{C_i}\ll_a 1/L$. El producto de los $(1+s_{C_i})^{-1}$ es $e^{-s_C}+o(1)$ y los factores son a lo sumo uno. Así resulta
$$
 v\le e^{-s_C}s_B+O_a(\eta+r_0)+o(1).                                        \tag{19}
$$

La ley conjunta de [B-163 (3)](../poisson_altos/informe.md) bajo (1) da $E1_{Y_*}=e^{-s_C}E1_{Y_0}+o_{\mathbb P}(1)$. En el segundo régimen (4) implica (1) con $\beta_n=n^{-\xi}$. Restando $v$ obtenemos las estimaciones buscadas para la banda recortada. Para permitir de nuevo $C$ hasta $n^a$, se quitan de $C$ las filas hasta $n^u$ antes de la prueba. Su restitución cuesta a lo sumo $\log(u/a)+o(1)$ en los huecos por Mertens y redondeo, y la variación de los términos derechos es $O(\log(u/a))+o(1)$. Se eligen $u-a,\eta,r_0$ suficientemente pequeños para cada tolerancia y después $n$ grande, sin exigir uniformidad en esos parámetros.

En toda la banda alta, se aplica primero el resultado en $(n^{1/2+\epsilon},n^{1-\epsilon}]$ para $\epsilon$ pequeño fijo. La cota condicional se conserva al restringir la historia por la esperanza iterada. Restituir las filas de $B,C$ de los extremos y sus masas cuesta $O(\epsilon)+o(1)$ pues $\pi(n)=o(n)$. Hacer tender $\epsilon$ a cero al final prueba (2) y la variante de (5) indicada al principio. Esto también permite hacer los recortes si el perfil se decidió en función de datos adicionales, pues el suceso favorable para la banda fija es simultáneo.

## 5. Umbrales, comparación y límites

En $c=9/25$, usando todos los primos disponibles, $E1_{Y_0}\ge 1-\log(25/18)-o(1)$ y $s_B+s_C=\log 2+o(1)$. De (2),
$$
 h/n\ge f(s_C)-o_{\mathbb P}(1),\qquad
 f(t)=(1-\log(25/18))e^{-t} - \frac{\log2-t}{1+t}.
$$
En $[0,\log 2]$ la derivada es positiva. En efecto $(1+t)^2 e^{-t}$ es creciente hasta $1$ y vale a lo sumo $(1+\log 2)^2/2$ en ese intervalo. Así $(1-\log(25/18))(1+t)^2e^{-t}<1+\log 2$. Los pequeños excesos de $s_C$ sobre $\log 2$ se absorben por continuidad. El [control racional](verificar.py) da
$$
 f(0.021829365)<1/50000<f(0.021829366).
$$
El segundo margen es fijo y positivo, de donde (3). Si se dispone de (5) hasta los extremos en el sentido de §1 se obtiene la constante $0.021671686$ por el cálculo de B-163. No se han sumado estas dos garantías.

**Comparación con otras entradas.** En (2) se pueden usar por ejemplo menús uniformes independientes de tamaño $\lfloor n/(p\log\log n)\rfloor$ en toda banda fija interior. La prueba no incluye una condición de momento ni de borrado por encima de (1). B-170 obtiene el factor exponencial en ese mismo régimen **con** la condición sobre el grado libre. Aquí (5) lo obtiene para un límite menor de probabilidad en bandas fijas. Para $H$ vacío y $B$ libre una vez fijado $C$, la cota (5) es ajustada. Se toma para $B$ un centro común uniforme como en B-79 §7. Fuera del centro no hay colisiones entre sus clases, y la media de la cobertura adicional es $s_B E1_{Y_*}+o(1)$. En particular ese ejemplo no excluye que se pueda llegar al factor exponencial en general.

**Controles de fallo.** El conjunto de datos para cada consulta se fija por la palabra completa. Si se permite que el algoritmo conozca directamente quién es el primer acierto sin comunicar esa información, la cuenta (11) deja de estar justificada. Con una sola de las dos primeras muestras de (8) no se puede descartar que una media negativa arruine (14). Poner en el índice $d_p$ el propio primo $p$ elimina el término $k_0$ justamente en la primera incidencia. Olvidar la fila propia de $B$ en §3.2 también rompe la independencia de los productos. Si $p$ o $q$ bajan de la raíz, el argumento necesita una nueva justificación de concentración. No se deduce una ley de Poisson del grado de $B$ libre.

**Primer obstáculo siguiente.** En (18) el coste de cada primer acierto puede ser tan grande como $D_B$ en ese punto. Para usar (19) con la misma función común habría que controlar el término de (15) al aplicar $G_i$ a grados grandes sin la ganancia de (4). También sigue abierto limitar incondicionalmente las elecciones de las clases, sin imponer ninguna lista.

## 6. Fuentes y reproducción

Las huellas cotejadas son las siguientes. Se usa de [B-170](../omisiones2/informe.md) la cota de listas, deducida de nuevo en (10). De [B-163 y B-167](../poisson_altos/alcance.md) se usan la criba global y la ley conjunta. Se verificaron las hipótesis de (3) y (4) de ese trabajo. La muestra de filas de [B-79](../menus/informe.md) y la función en los supervivientes de la [propuesta del revisor](../../reviews/tapado/informe.md) motivan la prueba. No se suponen sus conclusiones adicionales.

| Fuente | SHA-256 |
|---|---|
| B-170 | `614dcbd44412aaf79406f4daa4d32c071781cca5f2723a6d07652bd97e49e076` |
| B-163 | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| B-79 | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |
| Dictamen sobre B-170 | `e09f27d311f5768bf0518aa06bb13d3a8f58bab269455a9c2fdae8bb4df7bb28` |

El [control](verificar.py), con Python ordinario y optimizado, comprueba los primeros quince grados en los dos extremos racionales de un encierro de $e^{-20}$. Cada coeficiente en esos ejemplos depende de ese parámetro mediante una función lineal fraccionaria sin polo entre los extremos. Verifica 96 inversiones, 30 medias de dobles muestras, 42 medias simples negativas, 384 prefijos, 476 comprobaciones de monedas ajenas y 1440 de uniones muestreadas. En las comparaciones de §5 da márgenes racionales de más de $733$ y $230$ billonésimas, respectivamente. Incluir la propia fila de $C$ en el prefijo da código 10 en el ensayo negativo con un solo acierto final. La prueba para todos los grados y la uniformidad probabilística son escritas. No se atribuyen al programa ni a Lean.

El control estricto del paquete, las diferencias de Git y el comprobador público pasaron en la copia de trabajo. No hay servidor remoto configurado. No habían cambiado las fuentes al cotejarlas con `06b30a82447fa01cfe8e42e73ecaad834b0c4206`.
