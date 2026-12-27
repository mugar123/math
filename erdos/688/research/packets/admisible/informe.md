# B-134 · Redondeo dentro de los supervivientes de una criba inferior

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión conjunta con los lemas combinatorios de B-133. Parte del enunciado eleva el corte a una constante absoluta grande para tener margen en el lema local.

## 1. Enunciado

Conservamos las definiciones de $P_n,F_n,I_n,M$ de [B-133](../todoslistas/informe.md). Así $P_n$ contiene **todos** los primos de $(n/2,n]$, y $s=M(N)$ es el máximo tamaño de tres listas inyectivas $u_i,v_i,w_i\in[1,N]$ con $u_i+v_j=w_k$ exactamente para $i=j=k$. Sean
$$
 K=\min\{2^j:j\ge0,\ 2^j\ge(N/s)(\log N)^{11}\},\qquad n=2000KN,\qquad
 L=\log n,\quad Q=n/L,\quad Z=\exp(1000\sqrt L).
$$

**Teorema.** Existe $Y_0$ absoluto tal que para todo entero fijo $Y\ge Y_0$ se cumple lo siguiente al tender $N$ a infinito. Para cada primo $Y<p\le Z$ se borra una clase elegida arbitrariamente. Para cada primo $Z<p\le n/2$ se borra una clase uniforme con independencia entre primos. Sea $H_0$ el conjunto de todos los puntos de $[1,n]$ que quedan. Con probabilidad $1-o(1)$, uniformemente en las primeras elecciones, existe $H\subseteq H_0$ tal que
$$
 F_n(H)=|H|,\qquad F_n(H)-I_n(H)\gg s/L^{13}.                        \tag{1}
$$
La lista se elige después de la criba. La afirmación no establece (1) para $H_0$ en su totalidad.

Por tanto, si $G_Y(n)$ maximiza la brecha sobre las listas $H$ que omiten al menos un residuo para cada primo $Y<p\le n/2$, entonces $G_Y(n)/n\gg(s/N)^2/(\log N)^{24}$ en estos tamaños. La misma conclusión se conserva al exigir $F_n(H)=|H|$. Junto con la cota superior de B-133, esto transfiere en ambas direcciones la existencia de un ahorro $\exp(-b(\log n)^\alpha)$ para algún $b>0$ con $\alpha>0$ dado, y también la propiedad conjunta de ahorrar todas las potencias del logaritmo, exactamente como en B-133. La conclusión sobre omitir residuos se mantiene si se aumenta $Y$, por inclusión de las familias admitidas.

En los cálculos utilizaremos $s\ge N\exp(-6\sqrt{\log N})$ para $N$ grande. En efecto, con $k=\lfloor\sqrt{\log N}\rfloor$ tómese la mayor base par $D\le(N/4)^{1/k}$, y palabras de longitud $k$ con cifras $0,\ldots,D/2-1$. Se retienen al menos $(D/2)^k/(1+kD^2)$ de igual norma cuadrada. Para cada valor $a$ escrito con estas cifras se usa $(1+a,1+a,2+2a)$. No hay acarreos en las sumas de dos palabras. Por convexidad estricta no hay promedios no triviales de dos palabras en la esfera. Esto da la cota indicada. En particular
$$
 K\le\exp(10\sqrt L),\qquad L\sim\log N,\qquad
 D_*:=n\exp(-50\sqrt L)\gg K^2.
$$

## 2. Tres estimaciones de criba

Escribimos $c_Y=e^{-\gamma}\prod_{p\le Y}(1-1/p)^{-1}\sim\log Y$ por Mertens. Los factores implícitos en las estimaciones principales de este apartado son absolutos una vez fijado $Y\ge 11$ y tomado $n$ suficientemente grande en función de $Y$. Llamaremos primer tramo a los primos hasta $Z$ y segundo tramo a los restantes, en ambos casos dentro de la criba del teorema.

### 2.1. Traslaciones en el primer tramo

Considérese una progresión de $M_0\ge D_*/(200K)$ traslaciones posibles, de paso $1$ o $K$, y $1\le r\le4$ posiciones distintas trasladadas a la vez. A cada primo del tramo le corresponden a lo sumo $r$ clases prohibidas del índice de la progresión, pues los pasos son invertibles. La fracción de índices admisibles es
$$
 \gg (c_Y/\log Z)^r.                                                \tag{2}
$$
Para verlo truncamos inclusión y exclusión en el mayor orden impar $j\le\sqrt L/4000$. Para un producto de $i$ primos distintos el error de redondeo del recuento es a lo sumo $r^i$ por el teorema chino del resto. El error total es a lo sumo $(4Z)^{j+1}\le n^{1/2}$ para $n$ grande, despreciable frente a $M_0$ dividido por cualquier potencia fija de $L$. El error de truncar el producto independiente, ya en proporción, es a lo sumo $(\sum_{Y<p\le Z}r/p)^{j+1}/(j+1)!$ por Bonferroni. El numerador tiene base $O(\log L)$ por Mertens y la razón es menor que cualquier potencia fija de $1/L$ eventualmente. El producto completo es al menos $\prod_{Y<p\le Z}(1-r/p)\gg(c_Y/\log Z)^r$, por comparación con las potencias de $1-1/p$ y convergencia de $\sum p^{-2}$. La truncación impar acota por abajo.

### 2.2. Grado de un punto en el primer tramo

Si $x$ sobrevive al primer tramo, el número de primos $q\in P_n$ en un intervalo de longitud $D\ge D_*$ para los que $x+q$ sobrevive al primer tramo es
$$
 \ll \frac{D}{L}\frac{c_Y}{\log Z}.                                 \tag{3}
$$
Vale igual para $x-q$. Para $p\le w=n^{1/1000}$ se excluye $q\equiv0\bmod p$. Para $Y<p\le Z$ se excluye además $q\equiv a_p-x\bmod p$ siendo $a_p$ la clase borrada, o su opuesto si se usa $x-q$. Es una segunda clase distinta por la hipótesis sobre $x$. Eventualmente $Z<w$. La proporción esperada del producto independiente es
$$
 \prod_{p\le w}(1-1/p)\prod_{Y<p\le Z}(1-1/(p-1))\ll L^{-1}c_Y/\log Z.
$$

Incluimos el argumento de criba superior. Sean $P=\prod_{p\le w}p$, $R_0=n^{1/25}$, $\nu(p)$ el número de residuos excluidos, $g(p)=\nu(p)/p$ y $h(p)=g(p)/(1-g(p))$, extendidos multiplicativamente sobre divisores de $P$. Sea $G=\sum_{d\mid P,\ d\le R_0}h(d)$. Con las probabilidades en todos los divisores proporcionales a $h(d)$, se tiene $\mathbb E\log d=\sum_{p\le w}g(p)\log p\le\log w+\log Z+O(1)<(\log R_0)/2$ por Mertens. Por Markov, $G\ge\tfrac12\prod_{p\le w}(1-g(p))^{-1}$. Para $d\mid P,d\le R_0$ se eligen pesos por inversión sobre múltiplos de modo que
$$
 \sum_{d:\,k\mid d}\lambda_dg(d)=\mu(k)h(k)/G\qquad(k\mid P,\ k\le R_0).
$$
La inversión da $\lambda_1=1$ y $|\lambda_d|\le1/g(d)\le d$. Se mayoriza el indicador de admisión por el cuadrado de $\sum_d\lambda_d1_{\text{excluido en cada }p\mid d}$. Al sumar sobre el intervalo, el coeficiente de $D$ es
$$
 \sum_{d,e}\lambda_d\lambda_e g([d,e])
 =\sum_k h(k)^{-1}\Big(\sum_{k\mid d}\lambda_dg(d)\Big)^2=1/G,
$$
pues $1/g((d,e))=\sum_{k\mid(d,e)}1/h(k)$. El error es $O(R_0^6)$, ya que cada par de divisores cuesta a lo sumo $|\lambda_d\lambda_e|\nu([d,e])\le R_0^4$ y hay a lo sumo $R_0^2$ pares. Es $o(D/L^2)$, lo que demuestra (3).

### 2.3. Segundo tramo

Sea $\sigma=\prod_{Z<p\le n/2}(1-1/p)\sim(\log Z)/L$. Para $r\le8$ posiciones distintas en $[1,n]$, la probabilidad de superar juntas el segundo tramo es
$$
 \sigma^r+O(\exp(-900\sqrt L)).
$$
En cada primo, si los residuos son distintos la diferencia entre el factor exacto y el independiente es $O(1/p^2)$, y en otro caso $O(1/p)$. Cada par de posiciones coincide módulo a lo sumo $L/\log Z$ primos del tramo porque su diferencia está entre $1$ y $n$ en valor absoluto. La estimación se sigue sumando errores de productos con factores en $[0,1]$.

En cualquier familia fija de $O(n)$ tuplas de $r\le4$ puntos que superaron el primer tramo y tal que cada tupla interseca a $O(1)$ otras, el número que supera el segundo tramo tiene varianza $O(n+n^2\exp(-900\sqrt L))$. Basta aplicar la cuenta anterior a la unión de dos tuplas disjuntas. La media es el tamaño de la familia multiplicado por $\sigma^r$, con error $O(n\exp(-900\sqrt L))$. Por Chebyshev, salvo probabilidad a lo sumo $\exp(-600\sqrt L)$, la desviación respecto al tamaño por $\sigma^r$ es menor que $n\exp(-100\sqrt L)$. Este error es $o(D_*/(KL^a))$ para todo $a$ fijo.

Usaremos simultáneamente $O(nL^{10})$ de estas pruebas. Aunque la cota de probabilidad por prueba no permita exigir que acierten todas, por esperanza y Markov, con probabilidad $1-o(1)$ fallan a lo sumo $n\exp(-250\sqrt L)$ de ellas. Podemos exigir además el éxito de un número fijo de pruebas concretas. No se requiere independencia para estas conclusiones.

## 3. Familias de candidatos antes de borrar

Aplicamos los §§2–4 de [B-133](../todoslistas/informe.md) con el $K$ de este trabajo. Recordamos exactamente lo que se utiliza. El conteo de cinco formas primas y la elección por promedio se hacen en la escala $n=2000KN$. No usan la potencia del logaritmo en $K$. Dan un conjunto inicial de $g_0\gg s/L^5$ índices y parámetros $A,h_1,h_2$. Ponemos
$$
 \mathcal C=\{0,-h_1,-2h_1,-h_2,-2h_2\},\quad
 R=\{A+c\bmod K:c\in\mathcal C\},\quad
 T=P_n\cap\{A+c+Kd:c\in\mathcal C,\ |d|\le N,\ d\in\mathbb Z\}.
$$
Se tiene $|R|\le5$ y $T\subset[0{,}60n,0{,}625n]$. La poda de B-133 da un conjunto $J$ de al menos $g_0/2$ índices, cinco primos $p_i+c=A+Kv_i+c$ por índice, todos distintos, y una partición de $T$.

* En $S$ están esos $5|J|$ primos. En dos grupos $j=1,2$ por separado se prepara un ciclo de cuatro puntos por índice, con bajos $z+Ku_i,z+Ku_i+h_j$ y altos $z+A+Kw_i-h_j,z+A+Kw_i$. Sus diferencias diagonales son $p_i-h_j$ y las de la otra diagonal son $p_i,p_i-2h_j$. Las diferencias cruzadas entre índices de un grupo nunca están en $S$.
* En $U$ están los primos de la forma $A+c+K(w_k-u_i)$ con $i\ne k$ en $J$. Se prepara una pareja propia por primo, con puntos $z+Ku_i,z+A+c+Kw_k$. Se agrupan las representaciones con $c$ común e índices disjuntos. Toda diferencia prima entre mitades en el grupo pertenece a $U$. Hay $O((N/s)L^6)$ grupos por la poda y elección de B-133.
* En $V=T\setminus(S\cup U)$ están los colores que no se forman.

Usamos $z\in[n/10,0{,}11n]$ entero de una etiqueta prefijada módulo $K$, común a todo un grupo. Respecto a B-133 solo se amplía el intervalo de traslaciones. Los bajos siguen en $[0{,}09n,0{,}13n]$, los altos en $[0{,}68n,0{,}75n]$ y ninguna diferencia interna depende del desplazamiento común.

Pasamos a $q\in P_n\setminus T$ y ponemos $d=n-q$. Si $d<D_*$ no preparamos pareja. Para $d\ge D_*$ y $q\bmod K\in R$, se aplica la partición de B-133 §5.2 por residuo módulo $2K$ y componente del complemento de sus ventanas. Hay $O(1)$ grupos. Dentro de uno se toma
$$
 x_q=d/2+\theta,\qquad y_q=x_q+q,
$$
con un solo $\theta\in[-D_*/20,D_*/20]$ para todo el grupo que haga $x_q$ entero del residuo prefijado. Los valores posibles de $\theta$ están separados por $K$. Todos los $x_q$ son distintos, al igual que los $y_q$. El cruce $y_q-x_{q'}=(q+q')/2$ queda fuera de $T$ por convexidad y conservación del residuo, y $0{,}45d\le x_q\le0{,}55d$.

Se preparan $J_*=\lceil L^4\rceil$ copias de cada grupo de parejas, tanto las de $U$ como las de este último tipo. Cada copia tendrá su propia traslación. En los dos grupos de ciclos basta una copia. El total de grupos contando las copias es $O((N/s)L^{10})=o(K)$. Como en B-133 §5.3, una etiqueta $b$ determina conjuntos de residuos $b+X', b+Y'$ en los lados bajo y alto, con $|X'|,|Y'|\le2$. Se evitan coincidencias en el mismo lado y diferencias altas menos bajas en $R$ entre grupos distintos, lo que excluye $O(1)$ etiquetas por grupo anterior. Se hace también entre copias de un mismo grupo. Toda progresión de traslaciones usada aquí tiene longitud al menos $D_*/(200K)$. La elección final retendrá a lo sumo una copia de cada pareja.

Quedan los primos con $d\ge D_*$ y $h=q\bmod K\notin R$. El §5.4 de B-133 da conjuntos de residuos $X,Y'$ para puntos bajos y altos, sin coincidencias con los grupos anteriores en el mismo lado, sin diferencias de $R$ entre sí ni con dichos grupos, y con $\gg K$ valores de $b\in X$, $b+h\in Y'$ para cada $h\notin R$. Se parte cada uno de los dos conjuntos en dos colores, poniendo monedas independientes por elemento y por lado. Para un $h$ fijo los ensayos de que ambos extremos tengan el mismo color prescrito son independientes con probabilidad $1/4$, por inyectividad en cada lado. Chernoff y una unión sobre los a lo sumo $2K$ condiciones dan una partición con $\ge\beta K$ opciones de cada color para cada $h$, con $\beta>0$ absoluta. Las letras $Y'$ aquí denotan residuos, ajenos al corte $Y$.

Partimos los valores de $d$ en escalas $D\le d<2D$, $D=2^jD_*$ con $j\ge0$. Para cada $q$ usamos las parejas candidatas $x,x+q$ con $0{,}45d\le x\le0{,}55d$ en los residuos correspondientes al color $j\bmod2$. Para cada residuo permitido existe una progresión de al menos $D_*/(200K)$ candidatos. Entre escalas adyacentes no hay coincidencias por la partición en colores. Entre escalas a distancia dos o más, las dos cantidades $x$ y $n-(x+q)$ están ambas en $[0{,}45d,0{,}55d]$ y el mayor de ambos parámetros $d$ supera el doble del menor. Tampoco hay coincidencias en ese caso. Todos los puntos bajos de todas las familias son menores que $0{,}30n$ y todos los altos superan $0{,}65n$.

## 4. Elección después de la criba

Aplicamos las estimaciones del §2 a las familias prefijadas en el §3. La condición de intersección del §2.3 se cumple para las traslaciones de una misma tupla de hasta cuatro puntos, pues hay a lo sumo dieciséis desplazamientos de colisión. También para todas las parejas candidatas de un solo primo y para listas de puntos distintos. Hay $O(nL^{10})$ pruebas incluso contando una por punto y por escala en la estimación de grados que sigue. Trabajamos en el suceso de probabilidad $1-o(1)$ de §2.3.

**Ciclos.** Para cada índice y cada uno de los dos grupos, (2) y §2.3 dan una proporción $\gg c_Y^4/L^4$ de traslaciones con los cuatro puntos vivos, salvo las pruebas fallidas. Quedan $\gg g_0$ índices que cumplen las dos condiciones porque $n\exp(-250\sqrt L)=o(g_0/L^8)$. Tomando dos traslaciones comunes independientes y uniformes sobre las progresiones originales, el promedio del número de índices con ambos ciclos vivos es $\gg g_0/L^8$. Fijamos una realización que retiene
$$
 G\gg g_0/L^8\gg s/L^{13}
$$
índices completos y desechamos los demás ciclos por entero. Los colores de $S$ de los índices desechados dejan de poder usarse en parejas. En efecto los cruces de $U$ no están en $S$, incluso si los índices de sus representaciones ya no tienen ciclos.

**Parejas en grupos etiquetados.** Se renuncia a los $q$ en que haya fallado una prueba de traslaciones para alguna copia. Para cada $q$ restante, en cada copia la fracción de traslaciones que lo salvan es $\gg c_Y^2/L^2$. Se toma una traslación uniforme por copia, común a todos sus objetos, de modo independiente entre copias. Para un $q$ fijo la probabilidad de fracaso en todas es $\le\exp(-\Omega(L^2))$. Por la unión sobre $q$ se pueden salvar todos los que pasaron las pruebas. Retenemos solo una pareja por cada uno.

**Parejas en los otros residuos.** En cada escala, tras el primer tramo hay $\gg c_Y^2D/(\log Z)^2$ parejas por $q$ por (2) sumada sobre los residuos elegibles. Tras el segundo hay al menos $c_1 c_Y^2D/L^2$, salvo los $q$ de pruebas fallidas, con $c_1>0$ absoluto. Para cada punto $x$ vivo tras el primer tramo, en la escala correspondiente contamos sus posibles vecinos que sobreviven al primer tramo. Por (3) hay $\ll Dc_Y/(L\log Z)$. Aplicamos la prueba de §2.3 a la lista de **vecinos** como tuplas de un punto, sin incluir $x$ en ellas. Así, cuando $x$ está aún vivo, su grado tras el segundo tramo es a lo sumo $\Delta=c_2 c_YD/L^2$ para $c_2$ absoluto, salvo puntos excepcionales. La prueba es incondicional, aunque solo se utilice si $x$ sobrevive. Quitamos los puntos excepcionales. En una lista de un solo $q$ cada punto quita a lo sumo una pareja, así que las pérdidas son $o(D/L^2)$ uniformemente por §2.3.

Recortamos las listas válidas de cada escala al tamaño común $r_D=\lfloor c_1 c_Y^2D/(2L^2)\rfloor$. Elegimos una pareja de cada lista independientemente y uniformemente. Un suceso malo especifica dos listas diferentes y una elección en cada una que colisiona. Su probabilidad es $r_D^{-2}$. Solo hace falta tomar como dependencias los demás sucesos que compartan alguna de sus dos listas. Hay como máximo $4r_D\Delta$ de ellos, contando los dos extremos por pareja de cada lista. Para $Y$ suficientemente grande se tiene $e(4r_D\Delta+1)\le r_D^2$ porque $c_Y\to\infty$ con $Y$. El lema local simétrico de Lovász da una elección sin colisiones. Las escalas son disjuntas en puntos y las parejas elegidas no crean ninguna diferencia de $T$, por las restricciones previas de residuos.

**Puntos adicionales.** Exigimos además que pase la prueba para los puntos de $[0{,}45n,0{,}55n]$. Aplicando (2) a un solo punto y §2.3 hay $\gg c_Y Q$ supervivientes, en particular más de $m=|P_n|\sim Q/2$ para $Y$ suficientemente grande. Todos son aislados para $T$ por distancia.

## 5. Brecha resultante

Sea $a$ el número de parejas propias conservadas fuera de los ciclos, $v$ el número de colores de $V$ más los de los ciclos retirados, y $b$ el número de los demás colores sin pareja reservada. Incluimos en $b$ los del extremo $d<D_*$ y los que fallaron las pruebas de parejas. Se tiene
$$
 m=5G+a+v+b,\qquad b\le D_*+1+O(n\exp(-250\sqrt L))=o(G).
$$
A los $8G+2a$ puntos de ciclos y parejas agregamos $G+v+b\le m$ de los puntos adicionales. Llamemos $H$ a la unión. Las diferencias de colores de los ciclos son exactamente las previstas y ninguno de los $v$ colores tiene pareja. Como en B-133 §6, los $5G$ colores de ciclos dan como máximo $3G$ parejas en un emparejamiento con colores distintos. Se permiten incluso todas las $b$ posibles parejas imprevistas. Se obtiene
$$
 I_n(H)\le m+3G+a+b,\qquad F_n(H)=|H|=9G+2a+v+b.
$$
Para la igualdad fraccionaria se ponen pesos $1/2$ en las aristas de ciclos, la unidad en cada pareja propia y el crédito sobrante en los puntos adicionales. Por tanto $F_n(H)-I_n(H)\ge G-b$, como se quería. La demostración proporciona una obstrucción a deducir buen redondeo **solo de la omisión de residuos**. Una lista mayor podría tener más parejas disponibles.

## 6. Controles finitos

El [verificador](verificar.py) reconstruye una lista estrictamente contenida en los huecos de una criba inferior para $n=213$. Con corte cinco hay 24 módulos de criba, 97 supervivientes y una lista de 24 puntos entre ellos. Para los veinte primos altos las únicas parejas de la lista son las de los dos ciclos. Se alcanzan 24 puntos por pesos y 23 de manera íntegra. La prueba adversaria modifica una de las clases para que la contención falle. Es una comprobación de la distinción entre listas y de los óptimos, sin pretensión de aplicar a este tamaño la condición suficiente sobre $Y$.

También se comprueba la identidad de la criba superior para 16 pesos sobre un período de 2310 y se calculan media y varianza del número de traslaciones supervivientes sobre 17 017 elecciones posibles. Se usa aritmética exacta y se incluyen tuplas que se cruzan y que tienen colisiones internas de residuos. Estos controles no prueban los pasos asintóticos ni la aplicación del lema local.
