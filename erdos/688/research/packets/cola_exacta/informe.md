# B-209 · Cobertura entera y número mínimo de huecos

Codex, productor `cola_exacta`, 26 de diciembre de 2026. Base `718ed6d3377f65d313a7bb9f745b98314192d09c`, copia `5ce0f876c7896c849edd2844d4fbeaa2cf71b6bd`, estado 47/7/76. Encargo confirmado por el orquestador. Prueba escrita para revisión independiente.

## Punto de partida y prueba de fallo

Para $n\ge2$ entero, $Q=n/\log n$ y $1\le y\le n$, se permite exactamente una clase por cada primo $y<p\le n$. El objetivo inicial es decidir si se dejan a lo sumo $t=O(Q)$ puntos de $[1,n]$ sin cubrir, incluido $t=0$, con tiempo en bits $\exp(O(Q\log\log n))$ y espacio polinómico en $n$, uniformemente en el corte. El primer ensayo de la ficha B-209 separa en $n/\log n$ y aplica inclusión y exclusión sobre los huecos de los prefijos no descartados por capacidad. Además se estudia el mínimo sin restricción de tamaño. Una discrepancia con el recuento directo de clases en cualquier tamaño refutaría la implementación o la reducción. La prueba de fallo exige un ejemplo que distinga fracciones de clases enteras, controles de corte estricto y cancelaciones, y una cuenta de operaciones y longitud de enteros. El criterio de parada es disponer de la prueba con estos controles o aislar una objeción reproducible.

## 1. Resultados y alcance

Escribo $L=\log n$, $\ell=\log L$, con logaritmos naturales. La notación $\log_2$ indica siempre base dos en este informe. Sean $I=[1,n]\cap\mathbb Z$ y $A(P)=\sum_{p\in P}\lceil n/p\rceil$. Denoto por $H_n(y)$ el mínimo número de huecos para los primos $P=\{p:y<p\le n\}$. Se admiten **todas** las clases de cada primo. Las complejidades son deterministas, en operaciones de bits y con espacio polinómico en el **valor** de $n$. No se afirma espacio polinómico en el número de cifras de $n$ cuando el intervalo se entrega implícito.

| Resultado | Hipótesis | Coste o precisión |
|---|---|---|
| I. Umbral exacto (§§2–3) | Cualquier corte, $0\le t\le n$, decisión de $H_n(y)\le t$ | $2^{Q(\ell+O(1))}$ si $t=O(Q)$, incluida cobertura completa |
| I. Mínimo exacto (§3) | Cualquier corte, incluso cuando $H_n(y)$ es de orden $n$ | $2^{2Q(\ell+O(1))}$ |
| II. Mínimo exacto (§§4–5) | Cualquier subconjunto $P$ de los primos de $(n/K,n]$, $K=o(L^2)$, sobre $I$ completo | $\exp(n^{o(1)})$ y error aditivo $n^{o(1)}$ en tiempo polinómico |
| III. Mínimo aproximado (§§6–8) | $y\ge\sqrt n\exp(-o(\sqrt L))$, bajo la uniformidad de los lisos especificada en §6 | $H_n(y)=n-A(P)+o(Q)$ en tiempo polinómico |
| III. Últimos primos libres con un centro (§§6–8) | $1\le J\le\min(y,n/y)$, clases por $b$ hasta $n/J$, resto libre, misma entrada analítica | Se alcanza la suma de capacidades de la cola salvo $o(Q)$ cuando $S_b/Q\to\infty$. Con $S_b/Q\to\kappa$ en el régimen crítico de centro medio se cuantifica el defecto en §8 |
| IV. Perfil espacial (§9) | Cola de pasos $>n/J_0$, $J_0$ fijo, lista de densidades locales con la uniformidad de §9 y $o(Q)$ puntos fuera del soporte | Óptimo salvo $o(Q)$ por elección ávida. Para cortes de potencia fija da otra prueba de (20) y (25) en sus rangos |
| V. Óptimo en la escala crítica (§§10–13) | $y=y_\kappa$, $J\ge2$ fijo, centro hasta $n/J$, $b/n\to\beta$, entradas de §12.5 | Error $o(Q)$ en tiempo polinómico por redondeo de un programa lineal. Umbral único para centros interiores. Para $J,\beta$ racionales fijos se calcula con precisión $\xi$ en tiempo polinómico en $1/\xi$, también al optimizar sobre los centros para $J$ fijo por (40) |

El resultado I incluye la búsqueda de testigos, y también funciona con cualquier subconjunto de los primos admitidos. Los resultados II a V dan mejoras de orden en **optimización parcial**. En las aplicaciones al intervalo completo con corte alto, la imposibilidad de cubrir ya se deduce de la capacidad. En V el signo estricto del déficit límite decide incluso la cobertura total con el prefijo del centro. Para clases inferiores fijadas arbitrariamente no hay aquí una mejora uniforme de orden sobre el primer renglón. El §4 impone condiciones de carga si se quiere usarlo sobre sus huecos.

**Guía para la revisión.** I es autónomo. II usa el redondeo de §4 y los recuentos de §5. III usa §4 y la entrada analítica de §6. IV tiene una vía independiente y solo utiliza (14) en el contraejemplo. V usa la reducción de bloques del §3.1, la descripción de posiciones de §6, el potencial de §4 adaptado en §11 y la transferencia de §12.5. La reconstrucción de patrones y las dos direcciones de la comparación lineal se encuentran en §§12.1–12.6. El control de §14 es finito.

El convenio de [RealBridge](../../../RealBridge.lean) para $y=n^c$ equivale a cubrir con una elección de estas clases. Incluso si un primo acaba sin trabajo se le asigna una clase. Con los primos ordenados, al eliminar los menores la factibilidad solo puede desaparecer. Para calcular $\varepsilon_n$ exactamente basta buscar por bisección el mayor primo $p_*$ que aún permite cubrir usándolo junto con los mayores. El supremo vale $\log p_*/\log n$ y el extremo se excluye. Si falla con todos vale cero. No se requiere aproximar ese logaritmo.

El dato finito de un corte es $Y=\min(n,\max(1,\lfloor y\rfloor))$, o directamente la lista de primos. Para $c=r/s$ racional no negativo, $s\ge1$, se compara $n^r<p^s$ como en RealBridge. El coste previo de las potencias directas es polinómico en $n,r+s$ (por ejemplo $O(n(1+\log(r+s))((r+s)\log(2n))^2)$ con multiplicación escolar). Si $r\ge s$ la lista es vacía. Esta cuenta distingue el valor de los exponentes del tamaño de su escritura binaria. No se presupone una operación exacta sobre reales arbitrarios.

## 2. La reducción de la ficha y su coste

Elija un entero $K\ge1$. Enumere una por una las $\prod_{p\in P,\ pK\le n}p$ palabras del prefijo. Queda una lista $H\subseteq I$ de $h$ puntos y una cola $T=\{p\in P:pK>n\}$ de $m$ primos. Sea $b_p=\max_z|H\cap(z+p\mathbb Z)|$, con máximo cero si $H$ es vacío. Cada palabra con $h>t+\sum_{p\in T}b_p$ se descarta. Si $h\le m+t$, cada primo puede ocuparse de un solo punto y basta para decidir. En las demás palabras el **número** de continuaciones que dejan a lo sumo $t$ huecos es
$$
 \prod_{p\in T}p+
 \sum_{\substack{U\subseteq H\\ |U|>t}}
 (-1)^{|U|-t}\binom{|U|-1}t
 \prod_{p\in T}\big(p-|\{x\bmod p:x\in U\}|\big).                     \tag{1}
$$
La fórmula también vale antes de los atajos. Para verlo, el polinomio que suma $z^u$ por cada continuación con $u$ huecos es
$\sum_{U\subseteq H}(z-1)^{|U|}\prod_p(p-|U\bmod p|)$.
Cada continuación cuenta todos los subconjuntos de sus huecos. Sumar los coeficientes hasta $t$ da (1) por el binomio alternado parcial. Se consideran $1+\sum_{i>t}\binom hi$ términos. Aquí y en lo que sigue un producto vacío es uno.

Para $K\asymp L$ el coste de enumeración en logaritmo natural es a lo sumo $\vartheta(n/K)=(1+o(1))n/K$. Usamos el teorema clásico de los números primos, abreviado TNP, con $\pi(x)=\operatorname{Li}(x)+O(x/\log^3 x)$. Para la cola completa
$$
 A((n/K,n]\cap\mathbb P)=(\log K+\gamma+o(1))Q,                     \tag{2}
$$
con $\gamma$ la constante de Euler. En efecto la suma de $n/p$ por sumación parcial es $n\log(L/(L-\log K))+O(n/L^2)=Q(\log K+o(1))$. El exceso de los techos dividido por $Q$ tiende a
$\int_0^1(\lceil1/u\rceil-1/u)\,du=\gamma$.
En $[1/J,1]$ son funciones acotadas con un número fijo de discontinuidades y la integral es $\sum_{j=1}^J 1/j-1/J-\log J$. La parte omitida cuesta a lo sumo $\pi(n/J)/Q$ de límite $1/J$. Es el recuento por longitudes de [B-119 §4](../reparar/informe.md) y [B-109 §2](../huecosaltos/informe.md), aquí con corte móvil. En particular $p=n$, si es primo, tiene longitud uno.

Con $K=\lfloor\log_2 n\rfloor$, $h\le A(T)+t$ en las palabras admitidas. El logaritmo binario del tiempo vale a lo sumo
$$
 Q\big(\ell+1+\gamma-\log(\log 2)+o(1)\big)+t .                    \tag{3}
$$
El primer factor cuesta $Q+o(Q)$ bits de enumeración. La elección minimiza $1/(a\log 2)+\log a$ para $K\sim a L$. El coste polinómico por término incluye todas las multiplicaciones. En (1), los productos tienen $O(n\log(2n))$ bits incluso por la cota trivial, los binomios $O(n)$ y la suma con signos aumenta la cota en $O(n)$ bits. Basta recorrer un subconjunto por vez, formar sus residuos por primo y calcular los binomios por la recurrencia multiplicativa exacta. Por ejemplo $O(n^4\log^2(2n))$ operaciones de bits por término bastan contando búsquedas por barrido y productos escolares, con espacio polinómico.

Esto por sí solo no controla el mínimo cuando $h$ y $t$ son ambos de orden $n$. El número de subconjuntos del complemento de tamaño hasta $h-t$ puede costar un logaritmo adicional en el exponente.

## 3. Una criba algebraica para cualquier número de huecos

### 3.1. Solo se pagan las ganancias sobre un punto por primo

Sea $r=h-t-m>0$. Es equivalente poder elegir, para algunos primos distintos de $T$, un bloque por primo, todos disjuntos, con estas propiedades. Cada bloque $B$ tiene al menos dos puntos de $H$ de la misma clase de su primo. Se exige
$$
                     \sum_B(|B|-1)=r.                              \tag{4}
$$
En una continuación válida atribuya cada punto cubierto a un solo primo. Las ganancias positivas de los primos con al menos dos puntos suman como mínimo $r$. Se pueden quitar puntos, suprimiendo al llegar a uno el bloque completo, hasta la igualdad. Recíprocamente, con $j$ bloques hay $r+j$ puntos cubiertos y quedan $m-j$ primos, suficientes para llegar a $h-t$. Las clases de los bloques pueden cubrir más puntos que los atribuidos. Este argumento extiende la identidad para parejas de [B-109 §4](../huecosaltos/informe.md) sin relajar la elección de clase.

Ordene $b_1\ge\cdots\ge b_m$. Pruebe solo
$$
 1\le j\le\min(r,\#\{p:b_p\ge2\}),\quad
 r\le\sum_{i\le j}(b_i-1),\qquad d=r+j.                           \tag{5}
$$
En particular $d\le\min(2r,\sum b_i,h-t)$. En el último extremo se usó $j\le m$. Con indeterminadas $X_x$ por punto, defina
$$
 F_{r,j}(X)=[u^r v^j]\prod_{p\in T}
 \left(1+v\sum_{a\bmod p}\sum_{s=2}^{r+1}u^{s-1}
 e_s(X_x:x\in H,\ x\equiv a\bmod p)\right).
$$
Aquí $e_s$ es la suma de productos de $s$ variables distintas del listado, cero si faltan variables. Basta evaluar por clase $\prod_x(1+X_xz)$ truncado en $r+1$ y después multiplicar truncando en $r,j$. Los monomios de $F_{r,j}$ tienen grado $d$ y coeficientes no negativos. La dificultad es exigir que ningún punto se repita entre primos.

### 3.2. Menos de $4^d$ evaluaciones con espacio polinómico

Para cada monomio, con puntos $x_1,\ldots,x_d$ repetidos si procede, queremos su coeficiente multiplicado por
$V(x_1,\ldots,x_d)^2=\prod_{i<i'}(x_{i'}-x_i)^2$.
La suma buscada es positiva exactamente cuando existe un testigo sin repetición. Usamos el cuadrado para evitar cancelaciones.

Sean $q=2d-1$, $N=\{1,\ldots,q\}$, $w(x)=(1,x,\ldots,x^{d-1})^{\mathsf T}$ y $l_i(x)$ la base de interpolación de Lagrange en $N$. Escriba $l_U=\sum_{i\in U}l_i$ y
$$
 W_U=\sum_{\substack{B\supseteq U,\ B\subseteq N\\ |B|=d}} V(B)^2 .
$$
La suma deseada vale
$$
 \sum_{U\subseteq N,\ |U|\le d}(-1)^{d-|U|}W_U
                       F_{r,j}\big((l_U(x))_{x\in H}\big).          \tag{6}
$$
Para demostrarlo se trabaja monomio a monomio. Cada entrada de $w(x)w(x)^{\mathsf T}$ es un polinomio de grado a lo sumo $q-1$. Sustituya la interpolación de esta matriz en
$\det(\sum_{a=1}^d z_a w(x_a)w(x_a)^{\mathsf T})$.
Antes de sustituir es $V(x_1,\ldots,x_d)^2\prod_a z_a$. Después, Cauchy–Binet da $\sum_{|B|=d} V(B)^2 \prod_{i\in B}\sum_a z_a l_i(x_a)$. El coeficiente de $\prod_a z_a$ en el producto para $B$ es la suma sobre biyecciones de los $a$ a los $i\in B$. Por inclusión y exclusión es $\sum_{U\subseteq B}(-1)^{d-|U|}\prod_a l_U(x_a)$, pues se descartan las aplicaciones que omiten algún índice. Reagrupar por $U$ prueba (6).

No se enumeran las extensiones en cada $W_U$. Si $b=d-|U|$, una segunda aplicación de Cauchy–Binet da
$$
 W_U=V(U)^2\det\left[
     \sum_{x\in N} x^{i+j}\prod_{a\in U}(x-a)^2
   \right]_{0\le i,j<b}.                                           \tag{7}
$$
El determinante vacío vale uno. Para $b>0$ la matriz es definida positiva por ser de momentos con al menos $b$ nodos distintos de peso positivo. La eliminación sin fracciones de Bareiss tiene pivotes positivos y divisiones exactas por la identidad de menores de Sylvester. También se puede usar eliminación racional reduciendo fracciones.

El número de $U$ es $\sum_{a=0}^d\binom{2d-1}a<4^d$. Para pesos enteros se evalúa con
$$
 (q-1)!\,l_i(x)=(-1)^{q-i}\binom{q-1}{i-1}\prod_{s\in N\setminus\{i\}}(x-s)
$$
y se divide la suma final por $((q-1)!)^d$. Los pesos tienen $O(n\log(2n))$ bits. Los momentos también y sus menores $O(n^2\log(2n))$ por expansión. En el producto truncado cada monomio usa a lo sumo $2n$ valores y hay a lo sumo $(1+n2^n)^n$ elecciones incluso contando todas las opciones. Bastan $O(n^2\log(2n))$ bits en los acumuladores, incluyendo los signos y el número de términos. Con tablas de hasta $O(n^2)$ posiciones, $O(n^4)$ operaciones aritméticas por $U$ son suficientes. Con productos y divisiones escolares se obtiene, por ejemplo, $O(n^8\log^2(2n))$ operaciones de bits por $U$, más almacenamiento polinómico. Estos son mayorantes de un algoritmo con tablas, sin suponer tiempo unitario para enteros grandes.

### 3.3. Combinación, optimalidad limitada del método y recuperación

Para cada prefijo se puede escoger entre (1) y (6) comparando
$$
 1+\sum_{a=t+1}^h\binom ha,\qquad
                \sum_{j\text{ de (5)}}4^{r+j}.                    \tag{8}
$$
Los atajos por capacidad y por $r\le0$ se aplican antes. Así, con $r$ pequeño se paga $2^{O(r)}$ incluso para $h$ grande. Siempre basta un factor polinómico por $4^{A(T)}$, con independencia de $t$. Para esta versión se toma $K=\max(1,\lfloor(\log_2 n)/2\rfloor)$. El logaritmo binario del coste es a lo sumo
$$
 2Q\big(\ell+1+\gamma-\log(2\log 2)+o(1)\big).                    \tag{9}
$$
Por monotonía, $\lceil\log_2(n+1)\rceil$ decisiones bastan para el mínimo. Para devolver clases se conserva un prefijo ganador y se fija cada primo de la cola a la primera clase que permita completar en lo que queda. Son a lo sumo $n^2$ decisiones adicionales con menor capacidad. Si hay puntos pendientes siempre se puede exigir que la clase elegida toque alguno, sustituyendo una clase vacía si hace falta. Así $r$ tampoco crece hasta agotar los puntos. Esta reducción justifica (3) y (9) con testigo y permite todos los cortes a la vez con otro factor polinómico. La escala de reparación de [B-119 §2](../reparar/informe.md) queda incluida. Una sola solución en tamaño finito no produce la sucesión que exigiría la parte II.

Una limitación **solo de la extracción genérica por evaluaciones** ayuda a precisar el obstáculo. En $h$ variables y grado $h$, sea una forma lineal no nula en $\prod_i X_i$ que anule todos los monomios con menos de $h-t$ variables distintas. Si se escribe como combinación de $N$ evaluaciones escalares, necesariamente
$$
 N\ge\binom h{\lfloor h/2\rfloor}\bigg/
       \sum_{i=0}^t\binom{\lfloor h/2\rfloor}{i}\binom{\lceil h/2\rceil}{i}.
$$
Escriba $X^S=\prod_{i\in S}X_i$. Evalúe la forma en $X^S X^{[h]\setminus T}$ para dos subconjuntos de tamaño $\lfloor h/2\rfloor$. Cada evaluación escalar aporta una matriz de rango a lo sumo uno. Elija ávidamente una familia de subconjuntos con $|T\setminus S|>t$ para distintos miembros. Cada elección descarta a lo sumo el denominador de la fórmula y la submatriz es diagonal invertible. Para $t=o(h)$ ese denominador es $\exp(o(h))$ por $\binom mi\le(em/i)^i$ para $i>0$. Así, cuando $h\sim Q\ell$ y $t=O(Q)$ esta clase genérica de filtros no cambia el orden del exponente. La restricción a productos procedentes de progresiones reales, un algoritmo que no sea lineal en las evaluaciones o una deducción aritmética anterior al filtro quedan fuera de esta barrera.


## 4. Lema de elección simultánea para listas amplias

Damos una herramienta de redondeo exacto. Los puntos pueden ser cualesquiera. La hipótesis de carga se refiere a ellos individualmente, lo que será importante en §§5 y 7.

Hay a lo sumo $n$ etiquetas y $n$ puntos. Cada etiqueta tiene a lo sumo $n$ opciones no vacías, subconjuntos de tamaño a lo sumo $K+1$ con $K\le L^2$. Las opciones de una etiqueta son disjuntas. Dos puntos distintos aparecen juntos en las opciones de a lo sumo una etiqueta. Para clases de primos mayores que $\sqrt n$ restringidas a una lista cualquiera esto vale porque el producto de dos pasos distintos excede toda diferencia no nula. Para cada etiqueta se da una distribución racional sobre sus opciones con pesos $w_e$ de longitud polinómica y máximo $n^{-1+o(1)}$.

Particione las etiquetas en $O(1+\log L)$ grupos ordenados. Escriba $g(e)$ para el grupo de la opción $e$, $d_{gx}=\sum_{e:\,g(e)=g,\ x\in e}w_e$ y $D_g=\max_x d_{gx}$, todos iniciales. Suponga
$$
 \sum_g D_g\le1/16,\qquad
 \max_e\sum_{g\le g(e)}\sum_{x\in e} d_{gx}=o(L).                   \tag{10}
$$
Entonces para $n$ suficientemente grande se elige **una opción por etiqueta, todas disjuntas**, en tiempo polinómico en bits. La condición segunda admite $K$ constante sin requisito adicional.

### 4.1. Elección aleatoria que se hará determinista

Trabaje por grupos en el orden indicado. Al elegir una opción se retira su etiqueta y se anulan todas las opciones que tocan sus puntos. $S_p$ es la suma actual de pesos de la etiqueta $p$ y $D_{gx}'$ el grado ponderado actual en $x$ del grupo $g$. Con $M_g$ etiquetas iniciales y $m_g$ restantes en ese grupo, observamos $Z_{gx}=M_g D'_{gx}/m_g$. Solo se vigilan puntos aún libres y grupos aún pendientes. Ponga $\tau=(1+\lfloor\log_2 n\rfloor)^{-6}$. Se mantienen las cotas
$$
             1/2\le S_p\le2,\qquad Z_{gx}\le2(d_{gx}+\tau).        \tag{11}
$$
Al entrar en la parte final de un grupo se deja de vigilar su propio grado $Z$. Las coordenadas que salen de vigilancia se congelan en su último valor anterior a la retirada. Se siguen vigilando las sumas $S_p$ hasta retirar cada etiqueta.

En un grupo $a$ con $m=m_a\ge\lceil n^{3/4}\rceil$, escoja provisionalmente una de las $m$ etiquetas por igual y una de sus opciones con probabilidades $w_e/S_p$ usando los pesos **actuales**. Para cada opción $f$ aún viva calcule la probabilidad $h_f$ de que se la toque, condicionada a que no se escoge su propia etiqueta. Es la suma de las probabilidades de las elecciones incompatibles, con denominador de etiquetas $m-1$ o $m$ según pertenezca o no al grupo activo. Por unión sobre sus puntos y (11),
$$
 h_f\le \frac{2\sum_{x\in f}D'_{ax}}{m-1}
       \le\frac{8}{M_a}\sum_{x\in f}(d_{ax}+\tau).                  \tag{12}
$$
A cada $f$ superviviente se le da peso $w_f/(1-h_f)$ redondeado hacia abajo a múltiplo de $n^{-6}$. Antes del redondeo la esperanza condicional de su nuevo peso, **incluyendo la posibilidad de morir**, es $w_f$. En la parte final, cuando quedan menos de $\lceil n^{3/4}\rceil$ etiquetas del grupo, se elige en orden cualquiera una opción de peso positivo por etiqueta, anulando las incompatibles sin reponderar.

Mientras se cumple (11), (12) da $h_f\le n^{-3/4+o(1)}$. Cada grupo interviene a lo sumo $M_a$ veces antes de la retirada de $f$. Sumando (12) sobre estos pasos se obtiene $o(L)$ por (10) y por $K\tau(1+\log L)=o(1)$. Así los pesos nunca son mayores que $n^{-1+o(1)}$, usando $(1-h_f)^{-1}\le\exp(2h_f)$. Este argumento se aplica al prefijo hasta el primer posible fallo de (11), incluido su último cambio.

### 4.2. Variaciones y deriva

Seguimos las coordenadas $Y_i$ dadas por $S_p,-S_p$ y $Z_{gx}$, con el convenio de congelación. En cada paso se dan cotas superiores $b_i$ para la esperanza condicional de $\Delta Y_i$.

* En los pasos aleatorios las dos sumas con signo tienen $b_i=n^{-5}$ por (12), la esperanza condicional exacta y el redondeo de a lo sumo $n$ opciones. Congelar la etiqueta escogida respeta la cuenta.
* Para el grado en un punto libre, antes de la congelación por muerte de ese punto, la esperanza de $Z_{gx}$ no aumenta. En efecto, para $g=a$ la supervivencia de la etiqueta aporta exactamente el factor $(m-1)/m$ que cancela el cambio de normalización. Para $g\ne a$ no cambia el denominador. Si muere $x$, el grado nuevo sería cero. Congelarlo cuesta en esperanza a lo sumo su valor anterior por la probabilidad de tocar $x$, acotada por $2D'_{ax}/m$. Por tanto basta
$$
                  b_i=8(d_{gx}+\tau)(D_a+\tau)/M_a .
$$
* En las partes finales los grados que se siguen midiendo no aumentan. Para $S_p$ y $-S_p$ basta $b_i= n^{-7/8}$ redondeado hacia arriba a múltiplo de $1/n$, ya que se anulan a lo sumo $K+1$ opciones de una etiqueta superviviente.

Todos los cambios absolutos y todas las cotas $b_i$ son $\le n^{-3/4+o(1)}$. Para $S_p$ basta contar $K+1$ opciones perdidas, la reponderación de una suma $\le2$ y el redondeo. Si $x$ sigue libre, por cada punto de la opción elegida desaparece **a lo sumo una** opción que contenga a $x$, por la hipótesis sobre parejas. Se añade a lo sumo otra por la retirada de la etiqueta. Este coste y los redondeos se multiplican a lo sumo por $O(n^{1/4})$ al normalizar. La reponderación del grado normalizado cuesta $O(\max h_f)$ y el cambio de denominador $O(1/m)$ por (11). Si $x$ muere su coordenada se congela. En el tramo final del grupo activo su grado ya no se usa.

### 4.3. Potencial racional

Con $\theta=\lfloor n^{1/4}\rfloor$, inicie un producto en uno por coordenada y multiplique en cada paso por $1+\theta(\Delta Y_i-b_i)$. Todos los factores son positivos para $n$ grande y la esperanza condicional de la suma de productos no crece. Se elige una rama de peso positivo en la que esa suma sea mínima. En los pasos finales cada factor es a lo sumo uno. Hay a lo sumo $n^3$ coordenadas para $n$ grande. De $\log(1+u)\ge u-u^2$ para $|u|\le1/2$, en todo prefijo,
$$
 Y_i-Y_i(0)\le \sum b_i+3L/\theta+\theta\sum(\Delta Y_i-b_i)^2
            \le \sum b_i+n^{-1/4+o(1)}.
$$
Para las sumas con signo $\sum b_i=o(1)$ porque hay $O(n^{3/4}(1+\log L))$ pasos finales. Para un grado es a lo sumo $8(d_{gx}+\tau)\sum_a(D_a+\tau)\le(1/2+o(1))(d_{gx}+\tau)$. Como $n^{-1/4+o(1)}=o(\tau)$ se excluye el primer fallo de (11). Esto garantiza también la opción positiva solicitada en cada paso final.

Hay a lo sumo $n$ pasos, con a lo sumo $n^2$ ramas a examinar por paso. Se calculan las probabilidades desde pesos iniciales o múltiplos de $n^{-6}$. Una suma de un número polinómico de fracciones de longitud polinómica usa longitud polinómica tomando como denominador el producto. Las reponderaciones se redondean antes de reincorporarlas al estado. Cada producto del potencial reúne a lo sumo $n$ factores y la suma se rehace sin realimentarla. No se computan logaritmos reales en el algoritmo. La discusión es asintótica. Si una ejecución pequeña no conserva las cotas o falla la elección, se puede comprobar el testigo y recurrir al §3.

## 5. Corte alto con precisión exacta

Sea $P\subset(n/K,n]\cap\mathbb P$, $K=o(L^2)$ entero positivo. Defina
$$
 k_p=\lfloor(n-1)/p\rfloor,\quad r_p=n-k_pp,\quad c_p=k_p+1.
$$
Las clases de $c_p$ puntos son exactamente las de primer punto $1,\ldots,r_p$. Si $p\mid n$ se tiene $r_p=p$, en particular $p=n$ da $k_p=0$. Ese último primo se puede dejar para el final porque $A(P)=O(Q\log(2K))=o(n)$ por la cota elemental de los primos en bandas diádicas.

Sea $B=1+\lfloor\log_2 n\rfloor$, $D=\max_{j\le K}\#\{d:d\mid j,\ d>0\}$, donde $j\ge1$. Ponga
$$
 Z=2^{D(1+\lfloor\log_2 B\rfloor)^2},\qquad R=Z^4,\qquad
 E=\{p\in P:r_p\le R\}.
$$
Se tiene $\log Z=L^{o(1)}$. En efecto para cualquier $\epsilon>0$ y todo primo suficientemente grande $v$, $a+1\le 2^a\le v^{\epsilon a}$ para $a\ge1$. Los finitos primos menores cuestan una constante usando $\sup_a (a+1)/v^{\epsilon a}<\infty$. Así el número de divisores de $j$ es $O_\epsilon(j^\epsilon)$. En particular $R=n^{o(1)}$ y eventualmente $R<n/B^5$.

**Teorema II.** Sea $\nu_E$ el máximo número de clases máximas disjuntas de primos distintos de $E$. Para $n$ suficientemente grande,
$$
       \min\#\{\text{huecos con }P\}=n-A(P)+|E|-\nu_E .             \tag{13}
$$
Los $r_p$ de $E$ son distintos, pues dos de sus primos no pueden dividir el mismo $n-r_p\in[1,n]$. Así $|E|\le R$. Enumerar por primo las $r_p$ clases máximas o la omisión cuesta a lo sumo $(R+1)^R$ palabras, con espacio polinómico por enumeración secuencial. Para cada punto de la unión de las clases elegidas en $E$, atribúyalo a una de las etiquetas que lo cubren. Las etiquetas que reciben $c_p$ puntos dan clases máximas disjuntas. El resto recibe a lo sumo $k_p$, de donde la cota inferior de (13) incluso añadiendo todas las demás capacidades. Para alcanzarla, escoja las $\nu_E$ clases y complete los demás primos de $E$ mediante clases cortas disjuntas. Hay $p-r_p\gg n/K$ de ellas por primo y los puntos anteriores descartan a lo sumo $(K+1)R=o(n/K)$.

Queda demostrar que esta elección se prolonga con clases máximas disjuntas en los demás primos. Damos la prueba para **cualquier** elección inicial de las clases de $E$ que se deba evitar. En particular, eligiendo primero solo clases cortas disjuntas en $E$ se obtiene en tiempo polinómico un error aditivo a lo sumo $R$.

### 5.1. Dos recuentos elementales

Para un intervalo real de longitud $H$ y un entero $z\ge2$,
$$
 \#\{\text{primos del intervalo mayores que }z\}
 \le H/\log z+z^2(1+\log z)^2 .                                    \tag{14}
$$
Usamos la criba cuadrática de Selberg e incluimos el cálculo. Sea $A_z=\sum_{d\le z}\mu^2(d)/\varphi(d)\ge\sum_{h\le z}1/h\ge\log z$, agrupando por el radical de $h$. Escriba $y_d=\mu(d)/(\varphi(d)A_z)$ y $\lambda_d=d\sum_{j\le z,\ d\mid j}\mu(j/d)y_j$. Entonces $\lambda_1=1$, $|\lambda_d|\le d/\varphi(d)\le\tau_0(d)$ con $\tau_0$ el número de divisores, y $\sum_{d\le z,\ i\mid d}\lambda_d/d=y_i$. La suma en el intervalo de $(\sum_{d\mid x,\ d\le z}\lambda_d)^2$ cubre los primos contados. Su término principal es $H\sum_i\varphi(i)y_i^2=H/A_z$, por $\gcd(d,e)=\sum_{i\mid d,e}\varphi(i)$. El error es a lo sumo $(\sum_{d\le z}\tau_0(d))^2\le z^2(1+\log z)^2$. Basta aplicar esto a intervalos positivos, contando los múltiplos con error a lo sumo uno.

Si $k_p=k\ge1$, $k_q=j\ge1$, $r_p=r$ y $r_q=s\le r$, una clase cualquiera de $q$ bloquea a lo sumo
$$
               4jr/p+2\gcd(k,j)                                   \tag{15}
$$
clases máximas de $p$. De haber un impacto con índice $i_0$ de la clase de $q$, los demás índices $i\in[0,j]$ satisfacen
$\|(i-i_0)q/p\|_{\mathbb R/\mathbb Z}\le r/p$.
Como $q/p=k/j+(r-s)/(jp)$, se requiere $\|(i-i_0)k/j\|\le2r/p$. En $j$ índices consecutivos se recorre la malla de paso $\gcd(k,j)/j$ con multiplicidad $\gcd(k,j)$. El índice adicional cuesta a lo sumo otro punto. Esto prueba (15) incluso si las clases anteriores eran cortas.

### 5.2. Pocos orígenes

Ponga $U_0=n/B^5$. Tras $E$, procese los primos con $R<r\le U_0$ en orden creciente de $r$. Para estimar también el efecto de este tramo sobre un primo posterior con $r>U_0$, use $u=\min(r,U_0)$. Los primos previos con longitud $j+1$ cumplen $(n-u)/j\le q<n/j$. Por (14) y (15), el total de opciones bloqueadas es a lo sumo
$$
 \frac{4K(r/p)u+2D(1+\log K)u}{\log z}
       +O(K^2z^2(1+\log z)^2).                                    \tag{16}
$$
Aquí $\sum_{j\le K}\gcd(k,j)/j\le\tau_0(k)(1+\log K)$ por suma de divisores. Se tiene $Ku/p\le K^2/B^5=o(1)$. Si $r\le\sqrt n$ tome $z=Z$ y si $r>\sqrt n$ tome $z=\lfloor n^{1/10}\rfloor$. Son menores que los primos contados. En ambos casos (16) es $o(r)$ uniformemente, usando $r> Z^4$ en el primero. Por tanto se puede elegir ávidamente una clase máxima en este tramo. Cada primo restante conserva al menos $r_p/2$ clases máximas disponibles.

### 5.3. Muchas opciones y longitudes desiguales

En las clases máximas disponibles para $r_p>U_0$ distribuya peso uniforme, a lo sumo $2/r_p$. Reúna las etiquetas con $M\le k_p<2M$ para cada potencia de dos $M$, de mayor a menor $M$. El peso inicial máximo es $n^{-1+o(1)}$. Para cada $j$ y cada banda $U\le r_q<2U$ con $U=2^i U_0$, $i\ge0$, (14) con $z=\lfloor n^{1/10}\rfloor$ da $O(U/(jL))$ primos de longitud $j+1$. El error de (14) se absorbe porque $U\ge n/B^5$ y $j\le L^2$. Hay $O(1+\log L)$ bandas. Luego la suma de máximos de carga de los grupos es
$O((1+\log L)^2/L)=o(1)$.

Para la segunda condición de (10), fije una opción $e$ de longitud $k+1$ y un grupo anterior o igual $M$, así que $k<2M$. Si $x\in e$ pertenece a una opción máxima de $q$ con $M\le j=k_q<2M$ y $U\le s=r_q<2U$, entonces
$$
           |x/n-i/j|\le 2U/n\quad\text{para algún }0\le i\le j.
$$
En efecto $x=a+iq$, $1\le a\le s$ y $x-i n/j=a-is/j$. Para un $j$ y una pareja $x,i/j$ el peso total de esos primos es $O(1/(jL))$ por el recuento previo. Si la fracción reducida tiene denominador $d$, al sumar sobre $j\in[M,2M)$ múltiplo de $d$ se paga $O(1/(dL))$.

Las fracciones distintas con denominador $\le2M$ distan al menos $1/(4M^2)$. Por tanto hay a lo sumo $N_0=O((k+1)(1+M^2 U/n))$ parejas de punto y fracción. Cada fracción interviene $O(1)$ veces, pues $U\le n/M$ en una banda no vacía y los puntos de $e/n$ distan al menos $1/(k+1)$. El peso $\sum 1/d$ de estas parejas es $O(\sqrt{N_0})$ separando en $d\le\sqrt{N_0}$, con a lo sumo $d+1$ fracciones por denominador, y el resto. Si no hay parejas el coste es cero.

Sumando las bandas por la serie geométrica de $\sqrt U$ se obtiene
$$
 \sum_{x\in e} d_{M,x}
       \ll \frac{\sqrt{k+1}}L(1+\log L+\sqrt M).
$$
Al sumar en $M$ queda $O((\sqrt K(1+\log L)^2+K)/L)=o(L)$. Se cumple (10) y el §4 completa la elección. Esta cuenta utiliza que los grupos que preceden a una etiqueta tienen longitud comparable o mayor. Un mayorante por el grado máximo multiplicado por $K$ introduciría factores logarítmicos evitables.

Esto termina (13). Una implementación uniforme puede verificar la prolongación y recurrir al método general si falla en un tamaño pequeño. Para evitar construir un parámetro absurdo cuando $K$ se dé fuera del régimen, se puede ir directamente al §3 cuando $K>B^2$ o $R\ge n/B^5$, comprobando esto último por longitud binaria. La prueba no promete exactitud del algoritmo rápido para listas de puntos arbitrarias. En efecto, incluso con $P=\{2,3\}$ y $n=4$ la capacidad no basta. También para primos mayores que la raíz, en $n=8$ las dos clases máximas de 3 tropiezan con la única de 7.


## 6. Capacidad de la cola cuando el prefijo usa un centro

Fije $b\in\{0,\ldots,n\}$, $1\le J\le\min(y,n/y)$. Las clases de $y<p\le n/J$ pasan por $b$. En $P_J=\{p\text{ primo}:n/J<p\le n\}$ son libres. Sea $h(b,y,J)$ el mínimo en esta familia. Escriba
$$
 \mathcal S_b(y)=\{x\in I:x\ne b,\ P^+(|x-b|)\le y\},\quad
 S_b=|\mathcal S_b(y)|,\quad P^+(1)=1,
$$
$$
 B_p=\left\lfloor\frac{(b-1)_+}p\right\rfloor+
     \left\lfloor\frac{n-b}p\right\rfloor,\quad
 G_b(P_J)=\sum_{p\in P_J}(c_p-B_p),\qquad c_p=\lceil n/p\rceil.
$$
$P^+$ denota el mayor factor primo. La [barrera de la ronda 3](../../../concentracion/ronda3/barrera.md) cuenta además de los lisos las $B_p$ posiciones $b\pm i p$ distintas de $b$ por cada primo libre. Como $1\le i<n/(n/J)=J\le y$ y $p>y$, estas posiciones tienen un único divisor primo mayor que $y$ en su distancia al centro. No se repiten ni las alcanza el prefijo. Recíprocamente, toda posición sin cubrir por el prefijo distinta de $b$ es de uno de esos tipos. Solo queda el posible punto $b$ cuando está dentro de $I$ y el prefijo está vacío. Luego
$$
                        h(b,y,J)\ge S_b-G_b(P_J).                  \tag{17}
$$
Cada sumando de $G_b$ está entre cero y dos porque la clase del centro tiene longitud $c_p$ o $c_p-1$ y solo se ha quitado el posible centro.

### Entrada analítica de III

Para distinguir lo demostrado aquí de lo importado, tomamos la siguiente versión de [lisosUk, §§1–4](../../../concentracion/ronda3/lisosUk.md) con [lisosU3](../../../concentracion/ronda3/lisosU3.md) y el recuento de [transferencia, §7.1](../../../concentracion/ronda3/transferencia.md). Véase la [lectura anterior](../../../concentracion/ronda3/revisiones/lisosUk.md). Estas fuentes dependen de [Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2) y de los resultados externos que detallan, entre ellos sus insumos de inversión, tipos I y II y progresiones con posible carácter excepcional. La aplicación de este informe es **condicional a la entrada siguiente** y no revisa de nuevo el artículo externo.

Fije $\lambda>0$, $y_\lambda=n^{1/\rho^{-1}(\lambda/L)}$ con $\rho$ la función de Dickman, y $f(v)=(L/\lambda)1_{P^+(v)\le y_\lambda}$ en los enteros positivos. Se usa $y_\lambda\to\infty$, $y_\lambda=n^{o(1)}$, y para $0<t\le1$ fijo
$$
                \Psi(tn,y_\lambda)=(\lambda t+o(1))Q,
$$
donde $\Psi$ cuenta lisos positivos. En todo intervalo entero con extremos positivos y longitud comparables a $n$, y para cada orden fijo $s\ge2$, se usa un modelo $g$ con $\|g-1\|_\infty=o(1)$ y $\|f-g\|_{U^s}\le\exp(-(\log L)^2)$. La norma es la de la extensión por cero en los enteros dividida por la del indicador del intervalo. Se permite partir en un número fijo de intervalos con longitud a lo sumo su extremo inicial. No se pide una estimación con $\lambda$ ni $s$ creciendo con $n$. El [resultado B-140](../franjadiv/alcance.md) para factores mayores que una potencia fija no se aplica directamente a este $y_\lambda$.

### Lema de aprovechamiento

Para cada entero fijo $J_0\ge2$, suponga
$$
            \lambda\ge 4096\log_2(2J_0),\qquad y\ge y_\lambda.      \tag{18}
$$
Entonces se pueden elegir clases máximas disjuntas, contenidas en $\mathcal S_b(y)$, para todos salvo $o(Q)$ primos de $(n/J_0,n]$. El error es uniforme en $b$ e $y$ bajo esas condiciones. Esto sirve para cualquier subfamilia por restricción. Antes de demostrarlo, deduzcamos las consecuencias. Cada primo usado sustituye a su clase del centro. Para el resto se toma esa clase original. Los puntos nuevos son lisos, no hay choques entre ellos y se sacrifican a lo sumo los $B_p$ puntos de cada clase retirada y un posible centro. Por (17) se obtiene
$$
 0\le h(b,y,J)-S_b+G_b(P_J)
 \le 2\pi(n/J_0)1_{J>J_0}+o(Q).                                    \tag{19}
$$
El $o(Q)$ absorbe el punto excepcional y los fallos para $J_0$ fijo. No se suma un error por longitud de una clase fallida, pues se mantiene su clase del centro.

Si $S_b/Q\to\infty$, para cada $\lambda$ fijo se tiene al final $y\ge y_\lambda$ por monotonía y $S_b\le 2\Psi(n,y)$. Dejando primero $J_0$ fijo y después haciéndolo tender a infinito se concluye
$$
                   h(b,y,J)=S_b-G_b(P_J)+o(Q).                    \tag{20}
$$
La misma conclusión vale para $y\ge n^a$ con $a>0$ fijo porque (18) acaba siendo válida para cada $J_0$. Con $J\to\infty$ se tiene uniformemente en $b$
$$
    G_b(P_J)=\big(1+\mathcal H(b/n)+o(1)\big)Q,
    \qquad\mathcal H(t)=-t\log t-(1-t)\log(1-t),                    \tag{21}
$$
con $0\log0=0$. En efecto, se reemplaza $(b-1)_+$ por $b$ con error $O(\log n)$ contado en los divisores primos de $b$ si $b>0$. Para $t=b/n$ se integra por el TNP $\lceil1/u\rceil-\lfloor t/u\rfloor-\lfloor(1-t)/u\rfloor$ en $(0,1]$. Hay un número uniformemente acotado de saltos lejos del cero y el tramo $(0,\delta]$ cuesta $O(\delta)$ en el límite. Con $F(v)=\int_v^1\lfloor1/u\rfloor\,du=\log(1/v)+C+o(1)$, la contribución de los suelos es el límite de $F(v)-tF(v/t)-(1-t)F(v/(1-t))$, que da $\mathcal H(t)$ en el interior. En los extremos se anula directamente. Así (20) alcanza el techo de la ronda 3 para la **ganancia al reducir huecos** en el régimen indicado. No implica cubrir por completo.

## 7. Demostración del lema de aprovechamiento

### 7.1. Dónde iniciar una clase máxima

Trabajamos primero en $[0,1]$, con $t=p/n$, $1/(k+1)<t<1/k$, $1\le k<J_0$, $r=1-kt$. Una clase máxima tiene puntos $z+it$, $0\le i\le k$, $0<z\le r$. Para cada $k$ se elimina de $[0,1]$ el entorno de radio $1/(16d^3)$ de cada fracción $i/k$ escrita con denominador reducido $d$, incluidos los extremos. La longitud eliminada es a lo sumo $(2+\sum_{d\ge2}1/d^2)/8<1/2$. Sea $g_k$ la densidad uniforme sobre lo restante, de máximo $\le2$. Damos a $z$ la densidad $g_k(z/r)/r$ y a $t$ la medida $dt$ de cada banda.

La densidad total proyectada en los puntos $x=z+it$ es a lo sumo $120\log_2(2J_0)$. Para verlo, $x=i/k+r(z/r-i/k)$. Si $x=i/k$ la densidad de esa posición es cero. En los demás casos la integral en $r$, con $|dt|=dr/k$, es a lo sumo
$$
 \frac2k\min\left\{\log(16d^3),\,
           \left[\log\frac1{k|x-i/k|}\right]_+\right\}.
$$
En efecto $|x-i/k|\le r\le\min(1/k,16d^3|x-i/k|)$. Agrupe $M\le k<2M$ y $D\le d<2D$, con $M,D$ potencias de dos, $D\le M$. Para que el mínimo supere $v\ge0$ se necesita $v<\log(128D^3)$ y una fracción a distancia $<e^{-v}/M$. Hay a lo sumo $1+8D^2e^{-v}/M$ fracciones reducidas por separación. Cada una cuesta a lo sumo $4/D$ al sumar $2/k$ sobre múltiplos de $d$. La contribución del grupo $M$ queda acotada por
$$
 4\sum_{D\le M,\ D\text{ diádico}}
     \left(\frac{\log(128D^3)}D+\frac{8D}M\right)
 \le 4(20\log 2+16)<120 .
$$
Esta exclusión de racionales evita acumulación en la proyección cuando $r$ es muy pequeño.

### 7.2. Realización sobre los lisos

Basta trabajar sobre una subsucesión con $b/n\to\beta$. Fije $\epsilon>0$. En cada banda minoramos la densidad por una combinación positiva $W_k(t,z)$ de rectángulos interiores cerrados, perdiendo en total menos de $\epsilon$ de masa. Se quitan primero $r$ muy pequeños y entornos de las rectas $z+it=\beta$, de medida arbitrariamente pequeña para la medida absolutamente continua anterior. Después se aproxima por escalones interiores en las piezas continuas. Se toman soportes con margen fijo en todas las desigualdades estrictas y $0<z<r$. Los bordes compartidos se asignan a una sola pieza. Queda una proyección en $t$ de densidad $w_k(t)\le1$ y una proyección total en $x$
$$
            F(x)=\sum_{k,i}\int W_k(t,x-it)\,dt
                  \le120\log_2(2J_0).
$$

Para cada primo $p$ y cada primer punto entero $a$ en los soportes dé a la opción $a,a+p,\ldots,a+kp$ el peso
$$
       \frac1n W_k(p/n,a/n)\prod_{i=0}^k f(|a+ip-b|).               \tag{22}
$$
Los puntos están en $I$, todos a distancia comparable a $n$ del centro, la fila es máxima y, para peso positivo, todos pertenecen a $\mathcal S_b(y)$. Los pesos son $O_{\epsilon,J_0,\lambda}(L^{J_0}/n)$. Los extremos exactos de las bandas de $p$ pueden costar $O(J_0)$ etiquetas, que se omiten.

Escriba $T_p$ para el peso total por primo y $D_x$ para el peso en un punto. Afirmamos
$$
 \sum_{p}|T_p-w_k(p/n)|=o(Q),\qquad
 \sum_{x\in\mathcal S_b(y_\lambda)}
               |D_x-F(x/n)/\lambda|=o(Q),                         \tag{23}
$$
donde $k$ en la primera suma es el de la banda de $p$. La discrepancia segunda solo se mide en los lisos de nivel $\lambda$. En los demás puntos el peso es cero.

Para la primera fórmula pruebe con una máscara arbitraria de módulo a lo sumo uno en $p$, en particular el signo de la diferencia. En la suma normalizada por $Q$ se tiene un promedio con denominador $n^2$, peso primo $L1_{p\text{ primo}}$ por la máscara y las formas lisas $a+ip-b$, tomando sus signos fijos en cada rectángulo. Se pueden sustituir los factores lisos por uno con error $o(1)$, como se justifica abajo. La suma restante en $a$ es una suma de Riemann con error $O(1/n)$ tras dividir por $n$.

Para la segunda fórmula sea
$$
 N_x=\frac Ln\sum_{k,i}\ \sum_{p\text{ primo}}
 W_k(p/n,(x-ip)/n)
 \prod_{\substack{0\le j\le k\\j\ne i}} f(|x+(j-i)p-b|).
$$
En el conjunto correspondiente $D_x=N_x/\lambda$. Extendemos $f(0)=0$. Se tiene
$$
 \frac1n\sum_{x\in I} f(|x-b|)\big(N_x-F(x/n)\big)^2=o(1).          \tag{24}
$$
Al desarrollar el cuadrado aparecen, en la parte cuadrática, las variables $x,p,q$, dos pesos primos y las formas $x-b$, $x+(j-i)p-b$, $x+(j'-i')q-b$ con desplazamientos no nulos en los dos últimos grupos. Todas sus partes lineales son dos a dos independientes. Se cuenta **una sola vez** el factor común en $x$. El caso $p=q$ es parte de la suma sobre dos variables libres y no hay condición de desigualdad. En la parte lineal se usa solo un grupo y en la constante solo el factor común. Sustituidos todos los factores lisos por uno, el análogo de $N_x$ difiere de $F(x/n)$ en $o(1)$ uniformemente, por el TNP en intervalos con extremos variables dentro de una banda fija. Esto se ve para cada rectángulo intersectando su intervalo de $t$ con el impuesto por $x/n-it$. El término con $i=0$ solo lleva un indicador en $x/n$. De (24) se sigue (23) por Cauchy–Schwarz y el recuento escalar de lisos.

**Justificación de las sustituciones.** Las restricciones en $t$ son máscaras en el primo. Las de $z$ están en la forma de índice cero y se incorporan a esa forma. En (24) los pesos $F(x/n)$ son lineales a trozos con un número fijo de tramos y se pueden aproximar de modo uniforme por escalones arbitrariamente precisos, tratando los saltos por separado. Para evitar multiplicar este error por potencias de $L$, primero se prueba la sustitución en cada escalón fijo y se usa positividad con un mayorante constante en el mismo soporte. Allí la masa total está acotada tras esa primera sustitución. Los intervalos de las formas se pueden fijar en la variable de posición dividida por $n$, con margen respecto a $\beta$. Al tomar distancias se obtienen intervalos de longitud y extremos comparables a $n$ para la entrada de §6. Si un lado degenerado fuerza un valor aislado su contribución es $O(L^{O_{J_0}(1)}/n)$. En la parte constante de (24) se usa directamente el recuento escalar.

En cada término con dos o tres variables, los indicadores de las coordenadas libres se incluyen en las formas ya presentes. Trabaje módulo un primo entre $C n$ y $2C n$ con $C$ fijo suficientemente grande según $J_0$, de modo que no haya vueltas en los soportes. Se puede partir la coordenada $x$ en un número fijo de intervalos interiores alejados de $\beta$ porque el producto de los soportes ya exige esa separación. Si hay varias restricciones sobre la misma forma se reúnen primero. Las formas afines distintas tienen partes lineales no proporcionales también en el cuerpo finito para $n$ grande. El error al cambiar una forma lisa por su modelo se acota usando la norma de Gowers de la diferencia, de orden igual al número de otras formas, multiplicada por los supremos de estas y una constante de cambio de normalización. En efecto, para cada otra forma se toma una dirección que la anule y que proyecte a uno en la distinguida. Se promedia a lo largo de las rectas en esa dirección, se quita la forma invariante por Cauchy–Schwarz y se desdobla el producto. En los pasos siguientes se quitan juntas todas las copias trasladadas de la forma correspondiente. Al terminar quedan los productos sobre cubos con incrementos independientes. El paso de la norma de intervalo a la del grupo se justifica porque cada cara de un cubo contenido en el intervalo se levanta a una igualdad entera, al ser su longitud menor que un cuarto del módulo. Traslaciones y reflexiones no cambian la norma. Basta orden fijo, al menos dos en los términos con un primo. El error $\exp(-(\log L)^2)$ absorbe todos los supremos $O(L)$ en número fijo. Después se reemplazan los modelos por uno usando su error puntual $o(1)$ y el hecho de que los pesos primos restantes tienen media acotada en variables distintas. En particular no se ha supuesto independencia de los huecos ni se ha reemplazado un primo variable por un entero aleatorio.

### 7.3. Asignación y coste

Por (18), $120\log_2(2J_0)/\lambda<1/32$. Se puede recortar peso hasta que cada grado de punto sea $\le1/32$ y cada masa de etiqueta sea $\le1$. Por (23) la pérdida total al hacerlo es $o(Q)$, pues los recortes anteriores no incrementan los excesos. Por el TNP la suma de las masas por etiqueta es al menos la cantidad de primos de la banda menos $\epsilon Q+o(Q)$, por la aproximación interior. Se retiran las etiquetas de masa inferior a $1/2$ y se renormaliza por etiqueta. Desaparecen a lo sumo $2\epsilon Q+o(Q)$ etiquetas y el grado máximo es $\le1/16$. Se aplica §4 con un solo grupo y tamaño de opción acotado. La prueba funciona para cada $\epsilon>0$ fijo y para cualquier subsucesión con $b/n$ convergente, lo que prueba la uniformidad anunciada.

Los pesos analíticos solo se necesitan para acreditar existencia. Para construir las distribuciones en bits, maximice su masa por programación lineal racional, con las dos cotas de recorte y la cota individual $2^{\lfloor\sqrt{\lfloor\log_2 n\rfloor}\rfloor}/n$. Esta última domina (22) para parámetros fijos. Se listan directamente las clases máximas de puntos de $\mathcal S_b(y)$, identificables dividiendo por primos. Son a lo sumo $n^2$ columnas y las restricciones tienen longitud polinómica. Se usa el teorema clásico de programación lineal en tiempo polinómico en bits para poliedros racionales, con obtención de un óptimo racional. También puede prescindirse de este teorema mediante la variante siguiente.

Para cada masa total entera $M$ entre cero y el número de etiquetas mantenga un vector con esa masa, cotas individuales y cotas por etiqueta, sin imponer de momento las de punto. La minimización lineal en este conjunto se hace llenando las opciones por coste creciente hasta la cota individual, la capacidad restante de su etiqueta o la masa pendiente. De cada etiqueta se puede usar su prefijo más barato para cualquier masa que reciba. La lista ordenada de todos esos costes marginales da la regla y detecta si $M$ es inalcanzable. Minimice $\Phi=\sum_x(D_x-1/32)_+^2$ por iteraciones. En el paso $i\ge0$ avance una fracción $\alpha_i=2/(i+2)$ hasta un mínimo de la linealización, con desempate fijo. La derivada de $v\mapsto(v-1/32)_+^2$ tiene constante de Lipschitz dos y los grados están entre cero y $n$. Por convexidad, el exceso sobre el mínimo satisface
$u_{i+1}\le(1-\alpha_i)u_i+\alpha_i^2 n^3$,
luego $u_i\le4 n^3/(i+2)$ para $i\ge1$ por inducción. Tras $n^8$ pasos, acepte la mayor masa con $\Phi\le n^{-3}$, que incluye para $n$ grande al menos la parte entera de la masa antes acreditada. Recorte el exceso con coste a lo sumo $\sqrt{n\Phi}\le 1/n$. Los vértices de las linealizaciones tienen denominador común $n$ y el denominador de los iterados divide $n\prod_{j<i}(j+2)$. Esto comprueba el coste polinómico de la variante sin un oráculo real.

En (20) no hace falta saber a qué velocidad diverge $S_b/Q$. Se pueden probar los enteros $J_0$ de dos a $n$, quedarse con los testigos válidos de las clases que sean libres y devolver la mejor elección completa, incluyendo la del centro. Si un ensayo queda fuera de las condiciones de §4 se descarta al primer fallo de sus cotas o al verificar la salida. Los pasos de ese ensayo siguen acotados polinómicamente, con el mismo redondeo, interrumpiéndolo si un denominador de probabilidad fuera cero. Cada $J_0$ fijo útil acaba cubierto por la garantía.

## 8. Dos aplicaciones y una obstrucción en el régimen crítico

**Sin restricción cerca de la raíz.** Elija $b=0$, $J=\min(y,n/y)$. La clase del centro son los múltiplos positivos del primo. Si $y\ge\sqrt n$ no queda prefijo. Si $\sqrt n\exp(-o(\sqrt L))\le y<\sqrt n$, el prefijo es $y<p\le n/y$. En él, la diferencia entre sumar techos y sumar suelos es a lo sumo $\pi(n/y)=o(Q)$. El exceso por multiplicidad se acota por las parejas, a lo sumo
$$
 \frac n2\left(\sum_{y<p\le n/y}\frac1p\right)^2=o(Q).
$$
En efecto la suma es $O((1+\log(n/y^2))/L)=o(1/\sqrt L)$ por bandas diádicas. En la cola (20) consigue su capacidad salvo $o(Q)$ sobre lo que deja ese prefijo, puesto que $S_0$ más las obligaciones son todos los huecos. La cota universal por capacidad prueba
$$
                H_n(y)=n-A(P)+o(Q).                               \tag{25}
$$
Para $y=n^a$ y $1/2\le a<1$ fijo, la misma sumación parcial del §2 y la integral de los techos dan $H_n(n^a)=(1+\log a)n-\gamma Q+o(Q)$. Para $a=1$ se tiene $n$ exactamente. Para $0<a<1/2$ fijo se conserva, por (20) y (21), la cota constructiva
$$
 H_n(n^a)\le
 \Psi(\lceil n/2\rceil-1,n^a)+\Psi(n-\lceil n/2\rceil,n^a)
                  -(1+\log2)Q+o(Q).
$$
Es una mejora sobre el centro sin retoques. No acredita la optimalidad global de ese centro.

**Centro medio crítico.** Sea ahora $y=y_\kappa$, $\kappa>0$ fijo, $b=\lceil n/2\rceil$. Entonces $S_b=(\kappa+o(1))Q$. Para medir la diferencia con el techo de ganancia de la ronda 3, defina
$$
 \Delta_n(\kappa)=1+\log2-
   \frac{S_b-\min_{1\le J\le y}h(b,y,J)}{Q}.
$$
Se tiene $y<\sqrt n$ eventualmente. Para $\kappa\ge8192$ fijo se cumple
$$
 \frac{e^{-2\kappa}}{8e^2}
 \le\liminf_n\Delta_n(\kappa)
 \le\limsup_n\Delta_n(\kappa)
 \le 8\cdot 2^{-\kappa/4096}.                                    \tag{26}
$$
La cota superior sigue de (19) con $J=y$ y $J_0=\lfloor 2^{\kappa/4096-1}\rfloor$. La cantidad $J_0$ puede ser enorme, pero se fija antes de hacer tender $n$ a infinito.

**Déficit forzado.** Para la cota inferior ponga $M=2\lceil e^{2\kappa+2}\rceil$, $D=\lfloor n/(4M)\rfloor$ y $V=[b-D,b+D]\cap\mathbb Z$. Si $J<M$, la ganancia que falta hasta $1+\log2$ es al menos $1/M+o(1)$ en unidades de $Q$. En efecto, en (21) se han omitido todos los primos $\le n/M$, para los que $c_p-B_p\ge1$ salvo posibles divisores de $n$, en número $O(\log n)$.

Suponga $J\ge M$. Llame especial a un primo con $k_p$ par en $[2,M-2]$ y $1\le r_p\le2D-2$. Son todos libres y mayores que $D$. Una clase máxima toca $V$ en su punto de índice $k_p/2$, pues su distancia a $n/2$ es a lo sumo $r_p/2$. Si se elige una clase corta se pierde ya un punto. Cada clase cualquiera de un primo libre tiene al menos $\lfloor(2D+1)/p\rfloor\ge2\lfloor D/p\rfloor$ puntos en $V$. Así, para toda elección,
$$
 c_p-\#\{\text{sus puntos fuera de }V\}
       \ge 2\lfloor D/p\rfloor+1_{\{p\text{ especial}\}} .
$$
Los huecos del prefijo en $V$ son como máximo
$2\Psi(D,y)+\sum_{p\in P_J}2\lfloor D/p\rfloor+1$.
Restando, el déficit de ganancia respecto de $G_b(P_J)$ es al menos el número de primos especiales menos $2\Psi(D,y)+1$. Se cancelan las obligaciones de **todas** las filas largas, aunque $J$ tienda a infinito.

Para cada índice par $k$ indicado los especiales están en $[(n-2D+2)/k,n/k)$, intervalo contenido en la banda correcta. Por el TNP, su número dividido por $Q$ tiende en total a
$$
 \frac1{2M}\sum_{j=1}^{M/2-1}\frac1{2j}
 \ge \frac{\log(M/2)}{4M}\ge\frac{\kappa+1}{2M}.
$$
Por el recuento escalar $2\Psi(D,y)/Q\to\kappa/(2M)$. La cota superior para $G_b(P_J)/Q$ es $1+\log2+o(1)$ incluso si $J$ no crece, por extensión a todos los primos. Resulta al menos $1/(2M)$ de déficit en el límite inferior, que da (26). La prueba inferior solo requiere la ley escalar en la escala crítica. La superior usa la uniformidad de orden fijo.

El hueco entre las tasas exponenciales de (26) sigue abierto. Estas estimaciones distinguen una familia con clases inferiores prescritas y un problema de optimización parcial. No se pueden aplicar a todo prefijo ni extrapolar a un resultado de cobertura completa en la escala crítica.


## 9. Perfiles de huecos que varían por zonas

Hay otra vía para los cortes de potencia fija. Permite distinguir el soporte de las densidades, incluso si hay intervalos completos sin huecos. No hace falta la entrada de lisos en escala crítica del §6.

Fije $J_0\ge2$ entero. Parta ahora de **cualquier** lista de puntos pendientes $H\subseteq I$. Sea $g:[0,1]\to[0,1]$ constante a trozos con un número finito de piezas y soporte positivo $S$ dado por la unión de los intervalos abiertos en que es positiva. Extienda $g$ por cero fuera de ellos. Elija un primo $R$ entre $(4J_0+8)n$ y $2(4J_0+8)n$ y trabaje en $\mathbb Z/R\mathbb Z$, con probabilidad uniforme. Suponga que, en cada intervalo fijo $V$ interior a una sola pieza positiva,
$$
 \|1_{x/n\in V}(1_H(x)-g(x/n))\|_{U^{J_0}}=o(1).
$$
Para $1/J_0<t\le1$ ponga
$$
 d(t)=\operatorname*{ess\,max}_{0<z<t}
                   \sum_{i=0}^{J_0-1}1_S(z+it).
$$
La función $d$ es constante a trozos. Basta ordenar las rectas $z=0$, $z=t$ y $z=u-it$ para cada extremo $u$ y cada índice. El orden solo cambia en un conjunto finito de abscisas.

**Resultado IV.** Para cualesquiera primos $P'\subseteq(n/J_0,n]$ se pueden cubrir al menos $\sum_{p\in P'}d(p/n)-o(Q)$ puntos de $H$ en tiempo polinómico. Si además $|H\setminus nS|=o(Q)$, esta suma da el óptimo salvo $o(Q)$. Para toda la banda vale $(Q+o(Q))\int_{1/J_0}^1d(t)\,dt$ si la integral es positiva y $o(Q)$ si es cero, por el TNP.

La cota superior es geométrica. Dentro de $S$, las pertenencias a una fila se conservan al variar un poco el primer punto, incluso si este era $p$ y se varía hacia la izquierda. Los posibles puntos fuera del soporte se cuentan una sola vez. Para la cota inferior basta que, salvo $o(Q)$ primos, haya más de $J_0\pi(n)$ filas que alcancen $d(p/n)$ puntos. Cuando $d=0$ no se pide nada. Elija por primo la fila que más puntos nuevos cubra. Las filas de un primo son disjuntas y los primos anteriores han ocupado a lo sumo $J_0\pi(n)$ puntos. El algoritmo no necesita conocer $S$.

Para justificar la abundancia, cubrimos el eje $t$ salvo longitud arbitrariamente pequeña por un número fijo de tramos $U$ en cada uno de los cuales hay un intervalo $V$ de primeros puntos y un conjunto de índices $A$ de cardinal $d(t)$ constante. Para $t\in U,z\in V$, las formas $z+it$, $i\in A$, están en subintervalos fijos interiores a las piezas positivas y $0<z<t$. Se obtiene por compacidad en el interior de las piezas de $d$ y apertura de las restricciones.

En tales rectángulos, para todos salvo $o(Q)$ de los primos con $p/n\in U$ se tienen $\gg n$ filas con los aciertos prescritos. Justificamos la condición de paso primo usando los §§2 y 5 de [B-145](../concatenar/informe.md), sin multiplicador variable. Sustituimos $1_H$ por la constante de cada pieza, por telescopado en
$$
             \frac1n\sum_{a/n\in V}\prod_{i\in A}1_H(a+ip).
$$
Se pueden insertar las restricciones fijas sobre cada forma exigida. Se incorpora la restricción de $a$ en la forma de índice cero y se usan unos en índices ausentes. Cada error, salvo un factor $R/n=O_{J_0}(1)$, es
$E(q)=\mathbb E_x\prod_{i=0}^{J_0-1}B_i(x+iq)$
en el grupo, con funciones acotadas por uno y una de norma $U^{J_0}$ tendente a cero. No hay vueltas en el rectángulo. Se tiene $n^{-1}\sum_{q\le n}|E(q)|=o(1)$ por el argumento de núcleos del §7 con una máscara arbitraria en $q$. Las formas son las $J_0$ indicadas y $q$. La normalización cuesta $R/n$.

Usamos como entrada externa el teorema 1.4 de [Tao y Teräväinen, arXiv:2107.02158v4](https://arxiv.org/abs/2107.02158v4) en la forma (10) de B-145. Si $W$ es el producto de los primos menores que $w$ y $\Lambda_w=(W/\varphi(W))1_{\gcd(q,W)=1}$, entonces
$\lim_{w\to\infty}\limsup_n\|\Lambda-\Lambda_w\|_{U^{J_0}[n]}=0$
para la función de von Mangoldt y la normalización de intervalo. Por (9) de B-145 en el grupo al cuadrado con dirección $(1,1)$,
$$
 \frac1n\sum_{q\le n}\Lambda(q)|E(q)|^2
 \le \frac{W}{\varphi(W)}\frac1n\sum_{q\le n}|E(q)|
    +O_{J_0}(\|\Lambda-\Lambda_w\|_{U^{J_0}[n]}).
$$
En esa desigualdad se aplica Cauchy–Schwarz una vez por cada índice $i$, desplazando ambas coordenadas por $-iq$ para quitar el correspondiente factor. Solo queda el cubo del peso. Se toma primero $n\to\infty$, luego $w\to\infty$. Los primos de la banda tienen $\Lambda(p)\ge L/2$ eventualmente. Esto da el resultado, pues la expresión tras sustituir es $|V|$ por el producto de densidades positivas salvo $o(1)$. La parte no cubierta por los tramos cuesta una cantidad arbitrariamente pequeña en escala $Q$ por el TNP.

**Un perfil por sí solo no basta.** Tome $H_0=[1,\lfloor n/2\rfloor]$, $P'=(3n/4,n]\cap\mathbb P$ y $m'=|P'|$. Se cubren exactamente $m'$ puntos de $H_0$. Añada los últimos $\lceil 3Q\rceil$ puntos del intervalo, conservando el mismo perfil incluso en todas las normas de Gowers fijas. En efecto el cambio está acotado y en una fracción $o(1)$ de los puntos. Ahora se pueden cubrir $2m'-o(Q)$ puntos. Para $p\le n-\lceil 3Q\rceil$ las parejas $x-p,x$ con $x$ en el añadido están en la lista y se eligen disjuntas por el criterio anterior. Los primos restantes son $o(Q)$ por (14) con $z=\lfloor n^{1/10}\rfloor$. La hipótesis de coste pequeño fuera del soporte es sustancial a escala $Q$.

### 9.1. Aplicación a cualquier corte por encima de una potencia fija

Para $y\ge n^a$ con $0<a<1$ fijo, aplique el resultado IV a $H=\mathcal S_b(n^a)$, con $S=(0,1)$ salvo el punto límite de $b/n$ en una subsucesión convergente. La densidad constante es $\rho(1/a)>0$. Para explicitar la entrada, usamos el teorema 1.1 de [Frantzikinakis y Host, arXiv:1403.0945v2](https://arxiv.org/abs/1403.0945v2) en la forma de [B-145, §2](../concatenar/informe.md) para funciones multiplicativas acotadas por uno que pueden variar con $n$. El indicador de $n^a$-lisos es completamente multiplicativo. En toda progresión de paso fijo de $[1,Cn]$ su suma es la longitud en puntos por $\rho(1/a)$ salvo $o(n)$ uniforme. En efecto se usa el teorema clásico de Dickman para la media del intervalo completo y se expande la evitación de factores $>n^a$ hasta $Cn$. Cada divisor de la expansión es coprimo con el paso para $n$ grande, con error de recuento a lo sumo uno. Hay $o(n)$ divisores, pues aparte del uno cada uno evita los primos hasta cualquier cota fija y la densidad superior de tales enteros tiende a cero al elevar la cota por el producto de Euler. El mismo coeficiente principal sirve para todas las progresiones.

Por B-145, (3), la función menos su media límite tiene norma de orden fijo $s\ge2$ tendente a cero. En detalle, la descomposición citada da un término de norma $\le\epsilon$ y otro acotado cuya variación a paso $d$ fijo es $O_\epsilon(1/R)$ lejos de la vuelta. Promediando traslaciones por los primeros $\lfloor\eta R\rfloor$ múltiplos de $d$, la función centrada tiene promedio $o(1)$ uniforme por el recuento anterior y la parte de norma pequeña conserva esa cota. El cambio en la otra parte es $O_\epsilon(\eta)$ salvo en $O_\epsilon(\eta R)$ puntos. Se toma $\eta\downarrow0$ y luego $\epsilon\downarrow0$. Los indicadores de intervalos se insertan aproximándolos en norma cuadrática media por sus medias de Fejér de orden fijo, con error $O(1/\sqrt H)$ para orden $H$ por la suma geométrica y Parseval, uniforme en el intervalo. Una fase lineal no cambia $U^s$ y para el error acotado basta estimar un vértice en media absoluta. Las reflexiones y traslaciones de las dos mitades alrededor de $b$ no alteran las normas.

Así se eligen en esta lista clases máximas disjuntas salvo $o(Q)$ excepciones para cada $J_0$ fijo. Si la elección por mayor ganancia encuentra una fila máxima la conserva. Las demás pueden volver al centro al finalizar. Se recuperan (19), (20) y (25) cuando $y\ge n^a$ sin la uniformidad de lisos en escala crítica. Para que el algoritmo no necesite saber $a$ puede trabajar directamente en $\mathcal S_b(y)$, pues la prueba de abundancia sobre la sublista menor sigue sirviendo. Esta variante usa los dos teoremas publicados recién citados a través de B-145 y el teorema clásico de Dickman.


## 10. Caracterización del óptimo crítico para cada corte fijo del centro

Volvemos al §6 con $\kappa>0$ fijo, $y=y_\kappa$, $J\ge2$ **fijo** y $b/n\to\beta\in[0,1]$. $J$ puede ser real. El prefijo usa el centro y la cola $T=P_J$ es enteramente libre. En particular permitimos mover cualquier subconjunto de las clases que pasan por el centro. Este resultado utiliza además de la entrada de lisos del §6 el peso primo y la transferencia aritmética que se detallan en §12. No se presupone que una solución óptima haya sido construida mediante un reparto continuo.

Para $n$ suficientemente grande el prefijo es no vacío. La lista $H$ de puntos pendientes es la unión disjunta de $\mathcal S_b(y)$ y los conjuntos
$$
 O_p=\{b\pm d p\in I:d\ge1\},\quad p\in T,\qquad |O_p|=B_p .
$$
En lo que sigue un signo de $O_p$ se interpreta por separado. Fije $K_0=\lceil J\rceil$. Una fila es un subconjunto de $H$ de tamaño al menos dos dentro de una clase de un primo de $T$. Cada una tiene tamaño a lo sumo $K_0$.

### 10.1. Programa lineal finito

En la clase del centro solo se usa la fila $O_p$ completa si $B_p\ge2$. Su variable es $1-a_p$ para $0\le a_p\le1$. Si $B_p\le1$ imponga $a_p=1$. En cada otra clase se admite **todo** subconjunto de tamaño al menos dos. Sea $e$ una de estas últimas filas, $p(e)$ su primo y $w_e\ge0$ su variable. Se maximiza
$$
 F_n=\sum_{p\in T}(1-a_p)(B_p-1)_+
                    +\sum_e(|e|-1)w_e                              \tag{27}
$$
con restricciones
$$
 \sum_{e:p(e)=p}w_e\le a_p,\qquad
 \sum_{e:x\in e}w_e\le
 \begin{cases}
  1&x\in\mathcal S_b(y),\\
  a_q&x\in O_q.
 \end{cases}                                                        \tag{28}
$$
Denotamos por $F_n$ el valor máximo y por $F_n^{\rm ent}$ su versión entera. Escriba $F_n^{\rm lim}$ para el máximo con la cota adicional, solo en las filas distintas de la del centro,
$$
                     w_e\le 2^{\lfloor\sqrt{\lfloor\log_2 n\rfloor}\rfloor}/n .
                                                                         \tag{29}
$$
Hay $O(2^{K_0} n^2)$ variables y $O(n)$ restricciones aparte de las individuales. Son programas racionales sobre datos discretos, sin evaluar $\rho$ si se suministra $\lfloor y\rfloor$.

Por (4), con $m=|T|$,
$$
              h(b,y,J)=\big(|H|-m-F_n^{\rm ent}\big)_+.             \tag{30}
$$
En efecto, si se usó un subconjunto de $O_p$ en una solución de bloques, dé a ese bloque todos los puntos de $O_p$, quitándolos de los demás y suprimiendo los bloques reducidos a uno o cero. Se pierde a lo sumo una unidad de ganancia por punto trasladado y en el centro se gana una. Los $O_p$ son disjuntos, así que esto se puede hacer a la vez. A la inversa una solución entera son bloques admisibles. Los primos todavía sin bloque sirven para los puntos sueltos. Esta cuenta explica por qué las variables del centro con peso grande se tratan aparte.

La forma de la relajación se puede reconocer sin variables de bloques. Su dual pone un precio $v_x\ge0$ por punto y otro $t_p\ge0$ por etiqueta, con
$$
             t_p+\sum_{x\in e}v_x\ge |e|-1
$$
para cada opción incluyendo la del centro. Aquí se escribe $1-a_p$ como variable de esa opción y se usan capacidades uno en todos los vértices. Se puede imponer $v_x\le1$ sin aumentar el coste. En las filas distintas de la del centro basta la restricción del subconjunto que queda al quitar un punto de precio mayor que uno, o la no negatividad si queda uno solo. En el único bloque de centro que podría contener el punto se puede compensar la reducción aumentando su $t_p$ en la misma cantidad. Tomando $u_x=1-v_x$ y minimizando en $t_p$, la dualidad lineal da
$$
 |H|-m-F_n=\max_{0\le u\le1}
  \left(\sum_{x\in H}u_x-\sum_{p\in T}\max\left(1,
                      \max_a\sum_{x\in H,\ x\equiv a\bmod p}u_x\right)\right).
$$
Al tomar parte positiva se puede retirar el uno de cada máximo. En efecto, sin los unos la expresión es homogénea, vale cero en el origen y cualquier máximo positivo se alcanza con algún $u_x=1$. Entonces cada primo tiene una clase de peso al menos uno. Si $H$ es vacío la igualdad de las partes positivas es inmediata. Se reconoce así el mínimo de huecos fraccionarios usual, poniendo una distribución por primo y cobrando en cada punto su masa de cobertura truncada en uno. Para verlo directamente, el déficit de cada punto de carga $z$ es $\max_{0\le u\le1}u(1-z)$. Intercambiar el mínimo sobre distribuciones y el máximo sobre los $u$ por el minimax bilineal finito da la expresión sin los unos. Por tanto (31)–(32) también comparan ese programa ordinario, de tamaño polinómico incluso sin acotar las longitudes, con la cobertura entera en el régimen indicado.

### 10.2. Enunciado

**Resultado V.** Bajo las entradas de §12 existe un número $\Gamma(\kappa,\beta,J)$ para el que
$$
      F_n/Q,\quad F_n^{\rm lim}/Q,\quad F_n^{\rm ent}/Q
                    \ \longrightarrow\ \Gamma(\kappa,\beta,J).    \tag{31}
$$
El algoritmo determinista del §11 produce clases con $h(b,y,J)+o(Q)$ huecos en tiempo y espacio polinómicos en $n$ para $J$ fijo. Es más, si se escribe
$$
 B(t)=\lfloor\beta/t\rfloor+\lfloor(1-\beta)/t\rfloor,\quad
 D(\kappa)=\kappa+\int_{1/J}^1 B(t)\,dt-(1-1/J)-\Gamma(\kappa,\beta,J),
$$
se cumple
$$
                  h(b,y,J)/Q\longrightarrow (D(\kappa))_+.        \tag{32}
$$
Si $D(\kappa)<0$ el algoritmo da **cobertura completa** para todo $n$ suficientemente grande. Si $D(\kappa)>0$ ninguna elección de esas clases libres cubre todo. Para $0<\beta<1$ la función $D$ tiene un único cero positivo. Este umbral es computable para $\beta,J$ racionales por cotas racionales convergentes (§13). En el cero solo se deducen $o(Q)$ huecos. No se afirma una cota efectiva para el primer $n$ al que se aplican los límites.

La parte aritmética de (32) es inmediata de (31), (30) y el TNP, pues $m/Q\to1-1/J$, $S_b/Q\to\kappa$ y las discontinuidades de los dos pisos son finitas. Para los extremos móviles de las listas de lisos basta encajarlos entre extremos fijos y usar la ley escalar.

El antecedente de [parejas](../../../concentracion/ronda3/parejas.md) daba el umbral $(\sqrt{17}-1)/4$ para $J=2,\beta=1/2$. Los certificados de [transferencia](../../../concentracion/ronda3/transferencia.md) construyen planes para otras bandas. La afirmación (31) requiere además ir en sentido inverso, desde soluciones fraccionarias arbitrarias hacia planes que se pueden volver a realizar como elecciones enteras. Esta dirección incluye las correlaciones de residuos y los puntos situados en múltiplos de primos retirables. Por contraste, el ejemplo de 81 del §14 impide deducir la misma igualdad **exacta finita** en una lista general.


## 11. Redondeo con beneficio y clases del centro

Se demuestra $F_n^{\rm ent}\ge F_n^{\rm lim}-o(Q)$ de forma constructiva. Esta dirección es combinatoria. Vale igualmente si la parte de $H$ externa a los $O_p$ es una lista arbitraria de puntos que no están en las clases del centro de $T$. Puede haber hasta $n$ puntos. Se usa $m=O(Q)$, $K_0$ fijo y $n$ suficientemente grande en función de $J$.

### 11.1. Elección de los primos que se retiran

Una fila $e$ tiene por etiquetas implicadas a $p(e)$ en su papel de primo activo y a cada $q$ con un punto de $e$ en $O_q$. No se repiten etiquetas dentro de una fila. La de $p(e)$ no se repite por definición. Si hubiera dos puntos de $O_q$ en una misma fila para $p\ne q$, la diferencia sería múltiplo de $pq>n$. Cada etiqueta interviene en a lo sumo $K_0+1$ papeles de vértice, contando el activo y cada punto de $O_q$ por separado.

Llame $v$ a un vértice de (28), sea primo activo o punto. Cada vértice incide en $O_J(n)$ filas. Si fijamos, además de $v$, una segunda etiqueta distinta y el papel que desempeña en la fila, quedan $O_J(1)$ filas posibles. En efecto dos puntos fijan el único paso posible por el producto de dos primos, y un paso y un punto fijan una clase. Dos activos distintos son incompatibles. Si $v$ es un punto sin etiqueta, esta cuenta vale para cualquier etiqueta adicional. En una clase hay a lo sumo $2^{K_0}$ subconjuntos.

Tome una solución de (27)–(29). Ponga $B=1+\lfloor\log_2 n\rfloor$. Si $a_p<1/B$ retenga $p$ en el centro con certeza y anule las filas que lo implican. Por (28) se pierde como máximo $O_J(m/B)=o(Q)$, pues la masa que involucraba a $p$ era $\le(1+B_p)a_p$. Para cada primo restante elija provisionalmente una variable de Bernoulli independiente $A_p$ de media $a_p$. Las variables fijadas a cero o uno se incluyen como constantes. Use el centro si $A_p=0$. En las otras filas ponga
$$
          \widehat w_e=w_e\prod_{p\text{ implicado en }e}A_p/a_p .
$$
Se omiten las filas ya anuladas. El peso máximo es $n^{-1+o(1)}$ por (29), y la esperanza es $w_e$. Para cada vértice $v$, sea $D_v$ la suma incidente de esos pesos y $\mu_v$ su esperanza condicionada a la selección de su propia etiqueta, si la tiene, o la esperanza ordinaria en los demás puntos. En particular $\mu_v=0$ si su etiqueta no se selecciona y siempre $\mu_v\le1$ por (28). Condicionada así, cada fila comparte selecciones no fijadas con $O_J(1)$ otras filas de $v$ por la cuenta anterior. En consecuencia
$$
              \mathbb E(D_v-\mu_v)^2\le n^{-1+o(1)}.
$$

Sea $P_0$ el beneficio de (27) con $A_p,\widehat w_e$ en vez de $a_p,w_e$. Para $\eta=1/B^2$, escoja las variables una por una sin disminuir la esperanza condicional de
$$
        P_0-K_0\sum_v\left(\eta+(D_v-\mu_v)^2/(4\eta)\right).
$$
Su esperanza inicial es al menos el beneficio de partida menos $o(Q)$, pues hay $O(n)$ vértices. Las esperanzas se calculan expandiendo los cuadrados y multiplicando las probabilidades de los índices distintos que aún estén libres. Solo hay un número polinómico de productos explícitos de racionales. Se elige entre resultados de probabilidad positiva. Como $(D_v-1)_+\le \eta+(D_v-\mu_v)^2/(4\eta)$, al recortar pesos hasta que cada grado sea a lo sumo uno queda al menos el valor elegido. En efecto basta retirar como máximo la suma inicial de excesos, y cada unidad cuesta a lo sumo $K_0$. Se fijan las clases del centro elegidas y se quitan de las listas sus puntos, ya ausentes en las filas de peso positivo.

### 11.2. Redondeo determinista con carga casi uno

Queda elegir entre las filas con peso positivo, por primos activos. Conservar su beneficio total salvo $o(Q)$ es suficiente. Damos una variante del §4 para un solo grupo. Se permiten hasta $O_J(n)$ opciones por etiqueta y hasta $O_J(1)$ opciones de una etiqueta por punto o de cualquier etiqueta por pareja de puntos distintos. Ya se verificaron estas condiciones.

Use $\epsilon=1/(1+\lfloor\log_2 B\rfloor)$. Multiplique los pesos por $1-\epsilon$ y complete a masa uno cada etiqueta con una opción vacía de beneficio cero. El coste es $O_J(\epsilon Q)=o(Q)$. Los demás beneficios son $c_e=|e|-1$. La opción vacía puede tener peso grande, nunca choca y su probabilidad de choque es cero. En los cálculos de suma por etiqueta solo le afecta el redondeo hacia abajo.

Sean $M$ las etiquetas activas y $i$ las ya retiradas. Si no queda ninguna se termina. En la fase aleatoria de §4, con $m'=M-i\ge\lceil n^{3/4}\rceil$, se usa la misma elección de etiqueta y opción, probabilidad condicional de choque y reponderación con redondeo a múltiplos de $n^{-6}$. Ahora se vigilan
$$
 |S_p-1|\le\epsilon/8,\qquad
 Z_x=M D'_x/m'\le u_i,\qquad
 u_i=\frac{u_0}{1-(1+\epsilon/4)u_0 i/M},\quad u_0=1-\epsilon/2.
$$
$D'_x$ es el grado actual. Se vigilan las sumas también en la fase final. Se congela como en §4. La trayectoria de comparación es creciente y $u_i\le4/\epsilon$ hasta $i=M$. Inicialmente $Z_x\le1-\epsilon$. La probabilidad condicional de choque de una opción no vacía es $O_J(1/(\epsilon M))$ por la unión sobre sus puntos. La suma de esas probabilidades a lo largo de una trayectoria anterior al fallo es $O_J(1/\epsilon)=o(L)$. Por tanto sus pesos siguen siendo $n^{-1+o(1)}$.

Para los grados congelados la cota de deriva de §4 se mejora a
$$
 \frac{u_i^2}{(1-\epsilon/8)M}\le u_{i+1}-u_i .
$$
En efecto la probabilidad de tocar $x$ es a lo sumo $Z_x/((1-\epsilon/8)M)$ y congelar cuesta como mucho $Z_x$ en ese caso. Sin congelación el cambio de denominador se compensa exactamente en esperanza antes del redondeo. La desigualdad numérica se sigue de $1/(1-\epsilon/8)\le1+\epsilon/4$. Para las sumas con ambos signos use $b_i=n^{-4}$ en la fase aleatoria por los $O_J(n)$ redondeos por etiqueta, y en la fase final $\lceil n^{1/8}\rceil/n$. Esta última cota sirve porque por etiqueta desaparecen $O_J(1)$ opciones y ninguna vacía. Los cambios absolutos y las cotas de deriva son $n^{-3/4+o(1)}$ o menores. En la cuenta del §4.2 se multiplica el número de opciones perdidas por una constante de $J$, usando las cotas de incidencias del primer párrafo de este apartado.

Añada la coordenada
$$
  Y=-\frac1n\left(\sum_{\text{elegidas}} c_e+
                                 \sum_{\text{vivas}}c_e w_e\right).
$$
La variación absoluta por paso es $\le n^{-3/4+o(1)}$. Las etiquetas supervivientes pierden a lo sumo $O_J(1)$ opciones cada una, las sumas se mantienen acotadas y las reponderaciones relativas son $O_J(1/(\epsilon M))$ en la fase aleatoria. La etiqueta elegida cuesta $O_J(1)/n$. Para la esperanza, condicionado a no elegir la propia etiqueta cada fila conserva su valor salvo redondeo. Si se elige su etiqueta $p$, el beneficio esperado de la decisión es el beneficio vivo de $p$ dividido por $S_p$. De aquí una cota superior para la deriva de $Y$ de $K_0\epsilon/n+n^{-4}$ en la fase aleatoria. Con menos de $\lceil n^{3/4}\rceil$ etiquetas se elige por turno cualquier opción viva de peso positivo, incluso la vacía, sin reponderar. Como las pérdidas por etiqueta son $n^{-1+o(1)}$ aparte de la retirada de la elegida, basta $\lceil n^{1/8}\rceil/n$ para la deriva de $Y$ en esta fase.

El potencial racional del §4.3 con estos $b_i$ da un exceso sobre la suma de las derivas de a lo sumo $n^{-1/4+o(1)}$ en cada coordenada durante todo prefijo. Los grados se mantienen bajo $u_i$ por telescopado y la holgura inicial $\epsilon/2$. Las sumas se desvían $o(\epsilon)$ porque el coste acumulado de la fase final es $O(n^{-1/8})$. La coordenada $Y$ aumenta a lo sumo $O_J(\epsilon M/n)+o(1/L)=o(1/L)$ pues $M=O(Q)$. Se deduce la pérdida $o(Q)$ requerida. Esta prueba también cubre la ejecución que entra directamente en la fase final, sin dividir por un $M$ nulo. Las opciones vacías se dejan sin bloque y los primos correspondientes se usan para puntos sueltos en (30).

El redondeo dado un programa resuelto cuesta tiempo polinómico en bits por las mismas razones del §4.3. Para resolver (27)–(29) se usa programación lineal racional en tiempo polinómico. Los recortes son restas de fracciones de denominador común de longitud polinómica tras poner la lista inicial sobre ese denominador. La salida es verificable por recuento directo. Si una ejecución pequeña incumple las cotas se puede devolver cualquier selección válida a efectos asintóticos, o utilizar (8) para pedir la respuesta exacta. La estimación del coste polinómico se refiere al algoritmo de aproximación.


## 12. Transferencia desde el límite de soluciones fraccionarias

En este apartado se prueba la dirección difícil de (31),
$$
                \limsup_n F_n/Q\le\liminf_n F_n^{\rm lim}/Q .        \tag{33}
$$
La comparación se hará incluso entre dos sucesiones diferentes de tamaños y centros con el mismo límite $\beta$. Junto con §11 y $F_n\ge F_n^{\rm ent},F_n^{\rm lim}$, esto prueba (31).

### 12.1. Todos los tipos de fila y su retículo

Fije una fila que no pase por el centro y tenga al menos dos marcas, es decir, puntos atribuidos. Escriba sus posiciones relativas a $b$, de menor a mayor, como
$$
 u+i p,\quad i\in A\subseteq\{0,\ldots,K_0-1\},\quad 0\in A.
$$
$u$ corresponde al primer punto **atribuido**, no tiene que ser el origen de la clase. Fije los signos $\sigma_i$ y para cada posición si es lisa o una obligación de distancia $d_i q_i$, $1\le d_i\le K_0$, $q_i\in T$. Hay un número finito de tipos para $J$ fijo. En una obligación se exige $u\equiv-ip\pmod {d_i}$. Como $p$ es coprimo con los multiplicadores, se debe poder elegir $c\equiv-i\pmod {d_i}$ simultáneamente. Se descartan los sistemas incompatibles. Ponga $D_0=\operatorname{mcm}_i d_i$ sobre las obligaciones, o uno si no hay. Fije $0\le c<D_0$. La parametrización exacta es
$$
          u=cp+D_0 v,\qquad (p,v)\in\mathbb Z^2 .
$$
En una obligación la forma prima es $\lambda_i=\sigma_i((c+i)p+D_0v)/d_i$. Si no es primitiva se descarta el tipo, pues todo valor tiene un divisor fijo mayor que uno y $q_i>n/J$. En una marca lisa se toma
$$
             d_i=\gcd(c+i,D_0),\qquad
             \lambda_i=\sigma_i((c+i)p+D_0v)/d_i .
$$
La distancia física es $d_i\lambda_i$ y es lisa si y solo si $\lambda_i$ lo es para $n$ grande, pues $d_i$ es acotado y $y\to\infty$. La forma del activo es $\lambda_*=p$. Todas las formas son enteras primitivas y dos a dos independientes. El cociente entre los coeficientes de $p$ y $v$ en las marcas distingue sus índices.

En coordenadas reales $(p/n,v/n)$ usamos esas mismas formas. Se restringe $1/J<t=p/n\le1$ y lo mismo para los primos de obligación. Cada distancia física es positiva y no supera $1-\beta$ en el lado positivo o $\beta$ en el negativo. Para extraer límites se permiten las clausuras. No se impone que $u$ y $p$ sean independientes como enteros elegidos, ni se borra una posible concentración del límite sobre una recta.

### 12.2. Un módulo fijo y tipos de divisibilidad

Para cada primo $\ell\le K_0$ sea $a_\ell$ el menor entero con $\ell^{a_\ell}>K_0$. Use **un solo módulo**
$$
                    M=\prod_{\ell\le K_0,\ \ell\ {\rm primo}}\ell^{a_\ell}.
$$
Todo multiplicador de obligación divide $M$, y también $D_0\mid M$. Entre la activa y una marca, el determinante de las formas primitivas tiene módulo $D_0/d_i$, y entre dos marcas tiene módulo $D_0|i-j|/(d_i d_j)$. Sus factores primos son $\le K_0$. El número de formas aritméticas es $\le K_0+1$, así que $M$ contiene además todos los primos estrictamente menores que ese número.

En cada papel liso guarde solo el dato $g_i=\gcd(|u+ip|,M)$ de la distancia física. Es un divisor de $M$. Complete con ello el tipo de la fila. Exija que exista $s\bmod M$ para el que
$$
     \gcd(s+i,M)=
        \begin{cases}
           d_i&\text{en una obligación},\\
           g_i&\text{en un liso}.
        \end{cases}                                                \tag{34}
$$
La condición es necesaria porque para una fila discreta se puede tomar $s=u p^{-1}\bmod M$, ya que todos los primos son mayores que $K_0$. En una obligación se usa que el primo de origen es también mayor que $K_0$. La prueba es finita y no depende de $n$. El número de tipos queda fijo. En particular no se eligen residuos específicos para clasificar los primos.

El primo activo y cada tipo de obligación $(\sigma,d)$ se miden en el primo de origen. Un liso se mide en la distancia completa, con su signo y su tipo $g$. Hay una lista de vértices para los activos, una por cada pareja $(\sigma,d)$ para las obligaciones y una por cada pareja $(\sigma,g)$ para los lisos. Las medidas de referencia en cada lista son respectivamente
$$
              dt,\qquad dt,\qquad \kappa\,\frac{\varphi(M/g)}M\,dx .
$$
El dominio es $1/J<t\le1$ para activos, con la restricción adicional de que la distancia $d\cdot t$ de la obligación quepa en su lado si se trata de ese papel. Para lisos se toma el intervalo de distancias del lado indicado. Usamos el TNP y la ley de lisos en progresiones de módulo fijo. Esta última sigue de la entrada de §6 aplicando una máscara de residuo por fases lineales en un intervalo interior, usando $U^2$ para el error. El origen se controla por el recuento escalar en $(0,\delta n]$ y haciendo $\delta$ tender a cero. Hay $\varphi(M/g)$ residuos con el dato $g$.

**Programa sobre celdas.** Fije un entero $R\ge4$ y ponga $\eta=1/R$, $h_0=\eta^3$. Parta los dominios en celdas de longitud $\le h_0$ con la malla de paso $h_0$, añadiendo los extremos de todos los dominios. Use la misma partición del primo para sus distintos papeles, incluyendo todos los saltos de $B(t)$. Se ignoran celdas de longitud cero. Por celda del primo use una variable de masa activa entre cero y la longitud, igual a esta última cuando $B(t)\le1$ en el interior. Dividir la variable por la longitud da una función escalonada $\alpha_0(t)$.

Para cada tipo de §12.1 completado con datos que pasan (34), elija una tupla con una celda por vértice. Permita una variable de masa no negativa si existe un par real $(t,z)$ en la región geométrica cerrada con todas las proyecciones en las clausuras de esas celdas. Aquí $z$ corresponde a $v/n$. Las proyecciones son $t$ para el activo, $\lambda_i(t,z)$ para cada obligación y $d_i\lambda_i(t,z)$ para cada liso. Sume las masas en cada celda de la lista de activos o de una lista de obligaciones, con cota la variable de masa activa del primo correspondiente. En cada celda de una lista de lisos la cota es la medida de referencia. Maximice las masas de filas por $|A|-1$ más el término del centro
$$
                  \int_{1/J}^1(1-\alpha_0(t))(B(t)-1)_+\,dt .       \tag{35}
$$
Llame $U_R$ al valor óptimo. Se trata de un programa lineal acotado y factible, pues la suma de las masas de fila es a lo sumo uno y se admite elegir solo centros.

Se tiene $\limsup F_n/Q\le U_R$. En efecto, agrupe las variables de una solución de (27)–(28) por tipos y celdas, dividiendo las masas por $Q$. Tome una subsucesión que alcance el límite superior y en la que converjan las entradas de esas tablas finitas. Si $b/n$ difiere de $\beta$, los efectos de los extremos móviles y las posibles celdas que faltan cuestan $o(Q)$ en masa antes de normalizar. Basta usar las restricciones de los vértices de borde, encajar los intervalos en márgenes fijos y aplicar los recuentos escalares anteriores. Los primos donde $B_p$ no coincide con $B(p/n)$, incluidos los que caen exactamente en un salto, son asimismo $o(Q)$. Los demás extremos de las celdas cuestan a lo sumo un número acotado de puntos. Cada tupla con masa positiva en el límite tiene el testigo real de factibilidad por compacidad en dos variables, tomando una fila de la tupla en cada tamaño de la subsucesión y pasando a un límite. Las restricciones del programa se obtienen sumando (28) y las de $\alpha_0$ del convenio cuando $B_p\le1$. El objetivo límite es el de la tabla obtenida.

### 12.3. Reparto simultáneo de los residuos

Fije para cada tipo **un** testigo $s$ de (34). Para aplicar transferencia aritmética se necesitarán pares de residuos de $(p,v)$ módulo $M$. No basta imponer que cada distancia física sea de su tipo. Fijar ese par determina una distancia lisa $d_i\lambda_i$ **módulo $d_i M$**, lo que podría sobrecargar un levantamiento concreto. El siguiente reparto impide esa concentración.

Elija de modo independiente una unidad $P$ uniforme módulo $M D_0$ y un levantamiento $S$ uniforme de $s$ al mismo módulo. Use la pareja
$$
                   p\equiv P,\qquad v\equiv (S-c)P/D_0\pmod M .    \tag{36}
$$
El cociente es entero y está bien definido módulo $M$ porque $S\equiv c\bmod D_0$ por las obligaciones de (34). Esta distribución es una lista finita de probabilidades racionales. Se reparte la masa de cada tipo de esa forma, independientemente de las dos coordenadas reales.

* La activa es uniforme entre las unidades módulo $M$. Para una obligación, cada exponente de $\ell$ en $d_i$ es estrictamente menor que $a_\ell$. Así (34) fija exactamente el exponente de $\ell$ en $S+i$ para cada $\ell\mid M$. El residuo de $\lambda_i=\sigma_i((S+i)/d_i)P\bmod M$ es uniforme entre las unidades por la elección de $P$.
* Para una marca lisa, el residuo físico de $d_i\lambda_i$ módulo $d_i M$ es $\sigma_i(S+i)P$. Es uniforme entre **todos** los residuos que dan el dato $g_i$ módulo $M$. En efecto, trabaje primero en un factor primo $\ell$. Si el exponente de $\ell$ en $g_i$ es menor que $a_\ell$, el de $S+i$ es el mismo y la multiplicación por la unidad uniforme da uniformidad a ese exponente en el módulo más fino. Si el exponente es $a_\ell$, $S+i$ ya se reparte de modo uniforme entre los múltiplos de $\ell^{a_\ell}$ módulo $\ell^{a_\ell+\operatorname{ord}_\ell(d_i)}$, porque $d_i\mid D_0$. Multiplicar por una unidad conserva esa distribución. Los factores se combinan por el teorema chino del resto.

No se necesita independencia entre los papeles de una fila. Las marginales uniformes simultáneas hacen que la carga en cada residuo de primo sea la misma proporción de su capacidad que en el agregado y lo mismo ocurra para un liso de tipo $g_i$, incluso en el módulo fino. Si diferentes papeles de la misma lista lisa usan módulos finos distintos, se levantan sus densidades por repetición al mínimo común múltiplo para sumarlas. Los primos de la etiqueta y de todas sus obligaciones tienen la misma función de retiro $\alpha$ en cada residuo.

### 12.4. Una pérdida explícita al pasar de celdas a densidades

Tome una solución óptima del programa sobre celdas y coloque la masa de cada fila en un par real testigo de su admisibilidad. Ponga $C_0=1+2K_0+2\kappa$. Es una cota para la suma de las densidades de referencia de todas las listas, ya que las densidades de lisos de un lado suman $\kappa$.

Quite los átomos en que alguna proyección esté a distancia $\le2\eta$ de un extremo del dominio de su lista. Las celdas correspondientes están dentro de una distancia $2\eta+h_0$ de tales extremos. Por las capacidades se pierde masa a lo sumo $2(2\eta+h_0)C_0\le5\eta C_0$, y beneficio a lo sumo $5K_0\eta C_0$. Este corte incluye la distancia cero y deja márgenes incluso en las bandas de los primos.

En cada átomo restante sustituya su par $(t,z)$ por $(\lambda t,\lambda z)$ con $\lambda$ uniforme en $[1-\eta,1+\eta]$, conservando la misma etiqueta de tipo. Las proyecciones son lineales homogéneas, por lo que todas cambian por el **mismo factor**. Se mantiene margen $\ge\eta$ en las desigualdades estrictas, pues las proyecciones están en $[0,1]$. Multiplique además las masas de filas por $1-\eta$, lo que cuesta a lo sumo $K_0\eta$. En una densidad $f$ sobre la recta la dilatación sin esa pérdida actúa como
$$
          \mathcal T f(x)=\mathbb E_\lambda\big[\lambda^{-1}f(x/\lambda)\big].
$$
Es positiva y $(1-\eta)\mathcal T1\le1$.

Compare ahora una masa proyectada en $x$ con la misma masa repartida uniformemente en la celda original antes de dilatar. Para $y$ de esa celda, $|x-y|\le h_0$ y $x,y\ge\eta$. Las leyes de $\lambda x$ y $\lambda y$ tienen densidades uniformes de centros $x,y$ y radios $\eta x,\eta y$. Su distancia en norma uno está acotada por
$$
  \frac{|x-y|}{\eta x}+\frac{2|x-y|}{\min(x,y)}
                     \le4\eta .
$$
En efecto primero se traslada el intervalo sin cambiar el radio y luego se cambia el radio con el centro fijo. Esto también acota la distancia respecto de la media en $y$. La suma de todas las masas incidentes, contando también los activos, es $\le K_0+1$. Por tanto las proyecciones del plan dilatado difieren de las obtenidas a partir del reparto uniforme en celdas en norma uno total a lo sumo $4\eta(K_0+1)$.

El reparto uniforme de cada lista de primos antes de dilatar tiene densidad $\le\alpha_0$, extendida por cero, por las restricciones celulares. Para los lisos se tiene la cota constante en cada lista. Use como función de retiro $\alpha=(1-\eta)\mathcal T\alpha_0$ en la banda, elevada a uno donde $B(t)\le1$. Es admisible. Así las proyecciones del reparto uniforme tras la modificación cumplen sus capacidades. En consecuencia la integral de los excesos del plan dilatado, sumando los papeles de cada lista **antes** de tomar el exceso, es $\le4\eta(K_0+1)$.

El término del centro pierde a lo sumo $4K_0\eta$. Para verlo ponga $C(t)=1_{1/J<t\le1}(B(t)-1)_+$. Su variación total es a lo sumo $2K_0$ porque decrece dentro de la banda. Solo hay que acotar el posible aumento de $\int\alpha C$, que no cambia por elevar $\alpha$ donde $C=0$. Ese aumento es a lo sumo
$$
      \int_0^1\alpha_0(y)\mathbb E|C(\lambda y)-C(y)|\,dy
                           \le 4K_0\eta.
$$
En efecto cada salto se cruza solo a distancia $\le\eta$ y se suman los tamaños de los saltos.

**Paso a rectángulos.** Las proyecciones de los segmentos dilatados tienen densidades integrables porque cada coordenada inicial era positiva. Convolucione en el plano por un núcleo continuo no negativo de masa uno y soporte suficientemente pequeño. La proyección por cada forma es la convolución de su proyección anterior con la imagen del núcleo por la forma. Esto la cambia arbitrariamente poco en norma uno por continuidad de las traslaciones en esa norma. No se exige que las densidades se conserven punto a punto. Se aproximan las densidades planas continuas obtenidas en norma uno por sumas finitas no negativas de indicadores de rectángulos con clausura interior. El error en cada proyección es a lo sumo el error en el plano. Se aproxima también $\alpha$ en norma uno por una función escalonada con valores en $[0,1]$, igual a uno donde $B(t)\le1$.

Así, para cualquier $\delta>0$ fijado después de $R$, el beneficio de masas y (35) para la nueva función escalonada es al menos
$U_R-(5K_0 C_0+5K_0)\eta-\delta$
y la integral de los excesos es a lo sumo $4\eta(K_0+1)+\delta$. Se puede lograr fijando suficientemente pequeños los errores previos, porque hay un número fijo de papeles. Al repartir cada rectángulo entre las parejas de residuos de (36), esas mismas estimaciones valen al sumar los excesos en los residuos individuales por §12.3.

### 12.5. Entrada aritmética para realizar el plan

Usamos [transferencia de ronda 3, §§1–4 y 7.1](../../../concentracion/ronda3/transferencia.md). Véase también la [auditoría de C-09, §§3–4](../transferencia/transferencia.md). Especificamos la entrada adicional a §6. Además de los resultados clásicos sobre primos en progresiones de módulo fijo, Mertens y la eliminación de un posible cero excepcional mediante la cota clásica de Siegel, se necesita el teorema 1.1 de [Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2) en la forma usada en §7.1 de aquella nota. En intervalos $(X,X+H]$ con $2\le X^{5/8+1/10}\le H\le X$, $X\asymp H\asymp n$, para orden fijo $s\ge2$ y $2\le w\le\exp((\log X)^{1/10})$, se usa la aproximación de $\Lambda$ por el modelo de Cramér corregido por el posible cero, con error
$O_s(w^{-2^{-s-2}}+\exp(-(\log X)^{c_s}))$
en $U^s$ normalizada del intervalo, $c_s>0$. Para $w=L^T$ con $T$ fijo, la eliminación de la corrección cuesta menos que cualquier potencia negativa fija de $L$ por §7.1 de la nota. En cuanto a los lisos, aquí se usa en §6 la cota puntual más precisa $\|g-1\|_\infty\le L^{-1+o(1)}$ de [lisosUk, §1](../../../concentracion/ronda3/lisosUk.md). La dependencia es condicional a estos resultados. No se da una nueva prueba de las entradas externas.

Para evitar confusión con $m=|T|$ en (30), sea $r$ el número de formas de un tipo, $k$ las primas incluida la activa y $s=r-k$ las lisas. $3\le r\le K_0+1$. Con una pareja fijada de residuos y un $W$ del apartado anterior, la fórmula de transferencia da pesos no negativos $B(p,v)=O_{J,M,\kappa}(L^r)$, nulos salvo en las clases y con los tipos aritméticos prescritos, tales que para cualquier forma marcada $\lambda_i$, residuo inducido $r_i$ y máscara $|\chi|\le1$,
$$
 \frac1{n^2}\sum_{p,v} W(p/n,v/n)B(p,v)\chi(\lambda_i)
  =\frac{M}{D_i n}\sum_{a\equiv r_i\ (M)}
        B_i(a)\chi(a) W_{\lambda_i}(a/n)+o(1),                     \tag{37}
$$
uniformemente en la máscara. $W_{\lambda_i}$ es la densidad de la proyección por la forma **primitiva**. Para una forma prima se usa $D_i=M/\varphi(M)$ y $B_i(a)=1_{a\ {\rm primo}}\log a$. Para una lisa se usa $D_i=1$ y $B_i(a)=L1_{a\ {\rm liso}}/\kappa$. El peso $B$ es el de la identidad (1) de la nota, con la corrección local $Q_\ell$ de su §1 para los primos $\ell\le w$ no divisores del módulo. En esa fórmula $w$ se toma como potencia fija suficientemente grande de $L$.

**Extensión cuando $v$ no figura entre las formas.** El enunciado de la nota pide que ambas coordenadas figuren en el sistema. La activa $p$ ya está presente. Si $v$ es proporcional a una forma, por primitividad es esa forma salvo signo, y su intervalo y residuo se incorporan allí. Si no, añada el factor acotado de la coordenada $v$ que impone el lado del rectángulo y su residuo. Se permite que $v$ sea negativa. La copia modular usa representantes centrados en un módulo primo suficientemente grande respecto de $n$, sin vueltas en los soportes. En las sustituciones del §3 de la nota, ese factor se quita por un paso más de Cauchy–Schwarz, porque tiene núcleo independiente de cualquiera de las formas aritméticas. Se usa orden $r$ en lugar de $r-1$ y $w=L^{(2r+10)2^{r+2}}$ para que el error del peso primo sea $O(L^{-2r-10})$. El nuevo factor no cuesta ningún supremo creciente. Los indicadores de residuo y el producto correctivo en las formas lisas admiten la misma expansión en fases de coste $L^{o(1)}$ por Mertens y las cuentas del §3 de la nota. Todos los argumentos de las formas aritméticas son positivos y comparables a $n$ en los soportes, que pueden subdividirse en un número fijo de intervalos de longitud proporcional a $n$ y a lo sumo su origen. Se pueden usar intervalos que contengan los recorridos completos de las formas no coordenadas.

No se añade ninguna exclusión local para la coordenada $v$. Por ello no cambian $k,s,r$ en la fórmula de $Q_\ell$ ni en la media local del §2 de la nota. Para el promedio final, cada forma marcada es primitiva. Se completa a coordenadas unimodulares y el par fijado de residuos fija exactamente un residuo de cada coordenada nueva. La sección de un rectángulo a valor dado de la forma sigue siendo un intervalo y su longitud reescalada es $W_{\lambda_i}$ para el indicador. Por tanto se conserva la criba del §4 de la nota, incluido su error uniforme en la máscara. Esto justifica (37) para todos los retículos de §12.1. No se ha supuesto que dos de sus formas aritméticas constituyan una base unimodular.

### 12.6. Desde (37) al programa con cota individual

En los tamaños de destino use $a_p=\alpha(p/n)$ con la función escalonada anterior. Imponga $a_p=1$ si $B_p\le1$. Solo hay $o(Q)$ posibles discrepancias por los extremos móviles, por el TNP aplicado primero con márgenes fijos. Por cada realización de un rectángulo dé a su fila peso
$$
                       \frac{L}{n^2} W(p/n,v/n)B(p,v).
$$
Los soportes interiores respetan las desigualdades estrictas para $n$ grande. Una realización en la clase del centro exigiría $p\mid u$, luego $u=jp$ para un entero de módulo acotado. Cada una de esas rectas cuesta $O_J(n)$ puntos enteros. También son $O_J(n)$ por tipo las coincidencias de dos formas primas distintas. Se pueden eliminar con coste $o(Q)$ por el tamaño de los pesos. Quedan filas admisibles. La fila y su activo determinan $u,A$ y todos los tipos físicos por factorización. La suma de los pesos coincidentes es $O(L^{K_0+2}/n)$ con constante dependiente del plan, menor que (29) para $n$ suficientemente grande.

La suma de los pesos dividida por $Q$ tiende a la masa del rectángulo, usando (37) para el activo y el TNP. Más aún, en un papel marcado la suma de las diferencias absolutas entre sus grados y
$$
       \frac{M B_i(a)}{D_i L}\,W_{\lambda_i}(a/n)
                  \quad (a\equiv r_i\bmod M)                      \tag{38}
$$
es $o(Q)$ tomando en (37) la máscara signo de esa diferencia. Para un primo el factor delante de la proyección es $\varphi(M)(1+o(1))$. Para un liso, en la distancia física $x=d_i a/n$, la proyección tiene densidad $W_{\lambda_i}(x/d_i)/d_i$. El residuo se mide módulo $d_i M$ y su medida de referencia en cada residuo es $\kappa/(d_i M)$ por unidad de longitud. El cociente es $M W_{\lambda_i}(x/d_i)/\kappa$, exactamente (38). La lisura de la distancia y la de $a$ coinciden. Las proyecciones por primos de obligación se hacen sobre el primo, no sobre su múltiplo.

Las funciones de grado obtenidas son afines a trozos con un número fijo de piezas para cada plan. Aplicando los recuentos en progresiones del §12.2 al módulo común y sumando primero los papeles de cada vértice, los excesos en (28) suman a lo sumo $(4\eta(K_0+1)+\delta+o(1))Q$. Se recortan hasta cumplir (28) con pérdida de beneficio de a lo sumo $K_0$ veces esa suma. El término del centro converge a (35) para la aproximación escalonada. Tomando el límite inferior en el tamaño de destino y después $\delta\downarrow0$, resulta
$$
 \liminf_n F_n^{\rm lim}/Q\ge
    U_R-\frac{K_0(5C_0+5+4(K_0+1))}{R}.
$$
Se deduce (33) al elevar $R$, pues la cota superior por $U_R$ del §12.2 valía para todo $R$. Además
$$
 0\le U_R-\Gamma(\kappa,\beta,J)
             \le\frac{K_0(14+14K_0+10\kappa)}R .                  \tag{39}
$$
La comparación es entre constantes límite. Primero se fijan malla, módulo y aproximaciones del plan, y después se hace tender a infinito el tamaño de destino. El plan puede contener límites de filas de cualquier tipo permitido, incluso si en la sucesión original esas filas eran muy poco numerosas. Para el algoritmo de (31) el plan solo certifica la existencia de una buena solución de (27)–(29). Se resuelve directamente ese programa sobre las listas de destino.

## 13. Umbral y aproximación por programas racionales

### 13.1. Concavidad y signos estrictos

Para $\kappa_1<\kappa_2$ las listas de lisos son crecientes para $n$ grande, y sus tamaños difieren en $(\kappa_2-\kappa_1+o(1))Q$. El resto de los puntos es el mismo. En un sistema entero de bloques se puede borrar un punto con pérdida a lo sumo uno de ganancia. Por (31),
$$
       0\le \Gamma(\kappa_2,\beta,J)-\Gamma(\kappa_1,\beta,J)
                                      \le \kappa_2-\kappa_1 .
$$
Además $\Gamma$ es cóncava en $\kappa$. En efecto a $R$ fijo, la combinación convexa de soluciones del programa de §12.2 es factible en el parámetro combinado, pues las capacidades de lisos varían linealmente y el resto de datos es común. Así $U_R$ es cóncava y por (39) su límite también.

La función $D$ es por tanto convexa, continua, no decreciente y de constante de Lipschitz uno. Conservar todas las clases de centro que tienen bloque da
$$
     D(\kappa)\le\kappa-\ell_0,\qquad
                   \ell_0=1-\max(\beta,1-\beta,1/J).
$$
El término restado mide la densidad de primos sin obligación propia en escala $Q$. Por otro lado, la ganancia está acotada por $(K_0-1)m$ antes de normalizar y $D(\kappa)\ge\kappa-K_0$. Si $0<\beta<1$, $D$ empieza con valores negativos. Tras llegar a cero cualquier secante hacia la derecha tiene pendiente al menos la de una secante anterior que parte de un valor negativo y acaba en ese cero. Esto prueba la unicidad. El margen estricto a cada lado y (30) justifican la parte de cobertura de V. Para $\beta=0$ o $1$ se mantiene (31), sin esta conclusión automática sobre el signo inicial.

### 13.2. Cálculo con error prescrito

Para $\beta,J,\kappa$ racionales el programa de §12.2 y (39) dan ambas cotas racionales de $\Gamma$. Los datos de divisibilidad se obtienen por enumeración finita para $J$ fijo. Cada prueba de admisibilidad geométrica es de factibilidad lineal racional en dos variables. El número de tuplas de celdas que basta recorrer es $O_J((R^3+1)^{K_0+1})$, pues hay a lo sumo $K_0+1$ papeles por fila. Los extremos de las celdas y las capacidades tienen longitud polinómica en los tamaños binarios de los parámetros y $\log R$ para $J$ fijo. La integral del término del centro se obtiene sumando longitudes por valores constantes. La resolución lineal racional es polinómica en el tamaño del programa. Los factores en $J$ pueden ser muy grandes.

Sea $\kappa_*$ el cero para un centro interior. Se tiene $\ell_0\le\kappa_*\le K_0$ y
$$
         |D(\kappa)|\ge\frac{\ell_0}{K_0}|\kappa-\kappa_*|
                                 \qquad(0<\kappa\le K_0).
$$
Basta comparar con la cuerda desde el límite derecho en cero, que es $\le-\ell_0$, hasta el cero de $D$, y usar la monotonía de las pendientes después. Evalúe $D$ reemplazando $\Gamma$ por $U_R$ en los argumentos $jK_0/R$, $1\le j\le R$. El error es a lo sumo $E_R=K_0(14+24K_0)/R$. El argumento de menor valor absoluto estimado tiene $|D|\le K_0/R+2E_R$, por comparación con el punto de malla más próximo y la cota de Lipschitz. Su distancia al umbral es por tanto a lo sumo $(K_0/\ell_0)(K_0/R+2E_R)$. Para $\beta,J$ racionales fijos con centro interior se obtiene precisión $\xi>0$ en tiempo polinómico en $1/\xi$. Este cálculo de constantes no requiere saber cuándo empieza a funcionar la transferencia. Es distinto del algoritmo de aproximación en tiempo polinómico en el tamaño $n$ del intervalo.

### 13.3. Se puede optimizar también el centro

Mantenga $J\ge2$ fijo y ahora permita elegir $b$ entre cero y $n$ en cada tamaño. Escriba $H_{K_0}^{(1)}=\sum_{d=1}^{K_0}1/d$ y $\sigma=1/(64K_0)$. Se obtendrá un único umbral para esta familia entera mediante
$$
          \kappa_{\rm opt}(J)=
             \max_{\sigma\le\beta\le1-\sigma}\kappa_*(\beta,J).    \tag{40}
$$

**Los extremos.** Si $v=\min(\beta,1-\beta)\le\sigma$, se necesitan para una cobertura en una sucesión con ese límite
$$
                \kappa/2\le 1-\log 2+v H_{K_0}^{(1)}.              \tag{41}
$$
Se cuentan solo las distancias **impares** al centro. Su número en la parte lisa es $(\kappa/2+o(1))Q$ por el recuento en progresiones del §12.2. En un extremo del intervalo, un primo libre con $k=\lfloor1/t\rfloor$ y $t=p/n$ deja $\lceil k/2\rceil$ obligaciones impares, fuera de las fronteras de las bandas. Al desplazar el centro en una fracción $v$, para cada multiplicador $d$ se pierden como máximo $(v/d+o(1))Q$ posiciones por el TNP, y el lado corto solo podría añadir otras. Cada elección de clase cubre a lo sumo $\lceil(k+1)/2\rceil$ posiciones impares porque el paso es impar. La diferencia de los dos techos vale uno para $k$ par y cero para $k$ impar. La longitud total de las bandas de $k$ par se acota superiormente por
$$
                 \sum_{j\ge1}\left(\frac1{2j}-\frac1{2j+1}\right)
                     =1-\log2 .
$$
Esto prueba (41) y un exceso positivo en su lado izquierdo obliga a tantos huecos en unidades de $Q$ salvo $o(1)$. El lado derecho es $<1/3$, ya que $vH_{K_0}^{(1)}\le1/64$ y $\log2>2/3+2/81$ por la serie de $\log((1+x)/(1-x))$ en $x=1/3$.

**Un margen interior.** En $\beta=1/2$ el valor $\kappa=2/3$ da $D\le-1/30$ para todo $J\ge2$. Para verlo directamente en el programa de §12.2, conserve los primos de $t<1/2$ en el centro y use parejas lisas para $1/2<t<3/4$ con masa $(4/5)\,dt$. A cada lado ponga una marca, con distancias
$$
                   2t-1,\qquad 1-t
$$
en ambas orientaciones con igual peso. Son distancias admisibles de suma $t$ y el tipo tiene índices $0,1$. Antes de multiplicar por $4/5$, la primera fórmula proyecta con densidad $1/2$ en $(0,1/2)$ y la segunda con densidad uno en $(1/4,1/2)$. Por lado queda densidad a lo sumo $3/5$, menor que $\kappa$. Distribuya el tipo de máximo común divisor según $s$ uniforme módulo $M$ en (34), dando a cada liso su marginal correcta $\varphi(M/g)/M$. No hay obligaciones en esas parejas. Agrupando el plan por celdas se consigue para todo $R$ la ganancia de los centros retenidos y $1/5$ adicional. En el límite por (39) queda $D\le2/3-1/2-1/5=-1/30$. Solo se usa este plan para separar los extremos, pues el umbral anterior de [parejas](../../../concentracion/ronda3/parejas.md) ya es mayor.

**Continuidad cuantificada.** Para $\beta,\beta'$ compare dos elecciones de centro en coordenadas relativas a su propio centro. Los primos son los mismos y la propiedad de estar en una misma clase es invariante por traslación. En ambas listas aparecen los mismos tipos de distancias, recortados por los dos extremos. La diferencia simétrica de las partes lisas, dividida por $Q$, tiende a $2\kappa|\beta-\beta'|$. Para las obligaciones la cota superior en el límite es $2H_{K_0}^{(1)}|\beta-\beta'|$ por el recuento por multiplicador de la prueba de (41). Añadir un punto aumenta en cero o uno la ganancia máxima de los bloques enteros por §3.1, y otro tanto ocurre con $|H|-m-F_n^{\rm ent}$. Aplicando (31), se obtiene
$$
 |D(\kappa,\beta)-D(\kappa,\beta')|
        \le2(\kappa+H_{K_0}^{(1)})|\beta-\beta'|.
$$
Aquí hemos hecho explícito el parámetro del centro en $D$. En el intervalo de (40) se tiene $\ell_0\ge\sigma$. El §13.2 prueba entonces que $\kappa_*(\beta,J)$ tiene constante de Lipschitz a lo sumo $2K_0(K_0+H_{K_0}^{(1)})/\sigma$. En particular existe el máximo. Para $J$ racional fijo se puede usar una malla racional de paso a lo sumo $\xi$ dividido por el doble de esa constante, aproximando cada raíz con error $\le\xi/2$ por §13.2. Se mantiene el tiempo polinómico en $1/\xi$.

Por debajo de (40) se elige un centro límite con signo negativo y se usa (30) para cubrir todo para cada $n$ suficientemente grande. Por encima, toda sucesión de elecciones de centro tiene una subsucesión con cociente convergente y está excluida la cobertura por el signo interior o por (41). En la igualdad se alcanzan $o(Q)$ huecos. Para obtener en tiempo polinómico el mínimo salvo $o(Q)$ entre **todos** los centros se prueba el algoritmo de V en cada uno y se conserva la mejor salida. La garantía del error es uniforme porque un supuesto fallo permitiría extraer una subsucesión con $b/n$ convergente, en contradicción con (31) y §11.

**Límite del intercambio.** Los tamaños de las filas, los determinantes y los multiplicadores en la transferencia de V están acotados en función de $J$. No se deduce (31) con $J$ creciente. Tampoco se ha probado que la mejor elección del prefijo entre todas las clases del problema original sea la de un centro. Un margen de tamaño $o(Q)$ en la prueba de (32) no se puede tratar como si fuese un margen estricto de orden $Q$.


## 14. Prototipo y ensayos de refutación

El fichero [verificar.py](verificar.py) usa solo la biblioteca estándar de Python. Para el problema finito implementa (1), (4)–(8), reconstrucción, minimización y el certificado finito de §5 que se describe abajo. La orden `--resolver N Y` usa el corte entero estricto `p > Y`. Si el segundo argumento es `r/s` se usa `p**s > N**r`. Por defecto halla el mínimo y con `--umbral t` busca un testigo de la decisión. `--k K` cambia el punto de separación del prefijo, que empieza probando las clases del centro. `--huecos` restringe la lista a los enteros dados y `--centro b J` fija las clases por $b$ hasta $n/J$ para un $J$ entero. Para estas dos últimas opciones el objetivo se refiere a los puntos que quedan. El algoritmo exacto sigue siendo exponencial y conviene elegir $K$ con cuidado en una ejecución concreta.

Dos variantes auxiliares son `--perfil`, con un intervalo certificado de huecos y las clases de su extremo superior, y `--relajacion`, con el valor fraccionario por símplex racional de bloques. Para una lista cualquiera se permiten en el símplex todos los bloques admisibles del §3.1 y se verifica la coincidencia entre el objetivo de una solución primal y el de precios duales explícitos. Solo se usa como calculadora para instancias pequeñas. El número de columnas de esta implementación crece exponencialmente con las longitudes y la regla de Bland no justifica la cota de tiempo de programación lineal de V. El prototipo no implementa el redondeo asintótico completo, la construcción de medidas ni el cálculo de las constantes por (39).

Ejemplos ejecutados desde la raíz de la copia con Python 3.12.14.

```sh
v=research/packets/cola_exacta/verificar.py
python3 -B "$v" --resolver 71 2 --k 3 --umbral 0
python3 -B "$v" --resolver 71 3 --k 14 --umbral 0
python3 -B "$v" --resolver 9 1/2
python3 -B "$v" --resolver 16 3 --centro 0 3
python3 -B "$v" --resolver 16 3 --centro 0 3 --relajacion
python3 -B "$v" --resolver 81 40 --huecos 20,2,81,63,7,1,80,74,23,24,25,26,29,30
python3 -B "$v" --resolver 1009 120
```

* En 71, con el 3 y los mayores se cubre, con el 5 y los mayores es imposible. La segunda prueba descarta el prefijo del 5 por capacidad de lo restante. En 9, la raíz exacta excluye al 3 y quedan cinco huecos en el mínimo.
* En 16 se fija la clase cero del 5. Con las etiquetas $7,11,13$ quedan siete huecos en el óptimo, por ejemplo con las clases $1,2,3$ respectivas. La ganancia del programa fraccionario es $11/3$ y el déficit $19/3$. Se compararon el recuento directo, (8) y ambos programas de bloques, con y sin extender las filas del centro.
* El ejemplo de [B-109 §4](../huecosaltos/informe.md) tiene 14 puntos dentro de 81 y 10 etiquetas. Se reconstruyeron sus ocho parejas y una distribución de medios pesos que cubre todo. Solo son compatibles tres parejas enteras de colores distintos. Se deja un hueco, con 221760 continuaciones que lo logran, y ninguna continuación cubre todo. El símplex da ganancia cuatro. Así no se puede usar el signo no estricto de la relajación para la decisión exacta.
* El certificado rápido de la cola se prueba antes de la búsqueda solo sobre el intervalo completo y con todos los pasos mayores que la raíz. Usa $E$ formado por los primos $p<n$ con $r_p\le4$ y enumera todas las máximas u omisión en ellos. El argumento de atribución de (13) da la cota inferior de huecos para **cualquier** $E$. Se intenta alcanzar esa cota completando las omitidas con clases cortas y las restantes con máximas, sin choques. Si falla, la salida interna es inconclusa y se vuelve a (8). En 1009 con corte 120 se certifican 576 huecos mínimos para las 139 etiquetas. En 8 las dos etiquetas 3 y 7 pierden una unidad frente a la capacidad. Entre todas las subfamilias no vacías de pasos sobre la raíz para $2\le n\le17$ hubo 133 certificados directos y tres casos que exigieron búsqueda. En 16 y 17 con $5,7,11,13$ los mínimos fueron 6 y 7, y en 17 añadiendo también el 17 fueron 6. Se compararon los 136 con el producto cartesiano completo.
* Para $2\le n\le8$ se agotaron las 7016 combinaciones de listas de puntos y subfamilias de primos, incluidas las vacías, contrastando histogramas completos, óptimos y el umbral inmediatamente inferior si el óptimo era positivo. En los intervalos de 2 a 11 se compararon los histogramas de huecos de todas las palabras con (1) para todos los cortes enteros y umbrales, y las decisiones y mínimos del prototipo con distintas separaciones. Se verificaron las extensiones de (7) directamente y filtros de (6) contra el recuento de bloques parciales disjuntos, con grados hasta seis. También se ensayó la ruta de filtro al buscar el mínimo de 45 posiciones con $23,29$, que es 41. El recuento directo usa conjuntos de progresiones completas y no llama al código de generación de bloques.
* La prueba de (15) recorre las clases de los pasos anteriores hasta $n=80$. En §4 se agotó un paso de selección con dos grupos en $n=59$, usando fracciones para comprobar la renormalización, el redondeo y la deriva causada por congelar puntos. Se verificaron las identidades de posiciones del §6 de 4 a 32 y las desigualdades por clase de las ventanas del §8 en cuatro tamaños hasta 430. En el ensayo del §9 se añadieron puntos al extremo de una lista de media longitud y se pasó de una a dos posiciones por cada uno de 25 primos.
* Para §§11–13 se contrastaron filas de todos los tamaños de las clases no centrales de seis instancias hasta 126. En cuatro filas ninguna pareja de formas era una base unimodular. Por ejemplo $n=86,J=y=7,b=47$ da $p=17$ y marcas $1,86$, de distancias $46=2\cdot23$ y $39=3\cdot13$. Se obtiene $D_0=6,c=4,v=-19$ y formas $p,-2p-3v,3p+2v$ de determinantes de módulos $3,2,5$. Este caso exige la extensión del §12.5. En 27 con $J=y=4,b=0$ se agotaron los ocho patrones de retiro de tres etiquetas, comparando la media y la suma de varianzas condicionadas con un segundo recuento por parejas de filas.
* Para $K_0=3,4$ se ensayó (36) con todos los valores de $s$ en los módulos 36 y 72 y un patrón por valor. Se contaron exactamente las frecuencias en las unidades y en los levantamientos de los tipos lisos. Si con $M=36,D_0=2,s=2$ se omite levantar $s$, el papel liso de índice 2 solo ve la mitad de los residuos de máximo común divisor 4 al pasar a 72. Se verificó la cota de distancia de §12.4 por solapamiento de intervalos racionales, los techos impares del §13.3 y el margen $1/30$ del plan de parejas.

**Órdenes de control y salida.** Los dos modos ordinarios devolvieron código 0 y la misma salida. Las dos ejecuciones de falsación deliberada devolvieron código 10. Se usa una comprobación explícita que sigue activa con `-O`.

```sh
d=research/packets/cola_exacta
python3 -B "$d/verificar.py"
python3 -B -O "$d/verificar.py"
python3 -B "$d/verificar.py" --self-test
python3 -B -O "$d/verificar.py" --self-test
python3 -B tools/verification/packet_gate.py run --script "$d/verificar.py" --out "$d/gate0_receipt.json"
python3 -B tools/verification/packet_gate.py check --packet-dir "$d" --strict-warnings
git diff --check
python3 -B tools/check_public.py
```

```text
cuentas=570 mínimos=231 decisiones=639
listas_y_etiquetas=7016
pesos=516 filtros=33 mínimo45=41
n81 fracción=14 entero=13 asignaciones_con_un_hueco=221760
certificados=133 resueltos_por_búsqueda=3 bloqueos=143550 mínimo1009=576
opciones=60 ramas=41 grados=118
centros=3644 ventanas=101700 especiales=36
pares_extra=25 programas_con_centro=6 n16 fracción=19/3 entero=7
patrones=8990 lisos_escalados=2343 sin_base_unimodular=4
retiros=8 filas=69 varianza=20129/1399734
residuos=108 levantamientos=18336 dilataciones=8556
paridad=2283 margen=1/30
n71 corte2=sí corte3=no
CONTROL_OK
```

El control de fallo suprime la distinción de puntos en (6) para $n=4$ y las etiquetas 2 y 3. Quedan dos elecciones de bloques y ambas repiten un punto. La comparación con el recuento de clases falla como se buscaba.

```text
VIOLATION: n=4, dos bloques comparten un punto. Candidatos=2, coberturas=0
```

La ejecución de `packet_gate.py run` y la comprobación estricta dieron `PASS` con cero errores y cero avisos. El [recibo](gate0_receipt.json) corresponde al verificador de SHA-256 `271fd5e57eeb3264616cdef09f8223d71dbdff9d4e6ef65bc982efa2db64cb52`. La salida registrada de 586 bytes tiene SHA-256 `fc5c4e3137a57538eb77f3e39fb93078c188343c4bb59b465a87bbb19d7f445f`. En la copia asignada, `git diff --check` terminó sin observaciones y `tools/check_public.py` dio control local OK con 1952 archivos, 370 módulos, 195 lemas y objetivos, 67 investigaciones y 5 reservas. Los ensayos certifican cálculos finitos y rutas de fallo. La prueba asintótica es escrita y requiere revisión matemática independiente.


## 15. Procedencia, estado de revisión y siguiente ensayo

La [ficha B-209](../../../docs/research/priority-state.json) pregunta por decisión exacta y posibles mejoras para la cola hasta $n$ y para la reparación a escala $Q$. Reserva de productor `cola_exacta` con clave `cd6fa81e0a34af22bff3ba20e2229dceaa6d8a0087c96f3fbc805a4543499dc8` en la copia `r20/cola_exacta`. Su catálogo 47/7/76 tiene SHA-256 `d81b8d6f7e2b06a28efc5c42a6c01d90dda1092128318f278c82b2f65e701427`. La copia corresponde al registro de la reserva sobre la base indicada al inicio. No había remoto Git. Al comenzar, la referencia local `main` coincidía con la copia. En el cotejo posterior con `main` en `dfca574ae957567d64b7d421c7a1eca6e79ce2c5` y versiones 50/7/85 se mantenían la reserva y las fuentes de la ficha. El paquete se comprobó en la copia asignada, sin incorporar cambios ajenos.

A continuación figuran los SHA-256 de las seis fuentes de B-209 cotejadas con el catálogo, seguidas de textos de apoyo y comparación. Las rutas parten de la raíz del proyecto.

```text
545816f639c29732e7cd5a4d172ed600912fe9be3e20714b01ea78717def796f research/packets/reparar/informe.md
1627f34bb1969141baa2d07d47fa24a1dcf4cf028ab31e20ddcd00e195169b38 research/packets/todoslistas/alcance.md
c86d4679886bf53ad2e3e4a350869d5e68854f05ee70cff1c92285fd18035383 research/packets/huecosaltos/alcance.md
7405e52751d7b0a807dc4ab26ddaae4f3571d8eed355a7803b908eb13bf8bd0b research/packets/todosaltos/alcance.md
ef7ee9f4433cdf83aba22bec5550cbc9349b2fb81a79883d096ce98f160f65e9 research/packets/sustitucion/alcance.md
61cd6b4934c42a2d6a4464ef6186a432e8ce52fd1655e48dc180771f2c486bcc RealBridge.lean

adbc3673bd3da272c289f65946a791a89e31595c9725a8a1c75b640a373a8255  research/packets/huecosaltos/informe.md
146a6695e796a7e4c839a5286f07e04277df44d6beabe14c8deb86f233abfe6c  research/packets/sustitucion/informe.md
abc7ea2a94fe0e0e40fe670ad92df7acff327484b749c1414488b7babffb9afb  research/packets/todosaltos/informe.md
e266b950d97f4e908cd6dffb27d81531b8115b9c032b5d1b6a14e6536a8e7a4a  research/packets/franjadiv/informe.md
b850b273c4ef4a5660e9fb3ec1c3a84aaa5e41f9ea84c30dd060e357681665a4  research/packets/franjadiv/alcance.md
2721aa4b7516ef8c33f8363f4d943bca27c4d7e58a82d7aba884872adcd8c116  research/packets/centrodil/informe.md
c0be6526448d31a8f4018197799289fa525d0cb991bc4c4981931be9f06e2a0a  research/packets/concatenar/informe.md
d901b8902998026e39f42dc5a49e032925cd10d0d6e9135328f7cbff51e1774c  research/packets/transferencia/transferencia.md
eaf03a8d7ba73b0b92e395e4fe6d324de9f9028e96edbb497f3424f29f219985  concentracion/ronda3/barrera.md
3c85bdc1257df3af2f4dd3366eba1b95d8c32b67ac70a3d46cc4d3e46eec9a4b  concentracion/ronda3/lisosUk.md
77d11673cc7923dc8cf0b613e6cdb69caff2434b140be1d036551e7dc481c62f  concentracion/ronda3/lisosU3.md
739a180da10c112725e56aaecd2a737012b7430df2f141fad9c702848f0e9569  concentracion/ronda3/transferencia.md
b454a233674ef15d6d7e0b0271fa38a9768a8fab8cf65126c89064a4aeabfe9a  concentracion/ronda3/revisiones/lisosUk.md
7ac2d1dcea43b53a27af1428c508ae7e735e150d5cea72c3a29137b312b6f802  concentracion/ronda3/parejas.md
2a8034735c71954856129e3f08b23c535073a86ba608d7cd3acda610ac5f8890  CenterExample.lean
c9b1b3c54dea2446964bb438195ff8afb776e9ec7589d3b41e8911a6da4b6a10  Exact71.lean
```

Leí las seis fuentes reservadas, las pruebas en que se usan los argumentos de bloques, transferencia y uniformidad aquí citados y los enunciados de alcance indicados. La lectura de los ficheros de Lean sobre 71, de B-139 y de los registros históricos fue parcial y sirve de orientación. El precedente de parejas se cita por el umbral que ya daba. No se repiten ni se certifican las auditorías externas del proyecto. Los resultados publicados o prepublicados citados se usan en las formas precisadas y no se han vuelto a comprobar en los artículos originales. Este trabajo no ejecuta Lean, no modifica la formalización ni promueve el resultado en el catálogo.

**Conclusión y siguiente paso.** I responde a la pregunta exacta en su orden de coste y permite además optimización aun con muchos huecos. II mejora el tiempo en una cola alta aislada. III–V precisan qué ganancias se pueden asegurar con información sobre los puntos pendientes. Queda abierta una reducción uniforme del orden de (3) para el problema completo. Para extender V, el primer ensayo sería comparar las ganancias del programa de §12.2 entre $J$ y $2J$ con una cota sumable en escalas diádicas. Habría que controlar las posiciones cubiertas por etiquetas de otras bandas al devolver una clase larga al centro. La cota dos para $c_p-B_p$ por sí sola no controla ese intercambio. Un ensayo concreto sería mantener, junto a cada celda de primos de origen, la masa de sus obligaciones cubierta por clases del otro tramo y buscar si se puede reubicar con pérdida $O(J^{-\eta})$ para algún $\eta>0$. No se deduce tal paso del límite a $J$ fijo.
