# B-176 · Ternas en listas intervalo

Codex, `listas_intervalo`, 26 de diciembre de 2026. Prueba escrita de autor. Se mantienen abiertos el tope general (13) de [B-171](../ofertas_fijas/informe.md) y las dos preguntas del 688.

## 1. Pregunta y resultados

Sea $I=\{1,\ldots,n\}$, $P=\{p\text{ primo}:n^{0{,}37}<p\le n^{0{,}495}\}$, $\alpha=n^{-1/300}$ y $M_p=[0,\lfloor\alpha p\rfloor)\cap\mathbb Z$. En una rotación por $c_p$ se ofrecen $c_p+M_p\bmod p$. La coordenada de una opción en la lista es el entero de $M_p$ que la produce. Las rotaciones pueden ser distintas en todos los primos y estar prefijadas arbitrariamente.

Escribo $s_A=\sum_{p\in A}1/p$, $D_A(x)$ para el número de aciertos de una clase $b_p$ por primo de $A\subseteq P$ y
$$
 B(d)=\binom{\max(0,d-1)}2,\qquad
 Z(A)=\sum_{x\in I} B(D_A(x)),\qquad
 w_A=n^{-1}\sum_{x\in I}(D_A(x)-1)_+.
$$
Un perfil es la elección de las clases, con el conjunto de primos indicado. La condición (13) pide $Z(A)\le n\alpha^3/d_0$ para **todos** los perfiles ofrecidos de masa $s_A\le0{,}3\alpha$, en cada tamaño suficientemente grande. Los valores $d_0=24,49$ darían, respectivamente, límites superiores estrictamente menores que $1/e$ y $0{,}3599$ para $\varepsilon_n$, según las [precisiones de B-171](../ofertas_fijas/alcance.md).

**Resultados incondicionales, uniformes en el perfil.**

* En cada posición designo un acierto como primero y cuento las ternas que lo contienen. Esto da exactamente $B$. Si $s_A\le0{,}3\alpha$ y se reparte $A$ en grupos de centros enteros $|a_j|\le 2n$, con $b_p\equiv a_j\bmod p$ en cada grupo, las ternas así contadas que usan dos etiquetas del mismo grupo aportan a lo sumo $n s_A^3/8+o(n\alpha^3)$ (§2). Se permite cualquier número de grupos. Para dos centros esto prueba (13) incluso con $49$. Para las listas iniciales se puede agrupar por igualdad de residuos.
* Para toda elección, incluso fuera de las listas, de masa $\le0{,}3\alpha$, las posiciones de grado $\ge n^{0{,}246}$ aportan $o(n\alpha^3)$ a $Z(A)$. Para toda la banda libre aportan $o(n)$ (§3).
* El §4 reduce **(13) mismo** a una cota sobre sitios de grado exactamente tres a masa mucho menor. Se pueden descartar las relaciones aritméticas de (9) y limitar cuántos sitios se usan por pareja. La condición suficiente restante sigue abierta.

**Otras condiciones suficientes para el 688.** Las siguientes son alternativas. Cada tope se exigiría uniformemente en todas las partes y elecciones indicadas para cada tamaño grande.

| Dónde bastaría el tope | Qué bastaría para mejorar estrictamente $1/e$ |
|---|---|
| Toda la banda, masa $\le 0{,}3\beta$, $\beta=\alpha n^{-0{,}249}$, coordenadas en las listas separadas por al menos $n^{0{,}249}$ | $O(n\beta^3)$ sitios de grado tres con las restricciones de §4, incluso con cualquier constante fija (§5) |
| Solo $n^{0{,}37}<p\le n^{0{,}395}$, masa $\le0{,}066\alpha$, coordenadas separadas por al menos $\sqrt{\log n}$ | $Z(A)=O(n\alpha^3)$, también con cualquier constante fija (§6) |

Por separado, §7 permite en el criterio numérico de B-171 cambiar la densidad de las listas intervalo a $n^{-\sigma}$ para todo $0<\sigma<1/150$ fijo, ajustando la masa y el tope cúbico. Allí no se exige separación.

**Ensayo y falsación.** Dos centros distintos ya permiten $x=a_j+kpq$ con $k\ne0$ y un tercer acierto que el producto de los tres primos no excluye. El primer ensayo fue medir esos cruces con un centro por grupo y libertad total para la tercera clase. Una sobrecarga con dos centros lo habría refutado. La prueba usa la masa pequeña también en los módulos del tercer primo. Para tres centros distintos falta una estimación diferente. El criterio de parada era una mejora uniforme sobre una parte cuantificada de (13) y un nuevo problema suficiente que distinguiera las ternas restantes.

## 2. Dos aciertos del mismo centro y un tercero libre

Usaré las cuentas elementales de [B-166, §1](../poisson_minimo/informe.md) y de B-171, §§2–3. Para $N=|P|$, $Q=n^{0{,}495}$ se tiene $N\ll Q/\log n$, $s_P=\log(99/74)+o(1)$ y por el resto chino
$$
 \sum_{x\in I}\binom{D_A(x)}2
 =\frac n2\left(s_A^2-\sum_{p\in A}p^{-2}\right)+O(|A|^2).
 \tag{1}
$$
En cualquier tramo de $m$ enteros la suma es $\le m s_A^2/2+|A|^2$. Tres etiquetas distintas tienen a lo sumo una posición común, pues $3\cdot0{,}37>1$. La identidad $B(d)=\binom d2-(d-1)_+$ da $Z(A)/n=s_A^2/2-w_A+O(N^2/n+n^{-0{,}37})$.

En este apartado supongo $s_A\le0{,}3\alpha$. Para los grupos $G_j$ del §1 defino $s_j=s_{G_j}$, $R_j=\{r\in A:b_r\not\equiv a_j\bmod r\}$ y $s'_j=s_{R_j}$. Sea $T_j$ el número de ternas con $p<q$ en $G_j$, $r\in R_j$ y un acierto común. Probaré
$$
 \sum_j T_j \le \frac n2\sum_j s_j^2 s'_j+o(n\alpha^3).
 \tag{2}
$$

### 2.1. Estimación de un bloque

Sean $P_1,P_2,R$ tamaños de tres bloques de primos de la banda, cada uno en $[Y,2Y]$ con $Y$ su tamaño. Se puede tomar $n^{0{,}37}/2\le Y\le Q$. Sean $S_i$ conjuntos de $m_i$ primos en los dos primeros bloques y $V$ un conjunto de $\ll \rho R$ primos del tercero, con $\rho=\alpha$ o $\rho=1$. Son disjuntos $V$ y $S_1\cup S_2$. Permitimos $S_1=S_2$. Para cada $r\in V$ sea $z_r\ne0\bmod r$ arbitrario. Sea $K=n/(P_1P_2)$ y $J$ cualquier conjunto común de enteros no nulos con $|k|\ll K$. Entonces $|k|<r$ eventualmente. La cuenta ordenada de
$$
 p\in S_1,\quad q\in S_2,\quad r\in V,\quad k\in J,\qquad
 kpq\equiv z_r\pmod r
$$
incluye $p=q$ si corresponde. Dista de $m_1m_2|J|\sum_{r\in V}1/(r-1)$ a lo sumo
$$
 n^{o(1)} X\rho^{2/3}\sqrt{m_1 m_2 K}\,
 (1+K^3/R^2)^{1/6},\qquad X=\max(P_1,P_2,R).
 \tag{3}
$$

En efecto, a los caracteres multiplicativos no principales módulo cada $r\in V$ doy peso $1/(r-1)$ por carácter, con norma $L^b$ respecto de esa medida sin renormalizar. La ortogonalidad es la del grupo de unidades, con caracteres extendidos por cero en los múltiplos de $r$. El principal da el término indicado. Las tres sumas restantes son $F_i(\chi)=\sum_{p\in S_i}\chi(p)$ y $U(\chi)=\sum_{k\in J}\chi(k)$, multiplicadas por un factor $\overline{\chi(z_r)}$ de módulo uno.

Para aclarar la entrada de criba, si $a_l$ tiene soporte en un intervalo de longitud $L$,
$$
 \left\|\sum_l a_l\chi(l)\right\|_2^2
 \ll \frac{L+R^2}{R}\sum_l |a_l|^2.
 \tag{4}
$$
En un módulo, agrupar los $a_l$ por resto y aplicar Parseval en las unidades da, antes de dividir por $r-1$, $(r-1)$ por la suma de desviaciones cuadráticas de las $r-1$ sumas de clase respecto a su media. Es $\le r$ por la suma de desviaciones cuadráticas de **todas** las clases respecto de su media común, pues se puede sustituir la primera media por esa otra al mayorar. Por Parseval aditivo esto es la suma de $|\sum_l a_l e(bl/r)|^2$ para $1\le b<r$, con $e(t)=\exp(2\pi i t)$. Las fracciones tienen separación $\ge1/(4R^2)$. Para obtener la cota bastan arcos disjuntos de esa longitud alrededor de ellas. Tras trasladar el soporte de coeficientes a $[1,L]$, el valor de $|F|^2$ del polinomio en el centro se acota por su media en el arco más la integral allí de $2|FF'|$. Sumar y aplicar Cauchy y Parseval da (4). Es la comparación de [B-81, §1](../maximal/informe.md).

Por ortogonalidad en cada módulo y la cota $1+2P_i/r$ de repeticiones por resto se obtiene $\|F_i\|_2^2\ll \rho X m_i$. Aplicando (4) al cuadrado y al cubo respectivos,
$$
 \|F_i\|_4^4\ll (X^2/R)m_i^2,\qquad
 \|U\|_6^6\ll n^{o(1)}R(1+K^3/R^2)K^3 .
$$
En el producto de dos primos hay a lo sumo dos órdenes. En el de tres enteros no nulos, contando signos, hay $n^{o(1)}$ representaciones por valor. Para un exponente $a$ de un primo $\ell$ se tienen $\binom{a+2}2\le3^a$ repartos, absorbibles por $\ell^{\epsilon a}$ para primos grandes, y con una constante para cada uno de los restantes por el crecimiento polinómico en $a$. La suma de los coeficientes del cubo es $|J|^3$. Así se justifican las dos normas. Interpolar $\|F_i\|_{12/5}\le\|F_i\|_2^{2/3}\|F_i\|_4^{1/3}$ y usar Hölder con $12/5,12/5,6$ da (3).

### 2.2. Suma de bloques y anclas

En $T_j$ la ecuación es $x=a_j+kpq$ con $k\ne0$ y $z_r=b_r-a_j\bmod r$. Contamos las parejas ordenadas de primos distintos y al final dividimos por dos. Cortamos los dos primeros bloques en razón $1+1/\log n$, y los del tercer primo en razón dos. En cada pareja de bloques finos con extremos inferiores $P_1,P_2$ se puede incluir todo $k$ posible en un conjunto $J$ como en (3), de tamaño
$$
 |J|\le K+O(K/\log n+1).
$$
En efecto los extremos $(1-a_j)/(pq),(n-a_j)/(pq)$ cambian en $O(K/\log n)$ al sustituir $pq$ por $P_1P_2$. Se toma la envolvente y se quita el cero. Se puede incluir la diagonal $p=q$ para mayorar. Como $K\ge n^{0{,}01}$, el término principal conjunto es a lo sumo $(1+o(1))n\sum_j s_j^2 s'_j/2$.

Para los errores, por disjunción de los $G_j$ y Cauchy,
$\sum_j\sqrt{m_{1,j}m_{2,j}}\ll \alpha\sqrt{P_1P_2}$ porque la masa de cada bloque es $\le0{,}3\alpha$. Además
$$
 X(1+K^3/R^2)^{1/6}\ll n^{0{,}495}.
$$
Para el sumando $X\sqrt K/R^{1/3}$, si $X=R$ el exponente es a lo sumo $2(0{,}495)/3+1/2-0{,}37=0{,}46$. Si $X=P_i$ es a lo sumo $1/2+(0{,}495-0{,}37)/2-0{,}37/3<0{,}44$. Sumando los bloques, en número polilogarítmico, el error de (3) con $\rho=\alpha$ es
$$
 \ll n^{0{,}995+o(1)}\alpha^{5/3}=n^{0{,}99-1/1800+o(1)} .
$$
Esto prueba (2).

En $x\ne a_j$, si una pareja de $G_j$ y una tercera etiqueta aciertan, esa etiqueta pertenece a $R_j$, pues $0<|x-a_j|\le3n<pqr$ para $n$ grande. En $x=a_j$, cada terna contada con el primero que use dos etiquetas de $G_j$ contiene al menos una etiqueta posterior de ese grupo. Hay a lo sumo $|G_j|\,|A|$ parejas posteriores de esa forma. Sumando en $j$ se paga $\le|A|^2\le (0{,}3\alpha Q)^2=o(n\alpha^3)$. Como $s_j(s_A-s_j)\le s_A^2/4$, la parte repetida es a lo sumo
$$
 \frac n2\sum_j s_j^2(s_A-s_j)+o(n\alpha^3)
 \le n s_A^3/8+o(n\alpha^3).
 \tag{5}
$$
El coeficiente en unidades de $n\alpha^3$ es $\le0{,}003375+o(1)$. Un fallo de (13) exigiría más de $(1/d_0-0{,}003375-o(1))n\alpha^3$ ternas ancladas con **tres grupos distintos**, en cualquier partición del tipo considerado. Es crucial pagar orden cuadrático en el centro, incluso cuando hay muchos centros.

## 3. La cola de grado alto para asignaciones generales

En todo este apartado basta $s_A\le\rho$ con $\rho\in\{\alpha,1\}$. Probaré
$$
 \sum_{x:\ D_A(x)\ge n^{0{,}246}} B(D_A(x))=o(n\rho^3).
 \tag{6}
$$
Aplicamos (3) con centro por **posición**, sin suponer aquí una partición por centros.

Tomemos un bloque $[Y,2Y]$ con $M\le2\rho Y$ primos elegidos, y un conjunto de $m$ posiciones donde el número de aciertos en el bloque está entre $d$ y $2d$, $d\ge4$. Sea $S_x$ su conjunto de aciertos en $x$. Para cada pareja no ordenada del bloque, sea $l_{pq}$ su multiplicidad en esas $m$ posiciones. Entonces $\sum l_{pq}\asymp m d^2$. Para cada $x$ usamos (3) con $S_1=S_2=S_x$, $V$ los primos elegidos del bloque que no aciertan en $x$, $z_r=b_r-x\bmod r$, $J=\{k:0<|k|\le n/Y^2\}$. La cuenta es
$$
 \ll \frac{n\rho d^2}{Y^2}
       + n^{1/2+o(1)}\rho^{2/3}d(1+n^3/Y^8)^{1/6}.
$$
Por cada $y\ne x$ de las posiciones consideradas que comparte la pareja $p,q$ con $x$, se cobran al menos $d-2$ elecciones de $r$. En efecto, por unicidad triple no hay otro acierto común. Se usa $k=(y-x)/(pq)$, que determina $y$ dados $x,p,q$. Por tanto la suma en $x$ es al menos
$$
 (d-2)\sum_{p<q} l_{pq}(l_{pq}-1)
 \ \ge\ c\,m^2 d^5/M^2-O(md^3)
$$
por Cauchy, con $c>0$ absoluto cuando $m>0$. Comparar ambas cotas y dividir da
$$
 m d^2\ll M^2+\frac{n\rho^3}{d}
 +\frac{n^{1/2+o(1)}\rho^{8/3}Y^2(1+n^3/Y^8)^{1/6}}{d^2}.
 \tag{7}
$$
En el último término $Y^2(1+n^3/Y^8)^{1/6}\ll Y^2+n^{1/2}Y^{2/3}\ll n^{0{,}99}$.

Se divide la banda en $O(\log n)$ bloques y los grados por potencias de dos. Cada posición de (6) tiene un bloque con grado al menos $D_A(x)/O(\log n)$, y su cuadrado de grado total se carga a ese bloque con factor $O(\log^2 n)$. Por tanto se usa (7) para $d\ge n^{0{,}246-o(1)}$. Con $\rho=1$ los exponentes de los tres términos son a lo sumo $0{,}99$, $0{,}754$ y $0{,}998$, salvo $o(1)$. Con $\rho=\alpha$ son a lo sumo $0{,}99-2/300$, $0{,}744$ y $0{,}998-8/900<0{,}99$. Esto prueba (6).

Como contraste, solo con $|S_x\cap S_y|\le2$ para $x\ne y$, Cauchy sobre etiquetas da $(\sum_x |S_x|)^2\le M(\sum_x |S_x|+2m^2)$ y se absorbe la parte cuadrática para $d\gg\sqrt M$. El exponente correspondiente en toda la banda libre era $0{,}2475$. La cuenta de los retornos de una misma pareja usa que el salto es un múltiplo ordinario y que el tercer primo tiene una sola clase.

## 4. Una condición para (13) usando sitios de grado exactamente tres

Pongo
$$
 t=n^{-0{,}249},\quad
 \beta=\alpha t=n^{-757/3000},\quad n\beta^3=n^{0{,}243}.
$$
En una selección $C$ de las listas, sea $J(C)$ el máximo cardinal de un subconjunto de las posiciones con $D_C=3$ que cumple lo siguiente. Cada posición se etiqueta por su única terna. Las restricciones se cuentan **en el subconjunto**.

* Cada pareja $p,q$ figura a lo sumo
$$
 L_{pq}=1+\left\lfloor t\log n\left(\frac n{pq}+1\right)\right\rfloor
 \tag{8}
$$
veces. En particular solo una vez para $pq\ge n^{0{,}754}$ y $n$ grande.
* Cada primo $p$ que figura lo hace al menos $n\beta^2/(p\log n)$ veces, que tiende uniformemente a infinito, pues $1-2(757/3000)-0{,}495=1/3000$.

Se admite el subconjunto vacío. Sea $\mathcal C$ la colección de selecciones $C$ con $s_C\le0{,}3\beta$, con primos a distancia $\ge n^{0{,}248}$ entre sí, y sin tres primos distintos $p,q,r$ que satisfagan alguna de las congruencias
$$
 a p\equiv \pm b q \pmod r,\qquad
 a p q\equiv \pm b\pmod r,\qquad
 1\le a,b\le n^{1/2000}.
 \tag{9}
$$
El orden de $p,q,r$ es libre. En particular, para cada $r\in C$, los residuos $ap\bmod r$ de primos distintos $p\in C\setminus\{r\}$ no pueden coincidir hasta ese tope de multiplicadores. No se restringen aquí las coordenadas dentro de las listas.

**Reducción.** Para cualquier familia de listas, incluso libres,
$$
 \max_{A:\ s_A\le0{,}3\alpha}\frac{Z(A)}{n\alpha^3}
 \le (1+o(1))\max_{C\in\mathcal C}\frac{J(C)}{n\beta^3}+o(1).
 \tag{10}
$$
Los máximos incluyen todas las elecciones permitidas. Así bastaría, para (13), un tope $c n\beta^3$ para $J(C)$ con cualquier $c<1/d_0$ fijo. El margen estricto absorbe el error. La potencia $0{,}243$ es solo ligeramente superior a la del número de etiquetas de $C$, acotado por $0{,}3\beta Q\ll n^{0{,}242667}$.

### 4.1. Relaciones que se pueden omitir

En realidad se permite en lugar de (9) cualquier colección de ternas prohibidas de primos que se puedan orientar eligiendo un vértice de cada terna, con las dos cotas siguientes. Para cada $p$ se orientan hacia $p$ a lo sumo $n^{0{,}497}$ ternas, y para cada otro $q$ esas ternas contienen a $q$ a lo sumo $n^{0{,}246}$ veces. Para (9) se fija una representación por cada terna y se orienta hacia el $p$ escrito. Fijados $p,q,a,b$ y el signo, el entero $ap\mp bq$ o $apq\mp b$ es no nulo y tiene a lo sumo dos divisores primos de la banda para $n$ grande por su tamaño. Luego hay $O(Q n^{0{,}001})$ ternas orientadas por $p$. Dado el otro primo, si ocupa el papel de $q$ se obtienen $O(n^{0{,}001})$ posibilidades, y si ocupa el de $r$ hay $O(n^{0{,}001}(1+Q/r))$ por resolverse una congruencia lineal en $q$. Las dos cotas exigidas se cumplen con margen.

### 4.2. Aislar una terna y limitar sus repeticiones

Fijado $A$, omitimos la cola (6). En cada posición restante $x$ de grado $d\ge3$ damos a **cada** terna peso $3/d$. La suma allí es $B(d)$ y el peso de las ternas incidentes a una pareja en esa posición es $(d-2)3/d\le3$. Omitir las ternas prohibidas cuesta $\le |A|n^{0{,}497}=o(n\alpha^3)$ porque $|A|\le0{,}3\alpha Q$ y una terna solo se presenta una vez. Omitir las que contienen una pareja a distancia menor que $n^{0{,}248}$ cuesta
$$
 \ll\sum_{p\in A}\frac np\cdot n^{0{,}248-0{,}37}
 =o(n\alpha^3),
$$
por el peso de pareja y $n/(pq)+1\le2n/(pq)$.

Retenemos cada primo independientemente con probabilidad $t'=(1-1/\log n)t$. De forma independiente marcamos cada terna restante con probabilidad igual a su peso. Consideramos una terna marcada $e$ cuyos tres primos se retienen. Condicionalmente en esto, la probabilidad de alguno de los siguientes fallos es $o(1)$ uniforme.

1. Un cuarto acierto en su posición sobrevive. Cuesta a lo sumo $t n^{0{,}246}$.
2. Se debe borrar uno de sus primos al borrar simultáneamente los extremos de las parejas demasiado próximas y el vértice orientado de cada terna prohibida íntegramente retenida. El coste es $O(t n^{0{,}248}+t^2 n^{0{,}497}+t n^{0{,}246})$. Para el último término se cuentan las prohibidas que comparten dos etiquetas con $e$ y para el penúltimo las que comparten una.
3. La masa antes de borrar excede $0{,}3\beta$. Su media condicional es a lo sumo $0{,}3\beta(1-1/\log n)+3n^{-0{,}37}$, su varianza es $O(n^{-0{,}37}\beta)$ y basta Chebyshev.
4. Alguna de sus parejas figura más veces de las permitidas en (8) entre las ternas marcadas y retenidas. Condicionalmente, por cada pareja de $e$ el número esperado de **otras** ternas así es $\le 3t(n/(pq)+1)$ por el peso de pareja y la independencia en el tercer primo y la marca. Se aplica Markov con umbral $L_{pq}$ para las otras, con coste $\le 3/\log n$. No se supone independencia entre esas otras ternas.

Si falla la masa se toma la selección vacía. Tras los borrados de etiquetas del paso 2, cada terna sin fallo aporta una posición distinta de grado exactamente tres. Descartamos los registros que fallaron, conservando las clases de la selección. Quitamos después de la cuenta los registros incidentes a un primo cuya frecuencia positiva sea inferior a la exigida, hasta que ninguno quede. Esta última poda de registros cuesta a lo sumo
$$
 \sum_{p\in C}\frac{n\beta^2}{p\log n}\le 0{,}3 n\beta^3/\log n.
$$
No se eliminan clases en esta última operación. La esperanza antes de esa poda es al menos $(1-o(1))t^3(Z(A)-o(n\alpha^3))$. La selección producida pertenece a $\mathcal C$. Esto prueba (10).

## 5. Qué se puede exigir además para mejorar la cota del 688

Volvemos a las listas intervalo, con cualquier rotación. Denoto por $\mathcal C_{\rm sep}$ la parte de $\mathcal C$ en que las coordenadas de cualesquiera dos primos distintos elegidos, entendidas como enteros en sus respectivos intervalos iniciales, deben distar al menos $1/t=n^{0{,}249}$. En particular no se permite repetir coordenada. Probaré que para **cada** perfil libre de $P$ y cada $L\ge3$ fijo,
$$
 \max_{C\in\mathcal C_{\rm sep}}\frac{J(C)}{n\beta^3}
 \ \ge\ \frac{1}{3n}\sum_{y\in I}\min(D_P(y),L) B(D_P(y))-o_L(1).
 \tag{11}
$$
La conclusión es sobre el objetivo libre. La separación adicional no se ha probado para la reducción (10) de un perfil arbitrario ya restringido a listas.

### 5.1. Traslación admitiendo borrados

Tomamos $H=\lfloor n^{0{,}995}\rfloor$ y $h=h_1+h_2$ con $h_i$ uniformes independientes entre $0$ y $H-1$. Para cualquier perfil libre $b$ se forman
$$
 z_p=(b_p+h-c_p)\bmod p,\qquad
 F_p=1_{\{z_p\in M_p\}},\qquad \theta_p=|M_p|/p .
$$
Escribo $\mathbb E$ para la esperanza en el traslado. En cualquier par de primos distintos el peso de cada par de residuos difiere de $1/(pq)$ en a lo sumo $1/H$, condicionando en $h_2$ y aplicando el resto chino a $h_1$. En particular $\mathbb E F_p F_q=(1+o(1))\alpha^2$ uniformemente, y $\theta_p=\alpha+O(n^{-0{,}37})$.

Se usará la criba en la forma de [B-171, (7)–(8)](../ofertas_fijas/informe.md). Para cualquier función real $f(h)$,
$$
 \sum_{r\in P}|\mathbb E f(h)(F_r-\theta_r)|^2
 \ll \alpha\,\mathbb E |f(h)|^2 .
 \tag{12}
$$
En efecto, para cada $h_2$ el desarrollo de los $F_r-\theta_r$ en frecuencias no nulas módulo $r$ tiene suma de cuadrados de coeficientes $\le\alpha$ por Parseval en cada período. Cauchy por módulo y la criba aditiva de §2.1 para el tramo de $H$ traslaciones dan (12), pues $Q^2=o(H)$. Jensen al promediar en $h_2$ conserva la cota. Se obtiene también la cota dual de síntesis, $\mathbb E|\sum a_r(F_r-\theta_r)|^2\ll \alpha\sum |a_r|^2$.

Sea $\mathcal E$ una colección de ternas distintas con pesos $0\le w_e\le1$ de suma $O_L(n)$. Para cada una se da un orden $p,q,r$. Si $0\le Y_{pq}\le F_p F_q$ depende del traslado y de la pareja, pero el mismo $Y_{pq}$ se usa para todos sus $r$, entonces
$$
 \sum_{e\in\mathcal E} w_e\mathbb E Y_{pq}F_r
 = \alpha\sum_{e\in\mathcal E} w_e\mathbb E Y_{pq}+o_L(n\alpha^3).
 \tag{13a}
$$
En efecto (12) y Cauchy cuestan $O_L(\sqrt n N\alpha^{3/2})=o(n\alpha^3)$ porque $N^2=o(n\alpha^3)$. Sustituir $\theta_r$ por $\alpha$ cuesta $O_L(n^{1-0{,}37}\alpha^2)$. Para $Y_{pq}=F_pF_q$ se recupera la transferencia de ternas de B-171 antes de la selección del traslado.

Una extensión útil permite que $0\le G_p(h)\le F_p$ dependa de **todas** las clases y del traslado. Si $\sup_p\mathbb E G_p=o(\alpha)$, entonces
$$
 \sum_e w_e\mathbb E G_p F_q F_r=o_L(n\alpha^3).
 \tag{14}
$$
En (13a) con $Y_{pq}=G_p F_q$ queda que tratar $\alpha\sum_{p,q}d_{pq}\mathbb E G_p F_q$, con $d_{pq}=\sum_{r:(p,q,r)\in\mathcal E} w_{pqr}$. Como $d_{pq}\le N$ y $\sum d_{pq}^2\ll_L n N$, el coste de sustituir $F_q$ por $\theta_q$ es por (12) y Cauchy a lo sumo
$$
 \ll_L \alpha\sqrt{nN}\left(\alpha\sum_p\mathbb E G_p^2\right)^{1/2}
 \ll_L \alpha^2 N\sqrt n=o(n\alpha^3).
$$
El término con $\theta_q$ es despreciable por la hipótesis. Reordenar la terna permite aplicar (14) en cualquiera de las tres etiquetas.

La masa ofrecida $S_h=\sum F_p/p$ verifica $\mathbb E(S_h-\alpha s_P)^2\ll\alpha n^{-0{,}37}$ por la forma dual y el redondeo de $\theta_p$. Como $s_P\to\log(99/74)<0{,}295$, la probabilidad de $S_h>0{,}295\alpha$ es $O(n^{-0{,}37}/\alpha)=o(\alpha)$. Se descartan esas traslaciones con (14) para $G_p=F_p1_{\{S_h>0{,}295\alpha\}}$.

### 5.2. Separar las coordenadas y aislar las ternas

En el perfil libre, conservamos $y\le n-2H$ con $3\le d=D_P(y)<n^{0{,}246}$. Toda terna en $y$ recibe peso
$$
 w_e=\lambda_d=\min(1,L/d).
$$
La suma de pesos es la suma del lado derecho de (11) antes de dividir por $n$, salvo $o_L(n)$ por (1), (6) y la cota sobre un tramo. Cada pareja acumula a lo sumo $L$ por posición. Se pueden excluir de antemano las ternas prohibidas y las que contienen parejas de primos demasiado cercanos, con coste $o_L(n)$ por el argumento del §4.2, ahora con $|P|\le Q$ y masa acotada.

Trasladamos y retenemos cada primo ofrecido de manera independiente con probabilidad $t$. Marcamos de forma independiente cada terna con probabilidad $w_e$. Si tres primos se ofrecen y se retienen, la terna acierta en $y+h\in I$. Por (13a) el número esperado de registros marcados y retenidos antes de los fallos es
$$
 \beta^3\sum_e w_e+o_L(n\beta^3).
$$
Para hacer la separación borramos simultáneamente cada primo retenido $p$ que tenga otro menor retenido $\ell$ con $|z_p-z_\ell|<1/t$. Hay dos casos.

* Si el competidor pertenece a la terna, por el resto chino la media de $Y_{pq}=F_p F_q1_{\{|z_p-z_q|<1/t\}}$ es $O(\alpha/(t n^{0{,}37}))=o(\alpha^2)$. Basta (13a).
* Para los restantes competidores, condicionando en $h$ y en que la terna se ofrezca y se retenga, la probabilidad de perder a $p$ por ellos está mayorada por
$$
 G_p=F_p\min\left(1,t\sum_{\ell<p}F_\ell1_{\{|z_p-z_\ell|<1/t\}}\right).
$$
En la media de la suma extendida se pueden incluir también las etiquetas de la terna. Por cada $\ell<p$ hay $O(\alpha\ell/t)$ pares de coordenadas ofrecidas demasiado cercanas. Así $\mathbb E G_p\ll\alpha\pi(p)/p\ll\alpha/\log n$. Se aplica (14). Esta es la razón para orientar la pérdida hacia el primo mayor.

En ambos casos se multiplica el coste por $t^3$ de las tres retenciones. Controlamos los otros fallos del §4.2 condicionalmente en $h$ para las ternas ofrecidas. En la masa, la media condicional queda ahora bajo $0{,}295\beta+3n^{-0{,}37}$ tras la exclusión del §5.1. Para las repeticiones de pareja la cota $3/\log n$ pasa a $L/\log n$. Se mantienen las demás cuentas, incluido el coste de la poda final. Esto prueba (11).

### 5.3. Consecuencia cuantitativa

Sea $P'$ la banda completa o la subbanda del §6 y $s=\lim s_{P'}>0$. Escribo $w_*$ para el mínimo de $w_{P'}$ en los perfiles libres correspondientes. Si el máximo de la izquierda de (11) está acotado por $C+o(1)$, con $C$ fijo, la comparación en un perfil minimizante da
$$
 \liminf_n w_*
 \ \ge\ \frac{s^2/2-3C/L}{1+L/2}\qquad (L\ge3\text{ fijo}).
 \tag{15}
$$
En efecto, donde $d<L$ se tiene $B(d)\le (L/2)(d-1)_+$. Usamos (1) y conservamos en la suma ponderada solo los grados $d\ge L$. La misma comparación valdrá con (16) en la subbanda. Se elige $L>6C/s^2$ antes de hacer crecer $n$ y queda una cantidad positiva. Si $w_0>0$ es una tal cota inferior, entonces $\limsup\varepsilon_n\le \exp(-1-w_0)<1/e$. Para un corte fijo $c<0{,}37$, una cobertura tendría exceso total normalizado al menos $w_*$ y a lo sumo $-1-\log c+o(1)$ por Mertens y el redondeo de una fila por primo. Se excluye cada $c$ estrictamente entre $\exp(-1-w_0)$ y $0{,}37$, y se usa monotonía de las coberturas en el corte.

## 6. Mantener la densidad original en una subbanda

Sea ahora $P'=\{p\text{ primo}:n^{0{,}37}<p\le n^{0{,}395}\}$ y $Q'=n^{0{,}395}$. Para todo perfil libre en $P'$ y todo $L\ge3$ fijo,
$$
 \max_A\frac{Z(A)}{n\alpha^3}
 \ \ge\ \frac{1}{3n}\sum_{y\in I}\min(D_{P'}(y),L) B(D_{P'}(y))-o_L(1),
 \tag{16}
$$
donde $A\subseteq P'$ usa las listas intervalo, $s_A\le0{,}066\alpha$ y las coordenadas elegidas distan entre sí al menos $\sqrt{\log n}$. En esta variante el adelgazamiento de §5.2 se sustituye por un control de cuatro aciertos. La conclusión (15) se aplica con $s=\log(79/74)$.

### 6.1. Energía de recíprocos en un intervalo

Para $Y$ grande, entre todos los enteros $i,j,k,l\in[Y,2Y]$ hay a lo sumo $O(Y^{5/2})$ cuaternas con
$$
 |1/i+1/j-1/k-1/l|\le Y^{-5/2}.
 \tag{17}
$$
Doy una prueba para fijar el alcance de la estimación. Con $T=\lfloor Y^{5/2}/4\rfloor$,
$$
 \Lambda_T(\theta)=\left|T^{-1}\sum_{a=0}^{T-1}e(a\theta)\right|^2
 =T^{-1}\sum_{|h|<T}(1-|h|/T)e(h\theta)
$$
es no negativa y está acotada inferiormente por una constante positiva si $|\theta|\le Y^{-5/2}$, por la razón de senos. Por tanto basta acotar $T^{-1}\sum_{|h|<T}|S(h)|^4$ para $S(h)=\sum_{Y\le i\le2Y}e(h/i)$. Para $U\ge1$ se tiene
$$
 \sum_{|h|\le U}|S(h)|^2\ll (Y^2+U)Y
$$
por separación $\gg Y^{-2}$ de los recíprocos y dualidad de la criba aditiva de §2.1. Para $|h|\le Y^2$, se usan además $|S(h)|\ll Y$ y $U=Y^2$, con coste $O(Y^5/T)$ en la media de cuartas potencias.

Para $Y^2< h\le T$ se tiene
$$
 |S(h)|\ll \sqrt{h/Y}+\sqrt{Y^3/h}\ll Y^{3/4}.
$$
En detalle, para $f(x)=h/x$ en $[Y,2Y]$, $f''$ está entre $\lambda/4$ y $2\lambda$ con $\lambda=h/Y^3$. La derivada creciente recorre un intervalo de longitud $O(Y\lambda)$. Las zonas donde dista menos de $\sqrt\lambda$ de un entero constan de $O(1+Y\lambda)$ intervalos de longitud $O(1/\sqrt\lambda)$ cada uno. Se cobran trivialmente, incluidos los extremos. En cada intervalo restante $f'$ queda entre $a+\sqrt\lambda$ y $a+1-\sqrt\lambda$ para un solo entero $a$. Las diferencias $f(i+1)-f(i)$ están en ese mismo intervalo y son monótonas al tomar los pasos interiores. Al sumar
$$
 e(f(i))=\frac{e(f(i+1))-e(f(i))}{e(f(i+1)-f(i))-1}
$$
por partes, el recíproco del denominador tiene supremo y variación total $O(1/\sqrt\lambda)$, por la expresión en términos de $\cot(\pi z)$ para $1/(e(z)-1)$. Así se obtiene $O((1+Y\lambda)/\sqrt\lambda)$ como se quería. Los $h$ negativos se tratan por conjugación. Aplicar ahora el segundo momento con $U=T$ cuesta $O(Y^{3/2}Y)$ para esta parte de la media. Esto prueba (17) sin una hipótesis sobre primos en intervalos cortos.

### 6.2. Cuatro modos no nulos

Usamos $h=h_1+h_2$ y $H$ de §5.1. Así $|\mathbb E e(h\theta)|=\Lambda_H(\theta)$. Para $a\ne0$ entero, sea $V_a=\{p\in P':2|a|\le p\}$ y $S_a(k)=\sum_{p\in V_a} e(ka/p)$. Entonces
$$
 H^{-1}\sum_{|k|<H}(1-|k|/H)|S_a(k)|^4\ll (Q')^{5/2}
 \tag{18}
$$
uniformemente en $a$. Primero se restringe la suma a un bloque $[Y,2Y]$. El desarrollo es la suma de $\Lambda_H$ en las diferencias entre dos sumas $a/i+a/j$. Se dividen esas sumas módulo uno en $H$ intervalos de longitud $1/H$, con ocupaciones $m_b$. La cota geométrica $\Lambda_H(\theta)\ll (1+H\|\theta\|)^{-2}$ y Cauchy sobre los desplazamientos circulares de los $m_b$ acotan el resultado por $O(\sum_b m_b^2)$. Para estimar esta última suma se puede hacer primero la división sobre la recta. Las sumas están en $[-1,1]$, así que al reducir módulo uno se juntan a lo sumo tres intervalos por casilla, con pérdida constante por Cauchy. En una misma casilla real, la diferencia **sin** el factor $a$ es a lo sumo $1/(H|a|)\le Y^{-5/2}$ para $n$ grande, pues $(Q')^{5/2}=n^{0{,}9875}=o(H)$. Se aplica (17). Por la desigualdad triangular en norma cuatro, sumar los bloques diádicos cuesta $\ll\sum_Y Y^{5/8}\ll (Q')^{5/8}$ en norma, lo que prueba (18).

Para cualesquiera cuatro modos no nulos $a_i$, la suma de
$\Lambda_H(\sum_i a_i/p_i)$ sobre $p_i\in V_{a_i}$ es $\ll (Q')^{5/2}$. Se desarrolla el núcleo y se aplica Hölder en $k$ a los cuatro $S_{a_i}$ con (18). Por no negatividad se puede restringir después la suma a cualquier colección de cuaternas.

### 6.3. Usar las cuaternas reales

Para $y\le n-2H$ de grado original $d\ge3$ volvemos a dar peso $\lambda_d=\min(1,L/d)$ a cada terna. Sea $D_h'(y)$ el número de aciertos de $y$ cuyas clases trasladadas están en las listas. Se tiene
$$
 \sum_{y\le n-2H,\ d\ge3}
 \lambda_d^2\,\mathbb E\binom{D_h'(y)}4=o_L(n\alpha^3).
 \tag{19}
$$
La suma de los pesos de todas las cuaternas antes del traslado es $O_L(n)$ por $\lambda_d^2\binom d4\le L^2 B(d)/12$. Cada cuaterna se realiza a lo sumo en una posición. Se expande $F_p(h)$ en los modos $e(ah/p)$, $|a|\le p/2$. El modo cero es $\theta_p\le\alpha$ y el módulo del coeficiente en $a\ne0$ es $\le1/(2|a|)$ por la suma geométrica de un intervalo, también tras rotar.

* Con cuatro ceros se paga $O_L(n\alpha^4)$.
* Con uno o dos modos no nulos, la frecuencia total dista del entero al menos $(Q')^{-2}$ por coprimalidad. El coste es $\ll_L n (Q')^4 H^{-2}\log^2(2n)$.
* Con tres modos no nulos, la suma sobre las extensiones de cada terna tiene peso a lo sumo $(d-3)\lambda_d^2\le L$, por unicidad de la posición de esa terna. Fijados los modos y dos primos, las fracciones del tercer modo en su rango son distintas módulo uno y están separadas por al menos $(Q')^{-2}$. Por la cota geométrica del núcleo su suma trasladada de $\Lambda_H$ es $O(1)$, ya que $H\gg(Q')^2$. Se paga $\ll_L (Q')^2\log^3(2n)$.
* Con cuatro modos no nulos se paga $\ll (Q')^{5/2}\log^4(2n)$ por (18) y Hölder. Aquí se usa que las cuaternas reales no se repiten y que sus pesos son $\le1$.

Todos los términos son $o_L(n^{0{,}99})$. Queda justificada (19). Contar todas las cuaternas formales como si cada una tuviera una posición común al estimar el término principal no daría esta cota.

### 6.4. Conclusión

Con $S_h$ restringida a $P'$, se descarta $S_h>0{,}066\alpha$ por (14), pues $\log(79/74)<0{,}066$ por la serie alternada de $\log(1+5/74)$ hasta el término cúbico. Se toman todos los ofrecidos, suprimiendo cada $p$ que tenga otro menor ofrecido a distancia entre coordenadas $<\sqrt{\log n}$. Para este evento con $p$ ofrecido se tiene $\mathbb E G_p\ll \alpha\sqrt{\log n}\,\pi(p)/p=o(\alpha)$ por la cuenta de §5.2. Basta (14), ahora sin retención posterior.

Para todo entero $k\ge0$ y $0\le\lambda\le1$,
$$
 B(k)\ge \lambda\binom k3-\lambda^2\binom k4.
 \tag{20}
$$
Para $k<3$ todo es cero. Para $k\ge3$ se divide por $B(k)$ y se comprueba que $\lambda k/3-\lambda^2 k(k-3)/12\le1$. Para $k=3,4$ el máximo se alcanza en uno, y para $k\ge5$ el máximo es $k/[3(k-3)]\le5/6$. En (20) se toma el grado retenido en $y+h$ y $\lambda=\lambda_d$. Si descartamos el traslado tomamos la parte vacía. La media del término cúbico es $\alpha^3\sum_y\lambda_d\binom d3+o_L(n\alpha^3)$ por (13a)–(14), con los $y$ de (19). El término sustraído se mayora antes de los borrados por (19). La traslación común preserva posiciones distintas y el tramo de salida cuesta $o_L(n)$ antes del factor $\alpha^3$ por (1). Esto demuestra (16).

La prueba usa decisivamente que las listas son intervalos y que $5(0{,}395)/2<0{,}99$. En la banda completa fallaría ya la condición $H\ge Q^{5/2}$ usada en (18), y el término formal $Q^{5/2}=n^{1{,}2375}$ excede la escala buscada. Tampoco autoriza a reemplazar el peso cuadrático por el cúbico sin el término que se resta en (20).

## 7. Otra densidad para la banda completa

Se pueden conservar los dos valores numéricos $24,49$ de B-171 en otra variante. Para $0<\sigma<1/150$ fijo se toma $\gamma=n^{-\sigma}$ en lugar de $\alpha$ en el tamaño de las listas intervalo y el límite de masa $0{,}3\gamma$. Se exige $d_0 Z(A)\le n\gamma^3$ para todas esas elecciones, sin otras restricciones. Bajo esa hipótesis se obtienen las mismas dos consecuencias para el 688 que en §1. El intervalo $1/300<\sigma<1/150$ no se deducía de (1) de B-171.

En §5.1 se cambia $H$ a $\lfloor n^{1-\eta}\rfloor$ con $0<2\eta<0{,}02-3\sigma$. Para tres modos no nulos $a,b,c$ de las listas, la suma sobre primos distintos $p,q,r$ de $\Lambda_H(a/p+b/q+c/r)$ en sus rangos respectivos es
$$
 \ll n^{o(1)} Q^4/H .
 \tag{21}
$$
Para verlo restamos el entero más cercano $l\in\{-1,0,1\}$ y escribimos
$$
 A_0=a-lp,\qquad j=A_0qr+bpr+cpq .
$$
El entero $j$ no es divisible por $p$. Fijados $p,l,j$ se tiene
$$
 (A_0q+bp)(A_0r+cp)=A_0 j+bc p^2\ne0,
$$
porque $p\nmid A_0j$. El entero derecho tiene tamaño polinómico en $n$, por lo que hay $n^{o(1)}$ posibilidades para los dos factores, incluso con signo. Estos determinan $q,r$. La suma en $j\ne0$ de $\min(1,(Q^3/(H|j|))^2)$ cuesta $O(Q^3/H)$ y queda (21).

Se usa la colección de ternas que contienen al primer primo en cada posición libre $y\le n-2H$, de tamaño $O(n)$ y sin repeticiones. La expansión como en §6.3 da error
$$
 \ll n^{o(1)}\left(Q^4/H+n Q^4/H^2\right)=o(n\gamma^3).
$$
El primer término usa (21), el segundo la separación de modos si solo uno o dos son no nulos. Las potencias son $0{,}98+\eta$ y $0{,}98+2\eta$. Los ceros aportan $(1+o(1))\gamma^3$ por terna. El tramo final cuesta $o(n)$ antes de aplicar ese factor. Si el primer primo se conserva, el número de ternas suyas con tres éxitos está acotado por $B$ del grado conservado. Si se pierde, no se cobra ninguna. Esta es la cuenta determinista de B-171.

Como $H\gg Q^2$, se conserva la cota $\mathbb E(S_h-\gamma s_P)^2\ll\gamma n^{-0{,}37}$. Para todo traslado $Z(A_h)\ll n$ por (1), donde $A_h$ es el conjunto ofrecido. Por tanto se puede excluir $S_h>0{,}3\gamma$ con coste $O(n^{1-0{,}37}/\gamma)=o(n\gamma^3)$ por Chebyshev. Resulta algún $A$ trasladado con $s_A\le0{,}3\gamma$ y
$$
 Z(A)\ge\gamma^3\big(Z(P)-o(n)\big).
$$
El tope supuesto y (1) aplicado en el perfil libre dan $\liminf w_*\ge \log^2(99/74)/2-1/d_0$, como en B-171, §7. El cálculo numérico y la deducción por capacidad son los mismos. El redondeo de (1) se usa aquí a escala $o(n)$ **en el perfil libre**. Para esta variante no se afirma un error $o(n\gamma^3)$ en el recuento libre de parejas.

## 8. Límites y primer ensayo siguiente

El centro único impide mayorar uniformemente la suma cúbica a la escala de (13). Por ejemplo, sea $a=1$ y escojamos entre los primos en $(n^{0{,}49},n^{0{,}495}]$ tantos como $\lfloor\alpha n^{0{,}49}/10\rfloor$. Hay suficientes para $n$ grande, por la masa de Mertens en ese intervalo. La masa elegida es $\le0{,}1\alpha$, la clase $1$ está ofrecida en las listas iniciales y el cubo del número de primos excede $n^{0{,}99}$ por un factor que tiende a infinito. El pago de $B$ es $o(n^{0{,}99})$. Los grupos mixtos de §2 superan ese ensayo al permitir al tercer primo elegir una clase no alineada con los dos primeros.

Para tres grupos distintos el desplazamiento de la pareja en el resto chino es $a_i+p((a_j-a_i)p^{-1}\bmod q)$. Depende de ambos primos. El factor del carácter correspondiente al tercer acierto ya no sale de las dos sumas $F_i$ de (3). Es el primer paso que falla al intentar usar allí el mismo argumento. La poda de §4 deja ternas con tres opciones compatibles en el **mismo** entero, aun cuando cada pareja de etiquetas se pueda usar solo una vez. La sola unicidad no acota el número de esas ternas a la escala requerida.

**Primer ensayo siguiente.** En (11) restringir de entrada el perfil libre a $n^{0{,}38}<p\le n^{0{,}495}$. La misma prueba funciona, pues se pueden dejar sin usar los primos inferiores, la masa límite sigue siendo positiva y menor que $0{,}295$, y (6) sigue valiendo. Aquí $pq>n^{0{,}76}$, luego en (8) toda pareja se usa una sola vez. Intentar probar o refutar uniformemente $J(C)=O(n^{0{,}243})$ en esta franja con las dos separaciones y (9). Al fijar una etiqueta $r$, las parejas que la acompañan forman ahora un emparejamiento. Sus productos $pq$ se consultan en una única clase $b_r$ por medio de los desplazamientos anteriores. El desafío es controlar simultáneamente esos emparejamientos al variar $r$. Estimar uno solo por su cardinal trivial no alcanza la potencia pedida. No se ha refutado asintóticamente el diseño inicial ni demostrado ese nuevo tope.


## 9. Procedencia y reproducción

Autor de B-176 en `r20/listas_intervalo`. Base `d618f0bfb31dc5bd25f9acdeb508db9bac785503`, estado, prioridad y catálogo `21/6/33`, sin remoto. La reserva se hizo sobre `c96e37c032da7caf1025dbfa516d18cc0b6baef8`, clave de alcance `f7c6c1db17f8e9432f50b1c64cfa6ee32942449692e875aea709ce2ca9e89453`. Cotejo posterior con `main` en `22e2f646081efa8c16f734e6d6a275c2c2cbf0a4`, `24/6/40`, sin cambios en las nueve fuentes de la tabla.

Leí la ficha y las fuentes de la pregunta, incluidas las precisiones de [alcance](../ofertas_fijas/alcance.md) y el [dictamen sobre B-171](../../reviews/listas_fijas/dictamen.md), cuyo §7 propone el ensayo de listas. Se usa la transferencia de B-171, sin suponer la extensión probabilística discutida allí. La lectura del archivo histórico, mapa, diario e intentos fue parcial. En particular consulté [B-161, §§6–7](../marcas_exactas/ley.md), la comparación de criba de B-81, §1, el uso de momentos de [B-105, §2](../intercaladas/informe.md) y el umbral por Cauchy de [centros, §4](../contraV/centros/centros.md). Los pasos de criba y momentos que necesito se prueban arriba.

| Fuente en `research/` | SHA-256 |
|---|---|
| `packets/ofertas_fijas/informe.md` | `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515` |
| `packets/ofertas_fijas/alcance.md` | `dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0` |
| `packets/ofertas_fijas/verificar.py` | `9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203` |
| `reviews/listas_fijas/dictamen.md` | `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3` |
| `packets/poisson_minimo/informe.md` | `9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c` |
| `packets/marcas_exactas/ley.md` | `93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6` |
| `packets/maximal/informe.md` | `a18033d7d5b6292f8d5c969b20d5cb985ddc330b5e5860bfc5fc2d2822c0bef6` |
| `packets/intercaladas/informe.md` | `a2a504565bb635d79c5ff7870f02b07519c32a4fb616e2db93857a2c9f0a5529` |
| `packets/contraV/centros/centros.md` | `5335f5cf661c10e467efb6efb1d363cc36b34cfdbbe7f2e8a9f49abe57f35fe1` |

Con Python 3.12.14 ejecuté desde la raíz de la copia los siguientes controles. Para la compuerta, `$recibo` es la ruta de un fichero temporal `gate0_receipt.json`.

```sh
python3 -B research/packets/listas_intervalo/verificar.py
python3 -B research/packets/listas_intervalo/verificar.py --self-test
python3 -B research/packets/ofertas_fijas/verificar.py
python3 -B research/packets/ofertas_fijas/verificar.py --self-test
python3 -B tools/verification/packet_gate.py run --script research/packets/listas_intervalo/verificar.py --out "$recibo" --timeout 10 --mem 2G --json
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/listas_intervalo --receipt "$recibo" --strict-warnings --require-receipt
git diff --check
python3 -B tools/check_public.py
```

Repetí los cuatro primeros con `-O`, con salidas idénticas. Las ejecuciones normales dan código 0 y los fallos provocados dan 10. Salidas en el orden anterior, por la salida estándar.

```text
CONTROL_OK márgenes=6 perfiles=645 mixtas=1332 ancladas=2975 caracteres=128 retornos=9 vecindades=195 retenciones=512 orientaciones=128 traslaciones=4563 cribas=126 cuartas=9204 recíprocos=6 modos=62 núcleos=12 factorizaciones=13440
VIOLATION: tercer acierto fuera del centro [2109]
CONTROL_OK máscaras=16383 ternas=95 interiores=50 traslaciones=4520 discrepancias=1008 renovaciones=1142
VIOLATION: independencia de tres éxitos 0
```

El SHA-256 de [verificar.py](verificar.py) es `7ccb85e28c41c6b2b776d9eed3d950ce704721764c038982e372b8566f0e085a`. Los de sus dos salidas son `efa495957d2025b2e80a07c566b8363b5fed7aa9bd77a3ffafb926a553c7376a` y `06d1e82606a9204b877a906d5b4b631581853a553cff7934a818ace2bfcc91bb`. La compuerta dio `PASS` en 1,121 s de ejecución registrada y `PASS` sin errores ni avisos en la comprobación con recibo. Pasaron el control de diferencias y el público local.

Para $n=2221$ se usan $19,23,29,31,37,41,43$ en la banda y se verifica la masa por potencias enteras. Hay ejemplos con clases libres, incluidos centros exteriores. El fallo provocado exige falsamente que no haya ningún acierto triple con clases cero en $19,37$ y uno en $31$. Lo refuta $2109=3\cdot19\cdot37\equiv1\bmod31$. También se controlan por separado las normas de caracteres por Parseval, las podas, traslaciones con parámetros auxiliares racionales, los pesos de cuarto orden y la factorización. La evidencia finita solo comprueba esas cuentas. La prueba escrita queda pendiente de revisión independiente. El encargo no toca módulos de Lean y no se ejecutó Lean.
