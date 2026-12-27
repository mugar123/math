# B-206 · Conservar la precisión de reparación por encima de la raíz

Orquestador, 26 de diciembre de 2026. Base `718ed6d3377f65d313a7bb9f745b98314192d09c`, copia `5ce0f876c7896c849edd2844d4fbeaa2cf71b6bd`, versiones 47/7/76. Prueba escrita de autor. Se combinan la [inversión binomial de B-200](../sustitucion/informe.md) y la penalización de la propuesta en [B-203](../etapas_potencia/informe.md). Se incluyen aquí las pruebas necesarias.

## 1. Resultado

En $I=\{1,\ldots,n\}$ usamos la media $E=n^{-1}\sum_{x\in I}$. Para un conjunto $P$ de $N$ primos a lo sumo $n$ damos a cada $p$ un menú no vacío de clases módulo $p$, posiblemente todas. Sea $a=(a_p)$ una elección admitida. Escribimos
$$
 X_{p,z}(x)=1_{x\equiv z\bmod p},\quad
 D_R^a=\sum_{p\in R}X_{p,a_p},\quad D=D_P^a,\quad
 s=\sum_{p\in P}1/p,\quad V_h(a)=E h 1_{D>0}
$$
con $0\le h(x)\le 1$ racionales prescritos. El menú, el conjunto de primos y los pesos son datos comunes. La elección $a$ permanece oculta al algoritmo, salvo por las entradas de la palabra que se le comunica. Se aproxima el valor de la cobertura.

**Teorema para una banda fija interior.** Sea $\kappa\in(0,1/2)$ fijo. Si $P\subset[n^\kappa,n^{1-\kappa}]$, para cada $A>0$ fijo hay un algoritmo determinista que lee una palabra y produce una elección admitida, en tiempo polinómico en $n$ y la longitud binaria de los datos. Simultáneamente para todas las elecciones $a$ existe una palabra, dependiente de $a$, cuya salida $b$ cumple
$$
 V_h(b)\ge V_h(a)-O_{\kappa,A}(s/(\log n)^A),\qquad
 \log\#\{\text{palabras}\}=O_{\kappa,A}\big(N(\log\log n)^2\big).          \tag{1}
$$
Se conservan como máximo $O_{\kappa,A}(N(\log\log n)^2/\log n)$ entradas con una clase de $a$. La estimación no usa ninguna condición sobre el segundo momento. En particular las bandas pueden cruzar la raíz. El algoritmo no busca la palabra óptima en tiempo polinómico. Las palabras se pueden enumerar, con todos sus datos auxiliares incluidos en el presupuesto.

### 1.1. Parámetros más generales

En el caso vacío no se precisa palabra. Para $N>0$ sea $M$ el máximo tamaño de menú. Definimos
$$
 H=\min_{p\in P}\min(p,n/p),\qquad L_M=\lceil\log_2(M+1)\rceil,\qquad
 T=\left\lfloor\log_2(H/L_M)\right\rfloor .
$$
En esta versión suponemos solo $T\to\infty$. Sea $j$ un entero, parámetro del algoritmo, con
$$
 j\ge \lceil\log_2(T+2)\rceil,\qquad j^2=o(T).
$$
Entonces para $n$ suficientemente grande en la sucesión considerada se obtiene
$$
 \begin{split}
 V_h(a)-V_h(b)&\ll s2^{-j},\\
 \#\text{entradas de clases}&\ll N j^2/T,\\
 \log\#\{\text{palabras}\}&\ll (N j^2/T)(L_M+j).                          \tag{2}
 \end{split}
$$
Las constantes implícitas son absolutas. Se admite también la enumeración directa si es más corta. Para (1) se tiene $T\asymp_\kappa\log n$ y se toma $j=\lceil(A+2)\log_2(T+2)\rceil$, o cualquier redondeo hacia arriba con $A$ sustituido por un entero mayor. Así (2) da incluso precisiones menores que cualquier potencia inversa fija del logaritmo si se acepta un crecimiento adicional de $j/\log T$.

**Mecanismo.** Primero se fijan las clases verdaderas de una muestra. Para un punto de grado $d$ la probabilidad de sobrevivir es $\rho^{2d}$. Construimos un polinomio de ausencia con error a lo sumo $\xi\rho^{-d}$ para $d\ge1$. El error al cuadrado queda compensado por esa probabilidad inicial, incluso al estimar contra las propuestas de los pasos posteriores. Con muestras nuevas mucho más pequeñas estimamos el polinomio en cada fila. Un tope en el recuento observado impide que un punto excepcional arruine el cálculo. El precio de una propuesta que acumula errores en las mismas posiciones incluye el cuadrado de su grado.

## 2. La primera muestra y el polinomio

Salvo indicación, $\mathbb E$ es esperanza sobre las elecciones aleatorias que se usan para demostrar la existencia de una palabra. Se fija $a$ antes de toda elección. Sean
$$
 k=\left\lfloor\frac{T}{512j}\right\rfloor,\quad
 t=\frac{16j}k,\quad \rho=1-t,\quad \beta=1-\rho^2,\quad
 \theta=2^{-12j},\quad V=T^2,\quad \eta=2^{-10j}.
$$
Para los parámetros permitidos se tiene eventualmente $0<t<1/2$, $\beta\asymp j^2/T$, $\beta\ge1/T$, $k\ge1$. Con probabilidad $\beta$ por primo de forma independiente, se señalan algunas etiquetas en $P$ y se fijan sus clases verdaderas definitivamente. Sea $F$ el peso $h$ restringido a los puntos no cubiertos por ellas. Para cada posición se cumple
$$
 \mathbb E F=h \rho^{2D}.
$$
Introducimos solo para el análisis
$$
 U=E F 1_{D>0}\rho^{-2D},\qquad U_>=E F 1_{D>V},\qquad Y=E F D^2 .
$$
Al usar $E D\le2s$ y $d(1-\beta)^d\le1/\beta$ se obtiene
$$
 \mathbb E U\le2s,\qquad
 \mathbb E U_>\le 2s\exp(-\beta V),\qquad
 \mathbb E Y\le 2s/\beta .                                               \tag{3}
$$
No se pide que las posiciones sobrevivan independientemente.

Sea $Z$ de ley binomial con $k$ ensayos y probabilidad $\beta$. Usamos solo los racionales $\mathbb P(Z\ge i)$ y definimos para enteros $d\ge0$
$$
 G(d)=\sum_{i=0}^k(-1)^i\binom di\mathbb P(Z\ge i).
$$
Se tiene $G(0)=1$ y
$$
 |G(d)|\le \eta\rho^{-d}\qquad(d\ge1).                                  \tag{4}
$$
En efecto, para $d\ge1$ la suma parcial alternada da $G(d)=\mathbb E_Z(-1)^Z\binom{d-1}Z$. En $|z|\le1$ hay convergencia absoluta y
$$
 \sum_{d\ge1}\rho^d G(d)z^{d-1}
 =\frac{\rho}{1-\rho z}\left(1-\frac{\beta}{1-\rho z}\right)^k
 =\frac{\rho^{k+1}}{1-\rho z}\left(\frac{\rho-z}{1-\rho z}\right)^k .
$$
En el círculo unidad, el último cociente tiene módulo uno. Integrando para extraer cada coeficiente resulta la cota $\rho^{k+1}/t\le T\exp(-16j)\le\eta$. Éste es el paso de inversión de B-200 después de quitarle el factor $\rho^d$. La probabilidad de muestreo usada en las consultas de la siguiente sección es ahora independiente del parámetro $t$.

## 3. Una consulta sobre las etiquetas restantes

Sea $R\subset P$ el conjunto de primos aún sin fijar y sea $0\le f\le F$ el peso superviviente después de las clases que ya se fijaron, conocido en esta etapa. Condicionamos al pasado. Los primos de $R$ conservan su clase verdadera en el análisis. Marcamos cada uno independientemente con probabilidad $\theta$ y comunicamos sus clases en una lista nueva $S$. En la consulta para $p\in R$ se usan el grado oculto y el recuento de la muestra
$$
 d_p=D^a_{R\setminus\{p\}},\qquad J_p=D^a_{S\setminus\{p\}}.
$$
Para cada posición $J_p$ es binomial de parámetros $d_p,\theta$. Se calcula
$$
 W(y)=
 \begin{cases}
 \sum_{i=0}^k(-1)^i\binom yi \theta^{-i}\mathbb P(Z\ge i)&0\le y\le V,\\
 0&y>V.
 \end{cases}
$$
El tope es sobre el grado observado. Para $d_p\le V$ no actúa y $\mathbb E_S W(J_p)=G(d_p)$ porque $\mathbb E_S\binom{J_p}i=\theta^i\binom{d_p}i$. Para cualquier $y\ge0$,
$$
 |W(y)|\le(k+1)(V/\theta)^k\le 2^{T/16}=:B .                            \tag{5}
$$
En la última desigualdad se usa $\log_2 V\le2j$, $k\le T/(512j)$ y $\log_2(k+1)=o(T)$.

Se estima la utilidad de cada clase $z$ con
$$
 A_{p,z}=E f X_{p,z}1_{d_p=0},\qquad
 \widehat A_{p,z}=E f X_{p,z}W(J_p).
$$
La estimación se puede hacer para todos los residuos admitidos de todas las etiquetas con la misma muestra. Para ordenar los errores separamos, solo en el análisis, los de muestreo a grado moderado
$$
 Z_{p,z}=p E f X_{p,z}1_{d_p\le V}\big(W(J_p)-G(d_p)\big).
$$

### 3.1. Coste esperado de los máximos por etiqueta

Para $q\ne p$ cambiar la marca de $q$ mueve $Z_{p,z}$ a lo sumo
$$
 c_q=2B p E X_{p,z}X_{q,a_q}1_{d_p\le V}.
$$
En efecto solo se modifica $W$, con el tope de (5). El resto chino da $p E X_{p,z}X_{q,a_q}\le1/q+p/n\le2/H$. La suma de las intersecciones truncadas y multiplicadas por $p$ es a lo sumo $V p E X_{p,z}\le2V$. Así $\sum_q c_q^2\le16 B^2V/H$. La desigualdad de diferencias acotadas da
$$
 \Pr_S(|Z_{p,z}|>\eta)\le2\exp(-\eta^2 H/(8 B^2 V)).
$$
Para recordar la justificación, se revelan las monedas una a una y se toma la martingala de medias condicionales. El incremento de la moneda $q$ tiene rango condicional de longitud a lo sumo $c_q$. Su generatriz exponencial está acotada por $\exp(\lambda^2 c_q^2/8)$, pues la segunda derivada del logaritmo es la varianza bajo una ley inclinada con el mismo rango y por tanto es a lo sumo $c_q^2/4$. Se multiplican las cotas y se minimiza en $\lambda$ y en $-\lambda$. Para una suma de cuadrados nula el error es cero.

Como $H\ge L_M 2^T$, el exponente positivo dentro de la cota es al menos $L_M 2^{T/2}$ eventualmente. Además $|Z_{p,z}|\le4B$ por (5) y su media puntual. Para cada $p$ se toma la unión sobre los a lo sumo $M$ residuos, y después se suma **en esperanza** con pesos $1/p$:
$$
 \mathcal E=\sum_{p\in R}p^{-1}\max_z|Z_{p,z}|,\qquad
 \mathbb E_S\mathcal E
 \le s\big(\eta+8BM\exp(-L_M 2^{T/2})\big)\le 2\eta s .                 \tag{6}
$$
No hace falta una unión de eventos sobre todos los primos ni sobre todas las historias, lo que permite (2) para menús pequeños incluso si $H$ crece más despacio que $\log n$.

### 3.2. Error sobre una propuesta elegida después de la consulta

Para una propuesta $b$ sobre $R$ sean $B_b=D_R^b$, $Y_b=E f B_b^2$, $A(b)=\sum_{p\in R} A_{p,b_p}$ y análogamente para $\widehat A$. Escribimos $Y_a$ para la misma expresión con la elección oculta restringida a $R$. Se tiene $Y_a\le Y$.

En puntos con $1\le d_p\le V$ el sesgo queda acotado por $\eta\rho^{-D}$ por (4), dado que $d_p\le D$. Es cero si $d_p=0$. En $d_p>V$ la contribución al error proviene solo de $W$ y tiene módulo $\le B$ antes de multiplicar por el peso y la fila. Sumando y aplicando Cauchy con $f\le F$,
$$
 |\widehat A(b)-A(b)|\le \mathcal E+\sqrt{Y_b}\,\Delta,\qquad
 \Delta=\eta\sqrt U+B\sqrt{U_>} .                                        \tag{7}
$$
La desigualdad vale a la vez para todas las propuestas, incluidas las que dependan de $S$. Los aleatorios $U,U_>$ se definieron al principio y permanecen como mayorantes comunes en las etapas sucesivas. De (3) y (5),
$$
 \mathbb E\Delta^2\le4s(\eta^2+B^2 e^{-\beta V})\le8s\eta^2               \tag{8}
$$
para $n$ grande, pues $\beta V\ge T$, $j=o(T)$ y $B^2=2^{T/8}$. No hemos multiplicado la media de un error por la de un grado dependiente de ese error. En lo sucesivo se usará la desigualdad puntual
$$
 \alpha\sqrt{Y_b}\Delta\le\alpha^2Y_b/4+\Delta^2,\qquad\alpha>0.          \tag{9}
$$

## 4. Fijar nuevas clases en cada etapa

### 4.1. La propuesta y su coste cuadrático

Sea $\alpha$ la probabilidad marginal, fijada antes de la consulta, de que se adopte la propuesta de cada etiqueta. Se puede encontrar en tiempo polinómico una elección $b$ que cumple
$$
 \widehat A(b)-\alpha Y_b\ge \widehat A(a)-\alpha Y_a-2\alpha s-1/n .       \tag{10}
$$
Explico el algoritmo para precisar la información que utiliza. Si no hay etiquetas, se toma la elección vacía. Para distribuciones $y_{p,z}$ en los menús de los primos restantes pongamos $L_y=\sum_{p,z} y_{p,z}X_{p,z}$. Maximizamos aproximadamente la función cóncava
$$
 \Phi(y)=\sum_{p,z}y_{p,z}\widehat A_{p,z}-\alpha E f L_y^2 .
$$
En el paso $i\ge0$ se elige un vértice $v$ que maximiza la derivada lineal, tomando en cada primo el mejor residuo, y se avanza a $(1-\lambda)y+\lambda v$ con $\lambda=2/(i+2)$. El inicio y los empates se resuelven por la menor clase. Si $u_i$ es la brecha al óptimo, la concavidad da una derivada en la dirección $v-y$ de al menos $u_i$. El resto cuadrático es como mínimo $-\lambda^2 n^2$, ya que $0<\alpha\le1$ y $|L_v-L_y|\le n$. Por tanto $u_1\le n^2$ y $u_{i+1}\le(1-\lambda)u_i+\lambda^2 n^2$. De aquí $u_i\le 4n^2/(i+2)$ para $i\ge1$ por inducción. Bastan $4n^3$ pasos para error $1/n$.

La elección independiente con esas probabilidades tiene grado de segundo momento $\le L_y^2+L_y$ en cada punto. Como $E f L_y\le2s$, el objetivo entero en esperanza es al menos $\Phi(y)-2\alpha s$. Se fijan las clases una a una maximizando la esperanza condicional restante. Bastan las probabilidades de cada clase y de cada pareja. El objetivo logrado compara con $\Phi$ en el vértice verdadero, lo que prueba (10). Ni ese vértice ni los $A_{p,z}$ se necesitan para el cálculo.

### 4.2. Cambio y comparación de coberturas

Después de la propuesta se eligen algunas etiquetas de $R$, cada una con probabilidad $\alpha$, con independencia por parejas. Se les fijan sus nuevas clases y se sacan de $R$. Se quitan del peso $f$ los puntos que cubren. Para medir el cambio de valor, las demás etiquetas de $R$ siguen con su clase verdadera. Sobre el peso $h$ la disminución de cobertura entre los dos perfiles intermedios cumple, en esperanza condicional al cálculo de la propuesta,
$$
 \mathbb E_{\rm selección}(\text{disminución})
 \le\alpha(A(a)-A(b))+\alpha^2(Y_a+Y_b)/2 .                             \tag{11}
$$
En efecto, basta mirar la zona de peso $f$. Si no hay acierto verdadero restante se gana la unión de las filas elegidas que aciertan en la propuesta y se aplica inclusión y exclusión hasta las parejas. Si acierta una sola etiqueta verdadera, se pierde el punto únicamente si se elige y su propuesta falla. El grado con esa etiqueta excluida es cero y para las demás es positivo, de modo que el término lineal cuenta esa cota. Con al menos dos aciertos verdaderos hay que elegir por lo menos una pareja de esos aciertos para perder el punto. El término lineal se anula y se paga $\alpha^2$ por cada pareja. En ambos cargos cuadráticos se usa $\binom d2\le d^2/2$.

Con (7), (9), (10) y (11) se obtiene
$$
 \mathbb E_{\rm selección}(\text{disminución})\le
 \tfrac74\alpha^2 Y_a-\tfrac14\alpha^2Y_b+
 2\alpha^2s+\alpha/n+2\alpha\mathcal E+2\Delta^2.
$$
Esta desigualdad es puntual a historia y muestra de consulta dadas. Quitamos el término no positivo. Usando primero (6) condicionalmente y luego (3) y (8) sin condicionar,
$$
 \mathbb E(\text{disminución})\le
 \tfrac72\alpha^2s/\beta+2\alpha^2s+\alpha/n+
 4\alpha\eta s+16s\eta^2.                                               \tag{12}
$$
El control del segundo momento del perfil inicial con peso $F$ limita el de las etiquetas verdaderas restantes en todos los pasos. No se ha supuesto tal control para las propuestas ni para el perfil libre inicial con peso $h$.

### 4.3. Duración, semillas y clases sobrantes

Para $N\le\sqrt H$ se usa directamente el procedimiento sin palabra que se da en §5.1. En otro caso se toma un primo $l\in(N,2N]$ por el postulado de Bertrand, el menor en ese intervalo. Numeramos los primos de $P$ con índices distintos $\iota(p)\in[1,N]$. Se realizan
$$
 m=2^{8j}\ \text{etapas},\qquad \alpha=\lceil l2^{-6j}\rceil/l .
$$
Cada etapa usa una muestra de consulta nueva de §3 y dos enteros $u,v$ uniformes e independientes módulo $l$, nuevos respecto de todo lo anterior. Se adopta la propuesta de la etiqueta $p\in R$ si
$$
 (u\iota(p)+v)\bmod l <\lceil l2^{-6j}\rceil .
$$
El determinante para índices distintos es no nulo módulo $l$, así que las selecciones son independientes por parejas. Se tiene $l>\sqrt H\ge2^{T/2}$ y eventualmente $2^{-6j}\le\alpha\le 2\cdot2^{-6j}$. La decisión se toma después del cálculo de la propuesta y sin mirar sus valores.

Al final a las etiquetas pendientes se les fija la menor clase permitida. Cada una quedó sin seleccionar con probabilidad a lo sumo $e^{-m\alpha}$. Se pierde a lo sumo $2s e^{-m\alpha}$ en esperanza por las longitudes de sus filas. La primera muestra de clases verdaderas no causó pérdida alguna por sí misma. Sumando (12) se obtiene, antes de restringir la longitud,
$$
 \mathbb E(V_h(a)-V_h(b))
 \ll s\big(e^{-2^{2j}}+2^{-4j}T+2^{-8j}+2^{-12j}\big)
       +2^{2j}/n
 \ll s 2^{-j}.                                                         \tag{13}
$$
Aquí $T\le 2^j$ y $s\ge H/n\ge2^T/n$. El coste de la consulta se ha contado $m$ veces.

## 5. Qué se transmite

### 5.1. Pocos primos

Si $0<N\le\sqrt H$, se maximiza $E h X_{p,z}$ por separado en cada etiqueta sin comunicar dato alguno. Frente a la mejor cobertura se pierde a lo sumo la suma de las intersecciones por parejas de las clases obtenidas. Por el resto chino y las longitudes de las filas, esta suma está acotada por
$$
 (s^2+N^2/n)/2\le sN/H\le s/\sqrt H \le s2^{-j}
$$
para todo tamaño suficientemente grande. Se usaron $NH/n\le s\le N/H$. No se necesita una excepción aditiva constante en la longitud de (2).

### 5.2. Longitud de las listas y semillas

Para $N>\sqrt H$ se pueden preparar de antemano monedas independientes para la primera muestra y para todas las consultas. En éstas se informa solo de las marcas de los primos aún disponibles. El número de entradas está dominado por una suma de Bernoulli de media
$$
 \mu=N(\beta+m\theta)\asymp N j^2/T.
$$
En efecto $m\theta=2^{-4j}\le T^{-4}$. La probabilidad de superar $r=\lceil 2\mu\rceil$ es a lo sumo $e^{-\mu/3}$, al evaluar la generatriz exponencial en $\log 2$ y usar $\log(1+x)\le x$. Si ese evento ocurre, se reemplaza **la palabra entera** por una válida con listas vacías y semillas fijas. Esta operación es posterior al cálculo de (13). Solo cuesta $2s e^{-\mu/3}$ en la esperanza de la disminución, porque toda cobertura tiene valor en $[0,2s]$. Como $\mu\ge2^{T/2}/T$, la nueva esperanza sigue siendo $O(s 2^{-j})$. Alguna palabra corta logra el mismo orden de error.

Hay $(m+1)N$ posiciones en la tabla de muestras. Se puede elegir un subconjunto de a lo sumo $r$ posiciones y especificar en cada una un índice del menú correspondiente. Las repeticiones de clase de un mismo primo deben coincidir. Las posiciones no usadas se dejan vacías. La sintaxis se completa con los dos índices de cada etapa. Una cota superior para el número de palabras es
$$
 l^{2m}(r+1)\left(e(m+1)N/r\right)^r M^r .
$$
En efecto, $r\le(m+1)N/2$ eventualmente y se usa $\binom ab\le(ea/b)^b$. El logaritmo del cociente $(m+1)N/r$ es $O(j+\log T)=O(j)$. Además $m\log l\ll N/T$ por $N>\sqrt H\ge2^{T/2}$ y $j=o(T)$. Por ejemplo, $\log(2N)/N$ es decreciente para $N\ge2$, lo que permite evaluar en el extremo inferior. Esto da (2), incluidos los índices auxiliares. La enumeración de los subconjuntos de posiciones por rango lexicográfico usa números binomiales computables en tiempo polinómico. También se pueden descodificar las palabras de longitud fija usando un índice para el tamaño del subconjunto y rangos para los índices restantes. Las combinaciones inválidas reciben por defecto las menores clases.

### 5.3. Aritmética

Los parámetros se calculan con enteros, razones y techos binarios. Los enteros $m,V,k$ y los denominadores y numeradores elementales de $\alpha,\beta,\theta$ son de tamaño polinómico en $n$, puesto que $j=o(T)$ y $T\le\log_2 n$. Se obtiene $l$ por ensayo de divisiones. Los valores $W$ se calculan por sumas finitas con denominador común dividiendo el de $\beta$ elevado a $k$. El número de bits usado para la evaluación es polinómico. Al sumar sobre $x$ se puede tomar el producto de los denominadores iniciales de $h(x)$ como denominador común. Durante la construcción del perfil solo se anulan algunos de esos pesos.

En la optimización cóncava las coordenadas del paso $i$ se representan con denominador común que divide el producto de los enteros $2,\ldots,i+1$. Se evalúan los pagos y sus esperanzas de nuevo a partir de las coordenadas de la etapa. No se necesita una cadena de denominadores que se eleven sucesivamente al cuadrado. El redondeo produce clases enteras, y el algoritmo resultante solo guarda entre etapas las clases fijadas, pesos y datos de la palabra. Todo el cálculo por palabra es polinómico en $n$ y en el tamaño binario de los datos. Así se concluyen (2) y (1).

## 6. Consecuencias para Erdős 688

### 6.1. El extremo superior puede ser cualquier potencia fija menor que uno

Sean $0<u<v<1$ fijos. Dada cualquier elección de las clases para $n^v<p\le n$, usamos como peso $h$ la indicadora de sus huecos. En los primos $n^u<p\le n^v$ se permiten todas las clases. Para cualquier exponente fijo $A>1$, el mínimo número de huecos si se usan solo las salidas de (1) en esta franja está entre el mínimo libre para la misma elección alta y ese mínimo más $O_{u,v,A}(n/(\log n)^A)$. En efecto, por Mertens $s$ está acotada en función de $u,v$ y se aplica (1) a un óptimo. El error es uniforme en las clases altas. El logaritmo del tamaño de la familia condicionada es
$$
 O_{u,v,A}\left(\frac{n^v(\log\log n)^2}{\log n}\right).
$$
El algoritmo y la palabra permiten calcular una elección válida incluso si no se ha comunicado la elección oculta completa. En la banda inferior a la raíz, el §8 de [B-203](../etapas_potencia/informe.md) proporciona una familia menor a la precisión de reparación. En (1) no hay restricción $v<1/2$ y el error se puede reducir a cualquier potencia inversa fija del logaritmo.

### 6.2. Acercar el extremo superior a $n$

Se puede hacer que quede libre solamente una parte de masa recíproca tendiendo a cero. Sean
$$
 L=\lceil\log_2(n+1)\rceil,\quad \ell=\lceil\log_2(L+1)\rceil,\quad
 K=L^2 .
$$
Fijamos $0<u<1$ y todas las clases de $n/K<p\le n$. El conjunto de datos comunes vuelve a incluir estas elecciones, sus huecos o un peso arbitrario en $[0,1]$. Para cada $A>0$ fijo, la mejor cobertura con los primos $n^u<p\le n/K$ se aproxima, condicionalmente a esos datos, con error en el número ponderado de aciertos de unión
$$
 O_A\left(\frac{n}{L\ell^A}\right)
$$
y con logaritmo del número de palabras
$$
 O_A\left(\frac{n}{L^2}\frac{(\log\ell)^2}{\ell}\right).                 \tag{14}
$$

En efecto, para los primos hasta $n/L^4$ que estén por encima del corte, la palabra da directamente todas sus clases con $O(n/L^4)$ bits por la cota de Chebyshev para la suma de $\log p$. Se retiran del peso las posiciones cubiertas por esos primos. Para la franja restante $n/L^4<p\le n/L^2$, se aplica (2). El corte $n^u$ queda más abajo eventualmente. Tenemos
$$
 N\ll n/L^3,\quad H\ge L^2,\quad L_M\le L,\quad T\asymp\ell,\quad
 s\ll\ell/L.
$$
Para la cota superior de $T$ basta la existencia de algún primo de la franja y $H\le L^4$. Si no lo hubiera se omite la etapa. La última estimación resulta de partir en $O(\ell)$ intervalos diádicos y usar la cota de Chebyshev en cada uno. Tomamos $j=\lceil(A+3)\log_2(T+2)\rceil$ redondeando $A$ previamente hacia arriba. El error de (2) es $O_A(1/(L\ell^A))$ y su número de bits da (14). Para comparar con el óptimo se conservan sus propias clases hasta $n/L^4$, lo que justifica aplicar el teorema una sola vez con un peso ya conocido. No se ha supuesto que la selección óptima de una parte sea independiente de la otra.

El mismo argumento sirve para $K=L^{1+\delta}$ con $\delta>0$ fijo, cambiando $L^4$ por $K^2$ y $L^2$ por $K$ en (14) y en los extremos. Ahora $T\ge\delta\log_2 L-1$, y las constantes pueden depender de $\delta$. Basta tomar un exponente racional para calcular los extremos por comparaciones enteras.

### 6.3. Equivalencia y alcance exacto

Sea $H_n(u)$ el mínimo número de huecos para todos los primos $n^u<p\le n$. Denotemos por $H'_n(u)$ el mínimo donde se dejan libres los de $n/L^2<p\le n$ y para el resto se usan las salidas del §6.2 a precisión $A=1$ con peso igual a la indicadora de los huecos de los libres. Para cada $0<u<1$ fijo
$$
 0\le H'_n(u)-H_n(u)\ll \frac n{L\ell}=o(n/\log n).                       \tag{15}
$$
La primera desigualdad usa que todas las salidas son elecciones admisibles. La segunda aplica la aproximación anterior fijando la parte alta de un óptimo global. Por la [equivalencia de reparación de B-119](../reparar/alcance.md), formalizada para el mínimo libre en [RepairLimit](../../../RepairLimit.lean), se obtiene
$$
 \varepsilon_n\longrightarrow0
 \quad\Longleftrightarrow\quad
 \forall u\in\mathbb Q\cap(0,1),\quad H'_n(u)/(n/\log n)\longrightarrow+\infty .
$$
Para recuperar todos los cortes reales basta elegir un racional positivo menor y usar la monotonía de $H_n$. No se usa monotonía de $H'_n$.

La masa recíproca de la parte libre es $O(\ell/L)$ por la misma suma diádica. Sigue siendo necesario tratarla. Sus clases pueden añadir en total del orden de $n\ell/L$ aciertos contando multiplicidades, por lo que descartarlas sin más perdería la precisión de (15). Aun para una parte libre fijada, el logaritmo de la cantidad de palabras en (14) es grande. No se demuestra una cota de tiempo para la búsqueda sobre todas las elecciones altas, ni una mejora de $1/e$, ni que los mínimos diverjan en la escala indicada.

## 7. Razones para mantener separadas las dos muestras

1. Si se usan las mismas marcas para fijar clases y para consultar, entonces $J_p=0$ donde sobrevive el peso inicial. La esperanza del estimador en esa zona no es el polinomio de grado oculto. Las marcas de consulta tienen que ser nuevas.
2. El grado en la consulta excluye la propia etiqueta. Para grado verdadero uno, si se usara el grado total en todos los sumandos se perdería el término lineal correspondiente a la única etiqueta que acierta.
3. En los puntos de gran grado no se usa un control simultáneo de los máximos observados. El tope de (5) y el pequeño peso medio $U_>$ permiten elegir clases después de observar la consulta. Sin cuadrado en la propuesta, acotar solo el sesgo integrado sobre los puntos no controlaría su multiplicidad en las filas elegidas.
4. Si el primer marcado utilizara probabilidad $1-\rho$ en vez de $1-\rho^2$, el segundo momento en (3) para el error recibiría un factor $\rho^{-D}$ después de tomar la esperanza. Esa comparación no es uniforme en el grado.

## 8. Evidencia y siguiente cuestión

El [programa de contraste](verificar.py) usa aritmética racional. Comprueba 144 casos para el coeficiente del círculo y la compensación del sesgo, y 625 combinaciones de primera muestra, marcas posteriores y propuesta sobre cuatro primos. En el ensayo pequeño se elige exactamente la propuesta de mejor pago penalizado, se promedian las 49 semillas afines y se comprueba la desigualdad por paso sin pagar el error de la optimización cóncava. Se ven 74 cambios respecto al perfil inicial y seis elecciones de muestras donde se activa el tope en una posición superviviente. Las dos probabilidades se distinguen en el control negativo. Siete contrastes adicionales verifican las holguras de los exponentes sin formar tablas de tamaño astronómico. La prueba de los límites, el tiempo por palabra y la optimización aproximada está en el texto.

Los antecedentes inmediatos son [B-200](../sustitucion/alcance.md), el [argumento escrito de B-203](../etapas_potencia/informe.md) y la [reparación de B-119](../reparar/informe.md). El resultado se refiere a este proyecto. No se afirma novedad bibliográfica.

El próximo obstáculo consiste en que para los últimos primos hay pocas posiciones por fila en comparación con el logaritmo del número de clases. Una posible prueba de estrés para (6) es imponer pesos con huecos distribuidos sobre filas completas y maximizar sobre todos los residuos de longitud comparable con $\log n$. Otra cuestión distinta es qué cota inferior puede certificarse sobre las salidas cuando los pesos provienen de las elecciones altas, que es lo que pide el problema original.
