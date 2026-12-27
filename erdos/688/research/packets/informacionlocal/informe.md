# B-127 · Coste de las clases después de descontar puntos cubiertos

Codex-informacionlocal, 26 de diciembre de 2026. Argumento de autor para revisión.

## Resultado y límites

Hay una obstrucción en un modelo de particiones con los **índices primos reales** de la cola y con intersecciones entre clases de índices distintos de tamaño a lo sumo uno. Incluso descontando todos los puntos ya fijados y todos los de probabilidad condicional de cobertura al menos $1/8$, imponer dispersión a los demás puede costar $\Omega(uQ\ell)$ de información. En el modelo basta pedir la dispersión para parte de las clases. Por tanto tampoco se deduce en él el criterio suficiente de [B-121, §6](../muestra/informe.md) desde el éxito de la muestra.

La construcción se aplica al conjunto residual tras un prefijo común. No produce clases aritméticas ni demuestra que tal residual pueda formarse con primos pequeños. Queda abierta la transferencia a exponente fijo en el intervalo. El argumento es autónomo respecto de B-121 y de UR. Usa el teorema de los números primos en su forma ordinaria, igual que [UR](../reparar/informe.md).

### Modelo y cuantificadores

Sean $L=\log n$, $\ell=\log L$, $Q=n/L$ y $\rho=2^{-30}$. Para cualquier sucesión $u=o(1)$ con $u\ell\to\infty$, ponemos $t=u/256$. Para todo $n$ suficientemente grande construiremos un conjunto $X$ de tamaño $\Theta(Q\ell)=o(n)$ y, para cada primo $n/L<p\le n$, una partición de $X$ en a lo sumo $p$ clases de tamaño a lo sumo $k_p=\lceil n/p\rceil$. Pueden añadirse etiquetas vacías. Ninguna pareja de puntos distintos aparece junta dos veces.

* Una muestra Bernoulli independiente de densidad $\rho$ en $X$ admite cobertura con una clase por índice con probabilidad $1-o(1)$.
* Sea $F$ cualquier suceso de probabilidad positiva en el que se cubre la muestra. Se admite azar auxiliar sin cambiar la ley inicial de la muestra. Fijemos en $F$ cualquier subfamilia de elecciones comunes y sea $d_x$ la probabilidad condicional de que $x$ esté en la unión de **todas** las clases elegidas. Sea $Z=\{x:d_x\ge1/8\}$, que incluye lo ya fijado. Para cada clase $R$ de un índice libre sea $m_R=|R\setminus Z|$ y $w_R$ su probabilidad condicional de elección. Si
  $$
  w_R\le \exp(-u m_R) \tag{1}
  $$
  para las clases principales mixtas libres definidas abajo, entonces
  $$
  -\log\Pr(F)\ \ge\ \rho t M=\Omega(uQ\ell),\qquad M\sim Q\ell/4. \tag{2}
  $$

Es más, se puede sustituir $Z$ por cualquier conjunto que contenga lo fijado y satisfaga las dos cotas de tamaño de §4. Así se incluye el descuento solo de lo fijado. No se restringen las clases cortas, el relleno ni los índices dedicados al primer bloque. Con cualquier $\eta>0$ fijo, la condición $w_R\le e^{-\eta k_p-\ell^2}$ de B-121 implica (1) eventualmente, y (2) excluye todo coste $KQ$ con $K$ fijo. Para $u\sqrt\ell\to\infty$ con $u\to0$, incluso el coste de orden $Q/u$ resulta insuficiente. Esta última comparación concierne al método de **imponer (1)**. Una cota inferior de información por sí sola no implica una cota inferior para los huecos tras una criba.

## 1. Construcción aleatoria

Usamos los primos
$$
 n/L^{1/2}<p\le n/L^{1/4},\qquad k=k_p,\qquad M=\sum_{p\text{ en la banda}} k_p.
$$
Por suma parcial con $\pi(z)=(1+o(1))z/L$ uniformemente en la banda, el término integral es $(1+o(1))Q\ell/4$, los bordes son $O(Q)$ y el redondeo cuesta $o(Q)$. Alternando índices en orden creciente se reparten en dos grupos con suma $M/2+O(\sqrt L)$ cada uno por monotonía. Escribimos $k_*=L^{1/4}$, de modo que $k_*\le k\le\sqrt L+1$.

Sean $G,H$ disjuntos, $|G|=2^{14}M$, $|H|=\lceil64tM\rceil$, $X=G\cup H$. En el primer grupo cada clase principal lleva $k$ puntos de $G$. En el segundo, cada clase principal mixta lleva $r=\lfloor tk\rfloor$ puntos de $H$ y $k-r$ de $G$. Llamaremos $d$ al número de puntos del bloque objetivo, respectivamente $k$ y $r$. Para cada índice se generan $N_p=2^{80d}$ clases principales, tomando trozos consecutivos de permutaciones uniformes independientes de los bloques, nuevas para cada índice. Por tanto son disjuntas dentro del índice. Caben porque $kN_p=n^{o(1)}$ y ambos bloques tienen tamaño $n^{1-o(1)}$.

La división en dos bloques separa dos efectos. En $H$ cada índice mixto aporta pocos puntos y puede escogerlos entre muchas alternativas a escala $r$. En $G$ cada una de esas mismas opciones contiene casi $k$ puntos. Las elecciones dedicadas a $G$ pueden atender su muestra, pero ningún prefijo común puede volver pequeña la parte expuesta de muchas opciones mixtas a la vez.

## 2. Cobertura de la muestra antes de corregir las intersecciones

Tratamos por separado los bloques objetivo, ignorando los aciertos mixtos en $G$. Sea $\alpha=1$ para $G$ y $\alpha=t$ para $H$. En cada grupo $\sum d\ge\alpha M/3$ eventualmente porque $tk_*\to\infty$. El tamaño del bloque es a lo sumo $2^{14}\alpha M$. Con probabilidad $1-o(1)$ hay a lo sumo $B_0=\alpha M/1024$ solicitudes en él, por la media $\le\alpha M/65536$ y la varianza a lo sumo la media.

Fijada tal muestra, sea $B_j=B_0 2^{-j}$ y $J=\lceil 2\log_2\ell\rceil$. En la etapa $0\le j<J$, mientras queden más de $B_{j+1}$ solicitudes, tomamos el siguiente índice sin explorar del grupo y pedimos que una de sus clases tenga sus primeros $h=\lceil d/(j+1)\rceil$ puntos del bloque objetivo entre las solicitudes restantes. Aceptamos la primera que lo logre y retiramos los aciertos. Mientras todo funcione, el consumo de $d$ de la etapa es a lo sumo $(j+1)B_j$, pues cada paso retira al menos $d/(j+1)$ solicitudes. Incluso sumando un índice adicional de tamaño máximo, hay margen en el grupo porque $\sum_{j\ge0}(j+1)2^{-j}=4$.

Condicionando en el pasado, dentro del índice actual se han expuesto a lo sumo $k N_p=o(B_J)$ puntos al probar opciones. En cada una de las $h$ extracciones la fracción disponible solicitada es al menos $B_{j+1}/(2\cdot2^{14}\alpha M)=2^{-26-j}$. Usando incluso $2^{-28-j}$, el éxito de una opción tiene probabilidad al menos $2^{-56d}$, pues $d\ge j+1$ y $(28+j)h\le56d$. Este límite vale tras cada fracaso. La probabilidad de fallar en el índice es a lo sumo $\exp(-2^{24d})$, sumable con total $o(1)$ sobre a lo sumo $n$ índices, ya que $d\ge tk_*/2\gg\ell$. En los dos bloques juntos quedan $O(M/\ell^2)=o(Q)$ puntos. La probabilidad conjunta de fracaso tiende a cero y, por Markov, con probabilidad $1-o(1)$ sobre el diseño la probabilidad de fracaso para la muestra es $o(1)$.

## 3. Una cota uniforme sobre las opciones mixtas

Con probabilidad $1-o(1)$, **para todo** $Z_G\subseteq G$ de tamaño a lo sumo $16M$, las clases mixtas con $|R\cap Z_G|\ge k_p/4$ satisfacen
$$
 \sum_{R\text{ así}} k_p\le 2^{16}M. \tag{3}
$$
La suma es sobre todas las opciones, contando por separado las de un mismo índice.

En efecto, fijemos $Z_G$ y una subfamilia de opciones mixtas. Exponiendo sus posiciones de $G$ sin reposición por índice, en cada extracción la probabilidad de tocar $Z_G$ es a lo sumo $2\cdot16/2^{14}=2^{-9}$ incluso tras todo lo expuesto en ese índice. Por unión sobre subconjuntos de posiciones, la probabilidad de cumplir la condición en cada opción es conjuntamente a lo sumo $\prod_R 2^{k_p}2^{-9k_p/4}=2^{-5\sum_R k_p/4}$. Si la suma supera $2^{16}M$, extraemos $2^{-2^{15}M}$ y sumamos el resto sobre todas las subfamilias. El factor es
$$
 \prod_{p\text{ mixto}}(1+2^{-3k_p/4})^{N_p}=\exp(o(M)),
$$
porque $80t=o(1)$ y $k_*\to\infty$. Incluso multiplicando por $2^{2^{14}M}$ conjuntos posibles el resultado tiende a cero. Esto permite elegir $Z_G$ después de conocer la ley de las soluciones.

## 4. Intersecciones, particiones y coste de condicionar

**Corrección.** Para dos opciones de índices distintos la probabilidad de compartir una pareja es $O((\sqrt L+1)^4/\min(|G|,|H|)^2)=n^{-2+o(1)}$, contando posiciones y usando independencia entre índices. Hay $n^{1+o(1)}$ opciones como máximo. Por Markov podemos exigir a lo sumo $n^{1/4}$ colisiones de parejas. También podemos exigir que cada punto aparezca en a lo sumo $n^{1/4}$ índices. Para cada punto la suma de las probabilidades de aparición es $\le n^{o(1)}$, las indicadoras por índice son independientes y la esperanza de dos elevado a su suma es $\le\exp(n^{o(1)})$. Markov y unión sobre los puntos bastan.

Fijamos un diseño con estas propiedades, (3) y la garantía probabilística del §2. Borramos todos los índices implicados en colisiones de la lista de principales, conservándolos para el relleno. Se pierden a lo sumo $2n^{1/4}(\sqrt L+1)=o(Q)$ aciertos en cualquier solución, y (3) se conserva. Cada punto tiene ahora a lo sumo $n^{1/4}(\sqrt L+1)$ compañeros prohibidos por las parejas ya usadas.

**Relleno.** Para cada primo $n/L<p\le n$ agrupamos los puntos que no están en sus opciones principales en clases de tamaño a lo sumo $s_p=\lceil 2|X|/p\rceil\le k_p$. Lo hacemos en cualquier orden de primos, prohibiendo todas las parejas anteriores, incluidas todas las principales. El grado máximo del grafo de parejas prohibidas en cualquier instante es a lo sumo
$$
 \Delta\le n^{1/4}(\sqrt L+1)+\sum_p(s_p-1)
 \le n^{1/4}(\sqrt L+1)+2|X|\sum_{n/L<p\le n}1/p
 =O(n\ell^2/L^2),
$$
por suma parcial como en §1. Formamos grupos independientes de tamaño $s_p$ por elección sucesiva. Si no se logra completar uno, los puntos de ese grupo incompleto y los restantes se dejan como singletes. Son a lo sumo $(s_p-1)(\Delta+1)$, pues los ya elegidos y sus vecinos los contienen. Hay a lo sumo $p/2$ grupos completos, $O(\ell)(\Delta+1)=o(n/L)$ singletes adicionales y $n^{o(1)}$ opciones principales por índice. Caben en las $p$ etiquetas. Para $p>n/2$ todas las clases son singletes y hay $(1/2+o(1))Q$ índices intactos. Con ellos se reparan los $o(Q)$ fallos del §2 y del borrado. Esto prueba el éxito anunciado.

En cualquier selección la capacidad total de relleno es a lo sumo $\sum_p s_p\le\pi(n)+2|X|\sum_p1/p=O(Q)$. Por consiguiente para la unión elegida se tiene, también bajo cualquier ley condicionada,
$$
 \sum_{x\in G}d_x\le M+O(Q),\qquad
 \sum_{x\in H}d_x\le tM+O(Q).
$$
Como $tM/Q\to\infty$, resultan las dos cotas prometidas
$$
 |Z\cap G|\le16M,\qquad |Z\cap H|\le16tM. \tag{4}
$$

**Información.** Sea $B=H\setminus Z$, de tamaño al menos $48tM$. Los índices fijados no lo tocan. Para un índice mixto libre, distinguimos las opciones principales excepcionales de (3) con $Z_G=Z\cap G$. Las otras tienen $m_R\ge k_p-r-k_p/4\ge k_p/2$. Bajo (1) la contribución esperada conjunta de las no excepcionales a $B$ está acotada por
$$
 \sum_{p\text{ mixto}} k_p 2^{80t k_p}e^{-128t k_p}
 \le M e^{-60t k_*}=o(Q).
$$
Cada excepcional contribuye a lo sumo $m_R w_R\le1/u$ y (3) limita su número a $2^{16}M/k_*$. Su contribución es $o(Q)$ porque $\ell/(uk_*)\to0$. El relleno aporta $O(Q)$ y las principales del primer grupo no tocan $H$. Así, para la muestra $S$, $\mathbb E(|S\cap B|\mid F)=O(Q)$.

Una vez fijada la ley condicional, $B$ es determinista. Por convexidad e independencia en la ley inicial,
$$
 \Pr(F)\exp(-\mathbb E(|S\cap B|\mid F))
 \le \mathbb E e^{-|S\cap B|}
 =(1-\rho+\rho/e)^{|B|}.
$$
Se obtiene (2) porque $48(1-e^{-1})>1$ y $Q=o(tM)$. La prueba permite incluso elegir $Z$ con (4) usando datos de la ley condicional distintos de las marginales, siempre que sea común al suceso y contenga las clases fijadas.

Para la restricción concreta (1), el orden de (2) también se alcanza por arriba. Se exige que la muestra omita todo $H$ y que funcione el procedimiento del §2 para $G$, con las reparaciones del §4. El segundo suceso depende solo de la muestra de $G$ y tiene probabilidad $1-o(1)$ por el diseño elegido. Se fijan arbitrariamente todos los índices mixtos, que no son necesarios para cubrir $G$, y (1) se cumple de forma vacía. El coste es $-|H|\log(1-\rho)+o(1)=O(tM)$. Esta cota superior no se extiende aquí a la exigencia de dispersión en todos los índices libres.

## 5. Qué queda sin excluir

Una forma de eludir este ejemplo sería asignar a cada clase solo una parte de sus incidencias antes de medir la dispersión. Aquí se podría asignar la atención de $G$ exclusivamente al primer grupo, incluso si cada punto de $G$ tiene baja probabilidad marginal de cobertura. La parte de una clase mixta destinada a $H$ se mediría entonces a escala $r$, precisamente la escala de su menú. La prueba no excluye ese reparto ni una regla en que la zona descontada dependa de la opción individual. Tampoco establece que $B$ vaya a quedar sin cubrir en el problema original. No se ha supuesto válida la transferencia de B-121, no se ha ejecutado Lean y falta revisión independiente.

## 6. Controles finitos

Desde esta carpeta, `python3 verificar.py` dio `CONTROL_OK` y código 0. En una cuadrícula con cuatro filas mixtas y cuatro columnas se enumeraron 3457 muestras cubribles distintas y las 3876 leyes de cuatro átomos equiprobables con repetición sobre las 16 elecciones conjuntas. Se usaron parámetros pequeños propios del ensayo, densidad $1/32$, umbral $3/4$ y tope $2^{-m/2}$, que admitió 996 leyes. Se comprobaron además 336 extracciones sin reposición, 384 casos de redondeo en etapas y el relleno de 120 puntos en cuatro particiones. Con `--self-test` se exigieron cinco puntos libres en toda fila no excepcional. Una fila con cuatro produjo `VIOLATION:` y código 10. El recibo local de la ejecución normal usa límites de 10 segundos y 2 GB. Son controles de cálculos finitos, sin certificación computacional del resultado asintótico.
