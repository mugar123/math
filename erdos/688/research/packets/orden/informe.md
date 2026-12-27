# B-85 · Una propuesta por primo en cualquier orden y sin información inicial

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

En $[1,n]$ se elige un residuo $a_p$ por cada primo $n^c<p\le n$. El número de posiciones sin cubrir es $h$ y la redundancia es $W=\sum_x(D(x)-1)_+$, donde $D$ cuenta las clases elegidas que cubren la posición. Se suponen $0<c<1$ y $c$ separado de cero por una constante fija. Se puede variar $c$ con $n$.

Se anuncian los primos admisibles uno tras otro en **cualquier orden**, sin repetir. Al saber el primo se debe proponer **un único residuo** antes de recibir el valor real $a_p$. El orden y los valores pueden elegirse sobre la marcha, incluso después de observar todas las propuestas anteriores. El valor real del turno se conoce antes del turno siguiente. El lector conoce $n$ y el conjunto de primos admisibles. No se le entrega ninguna muestra ni dato sobre los residuos.

**Teorema.** Hay una regla determinista explícita, con cálculo de tiempo polinómico en $n$, tal que en todos los recorridos la masa de los errores satisface, con $z=h/n$,
$$
 \boxed{\quad \sum_{p:\ \widehat a_p\ne a_p}\frac1p
 \ \le\ \frac{2W}{n}+ z\log_2(1/z)
       +O\!\left(\frac{(\log\log n)^2}{\log n}\right).\quad}
 \tag{1}
$$
Se usa el valor cero en $z=0$. El error es uniforme si $c$ se mantiene separado de cero. Todos los logaritmos sin subíndice son naturales.

* Si $c\to 1/e$ y $h=o(n)$, la misma regla acierta salvo en masa $o(1)$ en **cada orden**. Esto incluye el orden decreciente, el creciente o uno que empiece por una subfamilia prefijada. Los errores se miden por $\sum1/p$, no por el número de primos.
* Con $c=9/25$ y cobertura completa, la masa de errores es a lo sumo $2(\log(25/9)-1)+o(1)$. Así se acierta en más del $95,76\,\%$ de la masa total para $n$ suficientemente grande. Con $h\le n/50000$ se acierta en más del $95,72\,\%$.
* Para cualquier ley sobre las asignaciones de estas clases, incluidas las leyes con dependencias, (1) limita la incertidumbre de la clase que viene a continuación en términos de las repeticiones y huecos finales. El §7 precisa dos consecuencias para familias enteras.

La afirmación no da una contradicción para una asignación arbitraria. Una regla que acierta utilizando las respuestas anteriores podría hacerlo sobre todas las coberturas que existan, o no existir ninguna cobertura. El resultado importante aquí es que la regla y su garantía se dan sin información lateral. No se identifica cobertura con predictibilidad.

## 2. Un juego finito de particiones

Sea $X$ un conjunto de $n\ge2$ posiciones. Hay a lo sumo $n$ etiquetas. A cada etiqueta $p$ le corresponde una partición de $X$ en a lo sumo $n$ celdas no vacías. Las celdas llevan etiquetas distintas aunque coincidan como subconjuntos para particiones diferentes. Para cada $p$ fijamos enteros positivos $r_p,m_p\le n$ que satisfacen
$$
 |R|\le r_p \quad(R\text{ celda de }p),\qquad
 |R\cap T|\le m_p\quad(R\text{ celda de }p,\ T\text{ de otra etiqueta}).
 \tag{2}
$$
Pongamos $r=\max_p r_p$, o 1 si no hay etiquetas. Cada etiqueta se anuncia una vez y se elige una celda real $R_p$ tras la propuesta. Aquí $D(x)=\sum_p1_{R_p}(x)$, $H=\{D=0\}$, $h=|H|$ y $W=\sum_x(D(x)-1)_+$ se refieren a este juego. Sea $0<\delta\le1/2$ racional y pongamos
$$
 C=\log((n+2)n^2),\qquad
 B(m,t)=\frac{Cm/\delta+2\delta t}{1-\delta}.
$$

**Desigualdad finita.** La regla de §3 satisface
$$
 \sum_{p:\ \text{fallo}} |R_p|\le 2W+
 h\log_2\frac{n+2}{h}+B(r,n)+\sum_p B(m_p,r_p).
 \tag{3}
$$
El término de los huecos vale cero si $h=0$. La regla usa solo enteros y racionales. Los logaritmos intervienen en el análisis.

## 3. Regla explícita

La regla mantiene el conjunto $V$ de posiciones aún no cubiertas, inicialmente $X$. Mantiene una función entera $M$ sobre $X$, inicialmente cero. En los puntos de $V$, $M$ solo puede ser no positiva. Se usan también los pesos siguientes.

* Hay un peso $G$ para todo $X$, que empieza en 1.
* Para cada celda $T$ de cada etiqueta $q$ pendiente hay un peso $F_T$ que empieza en $1/n^2$.

Al anunciarse $p$, borramos los pesos de **todas** las celdas de $p$. Sea $\mathcal T$ el conjunto de las celdas de las otras etiquetas pendientes. Para cada candidato $R$ de $p$ calculamos
$$
 L(R)=\sum_{x\in V\cap R}2^{-M(x)}
       +\sum_{T\in\mathcal T}\frac{\delta F_T}{m_{q(T)}}|V\cap R\cap T|
       -\frac{\delta G}{r}|V\cap R|.
 \tag{4}
$$
Se propone una celda de **mínimo** $L$, desempatando en un orden fijo. Se permite que $L$ sea negativo.

Al recibir la respuesta real $R_p$, si la propuesta ha fallado ponemos
$$
 A=V\cap \widehat R_p,\qquad B=V\cap R_p ,
$$
donde $\widehat R_p$ es la celda propuesta. Si ha acertado ponemos $A=B=\varnothing$. En todo caso $A$ y $B$ son disjuntos. Antes de retirar posiciones actualizamos
$$
 \begin{split}
 M&\leftarrow M+1_B-1_A,\\
 F_T&\leftarrow F_T\left(1+\delta\frac{|A\cap T|-|B\cap T|}{m_{q(T)}}\right)
          \quad(T\in\mathcal T),\\
 G&\leftarrow G\left(1+\delta\frac{|B|-|A|}{r}\right).
 \end{split}
 \tag{5}
$$
Finalmente $V\leftarrow V\setminus R_p$, incluso cuando se acierta. Los conjuntos $B$ de los distintos turnos son disjuntos. El valor de $M$ en una posición deja de cambiar tan pronto como queda cubierta. La cota $M\le1$ vale en todas partes.

**Potencial.** En todos los turnos, antes y después de borrar los pesos de la etiqueta anunciada y al final del turno,
$$
 \sum_{x\in V}2^{-M(x)}+G+\sum_{T\text{ pendiente}}F_T\le n+2.
 \tag{6}
$$
Las cotas de (2) aseguran factores entre $1-\delta$ y $1+\delta$. Al comienzo hay a lo sumo $n^2$ pesos de celdas. Borrarlos solo reduce el potencial. En un acierto se dejan los pesos y $M$ sin cambios y se retira la celda real. En un fallo las posiciones de $A$ duplican su peso y las de $B$ salen de la suma. Por (5) el cambio total después del borrado es exactamente $L(\text{propuesta})-L(R_p)\le0$. Esta es la razón de los sentidos opuestos de los dos últimos sumandos de (4).

Si $\delta$ tiene un número de bits polinómico en $n$, los productos de a lo sumo $n$ factores racionales de (5) tienen numeradores y denominadores de longitud polinómica. Lo mismo vale para las sumas (4) aun empleando como denominador común el producto de todos los denominadores. Se tienen a lo sumo $n^2$ celdas y $n$ turnos. Evaluar las cardinalidades por enumeración y operar con fracciones exactas da un algoritmo polinómico en $n$, sin hacer afirmaciones de eficiencia práctica ni de tiempo polinómico en $\log n$.

## 4. Control de cada fila pendiente y del total

Una cuenta común cubre ambos tipos de pesos. Supongamos que en un prefijo se han aplicado factores $1+\delta z_i$ con $z_i=\pm(a_i-b_i)/m$, con el mismo signo, $0\le a_i,b_i\le m$, y $\sum_i b_i\le t$. Si el cociente entre peso final e inicial es $\le(n+2)n^2$, se tiene
$$
 m\sum_i z_i\le B(m,t).
 \tag{7}
$$
En efecto, $\log(1+u)\ge u-u^2$ cuando $|u|\le1/2$, por cálculo diferencial. Si $Z=m\sum z_i>0$, entonces
$$
 \sum z_i^2\le\frac{\sum (a_i+b_i)}m\le \frac{2t+Z}m.
$$
Para el segundo paso se usa $|\sum(a_i-b_i)|=Z$. Por tanto $\delta Z-\delta^2(2t+Z)\le mC$, que implica (7). Si $Z\le0$ es inmediato.

Para una celda $T$ de $q$, tomemos el instante justo antes de su borrado. Escribamos $M_{<q}$ para el estado antes del turno de $q$, donde el orden es el de la partida. En (7) tomamos $a_i=|A_i\cap T|$, $b_i=|B_i\cap T|$, $m=m_q$. Son acotados por (2), pues todos los pasos anteriores corresponden a otras etiquetas. La disjunción de los $B_i$ da $\sum b_i\le |T|\le r_q$. El cociente se controla por (6). El signo de la primera actualización de pesos da
$$
 -\sum_{x\in T}M_{<q}(x)\le B(m_q,r_q).
 \tag{8}
$$
Esto vale simultáneamente para todas las opciones. Para $G$ al final de la partida usamos el signo opuesto y $a_i=|A_i|$, $b_i=|B_i|$, $m=r$, $t=n$. Resulta
$$
 \sum_{x\in X}M(x)\le B(r,n).
 \tag{9}
$$
## 5. Identidad de las primeras coberturas

Sea $E_0=\sum_i |B_i|$, el número de posiciones que se cubren por primera vez en un turno fallido. En la celda real del turno solo han podido actualizarse las posiciones de $B_i$, en una unidad hacia arriba. Todas las posiciones de esta celda conservan desde entonces su valor de $M$. Por tanto se tiene la identidad exacta
$$
 \sum_{x\in X}M(x)D(x)
 =\sum_p\sum_{x\in R_p} M_{<p}(x) + E_0 .
 \tag{10}
$$
Aplicando (8) a las celdas que finalmente se eligieron,
$$
 E_0\le \sum_x M(x)D(x)+\sum_p B(m_p,r_p).
$$
Por otra parte $D=1+(D-1)_+-1_H$. Por $M\le1$ y (9),
$$
 \sum_x M(x)D(x)\le B(r,n)+W+\sum_{x\in H}(-M(x)).
$$
Para $h>0$, la desigualdad entre las medias geométrica y aritmética y (6) dan
$$
 2^{h^{-1}\sum_{x\in H}(-M(x))}
 \le \frac1h\sum_{x\in H}2^{-M(x)}\le\frac{n+2}h .
$$
La contribución es nula si $h=0$. En la suma de las longitudes de las celdas erradas, las posiciones que se cubren por primera vez cuestan $E_0$ y todas las demás cuestan a lo sumo $W$. De aquí se deduce (3). No se ha supuesto que el orden o las respuestas sean independientes de la regla.

## 6. Especialización a las clases primas

Sea $L=\lceil\log_2 n\rceil$, $\delta=1/L$, para $n$ suficientemente grande. Se juega solo en los primos admisibles $p\le n/L^4$. Cuando se anuncie uno mayor se propone cero y se ignoran tanto el turno como su respuesta en el juego recortado. La regla sigue funcionando aunque se intercalen arbitrariamente los dos tipos de turno.

Para cada primo conservado $q$ usamos $r_q=\lceil n/q\rceil$ y, con $p_0$ el menor primo admisible, $m_q=\lceil n/(p_0 q)\rceil$. Si no hay primos conservados la cota finita se aplica al juego vacío. Para los primos distintos $p,q$, dos clases se cortan en una clase módulo $pq$ por coprimalidad, de modo que sirven estos parámetros incluso si $p_0=q$.

Tenemos, por las estimaciones clásicas de Mertens para primos y de Chebyshev,
$$
 \sum_{n^c<p\le n}1/p=\log(1/c)+O(1/L),\quad
 \pi(n)=O(n/L),\quad
 \sum_{n/L^4<p\le n}\frac1p=O(\log L/L).
$$
Estas cotas son uniformes para $c$ separado de cero. Para las celdas conservadas, $\sum r_q=O(n)$, $r\le n^{1-c}+1$ y
$$
 \sum_q m_q\le (n/p_0)\sum_q1/q +\pi(n/L^4)
          \ll n^{1-c}+n/L^5.
$$
Así, incluyendo el peso de todo el conjunto,
$$
 B(r,n)+\sum_q B(m_q,r_q)
 \ll L^2(n^{1-c}+1+n/L^5)+n/L\ll n/L.
$$

Al recortar, la redundancia solo disminuye. La proporción de huecos pasa de $z$ a $z'\in[z,z+O(\log L/L)]$, pues las filas retiradas tienen capacidad total $O(n\log L/L)$. Escribiendo $f(u)=u\log_2(1/u)$ con $f(0)=0$, resulta
$$
 z'\log_2((1+2/n)/z')\le f(z)+O((\log L)^2/L).
$$
En efecto $f(u+v)\le f(u)+f(v)$ para $u,v\ge0$, $u+v\le1$, y $f(v)$ es creciente cerca de cero. El factor $1+2/n$ cuesta $O(1/n)$. Las longitudes reales difieren de $n/p$ en menos de uno. Por (3), pagando un redondeo por primo y toda la masa omitida, se obtiene (1).

En el juego original el recuento de las incidencias da
$$
 W/n=\log(1/c)-1+z+O(1/L).
$$
Esto prueba la afirmación cuando $c\to1/e$ y $z\to0$. Si $c=9/25$, sea $S=\log(25/9)$. Para $0\le z\le1/50000$ la función
$$
 b(z)=2(S-1+z)+f(z)
$$
es creciente. Se tienen $b(0)<0,043303$ y $b(1/50000)<0,043655$. Dividir por la masa total $S+o(1)$ da las fracciones anunciadas. En particular las constantes de (1) se refieren a todos los primos, y el límite no se estima mediante experimentos numéricos.

## 7. Consecuencias para familias de asignaciones

**Incertidumbre condicional.** Sea cualquier ley sobre las asignaciones completas y el orden de revelación. Sea $p_i$ la etiqueta del turno $i$ y sea $\mathcal F_i$ la información de todas las etiquetas y valores pasados más la etiqueta $p_i$. Escribamos $u_i=\max_d\Pr(a_{p_i}=d\mid\mathcal F_i)$. Entonces
$$
 \mathbb E\sum_i \frac{1-u_i}{p_i}
 \le 2\mathbb E W/n+ f(\mathbb E h/n)
                +O((\log\log n)^2/\log n).
 \tag{11}
$$
El predictor de (1) está determinado por $\mathcal F_i$. Su probabilidad condicional de error es al menos $1-u_i$. Tomamos esperanzas en (1) y usamos la concavidad de $f$.

**Mezclas libres.** Supongamos que en un grupo dado de primos de masa $s$ se dispone, para cada primo, de dos o más opciones distintas y se puede extender cualquier combinación de esas opciones a una asignación con $h/n\le z_0\le1/50000$. Se permite que las opciones varíen con las elecciones hechas en los turnos anteriores de ese grupo, en forma de árbol con al menos dos opciones en cada nodo. Se anuncian primero los primos del grupo. Cada vez se puede escoger una opción que difiera de la propuesta. Con $c=9/25$ la garantía determinista da
$$
 s\le b(z_0)+O((\log\log n)^2/\log n).
$$
Con $c\to1/e$ y $z_0=o(1)$ se necesita $s=o(1)$. Ni el orden del resto ni las clases que se utilicen para completar el perfil afectan a esta conclusión.

**Mezclas con azar.** Supongamos que un grupo prefijado $J$ se anuncia primero en un orden fijo. Se usa una ley que da probabilidad condicional $\le\alpha_p$ a cada opción en el turno del primo $p$, dado el historial anterior. Se permite elegir todas las clases de fuera después. Para $c=9/25$, si $\sum_{p\in J}(1-\alpha_p)/p\ge b(z_0)+\xi$ con $0\le z_0\le1/50000$ y $\xi>0$ fijo, la probabilidad de que exista alguna extensión con $h/n\le z_0$ es a lo sumo
$$
 \exp(-\Omega_\xi(n^{9/25}\log n)).
$$
Para demostrarlo se resta de cada indicador de error su media condicional y se divide por $p$. La suma es una martingala con incrementos de módulo $\le1/p$. Por Chebyshev para los primos y suma diádica, $\sum_{p>y}p^{-2}=O(1/(y\log y))$. Azuma–Hoeffding con $y=n^c$ da la estimación de la desviación hacia abajo de al menos $\xi/2$ necesaria para no contradecir (1). Es importante que la regla al procesar $J$ no vea la extensión. Lo mismo vale en el umbral sustituyendo $b(z_0)$ por cero si $z_0=o(1)$ y usando $n^c$ en el exponente.

**Alcance.** Predecir casi todos los primos en masa con correcciones no garantiza saber cuáles serán esas correcciones. Para demostrar una mejora general de $1/e$ habría que excluir también las trayectorias con masa de error pequeña, o forzar una cantidad positiva de errores o de solapamientos con otro argumento. La prueba finita no afirma ninguna de esas dos cosas.

El verificador adjunto usa fracciones exactas para el juego y las constantes. Comprueba las actualizaciones y la identidad (10), incluida la posibilidad de aciertos posteriores sobre posiciones ya cubiertas. Un control negativo corrompe una actualización. Los controles finitos no certifican el enunciado asintótico.
