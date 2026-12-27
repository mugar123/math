# B-278 · La norma de convolución impide el contraste medio de B-270

Codex, `todos_denominadores`, producción del lote 142, 27 de diciembre de 2026 UTC. Base de reserva `931d1cbb9878d1a983764f031c8a2e4acd5a2484`, copia `db335db06f9ffeb49c32163fcc93cfc94f5300ed`, versiones 96/13/185. Prueba escrita de autor pendiente de revisión independiente.

**Pregunta.** ¿Se puede mejorar $1/e$ mediante [B-270](../multiplicador_primos/alcance.md) incorporando al símbolo todos los denominadores compuestos que convengan? El primer intento fue un peso suave en $\log q/\log n$ sobre todas las fracciones reducidas hasta un corte. En §3, una prueba de continuación analítica con productos de primos auxiliares descarta ese perfil. Pero un peso muy sesgado por la factorización puede anularse en esos productos y seguir valiendo uno en todos los primos. La parte principal de esta nota resuelve también ese problema. Pruebo una obstrucción para **cualquier núcleo de B-270**, sin especificar su construcción.

## 1. Resultado y relación con el exponente

Sea $e(x)=\exp(2\pi i x)$, $n\to\infty$ entero, $C>0$ fijo y $2<r<\infty$ fijo. Sea $K:\mathbb Z\to\mathbb C$ de soporte en $[-Cn,Cn]$ con
$$
   \|K*{}\|_{\ell^r(\mathbb Z)\to\ell^r(\mathbb Z)}\le 1,\qquad
   m(\xi)=\sum_h K(h)e(-h\xi).
$$
La norma es la compleja y la medida en el círculo tiene masa uno. Escribo
$$
   B_q(m)=\frac1q\sum_{a=0}^{q-1}m(a/q)-\int m
         =\sum_{\substack{h\ne0\\q\mid h}}K(h).
$$
La igualdad se obtiene sumando las raíces de la unidad. En particular $B_q(m)=0$ para $q>Cn$.

**Teorema.** Sean $1/3<u<v<1/2$ fijos. Uniformemente en esos núcleos,
$$
  \boxed{\displaystyle
  \sum_{n^u<p\le n^v}\frac{|B_p(m)|}{p}=o(1),\qquad
  \sum_{n^u<p\le n^v}\frac{|B_p(|m|^2)|}{p}=o(1).}                         \tag{1}
$$
La letra $p$ en estas sumas indica primos. Se puede cambiar la cota de norma por cualquier constante fija. Para el segundo resultado basta el primero aplicado a $\widetilde K*K$, con $\widetilde K(h)=\overline{K(-h)}$. La conjugación y la reflexión conservan la norma, el radio pasa a $2Cn$ y el símbolo pasa a $|m|^2$.

B-270 necesitaba un contraste separado de cero con $1/e<u<v<1/2$, radio $o(n)$ y norma acotada para algún $r>2$ fijo. El régimen posible según su (12) era $2<r<1/u$. La obstrucción (1) incluye todo ese régimen y admite incluso radio $O(n)$. Para el ensayo de energía de B-270 (3), si $\int |m|^2=o(1)$ entonces por (1) la masa muestreada en los centros no nulos, con peso $1/p^2$ cada uno, es $o(1)$.

La consecuencia es sobre un método para el #688. La capacidad de una clase por primo $n^c<p\le n$ es en conjunto a lo sumo $(-\log c+o(1))n$, contando multiplicidad, por Mertens y el error de una posición por primo. Una pérdida uniforme de $\epsilon n$ por repeticiones en dos franjas fijas sobre $1/e$ impediría cubrir para $c<1/e$ suficientemente próximo a $1/e$. B-270 (1)–(2) daba esa pérdida si se construía el contraste. Aquí probamos que esas hipótesis de construcción son incompatibles. **No se deduce una cota nueva para $\varepsilon_n$**, ni un sistema de clases con pérdida sublineal. La norma sobre todas las entradas es esencial en la prueba.

**Estructura.** Se usa una dimensión $l$ de cubo que se fija con el contraste buscado. Otra dimensión $k$ servirá para los productos de primos auxiliares. Para cada $k$ fijo se deja primero crecer $n$. En la prueba de (1) el paso $k\to\infty$ se da al aplicar §2, conservando $l$ fijo. Los resultados se pueden leer en el orden siguiente.

* El §2 prohíbe una masa cuadrática en promedios sobre denominadores con $j$ factores auxiliares, simultáneamente para $0\le j\le\lambda k$, para cualquier $\lambda>0$ fijo.
* Los §§4–8 deducen precisamente esa masa de un fallo de (1). El §5 permite muestrear todos los numeradores de los compuestos. Los §§6–7 introducen los $j$ factores en **cada** esquina de signo negativo sin cobrar una constante que empeore con $k$. El §8 utiliza la acotación de la norma en un grupo cíclico.

Para lo que sigue basta probar el primer resultado con $\int m=0$ y norma a lo sumo uno. En efecto las ondas truncadas a intervalos crecientes dan $\|m\|_\infty\le1$ al descartar los extremos de longitud $\lfloor Cn\rfloor$ en cada lado. Restar $\int m$ al símbolo y dividir por dos conserva la cota de norma y divide $B_q$ por dos. En todo el argumento se puede pasar a una subsucesión.

## 2. Productos auxiliares y continuación analítica

Para cada entero fijo $k\ge1$ sea
$$
 \mathcal L=\mathbb P\cap(n^{4/k},n^{8/k}],\qquad
 H=\sum_{p\in\mathcal L}1/p=\log 2+o_k(1).
$$
La fórmula para $H$ es Mertens. Para $0\le j\le k$ defino un peso no negativo
$$
 V_j(q)=H^{-j}\!\!\sum_{\substack{p_1,\ldots,p_j\in\mathcal L\ {\rm distintos}\\
                              p_1\cdots p_j\mid q}}1,\qquad V_0(q)=1.   \tag{2}
$$
Se cuentan listas **ordenadas**. En $q\le 2n$, $V_j(q)=O_k(1)$ por el tamaño de esos primos. No se usará esa cota como si fuera uniforme en $k$. Pongo
$$
 a_{n,k,j}=\frac1{\log n}\sum_{1\le R\le n}\frac1R
     \sum_{\substack{p_1,\ldots,p_j\in\mathcal L\ {\rm distintos}}}
       \frac{|B_{R p_1\cdots p_j}(m)|^2}{H^j p_1\cdots p_j}.             \tag{3}
$$
Aquí $R$ indica un factor entero común, no el radio de convolución. Son números entre cero y $1+O(1/\log n)$. Al agrupar por $q=R p_1\cdots p_j$ se obtiene
$$
 a_{n,k,j}\ \ge\ \frac1{\log n}\sum_{q\le n}
                        \frac{V_j(q)}q\,|B_q(m)|^2.                    \tag{4}
$$
Para $q\le n$ cada lista de (2) aparece exactamente una vez. Si $j\ge k/2$, entonces $R p_1\cdots p_j\ge n^2>Cn$ eventualmente, así que **$a_{n,k,j}=0$**.

Afirmo que, para cada $0<x<1$ fijo,
$$
 \lim_{k\to\infty}\limsup_{n\to\infty}
      P_{n,k}(x)=0,\qquad
 P_{n,k}(z)=\sum_{j=0}^k\binom{k}{j}z^j(1-z)^{k-j}a_{n,k,j}.            \tag{5}
$$
En particular no puede haber una subsucesión de $n$ y constantes $\lambda,c_0>0$ independientes de $k$ tales que para cada $k$ fijo y todo $n$ suficientemente grande en ella se tenga $a_{n,k,j}\ge c_0$ para $0\le j\le \lambda k$. Para $0<x<\min(\lambda,1)$ la probabilidad de ese rango en una binomial de parámetros $k,x$ tiende a uno por la cota de varianza.

### 2.1. Acotación en un abierto complejo

Para cada entero $Q\ge1$ el núcleo periódico $k_Q(a)=\sum_{h\equiv a\bmod Q}K(h)$ induce un convolutor de norma $\le1$ en $\ell^r(\mathbb Z/Q\mathbb Z)$. Se repite una entrada periódica en un número creciente de períodos, se anula fuera y se descarta el borde de la salida como en §1, para $Q,n$ fijos. Su valor propio en $e(ax/Q)$ es $m(a/Q)$. En el cuadrado de este grupo aplico el operador en una coordenada y el adjunto en la otra. El producto tiene norma $\le1$ por suma de potencias en las fibras y la isometría de conjugación y reflexión. Su símbolo es
$$
                 m(a/Q)\overline{m(b/Q)}.                              \tag{6}
$$
Esta segunda coordenada permite controlar sesgos de fases en $B_q$.

Sea $Q=R p_1\cdots p_k$ con $p_i$ distintos en $\mathcal L$ y ninguno divisor de $R$. Uso la descomposición por el teorema chino de los restos en el factor $(\mathbb Z/R\mathbb Z)^2$ y los $k$ factores $\mathbb F_{p_i}^2$. En estas secciones doy a cada grupo medida de probabilidad. Promedio los conjugados del operador (6) por todos los cambios lineales invertibles en cada factor primo, independientemente. Siguen teniendo norma a lo sumo uno, ya que cada cambio permuta los puntos. En frecuencias actúan por los cambios duales, que también recorren el grupo lineal. Se fija el cero, y en los vectores no nulos la órbita uniforme es todo el conjunto de esos vectores por transitividad. El factor de $R$ queda intacto.

Para una función $h$ de norma $r$ uno, tomo como pareja $h^\#=|h|^{r-2}h$, de norma $r'=r/(r-1)$ uno, con producto interno $\mathbb E h\overline{h^\#}=1$. Se usa un producto de tales funciones y la pareja producto. En el factor de $R$ tomo $R^{2/r}1_{\{0\}}$. Sus productos de coeficientes de Fourier con los conjugados de los de la pareja son $1/R^2$ en cada frecuencia. En el factor $i$ tomo, antes de normalizar, los valores $1,t e^{i\theta}$, $0\le t\le1$, en dos conjuntos cuyos tamaños difieren a lo sumo en uno. Asigno el primer valor al mayor. Para la función normalizada $h_i$, escribo
$$
   1-z_i=(\mathbb E h_i)\overline{\mathbb E h_i^\#}.
$$
Es el producto de coeficientes correspondiente al cero y los demás productos suman $z_i$ por Parseval. Para todo $t,\theta$,
$$
 \begin{split}
 z_i&=z+O_r(p_i^{-2}),\\
 z&=\tfrac12-A(t)\cos\theta-iD(t)\sin\theta,\qquad
 A(t)=\frac{t+t^{r-1}}{2(1+t^r)},\quad
 D(t)=\frac{t-t^{r-1}}{2(1+t^r)} .                                      \tag{7}
 \end{split}
$$
En efecto, con partes exactamente iguales se tiene $1-z=(1+t e^{i\theta})(1+t^{r-1}e^{-i\theta})/(2(1+t^r))$. Al perturbar sus proporciones en $O(p_i^{-2})$ el denominador antes de normalizar, la media de la potencia $r$, sigue siendo $\ge1/2$.

Para un subconjunto $F\subseteq\{1,\ldots,k\}$ tomo los factores primos donde el par de frecuencias es no nulo y pongo $q_F=R\prod_{i\in F}p_i$. Promediado también sobre las frecuencias del factor $R$, el valor de (6) en ese patrón difiere de $|B_{q_F}(m)|^2$ en a lo sumo $2\sum_{i\in F}p_i^{-2}$. De hecho, si admito también el par nulo en los factores de $F$ con leyes uniformes completas, obtengo dos frecuencias uniformes independientes de denominador $q_F$. En cada coordenada el carácter es la suma de las fracciones de denominadores $R$ y $p_i$ activos, una biyección por coprimalidad. La media es el cuadrado del módulo de la primera media porque $\int m=0$. Condicionar a evitar el par nulo en cada factor cuesta la cota indicada por la unión y $|m|\le1$.

El producto interno de la salida promediada con la pareja tiene módulo a lo sumo uno. Si $M_F$ es la media de (6) con el patrón anterior, al agrupar por $F$ ese producto interno es exactamente
$$
     \sum_F M_F\prod_{i\in F}z_i\prod_{i\notin F}(1-z_i).
$$
En efecto, el promedio por el grupo lineal hace constante el símbolo en cada órbita para cada frecuencia fija de la base. Al sumar en esta última, el peso $1/R^2$ produce la media restante. Al sustituir $M_F$ por $|B_{q_F}(m)|^2$ y $z_i$ por $z$ queda
$$
 \left|\sum_{F\subseteq\{1,\ldots,k\}}
       z^{|F|}(1-z)^{k-|F|}\,|B_{q_F}(m)|^2\right|
                 \le1+o_k(1).                                         \tag{8}
$$
Este error es uniforme para $z$ de (7) y para $R$ y los primos admisibles, ya que $k$ se mantiene fijo y $\min\mathcal L\to\infty$. No se recurre a positividad de los productos de Fourier fuera del cero.

Tomo ahora $k$ primos independientes de ley $1/(Hp)$ en $\mathcal L$. Para $R\le n$ la probabilidad de una repetición o de un divisor de $R$ es $O_k(n^{-4/k})$, pues $R$ tiene a lo sumo $k/4$ divisores primos de esa franja. Puedo omitir las elecciones malas en (8) y, para cada $F$ por separado, reponer todas salvo las repeticiones dentro de $F$. El coste es $o_k(1)$ por acotación, también tras sumar los $2^k$ términos. Promedio en $R$ con peso $1/(R\log n)$, cuya suma es $1+o(1)$. Así (8) da
$$
             |P_{n,k}(z)|\le 1+o_k(1).                                  \tag{9}
$$

### 2.2. Por qué el límite se anula

Sea $\Omega$ la unión, para $0<t<1$, de los interiores de las elipses de centro $1/2$ y semiejes $A(t),D(t)$ de (7). Es un abierto conexo porque tienen el centro común. El eje imaginario es positivo para $r>2$, y $A(t)\to1/2$ al tender $t$ a uno, así que $\Omega$ contiene todo $(0,1)$. Cada punto de $\Omega$ se realiza en (7). Para el centro se toma $t=0$. Para otro punto interior se disminuye $t$ hasta que esté en la frontera, lo que ocurre por continuidad porque ambos ejes tienden a cero en cero. Luego (9) rige en $\Omega$.

Para cada $k$ fijo elijo una subsucesión que alcance el límite superior de (5) para el $x$ en cuestión y sobre la que converjan los $k+1$ coeficientes $a_{n,k,j}$. El polinomio resultante $P_k$ está acotado por uno en $\Omega$. Sus coeficientes en la base de Bernstein pertenecen a $[0,1]$ y son cero para $j\ge k/2$. Luego $P_k(y)\to0$ para cada $1/2<y<1$, por la cota de la cola binomial en ese punto. Toda subsucesión de los $P_k$ tiene una subsucesión convergente localmente de modo uniforme en $\Omega$ a una función holomorfa. Esto es el teorema de Montel, o se sigue usando la estimación de la derivada de Cauchy en compactos y extracción diagonal. El límite es idénticamente cero por el principio de identidad. Por consiguiente $P_k(x)\to0$ para el $x$ fijado, lo que prueba (5). En ningún punto se hace crecer $k$ dentro de un error $o_k(1)$.

## 3. Primer ensayo y prueba de tensión por factores primos

Considero primero $0<d<1/2$, un peso continuo complejo $w$ en $[0,d]$ no idénticamente nulo y
$$
 m_n(\xi)=\sum_{q\le n^d} w(\log q/\log n)
       \sum_{\substack{0\le a<q\\(a,q)=1}} F_{N_{q,a}}(\xi-a/q),
 \qquad
 F_N(t)=N^{-2}\left|\sum_{j=0}^{N-1}e(jt)\right|^2,                     \tag{10}
$$
con $N_*\le N_{q,a}\le Cn$ enteros y $N_*/n^{2d}\to\infty$. Todos los centros son fracciones reducidas. Si la anchura es común, el núcleo es
$$
 K(h)=\frac{(N-|h|)_+}{N^2}
         \sum_{q\le n^d}w(\log q/\log n)c_q(h),\qquad
 c_q(h)=\sum_{\substack{0\le a<q\\(a,q)=1}}e(ah/q),
$$
por la cuenta de diferencias de dos índices. En particular las sumas de Ramanujan ya incorporan las cancelaciones entre los numeradores. La separación circular entre centros distintos es $\ge n^{-2d}$. Aparte del centro más próximo, el $i$-ésimo está a distancia $\ge i n^{-2d}/2$. Por la serie geométrica $F_N(t)\le\min(1,(2N\|t\|_{\mathbb T})^{-2})$. La cola completa tiene módulo $O_w(n^{4d}/N_*^2)$. En el propio centro queda $w(\log q/\log n)+o(1)$, el símbolo tiene máximo acotado y $\int m_n=o(1)$ por $\int F_N=1/N$.

**Consecuencia ya de (8).** Las normas en cada $\ell^r$, $2<r<\infty$ fijo, tienden a infinito. Si quedaran acotadas en una subsucesión, centro y divido el símbolo por una constante fija $M$ suficiente. En (8) pongo $R=1$ y escojo $k$ primos distintos entre $n^{4/k}$ y $2n^{4/k}$, posibles para cada $k$ fijo por el teorema de los números primos. Para $0<4j/k<d$ y $|F|=j$ se tiene
$$
         |B_{q_F}(m_n)|^2\ \longrightarrow\ |w(4j/k)|^2,
$$
pues a lo sumo $\sum_{i\in F}1/p_i=o_k(1)$ de los numeradores no son coprimos. Para $j\ge k/2$ el valor es cero eventualmente. Agrupando (8) por $j$, sus coeficientes en la base de Bernstein son ahora las medias en los $F$ de tamaño $j$ de $|B_{q_F}(m_n)|^2/M^2$. El argumento de §2.2 obliga a que los polinomios límite tiendan a cero en $(0,1)$. Para $0<x<d/4$ sus valores tienden en cambio a $|w(4x)|^2/M^2$ por continuidad y la concentración binomial. Esto es imposible. Este descarte suave vale incluso si el peso se limita a exponentes inferiores a $1/3$.

**Dos intentos de escapar de esa prueba.**

1. En (10) se puede abandonar el peso por tamaño y retener solo los $q$ con un factor primo $>n^\delta$, $\delta>0$ fijo. Si $k$ es suficientemente grande se eliminan todos los $q_F$ no triviales de la prueba con $R=1$, mientras siguen presentes todos los primos de cualquier subfranja en $(\delta,d)$. Para $0<4|F|/k<d$ las medias de muestreo en esos productos tienden ahora a cero, pues todos sus divisores quedan fuera de la selección y la separación de §3 controla el error. Aun de forma exacta, un núcleo $\mathbf1_{\{h=q_0\}}$ con $1\le q_0\le Cn$ tiene norma uno y $B_q=1_{q\mid q_0}$. Para $R=q_0$ y factores primos ajenos, el polinomio de (8) es $(1-z)^k$. Un valor grande en el extremo $j=0$ no se propaga a ningún $j>0$. No se puede invocar el principio de identidad desde ese extremo.
2. En dirección contraria, sea $L_j$ la indicadora de que $q$ tiene al menos $j$ factores distintos en $\mathcal L$. Para $j/k<1/8$ y $n\to\infty$ con $k,j$ fijos,
$$
  \frac1n\sum_{q\le n}V_j(q)L_j(q)=1+o_k(1),\qquad
  \frac1n\sum_{q\le n}L_j(q)\le H^j/j!.
$$
En la primera suma se puede quitar $L_j$. Cada lista contribuye antes de normalizar $\lfloor n/(p_1\cdots p_j)\rfloor$, con error total normalizado $O_k(n^{8j/k-1})$. La suma principal es la probabilidad de no repetir primos con la ley de §2. La segunda estimación usa que cada $q$ contado admite al menos $j!$ listas. Por tanto una condición sobre una proporción ordinaria de denominadores no sustituye al cálculo con $V_j$ uniformemente en $k$. En particular es necesario vigilar las constantes cuando $j$ aumenta.

Los ejemplos distinguen lo que hay que demostrar para pesos dependientes de la factorización. La prueba siguiente se aplica al símbolo real o complejo de cualquier convolución con las hipótesis de §1. El intento del punto 1, con amplitud uno en los $q$ retenidos y $\max(\delta,1/3)<d$, también quedará excluido.

## 4. La cota que falta para obtener una contradicción

Supongo que falla la primera conclusión de (1) para los símbolos ya centrados y normalizados. Hay una subsucesión en la que la suma es $\ge\epsilon>0$. Como $|B_p|\le1$ y la masa recíproca de la franja tiene límite $\log(v/u)$, queda una masa recíproca fija de primos con $|B_p|$ mayor que algún umbral positivo fijo. Entre las cuatro rotaciones por potencias de $i$ hay una que da
$$
                     \operatorname{Re} B_p(m)\ge b>0                  \tag{11}
$$
en una parte de masa recíproca fija, reemplazando el símbolo por su rotación. La elección puede variar con $n$. El número de bloques diádicos $[P,2P)$ que se necesitan es $O(\log n)$, con $n^u/2\le P\le n^v$. La masa en cada uno es $O(1/\log n)$ por la cota de Chebyshev. Los que contienen menos de $\kappa P/\log P$ primos de (11) de la franja aportan en total $O_{u,v}(\kappa)$. Por tanto, para $\kappa>0$ suficientemente pequeño y fijo, en $\gg\log n$ bloques hay al menos $\kappa P/\log P$ primos de (11). Llamo buenos a estos bloques.

Voy a probar que para ciertas constantes $\lambda,c_1>0$, para cada $k\ge1$ fijo y $0\le j\le\lambda k$ entero se tiene en **cada bloque bueno**
$$
                 \sum_{P\le q<2P}V_j(q)|B_q(m)|^2\ge c_1 P.            \tag{12}
$$
El umbral de $n$ puede depender de $k$. Las constantes $\lambda,c_1$ son independientes de $k,j,n$ y del bloque. Como $2P\le n$ eventualmente, sumar (12) en (4) contradice (5).

Para la prueba, escribo
$$
 \delta_r=\frac12-\frac1r,\qquad
 \beta=\min\{1/20,(3-1/u)/4\},\qquad
 \zeta=\beta/5,\qquad
 \gamma=\zeta\delta_r/10 .
$$
En particular $3-\beta-2\gamma>1/u$. La longitud de un promedio de numeradores será $T=\lfloor P^\beta\rfloor$. La norma dual de la onda que se utilizará en §8 contiene el número
$$
          \rho=\left(\int_{\mathbb T}
                  |(1+e(t))/\sqrt 2|^{r'}\,dt\right)^{1/r'}<1 .
$$
La desigualdad es estricta por concavidad de la potencia $r'/2$ y porque el cuadrado de módulo tiene media uno y no es constante. Fijo desde ahora un entero $l\ge6$ suficientemente grande para que $\rho^l<b/(10\sqrt2)$. Pongo
$$
             s=2^l,\quad m_*=3^l,\qquad
             \lambda=\frac{\gamma u}{1000m_*}.                         \tag{13}
$$
No se ajustará $l$ al número de factores auxiliares.

## 5. Promedio de numeradores para módulos arbitrarios

Para cada bloque se puede elegir un primo $\ell\in[P^{1-\gamma},2P^{1-\gamma}]$ tal que, salvo un conjunto $E_0$ de a lo sumo $P^{1-\gamma}$ enteros $q\in[P,2P)$, se cumpla
$$
 (q,\ell)=1,\qquad
 \left|\frac1T\sum_{t=1}^T m\!\left(\frac{t\,\overline{\ell^2}}q\right)
                                - B_q(m)\right|\le P^{-\gamma}.        \tag{14}
$$
La barra en el argumento es la inversa módulo $q$. Se admiten **todos** los $t$, incluidos los no coprimos con $q$. La media objetivo incluye asimismo todos los numeradores.

**Demostración.** En el grupo de residuos módulo $q$, $\|k_q\|_{\ell^{r'}}\le1$ con medida de conteo, evaluando en cero el operador periódico del §2.1 y tomando el supremo en la entrada de norma $r$ uno. El valor $k_q(0)$ es $B_q(m)$ porque $\int m=0$. Considero $T^{-1}\sum_{t\le T}m(ty/q)$ para $y$ unidad. Separo en la expansión por $k_q(a)$ los $a\ne0$ de orden aditivo $d=q/(a,q)\le P^\zeta$. Para cada uno la suma geométrica normalizada cuesta $O(d/T)$, pues $ay/q$ tiene denominador reducido $d$. Hay a lo sumo $\sum_{d\le P^\zeta}d$ de esos elementos y $|k_q(a)|\le1$. Su contribución es $O(P^{3\zeta-\beta})$ para toda unidad.

En las columnas de órdenes $>P^\zeta$ considero la matriz
$$
         L_{h,a}=\frac1T\#\{1\le t\le T:ta=h\bmod q\}.
$$
Cada entrada es $\le 1/d+1/T\ll P^{-\zeta}$ y cada columna suma uno. Cada fila suma a lo sumo
$$
 \frac1T\sum_{t\le T}(t,q)\le\frac1T\sum_{d\mid q} d\lfloor T/d\rfloor
          \le\tau(q)=P^{o(1)},
$$
donde $\tau$ cuenta divisores. Para todo $\epsilon>0$, $a+1\le p^{\epsilon a}$ para todos los exponentes $a\ge0$ si $p$ es suficientemente grande. Los finitos primos menores admiten una constante adicional por primo. Multiplicar da la cota usada para $\tau$. Por Hölder en una fila y luego por la suma de columnas,
$$
 \|L k_q\|_\infty\le P^{-\zeta/r'+o(1)},\qquad
 \|L k_q\|_{r'}^{r'}\le \tau(q)^{r'-1}\|k_q\|_{r'}^{r'}.
$$
Aquí $L$ solo actúa en las columnas conservadas. La segunda cota aplica la desigualdad $|\sum_a L_{h,a}x_a|^{r'}\le(\sum_a L_{h,a})^{r'-1}\sum_a L_{h,a}|x_a|^{r'}$. Por tanto
$$
 \|L k_q\|_2^2\le \|L k_q\|_\infty^{2-r'}\|L k_q\|_{r'}^{r'}
                   \le P^{-2\zeta\delta_r+o(1)} .                      \tag{15}
$$
Por Parseval esta es la cota para la media del cuadrado del módulo de la contribución de orden grande al promediar en todos los $y\bmod q$. Al limitar la suma a unidades sin cambiar el divisor $q$ y añadir los órdenes pequeños, se mantiene esa cota con el $o(1)$ indicado. En efecto $3\zeta-\beta=-2\zeta$.

Hay a lo sumo $P^{1-2\zeta\delta_r+2\gamma+o(1)}$ unidades $y$ donde falla la estimación de (14) con $y$ en lugar de $\overline{\ell^2}$. Cada $y$ tiene a lo sumo $2\tau(q)$ preimágenes por ese mapa en las unidades. Si hay una, las demás se obtienen multiplicando por raíces cuadradas de uno. Por el resto chino y $(x-1,x+1)\mid2$ hay a lo sumo dos por potencia prima impar y cuatro en la parte de dos. Los primos $\ell$ del intervalo indicado son residuos distintos para $P$ grande, y a lo sumo $O(\log P)$ dividen a $q$. Hay $\gg P^{1-\gamma}/\log P$ candidatos por el teorema de los números primos. Así la proporción mala es
$$
       \le P^{-2\zeta\delta_r+3\gamma+o(1)}
                +P^{-1+\gamma+o(1)}=o(P^{-\gamma}).
$$
Sumo en $q$ y elijo un único $\ell$ que no exceda la media de excepciones. Resulta (14) sin hipótesis de primalidad ni de escasez de factores pequeños de $q$. El ahorro de (15) usa $r>2$.

## 6. Criba de varias formas con productos impuestos

Necesitamos que la probabilidad de las esquinas primas tenga una cota inferior de orden correcto incluso al exigir factores en las otras. Detallo la estimación de formas porque una pérdida que creciera con $n$, o una constante que tendiera a cero con $k$, podría inutilizar (12).

Tomo un entero grande $D$ y después un real grande $w$, ambos fijos en función de $l,\gamma,\kappa$. Sean
$$
 \eta=\frac{\gamma}{100(4D+6)},\quad W=\prod_{p\le w}p,\quad z=P^\eta,\quad
 U=\prod_{w<p\le z}(1-1/p),\qquad
 \nu(a)=\frac{1_{\{p\nmid a\ \text{para todos los primos }w<p\le z\}}}{U}.
$$
Sea $M=\lfloor P/(100l(\log P)^2 W\ell)\rfloor=P^{\gamma+o(1)}$. Considero cajas de a lo sumo $3l+1$ variables independientes uniformes en intervalos enteros de longitudes al menos $M$. Sean $L_a$ a lo sumo $m_*$ formas afines enteras de esas variables. Para cada primo $w<p\le z$ y cada primo que se use en (2), supongo que cada forma se distribuye uniformemente módulo $p$ sobre la caja **completa de residuos**, y que cada pareja distinta se distribuye uniformemente sobre pares de residuos. Si $j=0$ solo se requiere lo primero y lo segundo para los primos de la criba. Bastará que los vectores de coeficientes sean no nulos y dos a dos linealmente independientes en esos cuerpos.

Para conjuntos disjuntos $\mathcal A,\mathcal B$ de índices afirmo que
$$
 \mathbb E\prod_{a\in\mathcal A}\nu(L_a)
            \prod_{b\in\mathcal B}V_j(L_b)
       =1+O_l(e^{-D}+1/w)+o_{k,D,w,l,\gamma,u}(1)
                    \quad(0\le j\le \lambda k).                       \tag{16}
$$
El término que tiende a cero es uniforme en las cajas y formas señaladas y en la elección del bloque y del primo $\ell$. La constante del primer error es independiente de $k,j,D,w$ para $D,w$ suficientemente grandes según $l$. En (16) la expresión de divisibilidad en (2) se entiende también para argumentos enteros no positivos.

### 6.1. El modelo modular y los errores de truncamiento

Para un primo $w<p\le z$, en residuos uniformes sea $\alpha_p$ la probabilidad de algún cero entre las formas de $\mathcal A$. Para $a_0=|\mathcal A|$, por las dos primeras desigualdades de inclusión y exclusión,
$$
        a_0/p-\binom{a_0}2/p^2\le\alpha_p\le a_0/p .
$$
En particular
$$
              \prod_{w<p\le z}(1-\alpha_p)
                     =U^{a_0}(1+O_l(1/w)),                             \tag{17}
$$
pues cada cociente local es $1+O_l(p^{-2})$.

Expando los pesos de $\mathcal B$ en listas como en (2). Fijo de momento una asignación de esas listas. Llamo $E$ al suceso de que se cumplan todas las divisibilidades requeridas. Su módulo libre de cuadrados $d$ es el producto de los primos distintos asignados y cumple
$$
    d\le n^{8j|\mathcal B|/k}\le n^{8\lambda m_*}.
$$
En el modelo de variables uniformes e independientes por primo, llamo $\pi_E$ a la probabilidad de $E$. Si todos los primos asignados son distintos también **entre** listas, $\pi_E=1/d$. Una vez impuesto $E$, en cada primo asignado que interviene en la criba, la probabilidad $\alpha'_p$ de algún cero en $\mathcal A$ sigue siendo $\le a_0/p$. Esto se debe a la independencia de dos formas y a la disjunción de los índices. Para los primos no asignados $\alpha'_p=\alpha_p$. La ley condicionada aún es producto por primo. Por tanto
$$
        \prod_{w<p\le z}(1-\alpha'_p)
             = U^{a_0}(1+O_l(1/w)+o_k(1)).                            \tag{18}
$$
En efecto, para $k$ fijo se cambiaron a lo sumo $j m_*$ factores en primos mayores que $n^{4/k}$.

Para trasladar el cálculo a la caja entera sin perder un factor de $\log\log P$, separo la criba en los bloques no vacíos
$$
    \mathcal I_i=\{p>w:z^{2^{-i-1}}<p\le z^{2^{-i}}\},
                       \qquad i=0,1,\ldots .
$$
Hay $O(1+\log\log P)$ índices. En cada bloque $\sum_{p\in\mathcal I_i}1/p$ es acotada por una constante absoluta por la fórmula de Mertens entre una raíz y su cuadrado. Para el suceso de que no haya ningún cero en ese bloque entre las formas de $\mathcal A$, uso la suma de inclusión y exclusión $U_i^+$ truncada en $h_i=2(D+i)$ para mayorar la indicadora $I_i$ y $U_i^-$ truncada en $h_i+1$ para minorarla. Puntualmente
$$
 \prod_i U_i^+-\sum_i(U_i^+-U_i^-)\prod_{a\ne i}U_a^+
       \ \le\ \prod_i I_i\ \le\ \prod_i U_i^+.                         \tag{19}
$$
Se deduce por telescopado de $0\le I_i\le U_i^+$ y de $U_i^-\le I_i$, sin multiplicar minorantes negativos.

En el modelo modular condicionado, para primos asignados todos distintos, $\mathbb E I_i=\prod_{p\in\mathcal I_i}(1-\alpha'_p)$ está separado de cero por una constante de $l$ si $w$ es grande. Esto usa $\alpha'_p\le a_0/p$ y la cota de la suma anterior. Además
$$
 \mathbb E(U_i^+-U_i^-)\le
   \frac{(\sum_{p\in\mathcal I_i}\alpha'_p)^{h_i+1}}{(h_i+1)!}
    \le\frac{C_l^{h_i+1}}{(h_i+1)!}.
$$
Dividiendo por $\mathbb E I_i$ y sumando en $i$ el resultado es $O_l(e^{-D})$ por la cola factorial. Por independencia entre bloques, las dos esperanzas de los extremos de (19) son $\prod_i\mathbb E I_i$ con error relativo $O_l(e^{-D})$. En detalle, el cociente para la cota superior está entre uno y la exponencial de la suma de errores relativos. La razón entre la esperanza de la corrección que se resta y la esperanza de la cota superior es $\sum_i\mathbb E(U_i^+-U_i^-)/\mathbb E U_i^+$, acotada por la misma suma. Multiplico por $\pi_E$ para insertar $1_E$ en ambas cotas.

### 6.2. Caja, colisiones y normalización

Cada producto de primos de la criba que aparece al desarrollar (19) es a lo sumo
$$
       z^{\sum_{i\ge0}2^{-i}(2(D+i)+1)}=P^{\eta(4D+6)}=:Z.
$$
En cada uno de los productos de (19) cada subconjunto de primos ocurre a lo sumo una vez, y se recupera del entero libre de cuadrados correspondiente. Por tanto, contando también la suma de correcciones, hay $O((1+\log\log P)Z)$ términos con multiplicidad. Cada término multiplicado por $1_E$ se evalúa módulo un entero a lo sumo $dZ$, tomando el mínimo común múltiplo si hay solapamiento. La variación total de las variables de la caja reducidas a ese módulo respecto de las uniformes es $O_l(dZ/M)$ por el redondeo de cada intervalo. Se cuenta en las variables antes de aplicar las formas. El resto chino identifica la media modular con la del modelo. Los coeficientes de las formas no agrandan el error.

Hay a lo sumo $n^{8\lambda m_*}$ asignaciones de listas, y $H^{-j|\mathcal B|}=O_k(1)$. Por Mertens $U^{-a_0}=P^{o(1)}$ para los parámetros fijos. Al sumar todos los errores de caja ya normalizados, el coste es
$$
  \ll_{k,l} P^{o(1)} n^{16\lambda m_*} Z^2/M
      \le P^{-\gamma+16\lambda m_*/u+2\eta(4D+6)+o(1)}=o(1).           \tag{20}
$$
Se usó $P\ge n^u/2$ y (13). Este cálculo también cubre las listas repetidas entre formas. Para ellas basta incluso omitir toda la criba en la cota superior, manteniendo el factor $U^{-a_0}$.

En efecto, si un mismo primo se exige en dos o más formas distintas, su probabilidad local en $\pi_E$ es $\le p^{-2}$ por la independencia de una pareja. Para un primo usado una vez la probabilidad es $1/p$. Agrupando por la partición de las casillas de las listas según la igualdad de los primos y permitiendo a continuación coincidencias al sumar las cotas, la contribución modular de todas las particiones con alguna repetición es
$$
       O_{k,l}\left(U^{-a_0}\sum_{p>n^{4/k}}p^{-2}\right)=o_k(1).
$$
Los grupos unitarios cuestan $H$ cada uno, los grupos de tamaño mayor a lo sumo la suma de cuadrados inversos y hay un número fijo de particiones para cada $k$. En las asignaciones sin coincidencias, la suma de los pesos $H^{-j|\mathcal B|}/d$ es $1+o_k(1)$ por la probabilidad de no repetir primos en $j|\mathcal B|$ extracciones independientes. Usando (18)–(20) se obtiene (16). Los productos vacíos se interpretan con valor uno.

## 7. El cubo con pesos y la distribución de una esquina

Pongo $\sigma_\omega=(-1)^{\sum_{i=1}^{l-1}\omega_i\omega_{i+1}}$ para $\omega\in\{0,1\}^l$, $S=\{\sigma_\omega=1\}$ y $A=\{\sigma_\omega=-1\}$. Se tiene $|S|\ge s/3$ como se verifica en §8. Del conjunto de primos de (11) de un bloque bueno retiro los que disten menos de $P/(10(\log P)^2)$ de uno de los extremos. Quedan al menos $\kappa P/(2\log P)$ para $P$ grande. Elijo una clase reducida $c\bmod W$ con al menos $\kappa P/(2\varphi(W)\log P)$ de ellos y llamo $\mathcal P'$ al conjunto retenido en esa clase. Escribo $f=1_{\mathcal P'}/U$, de modo que $0\le f\le\nu$.

Sean $h$ uniforme en el intervalo entero dado por $P\le c+Wh<2P-lW\ell M$ y $x_i^a$, $1\le i\le l$, $a=0,1,2$, uniformes independientes entre $1$ y $M$, independientes también de $h$. Escribo
$$
            L_\omega=c+W\left(h+\ell\sum_{i=1}^l x_i^{\omega_i}\right)
                          \qquad(\omega\in\{0,1,2\}^l).
$$
Todas las formas toman valores en $[P,2P)$. Para cada elección fija de las $x$, al variar $h$ cada forma recorre todos los candidatos de $\mathcal P'$ exactamente una vez por candidato. El intervalo de $h$ tiene longitud $\sim P/W$. Así
$$
                \mathbb E f(L_0)\ge c_2\kappa\eta,                    \tag{21}
$$
con $c_2>0$ absoluto, pues $U=(W/\varphi(W))\prod_{p\le z}(1-1/p)\ll W/(\varphi(W)\eta\log P)$.

Para cada pareja distinta de formas, la columna de $h$ y otra variable que aparece en solo una de ellas dan determinante $\pm W^2\ell$. Es invertible en todos los primos de la criba, que son $>w$ y $<\ell$. Cuando $j\ge1$ se tiene $1/k\le\lambda$ y los primos de $\mathcal L$ están también entre $w$ y $\ell$ para $n$ suficientemente grande en función de $k$, ya que $n^{8/k}\le n^{8\lambda}$ y $8\lambda/u<1-\gamma$. Por tanto rige (16) para cualquier elección de las formas indicadas y pesos distintos por índice.

### 7.1. Cota inferior sin pérdida al crecer el número de factores

La cantidad que interesa es
$$
      X=\prod_{\omega\in S} f(L_\omega)
                    \prod_{\omega\in A} V_j(L_\omega).
$$
Probaré que se pueden fijar $D,w$ de manera que
$$
                        \mathbb E X\ge c_3>0                            \tag{22}
$$
con $c_3$ independiente de $k,j$.

Sea $\Delta$ una cota para los errores absolutos en (16), también para todos los subconjuntos de índices. Podemos suponer $\Delta\le1$. Para una esquina distinguida del cubo binario, que por permutación de las variables se puede tomar igual a cero, sea $g=\nu$ o $V_j$. Para cualesquiera pesos $g_\omega=f$ o $V_j$ en un subconjunto $B$ de las demás esquinas, vale
$$
   \left|\mathbb E\big(g(L_0)-1\big)\prod_{\omega\in B}g_\omega(L_\omega)\right|
                       \le C_l\Delta^{1/s}.                            \tag{23}
$$
Explico el argumento de duplicación. En el paso $i$ se separan los factores de índices con un uno en la posición $i$, de producto $D_1\ge0$ independiente de $x_i^0$, y queda un producto $D_0$ con las copias del factor centrado. Por Cauchy,
$$
 |\mathbb E D_1D_0|^2
       \le(\mathbb E D_1)\mathbb E\left[D_1|\mathbb E_{x_i^0}D_0|^2\right]
       \le 2\mathbb E\left[D'_1|\mathbb E_{x_i^0}D_0|^2\right].
$$
En $D'_1$ se mayoran por $\nu$ los $f$ que queden en $D_1$ y se conservan los demás factores. La media de esa mayorante cuesta $\le2$ por (16), sin condicionar $h$. Se abre el cuadrado con $x_i^0,x_i^2$ como copias independientes. Los índices con un uno en la posición $i$ quedan una sola vez. Los que llevan cero se duplican con cero y dos. Nunca se repite índice, pues cambiar doses por ceros recupera el índice inicial y las distintas copias de ese índice se distinguen en alguna posición. Los factores centrados solo tienen ceros y doses en las coordenadas tratadas. Después de $l$ pasos, cada $f$ se ha mayorado porque su índice original tenía algún uno. Los $s$ factores centrados están en $\{0,2\}^l$. Al desarrollarlos, (16) controla cada uno de los $2^s$ términos y los términos constantes se cancelan. Extraer las raíces en Cauchy da (23).

En el cubo completo de $f$,
$$
 \mathbb E\prod_{\omega\in\{0,1\}^l}f(L_\omega)
                           \ge(\mathbb E f(L_0))^s .
$$
En efecto, con $h$ fijo, la última pareja independiente da el cuadrado de la media del producto en una copia de la última variable, condicionando las demás. Por Jensen se minora al promediar las otras variables por el cuadrado de la media conjunta del cubo de dimensión $l-1$ con una variable común. Se aplica inducción con esa variable fija, Jensen en ella y al final Jensen en $h$. Para una dirección se parte de la igualdad con $h$ fijo.

Retiro uno por uno los $f$ de $A$, mayorándolos primero por $\nu$ y sustituyendo después $\nu$ por uno mediante (23). La media sin ellos es al menos la del cubo completo menos $O_l(\Delta^{1/s})$. Inserto ahora $V_j$ en esas mismas esquinas una por una por (23). En conclusión
$$
             \mathbb E X\ge (c_2\kappa\eta)^s-O_l(\Delta^{1/s}).
$$
Elijo $D$ suficientemente grande y $w\ge e^D$ suficientemente grande. Es posible hacer el error menor que la mitad del término principal para $n$ grande en función de $k$, porque en (16) la parte fija del error es $O_l(e^{-D})$ y $\eta=\gamma/(100(4D+6))$. Queda (22), por ejemplo con $c_3=(c_2\kappa\eta)^s/2$. Este es el punto donde importa la precisión fija de la criba. No se ha dejado a $D$ crecer con $P$.

### 7.2. Cota marginal en las esquinas

Para cualquier $E\subseteq[P,2P)\cap\mathbb Z$ y $\omega_0$ binaria se tiene, para $n$ suficientemente grande,
$$
 \mathbb E X1_{\{L_{\omega_0}\in E\}}
 \le \frac{4W}P
 \begin{cases}
     \displaystyle\sum_{q\in E} V_j(q), &\omega_0\in A,\\[4pt]
     |E|/U, &\omega_0\in S .
 \end{cases}                                                          \tag{24}
$$
Para demostrarlo, fijo las $x$ y el valor $q$ de la esquina. Hay a lo sumo un $h$ posible y cuesta $\le2W/P$. Al sumar en $q$ ignoro la restricción de su existencia, usando las formas restantes
$$
         q+W\ell\sum_i(x_i^{\omega_i}-x_i^{(\omega_0)_i})
                      \qquad (\omega\ne\omega_0).
$$
Intercambiando los nombres de las variables se puede poner $\omega_0=0$. Los soportes de las sumas de diferencias son entonces subconjuntos distintos no vacíos de $\{1,\ldots,l\}$. Dos vectores de indicadores de tales subconjuntos son linealmente independientes sobre todo cuerpo, porque ser proporcionales exigiría soportes iguales. El factor $W\ell$ es invertible en todos los primos requeridos. Así (16), tras reemplazar $f$ por $\nu$, da una cota dos para la esperanza en las $x$ del producto restante, uniforme en $q$. La esquina fijada aporta $V_j(q)$ o a lo sumo $1/U$, como indica (24). Es una cota de la esperanza conjunta, sin suponer independencia después de exigir primalidad en $S$.

Para usar (14) quito las realizaciones con alguna esquina en $E_0$. Por (24) el coste en $\mathbb E X$ es $o_k(1)$, pues $U^{-1}=O_{D,w,\gamma}(\log P)$ y $V_j(q)=O_k(1)$ en el bloque. Quito asimismo las que tengan, con $b_i=x_i^1-x_i^0$,
$$
     \sum_i d_i b_i=0,\qquad
       d\in\mathbb Z^l,\quad 0<\|d\|_\infty\le P^{\gamma/(4l)} .         \tag{25}
$$
La probabilidad ordinaria es $O_l(P^{\gamma/4}/M)$, fijando todas las variables menos una con coeficiente no nulo para cada relación. Como $X\le U^{-s}O_k(1)$, el coste en (22) también es $o_k(1)$.

## 8. Ondas sobre el cubo y conclusión de la prueba

Si (12) fallara con un $c_1$ suficientemente pequeño, tomo el conjunto
$$
                     E_1=\{P\le q<2P: |B_q(m)|>b/8\}.
$$
Se tendría $\sum_{q\in E_1}V_j(q)<64c_1 P/b^2$. Por (24) el coste en (22) de quitar todos los cubos con alguna esquina de $A$ en $E_1$ sería $\le256sWc_1/b^2$. Fijo por ejemplo $c_1=c_3 b^2/(1024sW)$. Tras las pérdidas del final de §7.2 queda una elección con $X>0$. Escribo
$$
    q=L_0,\qquad q_\omega=L_\omega=q+W\ell\sum_i b_i\omega_i
                                 \qquad(\omega\in\{0,1\}^l).
$$
En $S$ cada $q_\omega$ es primo con $\operatorname{Re} B_{q_\omega}(m)\ge b$. En $A$ se tiene $|B_{q_\omega}(m)|\le b/8$. No hace falta exigir que los denominadores en $A$ sean compuestos ni que las fracciones estén reducidas. Para $j>0$, la condición $X>0$ sí impone los $j$ factores distintos de (2) en cada una de esas esquinas. Todas las esquinas cumplen (14).

Sea $a$ una inversa de $q$ módulo $\ell^2$. Para $1\le t\le T$ pongo
$$
   \xi=-ta/\ell^2,\qquad
   \xi_i=t a^2W b_i/\ell,\qquad
   \xi_\omega=\xi+\sum_i\omega_i\xi_i.
$$
Para cada $q_\omega$ la inversa módulo $\ell^2$ es $a-\ell a^2 W\sum_i b_i\omega_i$, como se comprueba por multiplicación. Así, escribiendo $a_\omega\equiv t\,\overline{\ell^2}\bmod q_\omega$, se cumple
$$
               \frac{a_\omega}{q_\omega}
                  \equiv \xi_\omega+\frac{t}{q_\omega\ell^2}\pmod1.     \tag{26}
$$
En efecto, $(a_\omega\ell^2-t)/q_\omega$ es entero y congruente con $-t/q_\omega$ módulo $\ell^2$. Este cálculo no usa que $t$ sea unidad. El error angular es $O(P^{-3+\beta+2\gamma})=o(1/n)$ por $P\ge n^u/2$ y §4.

Se tiene $\|m'\|_\infty\ll_C n$. Para verlo, multiplico el polinomio de Laurent por la potencia $B=\lceil Cn\rceil$ de la variable en el círculo. El polinomio obtenido tiene grado $\le2B$ y módulo $\le\max(1,|z|^{2B})$ por el principio del máximo dentro del disco y por el mismo principio aplicado al polinomio recíproco fuera. En un círculo de radio $1/(2B)$ alrededor de cualquier punto de módulo uno queda acotado por $e$. La estimación de la derivada de Cauchy, retirando la potencia y derivando la parametrización del círculo, da la cota. Se sigue de (14) y (26) que
$$
 \frac1T\sum_{t=1}^T \operatorname{Re}\sum_\omega
                   \sigma_\omega m(\xi_\omega)
     \ \ge\ b|S|-\frac b8(s-|S|)-o_l(1).                              \tag{27}
$$

Para verificar la proporción de signos y probar el contraste, tomo el polinomio de Rudin y Shapiro
$$
            R_l(z)=\sum_{\omega\in\{0,1\}^l}\sigma_\omega z^\omega .
$$
Partiendo de $(R_0,D_0)=(1,1)$, la recurrencia $(R_i,D_i)=(R_{i-1}+z_iD_{i-1},R_{i-1}-z_iD_{i-1})$ da esos signos, porque el segundo polinomio cambia el signo del primero cuando el último bit es uno. En el toro la suma de cuadrados de módulos del par se duplica en cada paso. Por tanto $|R_l|\le\sqrt{2s}$ y $\big|2|S|-s\big|\le\sqrt{2s}$ por evaluación en unos. En particular $|S|\ge s/3$ para el $l$ elegido. Elijo **un único** $t$ que alcance la media de (27). Para todo $n$ suficientemente grande en función de $k$ se tiene
$$
           \operatorname{Re}\sum_\omega \sigma_\omega m(\xi_\omega)
                                   \ge bs/6 .                          \tag{28}
$$

En el grupo cíclico de orden $\ell^2$, con medida de probabilidad, escribo $z_i=e(\xi_i x)$ y
$$
   f_*(x)=e(\xi x)R_l(z)/\sqrt{2s},\qquad
   Y(x)=e(\xi x)\prod_{i=1}^l(1+z_i)/\sqrt s .
$$
La entrada satisface $|f_*|\le1$. Para cualquier vector entero fijo no nulo $d$, la combinación $\sum_i d_i \xi_i$ no es entera eventualmente. En efecto $t<\ell$, $a,W$ son unidades módulo $\ell$ y $0<|\sum_i d_i b_i|\le O_d(M)<\ell$ por la exclusión de (25). Por ortogonalidad en el grupo cíclico, los $z_i$ tienden conjuntamente a la medida de Haar producto en el toro de dimensión $l$, pues esto vale para cada monomio fijo y se aproxima uniformemente cualquier función continua por polinomios trigonométricos. Esta convergencia es uniforme entre las elecciones admisibles para $l$ fijo. En particular $\|Y\|_{r'}\to\rho^l$ y para $n$ grande las $s$ frecuencias $\xi_\omega$ son distintas módulo uno. No se precisa independencia de la portadora $e(\xi x)$.

Sea $T_*$ el operador periódico de §2.1 para $Q=\ell^2$. La ortogonalidad da exactamente
$$
  \frac{b}{6\sqrt2}\le
  \operatorname{Re}\mathbb E_x\overline{Y(x)}\,T_* f_*(x)
       =\frac{\operatorname{Re}\sum_\omega\sigma_\omega m(\xi_\omega)}
                    {s\sqrt2}
       \le \|Y\|_{r'}\|T_* f_*\|_r
       \le \rho^l+o(1).                                                \tag{29}
$$
Esto contradice $\rho^l<b/(10\sqrt2)$. Por consiguiente (12) es necesaria en todo bloque bueno. La demostración fue uniforme para cada $k$ fijo y para sus finitos $j$ admisibles. Las constantes de (12) se fijaron antes de $k$. Por (4) y los $\gg\log n$ bloques disjuntos, en la subsucesión de §4 habría $a_{n,k,j}\ge c_0>0$ para todo $0\le j\le\lambda k$ y $n$ suficientemente grande en función de $k$, con $c_0$ fijo. Es la imposibilidad de (5). Queda probado (1).

## 9. Qué queda excluido y qué sigue abierto

Con $1/3<u<v\le d<1/2$, el ensayo de (10) admite también una tabla arbitraria de pesos complejos acotados, uno por fracción reducida prima o compuesta, aun con los anchos variables allí indicados. Si la suma de cuadrados de módulos de los pesos de las fracciones de denominador primo de la franja, multiplicados cada uno por $1/p^2$, tiene límite inferior positivo, las normas de convolución divergen para todo $r>2$ fijo. En efecto, por la separación usada en §3 el error de todos los centros es $o(1)$ uniforme y $\int |m_n|^2\ll n^{2d}/N_*=o(1)$ por el control de máximo e integral de los módulos. El segundo resultado de (1) contradice una subsucesión de normas acotadas. Esto cubre tanto tablas con todos los compuestos como tablas que dependen de sus factores primos, y también selecciones escasas. Si se ensayan picos más anchos, donde esa estimación del error deja de ser pequeña, (1) sigue rigiendo para el **símbolo efectivo** de soporte temporal $O(n)$ y norma acotada.

El requisito $r>2$ no se puede suprimir. Con peso uno en todos los centros de (10), las normas en $\ell^2$ son a lo sumo $1+o(1)$ por Parseval y la separación, mientras $B_p(m_n)=1+o(1)$ en cualquier franja fija de primos dentro de $(1/3,d)$. Para la norma en $\ell^\infty$ basta la fórmula de divisibilidad. El operador tiene norma $\|K\|_1$ y cada $h\ne0$ de módulo $\le Cn$ admite a lo sumo dos divisores primos de la franja para $n$ grande, así que la primera suma de (1) es $\le 2n^{-u}\|K\|_1$. Se repite para el producto con el adjunto.

El argumento no estima el máximo de la energía de las salidas **solo para entradas de módulo acotado** sobre conjuntos pequeños, ni el mínimo sobre mitades elegidas después de observar la señal en [B-273](../energia_breve/alcance.md). En particular, el uso de una función tensorial y su pareja de Hölder en §2, normalizadas en exponentes conjugados, no se justifica a partir del control sobre entradas acotadas de B-270 (17). Tampoco es lícito inferir nada sobre la ubicación de las incidencias de una clase por primo de los cubos de frecuencias usados aquí.

### 9.1. La integrabilidad uniforme en todos los grupos cíclicos no implica (5)

Doy una prueba de tensión en los grupos finitos. Importa que las tablas de todos los grupos sean compatibles y que las medias se anulen **exactamente** por encima del corte. Fijo $1/e<u<v<d<1/2$ y una función Lipschitz $F:[0,\infty)\to[0,1]$ igual a uno en $[u,v]$ y cero en $[d,\infty)$. Para $q\ge1$ sea $b_q=F(\log q/\log n)$. Defino una función en $\mathbb Q/\mathbb Z$ por su valor en las fracciones reducidas,
$$
       m^\circ(a/q)=\frac{1}{\varphi(q)}
                  \sum_{h\mid q}\mu(q/h)\,h b_h,\qquad (a,q)=1,        \tag{30}
$$
con la función de Möbius $\mu$, incluida la fracción de denominador uno. Agrupando por denominador reducido e invirtiendo por Möbius,
$$
                  \frac1q\sum_{a=0}^{q-1}m^\circ(a/q)=b_q.             \tag{31}
$$
Como referencia para el contraste se usa la media límite cero cuando $q\to\infty$ con $n$ fijo. No se asigna a esta tabla una integral en el círculo.

La modificación por Möbius satisface
$$
             \sup_{q\ge1,\,(a,q)=1}|m^\circ(a/q)-b_q|=o(1).            \tag{32}
$$
Para $q\le n$, por $\sum_{h\mid q}\mu(q/h)h=\varphi(q)$ y la condición Lipschitz, la diferencia es a lo sumo
$$
  \frac{\operatorname{Lip}(F)}{\log n}\frac q{\varphi(q)}
                \sum_{c\mid q}|\mu(c)|\frac{\log c}{c}
   =\frac{\operatorname{Lip}(F)}{\log n}\frac q{\varphi(q)}
                \prod_{p\mid q}(1+1/p)\sum_{p\mid q}\frac{\log p}{p+1}.
$$
Cada uno de los tres factores aritméticos es $O(\log\log n)$, separando en $p\le(\log n)^2$ y mayores. Para los pequeños se usan Mertens y $\sum_{p\le y}(\log p)/p=O(\log y)$ por suma parcial y Chebyshev. Para los grandes $\sum_{p\mid q,\ p>(\log n)^2}(\log p)/p\le1/\log n$. Para $q>n$ se tiene $b_q=0$ y $|m^\circ(a/q)|\le n^d\tau(q)/\varphi(q)=o(1)$ uniformemente, pues $q/\varphi(q)\le\tau(q)=q^{o(1)}$. Esto prueba (32).

En cada grupo cíclico $G=\mathbb Z/Q\mathbb Z$ doy al multiplicador $T^\circ$ el símbolo $m^\circ(a/Q)$, reduciendo la fracción. Para todo $Q$ uso normas de probabilidad. Para los operadores así definidos se cumple
$$
 \lim_{h\downarrow0}\limsup_{n\to\infty}
    \sup_{Q\ge1,\ |f|\le1,\ E\subseteq G,\ |E|\le hQ}
                    \|1_E T^\circ f\|_2=0 .                           \tag{33}
$$
Para demostrarlo, el multiplicador que en cada carácter de orden $q$ vale $q^{-a/\log n}$, con $a\ge0$, tiene norma a lo sumo uno en $\ell^\infty$. Por el resto chino es producto de los multiplicadores en las potencias primas de $Q$. Para $p^m\parallel Q$ y orden local $p^i$ su valor es $r_0^i$, con $r_0=p^{-a/\log n}$. Vale
$$
               r_0^i=r_0^m+\sum_{j=0}^{m-1}
                           (r_0^j-r_0^{j+1})1_{\{i\le j\}} .
$$
El último indicador es la proyección que promedia las traslaciones por múltiplos de $p^j$. La fórmula es una combinación convexa de contracciones. El producto actúa por esas contracciones en coordenadas sucesivas.

La función $F(-\log x)$, prolongada con cero en $x=0$, es continua en $[0,1]$. Para cada $\epsilon>0$ tomo un polinomio que la aproxime uniformemente con error $\le\epsilon$. Evaluado en $q^{-1/\log n}$ da un multiplicador de norma $\ell^\infty$ a lo sumo la suma $C_\epsilon$ de módulos de sus coeficientes. Por (32) y Parseval, difiere de $T^\circ$ en norma de operador de exponente dos a lo sumo $\epsilon+o(1)$, uniformemente en $Q$. La norma de (33) es así $\le C_\epsilon\sqrt h+\epsilon+o(1)$. Tomando los límites y luego $\epsilon\downarrow0$ se obtiene (33).

En cambio, al formar (3) con $B_q$ sustituido por la media exacta (31), los coeficientes son cero para $j\ge k/2$ y están separados de cero para **todo** $0\le j/k\le(v-u)/16$. Basta restringir a $n^u<R\le n^{(u+v)/2}$, pues entonces $R p_1\cdots p_j\in(n^u,n^v]$. La contribución es $(v-u)/2+o_k(1)$ por la probabilidad de no repetir primos. Falla por tanto la conclusión de (5) aunque se tengan (31) y (33) a la vez en una misma tabla. Si se quiere máximo del símbolo a lo sumo uno, se divide por $1+o(1)$ mediante (32), preservando la anulación exacta y la separación. En contraste con §2, estos valores solo se han definido sobre las fracciones. Para cada $n$ suficientemente grande no pueden ser los de un polinomio trigonométrico continuo, pues tienden a cero en toda sucesión de denominadores reducidos tendentes a infinito, pero no son idénticamente nulos.

**Primera cuestión pendiente.** Buscar una cota para entradas acotadas con el símbolo efectivo de (10), perfil Lipschitz igual a uno en una franja interior y radio $o(n)$. Para que este paso sirva hay que controlar a la vez las frecuencias próximas a cada centro y la acción sobre entradas en el intervalo largo. El ejemplo (30)–(33) descarta trasladar (5) a la hipótesis débil mediante las solas medias en múltiplos y la integrabilidad uniforme en grupos cíclicos. Queda abierta la posibilidad de explotar la duración del núcleo y la continuidad del símbolo.


## 10. Procedencia, controles y relevo

La [ficha B-278](../../../docs/research/priority-state.json) quedó asignada en la copia indicada al principio. Cotejé por `git show` la reserva, la copia y `main` en `74bde72fa0bc487a77a1fa42613e7a486b6c45a9`, versiones 97/13/186. La ficha y las fuentes coinciden. No había remoto. Huellas SHA-256 de las seis entradas de la ficha, tres informes adicionales y los cuatro controles de antecedentes.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
75d114106043c1d71acabbdbf0a05fabc5760d8e31f7e3ba58d8568e16ce9219  research/packets/ventanas_farey/alcance.md
d896a1193d93a847a381879f6c5911d661689fcda05040e668fb1c03628dbe98  research/reviews/lectura_ventanas/informe.md
5c9108a1a6b0245bd0b8b47778ab1518462b06ba17d8d4083a11ed727b0984a4  research/packets/energia_breve/alcance.md
c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2  research/packets/signos_primos/informe.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
ce84edb4d1776f3ca590d52848c2c8b42ebaf87ef2fa2065c15166713ebafdb5  research/packets/ventanas_farey/informe.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
50e40dfc0bbec03c3ec3a622215d940d9666e0f7c81215ea718becf15811501b  research/packets/ventanas_farey/verificar.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe  research/packets/signos_primos/verificar.py
~~~

El orquestador desarrolló [B-270](../multiplicador_primos/informe.md), [B-273](../energia_breve/informe.md) y [B-274](../ventanas_farey/informe.md). De ahí vienen la pregunta, el argumento por duplicación de variables y las frecuencias afines módulo el cuadrado de un primo. El polinomio de prueba procede de las discusiones con [B-272](../signos_primos/informe.md). Leí completos los informes de B-270 y B-274 y el [dictamen sobre B-274](../../reviews/lectura_ventanas/informe.md), incluidos los anexos, y parcialmente B-273 y B-272, en particular la criba del §3 de B-273 y el alcance de las obstrucciones en B-272. El anexo B del dictamen motivó promediar los numeradores compuestos. El §5 da una prueba distinta para la media completa. Ninguno de los anexos ni las partes no leídas se usan como teoremas. Las entradas clásicas, en particular Mertens, el recuento en un intervalo de razón dos por el teorema de los números primos, la aproximación polinómica y la continuación analítica, se usan en las formas indicadas en el texto. La idea de aproximar por polinomios en §9.1 surgió también independientemente en la investigación coordinada por el orquestador.

El [control](verificar.py), SHA-256 `8036632c00a5beb36560d046b8242171ed4df13dabf4109654c8c10f7ce87dc9`, trabaja con enteros, pares de enteros para las partes real e imaginaria y fracciones racionales.

* En 20 contracciones de (6) con $r=4$ comprueba las órbitas de los grupos lineales, la fórmula compleja de (7) ajustada a las dos partes finitas y la igualdad de las evaluaciones por retardos y por inclusión y exclusión sobre frecuencias. De los 112 patrones, en 46 cambia la media si se ignora la exclusión del par nulo. El mutante introduce precisamente esa sustitución como igualdad exacta, manteniendo el cálculo independiente por retardos. Las salidas son numeradores tras usar un mismo denominador.
* Los 14 ensayos de (4) incluyen 5316 listas con su factor común, 818 con coincidencia de factores. Para (15) se usan entradas de valores cúbicos en 2712 ensayos con $r=4$. En 426 matrices llega al cero una columna de orden grande por un dilatador no invertible. El máximo de preimágenes de la inversa del cuadrado en la malla es ocho.
* Se comprueba (19) en 4394 casos. En 214 de ellos falla la minoración por el producto de los truncamientos inferiores. Hay además 75 recuentos de pares de formas, con 17 bases condicionadas. En ocho sistemas la probabilidad de anulación conjunta excede la extrapolación por independencia de todas las formas.
* El cubo con $q=1521031$, $\ell=1009$, $W=6$ y pasos $(2,9,38)$ tiene seis esquinas positivas primas y dos negativas de denominadores $1805569$ y $1587625$, múltiplos de $23\cdot29$ y $5\cdot13$. Se verifican 240 identidades de (26), incluidas diez fracciones no reducidas. En 250 grupos se reconstruye (31) desde (30). Por encima o en el corte, en 232 grupos dar a la fracción reducida directamente el valor objetivo de la media produce una media no nula.

Los cálculos son contrastes de identidades finitas. No certifican el intercambio de límites, la criba asintótica ni la conclusión de (1). Se usó Python 3.12.14. Los cinco programas dieron, por orden, códigos 0, 10, 0, 10 cada uno, sin diagnóstico en la salida de error y con salidas idénticas entre intérpretes para cada modo. Una serie con límites de ocho segundos y 2 000 000 000 bytes por ejecución tardó menos de un segundo por modo y el máximo de memoria residente de los hijos quedó por debajo de 20 MiB. Comandos desde la raíz de la copia.

~~~sh
for nombre in todos_denominadores multiplicador_primos ventanas_farey energia_breve signos_primos
do
    p=research/packets/$nombre/verificar.py
    python3 "$p"
    python3 "$p" --self-test
    python3 -O "$p"
    python3 -O "$p" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/todos_denominadores --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
~~~

~~~text
CONTROL_OK tensor 20 112 46 pesos 14 5316 818 dilataciones 2712 426 8 criba 4394 214 75 17 8 cubo 2 240 10 Möbius 250 238 232
VIOLATION: par nulo 1 (2, 3) (609792, 435456) (302688, 433728)
~~~

La puerta del paquete pasó sin errores ni advertencias, sin recibo y sin manifiesto de constantes. El control local y el de diferencias pasaron.

Para la revisión independiente son críticos los pasos (8)–(9) con la norma compleja, la uniformidad en $k$ de las constantes de (12), (16) con factores repetidos y solapamientos, (24) después de fijar una esquina y la prueba periódica de (29). El modelo (30)–(33) es independiente de la demostración de (1). Sin red, servicios ni Lean en esta producción.
