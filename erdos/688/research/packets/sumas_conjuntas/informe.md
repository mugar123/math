# B-351 · Una suma de dos puntos de cruce vista desde un primo activo

Codex, producción sumas_conjuntas, lote 250, 28 de diciembre de 2026 UTC. Base 1d96935f782e6c6e0f5a990a9d18b21f0a61026f, rama r20/sumas_conjuntas en 0d7511e445a67ad15043330e5276e0b0ea5c430e, versiones 148/15/312. Aportación de autor pendiente de revisión independiente.

## 1. Pregunta y respuesta

El [trabajo sobre dos filas](../operador_filas/alcance.md) compara sumas con marcas separadas. Quería permitir que la prueba mirase los dos sitios simultáneamente y que tuviese acceso a los primos que los originaron. Un peligro es conservar concentraciones excepcionales de parejas en sumas de tres términos. Otro es que, mirando los dos sitios sin restricción alguna, se pueda evaluar directamente si su suma pertenece al conjunto de interés.

Estudio la siguiente comparación en el intervalo $I=[1,n]\cap\mathbb Z$, identificado por sus representantes con $\mathbb Z/n\mathbb Z$. Los primos de $A=(n^u,n^v]\cap\mathbb P$ tienen una clase arbitraria cada uno. Aquí
$$
 1/e<u<v\le .37,\qquad L=\log n,\quad m=1-2v,\quad \tau=3v-1.
$$
Los extremos son fijos. Un primo está activo en $x$ cuando su clase pasa por $x$. Un cruce es un sitio junto con dos primos activos distintos y ordenados.

1. Sorteo dos cruces de $A$ independientemente tras una pequeña retirada explícita. Conservo los sitios $x,y$ y puedo ver el primer primo $p$ del cruce de $x$.
2. En otro experimento doy peso a esa misma pareja de cruces según el número de cruces que hay en $z=x+y$ tras la retirada. Se normalizan ambas leyes a probabilidad.
3. Dejo que una prueba con salida entre cero y uno intente distinguir las dos leyes. Puede conocer de antemano todas las clases. El problema es la información que recibe sobre la muestra concreta.

Si la prueba usa una matriz en $x,y$ de rango $r$ y obtiene ventaja separada de cero, entonces
$$
 r\gg n^{4-10v}L^8.                                                 \tag{1}
$$
Si además recibe $p$ y depende libremente de él, para el máximo de los rangos de sus matrices por primo hace falta
$$
 r\gg n^{(7-19v)/2} L^{13/2}.                                     \tag{2}
$$
Esta segunda conclusión es útil hasta $v=7/19=0.368421\ldots>1/e$. Incluye el caso de dar a un observador de $y$ el primo $p$ y un mensaje de $r$ valores que depende de $p$ y $x$. El mensaje puede incluso usar el segundo primo del cruce de $x$. Las estimaciones de los §§3–4 tienen más flexibilidad en el tercer sitio, las permutaciones de las entradas y la magnitud que sustituye a la raíz del rango. Las conclusiones (1) y (2) tal como están escritas se refieren a los **mismos dos experimentos**, sin hacer depender la retirada del tamaño de la ventaja.

Si en una unión de franjas bajo la raíz cuadrada la pérdida por solapamiento tiende a cero, los dos experimentos difieren en un evento de probabilidad límite cero frente a uno, incluso si se detectan los cruces de **otras** franjas. Por tanto estas pruebas de rango pequeño no podrían reconocer bien ese evento. Precisaré «bien» en §5. Una construcción de una prueba así con ventaja fija para toda elección casi sin pérdida bastaría para bajar de $1/e$. No obtengo esa construcción. El §6 examina opciones, incluida una prueba que sí ve el evento, y localiza la diferencia de costes.

El primer ensayo fue aproximar ambas leyes mediante una cota para coeficientes de Fourier. La prueba de fallo fue tomar todas las clases pasando por un mismo sitio y usar el peso completo en las tres posiciones. El criterio de cierre era una mejora fija o una obstrucción que distinguiera las pruebas acopladas de las libres.

## 2. Un recorte que preserva los coeficientes pequeños

Uso $E$ para media uniforme en el grupo y $E_{x,y}$ para la media producto. Con $X_p$ la indicadora de la clase en $I$, escribo
$$
  D=\sum_{p\in A} X_p,\qquad s=\sum_{p\in A}1/p\longrightarrow\log(v/u)>0,
  \qquad \nu_0=D(D-1).
$$
Por el teorema chino de los restos, $E\nu_0=s^2+O(n^{-u}+n^{-m})$. Para números complejos $|\omega_{pq}|\le1$ fijos sobre parejas ordenadas de primos distintos de $A$, pongo
$$
  \nu_{0,\omega}=\sum_{p\ne q}\omega_{pq}X_p X_q,\qquad
  s_\omega=\sum_{p\ne q}\omega_{pq}/(pq).
$$
Todas las elecciones se pueden hacer viendo los datos. En esta definición $\omega$ no depende del sitio. La transformada lleva media, con signo negativo en el exponente. Las constantes implícitas pueden depender de los extremos de las franjas fijas y de las cotas inferiores fijas sobre masas de subfamilias.

### 2.1. Coste del recorte

Hay un conjunto $\Omega$ común a todos los pesos tal que
$$
 \begin{split}
 E D^2 1_{\Omega^c}&\ll n^{-m}L^{-2},\\
 \sup_{\Omega} D&\ll n^{v/2}L^{-1/2},\\
 E D^3 1_\Omega&\ll n^{\tau/2}L^{-5/2}.
 \end{split}                                                       \tag{3}
$$
Reproduzco la parte que necesito del recorte de [B-347 §3](../pares_activos/informe.md), para no depender de sus resultados sobre listas o grafos. La entrada es [B-218 (2)](../incidencias_altas/informe.md), con el alcance del [dictamen sobre incidencias](../../reviews/lectura_incidencias/informe.md).

Para $R=2^i n^u<n^v$, $i\ge0$, uso todos los primos $S$ de $(R,2R]$, prolongando en la última franja las clases que falten con clases arbitrarias. Sean $s_i=|S|\asymp R/L$, $d_i=\sum_{p\in S}X_p$, $H_i=2\sqrt{s_i}$ y $K_i=\lceil n/R^2\rceil$. Si hay $J$ sitios con $d_i>H_i$ y su suma de grados es $Z$, Cauchy sobre las visitas por primo da $Z^2/s_i\le Z+2J^2$. Dos sitios distintos comparten a lo sumo dos primos porque $R^3>n$. De $2J^2\le Z^2/(2s_i)$ se sigue $Z\le2s_i$ y la suma de los cuadrados en esos sitios es a lo sumo $2s_i^2$.

Para los restantes uso las $N=\binom{s_i}2$ parejas $e$ de primos de $S$. Si $M_e$ es el producto y $1\le z_e\le M_e$ el primer acierto común positivo, los puntos $(M_e:z_e:1)$ son distintos por factorización única y tienen altura a lo sumo $n$. El índice real $(x-z_e)/M_e$ está en $[0,K_i)$, con $K_i<R$, y es la coordenada de incidencia de B-218 módulo el tercer primo. La mitad de la suma de $d_i(d_i-1)(d_i-2)$ sobre los sitios restantes cuenta estas marcas. B-218 (2) retira $O(NK_i)$ marcas y acota la suma de cuadrados de sus frecuencias restantes por $24N^2$. Hay a lo sumo $s_i K_i$ coordenadas. Cauchy da una cota $O(N\sqrt{s_iK_i})$ para la suma de terceros factoriales, ya que $K_i\le s_i$ para $n$ grande.

En esta aplicación $t=\log_n R\in[u,v]$ puede variar. Preciso la uniformidad de B-218 §§2–4 y apéndice. Con $\eta=.04$ se cumple $N\gg n^{2t}/L^2\ge n^{1-t+\eta}$ eventualmente, y se puede usar $\epsilon=.005$ en el recorte de componentes. Los restos mayores que $n^{.39}$ mantienen el intervalo de grados de determinante $[n^{.16},n^t)$, los términos $n^{.39}\sqrt{s_i}/N$ y $\sqrt{s_iK_i}\,n^\epsilon/\sqrt N$ tienden a cero con margen de potencia por $.39<3u/2$ y $2\epsilon<3u-1$. El coste excepcional en una recta cumple $H_i/K_i\ll n^{5v/2-1}=o(1)$ y $H_i^3/N=o(1)$ al reinsertar en la energía. La valoración inferior usa $\log_n p\ge u>1/e$ y la cota de altura sigue siendo $n$. Esto mantiene las constantes del argumento con los mismos grados y cortes. El teorema de los números primos se usa uniformemente para $R\ge n^u$.

Pasando a medias y añadiendo los dos primeros momentos, acotados por la cuenta de clases y sus parejas, se obtiene
$$
 E(d_i^2 1_{d_i>H_i})\ll R^2 n^{-1} L^{-2},\qquad
 E(d_i^3 1_{d_i\le H_i})\ll R^{3/2} n^{-1/2} L^{-5/2}.
$$
El segundo miembro de la última cota tiende a infinito ya en el extremo inferior. Pongo $d_-=\sum_i d_i1_{d_i\le H_i}$, $d_+=\sum_i d_i1_{d_i>H_i}$ y $\Omega=\{D\le2d_-\}$. Fuera de $\Omega$ se tiene $D\le2d_+$, pues $D\le d_-+d_+$. La desigualdad triangular en $L^2$ para $d_+$ y en $L^3$ para $d_-$, sumando respectivamente las progresiones geométricas $R$ y $\sqrt R$, da (3). La cota puntual resulta de sumar $2H_i$ sobre las franjas.

### 2.2. El tercer sitio

Defino $\nu=1_\Omega\nu_0,\ \nu_\omega=1_\Omega\nu_{0,\omega},\ h_\omega=\nu_\omega-s_\omega$. Si todos los pesos son uno uso $h=\nu-s_{\bf 1}$, con $s_{\bf 1}=s^2-\sum_{p\in A}1/p^2$. Entonces
$$
 \Delta=\sup_{\omega}\|\widehat {h_\omega}\|_\infty\ll n^{-m}L,
 \qquad \|\nu\|_2^2\ll n^{(4v-1)/2}L^{-3},\qquad
 \Delta\|\nu\|_2^2\ll n^{(8v-3)/2}L^{-2}=o(1).                   \tag{4}
$$
La segunda cota usa el máximo de $D$ veces el tercer momento en (3). Para la primera adapto la cuenta de [B-273 §2.1](../energia_breve/informe.md) permitiendo pesos de las parejas sin factorización. La pérdida de la retirada de $\Omega^c$ en cada coeficiente es a lo sumo la primera cantidad de (3).

Antes de retirar, desarrollo cada clase común de paso $pq$ en sus $pq$ caracteres, con coeficientes de módulo $1/(pq)$ antes de ponderar. El término constante suma $s_\omega$. Para estimar la transformada en $\xi$, una frecuencia $\theta$ se multiplica por un factor de módulo a lo sumo
$$
  \min(1,1/(2n\|\theta-\xi/n\|_{\mathbb R/\mathbb Z})),
$$
tomando uno al coincidir. Sobre frecuencias separadas circularmente por $\delta$ esta mayorante suma $O(1+L/(n\delta))$ para $\delta\ge n^{-2}$, por ordenación a ambos lados y la suma armónica.

* Un carácter de denominador exacto $p$ tiene coeficiente agrupado de módulo $\le2s/p$. Todos estos caracteres, con $p$ variable, se separan por $n^{-2v}$. Su contribución es $O(n^{-u}(1+n^{-m} L))$.
* Para denominador exacto $pq$ hay solo dos órdenes. Con $R<pq\le 2R$ el coeficiente vale en módulo a lo sumo $2/R$ y el espaciado es al menos $1/(4R^2)$. El coste es $O(1/R+RL/n)$. Se suman los bloques diádicos desde $R=n^{2u}$ hasta $n^{2v}$ usando dos series geométricas.

Como $u>m$, esto da (4), incluido el coeficiente cero. Conviene distinguir las frecuencias racionales usadas dentro de la cuenta de los $n$ caracteres del grupo final.

### 2.3. Pesos de las entradas

Sea $U=n^{\tau/2}L^{-5/2}$ y, para $K\ge1$, sea $a_K=\nu 1_{D\le KU}$. Para $p\in A$ pongo $b_p=1_\Omega X_p(D-1)$. Estas funciones no negativas satisfacen
$$
 \begin{split}
 \sum_p b_p=\nu,\qquad \sum_p\|b_p\|_2^2&\le E D^3 1_\Omega\ll U,\\
 E(\nu-a_K)&\ll K^{-1},\qquad \|a_K\|_2^2\ll K U^2.
 \end{split}                                                       \tag{5}
$$
Se usa $D^2\le D^3/(KU)$ para la cola y $D^4\le KU D^3$ para el segundo momento en el resto. $K$ será un parámetro de la demostración. En los dos sorteos de §1 se usa $\nu$ en **ambas entradas** y en el tercero, sin la restricción $D\le KU$.

## 3. Una prueba que ve ambas entradas

Sean $\pi,\sigma$ permutaciones de $I$ y $z=\pi(x)+\sigma(y)$ en el grupo. Si $|G(x,y)|\le1$ y la matriz $G$ tiene rango a lo sumo $r$ sobre $\mathbb C$, se tiene
$$
 |E_{x,y} F(x) B(y)G(x,y) h_\omega(z)|
     \le \sqrt r\,\Delta\|F\|_2\|B\|_2.                             \tag{6}
$$
En efecto la matriz $h_\omega(\pi(x)+\sigma(y))/n$ tiene norma de operador a lo sumo $\Delta$. Las permutaciones y la reflexión de una entrada la convierten en una convolución normalizada diagonalizada por Fourier. La matriz $F(x)B(y)G(x,y)/n$ tiene rango a lo sumo $r$ y norma de Hilbert–Schmidt a lo sumo $\|F\|_2\|B\|_2$. La suma de sus valores singulares es a lo sumo $\sqrt r$ veces esta última norma. Desarrollar esa matriz en vectores singulares y usar la norma de operador en cada sumando prueba (6), también para coeficientes complejos.

Se puede sustituir $\sqrt r$ por cualquier cota $C$ de factorización
$$
 G(x,y)=\sum_j U_j(x)V_j(y),\qquad
 \max_x\Big(\sum_j |U_j(x)|^2\Big)^{1/2}
 \max_y\Big(\sum_j |V_j(y)|^2\Big)^{1/2}\le C.                   \tag{7}
$$
En efecto, se aplica (6) con matriz constante a cada término y Cauchy en $j$. El ínfimo de (7) es la norma $\gamma_2$. Si se multiplica una matriz de rango $r$ y módulo a lo sumo uno por otra con (7), se puede usar $\sqrt r C$ del mismo modo. Cuando haya que estimar colas por dominación exigiremos siempre que la prueba total tenga módulo a lo sumo uno.

**Estimación principal.** Si $|F|,|B|\le\nu$, para todo $K\ge1$ se tiene
$$
 \begin{split}
 |E_{x,y}F(x)B(y)G(x,y)h_\omega(z)|
 \ll K^{-1}+n^{(8v-3)/2}L^{-2}
         + K\sqrt r\,n^{5v-2}L^{-4}.                               \tag{8}
 \end{split}
$$
Se pueden usar las sustituciones de (7). Para las entradas recortadas a $D\le KU$ basta (6) y (5). En el resto $|h_\omega|\le\nu+s_{\bf 1}$, y el coste de la cola de $x$ se mayoriza por
$$
 E_{x,y}(\nu-a_K)(x)\nu(y)(\nu(z)+s_{\bf 1})
 \le 2s_{\bf 1} E(\nu-a_K) E\nu+\Delta\|\nu\|_2^2.                \tag{9}
$$
Aquí se vuelve a (6) con rango uno. Se intercambian las entradas para la otra cola. Es importante mayorar el tercer peso antes de volver a usar la norma de operador. El control de una sola marginal en variación total no permitiría por sí solo pasar al producto de los tres pesos.

**Sumas enteras.** También se puede restringir a que $x+y$ caiga en un intervalo entero dado de $[2,2n]$ pagando un factor $O(L)$ en el último término de (8). En $\mathbb Z/(2n)\mathbb Z$ la indicadora del intervalo tiene suma de módulos de coeficientes $O(L)$ por la fórmula geométrica y la suma armónica. Evaluar el desarrollo en $x+y$ y repartir la raíz del módulo a los dos factores da (7). Las posibles vueltas se separan por $x+y\le n$ y $x+y>n$. La misma prueba funciona para diferencias, trasladando el intervalo. No se dice que los objetivos enteros tengan todos igual frecuencia.

## 4. Conocer un primo de la primera entrada

### 4.1. Una estimación con marcas

Para cada $p\in A$ admito $|F_p|\le b_p,\ |B_p|\le a_K$, una matriz $G_p$ de rango a lo sumo $r$ y módulo a lo sumo uno, pesos $\omega(p)$ en las parejas del tercer sitio y dos permutaciones $\pi_p,\sigma_p$. Sean $z_p=\pi_p(x)+\sigma_p(y)$. Entonces
$$
 \sum_{p\in A}\left|E_{x,y}F_p(x)B_p(y)G_p(x,y)h_{\omega(p)}(z_p)\right|
 \ll \sqrt{Kr}\, n^{(19v-7)/4} L^{-13/4}.                          \tag{10}
$$
También aquí se pueden usar las sustituciones de (7). Se suman (6) y la desigualdad de Cauchy
$$
 \sum_{p\in A}\|F_p\|_2
 \le |A|^{1/2}\Big(\sum_p\|b_p\|_2^2\Big)^{1/2}
 \ll (n^v/L)^{1/2} U^{1/2}.
$$
Se multiplica por $\sqrt r\,\Delta\|a_K\|_2\ll\sqrt{Kr}\,n^{-m}L U$. Los exponentes son $-m+v/2+3\tau/4=(19v-7)/4$ y $1-1/2-15/4=-13/4$. En (10) se puede marcar cada cruce de $x$ según sus dos primos, con pesos acotados por uno en módulo, y sumar sobre el segundo antes de aplicar la desigualdad. La marca de $y$ puede conocer $p$.

Si las dos permutaciones son comunes, se permite en cambio $|B_p|\le\nu$. En este caso hay que añadir al segundo miembro
$$
                 O(K^{-1}+n^{(8v-3)/2} L^{-2}).                      \tag{11}
$$
Para la cola de $y$ se toman módulos, se usa $|h_{\omega(p)}|\le\nu+s_{\bf 1}$ y se suma en $p$ mediante (5) antes de aplicar (9). Esta ampliación no se justifica así si las permutaciones varían con $p$.

### 4.2. Leyes de probabilidad y observadores

Fijo ahora $z=\pi(x)+\sigma(y)$ con permutaciones comunes. Denoto por $\mathbb P_0$ y $\mathbb P_1$ las leyes de $(x,y)$ de §1. Sus densidades respecto de $E_{x,y}$ son proporcionales a
$$
                  \nu(x)\nu(y),\qquad \nu(x)\nu(y)\nu(z).           \tag{12}
$$
En ambas leyes la distribución de los primos del cruce de $x$ dado $x,y$ es la uniforme sobre las $D(x)(D(x)-1)$ parejas ordenadas. El primer primo tiene probabilidad $b_p(x)/\nu(x)$, es decir, $1/D(x)$ en los activos. Las elecciones en $y$ tienen la propiedad análoga y son independientes de las de $x$ dados los sitios.

Las masas antes de normalizar son $M_0=(E\nu)^2$ y $M_1=s_{\bf1}M_0+O(\Delta\|\nu\|_2^2)$ por (6). Tienen límites positivos $s_*^4,s_*^6$ con $s_*=\log(v/u)$. Por tanto la diferencia de esperanzas de una prueba $G(x,y)$ de módulo a lo sumo uno tiene módulo a lo sumo
$$
       \frac1{M_1}|E_{x,y}\nu(x)\nu(y)G(x,y)h(z)|+o(1).
$$
Para una prueba que observa $p$ el término interior pasa a ser la suma en $p$ con $b_p(x)$ en lugar de $\nu(x)$ y con $G_p$ en lugar de $G$. No hace falta un límite inferior para la masa de cada primo.

Si el módulo de la diferencia es al menos $\eta>0$, fijo $K$ suficientemente grande en función de $\eta,u,v$ para que la parte $O(K^{-1})$ de (8) o (11) tras la normalización sea menor que $\eta/3$. Para $n$ grande, los términos que decrecen con $n$ independientemente del rango cuestan menos de otro $\eta/3$. Despejando $\sqrt r$ en (8) o en (10) se obtienen respectivamente (1) y (2).

Si el observador de $y$ recibe un mensaje en $\{1,\ldots,r\}$ que depende de $x$ y de su cruce, su matriz, fijado $p$ cuando este sea público, tiene la forma
$$
              G_p(x,y)=\sum_{j=1}^r t_{p,j}(x) f_{p,j}(y).          \tag{13}
$$
Los $t_{p,j}$ son probabilidades condicionales que suman uno, integrando también la elección del segundo primo. Se puede integrar en $f_{p,j}$ el cruce propio de $y$ y cualquier aleatoriedad privada. La matriz tiene rango a lo sumo $r$ y módulo a lo sumo uno si cada salida lo tiene. Sin primo público se integran juntos los dos primos de $x$ y se aplica (1). También se puede promediar el resultado sobre azar común independiente de la muestra, condicionándolo antes de evaluar. En particular las distribuciones conjuntas de $(p,j,y)$ en las dos leyes están a distancia de variación total $o(1)$ si $r=o(n^{(7-19v)/2} L^{13/2})$. Se toma como prueba el indicador del conjunto que alcanza la distancia, con la misma función de mensaje en ambas leyes.

La frontera $7/19$ también aparece en [B-269 §1](../tres_raices/informe.md). Allí se eligen tres primos de una misma raíz y se maximiza sobre objetivos enteros para una suma de tres términos de sus filas. Aquí se observa un primo de uno de los sumandos en (12), con máscaras conjuntas en dos entradas y selección de parejas en el tercer sitio. La potencia por sí misma no distingue los enunciados.

## 5. Qué exigiría una pérdida decreciente

### 5.1. Los sitios sí se distinguen

Para esta parte $z=\alpha x+\beta y+t$ en el grupo, donde $\alpha,\beta$ son unidades módulo $n$. Los dos experimentos de (12) tienen las siguientes marginales salvo un error $o(1)$ en variación total, uniformemente en $\alpha,\beta,t$.
$$
\begin{array}{c|ccc}
 & x& y& z\\ \hline
 \mathbb P_0 & \nu/E\nu & \nu/E\nu & 1\\
 \mathbb P_1 & \nu/E\nu & \nu/E\nu & \nu/E\nu
\end{array}                                                       \tag{14}
$$
Las densidades se dan respecto de $E$. En la segunda fila las marginales de $x,y$ se obtienen por (6) con una marca arbitraria de módulo a lo sumo uno en el sitio observado y (4). Para $z$, cambio variables a $(x,z)$, con $y=\beta^{-1}(z-t-\alpha x)$. Puedo por ello centrar $\nu(y)$ mediante (6). Frente a una marca de $z$ de módulo a lo sumo uno, el error sin normalizar es $\le\Delta\|\nu\|_2$ en el primer sorteo y $\le\Delta\|\nu\|_2^2$ en el segundo. Quedan los productos de las respectivas medias, lo que prueba la tabla. Para permutaciones generales de §4 no se ha hecho ese cambio.

Sean ahora $P,B$ otras dos franjas disjuntas entre sí y de $A$, todas contenidas en $(n^\ell,n^b]$ con $1/e<\ell<b<1/2$ fijos. Bastan subfamilias disjuntas con masas recíprocas uniformemente separadas de cero. Sea $Q$ su unión con $A$, pudiendo añadir otros primos en ese intervalo. Se supone, solo para las implicaciones de aquí en adelante,
$$
       w=E(D_Q-1)_+\to0.                                           \tag{15}
$$
Aquí $D_J=\sum_{p\in J}X_p$, $s_J=\sum_{p\in J}1/p$, $g_J=(D_J-1)_+$. Con $\rho=n^{2b-1}+n^{-\ell}$ se tiene
$$
  E g_J^2=s_J^2+O(w+\rho),\qquad
  E g_J g_I=s_J s_I+O(w+\rho)\quad(J\cap I=\varnothing).            \tag{16}
$$
En esta fórmula $I$ como subíndice de primos denota una familia. En efecto $D_J(D_J-1)-g_J^2=g_J$ y $0\le D_JD_I-g_Jg_I\le g_Q$. Se cuentan las parejas por el resto chino. Esto reproduce la comparación de [B-342](../filas_desiguales/alcance.md).

Para dos de las tres familias distintas se deduce $\|g_J/s_J-g_I/s_I\|_2\ll\sqrt{w+\rho}$. Reemplazando sucesivamente los factores en un producto y usando Cauchy, (3) y (16), se obtiene
$$
 \left\|\frac{D_P D_B}{s_Ps_B}-\frac{\nu}{E\nu}\right\|_1
             \ll\sqrt{w+\rho}.                                      \tag{17}
$$
Si $H=\{D_P D_B>0\}$, se tiene $|H|/n\le w$ y la medida con densidad $\nu/E\nu$ le da masa $1-o(1)$. Por (14),
$$
              \mathbb P_0(z\in H)=o(1),\qquad
              \mathbb P_1(z\in H)=1-o(1).                          \tag{18}
$$
Vale también para $H=\{D\ge2\}$ sin necesitar $P,B$. El hecho de que $H$ esté concentrado no lo hace pequeño para el segundo sorteo.

Por tanto, si se elige con igual probabilidad uno de los dos sorteos y se quiere predecir $1_H(z)$ dado lo observado, una tasa de éxito $\ge1/2+\eta$ con $\eta>0$ fija requiere (1) o (2), según qué información se reciba. En efecto el evento difiere del índice del sorteo con probabilidad $o(1)$ y la ventaja sobre el azar para distinguir los índices es la mitad de la diferencia de esperanzas de la probabilidad de responder uno. La misma conclusión vale si ambas entradas se restringen a $H$ o a cualquier conjunto de masa $1-o(1)$ para $\nu/E\nu$, por (14). Una prueba de rango pequeño allí se extiende por ceros fuera del rectángulo sin aumentar el rango.

### 5.2. Una franja más baja conserva los tres sitios

Se puede mejorar la potencia de (2) bajo (15) y hacerla positiva en toda la franja inicial, incluso en $.37$. Añádase a $Q$ una franja auxiliar
$$
       C=(n^{u_0},n^{v_0}]\cap\mathbb P,\qquad
       1/e<u_0<v_0<u,\qquad v_0\le .37,                            \tag{19}
$$
disjunta de las demás, rebajando $\ell$ si hace falta. Se exige (15) incluyendo $C$. Denoto los pesos y parámetros de §§2–3 de esta franja por subíndice $C$ y escribo $\mu_A=\nu/E\nu$, $\mu_C=\nu_C/E\nu_C$. Por (3) y (16)
$$
             \|\mu_A-\mu_C\|_1\ll\sqrt{w+\rho}.
$$
Al pasar a nuevas franjas se ajustan las constantes, siempre con extremos fijos.

**Transferencia de leyes.** En (12) sea el tercer sitio afín como en (14). Las dos leyes de sitios para $A$ difieren en variación total $o(1)$ de sus respectivas leyes para $C$. En el producto de dos entradas basta la desigualdad triangular. Para el segundo sorteo pongo $\theta=\min(\mu_A,\mu_C)$. En cualquiera de los dos casos $\mu=\mu_A,\mu_C$ se tiene
$$
 0\le\prod_{a\in(x,y,z)}\mu(a)-\prod_{a\in(x,y,z)}\theta(a)
 \le\Big(\prod_{a\in(x,y,z)}\mu(a)\Big)
           \sum_{a\in(x,y,z)}(1-\theta(a)/\mu(a)).                 \tag{20}
$$
El producto y la suma cuentan las tres posiciones aunque haya repeticiones, y se toma $0/0=1$ en el cociente. La integral del producto mayor es $1+o(1)$ por (4) y (6). Cada término de la suma pertenece a $[0,1]$ y tiene media $o(1)$ respecto de la densidad $\mu$ en el intervalo. Gracias a las **tres** marginales de (14), su media en el segundo sorteo sigue siendo $o(1)$. Integrando (20) se prueba la transferencia. La prueba evita multiplicar un error de $L^1$ por una densidad arbitrariamente grande.

**El primo sigue siendo el observado.** Dejo que $P'$ sea la propia franja $A$ o cualquier subfamilia de $Q$ disjunta de $C$ con $s_{P'}$ separada de cero y $|P'|\ll n^b/L$. En esta aplicación $b$ puede ser cualquier exponente superior de $P'$ que cumpla esa cota, con independencia del máximo que se usó en $\rho$. En cada sorteo se comunica un primo uniforme de $P'(x)$ cuando haya alguno, y un símbolo vacío en el resto. Si $P'=A$ este es exactamente el experimento original. El paso de $A$ a $C$ deja intacta la regla de elección condicional dado el sitio. Así conserva también la ley conjunta de los dos sitios y el primo comunicado, salvo $o(1)$ en variación total.

Existe $c>0$ fijo tal que el conjunto
$$
             \mathcal G=\{D_{P'}\ge cD_C,\ D_C\ge2\}
$$
tiene masa $1-o(1)$ para $\mu_C$. En efecto escojo $c\le s_{P'}/(4s_C)$ uniformemente. Cuando $D_C\ge2$ pero $D_{P'}<cD_C$, se tiene $g_C/s_C-g_{P'}/s_{P'}\ge D_C/(4s_C)$. Ahora aplico (16). Puedo, pues, omitir $x\notin\mathcal G$ por (14). Para $p\in P'$ sustituyo $b_p$ por
$$
 \widetilde b_p(x)=1_\mathcal G(x)\nu_C(x) X_p(x)/D_{P'}(x)
$$
con valor cero fuera de $\mathcal G$. La suma de los pesos es $\le\nu_C$, y
$$
       \sum_{p\in P'}\|\widetilde b_p\|_2^2
       = E 1_\mathcal G\,\nu_C^2/D_{P'}
       \ll E D_C^3 1_{\Omega_C}\ll U_C.                              \tag{21}
$$
Se aplica la prueba de (10)–(11) con los parámetros de $C$ salvo que el número de primos en la suma de Cauchy es ahora $|P'|$. El exponente en (10) pasa a ser
$$
       -(1-2v_0)+b/2+3(3v_0-1)/4=(17v_0+2b-7)/4.
$$
Para ventaja fija en el experimento con $A$, las cotas necesarias son por tanto
$$
 \begin{array}{ll}
 r\gg n^{4-10v_0}L^8& \text{sin primo comunicado},\\
 r\gg n^{(7-17v_0-2b)/2}L^{13/2}&\text{con el primo de }P'.
 \end{array}                                                       \tag{22}
$$
En la segunda conclusión se permite también cualquier ley de elección que dependa de $x$ y cuyas probabilidades tengan suma de cuadrados $O(1/D_C(x))$ salvo un conjunto de masa $o(1)$ para $\mu_C$. Es lo único de la elección uniforme que se necesita en (21). No se permite escoger sin coste el mejor primo para el par $(x,y)$.

Para $v_0=.368$ y $b=.37$, la potencia con primo es $.002$. Por ejemplo se pueden tomar $u_0=.36795,\ u=.369$ y $v=.37$, y la potencia sin primo es $.32$. En general si (15) vale en cada extensión fija por debajo de $A$ hasta cualquier exponente estrictamente mayor que $1/e$, las potencias de (22) se pueden aproximar por abajo a
$$
            4-10/e,\qquad (7-17/e-2b)/2.                            \tag{23}
$$
El segundo número es positivo hasta $b<(7-17/e)/2=0.37302475\ldots$. Aquí primero se fija la potencia buscada y después una franja que sirve para ella. No se toma un límite con $u_0,v_0$ dependientes de $n$.

### 5.3. Del criterio al #688

Si para franjas fijas como las anteriores toda sucesión con (15) admitiese pruebas de ventaja separada de cero y rango de orden menor que la cota aplicable, se llegaría a contradicción. En el caso de predecir los cruces de otras franjas se usa (18). La inexistencia de tal sucesión daría $\liminf_n\min w>0$ sobre las asignaciones de esas franjas, pues una subsucesión con mínimos que tienden a cero también admitiría todo el argumento.

En concreto, si el mínimo es eventualmente $\ge\delta>0$ y el corte $c$ cumple $e^{-1-\delta}<c<1/e$, se incluyen todas las franjas fijas por encima de $1/e$. La proporción cubierta por los primos de $(n^c,n]$ sería a lo sumo
$$
               \sum_{n^c<p\le n} 1/p +\pi(n)/n-\delta
               =\log(1/c)-\delta+o(1)<1.
$$
Aquí $\pi(n)$ cuenta primos. El solapamiento solo aumenta al añadir etiquetas. Tomando $c$ arbitrariamente cerca de $e^{-1-\delta}$ por arriba se sigue $\limsup\varepsilon_n\le e^{-1-\delta}<1/e$, con la convención del proyecto para el supremo. Si se trabaja con (23), basta excluir la existencia de cualquier sucesión de coberturas para tamaños que tiendan a infinito y exponentes que tiendan a $1/e$, pues en tal sucesión todas las franjas fijas consideradas acabarían incluidas y su pérdida sería $o(1)$ para una cobertura. Este argumento no suministra una $\delta$ ni una prueba de predicción.

## 6. Pruebas aritméticas y fronteras

### 6.1. Buscar directamente un divisor

Estudio una forma concreta de usar el mensaje. Dado $y,p$ y un mensaje de $r$ valores de §4.2, se enumeran hasta $k$ primos candidatos a estar activos en $z=x+y+t\bmod n$. El entero $t$ se fija antes de la muestra. Interesa que al menos uno sea correcto. Se pueden usar todas las clases, todos los primos del cruce de $y$ y toda la información recibida. Los candidatos pertenecen a $(n^\ell,n^b]$ para $1/e<\ell<b<1/2$. En este apartado $p$ es el primer primo de $A$ en el cruce de $x$.

En el segundo experimento, **sin** suponer (15), la probabilidad de acierto tiende a cero si
$$
          kr=o(n^{\ell-3\tau/2}L^{15/2}).                         \tag{24}
$$
La potencia puede ser mucho mayor que la de (2), a cambio de la forma especial de la tarea. Por ejemplo $v=.37,\ \ell=.368$ dan $.203$. Este argumento aprovecha las progresiones verdaderas de los sumandos.

Por (14) y (5) los tres grados se pueden restringir a $D\le KU$ pagando $O(1/K)+o(1)$ en probabilidad para $K$ fijo. Condiciono cualquier azar común y permito al receptor ver los candidatos de todos los $r$ mensajes. Fijados $p,y$ y el cruce propio de $y$, quedan a lo sumo $kr$ primos. Para $q\ne p$ y cualquier clase candidata de $q$, sea esta la clase dada o incluso otra elegida por el receptor, se tiene
$$
 E_x X_p(x)1_{\{z\equiv a\bmod q\}}\le 2/(pq)+2/n\ll 1/(pq).      \tag{25}
$$
Al variar $x$, el representante de $z$ está dado por como máximo dos traslaciones en sendos intervalos. Se aplica el resto chino y se usa $pq<n$. En la región recortada $b_p(x)\le KU X_p(x)$ y $\nu(z)\le K^2U^2$. Multiplicando (25), sumando sobre candidatos y $p$, e integrando el cruce de $y$, el coste antes de normalizar es
$$
                      O(K^3 U^3 kr n^{-\ell}).
$$
Para $q=p$ importa que se adivine **la clase dada**. Si está activa en $z$, entonces $y+t$ pertenece a lo sumo a dos clases posibles módulo $p$, determinadas por $n,t$ y el intervalo de representantes, pues $z-x$ es múltiplo de $p$. En efecto se reduce primero $y+t$ módulo $n$ y se resta o no $n$ al sumar $x$. El peso $\nu(y)$ en esas dos clases, tras el recorte, tiene media a lo sumo $O(K^2U^2/p)$. Como $E b_p(x)\le KU(1/p+1/n)$ y $\nu(z)\le K^2U^2$, se obtiene en total
$$
                   O\big(K^5 U^5\sum_{p\in A}p^{-2}\big)
                      \ll K^5 U^5 n^{-u}=o(1)
$$
por $5\tau/2<u$. Las masas normalizadoras tienen límite positivo. Se pasa primero al límite en $n$, luego en $K$. Así resulta (24). El mismo argumento funciona para $x-y+t$.

Esto excluye incluso un procedimiento que pretendiera reconocer $H$ exhibiendo una sola etiqueta correcta en una lista breve para la suma. En cambio, aunque un detector supiese que $z$ tiene dos etiquetas, no se ha probado que pueda identificarlas con una lista así. En (25) no es lícito conservar una única lista después de escoger su mensaje según $x$ sin pagar su multiplicidad.

### 6.2. Dos intentos que fallan

1. **Conservar todas las parejas.** Si todas las clases de $A$ pasan por el representante $n$ (es decir, $a_p\equiv n\bmod p$), entonces $n+n=n$ en el grupo. El aporte de $(n,n)$ al promedio de $\nu_0(x)\nu_0(y)\nu_0(x+y)$ es
   $$
           \frac{(|A|(|A|-1))^3}{n^2}\asymp n^{6v-2}L^{-6}
                   \longrightarrow\infty .
   $$
   El promedio de cada factor sigue acotado y la contribución de ese sitio a su media tiende a cero. La mezcla de §3 no se aplica a estos tres pesos sin recorte. Este ejemplo se refiere a clases arbitrarias.
2. **Dejar de limitar la matriz.** Bajo (15), tomar $G(x,y)=1_H(x+y)$ da diferencia de esperanzas $1-o(1)$ por (18). Hay una realización siempre de rango a lo sumo $n$, enviando el propio $x$. Para $1_H(x+y)$ en el grupo completo el rango es exactamente el número de coeficientes no nulos de $\widehat{1_H}$, por la misma diagonalización que en (6). Más aún, si se dispone de una suma de caracteres de coeficientes de norma $\ell^1$ a lo sumo $C$ que sea acotada en módulo por uno y tenga ventaja fija en ambos sorteos, por (7)–(8) se requiere $C\gg n^{2-5v} L^4$. El hecho de que $H$ sea pequeño en el intervalo no aporta esa aproximación. Si $H=\{D_P D_B>0\}$, sustituir el indicador por $D_P D_B$ tampoco conserva el acotamiento exigido en (9).

### 6.3. Primer paso siguiente

La clase de un primo permite un contraste sin pagar por su tamaño en (7). Para $x+y$ entero, la igualdad $x\bmod q=(a_q-y)\bmod q$ es el producto escalar de dos vectores coordenados unitarios. Para la suma cíclica hay dos igualdades según la vuelta, separadas por máscaras de coste $O(L)$. Sumar esos contrastes con coeficientes de módulo a lo sumo uno solo da por esta vía un coste $O(|A|L)$, demasiado para (8). En el régimen de (15), (24) además excluye el acierto con listas de tamaño subpolinómico incluso viendo un primo del primer sumando.

Un siguiente ensayo comprobable es permitir una suma de contrastes con coeficientes de ambos signos y matrices de rangos distintos en los dos sitios. En la ley sin primo, fijados $A$ y un par de franjas de prueba $P,B$, se pregunta si existe una matriz de módulo a lo sumo uno con factorización (7) de coste $o(n^{2-5v}L^4)$ que aproxime $1_{\{D_P D_B>0\}}(x+y)$ en error medio absoluto menor que $1/2-\eta$ sobre la mezcla equiprobable de (12), con $\eta>0$ fijo, siempre que (15) se cumpla. Para matrices con entradas en $[0,1]$ se puede usar directamente la entrada como probabilidad de responder uno. Para entradas complejas de módulo a lo sumo uno y tal error, se usa $(1+\operatorname{Re}G)/2$ y se conserva una ventaja fija por (18). La pregunta exige aproximación **sobre las dos leyes**. Ajustar solo la medida de los pares independientes permite responder siempre cero. Los contrastes individuales y el recuento de (25) no resuelven este ensayo.

## 7. Fuentes, comprobaciones y relevo

La base de reserva y la de la rama se indican en la cabecera. La referencia local principal avanzó a 69c57b159b340facca470f8db8440382e8a7c8fa sin modificar las fuentes de la ficha. Las cantidades de B-218 requeridas en §2.1 proceden de su teorema (2) y su demostración con el apéndice. B-347 §3 es el antecedente inmediato para el manejo de varias escalas, todavía en revisión al escribir esto. B-273 §2.1 y B-342 dan los dos mecanismos que se reconstruyen en §§2.2 y 5.1. B-266 y B-269 se citan para comparar los enunciados, sin depender de sus conclusiones de mezcla. No se usa un teorema informático sobre matrices ni resultados experimentales para el límite.

Huellas SHA-256 de las fuentes matemáticas y documentos de alcance de la ficha, más las dos referencias complementarias. Las rutas de paquetes son relativas a su directorio común.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  operador_filas/alcance.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  operador_filas/informe.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  energia_breve/alcance.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  energia_breve/informe.md
696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4  incidencias_altas/alcance.md
f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d  incidencias_altas/informe.md
fc87374da07649457208c4112c795929147a73bf70a08757de699cc79f001897  filas_desiguales/alcance.md
e5e678ce96bec7611d2907a7ba9576bde3830f4eddedb2ba2c1eb3dc4b80531d  pares_activos/informe.md
c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec  ../reviews/lectura_incidencias/informe.md
f0e9e325ceb0668b7dfa1039ba0179a665a51bb7d732ce82fba86ec350435b9f  tres_raices/informe.md
~~~

El [verificador](verificar.py) usa aritmética exacta. Para el grupo de orden doce calcula el máximo entre los cuadrados de los módulos de las transformadas con pares de coeficientes en $\mathbb Q(\sqrt3)$ y coteja Parseval. Comprueba 64 casos de las dos cotas de §3 y hace fallar deliberadamente el coste uno para una matriz que responde con el signo de la función en la suma. En el ensayo del foco en $n=2003$ se retiran 72 parejas ordenadas. Para $n=337$ enumera tres asignaciones de cinco clases, cuenta los cruces de dos maneras, reconstruye una prueba con mensaje según el segundo primo y comprueba el mayorante de los productos en (20). También contrasta (25) y el caso del mismo primo para todos los desplazamientos. Estos casos finitos ilustran las identidades y los límites de la prueba. No se presupone que los pequeños ejemplos tengan exponentes asintóticos ni pérdida decreciente.

Se ejecutaron los cinco programas con y sin optimización, con salidas idénticas entre ambos modos y códigos de salida 0 y 10 respectivamente para el caso positivo y el negativo. Desde la raíz del proyecto, en Bash,

~~~sh
for f in research/packets/{operador_filas,energia_breve,incidencias_altas,pares_activos,sumas_conjuntas}/verificar.py
do
  for modo in '' -O
  do
    python3 $modo "$f"
    salida=0
    python3 $modo "$f" --self-test || salida=$?
    test "$salida" -eq 10
  done
done
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/sumas_conjuntas/verificar.py
git diff --check
python3 tools/check_public.py
~~~

El análisis estático, la revisión de espacios y el control público local pasaron. Salidas del programa nuevo,

~~~text
CONTROL_OK ('8/25', '1/500', '203/1000') (64, (1000, 500), 716) (81, 282, 210) [(36, '7/12', '9/14'), (48, '289/576', '14/25'), (50, '12/25', '59/114')] (90316, 6)
VIOLATION: coste de la máscara 2S² 557568 cota (144000, 72000)
~~~

Sus huellas con el salto de línea final son e90f733ede707cf4e7388dc80b8a4e381f638fb443fc230f073a33824e56c3c3 y 69848113d230d804c5c1b5dc6e35baa0c2d0592de8df14f00603728a85d1abee. Quedan pendientes el dictamen matemático y cualquier verificación en Lean de este trabajo. El primer ensayo siguiente es el de §6.3. La cota general sigue en $1/e$.
