# B-118 · Pérdida de tamaño $n^{1-o(1)}$ con todos los primos altos

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión. Usamos la construcción demostrada en [B-117](../subgrupos/informe.md), incluidas sus cotas de separación.

## 1. Resultado

Sean $P$ **todos** los primos en $(n/2,n]$, $m=|P|$ y $F,I$ los máximos fraccionario y entero para $P$ de B-117. Sea $g=\lfloor n\exp(-20\sqrt{\log n})\rfloor$ y $u=\mathbf 1_{\{n\text{ primo}\}}$.

**Teorema.** Para todo $n$ suficientemente grande existe $H\subseteq[n]$ tal que
$$
 |H|=F(H)=2m-g-u,\qquad
 I(H)=2m-2g-u.
$$
En particular $F(H)-I(H)=g=n\exp(-O(\sqrt{\log n}))$. Si $G_n$ denota el mayor déficit sobre todos los $H$, entonces $\log G_n/\log n\to1$ por la cota trivial $G_n\le n$. El ejemplo aún tiene déficit $o(n/\log n)$, y no resuelve si $G_n=o(n/\log n)$. El conjunto $H$ se prescribe libremente.

## 2. Cómo basta proteger cinco familias de diferencias

Conservamos los $8g$ puntos de ciclos de B-117 y su conjunto $S$ de $5g$ diferencias primas. No incluimos aún los puntos aislados. Para cada
$$
 q\in Q=\{p\in P:p<n\}\setminus S
$$
construiremos dos puntos $x_q$ e $y_q=x_q+q$ en $[n]$, todos distintos y distintos de los de los ciclos, de manera que **ninguna diferencia en $S$ tenga un extremo entre los puntos añadidos**. Se toleran todas las diferencias ajenas a $S$.

Se añaden al final $g+u$ puntos arbitrarios distintos y libres en $[0{,}45n,0{,}55n]$. Son aislados para $S$ por distancia. Hay sitio pues $m=O(n/\log n)$. El tamaño total es
$$
 8g+2(m-5g-u)+g+u=2m-g-u.
$$
Las medias unidades de B-117 cubren los ciclos y $g$ puntos libres. Cada $q\in Q$ cubre su pareja y si $n$ es primo, este cubre el último punto libre. Esto acredita $F=|H|$.

Para un emparejamiento con colores distintos, los de $S$ dan a lo sumo $3g$ pares por B-117 y el resto de los primos da a lo sumo $m-5g-u$, pues no hay dos puntos de $[n]$ a distancia $n$. Se alcanzan $3g+|Q|=m-2g-u$ usando los pares propios. Aplicando la identidad de B-117, $I=\min(|H|,m+\nu)$, se obtiene la igualdad anunciada. En particular la cota superior no supone que las parejas asignadas a $Q$ sean obligatorias en la solución entera.

## 3. Separación de los primos finales y de los residuos

Seguimos con $L,\mathcal C,\Delta,k,B,M,N,W,D,s,a_c,r$ de B-117. Una pareja de diferencia $q>n/2$ siempre va de la mitad baja a la alta. Elegimos un entero $D_0\in[0{,}01n,0{,}02n]$ tal que $|n-q-D_0|>2M$ para todo $q\in P$. Es posible porque los valores excluidos son a lo sumo $m(4M+1)=o(n)$.

Si $n-q<D_0$ y $q\in Q$, ponemos $x_q=\lceil(n-q)/2\rceil$ e $y_q=x_q+q$. Ambas coordenadas son inyectivas porque todos los primos son impares y $n-q\ge1$. Tenemos $x_q\le 0{,}011n$ e $y_q\ge 0{,}989n$. En todos los grupos posteriores, al igual que en los ciclos, los puntos bajos quedan por debajo de $0{,}30n$ y los altos por encima de $0{,}65n$. Así, cualquier diferencia entre mitades con un extremo de este tramo final es mayor que $0{,}625n$, fuera de $S$. Comprobaremos por separado que las coordenadas no se repiten.

Sea $Q_0=\{q\in Q:n-q>D_0\}$. Particionamos los primos $q\in Q_0$, $q\equiv r\bmod M$ en grupos, especificados abajo, en número $O(k+\log B+\log k)=O(\sqrt L)$. A cada grupo y a los dos tipos de ciclos asignamos una etiqueta distinta en $\{1,\ldots,K-1\}$, donde $K$ es el número de estos grupos y tipos más uno. Por tanto $2K<M$ para $n$ grande. En cada uno, todo punto bajo tendrá residuo su etiqueta $t$ y todo punto alto tendrá residuo $t+r$. Así no hay coincidencias ni diferencias de $S$ entre grupos distintos, incluidos los dos tipos de ciclos.

Para los restantes $q\in Q_0$ escribimos $h=(q-r)\bmod M\in\{1,\ldots,M-1\}$. Asignamos a $x_q$ el residuo $b=K$ si $h\le K$ y $b=0$ si $h>K$. El residuo de $y_q$ menos $r$ es $b+h\bmod M$, que en los dos casos queda fuera de $\{0,\ldots,K\}$. De aquí se siguen tres hechos.

* Estos puntos bajos y altos no coinciden con los de ningún grupo de residuo $r$ ni de los ciclos.
* Desde ningún punto bajo de los grupos de $Q_0$ o de los ciclos se obtiene una diferencia de $S$ hacia estos puntos altos.
* Desde estos puntos bajos no se obtiene una diferencia de $S$ hacia ningún punto alto de los grupos de residuo $r$ ni de los ciclos.

En este último conjunto de primos de residuo distinto de $r$, procedemos en cualquier orden, imponiendo
$$
 0{,}45(n-q)\le x_q\le 0{,}55(n-q).
$$
De este modo $x_q<0{,}30n$ e $y_q>0{,}65n$. Hay al menos $0{,}001n/M-1$ opciones del residuo asignado. Cada primo ya tratado en este conjunto o en el tramo final prohíbe a lo sumo dos, una por cada posible coincidencia en la misma mitad. Esto basta porque $m=o(n/M)$.

## 4. Grupos de residuo $r$ lejos de los cinco centros

Los cinco intervalos reales
$$
 J_c=[a_c-M(N-1)/2,\ a_c+M(N-1)/2]
$$
están separados y contienen a $S$ en su unión. Si $q$ está en el complemento, agrupamos por cada uno de sus seis intervalos y por paridad de $(q-r)/M$, con $r$ representado por un entero fijo. Se usan a lo sumo doce grupos. En cada grupo tomamos como $x_q$ el entero de la etiqueta asignada más cercano a $(n-q)/2$, el menor en caso de empate. El error, de módulo a lo sumo $M/2$, es **constante dentro del grupo** porque los primos difieren en múltiplos de $2M$. Las parejas caben en $[n]$ y satisfacen $D_0/2<x_q<0{,}30n$, $0{,}65n<y_q<n-D_0/2$, ya que $n-q>D_0+2M$. Esto evita las coincidencias con los primos finales. Ambas coordenadas son inyectivas en $q$. Para dos primos del grupo, la diferencia cruzada $y_p-x_q=(p+q)/2$ está en el mismo intervalo del complemento por convexidad, fuera de $S$.

## 5. Grupos de residuo $r$ dentro de una ventana

Separamos siempre por $c$. Si $q\in J_c$ y $q\equiv r\bmod M$, escribimos de manera única
$$
 q=a_c+M D(v),\qquad |v_j|\le(B-1)/2.
$$
En cada grupo elegimos $z_t\equiv t\bmod M$ en $[n/10,n/10+M]$. Usaremos dos reglas. En la primera se pone
$$
 x_q=z_t+M D(v),\quad y_q=z_t+a_c+2M D(v).
$$
La diferencia hacia el punto alto de $v$ desde el bajo de $w$ es $a_c+M D(2v-w)$. En la segunda se separa por paridad $e\in\{0,1\}$ de $D(v)$ y se pone
$$
 x_q=z_t-M(D(v)-e)/2,\quad y_q=z_t+a_c+M(D(v)+e)/2.
$$
La diferencia cruzada es $a_c+M(D(v)+D(w))/2$. Ambas reglas producen parejas legales. En efecto $|MD(v)|\le W/2=o(n)$ y $a_c$ dista menos de $W/10$ de algún primo en $[0{,}60n,0{,}625n]$. Los puntos bajos de estos grupos y de los ciclos están en $[0{,}08n,0{,}14n]$ y los altos en $[0{,}67n,0{,}75n]$ para $n$ grande, lejos de los correspondientes puntos del tramo final. Cada coordenada es inyectiva dentro del grupo. Toda diferencia cruzada queda a distancia a lo sumo $3W/2$ del centro, por lo que solo hemos de descartar los valores $a_c+MD(v_i)$ de ese mismo centro.

**Cifras grandes.** Si existe $j$ con $|v_j|>\lfloor B/8\rfloor$, elegimos el primer índice empezando por las unidades. Agrupamos por $j$, signo de $v_j$ y parte entera de $30|v_j|/B$. Son $O(k)$ grupos. Aplicamos la primera regla. Las cifras de $2v-w$ anteriores a $j$ son equilibradas, de módulo a lo sumo $3B/8$. La cifra $2v_j-w_j$ dista menos de $B/30$ de $v_j$. Su módulo está entre $B/8-B/30$ y $B/2+B/30$. No es congruente módulo $B$ con una cifra de módulo a lo sumo $B/20$. Reduciendo sucesivamente módulo $B$ hasta esa cifra se excluye $D(2v-w)=D(v_i)$, sean cuales sean las cifras siguientes.

En lo sucesivo todas las cifras tienen módulo a lo sumo $\lfloor B/8\rfloor$.

**Norma superior.** Agrupamos por el entero $j\ge0$ con $2^j\le\|v\|^2-s<2^{j+1}$. Hay $O(\log k+\log B)$ opciones. Con la primera regla, la igualdad de las diferencias obligaría a $2v-w=v_i$ por unicidad de cifras equilibradas. Pero
$$
 \|2v-w\|^2=2\|v\|^2-\|w\|^2+2\|v-w\|^2>s
$$
por la agrupación diádica.

**Norma igual.** Usamos un solo grupo y la primera regla. La identidad anterior da norma estrictamente mayor si $v\ne w$. Para $v=w$ la diferencia es $q\notin S$.

**Norma inferior.** Usamos la segunda regla en dos grupos según la paridad. Si $D(v)+D(w)=2D(v_i)$, la unicidad de cifras equilibradas da $v+w=2v_i$. Esto contradice que $\|v\|^2,\|w\|^2<s$.

Estas posibilidades agotan los grupos y justifican el recuento de etiquetas del apartado 3. Ya están protegidas todas las diferencias de $S$ y termina la demostración.

## 6. Qué queda pendiente

El déficit obtenido excluye, para conjuntos arbitrarios, un redondeo con pérdida uniforme $O(n^{1-\delta})$ para cualquier $\delta>0$ fijo. No excluye pérdidas uniformes $o(n/\log n)$. Para #688 se necesitaría además estudiar qué $H$ pueden producir las elecciones de clases de los primos más pequeños. No se afirma novedad bibliográfica ni verificación en Lean.
## 7. Ensayos finitos

La [comprobación](verificar.py) usa dos parámetros de prueba, $n=2\,600\,000$ y $n=2\,600\,011$, este último primo. Fija $M=210$, $B=21$, $k=1$, $a=1\,624\,519$, $h_1=9\,030$, $h_2=30\,450$, y las dos cifras centrales $\pm1$. Son ejemplos explícitos con $g=2$, sin usar la fórmula asintótica de $g$. Verifica la lista completa de primos de la mitad superior, las $89\,849$ parejas auxiliares y cada diferencia de los diez colores protegidos. Comprueba los óptimos de cada bloque por enumeración y utiliza la identidad de emparejamiento para obtener el óptimo global. El control adversario añade una arista extra de color protegido.

Hay tres adaptaciones solo para estos ensayos. La separación de las ventanas se comprueba directamente. Se exige el margen al elegir el corte únicamente para los primos de residuo $r$, que son los que tienen redondeo fijo en las zonas alejadas. Además, $M$ aún supera a $\log n$. Para los demás primos se reserva un conjunto más grande de residuos bajos libres, exigiendo que el residuo alto menos $r$ quede fuera de todos los residuos bajos de esta zona y de los grupos de tipo $r$. Los posibles conflictos se comprueban directamente. Aparte, se comprueba por enumeración la regla de los dos residuos del §3 para $M\le80$ y las cuatro categorías de cifras de la sección 5 sobre más de cuatro millones de parejas de vectores. Estos cálculos no establecen los cuantificadores asintóticos.
