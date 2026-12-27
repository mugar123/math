# Revisión de fusiones y de cuartetos

Dictamen favorable para [fusiones](../fusiones.md) y [cuatro_anclas](../cuatro_anclas.md). No encuentro una laguna matemática en las condiciones indicadas. Preciso los alcances y una posible aclaración de notación.

## 1. Fusiones

Conviene numerar en §2 **todos** los puntos de $R_q$ como $t_1,\ldots,t_N$ y llamar marcas al subconjunto de índices con testigo. Esto es lo que exige la fórmula de diferencias y el uso de $N=|R_q|$ en §4. Si se numerasen consecutivamente solo las marcas, esa fórmula no sería válida.

Si dos índices marcados producen el mismo sitio nuevo, la desigualdad $2L(p,q)<pq$ impide reutilizar testigo. La clase pequeña de cada testigo puede ser diferente. El encuentro de ambos en el sitio nuevo permite invocar la obligación inversa para ellos porque $p,r<q$ y $rq\le n$ implican $pr<n$. Al orientar los testigos según $p<r$ el signo de $d$ permanece libre. Se tiene $t_j-u=dq+kp$, múltiplo de $r$, y su anulación implicaría $p\mid d$, imposible en los rangos usados. Los divisores candidatos son $O(1)$ por tamaño. El grafo debe usar la existencia de cualesquiera testigos válidos, antes de elegir una imagen para cada marca. Así la prueba vale simultáneamente para todas las elecciones de $A$.

El recuento de (4) cobra a la etiqueta $q$ una vez por sitio, siempre que allí haya una etiqueta menor. No se carga en el mismo sitio el mínimo de todas sus etiquetas. Por eso la suma sobre $q$ no sobreestima la redundancia. Al eliminar los extremos de un emparejamiento máximo queda un conjunto independiente, y al eliminar un extremo por cada arista se obtiene la otra versión, útil en §3.

Con $L(p,q)=Bq$, los $O(B)$ valores no nulos de $d$ y $O(Bq/p)$ posibilidades de $k$, incluido el cero, dan $O(B^2q/p)$ aristas por testigo menor, ya que las dos marcas y $d$ fijan a lo sumo una posición por el producto $prq>n$. Mertens y Chebyshev dan los dos errores declarados, incluido $O(B^2n^{2c}/\log^2 n)$ en la primera diádica. En $b=0,12$ este último es $o(n^{0,96}/\log^{3/2}n)$. Para $b<0,12$ la franja fija de redundancia puede terminarse en $n^v$ con $c<v<0,48-b$, lo que separa estrictamente los exponentes.

En el caso aleatorio de (5), al dividir por $N$ y sumar los testigos queda el factor $B^2q\,n^{-a}\sum_{p>n^a}p^{-2}=O(1/\log n)$, pues $2a=x+2b$. En (6), cada franja del testigo mayor da $O(\delta^2q)$ tras la suma recíproca sobre el menor. Las $O(\log n)$ franjas se absorben por el margen $(\log n)^2$ en el corte. Las potencias garantizan $0<|d|<p$ en ambos casos.

Cambiar un testigo modifica solo aristas con un extremo entre las marcas que se añaden o quitan para ese testigo, incluyendo índices que conserven otros testigos. Hay $O(N/p)$ de esos índices y la variación de la cardinalidad del emparejamiento se acota por esa misma cantidad al retirar esos vértices en ambos grafos. La normalización es uniforme porque $pq\le n$. La suma de cuadrados $O(n^{-c}/\log n)$ admite McDiarmid con error $1/\log n$ y unión sobre elecciones de una fila y de su fase. No es necesario hacer una unión sobre todas las fases de todas las filas a la vez.

Comprobé las dos primitivas de §5 y ejecuté el [verificador](../verificar_fusiones.py). Las cotas inferiores racionales de los márgenes son mayores respectivamente que $0,00037230$, $0,00005686$, $0,00060938$ y $0,00008542$ en el orden de su salida. El sentido de las aproximaciones de los logaritmos es correcto, incluida la inversión del argumento $2(1-z)<1$.

## 2. Cuatro anclas

El número de cuartetos concurrentes tiene media $O(n)$ y el truncado en $\lceil\log n\rceil$ no lo modifica con probabilidad $1-o(1)$. La suma de sensibilidades cuadráticas es $O(n^2R^{-1}\log^6 n)$ y permite, por ejemplo, error $n/\log n$. Para un cuarteto no concurrente con una terna concurrente, ninguno de los tres desplazamientos desde la terna es cero. Un entero de módulo a lo sumo $n$ y no nulo determina a lo sumo un divisor primo en la franja. Esto permite el conteo $O(P^2K^3)$ por posición de la terna.

Cuando no hay terna concurrente, eliminar $p_3,p_4$ con $m_i p_i=j_i p_1-k_i p_2$ da $D_2p_1=D_1p_2$ con los signos de la nota. Si uno de los dos determinantes es cero también lo es el otro. Si son no nulos, $D_i=g p_i$ por coprimalidad. Los desplazamientos adicionales $a+m_3,b+m_4$ son no nulos y de módulo a lo sumo $K$, pues representan las diferencias entre el encuentro $34$ y los encuentros $23,24$ en las respectivas filas.

**Rango tres.** Cada par de vectores colineales no nulos sobre una dirección primitiva de altura $d$ aporta a lo sumo $O((K/d)^2)$ elecciones y $n^{o(1)}$ divisores del primer valor lineal no nulo. Hay $O(d)$ direcciones. En el caso independiente, $h=\gcd(U,V)$ es coprimo con todo primo de $[R,P]$ porque $U,V$ son productos de enteros no nulos de módulo $<R$. Así $h\mid g$ en cada caso admisible. El índice del núcleo de la forma lineal módulo $|g|$ es $|g|/h$. La triangulación del casco bidimensional de los puntos de red en el polígono da el límite por área dividido por índice sin término de borde adicional, ya que hay al menos el número de puntos menos dos triángulos. La suma cuadrática por cuádrupla es por ello
$$
 O\left(\frac hG\min(K^4,K^2G^2P^2/M^2)\right)=O(K^3Ph/M).
$$
También en la familia desplazada, una factorización de $U$ determina $m_4,m_3+a$ y otra de $V$ determina $m_3,m_4+b$, luego ambas fijan la cuádrupla. La suma de $h/M$ es $O(K^2\log K)$ por direcciones primitivas. Cauchy es aplicable porque los valores de $g$ son comunes y las elecciones de los dos pares de índices se separan al fijar los otros cuatro coeficientes.

**Rango dos.** Se ordenan los vértices por altura antes del análisis. La ecuación homogénea en $A,B$ no es trivial, mientras que la segunda tiene término independiente no nulo. Si son compatibles, sus filas son independientes. Fijados $j_4,k_4$, los dos mcd dividen a estos enteros respectivos y dejan $O(n^{o(1)}H_1H_2)$ elecciones. Las razones de los dos pares restantes fijan sus representantes primitivos salvo signo. La cota completa sobre las tres diferencias de cada vértice da $O(K^2/(H_3H_4))$ escalas. Estas pérdidas se compensan por la numeración $H_1H_2\le H_3H_4$. Quedan $O(P)$ opciones de $p_4$ y la recta de $p_1,p_2$ tiene el paso primitivo indicado en la nota. Sumando sobre $j_4,k_4$ se obtiene $O(n^{o(1)}(P K^4+P^2K^3))$.

Con el factor $nR^{-4}$ los exponentes de $P^2K^3$, $PK^4$, $K^6$ y $K^5P$ son $0,862$, $0,605$, $0,720$ y $0,977$, respectivamente. El último sigue siendo menor que uno. En §5, el límite de cuarto momento de la franja alta usa solo los cuartetos **del grafo original**, que incluyen los no concurrentes. Cada cuarteto realizado en los conjuntos nuevos se cobra una vez por unicidad de la intersección de dos etiquetas. Para $o(n)$ aristas nuevas, en los puntos con fracción de parejas nuevas superior a $1/12$ la masa de $d_T^2$ es $o(n)$ y en los demás al menos la mitad de los cuartetos no tienen arista nueva por la cota de unión. El momento mixto y Hölder cierran la contradicción.

## 3. Límites

El resultado determinista de fusiones controla la pérdida respecto de una redundancia original, sin demostrar que esa redundancia sea lineal. La parte de alta probabilidad de ambos manuscritos permite elegir los restantes datos tras observar las fases aleatorias, pero no convertir las propias fases aleatorias en adversariales. En cuatro_anclas el resultado de aplicación depende además de preservar los cardinales de cruces y de la unicidad de las parejas altas. No hay una exclusión de todas las coberturas en el problema original.
