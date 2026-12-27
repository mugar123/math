# B-218 · El índice de llegada del tercer primo

Codex, incidencias_altas. Prueba escrita de autor para revisión. Rama local `r20/incidencias_altas`. Base de asignación `b81c7463d7c896fa1b36cb570940fb94e4adb5cf`, copia `ed8654886fd104af173be3df69ae87719f291e0e`, versiones **55/8/90**.

**Pregunta inicial.** Sin suponer cobertura, ¿hay un $\eta>0$ fijo que permita ganar un factor $n^\eta$ sobre la potencia $(3-3u)/2$ de la cota inferior de $W$? El primer ensayo fue aprovechar el origen que imponen las clases de $p,q$ a las filas de paso $pq$. La regla de parada admitía una mejora cuantitativa del recuento crítico, contrastada con centros y con el modelo sobre un cuerpo finito.

**Resultado.** No he obtenido esa ganancia incondicional en $W$. Pruebo una restricción incondicional sobre las ternas que controlan la potencia. Tras acotar el coste de los grados extremos y retirar a lo sumo un número constante de marcas de cada término, el número medio de terceros primos comunes a dos filas **en el mismo índice** es $O(1)$. Se pueden cambiar los orígenes después de ver las clases. El resultado admite transformaciones más generales y subfamilias grandes. El §6 incorpora además el dato de $pq$ módulo el tercer primo. Para alcanzar el peor caso harían falta al menos $B^3 n^{-o(1)}$ ternas diferentes de primo, producto reducido e índice relativo, para cada elección de representantes de altura polinómica. La cota (16) gana potencia en la contribución de las ternas de multiplicidad alta. La reducción (16a) obliga a producir $n^{3u-o(1)}$ pares de llegadas en **sitios distintos** con cinco primos distintos, el mismo índice y ambos productos y orígenes congruentes. Una variante del modelo de grado $q$ y $n=q^{19}$ satisface el tope anterior sobre las listas de terceros primos, pero la nueva media crece al menos como $q$. El §7 da las constantes explícitas que alcanzo con la potencia anterior. Queda abierta la pérdida lineal en una franja interior de masa fija para Erdős 688.

## 1. Filas, índices y energía

Sea $P=n^u$, $1/e\le u\le0{,}37$, $b>1$ fijo, $S$ el conjunto de primos de $(P,bP]$, $s=|S|$, $L=\log n$ y
$$
 K=\lceil n/P^2\rceil,\qquad B=\sqrt{sK},\qquad \delta=(3u-1)/2.
$$
El teorema de los números primos da $s\sim(b-1)P/(uL)$ y $B/K\asymp n^\delta/\sqrt L$. Una clase $a_p$ por primo de $S$ define en $[1,n]$ los indicadores $I_p$, el grado $d=\sum I_p$ y $W_S=\sum(d-1)_+$. Para $e=\{p,q\}$ escribo $M_e=pq$ y $z_e\in[1,M_e]$ para el representante positivo de su intersección. La fila es
$$
 \mathcal X_e=\{z_e+tM_e: 0\le t<K,\ z_e+tM_e\le n\}.
$$
Cada tercer primo $r\in S\setminus e$ acierta a lo sumo en un término, pues $P^3>n$. Si acierta en $y$ y $d(y)\le H=2\sqrt s$, marcamos $r$ en ese término. Escribo $m_e$ para el número de marcas. Se tiene exactamente
$$
 2\sum_e m_e=\sum_{d\le H}d(d-1)(d-2),\qquad
 \sum_{d>H} d\le 2s,\qquad \sum_{d>H}d^2\le 2s^2.                 \tag{1}
$$
La primera igualdad cuenta ternas ordenadas. Si hay $J$ puntos excluidos y suman grado $V$, dos distintos comparten a lo sumo dos primos. Contar pares ordenados de puntos en cada clase y aplicar Cauchy da $V^2/s\le V+2J^2\le V+V^2/(2s)$, lo que prueba las otras cotas.

**Teorema.** Sean $\eta>0$, $A\ge1$ fijos y $\mathcal E$ cualquier familia de $N\ge n^{1-u+\eta}$ filas distintas. En cada fila elíjase un punto proyectivo racional distinto de todos los demás, dado por enteros primitivos
$$
 (X_e:Y_e:Z_e),\qquad X_e Z_e\ne0,\qquad
 \max(|X_e|,|Y_e|,|Z_e|)\le n^A.
$$
Se permiten todas las dependencias con las clases. Retírense las marcas con $r\mid X_e Z_e$. Para las demás anótese, en el cuerpo de $r$ elementos,
$$
 \lambda_{er}=(a_r Z_e-Y_e)/X_e.
$$
Para todo $n$ suficientemente grande se pueden retirar, **incluyendo la retirada anterior**, a lo sumo $C_{A,\eta,b}$ marcas de cada término de cada fila de modo que, con $F_{r,\lambda}$ igual al número de filas en que sobrevive la marca $r$ con valor $\lambda$,
$$
 \boxed{\quad\frac1{N^2}\sum_{r\in S}\sum_{\lambda\bmod r} F_{r,\lambda}^2\le24A.\quad}       \tag{2}
$$
La poda se elige para los datos completos, antes de consultar subconjuntos de los índices. Ninguna fila queda exenta. Se puede partir también de cualquier selección de las marcas de (1).

La elección $(M_e:z_e:1)$ registra exactamente $t$ módulo $r$, por lo que registra $t$ como entero ya que $K<P$. Más generalmente $(M_e:c_e z_e-b_e M_e:c_e)$ registra $c_e t+b_e$ para $c_e\ne0$ entero, con las hipótesis de altura y distinción del teorema. Para desplazamientos $c_e=1$, $|b_e|\le K$, los puntos son distintos por factorización única, basta $A=2$ y coincidir módulo $r$ equivale a coincidir como enteros para $n$ grande. Así (2) cuenta coincidencias de índices incluso si cada fila escoge como cero su término preferido.

Al olvidar el índice y llamar $F_r=\sum_\lambda F_{r,\lambda}$, la cantidad escalar $\sum_r F_r^2/(K N^2)$ para los índices ordinarios es a lo sumo (2) por Cauchy. En sentido inverso la pérdida posible en esta comparación es un factor $K$. El §8 prueba una separación de potencia con los tamaños críticos y las cuentas de parejas exactas.

## 2. La valoración separada por pendiente

Reconstruyo el paso decisivo de [pendientes §2](../../../concentracion/ronda5/pendientes.md), inspirado en [Xu, proposición 4.1](https://arxiv.org/pdf/2612.26206v1#page=7). Con monomios de grado a lo sumo $R$ y $J=\binom{R+2}2$, si $v_r$ filas marcadas módulo $r$ usan en total $k$ rectas $Y+\lambda X-a_r Z=0$, la sustitución triangular de bloques de $Y^k$ por el producto de esas rectas da niveles de divisibilidad de tamaño a lo sumo $k(R+1)$. Así se ganan al menos $v_r^2/(2k(R+1))-v_r$ factores $r$ en el determinante. Esa cuenta no distingue cómo se reparten las marcas entre las rectas.

En su lugar divido las filas según la recta **antes** de acotar cada menor. Necesito también la versión en una curva de [B-104 §2](../recortefila/informe.md). Para el plano tomo $h(v)=\binom{v+2}2$ si $v\ge0$, cero en otro caso. En una curva dada por una forma primitiva entera $G$ de grado $d_0\le R$ tomo $h(v)=\binom{v+2}2-\binom{v-d_0+2}2$, con los términos de grado negativo iguales a cero. Es la dimensión en grado homogéneo $v$ módulo los múltiplos de $G$, tanto sobre los racionales como módulo cualquier primo.

Sea $J=h(R)$. Evaluamos en $J$ puntos un conjunto de $J$ monomios de grado $R$ con determinante entero $\Delta\ne0$. En el caso de la curva los puntos pertenecen a ella. Para cada $r$, a cada fila marcada se le asigna una sola recta $T=Y+\lambda X-a_r Z$ que se anula módulo $r$ en el punto. En la curva exigimos además que $T$ no divida a $G$ módulo $r$. Sean $v_{r,\lambda}$ los tamaños de estos grupos de filas. Con $D=R+1$ en el plano y $D=d_0$ en la curva, afirmo que
$$
 v_r(\Delta)\ \ge\ \sum_\lambda
 \left(\frac{v_{r,\lambda}^2}{2D}-v_{r,\lambda}\right),                \tag{3}
$$
donde $v_r(\Delta)$ designa ahora la valoración.

En efecto, para **un solo** grupo, la parte del espacio de formas módulo $r$ y, en su caso, módulo $G$, divisible por $T^i$ tiene dimensión $h(R-i)$. En la curva se usa que $T$ es coprimo con $G$ reducido, por lo que la multiplicación por $T$ es inyectiva en el cociente, incluso si la reducción es reducible. Cada nivel pierde a lo sumo $D$ dimensiones. Se toma una base adaptada, levantando los elementos de nivel $i$ como múltiplos enteros de $T^i$, y se completa en el espacio de todas las formas con múltiplos enteros de $G$ si procede. La matriz de cambio es invertible con denominadores primos a $r$. Las columnas que son múltiplos de $G$ desaparecen al evaluar. En las filas del grupo las de nivel $i$ son divisibles por $r^i$.

Por expansión de menores, **cualquier** menor de orden $v=v_{r,\lambda}$ en las filas de ese grupo gana al menos $\sum_{j=0}^{v-1}\lfloor j/D\rfloor\ge v^2/(2D)-v$ factores $r$. En este argumento se podía cambiar de base para cada grupo. Expandimos ahora el determinante original por Laplace según los grupos disjuntos de filas y las filas sin marcar. Los exponentes de los menores se suman en cada producto, lo que prueba (3).

Escribamos $\bar m_J=J^{-1}\sum_{r,\lambda}v_{r,\lambda}$ y $\rho=\log_n R$. En nuestras aplicaciones $n^{0{,}16}\le R<P$ y $d_0$ está acotado independientemente de $n$. De (3), $u<\log_n r\le u+O_b(1/L)$ y $|\Delta|\le J! n^{A R J}$ obtenemos
$$
 \sum_{r,\lambda}(v_{r,\lambda}/J)^2
 \le 4A/u+o(1)+5\bar m_J/R .                                      \tag{4}
$$
En efecto $D/J=(2+o(1))/R$ en el plano y $(1+o(1))/R$ en la curva.

**Ajuste para las coordenadas ordinarias.** Trabajando en $(M_e:z_e:1)$, uso en el plano todos los monomios $X^iY^j$ de grado hasta $R$. En la curva uso los no divisibles por el monomio principal de $G(X,Y,1)$ para un orden compatible con el grado. Por división son base en el cociente sobre los racionales. Ambos conjuntos son cerrados hacia abajo en cada exponente. Sustituir cada monomio por el producto de factoriales descendentes de $X,Y$ de órdenes $i,j$ es triangular con diagonal uno. Se sigue que $\prod_{i,j} i!j!$ divide a $\Delta$, con factores primos menores que todos los $r\in S$. Por tanto se puede descontar del logaritmo superior de $|\Delta|$ sin gastar las valoraciones de (3).

Como $1\le M_e,z_e\le b^2 P^2$, se obtiene
$$
 \log_n\left(\frac{|\Delta|}{\prod_{i,j}i!j!}\right)
 \le (2u-\rho)\sum_{i,j}(i+j)+o(RJ).
$$
Aquí $\log(i!)\ge i\log R-O(R)$ uniformemente para $0\le i\le R$. La suma de grados vale $2RJ/3$ en el plano. En la curva vale $RJ/2+O_{d_0}(J)$ porque en cada grado $j\ge d_0$ hay $d_0$ monomios. El término $4A/u$ de (4) se puede sustituir por
$$
 \frac{8(2u-\rho)}{3u}\quad\text{en el plano},\qquad
 \frac{2u-\rho}{u}\quad\text{en la curva}.                         \tag{5}
$$

## 3. Bases de evaluación y marcas excepcionales

Fijemos $0<\epsilon<\min(1/100,\eta/2)$. Para cualquier colección de puntos de §1 y un grado $R$ como en §2, formamos tantos grupos disjuntos como sea posible de $\binom{R+2}2$ puntos con determinante no nulo en el plano. El resto, por falta de rango completo, está contenido en una curva de grado a lo sumo $R$. Factorizamos sobre los complejos, sin multiplicidades, y asignamos cada punto a una componente que lo contiene.

Un ingrediente es la cota de [Binyamini, Cluckers y Novikov, teorema 1](https://arxiv.org/pdf/2302.04209v2#page=2) para coordenadas racionales de altura a lo sumo $n^A$. En grado $d_0$ da $O(d_0^2 n^{2A/d_0}(\log n)^{O(1)})$ para un polinomio irreducible real. Si la componente no es proporcional a su conjugada, Bézout da directamente $d_0^2$ puntos reales. Solo precisamos que para $d_0>k_0(A,\epsilon)$ haya $O_{A,\epsilon}(d_0^2 n^\epsilon)$ puntos. Incluyo en el apéndice una prueba de esta versión débil. Como $\sum d_0^2\le R^2$, se dejan a un lado $O_{A,\epsilon}(R^2 n^\epsilon)$ puntos en las componentes de grado grande.

En una componente de grado $d_0\le k_0$ con más de $d_0 R$ puntos asignados se obtiene una ecuación primitiva entera de altura $n^{O_{A,\epsilon}(1)}$. En efecto, por Bézout las relaciones de grado $d_0$ forman una sola recta, y los menores de la matriz entera de evaluación en ese grado dan coeficientes del tamaño indicado. Se homogeneiza la ecuación. En grado $R$, mientras queden más de $d_0 R$ puntos asignados, Bézout también asegura que las relaciones son exactamente los múltiplos de la ecuación. Puede elegirse un grupo de $h(R)$ puntos con determinante no nulo en la base indicada en §2. Se repite hasta dejar a lo sumo $d_0 R$ puntos por componente. En total quedan sin agrupar
$$
 O_{A,\epsilon}(R^2 n^\epsilon)\quad\text{puntos}.                  \tag{6}
$$

En cada grupo se retiran los primos que dividen $X_e Z_e$, a lo sumo $O_A(1)$ por fila porque $r>P$. Falta asegurar en las componentes que la recta usada en (3) no sea un factor módulo $r$. Hay dos casos.

* **Grado $d_0\ge2$.** Solo $O_{A,\epsilon}(1)$ primos pueden dar una recta no vertical como factor de la reducción. Para comprobarlo, sean $F_i(c,a)$ los coeficientes de $T^i$ en $G(T,c+aT,1)$. Entonces $F_0=G(0,c,1)$ y $F_{d_0}=G(1,a,0)$ son polinomios univariados no nulos, por irreducibilidad y por el grado de la ecuación afín. Si alguno es constante, basta retirar sus divisores primos grandes. En otro caso, en las a lo sumo $d_0^2$ parejas de raíces complejas de esos dos polinomios, los $F_i$ no se anulan todos, pues habría una componente lineal. Una combinación $U$ con coeficientes en $\{0,\ldots,d_0^2\}$ no se anula en ninguna de esas parejas, por unión de hiperplanos en esa caja. El entero
$$
 \operatorname{Res}_c\big(F_0,\operatorname{Res}_a(F_{d_0},U)\big)
$$
es no nulo y tiene módulo $n^{O_{A,\epsilon}(1)}$ por las matrices de Sylvester de tamaño acotado. Una raíz común de los $F_i$ módulo $r$ fuerza su divisibilidad por $r$. Se pueden retirar previamente los primos grandes que dividen los coeficientes principales de $F_0,F_{d_0}$. Si al especializar $c$ baja el grado de $U$ en $a$, la raíz común sigue anulando el determinante de Sylvester. Esto incluye el caso de resultante interior constante. Se eliminan esas pocas marcas en cada fila de la componente.
* **Recta.** Si es vertical, ninguna recta de (3) puede dividir su reducción primitiva. En otro caso escribámosla $Y=cZ+aX$ con racionales de altura polinómica. Se retiran los divisores primos grandes de sus denominadores. Solo puede fallar la condición de (3) si $c\equiv a_r\bmod r$. En un término real $y$ de la fila con marca $r$ esto implica $y\equiv c\bmod r$. Si $y\ne c$, solo hay $O_{A,\epsilon}(1)$ tales primos por divisibilidad del numerador no nulo de $y-c$. Este es el paso que usa el origen aritmético de las marcas incluso cuando el punto proyectivo se escogió libremente. En el posible término $y=c$ apartamos por ahora todas sus marcas, a lo sumo $H$ por fila.

El coste es $O_{A,\epsilon,b}(K+H)=O_{A,\epsilon,b}(K)$ por fila. A excepción del posible término de igualdad, es $O_{A,\epsilon,b}(1)$ por término. Cada fila agrupada pasa una sola vez por esta poda.

## 4. Incorporación del resto sin sacrificar filas

Sea $\bar m=N^{-1}\sum_{e\in\mathcal E}m_e$, antes de la poda y después del recorte de (1). Partimos de $N_0=N$ puntos. Mientras $N_i>n^{0{,}39}$, usamos §3 con
$$
 R_i=\lfloor\sqrt{N_i}\,n^{-\epsilon}\rfloor .
$$
Se cumple $n^{0{,}16}\le R_i<P$ para $n$ grande, pues $N\le s^2$. El resto de (6) tiene tamaño $N_{i+1}\ll_{A,\epsilon} N_i n^{-\epsilon}$. Se aplica el siguiente paso solo a ese resto. En la última parte, de tamaño $\le n^{0{,}39}$, se mantienen todas las marcas con $r\nmid X_eZ_e$.

Sea $V$ el vector de recuentos en $(r,\lambda)$ dividido por $N$, todavía sin las marcas apartadas por igualdad en las rectas. La última parte contribuye a su norma euclídea a lo sumo $n^{0{,}39}\sqrt{s}/N=o(1)$ por la desigualdad triangular. En cada etapa $i$ promediamos (4) sobre los grupos, con peso proporcional al número de filas y completando por cero hasta $N_i$. La convexidad de la norma cuadrática da la cota para la norma del aporte de esa etapa
$$
 \frac{N_i}{N}\sqrt{4A/u+o(1)}
 +\sqrt{\frac{5N_i}{N^2 R_i}\sum_{e\ {\rm en\ la\ etapa}\ i}m_e}.
$$
Aquí los términos $o(1)$ son uniformes por la cota fija del grado de las componentes tratadas y el mínimo de $R_i$. Sumamos usando $\sum N_i/N=1+o(1)$ y $\sum N_i/(N R_i)\ll n^\epsilon/\sqrt N$, esta última por la serie geométrica de $\sqrt{N_i}$. Por Cauchy,
$$
 \|V\|_2\le\sqrt{4A/u}+o(1)+O\!\left(\sqrt{\bar m\,n^\epsilon/\sqrt N}\right).      \tag{7}
$$

Primero se toma la elección ordinaria, con $A=1$. Hay a lo sumo $sK$ coordenadas posibles de $V$. Antes de las supresiones hay en promedio $\bar m$ marcas por fila. Por Cauchy y los costes de §3,
$$
 \bar m\le B\|V\|_2+O_{\eta,b}(K).
$$
Como $B n^\epsilon/\sqrt N=o(1)$ y $K=o(B)$, (7) da $\bar m=O(B)$. En detalle, para $x=\bar m/B$ queda $x\le O(1)+o(1)\sqrt x$. El resultado vale también para las marcas originales si luego se cambia de puntos proyectivos. Así (7) da $\|V\|_2\le\sqrt{4A/u}+o(1)$ en cualquier elección permitida.

Reintegramos las marcas apartadas en los términos $y=c$, salvo las que no permiten dividir o corresponden a los escasos denominadores retirados. Cada fila aporta a lo sumo un término así. En dos filas donde los términos sean distintos hay a lo sumo dos terceros primos comunes. Fijado el término en una fila, hay a lo sumo $H^2$ filas con ese mismo término y a lo sumo $H$ coincidencias por pareja de esas filas. Luego el vector añadido tiene norma al cuadrado a lo sumo $2+H^3/N=2+o(1)$. Se obtiene (2), pues $(\sqrt{4A/u}+\sqrt 2)^2<24A$. Esto justifica el coste uniforme por término incluso en las rectas.

Para la elección ordinaria si $N=n^{2u+o(1)}$, en la primera etapa $\rho_0=u-\epsilon+o(1)$. Con (5) en esa etapa y (4) en las siguientes, cuyo peso total es $o(1)$, se tiene antes de reintegrar
$$
 \|V\|_2\le \sqrt{\frac83(1+\epsilon/u)}+o(1).
$$
Para pesos $0\le w_r\le1$ las marcas retiradas cuestan $O_{\epsilon,b}(K)=o(B)$ en la media. Tomando primero $n$ grande y luego $\epsilon$ arbitrariamente pequeño se obtiene, para las **marcas completas** de (1),
$$
 \boxed{\quad\frac1N\sum_{e\in\mathcal E}\sum_{r\ {\rm marcado\ en}\ e}w_r
 \le \sqrt{\frac83 K\sum_{r\in S}w_r^2}+o(B).\quad}               \tag{8}
$$
En particular $\sum_{d\le H}d(d-1)(d-2)\le(\sqrt{8/3}+o(1))s^2 B$. Para (8) se entiende que la hipótesis sobre $N$ vale a lo largo de la sucesión considerada. Los errores antes del paso al límite son uniformes en las clases y los pesos.

## 5. Qué exigiría una mejora de potencia

Se permiten listas $\Lambda_r\subseteq\mathbb F_r$ una vez elegidos los puntos, sin exigir intervalos, tamaños iguales ni independencia. Las marcas que no se pueden dividir se cargan al coste $O(NK)$. Por (2), para $J=\sum_r|\Lambda_r|$,
$$
 \#\{(e,r): e\in\mathcal E,\ r\ {\rm marcado},\ \lambda_{er}\in\Lambda_r\}
 \le N\sqrt{24AJ}+O_{A,\eta,b}(NK).                               \tag{9}
$$
Es una ganancia de potencia frente a $NB$ en la parte que cabe en listas de tamaño total $J\le sK n^{-2\beta}$, si $0<\beta<\delta$. Se puede medir la parte restante sin suponer cobertura.

### Puntos repetidos y familias pequeñas

La estimación de listas tiene una versión sin ninguna exigencia de distinción ni de tamaño. Sea $d_g$ el número de filas que usan el mismo punto proyectivo $g$ y definamos
$$
 T=\frac{N^2}{\sum_g d_g^2}\in[1,N].
$$
Para todo $\gamma>0$ fijo y $N\ge1$ se cumple
$$
 \boxed{\quad\frac{\#\{\text{marcas en las listas}\}}N
 \ll_{A,\gamma,b} K+\sqrt J+n^\gamma J/\sqrt T.\quad}              \tag{9a}
$$
Se mantienen las hipótesis de altura y $X_e Z_e\ne0$. Solo se cuentan las marcas de (1) con $r\nmid X_eZ_e$.

Para verlo, tomemos desde el principio solo esas marcas en las listas y llamemos $m$ a su media por fila. Pongamos $0<\epsilon<\min(1/100,\gamma/4)$. Ordenamos las copias de cada punto de modo arbitrario. La capa $j$ contiene la copia $j$ de cada punto con $d_g\ge j$. Tiene $N_j$ puntos distintos y $M_j$ marcas. En cada capa repetimos el procedimiento de §4 con el mismo grado dependiente del tamaño restante, deteniéndonos cuando ese tamaño es $\le n^{4\epsilon}$. Antes de detenernos se tiene $R_i\ge n^\epsilon/2$. El argumento de (4) sigue válido con esa cota inferior, pues en ese extremo solo requiere que $R_i$ tienda a infinito y que $d_0$ esté acotado. El coste de (6) sigue siendo $O_{A,\epsilon}(N_i n^{-\epsilon})$, ahora con $N_i$ el tamaño restante dentro de la capa. No reintegramos los casos de igualdad en rectas. En todas las capas juntas el coste de las supresiones es $O_{A,\epsilon,b}(NK)$.

Para el vector de recuentos de la capa **sin normalizar**, la parte agrupada tiene norma
$$
 \ll_{A,\epsilon} N_j+n^{\epsilon/2} N_j^{1/4}\sqrt{M_j}
$$
por la misma suma que en (7). El resto, de $h\le\min(N_j,n^{4\epsilon})$ filas, tiene norma a lo sumo $\sqrt{hM_j}\le n^\epsilon N_j^{1/4}\sqrt{M_j}$ porque cada coordenada cuenta a lo sumo $h$ filas. Usando Cauchy para las capas,
$$
 \sum_j\sqrt{N_j}
 \le\left(\sum_{j\le N}\frac1j\right)^{1/2}
      \left(\sum_j j N_j\right)^{1/2}
 \ll \sqrt{L}\,\frac N{\sqrt T},
 \qquad
 \sum_j jN_j=\sum_g\frac{d_g(d_g+1)}2.
$$
Así, al sumar las normas y dividir por $N$ obtenemos
$$
 \ll_{A,\epsilon}1+n^\epsilon L^{1/4}\sqrt{m/\sqrt T}.
$$
Hay a lo sumo $J$ coordenadas. Cauchy y la cuenta de las supresiones dan
$$
 m\ll_{A,\epsilon,b}K+\sqrt J+n^\epsilon L^{1/4}\sqrt{Jm/\sqrt T}.
$$
Absorber el último término por la desigualdad entre medias da (9a).

### Transferencia al exceso

Sea $U$ el número de marcas con $r\nmid X_eZ_e$ cuyo índice $\lambda_{er}$ cae fuera de su lista. Sea $a_y$ el número de filas de $\mathcal E$ que pasan por $y$ si $d(y)\le H$, y cero en otro caso. Se tiene $F=\sum_y a_y\asymp_b NK$ para cualquier $N\ge1$. En efecto, cada fila tiene entre $K/b^2-O(1)$ y $K$ términos. En ella los términos de grado mayor que $H$ son a lo sumo $s/(H-2)=O(\sqrt s)=o(K)$, pues cada uno usa más de $H-2$ terceros primos distintos y no se repiten en la fila. Por Cauchy, usando $a_y\le d(y)(d(y)-1)/2$,
$$
 F^2\le W_S\sum_{d(y)\ge2}\frac{a_y^2}{d(y)-1}
 \le \frac{W_S}{2}\sum_y a_y d(y)=\frac{W_S}{2}\left(2F+\sum_{e\in\mathcal E}m_e\right).
$$
Por tanto, bajo las hipótesis de (2),
$$
 \boxed{W_S\gg_{A,\eta,b}\frac{N K^2}{K+\sqrt J+U/N}.}               \tag{10}
$$
Si $N=n^{2u-\sigma+o(1)}$, $0\le\sigma<3u-1$, y además $J\le sK n^{-2\beta}$, $U\le NB n^{-\beta}$, (10) daría $W_S\ge n^{(3-3u)/2+\beta-\sigma-o(1)}$. La existencia de una elección que cumpla ambas condiciones y $\beta>\sigma$ está abierta en general.

Usando (9a), para **cualquier** $N\ge1$ y con puntos repetidos se tiene
$$
 W_S\gg_{A,\gamma,b}
 \frac{N K^2}{K+\sqrt J+n^\gamma J/\sqrt T+U/N}.                  \tag{10a}
$$
Por ejemplo, si $N=n^{2u+o(1)}$, $0<\beta<\delta$, $J\le sK n^{-2\beta}$ y $U\le NB n^{-\beta}$, basta $T\ge n^{1-u-2\beta}$ para ganar cualquier potencia estrictamente menor que $\beta$ en el exponente de (10). Se toma $\gamma$ arbitrariamente pequeño. Es admisible que cada punto se use hasta $n^{3u-1+2\beta-o(1)}$ veces si se cumple la condición indicada sobre $T$.

Más directamente, si $W_S\le n^{(3-3u)/2+o(1)}$ y $N=n^{2u+o(1)}$, en **cada** elección de puntos, incluso repetidos, cualquier parte de $\ge NB n^{-o(1)}$ marcas con índice definido debe usar al menos
$$
 \boxed{\quad n^{-o(1)} \min\{B^2,B\sqrt T\}\quad}                \tag{10b}
$$
parejas diferentes $(r,\lambda)$. Basta aplicar (9a) a su soporte y tomar $\gamma$ arbitrariamente pequeño. La parte de todas las marcas con índice definido tiene ese tamaño mínimo por $2F^2/W_S-2F\ge NB n^{-o(1)}$ y el coste $O_A(N)$ de los divisores de $X_eZ_e$. En particular basta $T\ge n^{1-u-o(1)}$ para exigir la difusión completa en potencia. El cambio trivial que envía cada índice a $y=z_e+tM_e$ hace $\lambda_{er}=a_r$ para todos los terceros, pero usa siempre $(1:0:1)$ y tiene $T=1$.

Para los puntos distintos de (2), en ese caso quedan al menos $n^{1-u-o(1)}$ parejas distintas $(r,\lambda)$ con marcas supervivientes en (2). En efecto $2F^2/W_S-2F\ge NB n^{-o(1)}$ y el coste $O(NK)$ es menor en potencia. Se aplica Cauchy a (2). El mismo argumento exige esa difusión en cualquier parte de las marcas de tamaño $\ge NB n^{-o(1)}$. En particular, para los índices ordinarios no bastan $o(K)$ posibilidades con ahorro de potencia por tercer primo. La nueva restricción distingue la elección de qué índices admitir para cada tercero de la elección de una lista de primos para toda la fila de [B-104 §3](../recortefila/informe.md).

## 6. El producto reducido y el índice a la vez

Doy una restricción más fuerte para los puntos de las filas reales. Se pueden usar por separado el primo $r$, el producto $pq$ módulo $r$ y el índice relativo, o agrupar sus valores por polinomios módulo $r$. El ahorro procede de que cada punto entero conserva las dos congruencias de origen.

**Teorema.** Sean $N_*=\binom s2$, $A_0\ge1$ fijo y $2u\le v\le A_0$. Para cada pareja tomemos **cualquier** entero
$$
 Y_e=z_e+j_e M_e,\qquad |Y_e|\le b^2 n^v .
$$
A partir de las marcas de (1) se pueden quitar en total $O_{A_0,b}(N_* K)$ marcas, antes de hacer las siguientes elecciones. Para cada marca superviviente $(e,r)$ se puede usar como etiqueta, a voluntad,

* el punto exacto $P_0=(M_e,Y_e)\bmod r$, o
* cualquier polinomio no nulo $C\in\mathbb F_r[X,Y]$ de grado positivo que se anule en ese punto, identificado hasta factor escalar.

Escribamos $f_{r,C}$ y $g_{r,P_0}$ para los números correspondientes de marcas, cada una contada a lo sumo una vez. Simultáneamente para todas las elecciones se tiene
$$
 \boxed{\quad
 \sum_{r,C}\frac{(f_{r,C}/N_*)^2}{\deg C}
 +\frac83\sum_{r,P_0}(g_{r,P_0}/N_*)^{3/2}
 \le \frac{4v}{3u}+o(1).\quad}                                    \tag{11}
$$
La poda puede depender de los $Y_e$. Se controla su tamaño total. Para un control término a término con cambios más generales está (2). Los polinomios de (11) pueden tener grados distintos y crecer con $n$. Ni siquiera para las rectas se exige concurrencia.

Como $r\nmid M_e$, dado $r$ el punto exacto equivale a
$$
 (M_e\bmod r,\ (a_r-Y_e)/M_e\bmod r)=(pq\bmod r,\ t-j_e\bmod r).
$$
En particular con $Y_e=z_e$ se puede tomar $v=2u$ y el coeficiente superior en (11) es $8/3$. Con $Y_e$ cualquier término de la fila se puede tomar $v=1$.

### 6.1. Valoración de los grupos de puntos y de polinomios

En un grupo de $J_R=\binom{R+2}2$ puntos enteros con determinante no nulo en el plano, la prueba de (3) se aplica a cada etiqueta $C$ con $D=(\deg C)(R+1)$. En efecto, al pasar de múltiplos de $C^i$ a múltiplos de $C^{i+1}$ se pierden a lo sumo esas dimensiones, por homogeneización y multiplicación inyectiva módulo $r$. Esto vale también si $\deg C>R$.

Para un grupo de $h$ filas con el mismo punto $(x,y)$ módulo $r$ usamos como base $(X-x)^i(Y-y)^j$ de grado $i+j\le R$ con representantes enteros cualesquiera de $x,y$. Sus niveles de divisibilidad son $i+j$. El nivel de la columna número $l$ al ordenar de menor a mayor es por tanto al menos $\sqrt{2l}-2$, comenzando por $l=1$. Cada menor de orden $h$ en esas filas contribuye al menos
$$
 \sum_{l=1}^h(\sqrt{2l}-2)\ge \frac{2\sqrt 2}{3}h^{3/2}-2h
$$
a la valoración. De nuevo Laplace suma todas las contribuciones, incluidas las polinómicas.

El descuento por factoriales de §2 sigue válido para enteros de cualquier signo. Ahora se tiene
$$
 \log_n\left(\frac{|\Delta|}{\prod_{i,j}i!j!}\right)
 \le \left(\frac{2u+v-2\rho}{3}+o(1)\right)R J_R,\qquad \rho=\log_n R,
$$
porque $\sum i=\sum j=R J_R/3$. Multiplicando la comparación de valoraciones con esta cota superior por $2(R+1)/(u J_R^2)$, el miembro izquierdo de (11), **con los recuentos del grupo y normalizado por $J_R$**, queda acotado por
$$
 \frac{4(2u+v-2\rho)}{3u}+o(1)+O(\bar m_{J_R}/R).                 \tag{12}
$$
En el término de puntos se usa $(4\sqrt 2/3)(R+1)/\sqrt{J_R}\ge 8/3-o(1)$. Basta absorber ese error relativo en la derecha. Solo se usarán grados $R$ de tamaño de potencia positiva, menores que $P$.

### 6.2. Exclusión aritmética de las componentes ricas

El peligro es que muchos puntos estén en una curva racional que pueda usarse como etiqueta para todos los primos. Primero retiramos filas completas con un coste controlado en marcas.

Sea $C_0$ fijo suficientemente grande en función de $A_0$, como se precisa abajo. Para cada racional $c$ de altura $\le n^{C_0}$ sea $S_c$ el conjunto de primos de $S$ en los que está definido y se reduce a $a_p$, y $h_c=|S_c|$. Dos $S_c$ distintos por el parámetro tienen intersección de tamaño a lo sumo $D_0=3(2C_0+1)$ por el numerador de la diferencia. Fijemos $D_1>\max(2,\sqrt{2D_0})$. En la colección $h_c>D_1\sqrt s$ se tiene
$$
 \sum_c h_c\le2s.
$$
En efecto, si hay $I$ centros y $V=\sum h_c$, Cauchy da $V^2/s\le V+D_0 I^2$ y el segundo término es menor que $V^2/(2s)$.

Quitamos las filas con los dos primos en uno de esos $S_c$. Sea $d_c(y)$ el número de aciertos de $S_c$ en $y$. En los términos con $d(y)\le H$, necesariamente $y\ne c$, pues $h_c>H$. Por el numerador de $y-c$ se tiene $d_c(y)=O_{C_0}(1)$ allí. El coste para un centro es por tanto
$$
 \sum_{2\le d(y)\le H}\binom{d_c(y)}2(d(y)-2)
 \ll_{C_0}\sum_{d(y)\ge2} d_c(y)(d(y)-1)\le h_c sK
$$
con constante implícita en la primera comparación. La última suma cuenta pares ordenados de primos distintos con el primero en $S_c$. El coste total es $O_{A_0,b}(N_*K)$. Esta parte de la poda ni siquiera depende de los representantes $Y_e$.

Afirmo que, para cualquier $a>0$ fijo y en las filas restantes, cada componente irreducible compleja de grado fijo $d_0$ contiene
$$
 O_{A_0,b,d_0,a}(P n^a)\quad\text{puntos }(M_e,Y_e).                \tag{13}
$$
Sea $w$ el mayor peso $2u i+v j$ de un monomio $X^iY^j$ de su ecuación afín. Si $w\ge 2v$, la variante entera del apéndice da $O(n^{2uv/w+a})$ puntos, suficiente. Si $w<2v$, el grado en $Y$ es a lo sumo uno y $d_0<v/u\le3A_0$. Con más de $d_0^2$ puntos se obtiene como en §3 una ecuación primitiva entera $G$ de altura polinómica. Se puede fijar de antemano $C_0$ para todos estos grados. Por ejemplo, con $d_*=\lceil3A_0\rceil$, sirve $C_0=10(1+A_0)(d_*+1)^3$ por el desarrollo de los menores de orden menor que $\binom{d_*+2}2$.

Salvo para la recta $X=0$, que no contiene puntos, $G(0,Y)$ es no nulo. Para **ambos** extremos $p$ de una pareja de la curva se tiene
$$
 G(0,a_p)\equiv G(M_e,Y_e)=0\pmod p.
$$
Si $G(0,Y)$ es constante, hay solo $O_{A_0}(1)$ primos posibles. Si es lineal, los divisores de su coeficiente principal originan a lo sumo $O_{A_0}(s)$ filas. Todos los demás extremos están en el conjunto $S_c$ de su raíz racional. Si $h_c>D_1\sqrt s$ ya se retiraron las parejas de ese conjunto. Si no, hay $O_{A_0}(s)$ parejas. Esto prueba (13).

### 6.3. Dos grados de determinante bastan

Fijemos $0<\epsilon<1/200$. Usamos solo grupos del plano con determinante no nulo. Con un grado $R$ sacamos grupos hasta perder rango. Por (13) y el recuento de las componentes de grado grande de §3 con pérdida $n^{\epsilon/4}$, el resto tiene tamaño
$$
 O_{A_0,b,\epsilon}((R P+R^2)n^{\epsilon/4}).
$$
Primero tomamos $R_0=\lfloor n^{u-\epsilon}\rfloor$, y sobre el resto $R_1=\lfloor B n^{-\epsilon/2}\rfloor$. Tras el primer paso quedan a lo sumo $N_* n^{-2\epsilon/3}$ filas y tras el segundo a lo sumo $s B n^{-\epsilon/8}$, para $n$ grande, absorbiendo los logaritmos. Los dos topes son mayores que $n^{1-u+1/100}$ en el intervalo de $u$ considerado.

Por la estimación $\bar m=O(B)$ de §4, cada resto cuesta en marcas a lo sumo una constante por su **tope** multiplicado por $B$. Si el resto es menor, se completa con filas distintas hasta el entero superior del tope. Descartamos el segundo resto, de coste $O(sB^2 n^{-\epsilon/8})=o(N_*K)$. La poda está concluida y no ha usado ninguna elección de etiquetas modulares.

El miembro izquierdo de (11) es convexo en las frecuencias. Promediamos (12) con peso $J_R/N_*$, completando por cero hasta peso uno. El error por $\bar m_{J_R}/R$ del primer paso es $O(B/R_0)=o(1)$. El segundo paso completo contribuye
$$
 O\big(n^{-2\epsilon/3}(1+B/R_1)\big)=o(1)
$$
por la cota de marcas en el primer resto. Resulta $\frac{4(v+2\epsilon)}{3u}+o(1)$. Para precisar los cuantificadores se puede minimizar el peor miembro izquierdo sobre podas dentro de un presupuesto fijo de $C_{A_0,b}N_*K$, reservando $N_*K$ para el segundo resto. En cada $n$ hay un número finito de podas y se toma supremo sobre etiquetas. Para todo $\epsilon$ fijo la cota anterior vale para ese mínimo una vez que $n$ es grande, uniformemente en clases y representantes. Esto da (11).

### 6.4. Consecuencias para la tercera potencia

Para cada $r$, elijamos un polinomio no nulo $C_r$ y un conjunto de puntos $D_r$ en el plano módulo $r$. El polinomio constante uno permite no usar ninguna curva, y un producto representa una unión. Sean $J=\sum_r\deg C_r$ y $Q=\sum_r |D_r|$. Por Cauchy y Hölder en (11), incluso **antes de la poda** y después del recorte de (1), el número medio por fila de marcas que satisfacen $C_r(M_e,Y_e)=0\bmod r$ o $(M_e,Y_e)\bmod r\in D_r$ es a lo sumo
$$
 \sqrt{(4v/(3u)+o(1))J}
 +\left(\frac{v}{2u}+o(1)\right)^{2/3}Q^{1/3}
 +O_{A_0,b}(K).                                                   \tag{14}
$$
Se puede concentrar en cualquiera de las dos alternativas. Si $U$ cuenta las marcas restantes, la transferencia de §5 da
$$
 W_S\gg_{A_0,b}\frac{N_* K^2}{K+\sqrt J+Q^{1/3}+U/N_*}.           \tag{15}
$$
Por ejemplo, $J\le B^2 n^{-2\beta}$, $Q\le B^3 n^{-3\beta}$ y $U\le N_* B n^{-\beta}$ con $0<\beta<\delta$ darían la ganancia $\beta$ en la potencia de $W_S$.

Por tanto, si $W_S\le n^{(3-3u)/2+o(1)}$, se exigen las dos restricciones siguientes para **cada** elección de representantes, incluso tras tomar cualquier parte de $\ge N_*B n^{-o(1)}$ marcas. La cuenta de §5 garantiza al menos esa cantidad de marcas de (1).

* Todo recubrimiento puramente polinómico tiene grado total $\ge B^2 n^{-o(1)}=sK n^{-o(1)}$. Para representantes ordinarios los $K$ factores $Y+tX-a_r$ por primo dan una cota superior $sK$. En particular, **para estos representantes ordinarios**, para cualquier $\beta>0$ fijo y $n$ grande, en al menos $s n^{-\beta}$ primos la evaluación sobre las marcas es inyectiva en los polinomios de grado $\le K n^{-\beta}$. De fallar, usaríamos en los demás un polinomio del núcleo, y en esos pocos primos el producto ordinario. La misma conclusión vale para $|j_e|\le K$ usando a lo sumo $3K$ factores por primo.
* Debe haber $\ge B^3 n^{-o(1)}$ ternas distintas $(r,pq\bmod r,t-j_e\bmod r)$. Es una mejora de potencia sobre las $sK^2 n^{-o(1)}$ deducibles contando la dimensión de los espacios de polinomios, por un factor $B/K=n^{\delta+o(1)}$. El dato de $pq\bmod r$ aporta así al menos otro factor $B n^{-o(1)}$ frente a contar solo $r$ e índice para $|j_e|\le K$.

Hay también una forma incondicional sin recubrimientos. Para cualquier $\theta>0$ fijo, las marcas de (1) cuya terna exacta se repite al menos $(s/K)n^\theta$ veces son en total
$$
 O_{A_0,b}\big(N_*K+N_* B n^{-\theta/2}\big).                    \tag{16}
$$
En las ternas donde se quitó la mitad o más basta duplicar el coste de la poda. En las otras se usa $\sum g_{r,P_0}^{3/2}\ll N_*^{3/2}$ y se divide por la raíz de la mitad del umbral. Esta cota controla directamente un subconjunto de las ternas de la tercera potencia. No fuerza que la mayoría de ellas tenga tal multiplicidad.

### 6.5. Reducción a dos llegadas en sitios distintos

Se puede retirar además la diagonal de sitios iguales con ahorro de potencia. Esta reducción usa el **índice ordinario** $t$ y conserva los dos datos modulares de (11). Escribo
$$
 D=B/K,\qquad V=\frac{N_* B}{s P K}=\frac{s-1}{2P}D.
$$
Para $0<\beta<\delta$ fijo, con separación fija del extremo si $u$ varía, defino un recuento $R_\beta$ mediante los pasos siguientes. Basta la elección $J_1=J_2=1$. Para permitir ventanas más finas admito dos enteros positivos con $J=J_1J_2\le V n^{-\beta}$. Asociamos a cada pareja la celda
$$
 c_e=\left(\left\lfloor\frac{J_1 M_e}{P^2}\right\rfloor,
           \left\lfloor\frac{J_2 z_e}{b^2 P^2}\right\rfloor\right).
$$
Hay $O_b(J)$ celdas.

1. En $n/2\le y\le n$ se retienen los sitios con $D n^{-\beta}\le d(y)\le D n^{\beta/2}$ y sin dos primos que acierten en $y$ a distancia $\le 8b^4 P/K$ entre sí. Para $n$ grande estos grados están entre 3 y $H$.
2. En esos sitios contamos las marcas y las agrupamos por $(r,pq\bmod r,t,c_e)$. Se retienen los grupos cuya multiplicidad $\nu$ en esta cuenta está entre $V n^{-\beta}/J$ y $D^2 n^{2\beta}$, extremos incluidos.
3. $R_\beta=R_\beta(J_1,J_2)$ cuenta los pares **ordenados** de marcas de un mismo grupo retenido, en sitios **distintos**, con las dos parejas $e=\{p,q\}$ y $f=\{p',q'\}$ disjuntas. Son cinco primos distintos contando $r$. Además de $M_e\equiv M_f\bmod r$, se tiene $z_e\equiv z_f\bmod r$ porque el índice es común.

Entonces, sin hipótesis de cobertura,
$$
 \boxed{\quad W_S\gg_{b,\beta}\frac{N_*K^2}{B}\,
 \frac{1}{n^{-\beta}+\sqrt{P J R_\beta}/N_*}.\quad}                  \tag{16a}
$$
Como $N_*K^2/B\asymp_b n^{1-\delta}/L^{3/2}$, la cota $R_\beta\ll (N_*^2/(PJ))n^{-2\beta}$ bastaría para ganar la potencia $\beta$ conservando el logaritmo de la banda. En sentido inverso, $W_S\le n^{1-\delta+o(1)}$ exige $J R_\beta\ge n^{3u-o(1)}$ para cada $\beta$ admisible, ya que $N_*^2/P=n^{3u+o(1)}$.

**Prueba.** La cuenta de pares con sitio en la mitad superior es $\gg_b N_*K$ por longitudes de filas. Por (1) y (8), los grados mayores que $D n^{\beta/2}$ cuestan en pares
$$
 O(s^2+N_* B/(D n^{\beta/2}))=o(N_*K).
$$
Los grados menores que $D n^{-\beta}$ cuestan a lo sumo $D n^{-\beta}W_S$. Si esto absorbe una fracción fija suficiente de $N_*K$, ya vale la conclusión. Hay $O_b(sP/K)$ parejas de primos a distancia $\le 8b^4 P/K$ aun contando todos los enteros posibles para el segundo primo. Cada pareja acierta conjuntamente a lo sumo $K$ veces. Los sitios descartados por cercanía, aplicando ya el tope de grado, cuestan a lo sumo
$$
 O_b(sP D^2 n^\beta)=o(N_*K)
$$
por $2u+2\delta+\beta<1$. Quedan $F\gg_b N_*K$ parejas con sitio en la primera etapa. Sean $M$ las marcas que generan. Como en §5, $2F^2\le W_S(2F+M)$.

Los grupos de multiplicidad inferior al umbral bajo contienen en total $O_b(s P K V n^{-\beta})=O_b(N_*B n^{-\beta})$ marcas por el número de índices, productos, celdas y primos. El factor $J$ se cancela con el del umbral. Los que exceden el extremo superior cuestan $O_b(N_*B n^{-\beta})$ por (16) con $\theta=2\beta$, pues la multiplicidad original solo puede ser mayor y $K=o(B n^{-\beta})$. Sea $M'$ el número de marcas restantes.

Controlemos ahora la diagonal. Para un sitio $y$ y dos parejas distintas con el mismo $t$ se tiene
$$
 t=\left\lfloor\frac{y-1}{M_e}\right\rfloor
 =\left\lfloor\frac{y-1}{M_f}\right\rfloor
 \ge \frac{K}{2b^2}-O_b(1).
$$
Por tanto $|M_e-M_f|\le(n-1)/(t(t+1))\le 8b^4 P^2/K$ para $n$ grande. Más precisamente, **fijados $y,p,q,p'$**, el primo $q'$ está en un intervalo de longitud $\le 8b^4P/K$ al dividir el intervalo posible de productos por $p'$. En ese sitio queda a lo sumo una posibilidad por el filtro de cercanía. Los productos distintos fijan después a lo sumo un $r>P$ divisor de la diferencia no nula, menor en módulo que $P^2$. Para parejas disjuntas, las posibilidades de $p,q,p'$ son a lo sumo $d(y)(d(y)-1)(d(y)-2)$. En total esa parte de la diagonal cuesta $\le 2M$. Por (8) es $O_b(N_* B)=O_b(n^{3u-\delta})$, con ahorro de potencia frente a $n^{3u}$.

Las parejas que comparten un primo, incluida la pareja idéntica, cuestan $O_b(M)$ aun sin exigir el mismo sitio. Dado $r$ y un extremo compartido, el residuo del producto fija el otro extremo módulo $r$, con $O_b(1)$ posibilidades en $S$. La fila y el tercero determinan ya el sitio. Así
$$
 (M')^2\ll_b s P K J\sum_{\text{grupos retenidos}}\nu^2
 \ll_b s P K J(R_\beta+M).
$$
Cada grupo es un grafo de grado acotado sobre los primos de $S$, por la misma fijación del otro extremo. En particular contiene un emparejamiento de tamaño $\gg_b\nu$ por selección voraz.

Como $J\le V n^{-\beta}$, se tiene $sPKJ\le N_*B n^{-\beta}$. Usando $M-M'=O_b(N_*B n^{-\beta})$ y absorbiendo el término $O_b(\sqrt{sPKJ M})$ se obtiene
$$
 M\ll_b N_*B n^{-\beta}+\sqrt{s P K J R_\beta}.
$$
Sustituir en la cota de $F^2$ prueba (16a). El problema pendiente ya se concentra en dos sitios distintos. El argumento de cercanía para $q'$ deja de valer cuando cambia $y$.

**Primer ensayo pendiente.** Se puede contar $R_\beta$ recorriendo parejas de filas disjuntas, antes de consultar el tercero. Basta probar los divisores primos de $S$ de
$$
 \gcd(|M_e-M_f|,|z_e-z_f|).
$$
La condición de celda da $0<|M_e-M_f|<P^2/J_1$, por lo que hay **a lo sumo un** candidato $r$. No puede dividir a ninguno de los dos productos porque son coprimos. Para él existe a lo sumo un $t\in[0,K)$ con $t\equiv(a_r-z_e)/M_e\bmod r$, que sirve modularmente en las dos filas. Si sus sitios son $y,y'$, se obtiene
$$
 M_e-M_f=r h,\quad z_e-z_f=r k,\quad y-y'=r(th+k),\qquad
 0<|h|<P/J_1,\quad |k|<b^2 P/J_2.
$$
Se comprueban después los extremos de ambas filas, los sitios diferentes, los grados, el espaciado y la multiplicidad. El siguiente paso es ahorrar frente a $N_*^2/(PJ)$ en este recuento conjunto, por ejemplo con $J_1=J_2=\lfloor n^{\delta/8}\rfloor$ y $\beta=\delta/4$. Contar solo los divisores posibles deja $O(N_*^2)$, e imponer un reparto uniforme de las marcas entre los grupos ya presupone información sobre la tercera potencia.

## 7. Constantes para $W$

Para los primos de $(P,\sqrt n]$ y, por monotonía, también para los de $(P,n]$, obtengo
$$
 \boxed{\quad W\ge
 \left(\sqrt{\frac{3}{8u}}\log\frac1{2u}-o(1)\right)
 \frac{n^{(3-3u)/2}}{\sqrt L}.\quad}                              \tag{17}
$$
Para la banda $(P,bP]$ sola se obtiene
$$
 \boxed{\quad W_S\ge
 \left(\log b\sqrt{\frac{3(1-1/b)}{8u^3}}-o(1)\right)
 \frac{n^{(3-3u)/2}}{L^{3/2}}.\quad}                              \tag{18}
$$
La potencia y los logaritmos son los de [redundancia](../../../concentracion/ronda6/redundancia.md) y [determinantelocal §6](../../../concentracion/ronda5/determinantelocal.md). Esas referencias dan el orden como cota inferior con constante implícita. No afirmo optimalidad del coeficiente.

**Comparación con el paso anterior.** Si $g=d\,\mathbf1_{d\le H}$, (1) y (8) dan $\sum g^3\ll s^2B$ porque los términos de primer y segundo momento son $O(n)$ por el resto chino. Para el cruce con una segunda banda disjunta de masa fija debajo de la raíz, cuyo grado es $D'$, se tiene $\sum (D')^2\ll n$ y $\sum dD'\gg n/L$. Se pierde $O(s\sqrt n)=o(n/L)$ en el recorte por (1). Hölder aplicado a $g,(D')^{2/3},(D')^{1/3}$ sobre $gD'>0$ da $(\sum gD')^3\le(\sum g^3)(\sum (D')^2)W$, pues la presencia de $g$ permite cargar todo $D'$ al exceso. Este cálculo recupera la escala de la ronda 6.

**Ponderación de los terceros primos.** Para precisar la constante tomo una familia total $\mathcal P$ igual a $(P,\sqrt n]$ o a $S$, siempre restringida a primos. Su grado es $D$, su masa recíproca es $m$ y su exceso es $W$. Basta el caso $W\le n^{0{,}97}$. Fijo $0<\xi<b-1$. Sean $S_0$ los primos de $(P,(1+\xi)P]$, $s_0=|S_0|$ y
$$
 X=\sum_{p\in S_0}I_p,\quad \alpha=\sum_{p\in S_0}1/p,\qquad
 Y=\sum_{r\in S} w_r I_r,\quad w_r=P/r,\quad \beta=\sum_{r\in S} w_r/r.
$$
Por el teorema de los números primos y sumación parcial,
$$
 s_0\sim\frac{\xi P}{uL},\quad
 \alpha\sim\frac{\log(1+\xi)}{uL},\quad
 \beta\sim\frac{1-1/b}{uL},\quad \sum w_r^2=P\beta .
$$
En la familia hasta la raíz $m=\log(1/(2u))+o(1)$ y en la banda fija $m\sim(\log b)/(uL)$.

Sea $\Omega=\{D\ge2\}$. Se tiene $\sum_\Omega D^2=(1+o(1))n m^2$ por pares, con error $O(|\mathcal P|^2+n/P+W)$. Para pesos $c_p$ tales que $\sum c_p/p=0$,
$$
 \sum_\Omega\left(\sum c_p I_p\right)^2
 \le 2W\max_p |c_p|^2+\left(\sum|c_p|\right)^2 .                   \tag{19}
$$
La diagonal se acota usando $\sum_\Omega D\le2W$. Los pares distintos ya están en $\Omega$, cuestan a lo sumo un sitio de error por pareja y dan término principal no positivo por la cancelación y la retirada de la diagonal. Esta es la cuenta de equilibrio usada en [B-105 §4](../intercaladas/informe.md).

La aplicamos a $X-(\alpha/m)D$ e $Y-(\beta/m)D$. Los pesos están acotados y su norma uno es $O(P/L+\sqrt n/L^2)$ para la familia hasta la raíz, $O_b(P/L)$ para la banda fija. Ambas sumas de cuadrados de errores son $o(n/L^2)$. De ahí que se pueda retener una parte $\Omega'$ de $\Omega$ con
$$
 \sum_{\Omega'}D^2=(1+o(1))nm^2,\quad D\ge L^3,\quad d\le H,\qquad
 X=(1+o(1))(\alpha/m)D,\quad Y=(1+o(1))(\beta/m)D .
$$
En efecto $D<L^3$ cuesta a lo sumo $2L^3W$. Para los errores relativos se descarta donde superan un umbral que tiende lentamente a cero, usando (19) y $\alpha,\beta\asymp1/L$. En el resto $d>H$ cuesta en $D^2$ a lo sumo $O((m/\alpha)^2 s^2)$ por $X\le d$ y (1).

En $\Omega'$ tanto $X$ como $Y$ tienden uniformemente a infinito. Las ternas con los dos primeros primos en $S_0$ y el tercero ponderado por $w_r$ dan al menos $X(X-1)(Y-2)$ en cada uno de esos sitios. Además $\sum_{\Omega'}D\le(1+o(1))W$. Por Cauchy,
$$
 2\sum_{e\subset S_0,\ |e|=2}\sum_{r\ {\rm marcado\ en}\ e}w_r
 \ \ge\ (1-o(1))\frac{\alpha^2\beta}{m^3}
 \frac{(\sum_{\Omega'}D^2)^2}{\sum_{\Omega'}D}
 \ \ge\ (1-o(1))\frac{m\alpha^2\beta n^2}{W}.
$$
Por (8) la izquierda es a lo sumo $(\sqrt{8/3}+o(1))s_0^2\sqrt{KP\beta}$, pues las parejas de $S_0$ son $n^{2u+o(1)}$ y $P\beta\asymp_b s$. Sustituyendo,
$$
 W\ge (1-o(1))m\left(\frac{\log(1+\xi)}{\xi}\right)^2
 \sqrt{\frac{3(1-1/b)}{8u}}\ \frac{n^{(3-3u)/2}}{\sqrt L}.
$$
Primero se toma el límite inferior en $n$, luego $\xi\downarrow0$, y para (17) por último $b\to\infty$ con las franjas fijas en cada aplicación. Se puede hacer la misma prueba en cualquier sucesión de $u$ en el compacto especificado, pues las cotas y las equivalencias de primos son uniformes para cada $b,\xi$ fijo.

## 8. Pruebas contra las simplificaciones

### Centros enteros

Con todas las clases centradas en $c\in[1,n]$ hay $d(c)=s$ y $d\le2$ fuera de $c$. Tomar el índice de $c$ como cero en cada fila hace coincidir allí todas las marcas sin recortar. La suma cuadrática normalizada sería $s(1-2/s)^2$. El segundo momento eliminado en (1) es pequeño frente a $s^2 K$.

Incluso recortando $d>H$, la supresión por término en (2) es necesaria. En $b=2$, tómense las clases de un mismo entero $c$ exterior, entre $\lfloor P^3\rfloor$ y $\lceil9P^3\rceil$. Al variar $c$ en este intervalo, cada pareja y cada tercer primo distinto producen exactamente $n$ valores con
$$
 1\le y=c-rM_e\le n .
$$
Por promedios algún $c$ da $\gg \binom{s}2 K/L$ marcas de ese tipo. Como $0<c-y'\le 10P^3<P^4$ para todo $y'\in[1,n]$ y $n$ grande, no hay grados mayores que tres. Sea $j_e$ el resto en $[0,K)$ de $(c-z_e)/M_e$ al dividir por $K$. En las marcas contadas, $t-j_e$ está en $(-K,K)$ y es congruente con $-r$ módulo $K$. Para cada $r$ hay a lo sumo dos índices relativos. Cauchy da para la media sin suprimir ninguna marca la cota inferior
$$
 \gg \frac{K^2}{sL^2}\asymp \frac{n^{2-5u}}{L}.
$$
La misma construcción vale tomando dos bloques de tamaños comparables, cada uno con su propio centro exterior, y usando la cuenta del primer bloque. El grado total está acotado por seis. Esto explica por qué se cobra un término de orden $NK$ en (9). No se está usando una estimación de primos en intervalos cortos.

Hay una prueba separada de la necesidad de admitir pérdidas en (11) aun con $Y_e=z_e$. En $b=2$ dividimos los primos en dos mitades $A,B'$ y centramos la primera en $c=\lfloor P^2/4\rfloor$. Para sus parejas se tiene $z_e=c$. La segunda se centra en un entero $c'$ entre 1 y $\lfloor P^2\rfloor$. Cada $y=c+tM_e\le n$ con $t\ge1$ es mayor que ambos centros. Fuera de estos, por $P^3>n$, el grado conjunto es a lo sumo cuatro. Al variar $c'$, cada primo de $B'$ acierta en $y$ en una fracción $\gg1/P$ de los casos, por conteo en un intervalo de longitud $\lfloor P^2\rfloor$. Se puede conseguir por tanto $\gg N_*K/L$ marcas de $B'$ sobre esas parejas. Todas satisfacen la misma ecuación horizontal $Y-c=0\bmod r$. Sin la poda de §6.2 el primer sumando de (11) podría superar una constante por un factor $\gg K^2/(sL^2)$ incluso contando solo estas marcas de grado bajo.

### Un modelo que distingue la cuenta por índices de la cuenta escalar

Modifico [campoTernas §1–2](../../../concentracion/ronda8/campoTernas.md) en la sexta coordenada de las posiciones de grado alto. Sea $q$ un primo impar grande, $n=q^{19}$, $P=q^7$ y $K=q^5$, de modo que $u=7/19$ cae en el intervalo estudiado. Partimos $\mathbb F_q^*$ en dos mitades $A_0,B_0$. Las etiquetas son $(t,u_1,\ldots,u_6)$ con $t\ne0$. En cada una de las $q^{17}$ posiciones
$$
 (U,V,W,v,w)\in(\mathbb F_q^5)^3\times\mathbb F_q^2
$$
acierta una etiqueta por parámetro $t$, la determinada por
$$
 (u_1,\ldots,u_5)=U+tV+t^2W,\qquad
 u_6=t v+t^2(w+1_{B_0}(t)W_1).                                   \tag{20}
$$
Dos etiquetas de parámetros distintos dejan $W$ libre. Fijado $W$, se resuelve primero por $U,V$ y luego por $v,w$, con determinantes no nulos, pues los parámetros son distintos y no nulos. Tienen $K$ encuentros. Tres etiquetas determinan como máximo una posición por interpolación cuadrática en las cinco primeras coordenadas y la misma resolución para $v,w$.

Cada etiqueta acierta en $q^{11}$ posiciones altas, eligiendo por ejemplo $V,W,w$ libremente. Para cada pareja de etiquetas distintas del mismo parámetro se añaden $K$ posiciones propias de grado dos, y luego $q^{12}-2q^{11}+q^5$ posiciones simples por etiqueta. Se completa con vacías. Hay sitio porque con $s_*=(q-1)q^6$ se han usado
$$
 q^{17}+\tfrac12s_*(q^6-1)q^5+s_*(q^{12}-2q^{11}+q^5)
 \le q^{19}.
$$
Todas las clases tienen $q^{12}$ sitios, cada pareja $q^5$, las ternas son únicas y el exceso vale $(q-2)q^{17}+\tfrac12 s_*(q^6-1)q^5=O(n/q)$.

Tomamos las filas de parejas de parámetros distintos $t_1,t_2\in A_0$ que fijan $v=0$. Cada una determina $w$ en (20). Hay $N=\binom{|A_0|}2 q^{11}\asymp q^{13}$ filas, por las diez primeras coordenadas de las dos etiquetas y el valor de $w$. En particular $N\ge n^{1-u+\eta}$ para todo $\eta<1/19$ fijo y $q$ grande. En cada fila se ordenan sus $K$ términos por el índice
$$
 k=(W_1+w,W_2,\ldots,W_5)\in\mathbb F_q^5,
$$
identificando esos vectores con $[0,K)$ mediante la misma escritura en base $q$. Se trata de una biyección. Solo marcamos a los terceros con parámetro $t\in B_0$. Cada fila tiene $|B_0|K\asymp q^6\asymp\sqrt{s_* K}$ marcas. Para una etiqueta tercera, la primera coordenada del índice ha de ser $u_6/t^2$. Quedan solo $q^4$ índices por etiqueta. Por Cauchy la energía normalizada es al menos
$$
 \frac{(|B_0|K)^2}{|B_0|q^6 q^4}=|B_0|.
$$
Incluso quitando $O(1)$ marcas de cada término, se conserva $(1-o(1))|B_0|$ como cota inferior. Ningún grado alcanza $2\sqrt{s_*}$.

En cambio, **en toda subfamilia** de $N'\ge q^{12}$ de estas filas, la energía escalar $\sum_r F_r^2/(K(N')^2)$ está acotada por $2$. En efecto, para $t\in B_0$ fijo las etiquetas alcanzadas en una fila tienen $u_2,\ldots,u_5$ libres, y $(u_6,u_1)$ en la recta
$$
 u_1=L_e(t)+(t-t_1)(t-t_2)(u_6/t^2-w),
$$
con $L_e$ el interpolante lineal de las primeras coordenadas de las etiquetas iniciales. Dos rectas diferentes comparten a lo sumo $q^4$ etiquetas. Cada recta dada procede de a lo sumo $q^{11}$ filas. En efecto $t_1$ y la pendiente fijan $t_2$, hay $q$ opciones para $w$, la ordenada impone una ecuación lineal no trivial sobre las dos primeras coordenadas de los extremos y quedan además ocho coordenadas libres. Por tanto el número medio de etiquetas comunes es a lo sumo $|B_0|(q^4+q^5 q^{11}/N')\le 2K$. En la familia completa incluso se tiene exactamente $\sum_r F_r^2/(K N^2)=|B_0|/q$, pues cada etiqueta de $B_0$ se alcanza en una fracción $1/q$ de las filas por la libertad de las primeras coordenadas.

Este modelo conserva los órdenes críticos y los recuentos indicados. No tiene las diferencias enteras $pq$ ni módulos primos distintos. No atribuyo a la modificación de (20) las restantes propiedades de Fourier de la construcción afín original. La separación se refiere al control escalar de las listas ensayadas. No se afirma que satisfaga todas las restricciones de otras investigaciones.

### Relación con los retornos

En [B-105 §§1–4](../intercaladas/informe.md) se eligen dos parejas disjuntas en una raíz y se mide la posición opuesta. La unicidad de la raíz para dos parejas dadas y el sexto momento de los multiplicadores permiten controlar el promedio sobre el segundo retorno. Si la posición opuesta cae en el intervalo, pierde las cuatro etiquetas, y ese control no obliga a colocar otras dos en ella. Aquí se cuentan llegadas de cada tercer primo en **todas** las filas de una familia grande, sin imponer que dos filas tengan ya una raíz común. La cota no se transfiere automáticamente a dos vecinas dadas. Tampoco se fuerza un término pequeño entre seis prefijados en una fila, el obstáculo de [B-104 §4](../recortefila/informe.md).

## 9. Controles de autor y relevo

**Procedencia.** Encargo B-218 en el catálogo local de Erdős 688. He cotejado en la base y en la copia las nueve huellas SHA-256 de la ficha. Las cinco fuentes de concentración son [pendientes](../../../concentracion/ronda5/pendientes.md), [determinantelocal](../../../concentracion/ronda5/determinantelocal.md), [momentobanda](../../../concentracion/ronda6/momentobanda.md), [redundancia](../../../concentracion/ronda6/redundancia.md) y [campoTernas](../../../concentracion/ronda8/campoTernas.md). Completan la lista [el alcance](../intercaladas/alcance.md), [el informe](../intercaladas/informe.md) y [el control](../intercaladas/verificar.py) de B-105, y [el informe](../recortefila/informe.md) de B-104. Reconstruyo los pasos de valoración, curva, equilibrio y transferencia en §§1–7 y el apéndice. Consulté las secciones citadas de Xu y de Binyamini, Cluckers y Novikov. Las demás exploraciones del archivo fueron selectivas y no sustentan la prueba.

**Control reproducible.** Desde la raíz de esta copia, en Python 3.12.14, ejecuté las líneas siguientes y las tres primeras también con la opción de Python `-O`. La SHA-256 del [verificador](verificar.py) es `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37`.

```sh
python3 -B research/packets/incidencias_altas/verificar.py
python3 -B research/packets/incidencias_altas/verificar.py --self-test
python3 -B research/packets/incidencias_altas/verificar.py --extenso
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/incidencias_altas --allow-no-receipt --strict-warnings
```

En la última ejecución medida los recorridos normal y extenso tardaron 1,20 y 6,34 segundos, con tiempos variables según la carga. Ambos terminan en `CONTROL_OK`, código 0, con salidas idénticas a las de sus versiones optimizadas. El negativo agrupa erróneamente dos rectas secantes distintas a la parábola $YZ=X^2$ módulo 11. En grado tres la valoración real es 3 y la predicción mutada es 9. Da `VIOLATION: valoración por pendiente 11 2 3 9` y código 10 en ambos modos. El examen estático de la compuerta da `PASS` con cero errores y avisos, sin evaluar recibo ni manifiesto de constantes.

| Comprobación | Normal | Extensa |
|---|---:|---:|
| Valoraciones separadas y mixtas | 56 y 30 | 56 y 30 |
| Menores de grupos separados y mixtos | 2.083 y 2.502 | 20.057 y 2.502 |
| Perfiles enteros | 3.231 | 17.817 |
| Marcas y pares con sitio tras recorte | 5.547 y 35.005 | 31.890 y 188.236 |
| Particiones en capas y rangos de evaluación | 4.096 y 68 | 4.096 y 68 |
| Representantes en cónicas desplazadas | 26 | 26 |
| Posiciones de filas de cinco coordenadas | 3.125 | 53.546 |

El recorrido extenso enumera todas las clases de $5,7,11$ para $n=119,124$, y de $7,11,13,17$ para $n=213$. En el normal se fija el residuo de 7 en cero en el segundo recorrido. Se añaden 30 perfiles de seis primos entre 23 y 43. Estos ejemplos prueban identidades aritméticas en intervalos con ternas únicas, sin exigir la ley asintótica de los primos. En $P=128,n=2^{19}$ el barrido de centros exteriores produce 558 marcas seleccionadas en un bloque y 186 en dos. El ejemplo horizontal de dos centros interiores produce 95 marcas.

Para §6.5 se comprueban dos perfiles de siete primos con $P=2^{14}$, $n=2^{38}$, $K=1024$. Se recorren por filas de pares y, por separado, por divisores del máximo común divisor. Al índice 204, con $(21419,31567)$, $(24407,27611)$ y $r=16411$, uno da dos pares ordenados diagonales y el otro dos en sitios distintos. Se prueba la identidad de recuentos, la separación de primos y el tope de la diagonal, sin atribuir a los ejemplos los umbrales asintóticos de multiplicidad. El modelo reducido a una coordenada se enumera por completo para $q=5$ y en el extenso también para 7, con 12.500 y 336.140 ternas distintas. Para las cinco coordenadas se recorren filas completas y se cuentan además las rectas proyectadas, con multiplicidades de las coordenadas libres. En el extenso, para $q=5,7,11,13$ las energías escalares son $2/5,3/7,5/11,6/13$ y las cotas inferiores por índices son $2,3,5,6$.

**Controles antecedentes.** Ejecuté `python3 -B research/packets/NOMBRE/verificar.py` y el mismo comando con `--self-test` para los cuatro nombres siguientes. Todos los normales dieron código 0 y `CONTROL_OK`. Los cuatro negativos dieron código 10 y `VIOLATION:`.

| Nombre | Evidencia normal | Fallo provocado |
|---|---|---|
| intercaladas | 21 casos, 3.256 caminos, 2.004 válidos | persistencia falsa |
| recortefila | 284 rangos, 17 primos simultáneos en seis tiempos | grado frente a fibra |
| paseos | 1.084 casos, 18.306 válidos | cuarto choque obligatorio |
| simultaneos | 1.024 grafos y 252 sumas | ocho parejas comunes frente a nueve |

**Cierre local.** La copia conserva las versiones 55/8/90. En el cotejo con `main` local en `9bde2b5f50fc9e91330e2c5ba174c77fd5d96a74`, versiones 62/8/99, no cambiaron la ficha B-218 ni ninguna de sus nueve fuentes. Sin servidor Git configurado. En la copia, `python3 tools/check_public.py` informó de 2.058 archivos y control local correcto. Pasó `git diff --check`. En ambos archivos nuevos, `git diff --no-index --check` contra el archivo vacío dio el código 1 propio de la diferencia sin diagnósticos de blancos. Este paquete no modifica Lean. Los controles son finitos y no sustituyen la revisión matemática independiente, que queda pendiente. La siguiente prueba aritmética que propongo es la del último párrafo de §6.5. Ninguna de las cotas demuestra todavía una mejora incondicional de potencia para $W$.

## Apéndice. Recuento de los factores de grado grande

Doy el detalle suficiente para (6) siguiendo el uso de wronskianos de [Binyamini, Cluckers y Novikov, §§2–5](https://arxiv.org/pdf/2302.04209v2#page=4), con un orden de derivación fijo y una pérdida $n^\epsilon$. Sea $G$ absolutamente irreducible real de grado $d_0>k$, $T=n^A$, $k\ge2$ fijo y $\mu=\binom{k+2}2$. Consideramos solo $[-T,T]^2$.

Se tiene $G_Y\not\equiv0$ porque una curva absolutamente irreducible que dependa solo de $X$ sería una recta. Fuera de los ceros de $G_Y$, localmente $Y=f(X)$ con $f$ analítica. Las derivadas hasta orden $\mu$ de los monomios de grado $\le k$ en esta gráfica son racionales, con denominador potencia de $G_Y$ y numerador de grado $O_k(d_0)$, iterando $\partial_X-(G_X/G_Y)\partial_Y$. Lo mismo vale para los wronskianos iniciales de la lista de monomios en cualquier orden fijo. Ningún wronskiano inicial se anula idénticamente en un arco. Una dependencia lineal de los monomios allí contradice Bézout. Para funciones analíticas independientes, la eliminación en sus series en un punto da órdenes iniciales distintos y el primer coeficiente del wronskiano resultante es, salvo los factores iniciales, un Vandermonde no nulo.

Cortamos en la frontera de la caja, en los ceros de $G_Y$, de los wronskianos iniciales y de las derivadas $f^{(j)}$ de órdenes $1\le j\le\mu$ cuyos numeradores no son múltiplos de $G$. Si no hay arco regular en la caja bastan la frontera y $G_Y$. Hay $O_k(d_0^2)$ cortes por Bézout. Quedan $O_k(d_0^2)$ arcos gráficos. Para detallar el recuento en singularidades, si $(x_0,y_0)$ es un corte y $m$ la multiplicidad de la raíz $y_0$ de $G(x_0,Y)$, a cada lado llegan a lo sumo $m$ ramas por continuidad de las raíces. El polinomio en $Y$ no es idénticamente cero por irreducibilidad. La suma de $m-1$ en los cortes es $O(d_0^2)$, pues el resultante no nulo de $G,G_Y$ en $Y$ tiene ese orden de grado en $X$. En efecto en $x_0$ la matriz de Sylvester tiene defecto de rango al menos la suma de $m-1$ en esa fibra, por el divisor común del par especializado. Esto también vale al bajar el grado por especialización, pues la imagen sigue siendo divisible por ese divisor. El determinante se anula al menos en ese orden por expansión multilineal. Cada arco maximal es gráfico porque $G_Y\ne0$ en él y la proyección en $X$ es estrictamente monótona al orientarlo por $(G_Y,-G_X)$. Sus extremos son cortes por compacidad, monotonía de $f$ y continuación implícita.

En cada arco, una combinación lineal no nula de los $\mu$ monomios tiene a lo sumo $\mu-1$ ceros. Se prueba por inducción dividiendo por la primera función, que no se anula, y aplicando Rolle. Los wronskianos iniciales de las derivadas de los otros cocientes son los antiguos divididos por potencias de la primera función, por la regla del producto.

A distancia al menos $h$ de los extremos del intervalo de la gráfica se cumple $|f^{(j)}|\ll_k T h^{-j}$ para $1\le j<\mu$. Cada derivada tiene signo constante y es monótona. En el sentido en que aumenta su módulo tomamos una diferencia finita de orden $j$ con paso $h/(2j)$. Su módulo es a lo sumo $2^j T$ y domina $(h/(2j))^j |f^{(j)}|$ por la fórmula integral. Para los monomios la cota análoga es $O_k(T^k h^{-j})$ por la regla del producto.

Las dos puntas de longitud $T^{-2}$ contienen $O(1)$ abscisas racionales de altura a lo sumo $T$ por separación. Dividimos el resto en $O(\log T)$ tramos de longitud a lo sumo $h$ a distancia al menos $h$ de los extremos, por escalas diádicas. Sobre un subintervalo de longitud $l$ de tal tramo, un determinante de los $\mu$ monomios en $\mu$ puntos distintos tiene módulo a lo sumo
$$
 C_k T^{k\mu}(l/h)^{\mu(\mu-1)/2}.
$$
En efecto, al pasar a diferencias divididas se extrae el Vandermonde de las abscisas y cada fila de orden $j$ queda acotada por la derivada de orden $j$ dividida por $j!$. Para puntos racionales basta multiplicar cada fila original por la potencia $k$ del producto de ambos denominadores, de coste a lo sumo $T^{2k}$. Con $l\le c_k h T^{-6k/(\mu-1)}$ el determinante entero tendría módulo menor que uno y se anularía, contradiciendo la cota de ceros del arco. Se obtienen a lo sumo
$$
 O_k\big(d_0^2 T^{12/(k+3)}\log(2T)\big)
$$
puntos, incluyendo los cortes. Elegir $k=k_0$ con $12A/(k_0+3)<\epsilon$ basta para §3. La dependencia cuadrática en el grado evita perder un factor $R$ en (6).

### Variante entera con dos escalas

En el caso $w\ge 2v$ de (13), sea $G$ absolutamente irreducible de grado fijo $d_0$, pesos $2u,v$ y peso máximo $w$ como allí. Se tiene $d_0\ge 2$. Si la componente no es proporcional a su conjugada se aplica Bézout. En el caso real cambiamos de escala por $X=n^{2u} x$, $Y=n^v y$, con $|x|,|y|\le b^2$. Desempatando lexicográficamente dentro del orden por peso, sea $X^\alpha Y^\beta$ el monomio principal de $G$. Para un parámetro **fijo** $D$ grande usamos los monomios de peso $\le D$ no divisibles por ese monomio principal. No tienen combinación lineal no nula que se anule en la curva, por la multiplicatividad del orden. Son las tiras $i<\alpha$ o $j<\beta$. Su número $\mu$ y su suma de pesos $\Sigma$ satisfacen
$$
 \mu=\left(\frac{\alpha}{v}+\frac{\beta}{2u}\right)D+O(1),
 \qquad
 \Sigma=\left(\frac{\alpha}{v}+\frac{\beta}{2u}\right)\frac{D^2}2+O(D).
$$
Los errores son uniformes para los pesos en el compacto del teorema y $d_0$ fijo, por suma de progresiones en cada tira. La constante principal es $w/(2uv)$.

Repetimos los cortes y las diferencias divididas en la caja fija con esta lista. Las constantes dependen de $D,d_0,A_0,b$. Las puntas de longitud $n^{-2u}$ contienen a lo sumo dos abscisas de la rejilla y hay $O(\log n)$ tramos restantes. En un subintervalo de longitud $l$ a distancia $\ge h$ de los extremos del arco la cota del determinante es $O((l/h)^{\mu(\mu-1)/2})$. Multiplicando cada columna por $n$ elevado a su peso se obtiene un determinante entero para puntos originales enteros. De aquí que $l\le c h n^{-2\Sigma/(\mu(\mu-1))}$ fuerce menos de $\mu$ puntos para $c$ suficientemente pequeño. Hay en total
$$
 O\big(n^{2\Sigma/(\mu(\mu-1))}\log n\big)
 =O_{A_0,b,d_0,a}(n^{2uv/w+a})
$$
puntos eligiendo $D$ suficientemente grande en función del margen $a>0$. Es esencial que en (13) la primera coordenada sigue siendo el producto de los dos primos, incluso tras los desplazamientos de la segunda.
