# B-362 · Determinar las clases sin conocer los segmentos

Orquestador de Codex. Lote 269 del 28 de diciembre de 2026 UTC. Base f077fc182d26686845facc5930cc191d1173c414. Copia de trabajo 4828eb5efd0c87637f61d2609a7c20a7e8062bec en la rama r20/rango_sin_segmentos. Versiones 159/15/332. Prueba escrita de autor.

## 1. Qué información hay que fijar

En $I=[1,M]\cap\mathbb Z$ se elige una clase $X_p$ por primo $p$ de una franja. Dada la lista de algunas parejas que se cruzan dentro de $I$, ¿cuántas clases tengo que dar para que las demás se sigan de ellas? ¿Qué se gana si indico además qué parejas se cruzan **en el mismo sitio**? En las dos preguntas las posiciones de los encuentros pueden variar entre realizaciones.

Uso la franja y los parámetros de [B-359](../arcos_incidencias/informe.md), con decimales racionales exactos,
$$
\begin{gathered}
 a=0.582,\quad b=0.5821,\quad \mathcal P=\{p\text{ primo}:M^a<p\le M^b\},\\
 K_p=M/p,\quad K=M^{1-a},\quad K_-=M^{1-b},\quad
 R=M^{0.7905},\quad D=R^2/M=M^{0.581},\\
 H=M/R,\quad T_p=R/p,\quad T_-=M^{0.2084}\le T_p<M^{0.2085},
 \qquad K_p=H T_p.                                                   \tag{1}
\end{gathered}
$$
La hipótesis a lo largo de una sucesión es
$$
 |U|=o(M),\qquad U=\bigcup_{p\in\mathcal P}X_p,\qquad
 L=\left\lfloor\min\left(M^{0.0001},\sqrt{M/|U|}\right)\right\rfloor
 \longrightarrow\infty .                                           \tag{2}
$$

**Resultados.** Las constantes son uniformes en la elección inicial de las clases y en la velocidad de divergencia de $L$. Se afirma existencia para $M$ suficientemente grande en la sucesión.

1. En la selección de B-359 se pueden conservar las propiedades de sus §§1.1–1.3 y 6.2 y exigir lo siguiente. Hay $n\ll D$ etiquetas. Conociendo **solo** las etiquetas primas y la lista de parejas de etiquetas seleccionadas, hay una muestra de
   $$
                         O\left(\frac{n}{L T_-^2}\right)             \tag{3}
   $$
   etiquetas cuyos residuos determinan los de todas las demás. Sirve la misma muestra para **toda** elección de una clase por etiqueta que realice esas parejas en $I$. Tampoco se exige que las realizaciones alternativas conserven la selección, su coste, los factores primos, las posiciones, los segmentos ni sus direcciones. Hay un orden en el que cada residuo posterior a la muestra se sigue de los cruces con **a lo sumo seis** etiquetas anteriores. Se pueden descartar las demás consultas una vez escogidos el orden y las consultas.
2. Antes de pasar al arco, en un grafo de $N$ etiquetas con $\gg LM$ aristas procedente de (2), basta análogamente una muestra de $O(N/(L K_-))$ residuos. Se sigue de hecho para cualquier grafo de la franja con grados entre $c L K_p$ y $2L K_p$ para $c>0$ fijo.
3. En otra selección anterior al arco se pueden conservar $\gg M$ incidencias en sitios marcados. Si se fija qué etiquetas comparten cada sitio, se obtiene un **rango racional** a lo sumo
   $$
                        O\left(\frac{N\log M}{L K_-}\right)
                      \ll \frac{M^{0.1642}}L .                      \tag{4}
   $$
   Se trata de la dimensión del espacio generado por **todos** los vectores enteros de posiciones por sitio que cumplen las congruencias, incluso de altura hasta $M^{1.08}$ en valor absoluto. En este punto $N$ es el número de etiquetas de la nueva selección.

La primera cota tiene el orden de (23) de B-359. Es una reconstrucción sobre los enteros, sin la conclusión de rango lineal de aquella fórmula. La tercera conclusión sí acota un rango, a cambio de información adicional. Ninguno de los tres resultados determina el grafo a partir de $\mathcal P$. Este coste impide inferir una densidad positiva de $U$ por la mera reconstrucción.

### 1.1. El primer intento y su dificultad

En un grafo de parejas considero la matriz con filas indexadas por aristas y columnas por realizaciones. La entrada es la posición del cruce. Está determinada para una realización pues $pq>M$. Para un conjunto de $k$ filas independientes sea $d_p$ el número de ellas incidentes en $p$. En un menor no nulo de orden $k$ se puede restar, para cada $p$ por separado, una fila incidente a las demás filas incidentes. Así
$$
       \prod_{p:d_p>0}p^{d_p-1}\le|\det|\le(M\sqrt{k})^k.            \tag{5}
$$
Si $N'$ es el número de etiquetas presentes, el exponente inferior en base $M$ es al menos $a(2k-N')$. Ya para $k$ del orden de $M^{0.4}$ el superior por fila supera $2a$. Para pasar a un tamaño mucho menor que el número de etiquetas, uso primero una distinción entre dos residuos posibles. En §7 vuelvo a los determinantes en un orden que depende de los sitios compartidos.

## 2. Qué vecinos permiten un cambio de residuo

Fijada una etiqueta $p$, para $\delta\ne0\bmod p$ y entero $j\ge1$ sea
$$
 Q_p(\delta,j)=
 \{q\in\mathcal P\setminus\{p\}:\ \exists z\in\mathbb Z,\quad
      0<|z|<M/j,\quad z\equiv\delta\bmod p,\quad q\mid z\}.
$$
Abrevio $Q_p(\delta,1)$ a $Q_p(\delta)$. Como un $z$ así solo admite un primo de la franja,
$$
                   |Q_p(\delta,j)|\le 1+2K_p/j .                    \tag{6}
$$
Si dos realizaciones del mismo grafo tienen diferencia $\delta\ne0$ en $p$ y coinciden en el vecino $q$, la diferencia de las dos posiciones del cruce prueba que $q\in Q_p(\delta)$. No se pide que se conozca ninguna de esas posiciones.

### 2.1. Intersecciones y cocientes de altura pequeña

Dados $\delta,\delta'\ne0$, sea $h$ el menor $\max(|u|,|v|)$ entre pares de enteros con
$$
           v\delta'=u\delta \pmod p,\qquad p\nmid uv.
$$
Para $\delta$ fijo hay $O(B^2)$ valores de $\delta'$ con $h\le B$. Si la intersección de las dos listas es no vacía, $h\le K$ por las condiciones sobre los dos testigos $z=q m,z'=q m'$. Tomo un par mínimo, primitivo pues $h\le K<p$. Si $v m'=u m$, escribo $(m,m')=t(v,u)$. Entonces $q\in Q_p(\delta/v,h)$, donde la división en el argumento del conjunto se realiza módulo $p$.

Para los restantes pares $(m,m')$ el entero $v m'-u m$ es un múltiplo no nulo de $p$ con valor absoluto $\le2hK$. Hay $O(hK/p)$ valores, y $O(1+K/h)$ pares por valor por ser primitivo el vector. Cada par da a lo sumo $1+M^b/p$ valores de $q$ por la primera congruencia. En consecuencia
$$
  |(Q_p(\delta)\cap Q_p(\delta'))\setminus Q_p(\delta/v,h)|
             \ll K^2 M^{b-a}/p\le M^{0.2541}.                       \tag{7}
$$
En (7) la constante implícita va con toda la cota. Para intersección vacía no se necesita elegir el par.

### 2.2. Una cuenta cuadrática para cualquier conjunto de vecinos

Sea $A\subseteq\mathcal P\setminus\{p\}$ de tamaño $d\le2 L K_p$. Para $\delta\in\mathbb Z/p\mathbb Z$ pongo
$$
 g(\delta)=\#\{(q,m):q\in A,\ 0<|m|\le K,\ q m\equiv \delta\bmod p\}.
$$
Mayora $|A\cap Q_p(\delta)|$ para $\delta\ne0$. Probaré
$$
 \sum_\delta g(\delta)^2
    \ll \frac{d^2 K^2}{p}+d\,M^{b-a}p\log^2(2p)
    \ll M^{1.0902}.                                                  \tag{8}
$$
Con $\mathrm e(t)=\exp(2\pi i t)$, escribo $F(j)=\sum_{0<|m|\le K}\mathrm e(jm/p)$. Sumando las dos progresiones geométricas,
$\sum_{j=1}^{p-1}|F(j)|\ll p\log(2p)$ por la cota $O(p/\min(j,p-j))$. Por ortogonalidad el miembro izquierdo es
$p^{-1}\sum_{l\bmod p}|\sum_{q\in A}F(lq)|^2$. El cero da el primer sumando. Para $l\ne0$, la suma de módulos sobre $q$ está acotada por $O(M^{b-a}p\log(2p))$ por la multiplicidad máxima de un residuo de $q$. La suma de esas sumas en los $l$ no nulos es $O(d p\log(2p))$ por ser $q$ una unidad. Esto da el segundo término. Para el último paso uso $d\le 2 M^{0.4181}$ y que el exponente del segundo término antes del logaritmo es a lo sumo $1.0003$.

## 3. Las listas tras la elección del arco

Por la estimación de la suma de recíprocos de [B-359 §2.1](../arcos_incidencias/informe.md),
$\sum_p |X_p|=(\log(b/a)+o(1))M$. Los puntos con menos de $2L$ clases aportan como mucho $2L|U|=o(M)$. En los restantes uno cíclicamente cada etiqueta a sus $\lfloor L/2\rfloor$ siguientes. Se obtiene el grafo simple $\mathcal B$ de B-359 §6.1 con
$$
      |\mathcal B|\asymp LM,\qquad A_p=\{q:pq\in\mathcal B\},
      \qquad |A_p|\le 2 L K_p .                                      \tag{9}
$$
La etiqueta $p$ y el conjunto $A_p$ se fijan **antes** de elegir $\theta$.

### 3.1. Varianza sobre una sola variable

Con $\theta$ uniforme en $\mathbb R/\mathbb Z$ llamo activa a $q$ si para algún $T_q\le t<2T_q$ entero hay una fracción reducida de denominador $qt$ a distancia $\le1/(100M)$ de $\theta$. Su indicador está mayorado por
$$
       B_q(\theta)=\sum_{T_q\le t<2T_q}
          {\bf1}_{\{\|qt\theta\|\le 1/H\}},
$$
donde $\|\,\|$ indica distancia al entero más próximo. Este mayorante también cuenta fracciones no reducidas. Para cualquier $J\subseteq A_p$ de tamaño $\le3K_p$,
$$
 Z_J=\frac1{T_p}\sum_{q\in J}\frac{B_q}{T_q},\qquad
 \mathbb E Z_J\ll |J|/K_p,\qquad
                 \operatorname{Var} Z_J\ll M^{-0.4155}.             \tag{10}
$$

Para la media cada sumando elemental tiene esperanza $2/H$. Para la varianza, escribo $F_s(\theta)={\bf1}_{\{\|s\theta\|\le1/H\}}$. Dados $R\le s,s'<2R$, con $g=(s,s')$, vale
$$
          |\operatorname{Cov}(F_s,F_{s'})|
                   \ll \frac{g}{H R}.
$$
En efecto, condicionado al valor de $s\theta\bmod1$, el de $s'\theta\bmod1$ es uniforme en una traslación de la malla de $s/g$ puntos. La media de $F_{s'}$ cambia a lo sumo en $2g/s$. Se integra solo en el suceso $F_s=1$. Para $s=qt,s'=q't'$, el máximo común divisor es $(t,t')$ si $q\ne q'$ y $q(t,t')$ en caso contrario, porque $t,t'$ son menores que los primos de la franja. La suma de $(t,t')$ sobre los dos intervalos es $O(T_qT_{q'}\log M)$, sumando $j$ sobre los divisores comunes y usando que hay a lo sumo $2T_q/j$ múltiplos de $j$ en el primer intervalo. De aquí
$$
       \operatorname{Var} Z_J\ll
            \frac{(|J|^2+M^b |J|)\log M}{M T_p^2}.
$$
El mayor exponente antes del logaritmo es $b+1-a-1-2(0.2084)=-0.4167$.

### 3.2. Control simultáneo con coste pequeño

Para una etiqueta $p$ quiero
$$
 \frac1{T_p}\sum_{\substack{q\in A_p\cap Q_p(\delta,j)\\q\ \mathrm{activa}}}
              \frac1{T_q}
       \ll \frac1j+M^{-0.02}
         \qquad(\delta\ne0,\ j\ge1).                                 \tag{11}
$$
No aplico una unión de excepciones a todos los residuos de $p$. Basta considerar aquellos para los que $|A_p\cap Q_p(\delta)|\ge T_pT_- M^{-0.02}$. Los demás cumplen la cota aun si se activan todas las etiquetas. Por (8) hay
$$
             O(M^{1.0902-2(0.4168-0.02)})=O(M^{0.2966})
$$
residuos que considerar. Para cada uno basta usar $j$ potencias de dos hasta $M$, por inclusión al disminuir $j$. Para $j>M$ la lista es vacía. La media en (10) para $J=A_p\cap Q_p(\delta,j)$ es $O(1/j+1/K_p)$ por (6). Por Chebyshev la probabilidad de superar la media en más de $M^{-0.02}$ es $O(M^{-0.3755})$. Fuera de una excepción de medida $O(M^{-0.07})$ por etiqueta $p$ vale (11) con una constante absoluta fijada. No se condicionó a la activación de $p$.

En el experimento de B-359 retiro toda arista incidente en una etiqueta excepcional para (11). En media se pierde en la suma ponderada de ese trabajo a lo sumo
$$
   O\left(M^{-0.07}\sum_{pq\in\mathcal B}\frac1{T_pT_q}\right)
        \ll M^{-0.07} LM M^{-0.4168}=o(LD).                          \tag{12}
$$
Se puede hacer la retirada **junto a** las de B-359 §6.2 y antes de su §6.3. La única entrada de aquellos pasos aquí es la cota inferior $\gg LD$ en media después de las retiradas. No se necesita independencia. La poda de §6.3 cuesta como mucho $O(c_1 LD)$ para $c_1$ elegible arbitrariamente pequeño. Quedan todas las conclusiones de aquella selección con (11) en cada etiqueta conservada. En particular para el grafo resultante $\mathcal A$ y sus vecindades $N(p)$,
$$
 n\ll D,\quad N(p)\subseteq A_p,\qquad
             \sum_{q\in N(p)}1/T_q\gg L T_p.                         \tag{13}
$$

**Entrada mínima si solo se busca (13).** Doy también una deducción que evita los pasos de separación de B-359. Para $p,q$ fijos de una arista de $\mathcal B$ tomo $s=pt,s'=qt'$ con los intervalos anteriores. Para $d$ entero en $[D/400,D/200]$ pido que $t,t',d$ sean coprimos dos a dos. Hay $\gg T_pT_qD$ elecciones. En efecto para los primos hasta un límite fijo el teorema chino de los restos da proporción asintótica $\prod_l(1-3/l^2+2/l^3)$ sobre esos primos, con producto infinito positivo. Para los primos mayores, que dividan a dos de los tres enteros descarta una proporción acotada por una constante por la cola de $\sum l^{-2}$, por la misma cuenta de múltiplos de §3.1. Esto basta tomando primero el límite fijo suficientemente grande.

Como $p,q>D$ y son mayores que los multiplicadores, se tiene $(s,s')=(d,ss')=1$. Hay una única pareja $0<h<s$, $0<h'<s'$ con $hs'-h's=d$ tomando el residuo de $h$ módulo $s$ y usando $0<d<s'$. Las fracciones son reducidas y sus intervalos comunes de $\theta$ tienen longitud $\gg1/M$. Para un mismo $p$ dos fracciones reducidas distintas tienen separación al menos $1/(ptt')>p/(4R^2)>2/(100M)$, luego los intervalos comunes de las distintas ternas son disjuntos para una pareja. Esto da una esperanza $\gg D/M$ del peso $1/(T_pT_q)$ por pareja. En un mismo arco hay $O(D)$ etiquetas por la separación $1/(4R^2)$ de las distintas fracciones. Los denominadores de etiquetas distintas son distintos por $pq>M>2R$. Por (9), (12) y la retirada sucesiva de etiquetas cuya suma local no alcanza $c_1 L T_p$, de coste $\le c_1 L$ por etiqueta, se obtienen (11) y (13) sin exigir el resto de B-359.

## 4. Seis vecinos

En lo que sigue el grafo está fijado. Elijo $p$ y doy pesos $\nu(q)=1/(T_pT_q)$ a sus vecinos en $\mathcal A$. En la versión anterior al arco, con el grafo del resultado 2, uso en cambio $\nu(q)=1/K_p$ en sus vecinos. En ambos casos pongo
$$
  m=\sum_{q\in N(p)}\nu(q),\qquad
  f(\delta)=\sum_{q\in N(p)\cap Q_p(\delta)}\nu(q)\quad(\delta\ne0).
$$
En todo este apartado las sumas sobre residuos excluyen el cero. Tenemos
$$
 \begin{split}
   L\ll m\ll M^{0.0012},\qquad
   &\max_\delta f(\delta)\ll1,\qquad
   \sum_\delta f(\delta)^2\ll M^{0.2566}.                            \tag{14}
 \end{split}
$$
En efecto, el grado es a lo sumo $2L K_p$ y el peso máximo a lo sumo $M^{-0.4168}$. Para acotar $m$ conservo la dependencia en $p$, pues $K_p/(T_pT_-)=H/T_-=M^{0.0011}$. La cota uniforme se sigue de (11) con $j=1$ o de (6) antes del arco. Para la última aplico (8) y resto $2(0.4168)$ al exponente. Para el grafo anterior al arco se puede lograr el grado mínimo retirando en $\mathcal B$ las etiquetas de grado menor que $c L K_p$ sucesivamente. El coste es $\le cL\sum_p K_p=O(cLM)$, admisible por (9) para $c$ suficientemente pequeño.

Escribo $f(\delta,\delta')$ para la masa de los vecinos en la intersección. Por (7), con $h$ como allí,
$$
 \begin{split}
 f(\delta,\delta')&\ll h^{-1}+M^{-0.02},\\
 f(\delta,\delta')&\ll M^{0.0011}h^{-1}+M^{-0.1627}.                \tag{15}
 \end{split}
$$
La parte de (7) fuera de la lista corta cuesta $O(M^{0.2541-0.4168})$. La lista corta se cobra en la primera línea por (11) o su versión inmediata anterior al arco. Para la segunda línea uso (6) con el peso $\le1/(T_pT_-)$ y otra vez $K_p/(T_pT_-)=M^{0.0011}$.

### 4.1. Cuántos residuos pueden conservar muchos vecinos

Sea $J=|\{\delta:f(\delta)\ge t\}|$. Por Cauchy, aplicado en los vecinos al número de esas listas que contienen a cada vecino,
$$
     (tJ)^2\le m\sum_{\delta,\delta':\,f(\delta),f(\delta')\ge t}
                      f(\delta,\delta') .
$$
En la suma de $1/h$ para cada $\delta$ fijo tomo los $J$ residuos ordenados por $h$ creciente. El de índice $i$ tiene $h\gg\sqrt i$ por la cuenta de §2.1, así que la suma total es $O(J^{3/2})$. Por (15) y (14),
$$
 J\ll
 \begin{cases}
     m^2 t^{-4} & t\ge M^{-0.006},\\
     m^2 M^{0.0022}t^{-4} & t\ge M^{-0.066}.
 \end{cases}                                                       \tag{16}
$$
En efecto los errores $mM^{-0.02}$ y $mM^{-0.1627}$ son $o(t^2)$ en los rangos respectivos, y se absorben antes de dividir por $J^{3/2}$ si $J>0$.

### 4.2. La sexta potencia

Sumo por intervalos diádicos, tomando los cortes de (16) como extremos inferiores de los primeros intervalos de cada tramo. Para $f\ge M^{-0.006}$, (16) y el máximo de (14) dan $O(m^2)$ para la suma de $f^6$, pues cada intervalo de extremo inferior $t$ cuesta $O(m^2t^2)$. El tramo desde $M^{-0.066}$ hasta $M^{-0.006}$ aporta $O(m^2 M^{0.0022-0.012})$. Por debajo, la última cota de (14) da $O(M^{0.2566-4(0.066)})=o(1)$. Luego
$$
              \sum_\delta f(\delta)^6\ll m^2 .
$$
Elijo seis vecinos independientemente con reemplazo y probabilidades $\nu(q)/m$. El riesgo de que **algún** $\delta\ne0$ los admita a todos en $Q_p(\delta)$ es a lo sumo
$$
                    \sum_\delta(f(\delta)/m)^6\ll m^{-4}=o(1).      \tag{17}
$$
Cada sextupla que evita esto sirve para cualquier asignación de los residuos de sus vecinos. Dados esos residuos hay a lo sumo un residuo en $p$ compatible con realizar los cruces prescritos, por el argumento de la diferencia de §2. Se permiten repeticiones, que no aumentan el número de vecinos a revelar.

## 5. Una sola muestra para todo el grafo

Una unión de excepciones por las etiquetas pediría más vecinos si $L$ crece muy despacio. En vez de pedir acierto simultáneo, elijo un orden y pago solo por las etiquetas que no se pueden añadir desde las anteriores.

A cada etiqueta $q$ doy un proceso de Poisson independiente de intensidad $w_q=1/T_q$ en el arco, o $w_q=1$ antes del arco. Ordeno las etiquetas por el tiempo de su primer suceso. Para $p$ leo, en orden temporal, los sucesos de sus vecinos anteriores al primer suceso de $p$. Pongo $p$ en la muestra si no hay entre esos sucesos un bloque completo de seis como en (17) que descarte todos los residuos de diferencia no nula. Cuento bloques disjuntos desde el inicio. En otro caso guardo los nombres de los vecinos de un bloque que lo haga.

Sea $W_p=\sum_{q\in N(p)} w_q$. Para precisar la cuenta, en el proceso formado solo por $p$ y sus vecinos, los nombres sucesivos son independientes de ley proporcional a sus intensidades. Se ve también tomando tiempos de espera exponenciales independientes. La densidad de que el próximo sea $i$ en el instante $t$ desde el último suceso es $w_i\exp(-(W_p+w_p)t)$, y por la propiedad sin memoria se vuelve a empezar. La probabilidad de ver el primer suceso de $p$ antes de completar un bloque de seis es a lo sumo $6w_p/(W_p+w_p)$. Condicionado a que se complete, los seis nombres tienen precisamente la ley de §4.2. Por (17) la probabilidad condicional de fallo del bloque es como mucho $1/2$ para $M$ suficientemente grande. Reiniciando la cuenta entonces,
$$
          \mathbb P(p\text{ entra en la muestra})
                 \le 12\,w_p/W_p .
$$
En el arco esta cota es $O(1/(L T_p^2))$ por (13). Antes del arco es $O(1/(L K_p))$. Sumando y tomando una realización de coste a lo sumo el medio se obtienen (3) y el resultado 2.

Solo se usan el grafo, los primos y $M$ para determinar la muestra y el orden. Se podría incluso buscar exhaustivamente el orden, la muestra y los bloques comprobando para cada uno la condición del último párrafo de §4.2 por (6). Para reconstruir, en cada $p$ se prueban los residuos para los cruces prescritos con sus vecinos ya conocidos. Hay a lo sumo una posibilidad y por hipótesis existe una realización. Esto prueba la afirmación con los cuantificadores indicados. **Dar solo la muestra sin dar los cruces ni el modo de elegirlos es otra pregunta.**

## 6. Si se conocen también las coincidencias de sitio

### 6.1. Una selección con grados mínimos en ambas partes

Conservo las incidencias de la elección original de (2). Retiro repetidamente una etiqueta $p$ con menos de $c_2 K_p$ sitios o un sitio con menos de $L$ etiquetas, junto con todas las incidencias correspondientes. El coste total es a lo sumo
$c_2\sum_p K_p+L|U|$, que deja $\gg M$ incidencias por (2) y el inicio de §3 para $c_2>0$ fijo suficientemente pequeño. La lista resultante de sitios $\mathcal X$ define un hipergrafo sobre las $N$ etiquetas. Cada sitio es el conjunto de sus etiquetas, y dos etiquetas están juntas en a lo sumo un sitio. Así dos sitios distintos tienen a lo sumo una etiqueta común. Además
$$
     |\mathcal X|\le M,\qquad
     N\ll M^b/\log M,\qquad
     \deg(p)\ge k=\lfloor c_2 K_-\rfloor,\quad
     |x|\ge L\quad (x\in\mathcal X).                               \tag{18}
$$
La segunda cota usa $\pi(y)\ll y/\log y$ como en B-359 §2.1. Ya no identifico un sitio con su posición. Esas posiciones se dejarán variar.

### 6.2. Un lema para hipergrafos

En cualquier hipergrafo con las propiedades de intersección y los dos grados de (18), $L\ge3$, $k\ge2$, hay una muestra de
$$
                        O(N\log(kL)/(kL))                            \tag{19}
$$
vértices desde la que se obtienen todos por la regla siguiente. Cuando se conocen dos vértices de un sitio, se añaden todos los de ese sitio.

**Prueba.** Cierro siempre bajo la regla después de añadir un vértice a la muestra. Así en un sitio con vértices aún desconocidos hay a lo sumo un conocido. Formo un grafo en los desconocidos uniendo a los que están en un mismo sitio con uno conocido. Al elegir un vértice se conoce toda su componente, por inducción en una cadena. Cada componente o bien pasa completa a conocidos o bien sobrevive en una componente de tamaño al menos el anterior.

Pongo $B=kL$. Si hay una componente de tamaño al menos $B/2$, tomo un vértice suyo, operación que cuesta a lo sumo $2N/B$ veces en total. En el resto de los pasos uso el potencial
$$
      \Phi=\sum_v\log b_v,\qquad
 b_v=B\text{ si }v\text{ es conocido},\qquad
 b_v=\min(B,\text{tamaño de su componente})\text{ en otro caso}.
$$
Es no decreciente y a lo sumo $N\log B$. Supongo que quedan $s>0$ desconocidos y que todas sus componentes tienen tamaño menor que $B/2$. Escribo $\Delta_q$ para el aumento de $\Phi$ al elegir $q$ desconocido y cerrar. Voy a ver que
$$
                   \sum_{q\ \mathrm{desconocido}}\Delta_q
                                \gg s k L .                          \tag{20}
$$

* En un sitio con un conocido, cada desconocido $p$ gana al menos $\log 2$ en su propio sumando al elegir cualquier otro desconocido $q$ del sitio. Hay al menos $L-2$ elecciones.
* En un sitio sin conocidos, dados dos vértices $p,r$ en componentes **distintas**, con la de $r$ al menos tan grande como la de $p$, sirve cualquier $q$ del sitio distinto de $r,p$. Si se conoce todo el sitio, $p$ gana al menos $\log2$. Si sobrevive $p$, también sobrevive $r$ y ambas componentes se unen por el conocido $q$. Su reunión tiene tamaño al menos doble del de la componente de $p$.

Hay que comprobar que la posible presencia de varios vértices de una misma componente en un sitio permite aún la cuenta necesaria. Para un sitio sin conocidos de tamaño $l$, particiono sus vértices según la componente. Si alguna parte tiene tamaño al menos $l/2$, cada par ordenado $p\ne q$ en esa parte da ya el incremento por conocimiento de la componente. Hay $\gg l^2$ pares, también cuando $l=3$. En caso contrario, para cada parte $C$ tomo el tamaño total de la componente correspondiente como su orden. Para cada par de vértices en partes distintas, oriento del de orden menor al de orden mayor, desempatando arbitrariamente. Hay $\gg l^2$ pares orientados y por tanto $\gg l$ primeros vértices distintos $p$. Para cada uno fijo un segundo vértice $r$ de tal par y uso los $l-2$ posibles $q$ anteriores. Así en todos los casos sin conocidos hay $\gg l L$ pares ordenados $(p,q)$ que dan al menos $\log2$. En los sitios con un conocido también se obtiene una constante por $L$ veces el número de incidencias desconocidas.

Cada par ordenado $(p,q)$ se ha usado a lo sumo una vez por la intersección de los sitios. Los aumentos se pueden sumar para $p$ distintos al elegir el mismo $q$. Como hay al menos $sk$ incidencias desconocidas resulta (20). Elijo un $q$ que gane al menos una constante por $B$, y repito. El límite total del potencial prueba (19).

## 7. El rango cuando se conserva la agrupación de aristas

Dado el hipergrafo de (18) considero todas las columnas enteras
$$
 (z_x)_{x\in\mathcal X},\quad |z_x|\le M^{1.08},\qquad
         z_x\equiv z_y\bmod p \quad\text{si } p\in x\cap y .         \tag{21}
$$
Ni siquiera se exige inyectividad. Formo la matriz con todas esas columnas. Elijo las $s$ etiquetas de la muestra de (19). En cada una tomo **una** fila de un sitio incidente y guardo una base de esas filas. Llamo a las filas tomadas representantes de sus etiquetas, aunque no todas estén en la base. Al recorrer la regla de §6.2 tomo la fila de cada sitio que se usa para conocer nuevas etiquetas, añadiéndola a la base solo si aumenta el rango. Es representante de todas las etiquetas recién conocidas. Al final recorro las demás filas ampliando la base de igual forma. Cada fila añadida después de las iniciales tiene dos etiquetas distintas con representantes que pertenecen al espacio de las filas **anteriores**.

Para cualquier prefijo de $j$ filas de la base obtenida, con $j\ge s$, elijo un menor no nulo $\Delta$ de orden $j$ en ellas. Para cada primo $p$ que sirve de una de las dos etiquetas de filas posteriores, a esas filas les resto la fila representante de $p$, restringida a las mismas columnas. Cada resta deja el determinante invariante porque el representante está en el espacio de las anteriores. Se pueden hacer en orden inverso para el mismo $p$, y son restas de vectores enteros aunque su representación en la base sea racional. Las filas que pagan por $p$ quedan divisibles por $p$ por (21). Repitiendo con el determinante original para cada $p$ se obtiene
$$
                 M^{2a(j-s)}\le|\Delta|
                      \le(M^{1.08}\sqrt j)^j .                       \tag{22}
$$
No se carga por cada paso de propagación una base nueva. Importa que aquello que se resta ya esté en el espacio anterior en la **misma** base ordenada.

Por (18) y (19), $s\ll M^{2b-1}/L=M^{0.1642}/L$. Si hubiese rango al menos $1000s$, uso (22) solo para el prefijo $j=1000s$. Para $M$ suficientemente grande $j\le M^{0.1644}$, y
$$
          2a\cdot 999/1000=1.162836
                    >1.08+0.1644/2=1.1622 .
$$
Es una contradicción. La muestra es no vacía, porque partimos de un hipergrafo no vacío y la regla requiere dos etiquetas. Se prueba (4).

**Lectura de esta cota.** Se pueden seleccionar $O(N\log M/(L K_-))$ sitios cuyas posiciones determinan linealmente las de todos los demás sitios **para todas las realizaciones con esa agrupación**. Basta usar las filas de la base. Es más general que la recuperación de posiciones sabiendo dos residuos por sitio, porque en (21) se admiten valores de mayor altura y el operador de recuperación es racional y lineal. La coincidencia entre aristas se usa de manera esencial para ordenar la base.

## 8. Qué sigue faltando

**Una distinción concreta.** En $[1,100]$ tomo los primos $11,13,17$ y la clase de $1$ en los tres. Todos los cruces tienen posición $1$. Si cambio la clase de $11$ a la de $7$, las tres parejas siguen cruzándose. Las posiciones son ahora $40$ para $11,13$, $18$ para $11,17$ y $1$ para $13,17$. Por tanto la regla de §6.2 emplea información que no implica por sí sola el grafo. Manteniendo los tres primos y las clases de $13,17$ tomo la de $6$ módulo $11$. Ya no alcanza la de $13$ en este intervalo, pues el único $j\bmod11$ requerido es $8$, que daría $105>100$. El primer cambio distingue la posición de la mera arista y el último distingue dar la arista de omitirla. Se trata de un contraste de información local, ajeno a la hipótesis asintótica de unión pequeña.

**Comparación.** En [B-345](../semilla_global/alcance.md) una muestra del problema original permite reproducir la pérdida decreciente bajo las hipótesis de aquel trabajo sin recibir un grafo de cruces. En (3) se recuperan todos los residuos de la selección de una fila, con los nombres de los pares disponibles. En [B-353](../anclas_rigidas/alcance.md) se compara la dimensión del espacio de funciones afines de los índices en las filas. (21) permite cualquier columna pequeña compatible con las congruencias y solo exige saber qué etiquetas pasan juntas por cada sitio. Las dos dimensiones se refieren a matrices diferentes.

Tras la redacción de §§1–7 he visto los anexos C y D del dictamen sobre B-359 (`research/reviews/lectura_arcos359/informe.md`, SHA-256 d54cbd560f6cf041edd68bfa4aa7c2ec73024a0cc6815809f308dd664e768f22) del agente de Codex lectura_arcos359, integrado en 4381dc66af139ff93935ca4bc8034f336b6e2110. Hay coincidencia independiente en la prueba de diferencia de posiciones de §2. El anexo D estudia progresiones cortas de alternativas bajo **solo** el segundo grado de (5) de B-359. Para la reconstrucción exacta (3) he añadido la retirada (12) en la selección, indispensable para esta prueba. No presupongo otras propuestas de esos anexos.

**Consecuencia que haría falta.** Puesto que $a>1/(e-1)$, excluir (2) mejora estrictamente $1/e$ para el problema original por el recuento de filas de [B-359 §2.1](../arcos_incidencias/informe.md). Para recordar el argumento, elijo $1/e<u<v<a/(1+a)$. Si cada unión en (1) ocupa al menos $\delta M$ para $M$ suficientemente grande, en cada clase de los primos $N_0^u<l\le N_0^v$ colocada al final en $[1,N_0]$ se pierden al menos $\delta M_l$ aciertos donde $M_l=N_0/l+O(1)$. En efecto los primos en (1) para $M=M_l$ son mayores que $N_0^v$, y cada uno marca una clase completa de los índices. En total se pierde una proporción al menos $\delta\log(v/u)+o(1)$ de la longitud. Para corte fijo $z<1/e$ suficientemente próximo a $1/e$, la capacidad $(-\log z+o(1))N_0$ ya no basta. Falta excluir (2). Las muestras encontradas admiten que haya una sola asignación especialmente bien coordinada con un grafo que ella misma define.

**Primer ensayo siguiente.** El grafo agrupado de §6 es una familia de sitios que indican muchas congruencias. Una manera concreta de refutar su existencia sería construir en él más de $C M^{0.1642}/L$ columnas independientes de altura $M^{1.08}$ en (21) para toda constante $C$. Las columnas constantes y de posiciones existen siempre y su dimensión no basta. Otra sería deducir de la pequeña dimensión que una gran parte de las columnas de posiciones está determinada por mapas afines en los índices originales, controlando el efecto de los sitios que se descartan. El punto crítico es fabricar variación real de altura pequeña o probar una incompatibilidad del rango pequeño con las progresiones completas.

### 8.1. Comprobaciones y huellas

El programa comprueba los 20 márgenes con fracciones. Para el control de listas usa $M=83$, $p=13$ y los seis vecinos $17,19,23,29,31,37$ con pesos $1,\ldots,6$. Se cuentan las dos ramas de (7), se compara la probabilidad exacta de fallo en seis consultas con la unión de sucesos y se reconstruye una clase con seis cruces en posiciones distintas. El cálculo de covarianza divide el círculo en intervalos de extremos racionales con la malla común de las dos funciones indicadoras. El último control usa un hipergrafo lineal abstracto de 35 ternas en 15 vértices y comprueba la propagación y la divisibilidad por prefijos de una matriz entera. Esos ejemplos usan parámetros de prueba y no verifican por sí solos los resultados asintóticos.

Comandos desde la raíz de la copia, en modo ordinario y también insertando `-O` tras el nombre del intérprete. La ejecución ordinaria sale con código cero, la de fallos provocados con código diez.

~~~text
python3 research/packets/rango_sin_segmentos/verificar.py
CONTROL_OK (20, '789/10000', '159/250000') (40, 18) ((168, 44), 6667353, 13766534, 85766121) (15, '11/34') (4, 11, 35, 116)
python3 research/packets/rango_sin_segmentos/verificar.py --self-test
VIOLATION: altura, cola, arco, ternas, riesgo, covarianza, sitio
~~~

Reproducidos los cinco controles de los antecedentes de la ficha. Las modificaciones posteriores de la rama principal hasta b193e9e3a2ca3c2d6a0b228ae7b1e67cb60b966e no cambiaron ninguna de esas fuentes. Las comprobaciones de entrega incluyen el control del paquete, la revisión de espacios de Git y el control local de publicación. La revisión matemática independiente queda a cargo de otro agente.

Huellas SHA-256 de las fuentes de la ficha, los programas de partida y el programa de esta entrega.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661  research/packets/arcos_incidencias/informe.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c  research/packets/anclas_rigidas/alcance.md
811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429  research/packets/anclas_rigidas/informe.md
82c8a3e062574b107c7984039f26b81e519fb13e005bb925f1f0b720bb2a9a93  research/packets/semilla_global/alcance.md
38e0da39773461a4211e630dbd5eca7643c7b69d8d22198a8076680c8f072d02  research/packets/semilla_global/informe.md
054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d  research/packets/rectas_digitos/alcance.md
ca07649b501e9ed2cb50e08291b0ecfc15a7e185af62baf880a7fb630848414b  research/packets/variacion_filas/alcance.md
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7  research/packets/arcos_incidencias/verificar.py
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6  research/packets/anclas_rigidas/verificar.py
c3da34bf5cd25568d76f33c07ba622de6e6d8c1dabc8c04bdbdaff632478713b  research/packets/semilla_global/verificar.py
210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f  research/packets/rectas_digitos/verificar.py
ef4ed53859e0cea1f2a1d3d4ce77598c6d99a25d7ab0be74c7961bdf4a532936  research/packets/variacion_filas/verificar.py
8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13  research/packets/rango_sin_segmentos/verificar.py
~~~
