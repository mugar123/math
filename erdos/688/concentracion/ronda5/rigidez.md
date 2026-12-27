# Árboles de colisiones en la frontera de capacidad

Reducción necesaria para $1/e$. La franja de primos puede estrecharse tanto como haga falta después de fijar la pérdida de exponente. Se obtiene la ley conjunta, en variación total, de tantas etiquetas de primos como se quiera a lo largo de un árbol fijo. Cada etiqueta puede guardar casi todos los dígitos del primo, módulo un entero fijado. El camino va cambiando de fila en centros de multiplicidad creciente. Se pueden excluir previamente los puntos donde los solapamientos de distintas franjas no concuerdan. No se deduce una contradicción incondicional.

## 1. Parámetros y transiciones

Pongamos $c=1/e$. Fijamos $0<\delta<c$ y elegimos $\epsilon>0$ suficientemente pequeño en función de $\delta$. Sean
$$
 b=c-\epsilon,\qquad u=c+2\epsilon,\qquad K=\lfloor n^b\rfloor,\qquad P=\lfloor n^u\rfloor,
 \quad I=\{p\text{ primo}:n^{c+\epsilon}<p\le P\}.
$$
Escribamos $R_p$ para la clase elegida de $p$, $d(x)=\sum_{p\in I}1_{R_p}(x)$ y $s=\sum_{p\in I}1/p$, que tiene límite positivo. Todas las clases se prolongan periódicamente fuera de $[1,n]$ cuando se estudian medias.

Los estados y las flechas son
$$
 V=\{(p,x,r): p\ne r\in I,\ p\in I,\ 1\le x\le n,\ x\in R_p\cap R_r\},\qquad
 (p,x,r)\longrightarrow (r,x+jr,q),\quad 1\le j\le K.
$$
Se exige que el estado de llegada pertenezca a $V$. El cardinal $N=|V|=(s^2+o(1))n$ por el resto chino. Nótese que $q\ne p$, pues $j<p$. La flecha queda determinada por los dos estados.

Para $1\le A\le n^{c-\delta}$ fijado, la ley de referencia de la etiqueta $q\bmod A$ es
$$\lambda_A(a)=s^{-1}\sum_{q\in I,\ q\equiv a\ (A)}1/q.$$
Los módulos pueden depender de $n$. El resultado no requiere equidistribución de primos en progresiones.

**Conclusión.** Supongamos que en una sucesión con corte $c_n\to c$ quedan $o(n)$ puntos sin cubrir. Hay un subgrafo, obtenido borrando $o(nK)$ flechas, en que todos los grados de entrada y salida son a lo sumo $sK$, y toda flecha conecta dos centros de grado $\ge J_n\to\infty$. Además se puede exigir la concordancia de §4 en todos esos centros. Para cualquier árbol fijo de $\ell$ aristas orientadas desde la raíz, el número de aplicaciones a este subgrafo que respetan las flechas es
$$ (1+o(1))N(sK)^\ell. $$
Bajo la ley uniforme de esas aplicaciones, la distribución conjunta del estado raíz y de las $\ell$ etiquetas de llegada $q\bmod A$ dista $o(1)$ en variación total del producto de la ley uniforme en $V$ y $\ell$ copias de $\lambda_A$. De hecho en cada arista se permite un módulo prefijado distinto. También se permiten árboles orientados arbitrariamente si en cada recorrido a contraflecha se observa el primo nuevo del extremo inicial de la flecha. Se puede exigir que los centros de vértices distintos del árbol sean distintos.

## 2. Momentos altos con un primo restringido

Usamos la demostración de [cuarto momento](../ronda3/cuarto.md) para el momento $2m$ con $m\ge 2$ entero fijo. Tomamos $r\in I$, $a\bmod A$ y
$$
 F_{r,a}(x)=\frac1K\sum_{j=1}^K
 \sum_{q\in I\setminus\{r\},\ q\equiv a\ (A)}
 (1_{R_q}(x+jr)-1/q).
$$
Afirmamos que
$$
 \sum_{r\in I}\frac1n\sum_{x=1}^n
 \left(\sum_{a\bmod A}|F_{r,a}(x)|\right)^{2m}
 \ll n^{o(1)}\left[
 P(A/K)^m+(P/K)^{2m-1}\left(\frac AK+\frac{P^3}{nK}\right)
 \right]. \tag{1}
$$
La estimación vale también con signo negativo y para orígenes en cualquier intervalo de longitud $n$.

En detalle, por Hölder basta sumar los momentos individuales con factor $A^{2m-1}$. Para un solo $a$ las parejas $(q,k)$ de Fourier tienen $0<|k|\le q/2$, peso
$$ b_{q,k}\le \min(1/q,1/(K|k|)),$$
y suma por primo $\ll (\log n)/K$. La frecuencia en $x$ es $k\bar r_q/q$. La mayorante de Fourier compacta de cuarto.md obliga, con signos $\sigma_i$ y $M=\prod_{i=1}^{2m}q_i$, a que exista $|t|\le M/(4n)$ con
$$ rt\equiv M\sum_i\sigma_i k_i/q_i\pmod M.$$
Si la suma de las fracciones no es entera hay a lo sumo $n^{o(1)}$ elecciones para $r$ por divisores, pues $rt$ está determinado y no nulo, y la suma dista a lo sumo $P/(4n)$ de un entero. Las primeras $2m-1$ parejas tienen coste por pareja $\ll (P/(AK))\log n$ por cardinalidad. Fijado el último $k$, las fracciones $k/q$ en esa clase tienen separación en la recta al menos $|k|A/P^2$. El arco permitido se parte a lo sumo en dos intervalos. El coste de la última pareja se acota entonces por
$$
 \ll\sum_{1\le k\le P}\frac{1}{Kk}\left(1+\frac{P^3}{n k A}\right)
 \ll \frac{\log n}K+\frac{P^3}{n A K}.
$$
Esto da el segundo término de (1) al sumar los $A$ grupos y multiplicar por $A^{2m-1}$, con el factor $P^3$ indicado por la separación.

Si la suma es entera, cada primo aparece al menos dos veces. Para un primo de multiplicidad $h\ge2$, se suman $h-1$ índices libremente y el último está determinado módulo ese primo, con peso $\le1/q$. La suma en $q$ restringida a la clase es $\ll (\log n)/A$ para el peso $1/q$, por intervalos diádicos y $A\le\min I$. Con $l\le m$ primos distintos resulta, salvo logaritmos, $P A^{-l} K^{-(2m-l)}$ antes de sumar los grupos. Tras la suma y Hölder da $P(A/K)^{2m-l}\le P(A/K)^m$, como se quería.

Elegimos $m$ con $m\delta>c$, luego $\epsilon$ tan pequeño que sean negativas las tres cantidades
$$
 u+m(c-\delta-b),\qquad
 (2m-1)(u-b)+c-\delta-b,\qquad
 (2m-1)(u-b)+3u-1-b.
$$
Esto es posible porque al poner $\epsilon=0$ resultan $c-m\delta,-\delta,2c-1$. Así (1) tiene ahorro de potencia.

## 3. Pasar de orígenes ordinarios a estados

Denotemos $D_r(x)=d(x)-1_{R_r}(x)$ y $E_r(x)=\sum_a |F_{r,a}(x)|$. En el conjunto de pares $(r,x)$ con $r\in I$, $x\in R_r$ e $x$ en un intervalo de longitud $O(n)$ usamos masa $1/n$ por par, de total acotado. Por (1), $\|E\|_2=o(1)$ en ese espacio. Queremos
$$
 \frac1n\sum_r\sum_{x\in R_r\cap[1,n]}D_r(x)E_r(x)=o(1). \tag{2}
$$
Para ello sea $H=\lfloor K n^{-\epsilon}\rfloor$ y escribamos $U_r^\pm(x)=H^{-1}\sum_{i=1}^HD_r(x\pm ir)$. El caso $A=1,m=2$ de (1) con $H$ en lugar de $K$ da $\|U^\pm\|_2=O(1)$, reduciendo $\epsilon$ si hace falta. Para $1\le i\le H$,
$$ E_r(x)\le E_r(x+ir)+\frac HK\big(U_r^+(x)+U_r^+(x+Kr)\big).$$
En efecto solo cambian los dos bordes de la ventana, sin cambio en las medias teóricas por clase. En el primer término, promediando en $i$ y desplazando los orígenes, la suma ponderada queda acotada por $\|U^-\|_2\|E\|_2=o(1)$ en un intervalo ampliado. En el segundo, las medias de $D_r(x)U_r^+(x+Lr)$ para $L=0,K$ están acotadas. Para verlo se tiene
$$
 U_r^+(x+Lr)\le 2\widetilde U_r^+(x+(L-i)r)
 \qquad(1\le i\le H)
$$
donde $\widetilde U$ usa $2H$. Al promediar y trasladar $x$ a $x-ir$, se obtiene una media de $U_r^+(x)\widetilde U_r^+(x+Lr)$, acotada por Cauchy. Todas las ampliaciones cuestan un número acotado de intervalos de longitud $n$ pues $KP=o(n)$. Esto prueba (2) sin pérdida en el exponente del módulo. La misma prueba vale al invertir el signo.

Si contamos salidas de cada estado por etiquetas, (2) significa que tras dividir los recuentos por $sK$ la distancia $\ell^1$ a $\lambda_A$ es $o(1)$ en promedio sobre $V$. La exclusión de $q=r$ en la media teórica cuesta a lo sumo $1/(s\min I)$. Para truncar las ventanas en $[1,n]$ se observa que los estados en los bordes de tamaño $KP$ son $O(KP+P^2)=o(n)$ por el resto chino. Por la cota sin truncar también emiten $o(nK)$ flechas. La inversión de signo da la misma conclusión para las entradas.

## 4. Recorte y concordancia

Supongamos ahora cobertura salvo $o(n)$ con corte $c_n\to c$. El exceso global es $W=o(n)$ por capacidad. Los estados de grado $d<J_n$ cuestan a lo sumo $J_n W=o(n)$ si $J_n\to\infty$ suficientemente despacio. También se descartan los de $d>n^{0.15}$, pues
$$
 \sum_{x\le n}d(x)^3\ll n+P^3
$$
por recuento de ternas de primos distintos, de producto mayor que $n$. Elegimos $\epsilon$ con $3u<1.15$.

A la vez, para cualquier lista fija de familias $T$ de primos admisibles de hasta $\sqrt n$, cada una de masa $s_T$ separada de cero, en todos los centros conservados se puede exigir
$$ d_T(x)=(s_T/s+o(1))d(x). $$
En efecto por [OverlapAgreement](../../OverlapAgreement.lean) la media cuadrática de $(d_T-1)_+/s_T-(d-1)_+/s$ tiende a cero. Sobre $d\ge J_n$, al tomar excepciones relativas con umbral que tiende lentamente a cero, la suma de $d(d-1)$ en ellas es $o(n)$. El sumando unidad se absorbe por $J_n\to\infty$. La misma conclusión se extiende por diagonalización a listas de tamaño creciente suficientemente despacio, dada la uniformidad de la cota de Lean para masas separadas de cero. Esta concordancia permite además marcar cada centro del árbol con una tupla fija de aciertos distintos de franjas prescritas. Si, al visitar el centro, se sortea cada primo uniformemente entre los aciertos disponibles de su franja, la ley de pertenencia a cualquier partición fija en un número acotado de grupos de masas positivas converge a sus proporciones armónicas, aun condicionando en todas las marcas previas. Se excluyen las etiquetas de primos ya utilizadas por el árbol, en número acotado. Esta última afirmación sobre marcas en el mismo centro no se extiende aquí a un número polinómico de grupos.

Por §3 todos los estados descartados juntos emiten y reciben $o(nK)$ flechas. Tras borrarlas se recortan los excesos de salida y luego de entrada sobre $\lfloor sK\rfloor$, de coste $o(nK)$ por §3. La propiedad de aproximación en $\ell^1$ media se mantiene para todas las etiquetas porque el coste por flecha borrada es $1/(NsK)$. La operación de poda se puede realizar independientemente del módulo.

## 5. Iteración y prueba de la ley conjunta

Dividimos la matriz de adyacencia podada por $sK$, obteniendo $B$ con sumas de filas y columnas a lo sumo uno. Usamos $B$ para aristas a favor y $B^t$ en sentido inverso. Enraizamos el árbol y añadimos los vértices en cualquier orden con el progenitor antes que cada hijo. Partimos de la medida uniforme en $V$ y en cada arista multiplicamos por la entrada de la matriz correspondiente. La marginal subprobabilística en cada vértice está dominada por la ley uniforme. Para los antiguos esto se sigue de las sumas por filas y para el hijo nuevo de las sumas por columnas.

En cada etapa, al olvidar el estado nuevo salvo su etiqueta, el error $\ell^1$ frente a adjuntar la ley $\lambda_A$ independiente es a lo sumo la discrepancia media de §3, por la dominación de la marginal del progenitor. Se pueden conservar todos los datos anteriores en esa comparación. Por inducción el error para el estado raíz y la lista de etiquetas es $o(1)$, incluida la masa perdida. La masa de cada aplicación es exactamente $1/(N(sK)^\ell)$, lo que prueba la fórmula y permite normalizar. Si al añadir un hijo se prohíbe cualquiera de los centros vistos, cada centro prohibido determina a lo sumo un $j$ y aporta a lo sumo $n^{0.15}/(sK)=o(1)$ de masa. En la misma etapa cada primo nuevo prohibido aporta a lo sumo $1/(sK)$, ya que el periodo excede $K$. Así también se pueden exigir distintos todos los primos introducidos.

## 6. Prueba concreta que bastaría para romper la capacidad

Por ejemplo, fijemos $\delta=0.01$, $m=40$ y $\epsilon=10^{-5}$. Las tres expresiones de §2 son negativas. Se puede tomar $A=\lfloor n^{c-0.01}\rfloor$. La implicación determinista siguiente sería suficiente. Para algún árbol fijo, si una familia $I$ tiene exceso $o(n)$, para una proporción positiva de raíces de $V$ las aplicaciones con centros de grado creciente y distinto omiten una masa armónica de etiquetas conjuntas separada de cero. Por lo demostrado aquí, esa omisión es imposible en la frontera de capacidad. Incluso bastaría demostrarlo añadiendo las condiciones de concordancia con cualquier número fijo de franjas auxiliares. La masa omitida se puede elegir en función de la raíz, sin pérdida por el número de raíces.

Hay una limitación cuantitativa. De cada estado salen unas $sK$ flechas, mientras que las etiquetas se reparten entre $A=o(K)$ posibilidades. Los pasos de sitios distintos del árbol se comportan como elecciones independientes en este cociente, pero todavía sobran $n^{\delta-\epsilon+o(1)}$ elecciones por etiqueta en promedio. Igualar los dos exponentes sin ahorro adicional rompe ya el término diagonal de (1). Por ello el mero recuento de hojas no contradice la hipótesis.
