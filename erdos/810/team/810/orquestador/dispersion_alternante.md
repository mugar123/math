# Dispersión de caminos con una correlación negativa persistente

28 de diciembre de 2026. Ejemplo probabilístico para precisar el alcance de [la extracción de una máscara común](recurrencia_intercambios.md). La idea de usar alternancia y tres valores sin progresiones procede de [la obstrucción por desfase](../obstruccion/desfase.md). Aquí se imponen además la dispersión de los caminos de dos intercambios y un número lineal de mapas. Los rectángulos completos de estas tablas sí tienen infracciones. El ejemplo no resuelve el problema 810.

## Resultado

Existen tablas latinas parciales de orden $n\to\infty$ con $n$ símbolos y máscara $A$, cuyas clases de símbolos se usan como intercambios parciales, con las siguientes propiedades. Escribamos
$$
      q=7,\quad S=\{0,1,3\}\subset\mathbb F_q,\quad s=3,\quad
      \alpha=1-e^{-1/s},\quad p=\alpha s/q,\quad
      c=q^{-2}\int_0^1 e^{-2t/s}\,dt .
$$

1. Se tiene $\|A-p\|_\square=o(1)$ y el número de octaedros ordinarios es $O(n^4)$, contando degeneraciones.
2. Los caminos de los [intercambios simultáneos](../../../notes/two-swap-paths.md) se dispersan a longitud cinco. Para cualquier longitud fija $l\ge5$, salvo $o(n^{4+l})$ caminos, cada camino tiene a lo sumo $C n^{l-4}$ caminos con su mismo origen y destino, para un $C$ fijo.
3. Con las convenciones de [la nota anterior](recurrencia_intercambios.md), usando la ley uniforme de los símbolos,
$$
     \Lambda(A,A)\longrightarrow c\alpha^2/q>0,\qquad
     \Lambda(A-p,A-p)\longrightarrow c\alpha^2(1/q-s^2/q^2)<0.       \tag{1}
$$
En particular se cumplen las conclusiones (2), (3) y (7) de esa nota para $B=A-p$, esta última para $2l\ge5$. La demostración de (7) allí sólo requiere (3) y la aproximabilidad del núcleo por uno acotado. El criterio de los enlaces filtrados no se sigue de la dispersión y de la cota de octaedros por sí solas.

## Mapas y marcas

Tomemos $X=Y=\mathbb F_q^d$ con $d$ par y $n=q^d$. Elegimos $n$ ternas independientes $(L_i,v_i,t_i)$ con coordenadas independientes. La matriz $L_i$ es uniforme entre las matrices alternantes invertibles de tamaño $d$, el vector $v_i$ uniforme en el espacio y $t_i$ uniforme en $S$. Definimos las permutaciones
$$
             p_i x = L_i x + v_i .
$$
En la fila $x$ el símbolo $i$ solicita la posición $(x,p_i x)$ si $x\cdot v_i=t_i$. Cada posición solicitada se asigna al primer símbolo que la solicita. Es una tabla parcial propia. La solicitud de una posición concreta $(x,y)$ tiene probabilidad
$$
                  1_{x\cdot y\in S}/(sn),                           \tag{2}
$$
pues $v_i=y-L_i x$ y $x\cdot L_i x=0$. En el resto de la nota $D_i$ denota el conjunto de filas finalmente asignadas a $i$.

Dos hechos elementales sobre la ley de $L=L_i$ serán útiles.

* La probabilidad de invertibilidad de una matriz alternante uniforme sin condicionar es al menos $1-q/(q^2-1)>0$. Para cada $x\ne0$, $Lx$ es uniforme en $x^\perp$ antes de condicionar, por cambio de base en la forma alternante. El número esperado de vectores no nulos del núcleo es menor que $q$. En dimensión par un núcleo no trivial tiene al menos $q^2-1$ vectores no nulos, por la paridad del rango de la forma alternante.
* Para $r$ vectores linealmente independientes, la probabilidad de prescribir las $r$ imágenes por $L$ es a lo sumo $C_r n^{-r}$. Antes de condicionar basta tomar esos vectores como los primeros de una base. Las primeras $r$ columnas tienen $rd-r(r+1)/2$ coeficientes libres. Condicionar a invertibilidad sólo aumenta la cota por el factor constante anterior. Para un solo vector $x\ne0$, tras condicionar, $Lx$ es uniforme en $x^\perp\setminus\{0\}$, por los cambios de base que fijan $x$ y actúan transitivamente en los covectores no nulos que lo anulan.

Por tanto para $r$ entradas afínmente independientes, prescribir sus imágenes por $p_i$ tiene probabilidad a lo sumo $C'_r n^{-r}$. Se prescriben las imágenes de $r-1$ diferencias bajo $L_i$ y después el valor de $v_i$. En particular dos posiciones distintas se solicitan juntas con probabilidad $O(n^{-2})$ por símbolo. Si se hallan en una misma fila o columna la probabilidad es nula.

## La máscara y las cuentas de cruces

Pongamos $H(x,y)=1_{x\cdot y\in S}$. Para cualquier número fijo de posiciones distintas con $H=1$, sus indicadores de ocupación convergen conjuntamente, con error $O(1/n)$ uniforme en la elección de las posiciones, a variables independientes de Bernoulli de parámetro $\alpha$. En efecto, para que $r$ de las posiciones queden vacías se obtiene por (2) y la cota de solicitudes dobles
$$
               (1-r/(sn)+O_r(n^{-2}))^n=e^{-r/s}+O_r(1/n).
$$
Basta aplicar inclusión-exclusión. En consecuencia la media esperada de los productos de $A-\alpha H$ en los cuatro vértices de un rectángulo uniforme es $O(1/n)$, incluyendo la proporción $O(1/n)$ de rectángulos degenerados. Esta media antes de tomar esperanza es no negativa y domina la cuarta potencia de la norma de corte. Se sigue $\|A-\alpha H\|_\square=o(1)$ en probabilidad. Por expansión en caracteres de $\mathbb F_q$, $\|H-s/q\|_\square=O(n^{-1/2})$ porque para cada $b\ne0$ la matriz $\exp(2\pi\mathrm i b x\cdot y/q)$ tiene filas ortogonales.

Fijemos $i$ y dos filas linealmente independientes $x,u$. Las demás parejas de filas tienen peso $O(1/n)$. La probabilidad de que $i$ solicite ambas entradas es $q^{-2}$. Condicionado a ello y a $t_i$, los productos escalares en los dos cruces son
$$
              t_i+x\cdot L_i u,\qquad t_i-x\cdot L_i u.
$$
La variable $x\cdot L_i u$ es uniforme en $\mathbb F_q$ con error $O(1/n)$ por el segundo hecho anterior. Por tanto cada cruce cumple $H=1$ con probabilidad $s/q+O(1/n)$ y los dos a la vez con probabilidad $1/q+O(1/n)$, ya que $S$ no contiene progresiones no constantes de tres términos.

Los cruces son distintos de las dos solicitudes y el propio $i$ no los solicita. Para conservar ambas marcas de $i$ es necesario y suficiente que no se soliciten antes. Una vez fijadas las cuatro posiciones y el símbolo $i$, su probabilidad de conservación respecto de los demás símbolos es
$$
                  e^{-2(i-1)/(sn)}+O(1/n).
$$
Para los cruces con $H=1$ sus indicadores de ocupación son asintóticamente independientes de esta conservación y entre sí, de parámetro $\alpha$. En efecto, si se exige simultáneamente que $r$ de esos cruces queden vacíos, la probabilidad conjunta es
$$
 (1-(2+r)/(sn)+O(n^{-2}))^{i-1}
 (1-r/(sn)+O(n^{-2}))^{n-i}
     = e^{-2(i-1)/(sn)}e^{-r/s}+O(1/n).
$$
Todos los errores son uniformes. Promediando en $i$ y expandiendo el producto de $A-p$ se obtienen los dos límites de (1) en esperanza.

La concentración de ambas cuentas se sigue por diferencias acotadas. Cambiar una sola terna altera la asignación en a lo sumo $2n$ celdas, o sea a lo sumo $4n$ marcas contadas con su símbolo entre retiradas y añadidas. Cada marca interviene en a lo sumo $2n$ parejas ordenadas. Para las parejas que permanecen, cada celda cuyo indicador $A$ haya cambiado puede intervenir como cruce a lo sumo dos veces por símbolo por inyectividad. Cada variación total en una de las dos medias es pues $O(1/n)$. La varianza es $O(1/n)$ por la desigualdad de Efron-Stein.

## Octaedros

Para un patrón ordenado de cuatro símbolos sea $r$ el número de rectángulos con ese patrón. Para acotar $r$ se permiten todas las parejas $(x,p_i x)$ antes de recibir solicitudes. Si un símbolo aparece sólo una vez entre los cuatro, fijando los demás mapas la cuenta queda acotada por el número de coincidencias de $p_i$ con una permutación fija. En efecto las otras tres posiciones forman un camino que determina la cuarta columna a partir de la fila. El segundo momento del número de coincidencias es $O(1)$ por la cota de una y dos imágenes prescritas. Hay sólo $O(n^2)$ patrones sin símbolo de aparición única, y para cada uno $r\le n$. Resulta $\mathbb E\sum r^2=O(n^4)$. Por Markov la cota con una constante fija suficientemente grande es compatible con los demás eventos, de probabilidad tendente a uno.

## Caminos simultáneos de las permutaciones completas

Escribimos $S_i=R_i\otimes R_i$ para los intercambios sobre $V^2$ antes de restringir las filas. Sean $P=\mathbb E S_i$, $\widehat P=n^{-1}\sum_i S_i$ y $\Delta=\widehat P-P$. Los núcleos se toman respecto a la probabilidad uniforme sobre los $n^4$ puntos. Así el cuadrado de la norma de Hilbert-Schmidt es la integral del cuadrado del núcleo.

**Un paso poblacional.** Para el paso de $((x,y),(u,v))$ a $((a,b),(c,e))$ se requiere
$$
           p_i x=b,\qquad p_i u=e,\qquad p_i a=y,\qquad p_i c=v.
$$
Si $x,u,a,c$ son afínmente independientes la probabilidad es $O(n^{-4})$. Para el origen uniforme y cualquier permutación fija, $x,u,p_i^{-1}y,p_i^{-1}v$ son cuatro vectores uniformes independientes, de modo que la excepción tiene probabilidad $O(1/n)$. Concluimos que $P=P_0+P_1$ con núcleos no negativos, el del primer término acotado por una constante $C_*$ y el del segundo de masa $O(1/n)$. Ambos conservan la cota uno en las sumas por filas y por columnas.

**Paso al promedio empírico.** La dimensión del espacio es $n^4$. Al expandir la traza de $\Delta^{10}$, toda palabra con índice de aparición única tiene esperanza nula por independencia y centrado. Las restantes palabras tienen a lo sumo cinco índices distintos y su número es $O(n^5)$. Los factores tienen norma de operador a lo sumo dos, así que
$$
      \mathbb E\|\Delta^5\|_{\rm HS}^2
       =\mathbb E\operatorname{tr}\Delta^{10}
       \le n^{-10}O(n^5)2^{10}n^4=O(n^{-1}).
$$
Por autoadjunción, también $\|\Delta\|_{\rm op}=o(1)$ en probabilidad. Para $l\ge5$ fijo, la diferencia $\widehat P^l-P^l$ tiene núcleo de norma $L^1$ tendente a cero en probabilidad. En efecto el término puro $\Delta^l$ lo tiene por la cota de Hilbert-Schmidt. En cada palabra mixta de $P,\Delta$ escogemos un factor $P$ y lo descomponemos como $P_0+P_1$. El término con $P_0$ tiene norma de Hilbert-Schmidt $o(1)$ al usar la de $P_0$ y la cota de operador de algún $\Delta$. El término con $P_1$ tiene norma $L^1$ de núcleo $O_l(1/n)$ por la suma absoluta a lo sumo dos en filas y columnas de los demás factores.

El núcleo de $P^l$ está a distancia $O(1/n)$ en $L^1$ de uno acotado por $C_*$, reemplazando el primer factor por $P_0$. Por tanto la masa de los caminos de longitud cinco con núcleo empírico mayor que $2C_*$ tiende a cero. Esto vale simultáneamente para longitudes superiores, pues basta descomponer $\widehat P^5$ en su truncación a $C_*$ y un resto positivo de masa $o(1)$ y multiplicar por una potencia de $\widehat P$.

**Restricción.** Cada camino de la tabla finalmente asignada sigue siendo un camino de las permutaciones completas. Sus conteos punto a punto están dominados por los anteriores, lo que prueba la segunda afirmación. Podemos escoger realizaciones para las que todas las conclusiones se cumplan.

La parte empírica de esta prueba vale para cualquier ley de involuciones sobre $n^4$ puntos cuyo núcleo poblacional sea aproximable de esa manera en un paso. La dispersión es compatible con la señal de los productos escalares. Para pasar de ahí a la pregunta general habría que usar que las infracciones de los rectángulos se excluyen por completo.

## Comprobaciones finitas

Con Python 3 y NumPy 2.3.5, `python3 -B verifica_dispersion.py` reproduce la [salida](verifica_dispersion.out) del [verificador](verifica_dispersion.py). En dimensión cuatro se enumeran las $7^6$ matrices alternantes para comprobar las frecuencias de una evaluación bilineal y la cota al fijar dos columnas. Se muestrean los tableros de órdenes 49 y 2401 con semilla 810 y se cuentan los cruces con enteros antes de evaluar las expresiones centradas. En el segundo tablero el signo del promedio centrado es negativo. En el primero todavía es positivo. Las dos muestras no verifican por sí solas los límites, la dispersión o el recuento de octaedros.
