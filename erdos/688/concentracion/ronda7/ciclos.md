# Ciclos y caminos paralelos en ventanas cortas

Ronda 7. Trabajamos en el corte $c_n\to1/e$ con cobertura salvo $o(n)$ posiciones. La conclusión da relaciones exactas entre productos de dos primos, con coeficientes subpolinómicos y con los centros y las etiquetas controlados a la vez. La prueba usa que toda separación en una clase común es múltiplo del producto.

## 1. Resultado

Fijemos $1/e<u<v<1/2$, y sea $S$ cualquier subfamilia de los primos en $[n^u,n^v]$ de masa recíproca separada de cero. Se puede fijar asimismo una lista finita de familias admisibles de masa separada de cero hasta $\sqrt n$. Escribimos $L=\log n$, $l=\log L$ y
$$
 K=\left\lceil\exp(2L/l)\right\rceil,\qquad h=\lfloor L/l^2\rfloor.
$$
Para cada $A>0$ fijo y $n$ suficientemente grande existen dos parejas extremas de primos de $S$, un entero $2\le j\le h$ y al menos $L^A$ caminos paralelos de longitud $j$ entre ellas. Cada camino tiene la forma
$$
 e_0,\ x_1,\ e_1,\ x_2,\ \ldots,\ e_{j-1},\ x_j,\ e_j.
$$
Los $e_i$ son parejas no ordenadas de primos distintos de $S$, y los $x_i$ son posiciones en $[1,n]$.

1. Los extremos $e_0,e_j$ son comunes a todos los caminos. Las parejas internas son todas distintas. Ninguna de las parejas distintas comparte primo, incluso entre caminos.
2. Todos los $x_i$ son distintos, incluso entre caminos. Entre los primos de todas las parejas elegidas, los que aciertan en $x_i$ son **exactamente** los cuatro de $e_{i-1}$ y $e_i$ de ese camino. En la familia completa $S$ los grados de todos esos puntos están en $[T,2T)$ para un mismo $T=T_n\to\infty$. Los grados en las demás familias fijadas, divididos por sus respectivas masas, coinciden con el de $S$ dividido por su masa salvo error relativo $o(1)$.
3. Todos los contactos de cada pareja $e=\{p,q\}$ pertenecen a una misma ventana de a lo sumo $K$ términos consecutivos de su clase común. En particular, si $x,y$ son dos de sus contactos, $y-x=k p q$ con $0<|k|<K$.

Dos de los caminos producen un ciclo de $2j$ parejas. Al recorrerlo obtenemos
$$
 \boxed{\sum_{i=1}^{2j} k_i p_i q_i=0,\qquad 0<|k_i|<K,}
$$
con $4j$ factores primos distintos y todos los sumandos realizados por diferencias sucesivas de centros. Las trayectorias completas están en un intervalo de longitud $\le (2h+1)Kn^{2v}+1=o(n)$. Para cada $\epsilon>0$ fijo también se puede tomar $K=\lceil n^\epsilon\rceil$ y $h$ **constante** suficientemente grande según $\epsilon$, si $\epsilon<1-2v$.

## 2. Escala y poda

Por la concordancia de [listas §6](../ronda3/listas.md) en la forma de [capas §2](../ronda5/capas.md), los puntos de grados crecientes y concordantes llevan una masa $\gg n$ para el peso $\binom{d(x)}2$, donde $d$ es el grado en $S$. En efecto el resto chino da masa total $\asymp n$, los grados acotados lentamente cuestan $o(n)$ por la redundancia global $o(n)$, y la discrepancia relativa se excluye por el acuerdo cuadrático normalizado. Por partición diádica hay un conjunto $H$ de estos centros en un nivel $T\le d<2T$ con
$$
 W=\sum_{x\in H}\binom{d(x)}2=\alpha n,\qquad \alpha\gg 1/L.
$$

Para cada pareja $e=\{p,q\}$ dividimos su clase común en ventanas disjuntas de $K$ términos consecutivos salvo el último tramo de tamaño $\le K$. Hay a lo sumo $C n/K$ ventanas en total por el resto chino y la masa acotada de $S$, ya que $n^{1-2v}\gg K$. La incidencia entre ventanas y puntos de $H$ tiene exactamente $W$ aristas. Todo primo de $S$ ajeno a la pareja de una ventana acierta a lo sumo en un punto de ella, pues tres primos de $S$ tienen producto mayor que $n$. Dos ventanas distintas comparten a lo sumo un punto, también cuando sus parejas coinciden.

Eliminamos sucesivamente ventanas de grado inferior a $c\alpha K$ y puntos de grado inferior a $cT^2$, para una constante fija $c>0$ suficientemente pequeña. Como $|H|\ll W/T^2$, se eliminan menos de $W/2$ aristas y quedan $\gg\alpha n/K$ ventanas. Conservamos las incidencias supervivientes, con grados máximos $K$ y $2T^2$, respectivamente.

## 3. Abundancia de caminos sin incidencias adicionales

Consideramos caminos entre ventanas, con un contacto por paso. Dentro de un camino exigimos ya las condiciones 1 y 2, en particular que cada contacto contenga exactamente las etiquetas de sus dos ventanas adyacentes entre todas las elegidas. Desde una ventana superviviente y con una historia válida de longitud menor que $h$, quedan $\gg\alpha K T^2$ prolongaciones válidas.

Para verlo, en la ventana actual descartamos todos los contactos anteriores y los contactos que reciban etiquetas anteriores ajenas a la ventana. Son $O(h)$ por la unicidad anterior. Al elegir la siguiente pareja a través del nuevo contacto $x$ se prohíben los dos primos de la ventana actual, de coste $O(T)$ entre las parejas incidentes. Faltaría evitar que un nuevo primo acertase en un contacto anterior $y$.
Si $T\le h^2$, descartamos previamente en la ventana actual también los puntos que reciban algún primo de $S$ de cualquiera de esos $y$, salvo los dos de la ventana actual. Cuesta $O(hT)=O(h^3)=o(\alpha K)$ puntos. Si $T>h^2$, para cada $x$ elegido y cada $y\ne x$ hay a lo sumo dos primos compartidos porque dividen $x-y$. Se excluyen así $O(hT)=o(T^2)$ nuevas parejas incidentes en $x$. En esta última estimación, si $h$ es fijo usamos $T\to\infty$. Los grados mínimos de la poda dan la afirmación en ambos casos.

Poniendo $B=2KT^2$, el número total de caminos válidos de longitud $h$ es al menos
$$
 c_1\alpha(n/K)(c_1\alpha B)^h. \tag{1}
$$

## 4. Multiplicidad entre extremos sin caminos paralelos

Sea $m=\lceil L^A\rceil$. Supongamos que en ningún largo $2\le j\le h$ se realizan $m$ caminos simultáneos como en el resultado. Para $1\le j\le h$ llamemos $M_j$ al máximo de caminos válidos individuales de longitud $j$ entre dos ventanas fijadas. Tenemos $M_1\le1$. Probaremos para $j\ge2$ que
$$
 M_j\le C m h^2
 \max_{1\le i\le\lceil j/2\rceil}
 B^{i-1} T^2 M_{j-i}. \tag{2}
$$

Fijemos extremos con al menos un camino y elijamos una colección maximal de caminos simultáneamente válidos. Hay menos de $m$. Cada candidato debe tener algún conflicto con uno de ellos, incluyendo como conflicto coincidir con uno de los elegidos. Hay tres posibilidades, orientando el candidato desde el extremo más cercano a la posición del conflicto. La reversión conserva la validez y las cotas.

* Algún contacto $x_i$ del candidato repite un contacto de la colección. Se prescriben este punto y su índice. Hay $\le B^{i-1}$ prefijos hasta la ventana anterior, pues cada paso permite $\le B$ elecciones. En el punto fijado hay $\le2T^2$ nuevas ventanas y el resto cuesta $M_{j-i}$.
* Alguna pareja interior del candidato en el índice $i$ contiene un primo $r$ de una pareja interior anterior, o un primo cualquiera de $S$ que acierta en algún contacto de la colección. Hay $O(mhT)$ posibilidades para $r$. Para cada prefijo de longitud $i-1$, la última ventana del prefijo no puede contener $r$ como etiqueta si el candidato es válido. Por tanto su contacto con $r$ está determinado de manera única. Para la nueva pareja que contiene $r$ quedan a lo sumo $2T$ opciones y cada una determina su ventana por el punto. El sufijo cuesta $M_{j-i}$.
* Un contacto $x_i$ del candidato recibe un primo de una pareja interior de la colección. Si ese primo se elige también en el candidato es el caso anterior. En otro caso, dada la ventana precedente, hay de nuevo a lo sumo un punto posible y en él $\le2T^2$ nuevas ventanas.

Los contactos con las etiquetas de los extremos comunes ya están controlados por la validez individual. Al sumar sobre los índices y las dos orientaciones se obtiene (2). El factor $T$ del número de primos en un contacto previo en el segundo caso se compensa por exigir ese primo en la pareja nueva.

Dividiendo por $B^j$ en (2), como $j-i\ge\lfloor j/2\rfloor$, se deduce por inducción
$$
 M_j\le B^j (C' m h^2)^j K^{-1-\lfloor\log_2 j\rfloor}. \tag{3}
$$
En el caso inicial basta $B\ge K$. En cada paso de inducción se gana $T^2/B=1/(2K)$, y $\lfloor\log_2(j-i)\rfloor\ge\lfloor\log_2 j\rfloor-1$.

## 5. Conclusión

Contamos los caminos de (1) por sus dos ventanas extremas. Junto con (3) obtenemos
$$
 K^{1+\lfloor\log_2 h\rfloor}\le C(n/K)\alpha^{-1}
 (C' m h^2/(c_1\alpha))^h.
$$
El logaritmo del lado derecho es a lo sumo $L+O_A(h l+l)=(1+o(1))L$. El del izquierdo es $\ge(2/\log 2-o(1))L$, imposible. Para $h$ constante y $K=\lceil n^\epsilon\rceil$ basta $\epsilon(1+\lfloor\log_2 h\rfloor)>1$. Esto termina la prueba.

El argumento no demuestra por sí solo incompatibilidad de la cobertura. La identidad entera debe satisfacerse junto con las clases elegidas y con las condiciones simultáneas de todos los caminos. Contar todas las soluciones abstractas de la identidad omitiría esas condiciones.
