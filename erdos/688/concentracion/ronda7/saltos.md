# Separaciones entre centros en filas arbitrarias

Prueba escrita. En una cobertura que agote la capacidad, para casi toda fila pequeña y casi toda separación entera en la fila es necesario que muchos pares de centros de gran grado ocupen exactamente esa separación. Se puede elegir la lista de separaciones adversamente después de examinar la fila. El número de excepciones es una potencia de tamaño aproximadamente la cuarta parte del exponente de la longitud. Al usar diferencias de dos listas se puede reducir aún más el umbral.

## 1. Estimación local de una máscara de desplazamientos

Sean $1/e<u<v<0.38$, $P=n^v$, $R=n^u$, $L\asymp n^{1-z}$ para $u\le z\le v$ y $D=P^2/L$. En intervalos de índices de longitud $O(L)$ consideramos grados $d,d'$ de dos colecciones de clases arbitrarias, a lo sumo una por primo en $(R,P]$ en cada colección. Se prolongan por periodicidad de cada sumando a todos los índices. Sus masas recíprocas son $s,s'$. Escribimos $\mathbb E_I$ para la suma sobre $I$ dividida por $L$, incluso para intervalos cortos. Para $J\subseteq[-2L,2L]\cap\mathbb Z$ no vacío pongamos $A_J F(i)=|J|^{-1}\sum_{j\in J}F(i+j)$, $M=|J|$. Uniformemente para cualquier intervalo $I$ de longitud $O(L)$ se tiene
$$
 \mathbb E_I |A_J d'-s'|^2\ll D(1/M+1/R).\tag{1}
$$
En efecto, al desarrollar cada sumando centrado en sus frecuencias $k/q$, $1\le k<q$, la suma de cuadrados de coeficientes es, por Parseval, a lo sumo
$$
 \frac1{M^2}\sum_{j,j'\in J}
 \sum_{q\mid j-j',\ q\text{ de la segunda colección}}1/q
 \ll 1/M+1/R.
$$
Para $j=j'$ usamos la masa acotada y para $j\ne j'$ el número acotado de factores grandes de la diferencia. La gran criba dual por separación $P^{-2}$ da (1), incluyendo la separación circular. Basta también la versión elemental con factor $\log n$, absorbible en los márgenes de potencia que siguen.

El [segundo momento recortado](../ronda6/altaSinPerdida.md) aplicado con longitud de referencia $L$ da en $I$ una descomposición $d=g+h$ no negativa con
$$
 \mathbb E_I g^2\ll \sqrt D,\qquad \mathbb E_I h\ll P/L.\tag{2}
$$
En efecto se cubre $I$ por un número acotado de intervalos de longitud $L$ redondeada, cada franja diádica tiene extremo inferior mayor que $\sqrt L$ y superior menor que $L^{0.65}$ con holgura. Se puede usar directamente la cota (3) de esa nota. Aquí y abajo solo se usan constantes uniformes en el compacto dado.

Un conjunto de $M$ índices de diámetro $\le 4L$ recibe a lo sumo $O(P+M\sqrt P)$ aciertos de $d'$. Si $N$ es ese total y $u_q$ los recuentos por primo,
$$
 N^2/P\le\sum u_q^2\le N+M^2,
$$
pues dos índices comparten a lo sumo un primo, por $R^2>4L$. Así $\|A_J d'\|_\infty\ll P/M+\sqrt P$. Al pagar la parte $g$ por Cauchy con (1) y la parte $h$ por este supremo se obtiene
$$
 \boxed{\mathbb E_I d\,|A_J d'-s'|
 \ll D^{3/4}(M^{-1/2}+R^{-1/2})+D/M+P^{3/2}/L.}\tag{3}
$$
El miembro derecho ahorra una potencia de $n$ si $M\ge n^\epsilon D^{3/2}$ para $\epsilon>0$ fijo. En efecto $3(3v-1)/2<u$ y $5v/2<1$. Se admite cualquier elección de las dos familias de clases y de la máscara en cada fila. Incluso se pueden contar etiquetas de destino distintas para cada salto sustituyendo en (1) cada acierto en $q$ por un peso $w_{j,q}$ de módulo a lo sumo uno y centrando por su propia media. Parseval se mayoriza con los valores absolutos de los pesos y el supremo usa la misma dominación.

## 2. Recortes y bordes

Numeremos ambas filas por $[1,L]$, con $L$ entero, y pongamos $F=d1_{[1,L]}$, $F'=d'1_{[1,L]}$. Sean $0\le Z\le F$, $0\le Z'\le F'$ con
$$
 \sum (F-Z)+\sum(F'-Z')=o(L).
$$
Afirmamos que para cualquier $J\subseteq[-L,L]\cap\mathbb Z$ de tamaño $M\ge n^\epsilon D^{3/2}$,
$$
 \boxed{\frac1M\sum_{j\in J}
 \left|\frac1L\sum_i Z(i)Z'(i+j)-ss'(1-|j|/L)\right|=o(1).}\tag{4}
$$
Primero acotamos la media **con signo** de las diferencias. Los recortes cuestan $o(1)$ por (3) en un sentido y en el otro. Por ejemplo la pérdida en el primer factor es a lo sumo
$$
 s'\sum(F-Z)/L+\mathbb E_{[1,L]}d\,|A_J d'-s'|.
$$
Para $F,F'$ fijamos un entero $B$ y dividimos $J$ por signo y por partes enteras de $B|j|/L$. Los grupos de tamaño $<n^{\epsilon/2}D^{3/2}$ tienen aporte conjunto $o(1)$ a la media por positividad, completándolos a ese umbral redondeado y usando (3) sin cortar $d'$ en los bordes. Para un grupo mayor, los intervalos $[1,L]\cap[1-j,L-j]$ están encajados y sus longitudes difieren en $\le L/B+1$. Por positividad se encierra la suma entre las correspondientes al intervalo mínimo y máximo. Para cada uno de esos intervalos fijos $I$ la media normalizada vale $s'\mathbb E_I d+o(1)=ss'|I|/L+o(1)$ por (3) y el error $O(P/L)$ al contar clases. Hacer tender $B$ a infinito concluye la media con signo. Para el valor absoluto basta separar los dos signos del error en $J$, aplicando de nuevo la estimación anterior con margen $\epsilon/2$ si el tamaño lo permite, y completando el grupo si es menor.

En particular para cualquier tolerancia fija positiva hay menos de $n^\epsilon D^{3/2}$ saltos con error superior a ella para $n$ grande. El recorte admite pérdida relativa $o(1)$ sin exigir tasa respecto de la potencia.

## 3. Diferencias de dos máscaras

Para $J_1,J_2\subseteq[0,L]\cap\mathbb Z$ con ambos tamaños $\ge n^\epsilon D$, se tiene
$$
 \frac1{|J_1||J_2|}\sum_{a\in J_1,b\in J_2}
 \frac1L\sum_i Z(i)Z'(i+b-a)
 =
 \frac{ss'}{|J_1||J_2|}\sum_{a,b}(1-|b-a|/L)+o(1).\tag{5}
$$
Aquí el error se da sobre la media con signo. En efecto para $Z=F$ se cumple
$$
 \left\|A_{J_1}F-s A_{J_1}1_{[1,L]}\right\|_2=o(1)
$$
con norma sobre todos los índices, normalización por $L$. Para comprobarlo dividimos $J_1$ en $B$ tramos de ancho $\le L/B+1$ como antes. Para cada tramo grande aplicamos (1) sin bordes sobre $[-L,2L]$. El corte en la fila cambia la comparación solo en los dos bordes de ancho $\le L/B+1$, donde la media recortada está dominada por la completa, de norma $O(B^{-1/2})+o(1)$ allí por (1). Fuera de esos bordes el tramo entra entero en la fila o queda entero fuera. Los tramos pequeños se completan como en §2, ahora al umbral $n^{\epsilon/2}D$ y usando (1). La norma enunciada resulta por desigualdad triangular y $B\to\infty$. El mismo resultado vale para $Z$ porque $A_{J_1}(F-Z)$ tiene norma uno $o(1)$ y está dominada por una función acotada más un error de norma dos $o(1)$. En detalle, si $0\le U\le s+|E|$, entonces $\|U\|_2^2\le s\|U\|_1+\|U\|_2\|E\|_2$. La prueba es idéntica para la segunda máscara. Multiplicar y sumar en el origen común da (5).

## 4. Consecuencia en la frontera

Sea $c_n\to1/e$ y supongamos cubierto $[1,n]$ salvo $o(n)$ posiciones. Tomemos cualquier franja de primos de exponentes entre $u,v$ de masa separada de cero, y en cada fila elegida $r$ de esa franja numeremos los puntos $x=x_0+ir$ en orden creciente. Tenemos $L=n/r+O(1)$. En §1 tomamos como clases las inducidas por los restantes primos de la franja. Podemos usar solo los de una subfamilia prefijada de masa separada de cero, con la misma exclusión de $r$. Por el resto chino y la concordancia de [listas §6](../ronda3/listas.md), salvo $o(n)$ pares ordenados de impactos, los centros tienen grado $\ge T_n\to\infty$ y concordancia relativa $o(1)$ simultánea con cualquier número fijo de otras familias pequeñas prefijadas de masa separada de cero. En efecto los grados bajos cuestan $O(T_n W)$ con el exceso $W=o(n)$ y $T_n$ suficientemente lento. Los desacuerdos se retiran por la cota cuadrática de listas, como en [rigidez §4](../ronda5/rigidez.md). Al sumar las pérdidas sobre $r$ se cuenta a lo sumo esa cantidad de pares ordenados. Por Markov fuera de filas de masa recíproca $o(1)$ las pérdidas son $o(L)$, de modo que sirven de recortes para §§2–3.

Por tanto fuera de esas filas y para cualquier $\theta>0$ fija, salvo menos de $n^{3(3v-1)/2+\epsilon}$ saltos enteros $|j|\le (1-\theta)L$, hay centros concordantes separados exactamente por $jr$ en la fila. Incluso el recuento ponderado por los grados de los otros primos en cada extremo tiene el término principal de (4) con error $o(L)$, escogiendo la tolerancia suficientemente despacio y absorbiendo los redondeos en el margen. Al acercar la franja a $1/e$ el exponente límite de las excepciones es $0.15545748\ldots$. Además el conjunto de excepciones por ausencia de centros no puede contener $J_2-J_1$ con ambas listas de tamaño $\ge n^{3v-1+\epsilon}$ y todas las separaciones en ese rango, por (5). El exponente correspondiente baja a $0.10363832\ldots$.

El argumento da también recuentos entre dos filas de igual longitud, incluso con distintas clases y distintos primos de paso siempre que ambas tengan esa longitud disponible y las pérdidas sean $o(L)$. El control de las diferencias no obliga por sí solo a ocupar una proporción positiva de las posiciones. Con pesos uniformes sobre un conjunto de tamaño algo mayor que $\sqrt L$ se pueden realizar ya todas las diferencias centrales como conjunto.
