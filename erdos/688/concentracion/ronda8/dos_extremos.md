# Cuánto se gana liberando simultáneamente los dos extremos

## 1. Resultado

Sean $L=\log n$, $t=\log L$, $u=\rho^{-1}(\kappa/L)$, $y=n^{1/u}$ para $\kappa>0$ fijo y $\rho$ la función de Dickman. Fijemos $A\ge0$ y dejemos variar el entero $b\in[0,n]$ y $1\le J\le L^A$. Suponemos la clase de $b$ solo para
$$
 n^{1/1000}<p\le n/J.
$$
Para todos los demás primos $y<p\le n$ se permite una clase arbitraria por primo, incluso varios centros o elecciones adaptativas. Sea $S$ el conjunto de primos de $(y,n^{1/1000}]$ que realmente cambian respecto a $b$, $M=\sum_{p\in S}1/p$, $T=tM$. Si hay cobertura entonces
$$
 T=O_{\kappa,A}(1),\qquad \kappa e^T\le C+A T+o(1),\qquad
 C=\frac{4499094293730186489}{3630000037812500000}<1,23942.\tag{1}
$$
Aquí $C$ procede del certificado de [doble](../ronda3/doble.md), para el que extendemos el dominio del argumento, no el cálculo de las integrales. En particular
$$
 \kappa\le
 \begin{cases}
 C & A\le C,\\
 A\exp(C/A-1)& A>C.
 \end{cases}
$$
Se maximiza $(C+A T)e^{-T}$ para $T\ge0$. Por monotonía, ni siquiera se puede tomar una sucesión $\kappa_n\to\infty$ con las mismas restricciones. Una cobertura en ese caso permitiría añadir los primos faltantes hasta cualquier umbral de $\kappa$ fijo suficientemente grande conservando el tramo central obligatorio. El resultado también admite dejar sin cubrir $o(n/L)$ enteros.

Una variante útil es que para $J$ acotado solo $o(n/L)$ obligaciones antiguas pueden ser resueltas por los primos de $S$. En particular las obstrucciones por pesos de [coste](../ronda3/coste.md) para el centro medio y $J=6$ se mantienen sin mover sus constantes.

## 2. Distribución elemental de lisos en los módulos utilizados

Necesitamos la siguiente estimación de distribución media. Es importante que solo entran módulos compuestos de primos **mayores** que $y$. Para $n^{0,99}\le X\le n$,
$$
 \sum_{\substack{1<d\le n^{0,02}\\d\text{ libre de cuadrados}\\p\mid d\Rightarrow p>y}}
 \max_{(a,d)=1}\left|
 \Psi(X,y;d,a)-\frac{\Psi(X,y)}{\varphi(d)}\right|
 \ll_B X L^{-B}\quad(B>0\text{ fijo}).\tag{2}
$$
Aquí $\Psi$ cuenta enteros positivos lisos hasta $y$, con la condición de congruencia en la primera función. Demostramos (2) para evitar requerir un teorema específico de Bombieri–Vinogradov de lisos.

Por ortogonalidad, todo carácter no principal inducido desde su conductor $r$ contribuye exactamente como el primitivo en números lisos pues todos son coprimos con $d$. Al sumar sobre múltiplos de $r$, el factor es $\ll L/\varphi(r)$, por la multiplicatividad en los módulos libres de cuadrados y $\sum_{e\le n}1/\varphi(e)\ll L$ (expandir $e/\varphi(e)=\sum_{h\mid e}\mu^2(h)/\varphi(h)$). El conductor satisface $y<r\le n^{0,02}$, y $\varphi(r)\gg r$ ya que los factores superan $y$. En cada franja $Q<r\le2Q$ hay a lo sumo $O(Q^2)$ caracteres primitivos distintos.

Para una sucesión $c_m$ soportada en un intervalo de longitud $H\ge n^{0,3}$, la suma sobre estos caracteres satisface
$$
 \sum_\chi |\sum_m c_m\chi(m)|^2\ll H\sum_m |c_m|^2.
$$
En efecto la matriz de Gram de las filas de caracteres tiene diagonal $\le H$ y entradas restantes $O(Q^2)$ por suma de períodos, pues dos caracteres primitivos distintos inducen caracteres diferentes en el mínimo común múltiplo. Las sumas absolutas por fila son $O(H+Q^4)=O(H)$.

Descartemos primero los lisos $m\le X^{0,9}$ a coste total $O(n^{0,02} X^{0,9})$ en (2). En los demás ordenamos los factores primos de menor a mayor con repetición. Escribimos $m=h j k$ donde $j$ es el primer factor que hace que el producto parcial alcance $X^{0,4}$. Para $j$ fijo, las condiciones separadas son
$$
 X^{0,4}/j\le h<X^{0,4},\quad p\mid h\Rightarrow p\le j,\qquad
 p\mid k\Rightarrow j\le p\le y.
$$
La condición restante es $X^{0,9}/j<h k\le X/j$. Estas condiciones dan una sola factorización aun si el primo de cruce se repite. Partimos $h,k$ en franjas diádicas de longitudes $H,K$ respectivamente. En toda pareja relevante $H,K>n^{0,3}$ y $HK\le X/j$ salvo factores constantes.

Para un corte $hk\le U$ se puede descomponer la región en rectángulos completos en $O(L)$ niveles, con proyecciones disjuntas en cada eje para los rectángulos de un mismo nivel. En efecto las alturas de las columnas son decrecientes. Se extrae el rectángulo común de altura mínima y se bisecan las columnas. En cada hijo se extrae de nuevo la parte común por encima del mínimo del padre. Las bandas verticales extraídas en nodos disjuntos quedan entre el mínimo y el máximo respectivos, con los extremos asignados una sola vez. Esto prueba la propiedad hasta llegar a hojas. Tomamos la diferencia de dos cortes. Para un rectángulo de lados $H',K'$ se usa Cauchy en los caracteres y la cota de Gram sobre las franjas completas, con coeficientes indicadores de las condiciones separadas y del rectángulo. Da $O(\sqrt{HK H'K'})$. Al sumar por nivel se obtiene $O(HK)$, de nuevo por Cauchy. Sumando sobre niveles, franjas y $j\le y$ se obtiene $O(X L^4)$ para la suma de módulos de sumas de caracteres en esa franja de conductores, usando $\sum_{j\le y}1/j\ll L$. El coste con los coeficientes es $O(X L^5/Q)$. Como $Q\ge y/2$ supera toda potencia fija de $L$, esto prueba (2).

## 3. Criba de las clases pequeñas

Si $S'\subseteq S$ y para cada $p\in S'$ prohibimos una clase no nula $a_p\pmod p$, el número de lisos $m\le X$ que evitan todas ellas es
$$
 \gg \Psi(X,y)e^{-M}-O_B(X L^{-B}).\tag{3}
$$
Para demostrarlo separamos las etiquetas en franjas
$(n^{\delta/2^{j+1}},n^{\delta/2^j}]$, $\delta=1/1000$, $j\ge0$. La suma de $1/(p-1)$ en cada una es a lo sumo uno para $n$ grande, por Mertens y la condición $p>y$. Sea $U_j$ la inclusión-exclusión truncada después del orden par $6+2j$ y $E_j$ el término positivo del orden $7+2j$. Si $I_j$ es el indicador de evitar todas las clases de esa franja, Bonferroni da $0\le I_j\le U_j$ y $U_j-I_j\le E_j$. De ahí
$$
 \prod I_j\ge \prod U_j-\sum_j E_j\prod_{i\ne j}U_i .
$$
En el desarrollo cada módulo tiene coeficiente de módulo a lo sumo uno por unicidad de la descomposición en franjas y el orden excepcional impar. Todos los módulos son a lo sumo $n^{\delta\sum_{j\ge0}(7+2j)/2^j}=n^{0,018}$, y las clases son reducidas. Por (2) la media se puede calcular en variables de Bernoulli independientes de probabilidades $1/(p-1)$ salvo el error de (3) en el recuento. En ese modelo $\mathbb E U_j\ge\prod(1-1/(p-1))\ge e^{-2}$ por franja y $\mathbb E E_j\le1/(7+2j)!$. Al factorizar las medias, la pérdida relativa es a lo sumo $e^2\sum_{j\ge0}1/(7+2j)!<1/2$. El producto completo de probabilidades de evitar es $\ge (1-o(1))e^{-M}$. Resulta (3). Si $M=o(1)$ se puede usar directamente la unión de las clases prohibidas con (2), a coste de $O(M)\Psi(X,y)+O_B(XL^{-B})$.

## 4. Obligaciones nuevas

Usamos la estimación clásica de Hildebrand para $X$ en el rango de (2),
$$ \Psi(X,y)=X\rho(\log X/\log y)(1+o(1)), $$
uniforme aquí porque $\log y=L^{1-o(1)}$ (véase Harper, arXiv:1408.1662, §2.1). La misma aproximación vale con $X$ multiplicado por cualquier constante positiva fija cuando se mantiene $X$ en ese rango. La densidad cambia en factor $1+o(1)$ al hacerlo, pues $-\rho'(v)/\rho(v)\le4v$ para $v\ge2$ por aplicar dos veces $v\rho(v)=\int_{v-1}^v\rho(w)dw\ge\rho(v-1/2)/2$. También
$$
 -\rho'(v)/\rho(v)\ge\log v\quad(v>1),\qquad
 \rho(u-r)/\rho(u)\ge(1-o(1))t^r\quad(r\ge0\text{ entero fijo}). \tag{4}
$$
En efecto la derivada logarítmica negativa es al menos uno por la ecuación integral. Si es al menos $a$ en $[v-1,v]$, la ecuación da en el extremo una cota $a/(1-e^{-a})$. Iterando desde $a_1=1$ para $v\ge1$ obtenemos $a_{j+1}=a_j/(1-e^{-a_j})$ para $v\ge j+1$. Más directamente para la cota puntual, la sucesión anterior garantiza $a_j\ge\log(j+1)$ por inducción, puesto que $\log(j+1)/j\ge\log(1+1/(j+1))$. Así $a_{\lfloor v\rfloor}\ge\log v$. La segunda cota sigue de $\rho(v-1)/\rho(v)\ge v\log v$ y $u\log u\sim t$. Esta última equivalencia usa la asintótica clásica de Dickman $-\log\rho(u)\sim u\log u$ (de Bruijn, *On the number of positive integers ≤ x and free of prime factors > y*, 1951), pues $-\log\rho(u)=t-\log\kappa$.

Consideremos distancias $d m$ con $d$ producto de $r$ primos distintos de $S$ y $m$ liso. Cada una tiene una sola descomposición de este tipo y queda fuera de todas las clases conservadas del centro. Para librarse de un primo movido que divide $d$ no hay que imponer nada. Para cada uno de los demás se prohíbe una clase no nula de $m$ por cada sentido, tratando los dos sentidos separadamente. No se cuenta el centro mismo.

Para $r=0,1,2,3$ se puede aplicar (3) con $X=n/(3d)$, pues siempre hay un sentido con al menos $n/3$ posiciones. En unidades de $n/L$ la cantidad de estas obligaciones sobrevivientes para cada $r$ es por tanto
$$
 \gg_\kappa e^{-M} t^r\left(M^r/r!-O_r((1+M)^r/y)\right)-o(1), \tag{5}
$$
por (4) y la cota de los términos repetidos en la potencia de la suma de recíprocos. Los errores de (3) se suman con peso $1/d$, resultando despreciables pues $M\le\log u+O(1)$ por Mertens.

## 5. Qué parte de las obligaciones finales pueden absorber los pequeños

Llamamos finales a $n/J<q\le n$. Una obligación final original tiene distancia $k q$ donde $1\le k\le J$. Estas obligaciones son disjuntas entre sí y de las de §4, porque $J<y$ y ningún primo final está en $S$. No las cubren las clases centrales. Para contar las cubiertas por $S$ admitimos pesos fijos $w_0,w_1\ge0$ continuos en $[0,1]$ y de variación acotada, como en doble §1. El peso de la posición $m$ es $w_{(m-b)\bmod2}(m/n)$ y escribimos $\mu=\int_0^1(w_0+w_1)/2$. Para obtener primero el control grosero usamos los dos pesos constantes uno.

Para cada $p\in S$, cada $k$ y un sentido, los $q$ que aciertan en la clase movida de $p$ forman, antes de imponer primalidad, una progresión reducida módulo $p$, puesto que $k<p$ y la clase se ha movido. Usamos el teorema clásico de Bombieri–Vinogradov en su forma para primos (E. Bombieri, *On the large sieve*, Mathematika 12, 1965, pp. 201–225, con la corrección de 1966). Para todo $B>0$ existe $C_B$ tal que
$$
 \sum_{p\le X^{1/2}/(\log X)^{C_B}}
 \max_{(a,p)=1}\max_{2\le Z\le X}
 \left|\pi(Z;p,a)-\operatorname{Li}(Z)/\varphi(p)\right|
 \ll_B X/(\log X)^B .
$$
Aquí basta la suma restringida a módulos primos, y $\operatorname{Li}$ se toma desde 2. Esta versión se obtiene por sumación parcial del teorema para $\psi$ con máximo en prefijos, descontando potencias propias y aumentando $C_B$ si hace falta. Se aplica con $X=n$ y $B>A+3$, de modo que el coste al sumar sobre $k\le L^A$ sigue siendo $o(n/L)$. Las máscaras de pesos tienen variación y supremo acotados uniformemente tras la composición afín $q\mapsto(b\pm kq)/n$ y el corte a $[1/n,1]$. Por sumación parcial se conserva el error. La elección adaptativa del residuo y del conjunto $S$ está permitida por los máximos.

En los términos principales $1/\log q=(1+o(1))/L$ uniformemente para $q>n/J$. Por el cambio de variable $z=(b\pm kq)/n$ la suma de las dos integrales, sin el factor $1/L$, queda mayorada por $(n/k)\int_0^1 w_{k\bmod 2}$ pues sus soportes son disjuntos y los pesos no negativos. Usando la cota de unión, la masa en unidades de $n/L$ de obligaciones finales originales cubiertas por $S$ es a lo sumo
$$
 (1+o(1))(M+O(M/y))\left(\mu\log J+O_w(1)\right)+o(1).\tag{6}
$$
La separación por paridad usa que $q$ es impar y cada prefijo armónico par o impar tiene suma $\tfrac12\log J+O(1)$.

Con pesos uno, el exceso de capacidad de los finales sobre las obligaciones finales originales es $O(n/L)$ sin análisis asintótico adicional. Para cada $q$ la longitud de dos clases en $[1,n]$ difiere a lo sumo en uno, y descontar el centro cuesta a lo sumo otra unidad. Por tanto las obligaciones sobrevivientes de §4 tienen masa $O_A(1+tM)$, por (6). Si $M\ge1$, (5) para $r=3$ y $e^{-M}\gg1/u$ contradicen esta cota, pues $t^2/u\to\infty$. Si $M<1$, (5) para $r=2$ da $T^2\ll_{\kappa,A}1+T$, luego $T=O_{\kappa,A}(1)$ y $M=o(1)$. Aplicando el mismo argumento de $r=1$ solo a $p>y^2$, se gana $t^2$ en vez de $t$ por (4), de modo que
$$
 \sum_{p\in S,\ p>y^2}1/p\ll_{\kappa,A}1/t^2. \tag{7}
$$

## 6. Límite ponderado

Fijemos un entero $r\ge0$ arbitrario. Consideramos de nuevo las obligaciones de §4, restringiendo ahora los factores de $d$ a $S\cap(y,y^2]$. Así $d\le y^{2r}=n^{o(1)}$. Ponemos $\theta_d=\rho(\log(n/d)/\log y)$. Antes de cribar los desplazados, la masa con pesos $w_0,w_1$ de las posiciones de distancia $d m$ con $m$ liso es
$$
 (\mu+o(1))\,L\theta_d/d\tag{8}
$$
en las unidades anteriores, uniformemente en $d$ y el centro. En efecto para $0<z\le1$ fijo se tiene $\Psi(zn/d,y)=(z+o(1))(n/d)\theta_d$ por Hildebrand y el control de variación de §4. Los pares se cuentan con $z/2$ porque $2\le y$, y $d$ es impar. La convergencia de las funciones de distribución normalizadas es uniforme en $z$ por una malla fija y monotonía, incluido el origen. En ambas direcciones se integra con los pesos trasladados de variación uniformemente acotada. Los intervalos de integración juntos cubren $[1/n,1]$, lo que da (8).

Al excluir los aciertos de $S$ se pierde $o(1)L\theta_d/d+O_B(L^{1-B}/d)$ por la última parte de §3 y la cota de los pesos. Si $\mu>0$, (4) da por tanto, para los supervivientes de ese orden, la cota inferior
$$
 (\mu-o(1))\kappa t^r
 \sum_{\substack{d\text{ producto de }r\text{ distintos}\\p\mid d\Rightarrow p\in S,\ p\le y^2}}\frac1d-o(1)
 =\mu\kappa\frac{T^r}{r!}-o(1),
$$
usando (7), $T=O(1)$ y el coste despreciable de las repeticiones. Para $r=0$ el producto vacío significa $d=1$. Sumando para $r\le r_0$ fijo y después tomando $r_0$ arbitrariamente grande, la masa que los finales deben absorber **además** de las obligaciones finales sobrevivientes es al menos $\mu\kappa e^T-o(1)$. El paso usa convergencia uniforme de la serie en intervalos acotados. El coste de posiciones eventualmente no cubiertas es $o(1)$ si su número es $o(n/L)$.

Para los pesos precisos certificados en doble §§1–3, el máximo de la capacidad de los finales menos el peso de sus obligaciones originales es a lo sumo $\mu C+o(1)$, en las mismas unidades. Es exactamente la estimación de la integral de $M(t)-D_a(t)$ de esa nota. Solo utiliza la geometría de cada clase final y el teorema de los números primos, de modo que no exige que los demás primos estén centrados. Por (6) la pérdida de peso de obligaciones originales de los finales es a lo sumo $\mu A T+o(1)$. Así se obtiene (1), dividiendo por $\mu>0$.

Para $J$ acotado, (6) con pesos uno es $o(1)$, y por §3 también es $o(1)$ la masa de los lisos originales alcanzados por $S$. Se puede omitir toda la ganancia con $r\ge1$ y aplicar cualquier obstrucción de pesos uniformemente acotados de la construcción centrada a estas dos familias de obligaciones salvo el citado error. Esto justifica la variante del §1.

La prueba no permite liberar primos de la zona intermedia ni tomar $A\to\infty$ con las mismas conclusiones. En particular no excluye una mejora del orden por construcciones de escalas intermedias que no mantengan el centro común.
