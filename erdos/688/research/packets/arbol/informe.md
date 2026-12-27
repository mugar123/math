# B-92 · Longitud completa para pasos arbitrarios y progresiones con huecos

Orquestador, 26 de diciembre de 2026. Argumento de transferencia. La estimación de proyecciones se enuncia como premisa explícita para poder cambiar de exponente.

## 1. Resultado

Sea $0<\beta<1$, $\alpha=1/\beta$. Supongamos que existen un entero $k\ge2$ y una constante $b>0$ con la siguiente propiedad.

**P.** Si un conjunto finito $S\subset\mathbb Z$ contiene una progresión aritmética de longitud $k$ por cada uno de $m$ pasos enteros positivos distintos, entonces $|S|\ge b m^\beta$.

Sea $0<\rho\le1$. Existen $K_0$ y $c>0$, dependientes solo de $\rho,k,b,\beta$, tales que, para **todos** $K\ge K_0$ y $J\ge1$, si $A\subset\mathbb Z$ finito contiene al menos $\rho K$ términos de una progresión de $K$ términos por cada uno de $J$ pasos enteros positivos distintos, se cumple
$$
 \boxed{|A|\ge c K J^\beta.} \tag{1}
$$
Se permiten huecos arbitrarios, un origen por paso que puede elegirse libremente y pasos sin restricción de altura ni de divisibilidad entre ellos. No hay requisito de crecimiento de $K$ con $J$. Se conserva **el mismo exponente** que en P.

El punto de partida es la partición de [Cinna Davis, §6](https://itsdavis.com/solved-conjectures/results/arithmetic-kakeya/strict/#6-a-consequence-for-long-progressions) para progresiones completas de pasos $1,\ldots,N$, que aprovecha los pasos impares. Para pasos arbitrarios no se puede suponer que una proporción fija sea coprima con un entero dado. En este caso repartimos la cuenta en un árbol de clases y cobramos cada grupo en el nivel donde sus pasos separan las clases. El descenso de una potencia del tamaño paga todos los niveles. No se presupone prioridad de este argumento.

## 2. Un balance en el árbol de residuos

Fijemos un primo $s$. En el nivel $u=0,1,\ldots$ separamos los elementos de $A$ por su residuo módulo $s^u$. Para un nodo $v$ que contiene $x_v$ elementos de $A$, sus $s$ hijos tienen cardinales $x_i$ con suma $x_v$. Usamos $h_v=x_v-\max_i x_i$. Se incluyen hijos vacíos si es necesario. Para cualquier $\alpha>1$,
$$
 x_v^\alpha-\sum_{i\text{ hijo}} x_i^\alpha
 \ \ge\ \kappa x_v^{\alpha-1}h_v
 \ \ge\ \kappa h_v^\alpha,\qquad
 \kappa=\min(1,\alpha-1). \tag{2}
$$
Si $x_v=0$ es inmediato. En otro caso, para $t=\max_i x_i/x_v$ se tiene $\sum x_i^\alpha\le x_v^\alpha t^{\alpha-1}$. Para $\alpha\ge2$ basta $t^{\alpha-1}\le t$. Si $1<\alpha<2$, la tangente en 1 a la potencia cóncava da $t^{\alpha-1}\le1-(\alpha-1)(1-t)$. Esto prueba (2). Por telescopaje hasta cualquier profundidad finita,
$$
 \sum_v x_v^{\alpha-1}h_v\le |A|^\alpha/\kappa. \tag{3}
$$

## 3. Cuánto se paga en un nivel

Elija $L\ge k$ tal que cada subconjunto de densidad al menos $\rho/4$ en un intervalo de al menos $L$ enteros contenga una progresión de $k$ términos. Existe por el teorema de Szemerédi. Para $K\ge K_0$ suficientemente grande en función de $L,\rho$, el postulado de Bertrand permite elegir un primo
$$
 \frac K{4L}<s\le\frac K{2L},\qquad s\ge 8/\rho .
$$
En efecto, tomando el primer primo mayor que $\lfloor K/(4L)\rfloor$ se cumplen esas desigualdades al aumentar $K_0$.

Para cada paso $d$ fijamos una progresión testigo $a_d+td$, $0\le t<K$. La asignamos al nodo $v$ de nivel $u=\nu_s(d)$ que contiene $a_d$ módulo $s^u$. Todos sus términos están en este residuo. Se entiende que el nodo recoge de ese residuo solo los elementos de $A$. Denotamos por $J_v$ el número de pasos asignados. Hay $\sum_v J_v=J$, con profundidades finitas aunque no estén acotadas en función de $J$ y $K$.

Al pasar al siguiente nivel, las $s$ clases de índices $t\bmod s$ corresponden biyectivamente a los $s$ hijos porque $d/s^u$ es una unidad módulo $s$. Cada clase de índices tiene entre $2L$ y $4L$ elementos y como máximo $2K/s$. Las clases de densidad de marcas inferior a $\rho/4$ aportan juntas a lo sumo $\rho K/4$ marcas. Por tanto hay al menos $\rho s/4$ clases buenas por paso, aun usando solo $\rho K/2$ marcas buenas. En cada clase buena obtenemos en el hijo una progresión completa de longitud $k$ y paso
$$
 s e d,\qquad 1\le e\le 4L.
$$

Fijado $v$ con $J_v>0$, sea $N_i$ la cantidad de sus pasos que son buenos en el hijo $i$. Para un paso obtenido $s e d$ hay a lo sumo $4L$ valores posibles de $d$. Aplicando P **dentro de ese hijo** resulta
$$
 x_i\ \ge\ b (N_i/(4L))^\beta .
$$
Suprimimos un hijo de mayor cardinal de $A$, no necesariamente el de mayor $N_i$. Cada paso sigue siendo bueno en al menos $\rho s/4-1\ge \rho s/8$ hijos. Como $N_i\le J_v$ y $\beta<1$,
$$
 h_v\ge \frac{b}{(4L)^\beta}
       \sum_{i\ne i_{\max}}N_i^\beta
 \ge \frac{b\rho s}{8(4L)^\beta}J_v^\beta
 \ge c_0 K J_v^\beta,\qquad
 c_0=\frac{b\rho}{32L(4L)^\beta}. \tag{4}
$$
Esto vale también con $J_v=0$. Al elevar a $\alpha$ y sumar hasta el último nodo con un paso asignado, (2)–(3) dan
$$
 |A|^\alpha\ \ge\ \kappa\sum_v h_v^\alpha
 \ \ge\ \kappa c_0^\alpha K^\alpha J.
$$
Queda (1) con $c=c_0\kappa^\beta$. Se obtiene además $\sum_v x_v^{\alpha-1}J_v^\beta\le |A|^\alpha/(\kappa c_0 K)$. Si se quiere $\rho=1$, basta tomar $L=k$. En ese caso se puede elegir $e=1$ en todos los hijos y suprimir el factor $(4L)^\beta$ del denominador de $c_0$.

## 4. Qué exponente usar y qué implica en una banda

Una cota finita de proyecciones
$$
 |\{d:(a,d)\in E\}|^\beta
 \ \le\ \max_{0\le j< k}|\{a+jd:(a,d)\in E\}|
$$
da P con $b=1$ tomando una fila completa por paso. Se puede aumentar $k$ hasta 2 si hiciera falta. También basta un conjunto finito de parámetros racionales en vez de $0,\ldots,k-1$. Se multiplica la coordenada del paso por un denominador común y se traslada la primera coordenada por un múltiplo del paso para que los índices necesarios sean enteros no negativos. La cantidad de pasos sigue siendo la misma.

En particular, se puede usar cualquier $\beta$ positivo estrictamente menor que el inverso de la raíz de $x^3-4x+2=0$ entre $3/2$ y $2$ por [Katz–Tao, definición 3.1 y teoremas 4.1–4.2](https://arxiv.org/abs/math/0102135). El [teorema 1 del preprint de Watson, 24 de diciembre de 2026](https://doi.org/10.5281/zenodo.25591969) da $\beta=2849/4772=0,5970243084\ldots$ en la forma entera. Se toman $(x,y)=(a+d,a)$ para que $j x+(1-j)y=a+jd$. La transferencia (1) está separada de la comprobación de esos trabajos.

Como aplicación, fijemos $1/2<a<b'<1$, y elijamos una clase por primo $N^a<p\le N^{b'}$. Si un conjunto $A\subseteq[1,N]$ recibe al menos $\delta N$ incidencias de esas clases, con $\delta>0$ fijo, entonces
$$
 |A|\gg_{\delta,a,b',\beta} \frac{N^{1-b'(1-\beta)}}{(\log N)^\beta}. \tag{5}
$$
En efecto, alguna banda diádica $Q<p\le 2Q$ con $N^a/2\le Q\le N^{b'}$ aporta $\gg_\delta N/\log N$ incidencias. Las filas tienen longitud a lo sumo $K=\lceil 2N/Q\rceil$ y hay a lo sumo $C_a Q/\log N$ primos en ella por Chebyshev. Descartemos las que tienen menos de $\rho K$ marcas para una constante positiva suficientemente pequeña en función de $\delta,a$. Quedan $\gg_{\delta,a} Q/\log N$ pasos. Se prolongan las progresiones hasta $K$ sin retirar marcas y se aplica (1), pues $K\to\infty$ uniformemente. Resulta $\gg (N/Q)(Q/\log N)^\beta$ como se quería.

El exponente de (5) es menor que uno. Aquí no se alcanza una fracción positiva del intervalo ni el umbral auxiliar $0,641$ de la transferencia a discrepancia. En particular, el argumento no da una cota general menor que $1/e$ para Erdős #688.

## 5. Control numérico

El programa comprueba la partición para pasos de varios órdenes de divisibilidad, con signos en los orígenes, cadenas anidadas y marcas parciales. Usa una versión elemental de P para $k=2,\ \beta=1/2$ mediante el recuento de diferencias. Verifica además (2) a exponentes racionales escogidos mediante una cota algebraica y compara las constantes de proyección con aritmética entera. El caso negativo coloca una progresión en un nivel anterior al de su valoración y obliga a detectar que falla la biyección. Las pruebas finitas no verifican el teorema de Szemerédi ni una afirmación asintótica.
