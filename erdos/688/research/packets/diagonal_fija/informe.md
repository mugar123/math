# B-301 · Los sectores de las clases y las formas sobre sondas separadas

Codex, producción independiente `diagonal_fija`, lote 178, 27 de diciembre de 2026 UTC. Base de reserva `6426c586f338e5d532326663be0737af8c56813f`, copia `333094fbeb52492fb463ad2f8e1df6ebc5583e91`, versiones 111/13/228. Clave `bd127aa71cabaca608edff32271f77e34c00e826a5b4ff1801e9e26876dbcb33`. Prueba escrita de autor y comprobaciones finitas. Pendiente de lectura independiente.

## 1. Pregunta y resultados

Estudio la cuota del §9.2 de [B-296](../cuentas_signo/informe.md). Para obligar a perder una proporción fija por encima de $1/e$ bastaría que, al elegir primero las clases bajas con pérdida pequeña, en una masa recíproca fija de módulos altos **cada** fila admitiese una parte baja y una consulta previa para las que una fracción positiva de las formas tuviese un subespacio positivo de dimensión proporcional. El primer ensayo fue evaluar la forma en vectores de la propia fila con separación $2K/k$ y conservar las dos fases de las clases. La posible falsación era que casi todas las evaluaciones individuales fuesen grandes con muy pocos sitios ocupados. Mi criterio de parada parcial era eliminar una de las hipótesis de la prueba de subespacios o distinguir mediante clases reales la prueba diagonal y la de la forma completa.

**Lo que se consigue.**

* Si la pérdida inferior tiende a cero, en (3) se impide que una masa fija de parejas de clases simultáneas tenga su representante en un intervalo de longitud $2n^{0{,}660}$, incluso con una misma dilatación entera no nula y una traslación de altura polinómica. Se puede elegir el intervalo después de ver las clases. La prueba usa el determinante de [B-253](../copias_filas/informe.md) con dos series de copias superpuestas. El coste de los puntos excepcionales se divide por la longitud de una serie.
* Como consecuencia, si la pérdida inferior tiende a cero, los cuatro sectores de la segunda entrada de la fórmula (17) de B-296 tienen el peso y el primer momento del arco uniforme en media cuadrática sobre los modos, salvo una masa recíproca decreciente de módulos. En (12) se puede **eliminar toda la segunda entrada**, incluido su selector de sector, y usar una progresión afín de modos con pesos constantes. El error tiende a cero con la escala fija, incluso en la suma de cuadrados de las diagonales contadas una sola vez. Esto vale para las clases de B-296 sin desplazarlas.
* En (15) se conserva el signo de las cuaternas sobre la proyección que retira los sitios ocupados, **a escala fija**. En (17) se pueden retirar a la vez los seis pares con representante chino corto sin perder el signo medio. Para dos intervalos de consulta esto vale en las ternas positivas originales, en cada módulo y con las fases intactas. En (18) y (19) se controla la forma completa sobre subespacios generados por sondas de la fila. Se obtiene un criterio escalar que solo consulta la primera entrada en (20). La construcción del §7 muestra por qué la prueba por valores individuales grandes, sin el otro control de (18), falla incluso en filas reales de varios módulos predeterminados y con ambas mitades a la vez.
* Con un reparto disjunto de los sitios entre los primos que los visitan se obtiene una prueba distinta con valores individuales en §8.3. La cota (21) permite pasar de una lista de diagonales al intervalo real. En esta versión los numeradores largos conservan la propiedad de divisor único mediante una aproximación simultánea de los dos pasos y la salida.

No he demostrado la cuota para cada fila en una masa fija de módulos. El criterio escalar suficiente sigue abierto y el ejemplo tiene masa recíproca decreciente. No hay mejora de $1/e$.

### Notación

Tomo las franjas completas de primos
\[
 P=(n^u,n^v],\quad Q=(n^a,n^b],\qquad (u,v,a,b)=(368,369,633,634)/1000.
\]
Se divide $P$ en el exponente $(u+v)/2$, incluyendo la frontera en la parte inferior. Llamo $A,B$ a las partes en cualquiera de los dos órdenes. Para cada $p\in P$ se elige una clase $a_p$ y $X_p(x)=1_{x\equiv a_p\bmod p}$. Con $I=[1,n]\cap\mathbb Z$ escribo
\[
 D_C=\sum_{p\in C}X_p,\quad U_C=1_{D_C>0},\quad
 w_C=\frac1n\sum_{x\in I}(D_C-U_C)(x),\quad s_C=\sum_{p\in C}1/p .
\]
Si hace falta se añaden clases altas $b_q$ con las mismas convenciones. Para $q\in Q$, $K=n/q$ real y $z\in\mathbb F_q$ pongo
\[
 I_{qz}=\{x\in I:x\equiv z\bmod q\},\quad
 T_q f(z)=K^{-1}\sum_{x\in I_{qz}} f(x),\qquad L_C(z)=T_q U_C(z).
\]
En las operaciones con enteros se representa $z$ en $[0,q)$. La fila de cero empieza en $q$. Tiene $K+O(1)$ sitios como cualquier otra. Cada $p$ acierta a lo sumo una vez en cada fila porque $pq>n$. Distintos primos pueden acertar en un mismo sitio. La visita $L_C$ cuenta una sola vez ese sitio. Para $e(t)=\exp(2\pi i t)$ uso $e_m(t)=e(t/m)$ y barra de inverso en el módulo indicado. La transformada en un cuerpo primo lleva signo negativo y media, la síntesis lleva suma.

Para recordar las constantes, $\sum_{n^\xi<p\le n^\zeta}1/p=\log(\zeta/\xi)+o(1)$ para $0<\xi<\zeta$ fijos. El producto de los primos entre $m$ y $2m$ divide $\binom{2m}m\le4^m$, de donde por escalas $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$, $\pi(x)\ll x/\log x$. En la expansión de $\log(\lfloor x\rfloor!)$ por potencias primas, quitar las potencias de orden mayor cuesta $O(x\sum_{j\ge2}\log j/(j(j-1)))$ y redondear las partes enteras restantes cuesta $O(x)$. La comparación con la integral de $\log$ da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La fórmula se sigue por sumación parcial. Eventualmente $s_P<0{,}003$, $s_A,s_B>0{,}001$ y $s_Q$ tiende a una constante positiva.

## 2. Un intervalo corto para el representante de dos clases

### 2.1. El determinante con ventanas de copias

Sean $J$ entero positivo $\le n^{0{,}367}$, $0<\beta\le1$ y
\[
                  \beta\ge C\sqrt{J/n^u}                                 \tag{1}
\]
con $C$ absoluto suficientemente grande. Se permiten además $J=\lceil n^{0{,}367}\rceil$ y el mismo redondeo hacia arriba en las aplicaciones. Para $p\in P$ fije un residuo $c_p$ y un intervalo cíclico $\Lambda_p$ de hasta $2J+1$ residuos módulo $p$. Sea $\mathcal R$ una familia de primos de $P\cup Q$, cada uno con un representante $0\le y_r<r$. Marco $p\ne r$ en la fila $r$ si $(c_p-y_r)\bar r\bmod p\in\Lambda_p$. Llamo densas a las filas en que los primos marcados suman peso $1/p$ de al menos $\beta$.

**Lema.** Salvo $O(J/\beta^2)$ filas densas hay un solo polinomio común $F\in\mathbb Z[X,Y]$, de grado $O(1/\beta)$, de altura $\le n^{O(1/\beta)}$, con $F(0,Y)\ne0$ como polinomio, tal que en cada una de las filas densas restantes
\[
          F(r,y_r+i_r r)=0\quad\text{para algún }0\le i_r\le 2J-2.       \tag{2}
\]
En particular $r\mid F(0,y_r)$. No se pide que $r$ sea mayor que todos los $p$.

**Prueba.** Por cada fila densa uso $2J-1$ puntos $(r,y_r+i r)$, $0\le i\le2J-2$. Una marca los sitúa al reducir módulo $p$ en las rectas $Y+\tau X=c_p$ con $\tau\in\Lambda_p-[0,2J-2]$, a lo sumo $4J$ rectas. Son las marcas de la fila original en todas sus copias.

Tomo $l=\lceil 40J/\beta\rceil$ y $N=(l+1)(l+2)/2$. Existe un polinomio racional no nulo $G$ de grado total a lo sumo $l$ que se anula en todos esos puntos. Si no, elijo $N$ puntos con determinante entero $\Delta\ne0$ de evaluación de los monomios de grado a lo sumo $l$. Las coordenadas tienen módulo $\le n^2$, luego $\log|\Delta|/(N\log n)\ll l$ por expansión. Si $v_p$ puntos de la selección tienen la marca $p$, la deficiencia de rango $d_p$ módulo $p$ es al menos $v_p-4J(l+1)$, pues cada recta deja dimensión a lo sumo $l+1$ al sustituir $Y=c_p-\tau X$. Restando combinaciones enteras de filas independientes módulo $p$ se ve que $p^{d_p}\mid\Delta$. Por tanto
\[
 \beta-\frac{4J(l+1)}N s_P
 \le\sum_p\frac{d_p}{Np}\le
 \frac{\log|\Delta|}{N n^u u\log n}\ll \frac{J}{\beta n^u}.
\]
El lado izquierdo es al menos $\beta/2$ y (1) lo hace imposible.

Pongo $T h(X,Y)=h(X,Y+X)$ y $H_*=\gcd_{0\le j<J} T^j G$ en $\mathbb Q[X,Y]$. Ahora tomo como **bases** de la fila los $J$ puntos $(r,y_r+i r)$ con $0\le i<J$. Cada uno anula todos los $T^jG$ porque $i+j\le 2J-2$. Fuera de $H_*=0$ quedan como máximo $l^2$ puntos base. En efecto anulan los cocientes $Q_j=T^jG/H_*$, que tienen máximo común divisor uno. Si $Q_0$ es constante no queda ninguno. Si no, para cada factor irreducible de $Q_0$ se elige un $Q_j$ que no lo contenga. Una combinación racional de los $Q_j$ coprima con $Q_0$ existe evitando una unión finita de subespacios propios. Dos polinomios coprimos de grados $d_1,d_2$ tienen a lo sumo $d_1d_2$ puntos racionales comunes. Para verlo, si hubiera más, un cambio $X'=X+cY$ separaría las abscisas de $d_1d_2+1$ de ellos y daría coeficientes constantes no nulos en los grados máximos de $Y$. Basta evitar un número finito de $c$ racionales. El determinante de Sylvester en $Y$ es distinto de cero por coprimalidad sobre $\mathbb Q(X')$ y el lema de Gauss. En la matriz del mapa $(U,V)\mapsto U f_1+V f_2$ con grados en $Y$ menores que $d_2,d_1$, el elemento de fila $i$ de la columna $Y^j f_s$ tiene grado en $X'$ a lo sumo $d_s+j-i$. Al sumar sobre una permutación sale $d_1d_2$, imposibilitando esas abscisas.

Por consiguiente solo $l^2/J$ filas pueden carecer de base en $H_*=0$. Esta división por $J$ importa cuando $l^2$ excede el número de primos. Excluyo también las a lo sumo $l$ filas anuladas por factores puramente en $X$ de $H_*$. Para las otras agrupo los factores irreducibles distintos de $G$ dependientes de $Y$, salvo escalares, en órbitas por $T$. Cada órbita es libre, pues si $T^a h$ es proporcional a $h$, el término de mayor grado en $Y$ obliga al escalar uno y el siguiente obliga a $a=0$. En cada órbita escribo los factores presentes $T^b h$, $b$ en un conjunto finito $B_h$. Escojo en $B_h$ una clase módulo $J$ de cardinal mínimo, admitiendo clases vacías. El producto $F_0$ de los factores escogidos tiene grado $d\le l/J$. Si un punto base anula $T^b h$ que divide $H_*$, entonces $[b-J+1,b]\subset B_h$. Algún $b-j$ de ese intervalo fue escogido. El punto trasladado por $j$ anula $T^{b-j}h$, lo que elige una de las copias originales por fila.

Si no quedan filas se puede usar $F=1$. En otro caso $d\ge1$. Para controlar la altura evalúo en las copias elegidas los $N'=(2d+1)(2d+2)/2$ monomios de grado $\le2d$. Los múltiplos de $F_0$ de grado $\le2d$ dan un núcleo de dimensión al menos $(d+1)(d+2)/2$. Si $m$ es el rango, $m/(N'-m)<3$. En $m$ filas independientes, los polinomios de coeficientes enteros entre $0$ y $V=n^{40d}$ producen a lo sumo
\[
            (2N' V n^{4d}+1)^m\le((V+1)n^{8d})^m<(V+1)^{N'}
\]
listas distintas. Una diferencia no nula de dos de ellos se anula en todas las filas. Divido por la mayor potencia posible de $X$, lo que conserva los ceros porque $r\ne0$. Queda (2). Esta prueba adapta las traslaciones de [B-253, §§3–5](../copias_filas/informe.md) y el principio de marcas parciales de [pendientes, §§2–3](../../../concentracion/ronda5/pendientes.md).

### 2.2. Aplicación a una sola elección de clases

Sea $c,d$ una pareja de enteros con $0<|d|\le n^M$, $|c|\le n^M$, $M$ fijo. Para $p\in P$ escribo $b'_p=d a_p+c\bmod p$. Se tiene
\[
 \boxed{\quad
 \sum_{\substack{p,r\in P,\ p\ne r:\\
  \exists\,x,\ |x|\le n^{0{,}660},\\
      x\equiv b'_p\ (p),\ x\equiv b'_r\ (r)}}
               \frac1{pr}\ll_M\sqrt{w_P}+n^{-0{,}038}.\quad}            \tag{3}
\]
La suma es sobre parejas ordenadas. Como $pr>n^{0{,}736}$, el $x$ del intervalo, si existe, es único.

Tomo $J=\lceil n^{0{,}292}\rceil+1$, $c_p=b'_p$, $y_r$ el representante de $b'_r$ y $[-J,J]$ para las pendientes. La condición de (3) implica la marca porque $x=y_r+t r$ da $|t|\le J$. Escribo $m_r$ para la masa de las marcas. Para las filas densas de (2), $r$ divide $f(a_r)$ con el mismo polinomio no nulo $f(Y)=F(0,dY+c)$. Su grado y el logaritmo en base $n$ de su altura son $O_M(1/\beta)$.

Si $\mathcal C$ es el conjunto de primos de $P$ con $p\mid f(a_p)$, sus visitantes en $x\in I$ dividen $f(x)$. En los sitios con $f(x)\ne0$ hay $O_M(1/\beta)$ visitantes de $\mathcal C$ porque $|f(x)|\le n^{O_M(1/\beta)}$. Por tanto $D_{\mathcal C}(D_{\mathcal C}-1)\ll_M (D_P-1)_+/\beta$ allí. En los $O_M(1/\beta)$ ceros enteros vale la cota trivial $n^{2v}$. Contando las parejas distintas por el resto chino con error de un sitio por pareja, y usando $\sum_{p\in P}p^{-2}\le n^{-u}s_P$, sale
\[
 s_{\mathcal C}^2\ll_M (w_P+n^{2v-1})/\beta+n^{-u}.
\]
Es la obstrucción de [B-262, §2](../momento_filas/informe.md) con el grado y la altura explícitos. El lema da
\[
 \sum_{r:m_r\ge\beta}1/r
 \ll_M J n^{-u}\beta^{-2}
         +\sqrt{(w_P+n^{2v-1})/\beta}+n^{-u/2}.                         \tag{4}
\]
Integro entre $C\sqrt{J/n^u}$ y uno. Por debajo de ese umbral uso $s_P$. Como $m_r\le s_P<1$, queda para $\sum m_r/r$ la cota de (3). El mismo argumento funciona para cualesquiera intervalos de pendientes de longitud $\le2J+1$ por etiqueta y cualquier $J$ del lema, sustituyendo el error de potencia por $O(\sqrt{J/n^u}+n^{v-1/2})$. En esto solo se exige la forma $d a_r+c$ a las clases de las filas.

### 2.3. Qué dice el lema para las filas altas

Fijada $\beta>0$ y con $w_P\to0$, para intervalos cíclicos cualesquiera de longitud $\le2\lceil n^{0{,}367}\rceil+1$ escogidos uno por $p$ se tiene
\[
 \sum_{q\in Q:\ \max_z
 \sum_{p\in P}p^{-1}1_{(a_p-z)\bar q\bmod p\in\Lambda_p}\ge\beta}
                   1/q\ll_\beta n^{-0{,}001}\log n.                    \tag{5}
\]
El máximo se toma por separado en cada $q$. Aplíquese (2) a sus representantes, con $J=\lceil n^{0{,}367}\rceil$, $c_p=a_p$. Las filas perdidas allí cuestan $O_\beta(J n^{-a})$. Los $p$ con $F(0,a_p)=0\bmod p$ suman $o(1)$ por la misma prueba de (4) para grado acotado. Para cada otro $p$ en una marca, la copia elegida tiene $Y+\tau X\equiv a_p$ con $\tau$ en una de las $\le4J$ posibilidades. El polinomio $F(X,a_p-\tau X)$ módulo $p$ no es nulo porque su término constante no lo es. Sus $O_\beta(1)$ raíces dejan ese número de clases posibles para $q$ por pendiente. Cada una tiene masa de recíprocos en $Q$ a lo sumo $O(n^{-a}+p^{-1}\log n)$, sumando incluso sobre enteros. Al sumar con peso $1/p$ y dividir por $\beta/2$ se obtiene (5).

En particular se pueden incluir las pendientes de todas las visitas de una misma fila para cada $q$. (5) limita la concentración de **masa de etiquetas** en esa ventana. La masa nominal allí ya tiende a cero porque $K/p\le n^{-0{,}001}$. Para acotar el mínimo de visitas se necesita una minoración a la escala de $K$ y hay que distinguir los sitios.

## 3. Equidistribución de las fases de la segunda entrada

Conservo los coeficientes del §5 de B-296. Pongo $H_1=n^{0{,}65}$, $L_r=\lfloor rq/H_1\rfloor$ y
\[
 h'=mr\bmod q,\quad |h'|<q/2,\qquad
 T_r(m)=\frac{(1-|h'|/L_r)_+}{rL_r}1_{h'\ne0},\quad
 \xi_{r,m}=e_r(h'a_r\bar q)e_q(mz),\qquad r\in B .
\]
En particular $L_r\gg n^{0{,}351}$ y $L_r<r/2$ eventualmente. Uso la medida $\mu_{qmz}=\sum_r T_r(m)\delta_{\xi_{r,m}}$ en el círculo unidad. Sea $d\theta$ la medida uniforme parametrizada por $e(\theta)$, $0\le\theta<1$. Si $V$ recorre los cuatro sectores semiabiertos de un cuarto de vuelta que empiezan en $1,i,-1,-i$, pongo $\mathcal F=\{1_V,\zeta 1_V:\ V\text{ uno de ellos}\}$, con $\zeta$ la coordenada del círculo.

**Proposición.** Para $\sigma=\sqrt{w_P}+n^{-0{,}038}\to0$ se cumple
\[
 \boxed{\quad
 \sum_{q\in Q}\frac1q\ \sup_z\,
  q\sum_m\max_{\psi\in\mathcal F}
   \left|\int\psi\,d\mu_{qmz}-\frac{s_B}q\int\psi(e(\theta))\,d\theta\right|^2
       \ll \sigma\log^2(2/\sigma).\quad}                               \tag{6}
\]
Incluso se puede rotar previamente cada etiqueta $r$ por un factor de módulo uno, distinto para cada $q,r,z$ y común a sus modos. Se permite además ponderar por $|\mu_r|\le1$ complejos arbitrarios. En tal caso en la diferencia se reemplazan la medida por $\sum_r\mu_r T_r(m)\delta_{\xi_{r,m}}$ y $s_B$ por $\sum_r\mu_r/r$. El supremo sobre rotaciones y pesos se toma dentro de la suma sobre $q$. Se usa una sola asignación inferior en toda la suma. El peso de un sector uniforme es $1/4$ y su primer momento tiene módulo $\sqrt2/(2\pi)$ y argumento en la bisectriz.

### 3.1. La cuenta en el intervalo real

Para un entero $0<|t|\le n^{0{,}04}$ considero $C_t(m)=\sum_{r\in B} T_r(m)e_r(t h'a_r\bar q)$. Se pueden insertar factores complejos de módulo a lo sumo uno por $r$. El giro en $z$ solo añade $e_q(tmz)$ y no afecta a los módulos. Voy a probar
\[
        \sum_{q\in Q}\frac1q\ q\sum_m |C_t(m)|^2\ll\sigma .            \tag{7}
\]
La prueba da en cada $q$ un mayorante independiente de los factores insertados. Para $t=0$ se usa en cambio $\sum_r \mu_r(T_r(m)-1/(rq))$.

La síntesis en $y$ de cada sumando, antes de los factores, es
\[
 \frac1{rL_r^2}\left|\sum_{j=0}^{L_r-1} e(jx/(rq))\right|^2
                -\frac1{rL_r},
 \quad x\equiv t a_r\bmod r,\quad x\equiv y\bmod q,\quad |x|<rq/2 .
\]
En efecto $m=h'\bar r\bmod q$ y
$x/(rq)\equiv t a_r\bar q/r+y\bar r/q\bmod1$ por el resto chino. Las diferencias de los índices del cuadrado producen el triángulo. El primer término es a lo sumo $C W(x)/r$ con $W(x)=(1+(x/H_1)^2)^{-1}$ por suma geométrica. Las constantes sustraídas suman $O(n^{-0{,}351})$.

Defino una misma lista no negativa para **todos** los $q$,
\[
 d_x=1_{|x|\le n^{v+b}} W(x)\sum_{r\in B:\ x\equiv t a_r\bmod r}1/r .
\]
Si $t=0$, suprimo $x=0$ porque su término exacto es $(\sum_r \mu_r/r)1_{y=0}$, la síntesis de $(\sum_r\mu_r/r)/q$. Por Parseval, el cuadrado $q\sum_m|C_t(m)|^2$, con esa corrección si procede, es
\[
      \ll n^{-0{,}068}+
       \sum_x d_x^2+
       \sum_{\substack{x\ne x'\\ q\mid x-x'}} d_x d_{x'} .             \tag{8}
\]
Para el último término basta $\sum_x d_x\ll\sum_r (1+H_1/r)/r\ll n^{0{,}282}$, por comparación con la integral a ambos lados de cero en cada progresión. Cada diferencia no nula tiene módulo $\le2 n^{v+b}<n^{2a}$ y admite un solo divisor de $Q$ a lo sumo. Tras la suma ponderada el coste es $O(n^{2\cdot0{,}282-a})=O(n^{-0{,}069})$.

En $\sum d_x^2$ las etiquetas iguales cuestan $\ll\sum_r(1+H_1/r)/r^2\ll n^{-0{,}086}$. Para las distintas, en $|x|\le n^{0{,}660}$ aplico (3) con $d=t,c=0$. En el caso $t=0$ ningún múltiplo común no nulo cabe en ese intervalo. Más allá, para cada pareja el paso es al menos $n^{2u}$, por lo que la suma de $W(x)^2$ en las dos colas de su progresión es
\[
       O\big((H_1/n^{0{,}660})^4+(H_1/n^{2u})^4\big)=O(n^{-0{,}040}).
\]
Esto prueba (7). La separación de la diagonal entera $x=x'$ de las coincidencias en el cuerpo evita pagar el número de representantes módulo $q$.

Para $t=0$ hay además una cota por módulo. En cada $x\ne0$ de la lista hay a lo sumo dos divisores primos de $B$ pues $v+b<3u$. Al sumar $W(x)$ a paso $q$ la síntesis, una vez retirada la constante de frecuencia, es $\ll n^{-u}(1+H_1/q)+n^{-0{,}351}\ll n^{-0{,}351}$. Por tanto
\[
                 q\sum_m\left|\sum_r T_r(m)-s_B/q\right|^2
                            \ll n^{-0{,}068}                           \tag{9}
\]
para **todo** $q$, y con la misma cota para $\sum_r\mu_r(T_r(m)-1/(rq))$. Esta parte recupera (15) de B-296.

### 3.2. Pasar de momentos a sectores

Tomo $N=\lceil\sigma^{-1}\rceil$, eventualmente $\le n^{0{,}04}$, y $\delta=N^{-1/2}$. Para cada función de $\mathcal F$ interpolo linealmente en distancia $\delta$ de los dos extremos del arco, dejando el resto igual. El error está dominado por dos veces la indicadora de esas franjas. La mayorante que vale uno en las franjas, cae linealmente en la distancia $\delta$ adicional y vale cero en el resto tiene integral $O(\delta)$. Tanto la interpolación como esta mayorante tienen variación acotada y constante de Lipschitz $O(1/\delta)$. Al convolucionar con $N^{-1}|\sum_{0\le j<N}e(j\theta)|^2$, el error uniforme es $O(\log(2N)/(N\delta))$. Se integra el producto de la distancia a cero por $\min(N,C/(N\|\theta\|^2))$. Los coeficientes no constantes de los dos polinomios trigonométricos tienen módulo $O(1/|t|)$, por integración por partes en los tramos lisos y por los multiplicadores del núcleo, de módulo a lo sumo uno.

Para las medidas positivas la mayorante de las franjas y la comparación de las constantes con (9) dan un error en cada modo a lo sumo una constante por
\[
 \frac{\log(2N)}{\sqrt N}\left(\sum_r T_r(m)+s_B/q\right)
  +\left|\sum_r T_r(m)-s_B/q\right|
  +\sum_{1\le |t|<N}\frac{|C_t(m)|}{|t|}.
\]
En el último término el giro $z$ desaparece antes de acotar. En presencia de las rotaciones por etiqueta se insertan sus potencias $t$ y se usa (8) para cada $q$. La desigualdad triangular en norma cuadrática, (7) y (9) dan (6). El argumento también cubre las fases que caen exactamente en un extremo del sector. Con pesos complejos, para los errores de aproximación y los términos de las franjas uso la medida positiva de las mismas fases rotadas sin los pesos. Para el polinomio interpolado se usan (7) y (9) con pesos. Esto a lo sumo duplica el número de términos acotados del modo anterior.

## 4. La matriz de prueba y su reducción a una suma sin sectores

Fijo $0<\kappa\le1/16$, $k=\lfloor\kappa K\rfloor$ y $\alpha=\sqrt\kappa$. Las constantes en los errores que tienden a cero pueden depender de esta escala. Llamo $v_x=(e(i x/n))_{0\le i<k}$ y $u_x=v_x/\sqrt k$. Para matrices de Toeplitz uso $T_{ii'}=t_{i-i'}$ y
\[
                 |T|_{\rm d}^2=\sum_{|w|<k}|t_w|^2 .
\]
Así $\|T\|_{\rm F}^2/k\le |T|_{\rm d}^2$, y la parte hermítica es una contracción en las dos normas. La cota sin el peso $1-|w|/k$ será útil en el §6.

### 4.1. La primera entrada

Recupero los coeficientes de [B-296, §4](../cuentas_signo/informe.md). Con $H=\lfloor n^{0{,}8}\rfloor$, $V$ la probabilidad uniforme en los enteros $[-H,H]$ y $m_0=128H$, pongo
\[
 Z=1_{[1+m_0,n-m_0]\cap\mathbb Z}*V^{*128},\quad
 \mathcal Z(\xi)=n^{-1}\sum_x Z(x)e(-x\xi),\quad
 R(z)=T_q(D_A Z v_x v_x^*)(z),\quad M(z)=T_q(Zv_xv_x^*)(z).
\]
La convolución lleva suma. El soporte de $Z$ está en $I$, $0\le Z\le1$ y es uno fuera de $O(H)$ sitios de los extremos. Para $0\le l<q$ defino las diagonales de $C_p(l)$ por
\[
        c_{p,l,w}=\frac1p e_p(h a_p\bar q)
                     \mathcal Z(h/(pq)-w/n),\qquad
 h=lp-cq,\quad 1\le c<p,\qquad |h/(pq)-w/n|\le n^{-0{,}75}.             \tag{10}
\]
El valor es cero si falta el $c$. Sean $X_p^\circ(y)=\sum_l C_p(l)e_q(ly)$ y $X=\sum_{p\in A} X_p^\circ$. Aquí $X$ es una matriz, y $X_p$ sin círculo sigue siendo la indicadora de la clase. Se cumplen
\[
 \begin{split}
 \sup_y|X(y)-R(y)+s_A M(y)|_{\rm d}&=o(1),\qquad
 \sup_y |M(y)-\mathrm{Id}|_{\rm d}=o(1),\\
 \mathbb E_y |X(y)|_{\rm d}^2&\le12s_A\kappa .                          \tag{11}
 \end{split}
\]

Para justificarlo, dos sumas geométricas dan
$|\mathcal Z(\xi)|\le\min(1,1/(2n\|\xi\|))\min(1,C/(H\|\xi\|))^{128}$.
La expansión completa de $T_q((X_p-1/p)Z v_xv_x^*)$ tiene los términos de argumento $l/q-c/p-w/n$ y fase $e_p(-c a_p)$. El radio de (10) no permite rodear el círculo para $1\le c<p$, pues $1/p\gg\kappa/q+n^{-0{,}75}$. La fase de (10) es la misma por $h\equiv-cq\bmod p$. La cola cuesta $O(qn^{-6{,}4})$ por etiqueta y entrada tras sintetizar. Para $M$ solo se usa $c=0$ y la condición de recorte deja únicamente $l=0$. Por Parseval en el ciclo de tamaño $n$, la suma de los cuadrados de los errores de sus diagonales frente a la identidad, sin la cola, es a lo sumo $n^{-1}\sum_I(1-Z)^2=O(H/n)$. Esto prueba la primera línea.

Para $l,w$ fijos hay a lo sumo una pareja $(p,c)$ porque las fracciones reducidas se separan por $n^{-2v}>2n^{-0{,}75}$. Para $p,w$ fijos se tienen enteros $h$ distintos al variar $l$ y $0<|h|<p/2$, $p\nmid h$. Si $R_0=pq/n>1$, el intervalo $|h-wR_0|\le R_0$ contiene a lo sumo $3R_0$ enteros. Cada corona hasta el doble del radio $2^j R_0$ cuesta en el cuadrado a lo sumo $5\cdot2^j R_0\cdot2^{-2j-2}$ por el primer mínimo, antes de dividir por $p^2$. Así $\sum_l |c_{p,l,w}|^2\le6/(p K)$. Parseval y las $2k-1$ diagonales dan (11).

### 4.2. La consulta antes de los dos pasos

En cada $q,z$ elijo $\Omega\subset\mathbb F_q$ con $\alpha q\le|\Omega|\le2\alpha q$ antes de los pasos y del modo de salida. Se puede fijar una vez el intervalo $|m|_q\le\lfloor3\alpha q/4\rfloor$, dos intervalos opuestos en representantes no nulos más el cero. Uso el sector $V$ con mayor peso en $\Omega$, desempatando desde el argumento cero, y
\[
 B_r(m)=1_\Omega(m)1_V(\xi_{r,m})T_r(m)\xi_{r,m},
 \quad B_*(m)=\sum_r B_r(m),\quad g=\sum_m B_*(m).
\]
Sea $\mathcal D_q$ el conjunto de $1\le d,f\le\lfloor\sqrt q\rfloor$ coprimos. Uso la media uniforme en $\mathcal D_q\times\mathbb F_q$ para las ternas $(d,f,j)$. Pongo $\operatorname{Herm} C=(C+C^*)/2$ y defino
\[
 \begin{split}
 \mathcal H &=\operatorname{Herm}
   \sum_{\substack{p\in A\\dl+fm=j}} C_p(l)e_q(lz)\,\frac{q B_*(m)}g,\\
 \mathcal H^0 &=\operatorname{Herm}
   \frac q{|\Omega|}\sum_{\substack{p\in A,\ m\in\Omega\\
                            l=(j-fm)/d}} C_p(l)e_q(lz),\\
 T&=s_A\mathrm{Id}+\mathcal H,\qquad
 T^0=s_A\mathrm{Id}+\mathcal H^0 .
 \end{split}
\]
Las ecuaciones entre modos se toman en el cuerpo. La primera matriz $\mathcal H$ es exactamente la de (17) de B-296.

**Reducción.** Si $w_P\to0$, entonces
\[
 \boxed{\quad \sum_{q\in Q}\frac1q\max_{A,z,\Omega}
       \mathbb E_{d,f,j}|T-T^0|_{\rm d}^2=o(1).\quad}                  \tag{12}
\]
El máximo se toma fuera de la esperanza. En particular para cada asignación baja de esa sucesión, salvo masa $o(1)$ de módulos, la esperanza es $o(1)$ para todas las consultas previas. En todos los módulos, aun sin pérdida pequeña,
\[
             \mathbb E |T-R(z)|_{\rm d}^2,\quad
             \mathbb E |T^0-R(z)|_{\rm d}^2
                   \ \le\ 120\sqrt\kappa+o(1).                         \tag{13}
\]

**Prueba.** Por (9) y Cauchy, en $\Omega$ el peso total es $s_B|\Omega|/q+o(1)$, y la proyección del sector de mayor masa sobre la bisectriz retiene al menos $1/\sqrt2$ de su peso. Luego $|g|\ge s_B\alpha/(8\sqrt2)$ y $q\sum |B_*|^2\le 5s_B^2\alpha$ eventualmente. Por (6), si $c_V=\int e(\theta)1_V(e(\theta))\,d\theta$, entonces, salvo masa decreciente, se tiene simultáneamente
\[
 q\sum_m|B_*(m)-1_\Omega(m)c_Vs_B/q|^2=o(1),
 \quad g=c_Vs_B|\Omega|/q+o(1),\quad
 q\sum_m\left|\frac{B_*(m)}g-\frac{1_\Omega(m)}{|\Omega|}\right|^2=o(1).
\]
En efecto el primer cuadrado controla el error en la suma por Cauchy, y el denominador está separado de cero. Basta usar Markov con los máximos en (6) y reunir las dos orientaciones. En los demás módulos la última suma normalizada es $O_\kappa(1)$.

Para una lista $b_m$, con $G(t)=\sum_m b_m e_q(mt)$, la expresión antes de tomar parte hermítica es $\sum_t X(z+dt)G(ft)e_q(-jt)$ si se usa $qb_m$ en las entradas. Restar $X(z)G(0)$ y promediar el cuadrado de la norma en $j$ deja la suma sobre $t\ne0$ de $|X(z+dt)|_{\rm d}^2 |G(ft)|^2$. Cada pareja $(z+dt,ft)$ aparece a lo sumo una vez al recorrer $d,f,t$ con $t\ne0$, porque recupera $f/d$, los productos cruzados son menores que $q$, y los pasos son coprimos. Hay al menos $q/5$ parejas de pasos eventualmente, por la cota $\sum_{j\ge2}j^{-2}\le1/4+1/2$. La esperanza total queda acotada por
\[
           5\,\mathbb E_y|X(y)|_{\rm d}^2 \cdot q\sum_m |b_m|^2 .
\]
Para la diferencia de las dos listas, $G(0)=0$ y se obtiene (12). Para cada una por separado $G(0)=1$, y el último factor es $\le640/\alpha$. Con (11) y $s_A<0{,}003$ la cota es $\le115{,}2\sqrt\kappa$. Los errores deterministas de (11) y la contracción de la parte hermítica dan (13).

Hay una precisión por etiquetas. En los módulos buenos de (6), uniformemente en todas las consultas,
\[
      \sum_r\left|\frac{\sum_m B_r(m)}{g}-\frac1{r s_B}\right|=o(1).
\]
En efecto, con $|\mu_r|\le1$ se tiene la misma estimación de la diferencia cuadrática de §4.2 sustituyendo $B_*/g$ por $\sum_r\mu_r B_r/g$ y el término plano por $(\sum_r\mu_r/(r s_B))1_\Omega/|\Omega|$, por (6) ponderada. Se suma en $m$ por Cauchy y se toman las fases duales. Esto da el resultado incluso si $\Omega$ tiene muchos componentes. Para la reducción de matrices con $C_p$ ponderado por $|\lambda_p|\le1$ y $B_r$ por $\mu_r$, manteniendo el denominador $g$ original, (12) sigue valiendo si se multiplica la suma plana ponderada en $p$ por el factor exacto $\sum_{m,r}\mu_r B_r(m)/g$ **antes** de hacerla hermítica. Se usa (11) con los pesos en el cálculo de energía y se mantiene $G(0)=0$ en la diferencia. Reemplazar ese factor por $\sum_r \mu_r/(r s_B)$ en una matriz completa exigiría controlar también el término central, que puede tener norma grande.

(12) reduce a una suma afín sin signos del segundo grupo una prueba sobre las **clases genuinas**. No proporciona una cota inferior para esa suma. En particular, promediar nuevamente sobre todo $j$ recuperaría el término de entrada $X(z)$.

## 5. El signo y los seis pares de las cuaternas

### 5.1. La proyección a escala fija

Sea $P_0$ la proyección ortogonal sobre el complemento de los $v_x$ de la fila $I_{qz}$ con $U_A(x)=1$, antes de elegir $(d,f,j)$. Pongo
\[
 a(x)=v_x^*P_0v_x/k,\quad c_*=T_q(Za)(z),\quad
 X'_p(y)=k^{-1}\operatorname{tr}(P_0 X_p^\circ(y)),\quad X'=\sum_p X'_p .
\]
Se tiene $0\le a\le1$, y $a$ se anula en los sitios ocupados de esa fila. Por (10)–(11)
\[
 \begin{split}
 X'_p(y)&=T_q((X_p-1/p)Za)(y)+O(k q n^{-6{,}4}),\\
 X'_p(z)&=-c_*/p+O(n^{-5}),\qquad 0\le c_*\le1+1/K .
 \end{split}
\]
En la primera línea una matriz de entradas $O(q n^{-6{,}4})$ tiene norma de operador $O(k q n^{-6{,}4})$. Si $L_A(z)=o(1)$, a escala fija el rango de $P_0$ es $k-o(k)$ y $c_*=1+o(1)$ por (11) aplicada a la traza de $P_0 M(z)$.

Como cada primo acierta a lo sumo en un sitio de cada fila, $\sup |X'_p|\ll 1/K$, $\mathbb E_y |X'_p|\ll1/p$. Más precisamente, para $|\lambda_p|\le1$ cualesquiera se tiene
\[
 \mathbb E_y |X'_p(y)|^2\ll1/(pK),\qquad
 \nu_\lambda=\mathbb E_y\left|\sum_p\lambda_p X'_p(y)\right|^2
                      \ll n^{-0{,}261}.                               \tag{14}
\]
En efecto, para $l$ fijo, aunque la traza reúne todas las diagonales, solo contribuyen en (10) los $p$ con $|l/q-c/p|\le\kappa/q+n^{-0{,}75}$. Por la separación $n^{-2v}$ de fracciones reducidas hay $O(1+n^{2v-a})$ posibilidades. Por Cauchy en cada $l$ y Parseval, $\nu_\lambda\ll(1+n^{2v-a})\sum 1/(pK)$, de exponente $2v-a+b-1=-0{,}261$. No se pierde una potencia de $k$ al tomar la traza.

Para abreviar normalizo ya la segunda entrada por $g$. Escribo
\[
 G_r(t)=g^{-1}\sum_m B_r(m)e_q(mt),\quad
 Z_{pr}=\sum_t X'_p(z+dt)G_r(ft)e_q(-jt),\quad
 Z^c_{pr}=X'_p(z)G_r(0).
\]
La media en $j$ de $Z_{pr}$ es $Z^c_{pr}$ y $|Z^c_{pr}|\ll_\kappa1/(pr)$. Por (9) y Parseval
\[
 \sum_t\left|\sum_r\mu_r G_r(t)\right|^2\ll_\kappa1\quad (|\mu_r|\le1),
 \qquad
 \sum_{r,t}|G_r(t)|^2\ll_\kappa q\sum_r\frac1{r^2 L_r}
                    \ll_\kappa n^{-0{,}085},\quad
 |G_r(0)|\ll_\kappa1/r .
\]
La primera cota usa que en cada $m$ la suma de módulos de los coeficientes es a lo sumo $\sum_r T_r(m)/|g|$. Por la inyección de §4.2,
\[
   \mathbb E\left|\sum_{p,r}\lambda_p\mu_r(Z_{pr}-Z^c_{pr})\right|^2
                      \ll_\kappa n^{-0{,}261} .
\]
Los coeficientes pueden depender de todas las clases, $q,z,\Omega$ y $P_0$ antes de la terna.

Pongo $M_*=\sum Z_{pr}$, $E_*=\sum |Z_{pr}|^2$ y
$N_*=\sum_{p\ne p',\,r\ne r'}Z_{pr}\overline{Z_{p'r'}}$. Si $L_A(z)=o(1)$ se obtiene, salvo proporción $o(1)$ de las ternas positivas,
\[
 \boxed{\quad \operatorname{Re}M_*=-s_A+o(1),\qquad N_*=s_A^2+o(1),
           \qquad \frac{s_A^2}4 n^{-2v}\le E_*\le n^{-0{,}44}.\quad}    \tag{15}
\]
En efecto $M_*=X'(z)+o(1)$ en media cuadrática. Por Parseval en $j$ a pasos fijos y $\sum_p |X'_p(y)|^2\ll n^v/K^2\le n^{-0{,}363}$, la esperanza de $E_*$ es $O_\kappa(n^{-0{,}448})$. En la identidad
\[
 N_*=|M_*|^2-\sum_p\left|\sum_r Z_{pr}\right|^2
            -\sum_r\left|\sum_p Z_{pr}\right|^2+E_* ,
\]
la primera resta cuesta en media $O_\kappa(n^{-0{,}363})$ por la misma cuenta. La segunda en $t=0$ cuesta $O_\kappa(n^{-u})$ y fuera de cero $O_\kappa(n^{-0{,}261-0{,}085})$ por la inyección y (14). Esto da la afirmación para $N_*$ también en media absoluta. Las cotas de $E_*$ se siguen por Cauchy con $|A||B|\le n^{2v}$ y por Markov. Así se puede mantener $\kappa$ fijo en la conclusión (21) de B-296.

Las ecuaciones afines con sus dos signos son las del §7.2 de B-296. Cada término de $Z_{pr}$ lleva el factor
\[
 \frac qg e_p(h a_p\bar q)e_r(h'a_r\bar q)e_q((l+m)z)
\]
además del núcleo, el peso, los selectores y la traza. En el segundo miembro del producto se conjuga todo. Eligiendo $1\le c_0\le n^{0{,}11}$ y $J\equiv c_0 j\bmod q$ con $|J|\ll n^{b-0{,}11}$ por dos puntos de $0,j,\ldots,\lfloor n^{0{,}11}\rfloor j$ en un mismo arco de la partición en $\lfloor n^{0{,}11}\rfloor$ partes, la restricción $dl+fm=j$ equivale a
\[
      q\mid c_0 d h r+c_0 f h' p-Jpr .
\]
Al reducir módulo cada uno de $p,r$ se ve que el numerador es coprimo con $pr$, luego no nulo, pues $0<|h|<p/2$, $0<|h'|<r/2$ y $c_0,d,f$ son menores que los primos bajos. Su módulo es $O(n^{0{,}11+b/2+2v}+n^{b-0{,}11+2v})=O(n^{1{,}262})<n^{2a}$ eventualmente. Cada una de las dos ecuaciones tiene a lo sumo un divisor alto para los datos enteros fijos y el divisor ha de ser el mismo. No se elimina $J$ por diferencia.

### 5.2. Una descomposición del grafo de pares prohibidos

Sea $\mathcal E$ el grafo simétrico sin lazos de (3), con parámetros que ahora llamo $c_1,d_1$, $0<|d_1|\le n^M$, $|c_1|\le n^M$. Su masa es $\sum_{(p,r)\in\mathcal E}1/(pr)$ sobre pares ordenados. Se puede descomponer como
\[
    \mathcal E=\mathcal E_0\ \sqcup\ \mathcal E_1,\qquad
    \mathcal E_0\text{ unión de grafos completos disjuntos},\qquad
    \sum_{(p,r)\in\mathcal E_1}1/(pr)\ll_M n^{-0{,}024}.               \tag{16}
\]
Esta parte vale incluso si $w_P$ es grande. Solo más adelante se usa (3) para el tamaño de $\mathcal E_0$.

En efecto aplico (2) como en §2.2 con $\beta=n^{-0{,}024}$, que cumple (1). Las aristas que tocan una fila no densa tienen masa a lo sumo $2s_P\beta$. Las que tocan una fila excepcional cuestan $O(J n^{-u}\beta^{-2})=O(n^{-0{,}028})$. Los demás vértices $p$ satisfacen $p\mid F(0,b'_p)$, con $b'_p=d_1a_p+c_1\bmod p$. Para cada entero $|x|\le n^{0{,}660}$ formo el grupo de los vértices restantes con $x\equiv b'_p\bmod p$. Cada vértice pertenece a $O(n^{0{,}292})$ grupos y dos vértices distintos coinciden en uno a lo sumo. Si $F(0,x)\ne0$, el grupo tiene tamaño $O(n^{0{,}024})$ por la altura y el grado. Las aristas de esos grupos cuestan en total $O(n^{0{,}292+0{,}024-u})$, sumando primero el peso de los vecinos de cada vértice. Quedan $O(n^{0{,}024})$ grupos de raíces. Sus intersecciones dos a dos contienen a lo sumo un vértice. Retiro los vértices compartidos y mando todas las aristas que los tocan al resto, con coste $O(n^{0{,}048-u})$. Los grupos que quedan son disjuntos y completos. Esto prueba (16).

### 5.3. Limpieza simultánea con los pasos positivos

Tomo $\Omega$ unión de un número acotado de intervalos cíclicos, en particular la elección fija de §4.2. Una cuaterna $(p,r,p',r')$ es admisible si las cuatro etiquetas son distintas y **ninguno de sus seis pares** pertenece a $\mathcal E$. Uniformemente para cada $q,z$,
\[
 \boxed{\quad
 \mathbb E_{d,f,j}
   \sum_{\text{admisibles}} Z_{pr}\overline{Z_{p'r'}}
       =|X'(z)|^2+O_{\kappa,M}\big(\sqrt{w_P}+n^{-0{,}006}\big).
 \quad}                                                               \tag{17}
\]
La constante puede depender del número de intervalos. Los parámetros $c_1,d_1$ se pueden elegir de nuevo en cada $q,z$ antes de la terna. Si $w_P\to0$ y $L_A(z)\to0$, la media firmada queda en $s_A^2+o(1)$. Esta conclusión es sobre la media. En particular no se ha introducido un módulo dentro de la esperanza para la suma limpia.

**Los grupos disjuntos.** Primero se exige solo que no haya dos etiquetas en un mismo grupo de $\mathcal E_0$, contando también como coincidencia dos copias de una etiqueta del grupo. Para cada uno de los seis pares la indicadora de coincidencia es la esperanza del producto de dos signos. Se toma un signo uniforme independiente por grupo, se le asigna a todos sus vértices y se da valor cero fuera de los grupos. Para las seis pruebas se toman familias independientes. Desarrollando el producto de los seis complementos, cada término es una esperanza auxiliar de un producto de cuatro factores de módulo $\le1$, uno por etiqueta con su posición. Es una identidad algebraica y no cambia ninguna clase.

En cada término se puede reemplazar el producto de las dos sumas ponderadas de $Z$ y $\overline Z$ por el producto de las correspondientes sumas de $Z^c$ y $\overline{Z^c}$, con error $O_\kappa(n^{-0{,}261})$ en la media sobre las ternas. En efecto los dos errores lineales tienen media cero en $j$ y el producto de los errores se controla por Cauchy y (14) con pesos. En el centro, la masa retirada es $O_{\kappa,M}(\sqrt{w_P}+n^{-0{,}038}+n^{-u})$ por (3), la cota de $|Z^c_{pr}|$ y la unión de las seis condiciones, incluidos los lazos. El producto central sin restricciones es $|X'(z)|^2$.

**El resto de masa pequeña.** Para quitar además las aristas de $\mathcal E_1$ y cualquier repetición que quede necesito una cota por cuaterna que conserve la suma en $j$. Por Parseval en $j$ y la inyección de §4.2,
\[
 \left|\mathbb E Z_{pr}\overline{Z_{p'r'}}\right|
 \le |Z^c_{pr} Z^c_{p'r'}|
       +5\,\mathbb E_y |X'_p(y)X'_{p'}(y)|
                    \sum_t |G_r(t)G_{r'}(t)|.
\]
Para $p\ne p'$ el factor de la primera entrada es $\ll1/(pp')$. En efecto $|X'_p|\le T_q X_p+O(1/p)$, y en el producto de las dos medias de fila se cuentan $x,x'\in I$ con $x-x'=h q$, $|h|\le K$. Para cada $h$ el resto chino da a lo sumo $n/(pp')+1$ posibilidades. Al dividir por $q K^2$ y sumar sale la cota porque $pp'<n$. Si $p=p'$ se usa $O(1/(pK))$.

Afirmo que, para $r\ne r'$,
\[
        \sum_t |G_r(t)G_{r'}(t)|
        \ll_\kappa \frac{(1+\log n)^4}{rr'}\,n^{0{,}017}.
\]
En el ciclo de tamaño $q$ la indicadora de $\Omega$ tiene suma de módulos de coeficientes $O(1+\log n)$, por la cota $1/(2|l|)$ del modo centrado no nulo de un intervalo y la cota uno para la constante. La fase $\xi_{r,m}$ es una raíz de orden divisor de $rq$. La indicadora del sector por esa fase es también una indicadora de intervalo en el ciclo de tamaño $rq$, con la misma cota para la suma de módulos. Se expande en potencias de $\xi_{r,m}$, incluida la potencia adicional de $B_r$. Así $G_r$ es combinación, de suma de módulos $O_\kappa((1+\log n)^2)$, de síntesis de $T_r(m)\xi_{r,m}^h e_q(lm)$.

Cada una de esas síntesis, sumándole $1/(rL_r)$, es no negativa por el cuadrado de §3.1 con la traslación correspondiente. Para mayorar el módulo de la síntesis original basta añadir una vez más $1/(rL_r)$. Por Parseval, la suma del producto de dos de estas mayorantes es a lo sumo
\[
             \frac{4q}{rr'L_rL_{r'}}+q\sum_m T_r(m)T_{r'}(m).
\]
En la coincidencia de dos modos no nulos, con representantes centrados $h=mr\bmod q$, $h'=mr'\bmod q$, se tiene
$hr'-h'r=j_0 q$, $0<|j_0|\le2rr'/H_1$. La igualdad a cero es imposible porque $0<|h|<r/2$. Para cada $j_0$ hay a lo sumo una pareja, pues $h$ queda fijado módulo $r$. Por tanto la suma con el factor $q$ es
\[
             \ll\frac{q}{rr'L_rL_{r'}}\frac{rr'}{H_1}
                \ll \frac{H_1}{qrr'}\le\frac{n^{0{,}017}}{rr'} .
\]
El término constante es menor. Esto prueba la afirmación. Para $r=r'$ se usa directamente $\sum_t|G_r(t)|^2\ll_\kappa q/(r^2 L_r)$.

Con cuatro etiquetas distintas, una arista del resto en cualquiera de las seis posiciones cuesta por (16), después de sumar, $O_{\kappa,M}((1+\log n)^4 n^{-0{,}007})$. Los términos con $r=r'$ cuestan $O_\kappa(n^{-0{,}085}+n^{-u})$ en total por la suma de las energías y de los factores centrales. Para $p=p'$ y $r\ne r'$ el coste es $O_\kappa(n^{-u}+K^{-1}(1+\log n)^4n^{0{,}017})$. Estas cotas permiten cualquier exclusión adicional ya impuesta antes de la terna, pues se suman los módulos **después** de tomar la media de cada cuaterna. Absorbiendo los logaritmos se concluye (17). Se puede excluir también una unión de un número fijo de grafos de (3), usando familias de signos independientes por grafo y sumando los costes de los restos.

La distinción entre (15) y (17) es esencial. Una media pequeña del error por cuaterna no autoriza a descartar esas cuaternas una vez observado el signo del producto en cada terna.

### 5.4. Si se permite un paso negativo

Para una consulta $\Omega$ arbitraria se puede limpiar incluso un grafo común cualquiera de masa $o(1)$ al promediar en $q$ y completar el conjunto de pendientes. Aquí sí se cambia la familia de ternas. Para cada $a_0\in\mathbb F_q^\times$ elijo un representante coprimo $1\le d\le\lfloor\sqrt q\rfloor$, $0<|f|\le\lfloor\sqrt q\rfloor$, $f/d=a_0$. En efecto entre los $\lfloor\sqrt q\rfloor+1$ puntos $i a_0$ con $0\le i\le\lfloor\sqrt q\rfloor$ hay dos a distancia circular $\le q/(\lfloor\sqrt q\rfloor+1)<\sqrt q$. Se ordenan por su índice y se divide por el máximo común divisor. Se puede preferir un representante positivo si existe. La cuenta de divisor único no cambia, y (15) vale porque la inyección de §4.2 sigue valiendo por elección de una sola pareja por pendiente.

Sea $\mathcal B$ cualquier grafo de masa $\eta=\sum_{(p,r)\in\mathcal B}1/(pr)$ sobre $P$, elegido con las clases inferiores y común a todos los módulos. Llamo malas a las cuaternas con una repetición o alguna de las seis aristas en $\mathcal B$. Se tiene
\[
  \sum_{q\in Q}\frac1q\max_{A,z,\Omega}
    \sum_{\text{malas}}
     \left|\mathbb E_{a_0,j} Z_{pr}\overline{Z_{p'r'}}\right|
                 \ll_\kappa \eta+n^{-0{,}085} .
\]
En efecto la inyección es ahora una biyección, así que a $Z^c_{pr}\overline{Z^c_{p'r'}}$ hay que añadir exactamente
\[
  \frac1{q-1}\sum_{y\ne z} X'_p(y)\overline{X'_{p'}(y)}
                        \sum_{t\ne0}G_r(t)\overline{G_{r'}(t)} .
\]
Se conserva la cota de §5.3 para el primer factor. Para el segundo, por Parseval, basta $O_\kappa(1/(rr')+q\sum_m T_r(m)T_{r'}(m))$. Para $r\ne r'$ afirmo
\[
     \sum_{q\in Q}\frac1q\ q\sum_m T_r(m)T_{r'}(m)\ll1/(rr').
\]

En una escala $q\in[Q_0,2Q_0)$ de la franja, para cada entero $0<|j_0|\le2rr'/H_1<r$ de §5.3 la condición $hr'\equiv j_0q\bmod r$, $|h|\le2r Q_0/H_1$ deja $O(r Q_0/H_1)$ clases posibles de $q$ módulo $r$. Cada clase aporta $O(Q_0/(r\log n))$ primos. Para justificar esta última cota sigo la criba elemental de [B-259, §2.1](../espectro_farey/informe.md). Con $L=Q_0/r\gg n^{0{,}264}$ y $Y=\lfloor L^{1/8}\rfloor<r$, uso los libres de cuadrados $m\le Y$. Pongo $G_0=\sum_m1/\varphi(m)\gg\log Y$, pues en la suma armónica se pierde una proporción a lo sumo $\sum_{j\ge2}j^{-2}<1$ al quitar los múltiplos de cuadrados. Con $\mu$ la función de Möbius, $\varphi$ la de Euler,
\[
 y_m=\frac{\mu(m)}{\varphi(m)G_0},\qquad
 \lambda_d=d\sum_{d\mid m}\mu(m/d)y_m,\quad d\le Y\text{ libre de cuadrados}.
\]
Entonces $\lambda_1=1$, $|\lambda_d|\le Y$ y por inversión
\[
 \sum_{d,e}\frac{\lambda_d\lambda_e}{[d,e]}
  =\sum_m\varphi(m)\left(\sum_{m\mid d}\lambda_d/d\right)^2=1/G_0
\]
al expandir el máximo común divisor en el numerador. Aquí $[d,e]$ es el mínimo común múltiplo. En $O(L)$ términos consecutivos de la progresión de paso $r$, los múltiplos de $[d,e]$ se cuentan con error a lo sumo uno. Por tanto la suma de $(\sum_{d\mid x}\lambda_d)^2$ es $O(L/G_0+Y^4)$ y cada primo contado aporta uno. Esto prueba la cota.

Hay a lo sumo una pareja $(h,h')$ por $j_0,q$. Así las coincidencias en la escala son $O(rr'Q_0^2/(H_1^2\log n))$, cada una de peso $\ll H_1^2/((rr')^2 Q_0^2)$ al cancelar $q$ contra $1/q$. Se suman $O(\log n)$ escalas. Ahora se pueden sumar los mayorantes para etiquetas distintas en cualquier par prohibido con coste $O_\kappa(\eta)$, y en $p=p'$ con coste $O_\kappa(n^{b-1})$. En $r=r'$ se usa la suma de las energías de §5.1. La cota es uniforme en las consultas porque los mayorantes ya no dependen de $z,\Omega$ y hay solo dos orientaciones. La factorización exacta de esta variante no se atribuye al subconjunto de las pendientes positivas de §5.3.

## 6. De polinomios casi constantes a la forma completa

La prueba siguiente evita buscar un subespacio por tanteo. Para una matriz hermítica de Toeplitz $E=(e_{i-i'})$ y un polinomio trigonométrico real $P(t)=\sum_{|w|<k} a_w e(wt)$ escribo
\[
 [E,P]=\sum_{|w|<k} e_w a_w,\qquad
 b_\tau(E)=\min_{\substack{0\le P\le1\ \text{en todo el círculo}\\
                           \int P\ge1-\tau}} [E,P],\qquad 0<\tau<1/4 .
\]
La convención da $[v_xv_x^*,P]=P(x/n)$ y $[\mathrm{Id},P]=\int P$. Se exige la cota escalar solo contra polinomios que se apartan de uno en masa a lo sumo $\tau$. El conjunto es compacto porque los coeficientes están acotados, y $|b_\tau(E)-b_\tau(E')|\le |E-E'|_{\rm d}$ por Parseval. A continuación doy una implicación determinista para **cada** matriz, sin suponer que provenga de una fila.

### 6.1. Las entradas no diagonales

Para $u(t)=(e(i t))_{0\le i<k}/\sqrt k$ pongo
\[
 \Phi_E(t)=\sum_{|w|<k}(1-|w|/k)e_w e(-wt),\qquad
 F_E(t)=e_0/2+\sum_{1\le w<k}e_w e(-wt).
\]
La primera función es $u(t)^*E u(t)$. Si $t\ne s$ en el círculo, la suma geométrica por diagonales da
\[
 u(t)^* E u(s)=
 \frac{F_E(t)+\overline{F_E(s)}
       -e(k(s-t))(F_E(s)+\overline{F_E(t)})}{k(1-e(s-t))}.
\]
En efecto, para $w\ge0$ queda $e_w e(-wt)\sum_{j=0}^{k-1-w}e(j(s-t))$ antes de dividir por $k$, y para $w<0$ se intercambian los extremos con conjugación.

Si los puntos $t_i$ se separan circularmente al menos $D/k$ y $U$ tiene columnas $u(t_i)$, hay una constante absoluta $C\ge1$ tal que
\[
 \boxed{\quad
 \|U^*EU-\operatorname{diag}(\Phi_E(t_i))\|_{\rm op}
              \le \frac{4C}D\max_i |F_E(t_i)|,\qquad
 \|U^*U-\mathrm{Id}\|_{\rm op}\le 2C/D .
 \quad}                                                               \tag{18}
\]
Para probarlo basta acotar por $C/\delta$ la matriz $J_{ij}=1/(1-e(t_j-t_i))$ con diagonal cero y separación $\delta=D/k$. Los cuatro productos con diagonales en la fórmula anterior dan entonces la primera desigualdad. La segunda usa $E=\mathrm{Id}$. Con dos o más puntos, redondeo a la malla de $N=\lceil4/\delta\rceil$ puntos. En la malla completa la matriz es circulante. Sus valores propios son $\lambda_m=\sum_{h=1}^{N-1}e(mh/N)/(1-e(h/N))$. Se tiene $\lambda_0=(N-1)/2$ por parejas y $\lambda_{m+1}-\lambda_m=-\sum_{h=1}^{N-1} e(mh/N)$, luego la norma es $\le N$, también al restringir filas y columnas. Al deshacer el redondeo cada entrada cambia en $O(1/(N\|t_j-t_i\|^2))$ por la derivada, pues los recorridos no se acercan a cero en más de $\delta/4$. En cada fila y columna la suma de módulos es $O(1/(N\delta^2))$ por la separación. Cauchy con esos pesos da la cota de operador requerida. Con un solo punto no hay términos cruzados.

### 6.2. Un criterio escalar sin cota de traza superior

Sea $D_\tau=\lceil 10000 C/\tau^2\rceil$ con $C$ de (18). Si $k/K\le\tau/200$ y $k$ es suficientemente grande,
\[
 \boxed{\quad b_\tau(E)\ge\tau\ \Longrightarrow\quad
 \begin{array}{l}
  \text{existen al menos }\tau k/(20D_\tau)\text{ sitios de }I_{qz}\\
  \text{separados circularmente en } x/n \text{ por }D_\tau/k,\\
  E\ \succeq\ (\tau^2/8)\mathrm{Id}\ \text{en el espacio generado por sus }v_x .
 \end{array}\quad}                                                     \tag{19}
\]
La dimensión es el número de sitios elegidos. La separación en índices de la fila es al menos $D_\tau K/k$. La prueba usa una medida positiva auxiliar solo para seleccionar las sondas.

Para una medida positiva finita $\omega$ en el círculo escribo $C(\omega)$ para la matriz de diagonales $\int e(wt)d\omega(t)$. Es positiva semidefinida. Afirmo que, bajo la hipótesis de (19), existen $\lambda\ge0$ y medidas atómicas positivas finitas $\omega_+,\omega_-$ con
\[
       E=\lambda\mathrm{Id}+C(\omega_+)-C(\omega_-),
       \qquad (1-\tau)\lambda-|\omega_-|\ge\tau .
\]
En efecto las parejas $(E',b)$ con tal representación sustituyendo $E$ por $E'$ y el mínimo exigido a $(1-\tau)\lambda-|\omega_-|$ por $b$ forman un cono convexo cerrado. Para ver el cierre, $e'_0-b\ge\tau\lambda+|\omega_+|$ y después se acota $|\omega_-|$ por la diagonal central. Los momentos de medidas atómicas de masa acotada forman un compacto. Cada lista es suma de un número acotado de átomos, pues si los vectores de momentos son linealmente dependientes sobre los reales, una relación permite bajar un peso a cero conservando los otros no negativos y sin cambiar la lista, incluida la masa. Basta entonces compactar los pesos y los puntos.

Si $(E,\tau)$ estuviese fuera, la separación por un funcional real daría $[E',P]-s b\ge0$ en el cono y $[E,P]-s\tau<0$. Basta proyectar sobre el punto más cercano del cono en dimensión finita y usar la desigualdad del mínimo sobre segmentos. Toda forma real sobre las diagonales hermíticas se escribe así con $P$ real. La semirrecta $b\le0$ para la matriz cero da $s\ge0$. Probar con un átomo de cada signo y con la parte escalar da $0\le P\le s$ e $\int P\ge s(1-\tau)$. Luego $s>0$ y $P/s$ contradice $b_\tau(E)\ge\tau$. Queda la representación.

Así $\lambda\ge\tau$ y
\[
        E\succeq\lambda(\mathrm{Id}-W),\qquad
        W=C(\omega),\quad \omega=\omega_-/\lambda,\quad
        |\omega|\le1-\tau .
\]
Como $\Phi_W\ge0$ y $\int\Phi_W=|\omega|$, el conjunto $\Phi_W\le1-\tau/2$ tiene longitud al menos $\tau/(2-\tau)\ge\tau/2$. Necesito además muchos puntos con $|F_W|\le400/\tau$. Doy la prueba de la cota sin factor $\log k$.

Para $\nu=\sum_j m_j\delta_{x_j}$ positiva atómica finita de masa $m$, con átomos distintos y pesos positivos, la función $H_\nu(t)=\sum m_j\cot\pi(t-x_j)$ satisface para $y>0$
\[
       |\{t: |H_\nu(t)|>y\}|\le 2m/(\pi y)
\]
donde las barras del lado izquierdo miden longitud. Si hay átomos, en cada intervalo circular $(x_j,x_{j+1})$ ordenado en sentido creciente baja de $+\infty$ a $-\infty$ y alcanza $y$ en un único $b_j$. Con $z=e(t)$, $\xi_j=e(x_j)$, la ecuación es
\[
 y\prod_j(z-\xi_j)
  -i\sum_j m_j(z+\xi_j)\prod_{l\ne j}(z-\xi_l)=0 .
\]
Los coeficientes extremo y principal dan $\prod_j e(b_j-x_j)=(y+i m)/(y-i m)$. La suma de los largos positivos $b_j-x_j$ es menor que uno y vale por tanto $\pi^{-1}\arctan(m/y)$. Esta es la longitud para la cola superior. La inferior se obtiene por reflexión. La medida nula es inmediata.

Fuera de los átomos
\[
 F_W(t)=\int\left(\frac{1-e(k(x-t))}{1-e(x-t)}-\frac12\right)d\omega(x).
\]
Uso $1/(1-e(s))=1/2+(i/2)\cot(\pi s)$. Queda una parte de módulo $\le1$ y a lo sumo cinco transformadas de cotangente con multiplicadores de módulo $\le1/2$. En efecto se separan las partes reales e imaginarias positivas y negativas de $e(kx)\omega$ y se conserva la de $\omega$. Las cinco medidas tienen masa a lo sumo uno. Para $M\ge4$, si $|F_W|>M$ alguna de ellas supera $M/5$ en módulo. La longitud excepcional es $\le25/M$, en particular $\le\tau/16$ para $M=400/\tau$.

El conjunto simultáneo tiene longitud al menos $7\tau/16$. Su frontera se encuentra entre los ceros de $\Phi_W-1+\tau/2$ y de $|F_W|^2-(400/\tau)^2$. Son polinomios trigonométricos de grado $\le k-1$ con a lo sumo $2(k-1)$ ceros cada uno, omitiendo los idénticamente nulos. Cada intervalo de $[0,1]$ contiene $K$ veces su longitud más un error de a lo sumo dos sitios $x/n$ de la fila, por el paso $1/K$. Contando solo los intervalos abiertos entre ceros hay al menos $\tau K/4$ sitios para $k/K\le\tau/200$ y $k$ grande. Elijo de modo voraz sitios separados por $D_\tau/k$. Cada elección retira a lo sumo $2D_\tau K/k+4$ sitios. Quedan seleccionados al menos $\tau k/(20 D_\tau)$.

Por (18), $U^*(\mathrm{Id}-W)U$ tiene mínimo de la forma en vectores unitarios al menos
\[
         \tau/2-2C/D_\tau-1600 C/(\tau D_\tau)\ge\tau/4.
\]
El Gram de $U$ está entre $\mathrm{Id}/2$ y $2\mathrm{Id}$. Multiplicando por $\lambda$ y pasando a la norma de los vectores en la imagen de $U$ se obtiene (19). Este argumento explica el papel de la parte no diagonal. Una sola cota para $\Phi_E$ no controla la suma geométrica con extremos distintos.

### 6.3. El orden de los cuantificadores y el margen

Fijo de una vez para cada $q$ la consulta $\Omega_q$ de §4.2, sin clases ni residuo. Se puede reemplazar por dos intervalos opuestos excluyendo el cero, pues el tamaño sigue en los límites. El siguiente enunciado escalar sería suficiente. Existen constantes $0<\tau<1/4$, $\rho,\gamma,\eta>0$ y $0<\kappa\le\tau/400$ tales que para todo $n$ suficientemente grande y toda elección inferior con $w_P\le\rho$,
\[
 \boxed{\quad
 \sum_{\substack{q\in Q:\\
   \min_z\ \max_A\Pr_{d,f,j}\{b_\tau(T^0_{A,q,z,\Omega_q})\ge\tau\}
                         \ge\eta}}\frac1q\ \ge\gamma .
 \quad}                                                               \tag{20}
\]
Solo intervienen los modos de la primera entrada en esta prueba. El orden y las constantes importan. La elección de $A$ es previa a los pasos, y para una terna que pase la prueba la desigualdad debe valer para **todos** los polinomios del mínimo.

Por (19), cada éxito da una cuota de dimensión proporcional y una cota por abajo de la forma completa de $T^0$. Si $w_P\to0$, (12) y la continuidad de $b_\tau$ implican que en esos módulos, salvo masa $o(1)$, se tendría para cada $z$ con el mismo $A$ una fracción al menos $\eta/2$ de ternas con $b_{\tau/2}(T)\ge\tau/2$. Basta que $|T-T^0|_{\rm d}\le\tau/2$ y recordar que el mínimo con $\tau/2$ se toma en un conjunto menor. Por (19) se obtiene allí el subespacio pedido en §9.2 de B-296 para la matriz de clases originales, sin exigir que el espacio sea idéntico al de la matriz plana.

La deducción de visitas desde (20) tiene una versión más fuerte que descontar el error de (13) por autovalor. Si $K L_A(z)\le\tau k$, el polinomio
\[
           P(t)=u(t)^*P_0 u(t)
\]
cumple $0\le P\le1$ e $\int P=\operatorname{tr}P_0/k\ge1-\tau$. Por la definición de los coeficientes,
\[
 [T,P]=k^{-1}\operatorname{tr}(P_0 T)
        =s_A k^{-1}\operatorname{tr}P_0+\operatorname{Re}M_* .
\]
Se tiene $\mathbb E|M_*-X'(z)|^2\ll_\kappa n^{-0{,}261}$ por (14) y §5.1. La misma estimación vale para $T^0$, cambiando la síntesis de la segunda entrada por la de $1_{\Omega_q}/|\Omega_q|$, que también vale uno en cero y tiene energía $O_\kappa(1)$. Por (11) y la anulación en los sitios ocupados, $X'(z)=-s_A k^{-1}\operatorname{tr}P_0+o(1)$ uniformemente, sin requerir rango $k-o(k)$. Luego para las dos matrices la probabilidad de pasar la prueba es $o(1)$. Así (20) fuerza, en cada fila de sus módulos, $L_P(z)>\tau k/K\ge\tau\kappa/2$ eventualmente. Este paso funciona incluso si el umbral de (19) es mucho menor que el error cuadrático de (13).

De hecho (20) con parámetros existenciales es equivalente a
\[
             \liminf_n\inf_{(a_p)}
              \left(w_P+\sum_{q\in Q}\frac{\min_z L_P(z)}q\right)>0 ,
\]
la condición (27) de B-296. Una dirección acaba de verse. Para la otra, si $0<c<1$ es cota inferior eventual, al tomar $\rho=c/2$ hay masa $\ge c/8$ de módulos con $\min_z L_P(z)\ge c/4$, pues $s_Q<1$ y $L_P\le2$. En cada fila alguna mitad tiene $L_A\ge c/8=\delta$. Para cualquier polinomio de la prueba,
\[
 [R(z),P]=T_q(D_A Z P(x/n))(z)
             \ge L_A(z)-\tau-O(k/K)-o(1).
\]
En efecto se sustituye $D_A$ por $U_A$ por positividad, el coste de los extremos de $Z$ es $O(H/n+1/K)$ y el de $1-P$ es a lo sumo su integral más $O(k/K)$. Para esto último se integran entre cero y uno las longitudes de los conjuntos de nivel, cada uno con $O(k)$ intervalos por la misma cuenta de raíces que en §6.2. No se usa un control de los grados de los sitios.

Tomo $\tau=\delta/8$ y después $\kappa$ fijo tan pequeño que $k/K\le\tau/400$, el término $O(k/K)$ sea menor que $\delta/8$ y $120\sqrt\kappa<\delta^2/64$. Por (13), la probabilidad de $|T^0-R|_{\rm d}>\delta/4$ es $<1/2$ eventualmente. Entonces $b_\tau(T^0)\ge\tau$ con probabilidad $\ge1/2$, lo que da (20). Incluso se puede exigir $b_\tau(T)\ge\tau$ a la vez con probabilidad positiva fija por la misma cota para $T$, tomando $\kappa$ algo menor. Junto con §6.2, esto prueba que la restricción a formas completas sobre sondas separadas no pierde la implicación a partir de visitas de densidad fija.

Finalmente, si se probase (20), para clases altas arbitrarias $b_q$ se tendría
\[
 w_{P\cup Q}\ \ge\ w_P+\sum_{q\in Q}\frac{L_P(b_q)}q
                 \ \ge\ \gamma_*=\min(\rho,\gamma\tau\kappa/2)
\]
por la desigualdad puntual $D_{P\cup Q}-U_{P\cup Q}\ge D_P-U_P+U_P D_Q$. El corte $c_0=\exp(-1-\gamma_*/2)<1/e<u$ incluye ambas franjas. Las clases de todos los primos en $(n^{c_0},n]$ aportan a lo sumo $(1+\gamma_*/2+o(1))n$ incidencias por §1 y $\pi(n)=o(n)$. Como el exceso no decrece al añadir clases, quedarían al menos $(\gamma_*/2-o(1))n$ huecos. Por monotonía se seguiría $\limsup\varepsilon_n\le c_0$. Es una deducción **condicional**.

## 7. Grandes valores individuales con rango pequeño en filas del intervalo

Presento una falsación del paso que reemplazaría la prueba uniforme de (20) por una cuota de valores $\Phi_T$ o $\Phi_{T^0}$ grandes. Se puede partir de **cualquier** elección de clases bajas y prescribir una lista de hasta $D=\lfloor n^{0{,}00025}\rfloor$ primos distintos de $Q$. Para cada uno se escoge luego un residuo, antes de las ternas. Admite cualquier escala fija de §4 o $\kappa=1/\log n$.

**Construcción.** Para cada $q$ de la lista elijo por la media un $z_q$ con $T_q D_P(z_q)\le s_P+o(1)$ en la elección inicial. Retiro las etiquetas que visitan alguna fila elegida. Son $O(D n^{1-a})$ en total. En cada fila considero los índices consecutivos $i$ de sus sitios $x_i$, con $x_{i+1}-x_i=q$. Cada $D$ índices formo una pareja de sitios de índices $i,i+\Delta_q$, donde $\Delta_q$ es el entero más cercano a $K/(2k)$. Omito las parejas que salen de la fila, tocan $Z\ne1$ o comparten un sitio con otra fila elegida. Se tiene $1\le\Delta_q<D/2$ eventualmente. Dos filas de módulos distintos tienen a lo sumo un punto común porque $qq'>n$. Los extremos con $Z\ne1$ son $O(H/q+1)=o(K)$ sitios por fila. En particular salvo $o(K)$ índices de cada fila hay una pareja conservada con ambos índices a distancia $\le2D$, pues cada cruce suprime a lo sumo una pareja y deja a lo sumo $O(D)$ índices afectados, con $D^2=o(K)$.

En **cada mitad** asigno $D^3$ primos diferentes a cada sitio de las parejas conservadas, siempre nuevos, eligiendo como clase la del sitio. El coste total de etiquetas, incluidas las retiradas, es
\[
             O(D^3 n^{1-a})=O(n^{0{,}36775})=o(n^u).
\]
Cada mitad aporta $\gg n^u$ etiquetas por su masa recíproca. En el momento de plantar en $x_i$ descarto también los primos que tocarían otra fila elegida. Son $O(Dn^{1-a})$, pues cada diferencia de $x_i$ con un sitio de otra fila es no nula de módulo $\le n$ y tiene a lo sumo dos divisores primos de $P$. En la propia fila no hay segunda visita por $pq>n$. Para cada etiqueta retirada que quede sin usar se elige una clase que evite todas las filas, pues el total de sitios prohibidos es $O(D n^{1-a})<p$. Así las visitas son exactamente las plantadas, con una sola clase por primo.

El cambio en $w_P$ es $o(1)$, pues la función $(D_P-1)_+$ es de Lipschitz uno y cada clase alterada cuesta a lo sumo $2/p+2/n$. La misma cota sirve con clases altas fijas, y sustituir las clases de los módulos elegidos por los $z_q$ cuesta también $o(1)$. Si había una sucesión de pérdida decreciente, se conserva esa propiedad. La construcción no presupone su existencia.

**Contraste.** En cada fila elegida, para ambas mitades $K L_A=O(K/D)=o(k)$ y $\operatorname{rango}R=o(k)$. Sin embargo para los índices cubiertos por la proximidad de una pareja se tiene
\[
 \Phi_R(x_i/n)
 \ \ge\ \frac{D^3}{Kk}
       \sum_{j\in\{j_0,j_0+\Delta_q\}}
        \frac{\sin^2(\pi k(i-j)/K)}{\sin^2(\pi(i-j)/K)}
       \ \gg\ D K/k .
\]
En el cociente con $i=j$ se usa el valor límite $k^2$. Los denominadores son $\ll D^2/K^2$ y la suma de los numeradores es al menos $1-|\cos(\pi k\Delta_q/K)|\ge1/2$, también si uno de ellos vale cero. Es importante usar dos sitios para no depender de ceros de la suma geométrica.

Para $E=T-R$ o $T^0-R$, una cota por muestreo es
\[
 \frac1K\sum_{x\in I_{qz_q}} |\Phi_E(x/n)|^2\ll |E|_{\rm d}^2 .
\]
En efecto, para $f=\Phi_E$ integro desde cada sitio en un arco de longitud $1/K$, acotando la variación de $|f|^2$ por la integral de $2|f f'|$. Los arcos se superponen a lo sumo dos veces. Por Cauchy y Parseval, $\|f'\|_2\le2\pi k\|f\|_2$, $\|f\|_2\le|E|_{\rm d}$. Queda la cota ya que $k/K\le1$. Por (13) y Markov, en una proporción $1-o(1)$ de las ternas, simultáneamente para $T,T^0$ los valores individuales tienden a infinito en todos salvo $o(K)$ sitios. Las proporciones son por fila y consulta previa. Las cotas de (11), (9) y la prueba de (13) son uniformes también para $\kappa=1/\log n$, pues el error de potencia de (9) es $o(\alpha)$.

En cambio con $\kappa$ fijo la prueba $b_\tau\ge\tau$ fracasa para casi todas las ternas por la proyección de §6.3. Además, para $E=T-R$ o $T^0-R$, la fracción de autovalores de $R+E$ mayores que $\epsilon>0$ es a lo sumo
\[
      \operatorname{rango}(R)/k+|E|_{\rm d}^2/\epsilon^2 .
\]
Basta intersecar el espacio espectral con el núcleo de $R$ y sumar los cuadrados de las normas de $E$ sobre una base ortonormal de la intersección. Por (13) se puede hacer la fracción media menor que cualquier cuota fija prefijada tomando $\kappa$ fijo suficientemente pequeño. Para $\kappa=1/\log n$ la fracción tiende a cero para casi todas las ternas, para cada $\epsilon$ fijo. Así los valores individuales engañan incluso cuando se conoce el signo y se prueban ambas mitades. La lista tiene masa de recíprocos $o(1)$ y no impugna la posibilidad de (20) para una masa fija.

## 8. Qué cambia con un reparto sin repeticiones

Hay una variante en que **sí** bastan valores individuales grandes, aun exigiendo volver luego a subespacios de la matriz original. Se paga que la primera entrada necesita las listas de propietarios. Reparto una vez los sitios de $U_P$ en conjuntos disjuntos $Y_p\subset\{X_p=1\}\cap I$ antes de elegir los módulos altos, como en [B-296, §2](../cuentas_signo/informe.md). Incluso basta la regla fija de dar cada sitio al menor primo que lo visita. Sea $Y_A=\bigcup_{p\in A}Y_p$ y
\[
      R^Y(y)=T_q(1_{Y_A} Z v_xv_x^*)(y),\qquad
      \overline R^Y=\mathbb E_y R^Y(y).
\]
No hay que suponer que $R^Y(z)$ esté cerca de $R(z)$ en las filas elegidas. La plantación de §7 muestra el peligro de hacerlo.

### 8.1. Energía de una lista de diagonales en módulos primos

Para **cualquier** función $V$ sobre $I$ común a todos los módulos, escribo $\widehat V(\xi)=n^{-1}\sum_I V(x)e(-x\xi)$. A escala fija $0<\kappa\le1/16$, para $n$ suficientemente grande en función de $\kappa$,
\[
 \boxed{\quad
 \sum_{q\in Q}\frac1q\sum_{1\le l<q}\sum_{|w|<k}
     |\widehat V(l/q-w/n)|^2
       \ll \kappa^{3/4}\frac1n\sum_I |V(x)|^2 .
 \quad}                                                               \tag{21}
\]
La constante es absoluta. La exclusión de $l=0$ es indispensable. La cota usa que los módulos son primos, y que un mismo $V$ se mantiene al variar $q$. Aplicar por separado a cada $w$ la separación de las fracciones reducidas daría una pérdida al sumar las escalas.

**Prueba.** En un módulo las frecuencias se separan circularmente al menos $1/n$. Si un arco de longitud $1/n$ centrado en una de ellas contiene $\xi$, hay un entero $m$ no divisible por $q$ con $|q\xi-m|\le2\kappa$. Voy a probar que en cada escala $q\in[Q_0,2Q_0)$ de la franja, uniformemente en $\xi$, hay
\[
               O(\kappa^{3/4} Q_0/\log n)
\]
primos de ese tipo. Las escalas se inician en $n^a$ y se duplican hasta cubrir $Q$.

Usaré la criba de §5.4 para una progresión de paso entero $d$ en clase coprima con $d$, en un intervalo de longitud $L$ con $L/d\ge n^{0{,}29}$. Los primos de la escala son $O(L/(\varphi(d)\log n))$ si $L/d\le 10 n$ como en las aplicaciones. En aquella prueba se toma $Y=\lfloor (L/d)^{1/8}\rfloor$, conservando solo los libres de cuadrados coprimos con $d$. La suma armónica de **todos** los libres de cuadrados hasta $Y$ es a lo sumo $G_0\prod_{p\mid d}(1+1/p)\le G_0 d/\varphi(d)$ al separar los factores comunes con $d$. Esto da la cota, pues la familia sigue cerrada por divisores y el paso es coprimo con los mínimos comunes múltiplos empleados. También uso $d/\varphi(d)\le \tau_0(d)\ll d^{1/8}$, con $\tau_0$ el número de divisores. Para todo primo suficientemente grande $e+1\le2^e\le p^{e/8}$ y para cada uno de los demás el cociente está acotado al variar $e$.

Por el principio del palomar en una partición en $\lfloor\sqrt{Q_0}\rfloor$ intervalos iguales, aplicado a los múltiplos de $\xi$ desde cero hasta ese índice, escribo
\[
 \xi=c/d+\theta,\quad (c,d)=1,\quad
 1\le d\le\sqrt{Q_0},\quad |\theta|\le 2/(d\sqrt{Q_0}).
\]
Si $d\ge1/(4\kappa)$, divido la escala en tramos de longitud $L=\kappa d\sqrt{Q_0}$, alargando el último para acotar. La variación de $q\theta$ es $\le2\kappa$ en un tramo. Los residuos $cq\bmod d$ normalizados por $d$ deben caer en un arco de longitud $\le8\kappa$ y ser coprimos con $d$ porque $q>d$ es primo. Por inclusión y exclusión sobre los divisores hay a lo sumo
\[
    8\kappa\varphi(d)+O(\tau_0(d))
                  \ll\kappa^{3/4}\varphi(d)
\]
posibilidades, usando $\tau_0(d)/\varphi(d)\ll d^{-3/4}$. La criba por clase y la suma en $O(Q_0/L)$ tramos dan la cuenta requerida.

Si $d<1/(4\kappa)$, pongo $B_0=Q_0|\theta|$. La existencia de un primo contado implica $B_0\ge1/(4d)$. En efecto para $d>1$ la distancia de $cq/d$ al entero más cercano es al menos $1/d$, y para $d=1$ el entero permitido dista de $cq$ al menos uno porque se excluyen los múltiplos de $q$. Así $2B_0\ge1/d-2\kappa$. En particular $B_0>\kappa$. Para $r=q\bmod d$ en $[0,d)$ escribo $m'=m-c(q-r)/d$. Se tiene
\[
 |m'-cr/d|\le2B_0+2\kappa\le4B_0 .
\]
Hay $O(dB_0)$ parejas $(r,m')$, pues los enteros $dm'-cr$ las determinan. Para cada pareja los $q$ están en un intervalo de longitud $4\kappa/|\theta|$ en la clase $r\bmod d$. La longitud dividida por $d$ es al menos $2\kappa\sqrt{Q_0}$ y a lo sumo $16\kappa Q_0$. Descartando las clases no coprimas, la criba da en total
\[
            \ll\frac{\kappa Q_0}{\log n}\frac d{\varphi(d)}
            \ll\frac{\kappa^{3/4} Q_0}{\log n}.
\]
En ambos casos se cumple el mínimo exigido a la longitud dividida por el paso para todo $n$ suficientemente grande.

La multiplicidad de los arcos de longitud $1/n$ con peso $1/q$ es por tanto $O(\kappa^{3/4})$ al sumar $O(\log n)$ escalas. En cada arco se acota el cuadrado de la muestra de $\widehat V$ por $n$ veces su integral cuadrática en el arco más la integral allí de $2|\widehat V'||\widehat V|$. Por Parseval y Cauchy, $\|\widehat V'\|_2\le2\pi n\|\widehat V\|_2$. Esto prueba (21). En un único módulo, sin el peso $1/q$, vale la misma cota con factor constante en lugar de $\kappa^{3/4}$, por separación.

### 8.2. Una matriz con los propietarios verdaderos

Reemplazo $C_p(l)$ en §4.2 por cero para $l=0$ y, para $1\le l<q$, por la matriz con diagonales
\[
  c^Y_{p,l,w}=\frac{e_p(h a_p\bar q)}n
       \sum_{x\in Y_p}Z(x)e\left(-x\left(\frac h{pq}-\frac wn\right)\right),
 \quad h=lp-cq,\quad 1\le c<p,\quad |h|<q .
\]
Para $c$ sirve el entero más cercano a $lp/q$ entre los permitidos. Se tiene $p\nmid h$. Al sustituir $x\equiv a_p\bmod p$ se comprueba que son los coeficientes exactos de las visitas ponderadas con dueño $p$. No es necesario recortar los $h$ grandes. Llamo $T^Y,T^{Y,0}$ a las dos matrices que resultan, con la misma adición $s_A\mathrm{Id}$ y con la segunda entrada respectiva de §4.2. Para cualquiera de las dos, denotada aquí por $T^\natural$, se cumple
\[
 \boxed{\quad
 \sum_{q\in Q}\frac1q\max_{A,z,\Omega}
    \mathbb E |T^\natural-R^Y(z)|_{\rm d}^2
       \ll \kappa^{1/4}+w_P+o_\kappa(1).
 \quad}                                                               \tag{22}
\]
Las constantes de $\kappa^{1/4}$ y $w_P$ son absolutas. Se admite cualquier reparto previo. No se toma un supremo sobre repartos dentro de la suma.

La síntesis de la primera entrada es $R^Y(y)-\overline R^Y$. Por Parseval, (21) con $V=1_{Y_A}Z$ da cota $O(\kappa^{3/4})$ para la suma ponderada de las energías de las diagonales. Con la inyección de §4.2 y el coste $640/\sqrt\kappa$ de la segunda entrada queda $O(\kappa^{1/4})$ para el error cuadrático respecto de $s_A\mathrm{Id}+R^Y(z)-\overline R^Y$.

Para la media, uso provisionalmente matrices de tamaño $2k$ con las mismas definiciones. Se tiene $0\preceq\overline R^Y\preceq\overline R\preceq s_A\mathrm{Id}+o(1)\mathrm{Id}$, donde $\overline R=\mathbb E_yR(y)$. En efecto el modo $l=0$ en (10) no aporta nada, también para $|w|<2k$, la cola tiene norma de operador $o(1)$ por la cota de entradas y $n^{-1}\sum_I Z v_xv_x^*\preceq\mathrm{Id}$ por ortogonalidad. Además
\[
 \frac{\operatorname{tr}(\overline R-\overline R^Y)}{2k}
      \le \frac1n\sum_I(D_A-1_{Y_A})\le w_P,\qquad
 \frac{\operatorname{tr}\overline R}{2k}=s_A+o(1).
\]
La desigualdad puntual usa $D_A-1_{Y_A}\le D_P-U_P$. La última igualdad se sigue del modo cero y de la masa de $Z$. Por tanto $\|\overline R^Y-s_A\mathrm{Id}\|_{\rm F}^2/(2k)\ll w_P+o(1)$ al sumar sobre los autovalores. Al volver a tamaño $k$ se controla $|\overline R^Y-s_A\mathrm{Id}|_{\rm d}^2$ por dos veces esta última cantidad, pues en el tamaño doble cada diagonal que interesa pesa al menos $1/2$. Esto da (22). Por la cota para un solo módulo al final de §8.1, el argumento de (12) da también la reducción de $T^Y$ a $T^{Y,0}$ con error cuadrático ponderado $o(1)$ si $w_P\to0$, a escala fija.

**Unicidad del divisor sin acortar la lista de pendientes.** Para conservar las dos ecuaciones aritméticas en $T^Y$, donde $|h|$ puede ser casi $q$, se puede cambiar de representantes de los tres coeficientes **a la vez**. Para cada terna de §4.2 considero en el cuadrado de lado $q$ los puntos
\[
       (i f/d,\ i j/d)\bmod q,\qquad 0\le i\le\lfloor n^{0{,}24}\rfloor .
\]
Una partición regular en rectángulos con lados a lo sumo $n^{0{,}528},n^{0{,}520}$ usa $O(n^{0{,}220})$ piezas. Restando dos puntos de una misma pieza, con diferencia de índices $d_*>0$, obtengo enteros $f_*,J_*$ de módulos a lo sumo esos lados, congruentes con $d_* f/d,d_* j/d$. Se tiene $f_*\ne0$, $1\le d_*\le n^{0{,}24}$. La restricción es ahora
\[
                q\mid d_* h r+f_* h' p-J_*pr.
\]
El entero es no nulo al reducir módulo $p$, y su módulo es
$O(n^{1{,}243}+n^{1{,}250}+n^{1{,}258})<n^{2a}$ eventualmente porque $|h'|<L_r\le n^{0{,}353}$. Sigue habiendo a lo sumo un divisor alto por ecuación para datos enteros fijos, y ambas ecuaciones deben dar el mismo. No se afirma coprimalidad con $r$ si $r\mid f_*$. Esto puede afectar a lo sumo una etiqueta $r$ por terna. El cambio conserva los pasos de la prueba de inyección porque solo reescribe la ecuación de modos.

### 8.3. Una condición diagonal para este reparto

Para cada fila se tiene
\[
 \frac1K\sum_{x\in I_{qz}}\Phi_{R^Y(z)}(x/n)
             \ \asymp\ T_q(1_{Y_A} Z)(z).
\]
Para verlo, la contribución normalizada por la masa de un sitio $y$ de la fila es
\[
             \frac1{Kk}\sum_{x\in I_{qz}}
                  \left|\sum_{i=0}^{k-1} e(i(y-x)/n)\right|^2.
\]
Es $O(1)$ por el muestreo de §7 aplicado al polinomio dentro del cuadrado. Es $\gg1$ por los $\gg K/k$ vecinos a distancia en índices $\le K/(4k)$ hacia el lado más largo de la fila, donde la suma tiene módulo $\gg k$ por la fórmula geométrica. Además $0\le\Phi_{R^Y}\ll1$ en los sitios de la fila, por el mismo mayorante aplicado en la otra variable y por $1_{Y_A}Z\le1$.

En consecuencia, otra condición equivalente a la positividad del ínfimo límite de §6.3 para $w_P+\sum_q q^{-1}\min_z L_P(z)$ es que para algún $\epsilon>0$ fijo y todo $\kappa$ fijo suficientemente pequeño, existan $\rho>0$ y un umbral de $n$ tales que, si $w_P\le\rho$, haya masa $\ge\epsilon$ de módulos donde para todo $z$ alguna mitad cumpla
\[
  \Pr_{d,f,j}\left\{
   \#\{x\in I_{qz}:\ \Phi_{T^{Y,0}}(x/n)\ge\epsilon\}
                                   \ge\epsilon K\right\}\ge\epsilon .
\]
Uso $\Omega_q$ fijo y un solo reparto previo, por ejemplo el del menor visitante. Vale igualmente con $T^Y$.

En efecto por (22) y el muestreo de §7 el coste cuadrático medio en los sitios de la diferencia de $\Phi_{T^{Y,0}}$ y $\Phi_{R^Y}$, sumado con $1/q$ tras el máximo en $A,z$ de la esperanza, es $\ll\kappa^{1/4}+\rho+o_\kappa(1)$. Tomando $\kappa$ y después $\rho$ suficientemente pequeños, salvo masa $<\epsilon/2$ el máximo es $<\epsilon^4/16$. Para cada fila que pasa el ensayo existe entonces una terna con al menos $\epsilon K/2$ sitios donde $\Phi_{R^Y}\ge\epsilon/2$, pues si no cada éxito costaría $\ge\epsilon^3/8$ en la media sobre sitios. Por la cota superior de la media esto implica $L_P(z)\gg\epsilon^2$. En la otra dirección, en los módulos con $\min_z L_P(z)\ge c/4$ de §6.3, una mitad tiene $T_q(1_{Y_A} Z)(z)\ge c/8-o(1)$ por disjunción. Las cotas de media y máximo dan umbrales fijos de valor y fracción de sitios para $\Phi_{R^Y}$. Se toma $\epsilon$ menor que la mitad de ambos umbrales y menor que $c/32$, y se usa el mismo coste de perturbación. En los módulos retenidos cada terna que falle el ensayo cuesta al menos $\epsilon^3$ en media sobre sitios, por lo que la probabilidad de éxito supera $1/2$.

Así hay una vuelta rigurosa desde una prueba individual de la variante sin repeticiones a las visitas, y desde ellas a (19) para las entradas originales a una escala suficientemente pequeña. La hipótesis de muchos valores grandes para el reparto sigue abierta. No se han intercambiado $D_A$ y $1_{Y_A}$ en el centro de una fila.


## 9. Procedencia, comprobaciones y relevo

Trabajé en la copia del encabezado, rama `r20/diagonal_fija`, sin remoto, sin cambiar coordinación, fuentes o Lean. Leí las instrucciones de entrada, el procedimiento, el estado v111, la ficha B-301, las fuentes indicadas y los relevos pertinentes. La lectura del diario, de la tabla de intentos y de otras investigaciones fue parcial. Consulté los posibles solapes de B-301 sin refrescar la caché ni sortear tareas. Al cotejar la entrega a las 12:26 UTC, `main` estaba en `2c051ff9583e82a46c3b8eb4e930fe4f010d5e45`, versiones 114/13/233. Revisé las rutas cambiadas, el cambio de estado y el alcance incorporado para B-298. La ficha, sus fuentes y sus seis controles seguían idénticos.

**Antecedentes.** El punto de partida es [B-296, §§4–7 y 9](../cuentas_signo/informe.md), con las dos orientaciones y el orden de consulta de [B-291](../pendiente_alta/informe.md). Para distinguir la propiedad de los sitios, la elección posterior y el movimiento de las parejas consulté [B-284](../ley_opciones/alcance.md), [ofertas reales](../ofertas_reales/alcance.md), [consultas distintas](../consultas_distintas/alcance.md) y [B-298](../fases_por_pareja/informe.md). El §2 adapta los argumentos de [copias de filas](../copias_filas/informe.md), [pendientes](../../../concentracion/ronda5/pendientes.md) y [momento de filas](../momento_filas/informe.md). La criba de §§5.4 y 8 sigue [espectro de Farey](../espectro_farey/informe.md). Los pasos utilizados se han reconstruido en esta nota. Las afirmaciones nuevas son pruebas escritas de autor, aún sin dictamen independiente.

Huellas SHA-256 de las fuentes de la ficha, los seis controles previos y el control propio.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
b45049c93f538b61b3656352a75c2748dc098a9e6b238ebb8f4f26c6b6727cfc  research/packets/cuentas_signo/informe.md
530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8  research/packets/pendiente_alta/informe.md
2839754cb539a79a87e99279c9546f99d59a8ca9d2b8ffd0c8064da9d6b5fc87  research/packets/ley_opciones/alcance.md
99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41  research/packets/ofertas_reales/alcance.md
c2016d8b3efec77eb74b2c5300124f036a7f94c24ec4a59e1c3eb493e52231b5  research/packets/consultas_distintas/alcance.md
6a5be6fcaa439cab6d60beafb69125f3cd8126e746e91d9e2b64c62cb523c4f8  research/packets/fases_por_pareja/informe.md
a08b93e800575a8600eb04b886e07d9ffb5e944219c5ba9016c9114435f7bba5  research/packets/cuentas_signo/verificar.py
b05e1ac9493e27c315d0783ed491286889c1baf5852ae3b0b16669fa9306af33  research/packets/pendiente_alta/verificar.py
aec9ecfb4a242830dda25921c1702fd06c7a351f61b700d2ef2b52ef37920ccd  research/packets/ley_opciones/verificar.py
71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c  research/packets/ofertas_reales/verificar.py
4b7bf7edf8182d4feca800d671cc5a83dcd30da343860105d2ece7608fd3aff6  research/packets/consultas_distintas/verificar.py
6854225806ee3d66e5b5a611016301d6eb229087a2687e18cf1feb2783136269  research/packets/fases_por_pareja/verificar.py
88a1f3e61eb07b1a133a0f35fd7c50ca217aef1bec0224879f3988e24724946c  research/packets/diagonal_fija/verificar.py
~~~

Con Linux x86_64, CPython 3.12.14 y Git 2.56.1, ejecuté cada proceso con límite individual de ocho segundos y `RLIMIT_AS=2000000000`. Sustituir `DIR` por cada carpeta de la tabla para reproducir los modos.

~~~sh
python3 -B research/packets/DIR/verificar.py
python3 -B -O research/packets/DIR/verificar.py
python3 -B research/packets/DIR/verificar.py --self-test
python3 -B -O research/packets/DIR/verificar.py --self-test
~~~

Las 14 ejecuciones normales dieron código 0 y `CONTROL_OK`. Las 14 de falsación dieron 10 y `VIOLATION:` en la salida estándar. No hubo salida de error. Con `-O` cada salida fue idéntica byte a byte a la correspondiente sin optimizar. Primeros dieciséis dígitos de SHA-256 de las salidas.

| Carpeta | Normal | Fallo |
|---|---|---|
| `cuentas_signo` | `ffae4734e1251c6f` | `4cd733e4a4cc75d3` |
| `pendiente_alta` | `1d2be6404a891cfa` | `e05ad8d4c0140f71` |
| `ley_opciones` | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| `ofertas_reales` | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| `consultas_distintas` | `dc558968cbce039f` | `ba0921662c8142a9` |
| `fases_por_pareja` | `d5283b37d952d9d0` | `1bf6578870e0175e` |
| `diagonal_fija` | `4b68c190f7164f2f` | `70fb2a419ea93cb3` |

En el orden de los cuatro comandos, los tiempos del control propio fueron 0,747, 0,888, 0,053 y 0,186 segundos. El caso negativo invierte solo el signo del factor de extremo $e(k(s-t))$ en §6.1 y conserva el cálculo por entradas de la forma. Dio `VIOLATION: entrada fuera de la diagonal 3 0 0 1 886922 2187317`.

* En 540 controles del determinante hay 117 con determinante no nulo y deficiencia positiva. Se verifican 12 756 marcas trasladadas y 3 968 ventanas de factores, incluidas 2 292 que obligan a cambiar la copia.
* Para las fases se comprueban 1 020 síntesis por representantes chinos literales. De 1 530 parejas de representantes en la misma fibra, 136 tienen igualdad entera y 1 394 solo igualdad modular. Las identidades de raíces de la unidad se contrastan por reducción en el cuerpo de 4 084 081 elementos con generador 19, cuya primalidad y orden se comprueban. Se invierte cada fase conjugada antes de reducir. No se usa un orden en el cuerpo auxiliar.
* Se comparan 256 entradas diagonales y 12 032 cruzadas de las formas con la fórmula de extremos. En las cuaternas se contrastan 4 320 coincidencias y 69 120 exclusiones de modos por los dos numeradores, junto con 204 productos de cuatro etiquetas obtenidos también por eliminación de repeticiones. La máscara por signos de grupos disjuntos se contrasta en 256 cuaternas y retiene 30. La enumeración de los modos comunes da 42 coincidencias con entero $j_0$ único. En 12 contrastes se verifica por suma directa en $j$ la factorización al completar todas las pendientes de §5.4. En los 12 cambia el resultado al usar solo los representantes positivos.
* En 216 proyecciones sobre columnas de Fourier se contrasta la media, la anulación contra la fila y 1 752 valores del polinomio de §6.3. Para $n=48\cdot2503$ se eligen 48 primos con $pp'<n<pq$, se intersectan las progresiones literalmente con filas $0,1,2502$ y se obtiene rango 2 o 6 a igualdad de incidencias según los sitios. En la primera opción cada sonda tiene valor al menos $1/24$ por la cuenta de numeradores en cuartos de vuelta. Los rangos complejos se leen por Vandermonde y se contrastan también en el cuerpo auxiliar.
* En el reparto con $n=84$, $p=7,11$ y $q=17$ se hacen 1 020 comparaciones con los propietarios verdaderos en ambos órdenes, con ocho incidencias compartidas contadas sobre las elecciones y sesenta usos de $|h|>q/2$. En 187 ternas se comprueban los representantes simultáneos con 1 056 coincidencias. En el recuento de (21) se distinguen 3 434 casos de denominador pequeño, 13 299 de denominador grande y 134 exclusiones del modo cero. Las potencias pertinentes se comprueban en milésimas.

Una primera versión exploratoria excedió ocho segundos y detectó una resta de uno en vez de mil en el control de exponentes en milésimas. Corregí las unidades, precalculé las raíces, espacié la primera coordenada de las formas y usé la progresión de cada clase y la de cada fila como recuentos separados. En el primer ensayo del reparto con $n=168$, $p=11,13$, $q=17$ el control de presencia de armónicos largos falló. Para esos parámetros siempre se tenía $|h|\le q/2$. La elección final incluye de verdad los armónicos más largos. Los ejemplos pequeños comprueban identidades y distinguen falsaciones. No se identifica su régimen de tamaños con las franjas asintóticas.

Controles sin recibo.

~~~sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/diagonal_fija --allow-no-receipt --strict-warnings
~~~

El primero no dio diagnósticos. El segundo informó 2684 archivos, 482 módulos, 283 lemas y objetivos, 160 investigaciones y 4 reservas, control local correcto. La compuerta devolvió `RESULT: PASS (0 error(s), 0 warning(s))`, sin recibo ni manifiesto de constantes. Comprobé también los dos archivos nuevos directamente en busca de espacios finales. No hubo proceso Lean ni auditoría global, pues se trata de una entrega de investigación escrita con control finito.

**Relevo.** La primera dificultad que queda en la consulta original es una cota por abajo para (20) uniforme en el polinomio elegido tras la terna. El signo medio de (17) sobrevive a la eliminación de seis pares de clases comprimidas y por sí mismo no suministra esa cota. El §7 separa el valor individual del control completo. En el reparto sin repeticiones bastaría la prueba individual de §8.3. Como ensayo siguiente propongo fijar dos intervalos de consulta y descomponer el coeficiente con dueño de §8.2 en ventanas según $|h|/p$. Para los términos con $|h|\ll p$ se conserva la separación de fracciones de (10) si se impone el mismo recorte para cada $w$. El primer contraste es medir la contribución de los demás términos **en la fila elegida**, tras descontar la parte debida a sitios repetidos. (21) controla el promedio sobre las filas pero no ese centro. La plantación de §7 permite refutar una sustitución directa por el grado total. Sigue abierta la cuota de densidad fija y se mantiene $1/e$.
