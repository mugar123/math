# B-136 · Brecha casi lineal para la lista exacta de huecos

Codex-Orca B-136, 26 de diciembre de 2026. Propuesta de demostración escrita para revisión. Sin Lean ni revisión independiente.

## 1. Resultado

Sea $L=\log n$, $y=\lfloor\exp(L^{7/10})\rfloor$, $g=\lfloor n\exp(-5\sqrt L)\rfloor$. Para todo entero $n$ suficientemente grande existen clases, una por cada primo $y<p\le n/2$, tales que, para **todos** sus huecos $H_0$ en $[1,n]$ y todos los primos de $P=(n/2,n]\cap\mathbb P$,
$$
 F(H_0)=|H_0|,\qquad
 F(H_0)-I(H_0)=g.
$$
Así la brecha es $g=n^{1-o(1)}$. Las funciones son las de [UI, §2](../aristascoste/informe.md). Para $m=|P|$ y $\nu$ el máximo número de pares disjuntos de diferencias primas distintas de $P$, se tiene $I(H)=\min(|H|,m+\nu)$. Un emparejamiento fraccionario de peso $w$ basta para $F(H)=|H|$ si $|H|\le m+w$. En efecto se dedica a cada pareja su peso en la clase correspondiente y se distribuye el presupuesto sobrante entre las demandas individuales.

La prueba es de existencia. Todas las elecciones pueden hacerse por búsqueda finita en orden lexicográfico, sin garantía de eficiencia. El corte tiende a infinito y es subpolinómico. Es una asignación adversa para el redondeo, sin consecuencia de imposibilidad para otras asignaciones ni solución de I o II de Erdős.

La idea es restringir todas las diferencias altas útiles a una sola clase módulo un producto de primos. Habrá muchas copias trasladadas de cada ciclo y de cada pareja auxiliar. Entre copias distintas se fuerza una diferencia compuesta en ambos sentidos. Así cada objeto puede elegir su copia después de ver la criba. Una reserva de primos elimina todos los puntos ajenos a la construcción salvo puntos aislados cuyo número puede ajustarse exactamente.

## 2. Geometría y etiquetas

Usamos coordenadas $u=i-D$, $D=\lfloor n/200\rfloor$, en $J=[1-D,n-D]\cap\mathbb Z$. Una clase $b$ en estas coordenadas es $D+b$ en las originales. Escribimos $Q=n/L$. Los puntos activos estarán en
$$
 X=[0{,}360n,0{,}370n]\quad\text{(impares)},\qquad
 Y=[0{,}860n,0{,}870n]\quad\text{(pares)}.
$$
La reserva $R$ son los primos de $(0{,}400n,0{,}410n)$. Los únicos otros puntos que admitiremos al final son primos de $P\cap J$, primos de $R$ y sus dobles. Todos son aislados para diferencias en $P$. En efecto, los primos de $P$ y los de $R$ no se conectan con $X$ por paridad, y distan menos de $n/2$ de $Y$ y de los dobles de $R$. Los dobles de $R$ distan menos de $n/2$ de $X$ y entre sí. Por tanto solo hay que considerar diferencias de $Y$ menos $X$ en $(n/2,0{,}510n]$.

Tomamos $b=\lceil 4 L^{2/5}\rceil$, $M$ igual a dos por el producto de los primeros $b$ primos impares, $T=\lceil\exp(L^{2/5})\rceil$. Por el teorema de los números primos (TNP), $\log M=O(L^{2/5}\log L)=o(\sqrt L)$. Elegimos $r$ módulo $M$ que maximice el número de primos de $[0{,}504n,0{,}506n]$ en esa clase. Hay $\gg n/(ML)$ por el TNP y promedio. Se tiene $(r,M)=1$.

Una etiqueta es un subconjunto $U$ de $\lfloor b/2\rfloor$ de esos primos impares. Su residuo bajo $t_U$ es impar y vale $r$ módulo los primos de $U$ y cero módulo los demás del producto, por el teorema chino del resto. Su residuo alto es $t_U+r$ módulo $M$. Para dos etiquetas distintas $U,V$, un primo en $U\setminus V$ divide la diferencia desde el bajo de $U$ hasta el alto de $V$. La diferencia es mayor que ese primo. El sentido opuesto usa $V\setminus U$. Los residuos bajos son distintos y también los altos. Hay al menos $2^b/(b+1)$ etiquetas, más que suficientes para $T$ copias de cada uno de $O(\sqrt L)$ grupos. Cada copia de cada grupo recibe una etiqueta exclusiva.

## 3. Ciclos y parejas que se pueden trasladar

Detallamos la adaptación de [UN, §§2–5](../subgrupos/informe.md) y [UO, §§4–5](../todosaltos/informe.md), con [sus precisiones](../todosaltos/alcance.md). Es esencial aplicar el recuento de progresiones **después** de dividir la escala por $M$.

### 3.1. Elección de colores

Sea $N_0=\lceil n/M\rceil+1$. En el intervalo de índices de longitud $N_0$ que parametriza $p=r+Mj$ para los primos elegidos, la densidad es $\gg1/L$. Aplicamos el teorema 1.2 de Kelley y Meka en la forma de UN. En $[N]$, densidad al menos $2^{-d}$ da al menos $N^2 2^{-O(d^{12})}$ ternas ordenadas $x+y=2z$. Con $E=\exp((\log L)^{13})$ quedan al menos $N_0^2/E$ progresiones de paso positivo tras quitar las constantes y dividir por dos. Por Cauchy hay al menos $N_0^3/E^2$ pares de progresiones con extremo mayor común. En índices descartamos los casos en que dos de $0,-d_1,-2d_1,-d_2,-2d_2$ distan menos de $N_0/E^4$. El coste es $O(N_0^2(1+N_0/E^4))$, fijando la base y uno de los pasos. Quedan dos pasos fijos $h_j=Md_j$, $0<h_j\le0{,}001n$, con $\gg N_0/E^2$ bases $p$ tales que
$$
 p+c\text{ es primo en el intervalo elegido para todo }
 c\in\mathcal C=\{0,-h_1,-2h_1,-h_2,-2h_2\}.
$$
Los cinco desplazamientos distan entre sí al menos $\Delta=n/E^4$.

Sea $k=\lfloor\sqrt L\rfloor$, $B$ el mayor impar que no excede $(\Delta/(1000M))^{1/k}$, $N=B^k$, $W=MN$, $f(v)=\sum_{j=0}^{k-1}v_j B^j$. Se cumple $W\sim\Delta/1000$, $\log B\sim\sqrt L$. Las cifras equilibradas de módulo a lo sumo $(B-1)/2$ representan biyectivamente los enteros de $[-(N-1)/2,(N-1)/2]$. Para cada base y cada vector con $|v_j|\le\lfloor B/20\rfloor$ se forma $a=p-Mf(v)$. Hay $O(N_0)$ valores posibles de $a$, y al menos $N12^{-k}$ vectores por base. Fijando primero $a$ y después $s=\|v\|^2$ obtenemos al menos
$$
 \gg \frac{N12^{-k}}{E^2(1+kB^2)}
 =n\exp(- (\log 12+2+o(1))\sqrt L)
$$
bases distintas, pues $\log M=o(\sqrt L)$. Elegimos $g$ de ellas, $p_i=a+Mf(v_i)$. Escribimos $a_c=a+c$, $S=\{p_i+c\}_{i,c}$. Son $5g$ colores distintos, pues $|Mf(v_i)|<W/10$ y los centros distan al menos $\Delta$.

### 3.2. Grupos y copias

En cada copia de cada grupo se permite una traslación común elegida independientemente. Escribimos $Z=\lfloor n^{4/5}\rfloor$. Para los dos grupos de ciclos y los grupos de ventana descritos abajo, $z$ recorre los enteros de residuo bajo de la etiqueta en $[0{,}362n,0{,}362n+Z]$. Se usará un solo $z$ por copia, común a todos sus objetos. Por cada objeto se conservará finalmente **una** de sus $T$ copias. Las interacciones dentro de una copia se comprueban antes de descartar los objetos que elijan otra.

En el grupo $j=1,2$ el objeto de índice $i$ es el ciclo con bajos $x,x+h_j$ y altos $x+p_i-h_j,x+p_i$, donde $x=z+Mf(v_i)$. Las diferencias tienen matriz
$$
 \begin{pmatrix}p_i-h_j&p_i\\p_i-2h_j&p_i-h_j\end{pmatrix}.
$$
Los puntos de cada lado son distintos por la separación $h_j\ge\Delta$ y la inyectividad de $f$. Entre índices $i,l$ una diferencia en $S$ obligaría a $2v_l-v_i=v_d$ para algún $d$ por separación de centros y unicidad de cifras. La igualdad de normas impone $i=l=d$. Por tanto no aparecen aristas de $S$ adicionales.

Ponemos
$$
 A=\{q\in P:q\le0{,}510n-n^{9/10},\ q\equiv r\pmod M\}\setminus S,
 \qquad a_0=|A|.
$$
Para cada $q\in A$ se construye una pareja $x_q,x_q+q$ sin diferencias de $S$ incidentes dentro de su copia. Se tiene $a_0\le n/M+1=o(Q)$. Los cinco intervalos $J_c=[a_c-M(N-1)/2,a_c+M(N-1)/2]$ son disjuntos.

* Fuera de las ventanas agrupamos por componente del complemento y paridad de $(q-r)/M$. Elegimos $x_q$ de residuo bajo más cercano a $(1{,}230n-q)/2$, con empate hacia abajo, y sumamos a todos los bajos de la copia el mismo múltiplo de $M$ en $[0,Z]$, desplazando también los altos. El error de redondeo antes de trasladar es constante en el grupo. La diferencia cruzada es $(q+q')/2$ y queda en la misma componente. Ambas coordenadas son inyectivas. En el extremo superior de $q$ hay margen $n^{9/10}/2$ en los bordes exteriores de $X,Y$, suficiente para $Z+M$. En el extremo inferior ambas coordenadas están cerca de los centros de $X,Y$.
* Dentro de cada ventana por separado, escribimos $q=a_c+Mf(v)$ en cifras equilibradas. La primera regla es $x_q=z+Mf(v)$ y la segunda $x_q=z-M(f(v)-e)/2$ con $e=f(v)\bmod 2$, separado por paridad. Ambas coordenadas son inyectivas en cada grupo y tienen los residuos prescritos. Las diferencias cruzadas son $a_c+Mf(2v-w)$ o $a_c+M(f(v)+f(w))/2$. Solo el centro $a_c$ puede dar una diferencia de $S$, por el margen $3W/2$. En estas ventanas y en los ciclos los bajos y altos están en $X,Y$ por los márgenes de $0{,}362n$, los colores entre $0{,}504n$ y $0{,}506n$, $h_j\le0{,}001n$ y $Z+W=o(n)$.

Para precisar la partición de las ventanas usamos la de UO. Si hay una cifra de módulo mayor que $\lfloor B/8\rfloor$, agrupamos por la primera de ellas desde las unidades, su signo y $\lfloor30|v_j|/B\rfloor$. Con la primera regla las cifras anteriores de $2v-w$ están equilibradas y la de índice $j$ tiene módulo entre $B/8-B/30$ y $B/2+B/30$. No puede ser congruente con la cifra de un $v_i$ módulo $B$. Para las demás palabras las cifras permiten comparar vectores sin acarreo. Si $\|v\|^2>s$, agrupamos por el intervalo diádico $[2^j,2^{j+1})$ de $\|v\|^2-s$ y usamos la primera regla. Entonces $\|2v-w\|^2=2\|v\|^2-\|w\|^2+2\|v-w\|^2>s$. Para norma cuadrada $s$ se usa esa misma regla en un grupo, con desigualdad estricta salvo $v=w$, que da $q\notin S$. Por debajo de $s$ usamos la segunda regla y convexidad, que excluye $(v+w)/2=v_i$. Son $O(k+\log B+\log k)=O(\sqrt L)$ grupos.

Tras cualquier elección individual de copias, no hay más diferencias de $S$ que las de los ciclos. En efecto entre copias distintas se aplica el divisor del §2. Además, **todas** las diferencias primas altas posibles de los puntos activos son de $S\cup A$. Dentro de cada copia son congruentes con $r$. En los grupos exteriores la media $(q+q')/2$ no rebasa el corte $0{,}510n-n^{9/10}$. En los ciclos y en las ventanas la diferencia dista a lo sumo $2W$ de alguno de los primos de $[0{,}504n,0{,}506n]$, de modo que tampoco lo rebasa para $n$ grande. Así la franja que se reservó para poder trasladar las parejas no causa pérdida.

## 4. Una criba que deja al menos una copia de cada objeto

Llamamos ordinarios a los primos $y<p\le n/2$ fuera de $R$. Un objeto es un ciclo de cuatro puntos o una pareja auxiliar. Para un objeto trasladado $V$ definimos
$$
 B(V)=\{p\text{ ordinario}:p\mid u-d\text{ para algún }u\in V,\ 0\le d\le16\}.
$$
Se tiene $|B(V)|\le 68L^{3/10}$, pues cada $u-d$ está en $[1,n]$ y $\log p>L^{7/10}$.

**Elección simultánea de traslaciones.** Elegimos uniformemente e independientemente el desplazamiento permitido de cada copia de cada grupo. Para un objeto fijo examinamos sus $T$ versiones sucesivamente y guardamos una si su soporte $B(V)$ es disjunto de los ya guardados para ese objeto. Condicionados los desplazamientos anteriores, hay a lo sumo $68TL^{3/10}$ primos que evitar. Para cada uno y cada $u-d$ la probabilidad de divisibilidad es a lo sumo $1/p+O(M/Z)$, porque la progresión de desplazamientos tiene paso $M$ coprimo con $p$ y longitud $\gg Z/M$. La probabilidad condicional de descarte es por tanto
$$
 O\big(TL^{3/10}(1/y+M/Z)\big)=o(1).
$$
Para $n$ grande es menor que $1/16$. Si se descartan al menos $T/2$, existe un subconjunto de $\lceil T/2\rceil$ descartes. Condicionando en orden y sumando sobre esos subconjuntos, la probabilidad es a lo sumo $2^T16^{-T/2}=2^{-T}$. Hay $2g+a_0=O(n)$ objetos y $T/L\to\infty$. Así se pueden fijar los desplazamientos con al menos $T/2$ soportes disjuntos por objeto. No se requiere disjunción entre objetos diferentes.

**Elección de clases ordinarias.** Independientemente para cada primo ordinario tomamos cero con probabilidad $1-\eta$, $\eta=L^{-4}$, y cada residuo de 1 a 16 con probabilidad $\eta/16$. Para cada versión $V$ la supervivencia de todos sus puntos depende solo de $B(V)$. En cada primo del soporte quedan al menos doce residuos no nulos admisibles entre los dieciséis. La probabilidad de supervivencia es al menos
$$
 \rho=(3\eta/4)^{68 L^{3/10}}=\exp(-O(L^{3/10}\log L)).
$$
Para un objeto fijo los ensayos guardados son independientes. La probabilidad de que algún objeto quede sin versión superviviente es a lo sumo $(2g+a_0)\exp(-T\rho/2)=o(1)$, pues $\log(T\rho)\sim L^{2/5}$.

**Control de los demás puntos.** Escribimos $R_2=R\cup\{2q:q\in R\}$ y $P_0=P\cap J$. Fuera de $P_0\cup R_2$, todo $u\in J$ no nulo cuyo valor absoluto no sea $y$-liso tiene un divisor ordinario. En efecto un factor mayor que $n/2$ solo puede dar el propio primo positivo, y un factor de $R$ solo el primo o su doble, por la longitud del lado negativo. Por tanto cada tal $u$ sobrevive con probabilidad a lo sumo $\eta$. Para los lisos usamos la desigualdad elemental de Rankin con $\sigma=1-L^{-7/10}$,
$$
 \#\{1\le u\le n:P^+(u)\le y\}
 \le n^\sigma\prod_{p\le y}(1-p^{-\sigma})^{-1}
 \le n\exp(-L^{3/10}+O(\log L)).
$$
La primera cota resulta de sumar $(n/u)^\sigma$ sobre los lisos, incluido 1. Para la segunda, $p^{-\sigma}\le e/p$, y $\sum_{p\le y}1/p=O(\log\log y)$ por suma parcial del TNP. Contamos ambos signos y el cero aparte.

A la inversa, ningún punto de $P_0\cup R_2$ es múltiplo de un primo ordinario. Puede perderse solo por un divisor ordinario de $u-d$ con $1\le d\le16$. La probabilidad es $O(L^{3/10}\eta)$ por punto. En total la esperanza del número de supervivientes fuera de $P_0\cup R_2$ más el de pérdidas dentro es $o(Q)$. Por Markov se puede imponer que la suma sea $o(Q)$ a la vez que sobrevive una versión de cada objeto, por ejemplo con umbral la raíz del producto de $Q$ por dicha esperanza.

Fijamos esta realización y elegimos una versión superviviente por objeto. Denotamos por $H_*$ la unión de sus puntos, todos distintos. Tiene tamaño $8g+2a_0=o(Q)$. Los demás supervivientes fuera de $P_0\cup R_2$ son ahora una lista de $o(Q)$ puntos a borrar, incluidas las versiones no elegidas que aún sobrevivan.

## 5. Borrado exacto y ajuste del cardinal

Para cada punto $u$ de esa lista se elige un primo nuevo $q\in R$ con clase $u\bmod q$ que evite $H_*$. Cada $v\in H_*$ impide a lo sumo un primo, pues $0<|u-v|<n$ y dos primos de $R$ tienen producto mayor que $n$. El TNP da $|R|\sim0{,}010Q$, suficiente incluso contando los ya usados. Denominamos especiales a los primos usados así. Cada clase especial toca a lo sumo tres puntos de $J$, de modo que siguen faltando solo $o(Q)$ puntos de $P_0\cup R_2$ tras las dos etapas. Ya no quedan supervivientes fuera de $H_*\cup P_0\cup R_2$.

Si a todos los primos de reserva aún libres les damos provisionalmente la clase cero, se retiran exactamente sus propios múltiplos $q,2q$ que sigan vivos. No toca a $H_*$ ni a $P_0$. Quedan
$$
 h_{\rm prov}=|H_*|+|P_0|+o(Q),\qquad
 m-|P_0|\sim0{,}005Q
$$
por el TNP, pues $n-D\sim0{,}995n$. Se quiere alcanzar $h=m+a_0+4g$. Faltan $(0{,}005+o(1))Q$ puntos. Todos salvo $o(Q)$ primos libres de $R$ tenían sus dos múltiplos vivos antes de dar esas clases provisionales. Solo cambiamos clases de tales primos.

* Para añadir dos puntos por primo $q$, se usa $d\in\{1,3,5\}$ con $3\mid2q+d$. En $J$ solo pueden aparecer $d,q+d,2q+d$ de esa clase. El primero está fuera de la lista permitida, el segundo es par cerca de $0{,}40n$ y el tercero es impar compuesto cerca de $0{,}81n$. Ninguno pertenece a $H_*\cup P_0\cup R_2$.
* Si el número de puntos que faltan es impar, primero añadimos tres puntos con dos primos $r_1\in(0{,}400n,0{,}401n)$ y $r_2\in(0{,}409n,0{,}410n)$. Damos a $r_2$ la clase anterior y a $r_1$ la de $2r_2$. Esta última borra solo $2r_2$ de la lista permitida. Los otros posibles impactos son $2r_2-2r_1\in(0{,}016n,0{,}020n)$ y $2r_2-r_1\in(0{,}417n,0{,}420n)$.

En el interior $(0{,}401n,0{,}409n)$ hay $(0{,}008+o(1))Q$ primos disponibles frente a $(0{,}0025+o(1))Q$ necesarios para el ajuste por parejas. También hay suficientes en cada extremo. Quedan fijadas todas las clases. El conjunto exacto de huecos trasladados tiene los puntos de $H_*$ y solo aislados adicionales, hasta sumar $h$. Aquí se utiliza que la lista que se borró en primer lugar se calculó **sin** ninguna de las clases provisionales. Al cambiarlas no reaparece ningún punto ajeno a la lista permitida.

## 6. Cuentas de cobertura

En cada ciclo se pone peso $1/2$ en las cuatro aristas. Los dos ciclos de cada índice comparten el color $p_i$ con media unidad cada uno. Los demás colores respetan capacidad uno. Añadiendo las parejas de $A$ con peso uno se alcanza $w=4g+a_0$, luego $F=h$. Integralmente, dos aristas disjuntas de colores distintos en un ciclo requieren $p_i$, de modo que las aristas con colores de $S$ dan a lo sumo tres por índice. Se logran las tres tomando $p_i,p_i-2h_1$ en el primero y $p_i-h_2$ en el segundo. Las parejas de $A$ son disjuntas de ellas. Como el §3 excluye todas las diferencias primas altas fuera de $S\cup A$,
$$
 \nu=3g+a_0,\qquad I=m+3g+a_0,\qquad F=m+4g+a_0.
$$
Sustituyendo en la identidad de UI se obtiene el resultado. No se requiere que las parejas auxiliares estén forzadas en todo óptimo.

## 7. Dependencias y comprobaciones

Los insumos externos de teoría de números y combinatoria aditiva son el TNP ordinario, $\pi(x)\sim x/\log x$, y el teorema cuantitativo de Kelley y Meka para progresiones de longitud tres tal como se enuncia en UN. No hace falta distribución de primos en progresiones de módulo creciente. Se usan además el teorema chino del resto, factorización única, Cauchy–Schwarz, Markov, la cota de la unión y las estimaciones elementales justificadas arriba. La cuenta de pesos y las reglas de las ventanas proceden de UI, UN y UO, con sus alcances escritos. No se usa un resultado pendiente de la ronda 17.

El programa [verificar.py](verificar.py) usa aritmética entera. Un primer ensayo toma $n=2\,000\,000$, $M=2310$, $p=1\,014\,749$, $h_1=M$, $h_2=3M$. Enumera los seis colores posibles en la clase hasta $0{,}510n$, las seis etiquetas de peso dos, las dos copias por grupo y las ocho elecciones de una copia de cada grupo. Comprueba los divisores cruzados, el máximo de cuatro pares enteros incluyendo la pareja auxiliar y los soportes disjuntos por grupo para un corte de prueba de 5000.

Un segundo ensayo reconstruye desde cero la lista de huecos en seis asignaciones, con $n=10^6,2\cdot10^6$ y $D=n/200+j$, $j=0,20,50$. Se usa $y=2$ y ciclos explícitos de bajos primos y altos dobles de primo, algo desplazados respecto a las ventanas asintóticas. Los primos de esos puntos reciben las clases $d$ del §5, los demás ordinarios reciben cero. Así antes del borrado solo hay que considerar, además de los puntos permitidos, potencias de dos con ambos signos y los múltiplos secundarios de los primos de los ciclos. El programa elimina esas posiciones y comprueba por criba directa el conjunto completo, la paridad de los bajos, todas las parejas altas posibles y el máximo entero por bloque. Para $n=10^6$ da $F=36968$, $I=36966$ y para $n=2\cdot10^6$ da $F=70447$, $I=70444$. Se ensayan los dos casos de paridad del ajuste. El modo negativo quita un punto activo de la lista esperada y exige la misma igualdad que el control normal.

Estos ensayos son comprobaciones finitas de los mecanismos indicados. No prueban el recuento asintótico, ni se afirma que esos tamaños satisfagan los parámetros de la demostración.
