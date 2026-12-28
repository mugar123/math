# B-375 · Revisión independiente de los detectores y de la corrección por sitio

Codex, lectura independiente *lectura_desviacion375*, lote 300, 28 de diciembre de 2026 UTC. Base c4d57b5745760325757ca9f0af091ba96284d74b, copia 9743f477d5ac583f7d3561794b9bb4cc8656cf94 en r20/lectura_desviacion375, versiones 174/16/365. Clave de alcance ff00ec319adfc98e0f0912321532cd33024e9bcd43e8a9c4f6830ae965dd668f.

**Dictamen favorable** para los enunciados A y B y las fórmulas (1)–(15) del [informe de autor](../../packets/desviacion_negativa/informe.md) de Codex, lote 294. Las cotas son asintóticas, con los cuantificadores y las tablas indicados allí. Verifiqué la prueba escrita y los controles en las dos huellas siguientes.

~~~text
4049a381fc8607c2b28180292fcdadf114b847806ea65d5d91888a98e2c79855  research/packets/desviacion_negativa/informe.md
28cb43c5c831a59994d286246a451e43eb8cd9b9332377996b57a299984546c4  research/packets/desviacion_negativa/verificar.py
~~~

El grado $R_q^{1/3+o(1)}$ es un coste de aproximación unilateral sobre los valores de visitas con multiplicidad. La obstrucción permite una masa recíproca pequeña de cambios en las clases y conserva el coste de cobertura salvo $o(1)$. El recorte de (5) distingue un sitio de sus etiquetas, y el exponente $1/4$ que da el autor tras la corrección global es suficiente fuera de una excepción de masa controlada. Las fórmulas (14) y (15) dejan abierta incluso la posibilidad de una clase vacía en cada primo alto. Sigue abierta la mejora estricta en $1/e$.

El **anexo A** es una propuesta adicional de este lector sobre los factores logarítmicos y el coste tras la corrección. Requiere revisión separada. No lo uso para validar la entrega de autor.

## 1. Qué se cuenta y qué ensayos distinguir

Tomo las dos bandas de primos $P=(n^u,n^v]$ y $Q=(n^a,n^b]$ con
\[
             (u,v,a,b)=(368,369,633,634)/1000.
\]
Hay una clase arbitraria por primo en $I=[1,n]\cap\mathbb Z$. Denoto $D=\sum_{p\in P}1_{X_p}$, $U=1_{D>0}$, $N=|P|$, $\lambda=\log n$, $s=\sum_P1/p$, $\sigma=\log(v/u)$. Para $K_q=n/q$ real y $R_q=N/K_q$, el operador $T_q$ suma sobre una clase de $q$ y divide por $K_q$. Escribo $V_q=T_qD$, $L_q=T_qU$. Al usar $1\le z\le q$ los índices parten de cero, incluso para el residuo $z=q$. Una fila contiene $K_q+O(1)$ sitios. Un primo bajo que no divide a $q$ la visita en un solo sitio como máximo porque $p>K_q$.

El coste de visitas **a la unión** es el de (1). Con las clases altas fijadas, en un sitio de grado bajo positivo el exceso total $D+D_Q-1$ es al menos $D_Q$. Donde $D=0$ no se cobra. El peso por clase $1/q$ al multiplicar por $T_q$ aporta exactamente $1/n$ por sitio. Se conserva así la elección de una sola clase por primo.

Comprobé (2) con las cotas elementales de Chebyshev. La divisibilidad del binomial central da $\sum_{p\le x}\log p=O(x)$ por partición diádica. En sentido inverso la contribución logarítmica de un primo a $\binom{2m}m$ es $\le\log(2m)$ por Legendre y el binomial es al menos $4^m/(2m+1)$. Luego $\pi(x)\asymp x/\log x$. En $\log(\lfloor x\rfloor!)$ las potencias de orden $\ge2$ dejan $O(x\sum_{j\ge2}\log j/(j(j-1)))$, y quitar las partes enteras cuesta $O(x)$. La estimación por integral da $\sum_{p\le x}(\log p)/p=\log x+O(1)$ y la suma por partes contra $1/\log x$ da (2).

Fijo $0<\delta<\Delta<\sigma$. Se pide un polinomio real no negativo en la recta, al menos uno en $[0,\delta]$, a lo sumo dos en los valores ensayados y $\le n^{-3}$ en aquellos de ellos que sean $\ge\Delta$. Procuré refutar la uniformidad en la elección de las clases, la independencia usada en (9), la retención de multiplicidades en (5) y la cuenta de denominadores repetidos en (15). Revisé también el paso inverso en el alcance del resultado. Acotar el grado no acota el coste de la suma de pruebas y no significa que todas las tablas requieran ese grado.

## 2. Reconstrucción de A

### 2.1. Umbral del detector

Dos filas distintas de $q\in Q$ con representantes $z,z'$ reciben ambas una marca de $p$ solo si $p$ divide una diferencia no nula $z-z'+jq$ de módulo $<n$. Hay a lo sumo $2K_q+1$ diferencias y dos primos bajos por diferencia, pues $3u>1$. En $h$ filas, si $r_p$ cuenta las visitadas por $p$, la suma $I_0=\sum r_p$ cumple
\[
 I_0^2\le N\sum r_p^2\le N(I_0+6K_q h^2).
\]
La raíz positiva da (6), incluyendo $h=1$. Por tanto si $A>2\sqrt{6R_q}$, la cantidad de valores estrictamente mayores que $A$ es $\le2R_q/A$. El umbral del autor $A=R_q^{2/3}$ cumple esto eventualmente de modo uniforme por $R_q\gg n^{v+a-1}/\lambda$.

Para (7), al escribir $z_0=(A+\Delta)/(A-\Delta)$ y $m=\lceil\sqrt{A/\Delta}\rceil$, el polinomio de Chebyshev $C_m$ obedece
\[
 C_m(z_0)\le\exp\!\left(2m\sqrt{\Delta/(A-\Delta)}\right)=O(1)
\]
si $A\ge2\Delta$. En $x=\delta$ su argumento es $1+2(\Delta-\delta)/(A-\Delta)$. La cota inferior $C_m(1+y)\ge1+m^2 y$ se deduce de la serie de $\cosh$.

Esto deja un espacio fijo positivo entre $a_0$ y $b_0$ de §3.2 del autor. Al sumar $r$ Bernoulli independientes de parámetro $y\in[0,1]$ y cortar en $r(a_0+b_0)/2$, para $y\le a_0$ o $y\ge b_0$ el error es $\le\exp(-r(b_0-a_0)^2/16)$. Basta aplicar Markov a la exponencial de la suma centrada con parámetro $\pm(b_0-a_0)/4$, usando $\mathbb E e^{\theta X}\le e^{\theta^2}$ para $|X|\le1$ centrada y $|\theta|\le1$. Se alcanza $n^{-4}$ con $r\asymp_{\delta,\Delta}\lambda$.

La composición al cuadrado es monótona en el parámetro binomial dentro de $[0,1]$. En $0\le x\le\delta$ el cociente por el valor en $\delta$ y los factores de raíces son al menos uno. En $[0,A]$ el coste de las $h$ raíces exteriores es $\le\exp(2\delta h/(A-\delta))=1+o(1)$ si $h/A=o(1)$. Fuera de ese tramo solo se necesitan las raíces y la no negatividad global, preservada por los cuadrados. Así el grado $O_{\delta,\Delta}(\sqrt A\,\lambda+h)$ sí satisface (3). Si se usa (5) y la corrección del §4 siguiente, tomar $A=1001\sqrt{R_q}$ y $h=0$ da $O(R_q^{1/4}\lambda)$ para $V_q^\circ$ en los primos indicados. Para $L_q$ vale $A=2$ en todos los primos.

### 2.2. Perturbar muchos niveles a la vez

A escala $Y<q\le2Y$, $K_Y=n/Y$ y $M$ potencia de dos $\le N/(K_Y\lambda^{12})$, usé las cifras del autor
\[
 B_0=M\lceil\lambda^2\rceil,\quad
 d=\lfloor (N/(M K_Y))^{1/3}\lambda^{-3}\rfloor,\quad
 m_j=\lceil K_Y\lambda^4 j^2\rceil,\quad 1\le j\le d+1.
\]

Se tiene $d\ge\lfloor\lambda\rfloor$. La reserva de primos por pareja $(Y,M)$ cuesta $O(B_0 K_Y\lambda^4 d^3)=O(N/\lambda^3)$. Se suman $O(\lambda^2)$ paquetes. Como $\pi(c_0 n^v)\le N/2$ para $c_0$ fijo suficientemente pequeño, se dispone de las etiquetas con masa $O(\lambda^{-2})$. Modificar una clase cambia la suma de excesos a lo sumo en la suma de los tamaños de las clases vieja y nueva, por el carácter de Lipschitz uno de $(D-1)_+$. Los errores de extremos cuestan $O(N/n)$ después de normalizar.

Puse a prueba la posibilidad de que al imponer todos los niveles para todos los $q$ se condicionase accidentalmente en la ausencia de otras coincidencias. Las tres estimaciones siguientes se hacen separadamente y se intersectan al final.

* Los $B_0(d+1)\ll N/K_Y\ll n^{0.003}$ centros del paquete se sortean independientemente en $[1,\lfloor Y\rfloor]$. La unión de las coincidencias en todos los paquetes cuesta $O(\lambda^2 n^{0.006-a})$. En cada paquete sin coincidencias se sigue teniendo separación módulo todo $q$ de su escala. Entre paquetes distintos no hace falta separación.
* Condicionado el centro de un grupo, la contribución normalizada $Z_k$ de cada otro grupo del mismo paquete se pone a cero en caso de empate de centros. Para centros distintos cada visita requiere que uno de a lo sumo $K_q+1$ enteros no nulos de módulo $<n$ tenga ese divisor bajo. Esto da $Z_k\le4$. La probabilidad por sitio y etiqueta es $\le1/p+1/\lfloor Y\rfloor\le2/p$ y la suma de las esperanzas es $O(1)$. Por la cuerda de $e^{x/4}$ en $[0,4]$ e independencia, $\mathbb E\exp(\sum Z_k/4)=O(1)$. La probabilidad de superar $20\lambda$ es $O(n^{-5})$ por fila de prueba, sumable en todo lo exigido.
* Para el exterior se condiciona en todos los centros **fuera** del paquete. En cada centro del paquete el coste esperado exterior es una media sobre los primeros $\lfloor Y\rfloor$ residuos y vale a lo sumo $q/\lfloor Y\rfloor$ veces la media total $O(1)$. Un bloque falla en algún nivel al umbral $\lambda^2 j/3$ con probabilidad $\ll\lambda^{-2}\sum_{j\le d+1}1/j=O(1/\lambda)$. Al estar fijo el exterior, los bloques son independientes para este requisito. Que fallen al menos $B_0/4$ de ellos cuesta $\le 2^{B_0}(C/\lambda)^{B_0/4}=o(n^{-2})$ por prueba, incluso al retirar el condicionamiento.

La escala $K_Y\lambda^4/K_q$ es al menos $\lambda^4$. El error al dividir por ella las visitas de más, incluyendo la parte entera, es no negativo y $\le (1/K_q+20\lambda+\lambda^2j/3)/\lambda^4\le j/\lambda^2$. Esto da (9). Para $m=d+1$ los pesos de interpolación en cero sobre $j^2$ se obtienen directamente al multiplicar $(k-j)(k+j)$ en el denominador,
\[
 w_j=(-1)^{j-1}\frac{2(m!)^2}{(m-j)!(m+j)!}.
\]
En los numeradores el cambio logarítmico total es $\ll\sum_k1/(k\lambda^2)$. Para las diferencias de nodos se usa $\big|\varepsilon_k-\varepsilon_j\big|/|k^2-j^2|\le1/(\lambda^2|k-j|)$, con suma igualmente $O(1/\lambda)$ incluso en los extremos. La escala común desaparece. Se tiene $|w_j|\le3$ uniformemente, sin depender del polinomio ni de la asignación exterior.

Por $R_q\le2N/K_Y$ el grado de (4) es a lo sumo $d$ y todos los $M$ pedidos fueron cubiertos. Cada residuo borrado arruina a lo sumo un bloque de ese paquete. Sobreviven al menos $B_0/2$ bloques íntegros, cada uno con suma de módulos al menos $1/3$. Los sitios de bloques distintos son también residuos distintos. Se obtiene (4) con su orden de cuantificadores. Si se permite una masa negativa $e_q$, la diferencia entre sumar módulos y sumar valores es $2e_q$.

Para que esta obstrucción coexista con $L_q\ge\sigma/2$ en toda fila basta elegir aleatoriamente las clases que no se modificarán. Por independencia, en cada sitio la probabilidad de ocupación es $1-e^{-\sigma}+o(1)>3\sigma/4$. Cambiar una clase en la fila altera a lo sumo dos sitios. Al exponer las elecciones, un incremento de la esperanza condicionada tiene módulo $\le2$ y esperanza condicionada cero. Las mismas exponenciales aplicadas a la mitad del incremento permiten una desviación $\epsilon K_q$ con fallo $\le2\exp(-c_\epsilon K_q^2/N)$. Como $K_q^2/N\gg n^{0.363}$, hay una elección del resto que pasa todo. Al añadir los grupos especiales no se reduce la ocupación. Una obstrucción a la detección en $V_q$ no da una desviación negativa en $L_q$.

## 3. Reconstrucción de (5)

### 3.1. Retirar un divisor común y obtener la relación

Aquí se admiten **todos los módulos enteros** de la banda alta. En cada intervalo $(Y,2Y]$ escribo $k=\lceil n/Y\rceil$, $B=\sqrt{Nk}$ y tomo $t\ge1000$. Entonces $k/4\le K_q\le k$. Si $p\mid q$, una fila puede recibir muchas visitas de $p$. A lo sumo hay un $p$ así por $2u>b$, de modo que se pueden omitir todas las suyas a coste $\le2k$. Las demás etiquetas visitan a lo sumo una vez.

Sea $m_{qz}$ el número de marcas restantes. Retirar un divisor común no aumenta el máximo por sitio. Por tanto el número después de omitir además **cualquier sitio** supera $tB/2-2k\ge tB/3$ para toda fila de (5). Esto da a la vez (11), $t\le3B/k$ si hay filas, y el tope $O(B/(tk))$ para su número por módulo fijo, aplicando (6) con las etiquetas coprimas. Aquí sigue siendo válido el argumento de las diferencias de §2.1 para $q$ compuesto.

Con $\ell=\lceil128B/t\rceil$ se cumple $40k\le\ell\le129B/t$. A cada fila se le asocian las copias $(q,z+jq)$ con $0\le j\le2k-2$. Son pares de enteros distintos y de coordenadas $\le n^2$. Una marca de índice $i$ sitúa cada copia en una recta (12) módulo $p$, con $\tau=i-j$ entre $-2k$ y $k$, extremos excluidos. Si la matriz de evaluación en monomios de grado $\le\ell$ tuviera rango pleno $M=(\ell+1)(\ell+2)/2$, su menor correspondiente tendría
\[
  \frac1M\log_n|\mathcal D|\le 2\ell+1
\]
por la fórmula del determinante y $M\le n$. Módulo $p$, sustituir la ecuación de cada recta deja rango $\le\ell+1$ para las filas sobre ella. Si el primo marca $v_p$ puntos elegidos, el defecto de rango es al menos $v_p-3k(\ell+1)$. Al restar combinaciones enteras de las filas de base queda cada fila dependiente divisible por $p$. La potencia correspondiente de $p$ divide a $\mathcal D$ incluso si se usan bases distintas para distintos primos.

Se tendría así
\[
  \frac1M\log_n|\mathcal D|
   >u\left(tB/3-6Nk/(\ell+2)\right)
   \ge u(1/3-6/128)tB>3\ell ,
\]
por $t\ge1000$. Esto da la relación racional no nula $G$.

### 3.2. Dividir dos costes por $k$

Pongo $T^jG(X,Y')=G(X,Y'+jX)$ y $G_*=\gcd(T^jG:0\le j<k)$ en $\mathbb Q[X,Y']$. Todas las copias con $0\le h<k$ anulan cada trasladado porque $h+j\le2k-2$. Si alguna no anula el máximo común divisor, anula todos los cocientes $Q_j=T^jG/G_*$. Se puede elegir $c$ entero con $\sum c^j Q_j$ coprimo con $Q_0$, evitando para cada uno de los factores de $Q_0$ el conjunto finito de raíces de un polinomio no nulo sobre el cuerpo de fracciones del cociente por ese factor. En el caso constante no nulo no hay puntos que contar.

La cuenta por el determinante de Sylvester se verifica por un cambio lineal racional que separe las abscisas de los puntos supuestos y mantenga los grados $r,s$ como grados en $Y'$, con coeficientes líderes constantes. Basta considerar un conjunto finito de $rs+1$ puntos y evitar finitos parámetros. La independencia sobre $\mathbb Q(X)$ de los $s$ múltiplos sucesivos de la primera ecuación y los $r$ de la segunda se deduce por coprimalidad y el lema de Gauss. El determinante no nulo tiene grado en $X$ a lo sumo
\[
  2rs+\binom s2+\binom r2-\binom{r+s}2=rs
\]
al sumar los grados máximos disponibles en cada término del determinante. Cada punto anularía el determinante en su abscisa por evaluación en su ordenada.

Esto deja $\le\ell^2/k$ filas sin copia que anule $G_*$ entre las $k$ primeras. Las verticales de $G_*$ aportan $\le\ell$ abscisas posibles, con $O(B/(tk))$ filas por cada una. Luego (13) cobra solo $O(N/t^2)$ filas.

Para las filas restantes descompongo los factores irreducibles no verticales de $G$ en órbitas por $T$, salvo escala. Las órbitas son libres por comparación de los dos coeficientes superiores en $Y'$, pues una traslación no nula alteraría el segundo. Para cada representante $f$ y $A_f=\{i:T^i f\mid G\}$, elijo la clase menos ocupada de $A_f$ módulo $k$. El producto de los factores así elegidos, con multiplicidad uno, da $F_0$ de grado $d\le\ell/k$. El punto crucial es que la cadena $i-k+1,\ldots,i$ está en $A_f$ **si $T^i f$ divide a $G_*$**. No basta la divisibilidad de $G$. La cadena contiene un índice $i-j$ de la clase elegida. Si $T^i f$ se anula en la copia $h$, $T^{i-j} f$ se anula en la $h+j$. Así hay una copia por fila anulada por $F_0$, o ya se cerró la cuenta con (13).

Los múltiplos de $F_0$ por los monomios de grado $\le d$ son independientes. En la matriz de grado $\le2d$ con $M'=(2d+1)(2d+2)/2$ columnas, el rango $r$ verifica
\[
  \frac r{M'-r}
     \le\frac{(2d+1)(2d+2)}{(d+1)(d+2)}-1=\frac{3d}{d+2}.
\]

Las listas enteras entre $0$ y $L=n^{20d}$ en esas columnas dan a lo sumo $((L+1)n^{6d})^r$ valores sobre $r$ filas independientes, pues cada monomio vale a lo sumo $n^{4d}$ y $M'\le n$. Como $6r<20(M'-r)$, dos listas dan los mismos valores. Su diferencia proporciona el $F$ entero del autor de grado $1\le D_0\le 2d$ y altura $\le L$. El $F$ nuevo solo debe anular las copias elegidas.

### 3.3. Direcciones enteras y omisiones modulares

Reconstruí la separación que permite omitir un único sitio. Para cada entero $-2k<\tau<k$ expando
\[
  F(X,T-\tau X)=\sum_i c_i(T)X^i,\qquad
  h_i=c_i/g_\tau,\qquad g_\tau=\gcd_i c_i
\]
con $g_\tau$ entero primitivo, calculado sobre los racionales. Los $h_i$ son enteros por Gauss y
\[
 F(X,Y')=g_\tau(Y'+\tau X)R_\tau(X,Y'),\qquad
 R_\tau(X,Y')=\sum_i h_i(Y'+\tau X)X^i.
\]
En una copia con $F(q,y)=0$, si $R_\tau(q,y)\ne0$ se anula el primer factor. Para $\tau'\ne\tau$ las formas lineales de los primeros factores son coordenadas independientes. Por ello ambos factores son coprimos, de modo que $g_\tau(Y'+\tau X)$ divide a $R_{\tau'}$, **con todas sus multiplicidades**, obligando a $R_{\tau'}(q,y)=0$. El caso excepcional es una dirección que representa un solo índice de sitio de la fila. Podemos cargar todas sus marcas por (11).

Para un primo $p$, acumulo en $C_p$ las raíces de las especializaciones $\sum_i h_i(a_p)X^i\bmod p$ sobre todas las direcciones, omitiendo los polinomios nulos. Se obtiene $|C_p|\le3k D_0\le6\ell$. Fuera de la dirección pagada y de esas omisiones, cada marca obliga a $q\bmod p\in C_p$ por (12). Revisé dos posibles fallos de la especialización.

* Si $Z_\tau=F_{D_0}(1,-\tau)\ne0$, este es el coeficiente $c_{D_0}$ y $g_\tau$ es una unidad. La omisión requiere $p\mid Z_\tau$, lo que cuesta a lo sumo $24d/u<66d$ primos ya que $|Z_\tau|\le(2d+1)n^{20d}(2k)^{2d}\le n^{24d}$.
* Hay a lo sumo $2d$ direcciones singulares porque $Z_\tau$ es un polinomio no nulo. Por expansión los $c_i$ tienen altura $n^{O(d)}$. Los $h_i$ tienen altura $n^{O(d^2)}$ porque cada raíz compleja está acotada en módulo por uno más la altura del $c_i$ no nulo y los coeficientes líderes de los cocientes dividen a los originales. Si algún $h_i$ es constante no nula se cuentan sus divisores. En otro caso para un $h_i\ne0$ tomo $\sum_j c^j h_j$ coprimo con él, usando $c$ entero en $[0,D_0^2]$. Hay a lo sumo $D_0$ factores a evitar y cada uno excluye a lo sumo $D_0$ enteros por coprimalidad conjunta. La altura sigue siendo $n^{O(d^2)}$. Si la combinación es constante no nula se cuentan de nuevo sus divisores.

En el último caso de grados positivos el determinante de Sylvester tiene orden $O(d)$, módulo $\le n^{O(d^3)}$ y es entero no nulo. Cualquier raíz común modular anula el determinante módulo $p$ por evaluación de su imagen, también si baja el grado al reducir. Quedan $O(d^3)$ primos por dirección singular.

Por $d\ll n^{0.0015}$ y $\ell\ge40k\gg n^{0.366}$, las omisiones cuestan a lo sumo $198dk+O(d^4)\le200\ell\le tB/12$ en cada fila. Tras (11), quedan más de $tB/4$ etiquetas distintas que obligan a pertenecer a las listas.

### 3.4. Cierre por la gran criba

Para $A(q)=\sum_{p\in P}1_{q\bmod p\in C_p}$ y $\mu=\sum_p|C_p|/p$ comprobé (10) por dualidad. Alrededor de cada $h/p$, $0<h<p$, hay arcos disjuntos de longitud $n^{-2v}$. En el centro del arco, $|S|^2$ para $S(\alpha)=\sum_{Y<q\le2Y}c_q e(q\alpha)$ está acotado por su media en el arco más la integral allí de $2|S S'|$, con $e(t)=\exp(2\pi i t)$. Parseval y Cauchy dan en total $\le(n^{2v}+8\pi Y)\sum|c_q|^2$. Los coeficientes de Fourier no constantes de las listas tienen suma de cuadrados $\le\mu$ por Parseval en cada primo. La dualidad de matrices complejas da
\[
  \sum_{Y<q\le2Y}|A(q)-\mu|^2\ll(n^{2v}+Y)\mu.
\]

Las listas pueden depender de todas las filas. De $\mu\le6\ell s\le tB/8$ y $\mu\ll B/t$ resulta que sobreviven $O(n^{2v}/(t^3 B))$ abscisas. Multiplico por el tope de filas por abscisa y añado (13) para obtener $O(N/t^2+n^{2v}/(t^4k))$ pares por escala. La suma geométrica de $1/k$ es $O(n^{b-1})$. En el caso no vacío se tiene $t^2\le9N n^{b-1}$. Entonces $N\lambda t^2\ll n^{2v+b-1}$, como se necesita para (5), con $2v+b-1=0.372$.

## 4. Efecto del recorte único sobre todas las filas

Vuelvo a $q$ primo. Tomo $K_*=n^{1-b}$, $J=\lfloor\sqrt{N K_*}\rfloor$, $H=\{D>J\}$ y $D^\circ=D-(D-1)1_H$. Con $s_H=\sum_H D$ y $r_p=|X_p\cap H|$, compartir dos sitios obliga a dividir su diferencia, que admite a lo sumo dos primos bajos. Así
\[
 \frac{s_H^2}N-s_H\le\sum_p r_p(r_p-1)
   \le 2 |H|^2\le 2s_H^2/J^2 .
\]
Por $J^2\ge4N$ se sigue $s_H\le2N$. Dos sitios de $H$ se proyectan al mismo resto para a lo sumo un $q$ por $2a>1$. La masa recíproca de primos con tal coincidencia es $O(n^{-a}(N/J)^2)=O(n^{-0.630})$. El número de sitios sigue siendo pequeño incluso para esos primos, con $T_q1_H\le2N/(JK_q)=o(1)$.

Por (5) con $t=1000$, fuera de primos de masa $O(n^{-0.261})$, en toda fila se tiene
\[
  U\le D^\circ\le D,\qquad
  V_q^\circ=T_qD^\circ\le
      1000\sqrt{R_q}+J/K_q\le1001\sqrt{R_q}.
\]
En la primera desigualdad se comparan funciones de sitios. En la segunda solo se ha añadido el máximo ya recortado y se han mayorado los demás sitios por sus grados anteriores. No se requiere suponer que la fila tenía a lo sumo un sitio de $H$. El soporte se conserva exactamente e igualmente el vacío de cada fila.

## 5. Reconstrucción de las dos cotas negativas

### 5.1. La varianza

Para (14) permito módulos compuestos, retirando el posible primo común de ambas cantidades comparadas. Denoto $K=K_q$ y $A_p(z)=\sum_{x\equiv z\bmod q}1_{X_p}(x)$ en $I$. Como $p>K$ y $p\nmid q$, vale cero o uno y tiene media $\alpha_p=K/p+O(1/q)$. La suma de sus varianzas es $(\sigma+o(1))K$ por $\max\alpha_p=o(1)$.

En $\ell\ne0\bmod q$ escribo $h$ para el representante centrado de $\ell p\bmod q$. Es no nulo, y el coeficiente de Fourier con media en $z$ está acotado por $O(1/|h|)$ por la progresión geométrica en los sitios de $X_p$. En $|h|<q/(4n^v)$ hay a lo sumo una etiqueta por frecuencia. En efecto, dos darían un entero $hp'-h'p$ múltiplo de $q$ y de módulo $<q/2$. La igualdad entera implicaría $p\mid h$ pese a $0<|h|<p$. La cola en esta separación, sumando los cuadrados por separado, cuesta $O(N n^v/q)=o(K)$.

Falta justificar que incluso sumando etiquetas primero, la cola tiene norma euclídea $o(\sqrt K)$. Si $p\mid h$, se tiene $h/p=\ell$ o $\ell-q$ y se obtiene norma $O(1)$ por suma de cuadrados inversos. Para los demás en $H_0\le |h|<2H_0$, con $H_0\ge q/(4n^v)$, las fracciones $(\ell p-h)/(qp)$ son reducidas de denominador $p$ y están en un intervalo de longitud $4H_0/(q n^u)$. Su separación es $\ge n^{-2v}$. La multiplicidad es $\le 1+4H_0 n^{2v-u}/q$. La norma al cuadrado de la suma por frecuencia se acota entonces por Cauchy por
\[
  \ll (1+4H_0 n^{2v-u}/q)N/H_0\ll N n^{2v-u}/q .
\]
Al sumar las normas de $O(\lambda)$ escalas se obtiene $o(\sqrt K)$ por $3v-u<1$. Queda la parte con una sola etiqueta por frecuencia, que por Parseval tiene norma al cuadrado $(\sigma+o(1))K$. La media de $V_q$ difiere de $s$ en $O(N/n)=o(K^{-1/2})$, tomando $s$ también sin el posible primo común. Esto demuestra (14) y las aplicaciones a $V_q\le\delta$ y al vacío por la desigualdad de segundo momento.

### 5.2. La cuarta potencia en un intervalo sin visitas

Para (15) uso $h_0=2(m+1)$ partes consecutivas de $I$ de tamaños casi iguales. Si $h_0>n^{0.16}$ basta $|Q|\le n^b$ porque $4(0.16+u+b-1)>b$. Una fila con a lo sumo $m$ sitios ocupados no toca ninguno en al menos la mitad de las partes. Basta pues la misma cota para las filas vacías en cada parte, por promedio.

Para esta prueba $q$ es primo y $P_0=(n^u,C n^u]\cap P$ con $C$ suficiente. Por Chebyshev $N_0\asymp n^u/\lambda$ y $s_0\asymp1/\lambda$ para su tamaño y su masa recíproca. En la parte de longitud $l$ pongo $r=\lfloor l/2\rfloor\asymp n/h_0$. Trasladando la convolución de dos intervalos de $r$ sitios y dividiendo por $r$ se tiene peso $\psi$ soportado en la parte, con transformada $\Psi(\theta)\ll r/(1+r\|\theta\|)^2$. El coeficiente de Fourier en $z$ de $T_q(\psi1_{X_p})$ es
\[
  \frac1{np}\sum_{j=0}^{p-1}
      e(-ja_p/p)\Psi(\ell/q-j/p).
\]
Esto se ve expandiendo la congruencia de $p$, con $1/(qK_q)=1/n$ exacto. Los términos salvo el más próximo cuestan $O(p/(nr))$ por suma de cuadrados inversos. Sobre todos los $\ell,p$ el coste es $O(qN_0n^u/(nr))=o(s_0/h_0)$ por $b+2u+0.32<2$.

La frecuencia cero retenida suma $rs_0/n$. Las demás, multiplicadas por $h_0$, están acotadas por múltiplos de
\[
 W_{p,h}=\frac1p(1+L|h|/p)^{-2},\qquad
 L=K_*/h_0,\qquad 0<|h|\le n^b/2
\]
con $h$ como en §5.1. El coste de los $p\mid h$ es $O(s_0/L^2)$ para la síntesis ya multiplicada. No hay empate al centrar por ser $q$ primo impar. Al eliminar esos múltiplos queda una función real de la fila, $S_q$, que cumple $S_q(z)\le-cs_0$ en cada fila vacía en la parte.

En $\sum_{q\in Q}q^{-1}\sum_z S_q^4$, la ortogonalidad impone $q\mid Z$ para
\[
  Z=\sum_{i=1}^4 h_i\prod_{j\ne i} p_j .
\]
Si $Z\ne0$, su tamaño $O(n^{b+3u})$ deja $O(1)$ primos posibles. Cada $\ell_i$ queda determinado. El coste es $\ll(N_0/L)^4$ por $\sum_h W_{p,h}\ll1/L$.

Si $Z=0$, ningún primo aparece una sola vez, pues tal primo dividiría su $h_i$. Los cuatro iguales cuestan $\ll n^b N_0/L^4$. Para dos parejas distintas, en **cada pareja** $h+h'\equiv0\bmod p$ por $\sum h_i/p_i=0$. En cada resto el representante centrado pesa $\le1/p$ y los demás en total $\ll1/(pL^2)$ por suma de cuadrados inversos. Por tanto
\[
 \sum_{h+h'\equiv0\bmod p} W_{p,h} W_{p,h'}
    \ll p^{-1}\sum_h W_{p,h}\ll 1/(pL).
\]
Esto cuesta $\ll n^b s_0^2/L^2$ en las dos parejas. Ambos costes enteros son $o((N_0/L)^4)$ por $b<3u$ y $2-b<4u$. La cuenta ponderada de residuos vacíos para la parte se obtiene dividiendo por $(c s_0)^4$, lo que da $O((h_0 n^{u+b-1})^4)$ como se buscaba. Obsérvese que $1/q$ al contraer la cuarta potencia absorbe la suma sobre $z$. No queda un segundo factor $1/q$ en el lado de los residuos excepcionales.

## 6. Alcance y transferencia

Si se excluyera $w_{P\cup Q}=o(1)$ en toda sucesión, la pérdida normalizada por exceso se acotaría inferiormente por algún $\eta>0$ para toda elección y todo $n$ suficientemente grande. Es una implicación por extracción de subsucesiones. Para $c=\exp(-1-\eta/2)<1/e<u$, las bandas quedan dentro del corte. La capacidad del corte es $\le(1+\eta/2+o(1))n$ por (2) y $\pi(n)=o(n)$. Como añadir clases no disminuye el exceso, quedan al menos $(\eta/2-o(1))n$ huecos. La transferencia del autor a $\limsup\varepsilon_n\le c$ es correcta bajo esa premisa.

La premisa sigue abierta. En particular, el término derecho de (15) ya crece para $m=0$ y deja margen para una fila vacía en cada primo. Por (1), pérdida $o(1)$ obliga a $\sum_{q\in Q} L_q(b_q)/q=o(1)$, una condición más débil que la existencia de una fila vacía en cada primo. Las obstrucciones por polinomios se refieren a los valores puntuales de visitas. Sigue siendo pertinente intentar sumar directamente con signos o contrastar visitas y sitios en las filas elegidas simultáneamente.

Como ensayo del último paso del autor, si se cambia $J$ por $2\sqrt N$, el mismo §4 da $\le\sqrt N$ sitios grandes. Después de quitar un sitio máximo en **cada fila elegida**, un sitio grande superviviente requiere dos sitios grandes iniciales en la misma clase. Solo puede ocurrir en $O(N)$ primos y en cada uno hay $\le N$ visitas en su fila elegida. Esto deja $O(N^2)=o(n)$ visitas afectadas, sin controlar todavía lo cobrado por los máximos. La retención del bloque de grados en §7 del autor es condicional a que queden visitas suficientes. No usé como premisa ningún ensayo en curso sobre ese bloque.

## 7. Fuentes y reproducción

La base del lote de revisión y mi copia tienen las dos huellas de autor de la cabecera. La ficha y las fuentes fijadas corresponden a B-375. Al cerrar cotejé la referencia local main en 3dba235b538c9d227ca3ca4fbe4ef6c837483b33, versiones 176/16/367. No había remoto configurado. No habían cambiado las fuentes ni los controles que se enumeran aquí. Consulté las instrucciones de la copia, el procedimiento, el estado, el resumen del obstáculo, los relevos y parcialmente el diario y los intentos anteriores. Para los precedentes leí B-253 y su alcance, §2 de la lectura de B-253, las partes de B-291 sobre denominadores y sus límites, la notación y §7.1 de B-268, los tres alcances de la ficha, §2.1 de B-301, §2 de B-281 y de B-284 y §§1–3 de los pendientes de la ronda 5. Reconstruí las pruebas necesarias arriba. No trasladé un resultado pendiente de otra rama como hipótesis aceptada.

Las seis huellas SHA-256 de las fuentes de la ficha y las siete adicionales de precedentes coincidieron con las de §8 del autor en los siguientes ficheros, desde la raíz de la copia.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
530b1f144e2071182d9af805f6574c36135a2a492ca57e2779add1dd7f8fcdd8  research/packets/pendiente_alta/informe.md
dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb  research/packets/rectas_altas/informe.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
0d1090cc83e36ba42e52bee0aa559fe6ea11688a52204e8347937a7f285678b9  research/packets/diagonal_fija/informe.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
a695e37bdb3eb301a7b27312f73089dabc72649e436a97c2300c9a67ecd48030  research/packets/ley_opciones/informe.md
c6ab564027f058d8281463b956d3f39dbda435ad7f930621739fc864c4376c39  concentracion/ronda5/pendientes.md
~~~

Repetí los once controles de §8, desde *pendiente_alta* hasta *desviacion_negativa*, y añadí [control.py](control.py), SHA-256 eac4df59c45b947935d2462565d5cc4211bddaed650034ab72bb9b85a62ae9db. Para cada ruta se usaron las cuatro llamadas siguientes en CPython 3.12.14, con límite por proceso de siete segundos y $2\cdot10^9$ bytes de espacio de direcciones.

~~~sh
python3 -B "$V"
python3 -B -O "$V"
python3 -B "$V" --self-test
python3 -B -O "$V" --self-test
~~~

En los primeros once controles coincidieron los 22 prefijos SHA-256 de 16 dígitos de §8, también con optimización. El mayor tiempo registrado fue 3,880 segundos. En el control de lectura los tiempos en el orden anterior fueron 0,540, 0,588, 0,643 y 0,830 segundos. En todos los casos hubo salida de error vacía, salida estándar idéntica en cada pareja y códigos respectivos 0, 0, 10 y 10. Las dos salidas del control de lectura fueron

~~~text
CONTROL_OK cotas=9 visitas=(36328, 776, 8, 272) direcciones=(1001, 7, 58, 3) cuarta=(30, 363, 27708) bosque=(256, 25) interpolacion=348
VIOLATION: cortes visita_doble multiplicidad cuarta_diagonal independencia perturbacion
~~~

Se contrastan las desigualdades de exponentes, la cuenta por visitas frente a la de pares incluso con módulos compuestos, los contenidos en direcciones con factores repetidos y la contracción de la cuarta potencia por dos vías. Para el anexo A se incluyen 256 configuraciones de dependencia y 348 identidades de interpolación racional sobre nodos trasladados y perturbados. Cada mutación altera un paso y se exige identificar la causa correcta. Son controles finitos auxiliares. La prueba asintótica es escrita, sin certificación formal.

## Anexo A. Grados mínimos en media recíproca

**Propuesta propia de esta lectura, pendiente de examen independiente.** Parto de la reconstrucción anterior. No interviene esta propuesta en el dictamen sobre el trabajo del autor.

### A.1. Enunciado

Sean $d_q,d_q^\circ$ los grados mínimos de un polinomio que satisfaga (3) sobre la tabla entera de $V_q,V_q^\circ$, respectivamente. Se conservan $0<\delta<\Delta<\sigma$ fijos y el corte $n^{-3}$. Con $R_*=N/K_*$, para los supremos sobre las elecciones de las clases de $P$ se tiene
\[
\begin{aligned}
 \sup \sum_{q\in Q}\frac{d_q}{qR_q^{1/3}}
      &\asymp \lambda^{1/3},\\
 \sup \sum_{q\in Q}\frac{d_q}q
      &\asymp R_*^{1/3}\lambda^{-1/3},\\
 \sup \sum_{q\in Q}\frac{d_q^\circ}q
      &\asymp R_*^{1/4}.
\end{aligned}                                                    \tag{A1}
\]
Las tres cotas inferiores se consiguen con una misma elección, que se puede obtener cambiando una masa recíproca $O(1/\lambda)$ de cualquier elección inicial. Puede además obtenerse el mismo orden si se exige que toda fila tenga $L_q\ge\sigma/2$, eligiendo adecuadamente la parte inicial que se dejará fija. En un bloque diádico prefijado se puede alcanzar simultáneamente $d_q\asymp R_q^{1/3}\lambda^{2/3}$ para todos sus primos. Para la tabla corregida, el exponente uniforme $1/4$ tampoco se puede rebajar por una cantidad fija aunque se permita retirar una masa recíproca $o(1)$ de módulos.

### A.2. Cotas superiores

Se aplica §2.1 con $A=(R_q/\lambda)^{2/3}$ y $h\le 2R_q/A$ por (6). Para la tabla corregida se puede usar el mismo número máximo de raíces exteriores porque $V_q^\circ\le V_q$. La condición $h/A=o(1)$ se verifica uniformemente porque $R_q$ crece como mínimo por una potencia. En consecuencia
\[
  \max(d_q,d_q^\circ)\ll R_q^{1/3}\lambda^{2/3}.
                                                               \tag{A2}
\]
Parto $Q$ en bandas $Y<q\le2Y$ recortadas en los extremos. Para $K_Y=n/Y$, $R_Y=N/K_Y$, se tiene $R_Y<R_q\le2R_Y$. Por Chebyshev cada banda pesa $O(1/\lambda)$ y por suma geométrica, para $c>0$ fijo,
\[
  \sum_Q R_q^c/q\ll_c R_*^c/\lambda .
\]
Esto prueba la segunda cota superior de (A1). Para la tercera uso $d_q^\circ\ll R_q^{1/4}\lambda$ fuera de la excepción del §4. Sobre ella se aplica (A2), con contribución $O(n^{-0.261}R_*^{1/3}\lambda^{2/3})=o(1)$.

Para la primera cota superior uso el umbral menor $A=(R_q/\lambda^2)^{2/3}$, que supera $2000\sqrt{R_q}$ eventualmente. Sigue valiendo $h/A=o(1)$ por (6). Por (5), salvo los primos de masa $O(n^{-0.261})$, una fila de altura $>A$ requiere un sitio con $D>K_qA/2$. Filas distintas requieren sitios distintos. Luego la cantidad $h$ de valores distintos de $V_q$ mayores que $A$ en todo el módulo se acota por
\[
  H_Y=\#\{x:D(x)\ge t_Y/4\},\qquad
  t_Y=N R_Y^{-1/3}\lambda^{-4/3},
\]
pues $K_qA/2=N R_q^{-1/3}\lambda^{-4/3}/2\ge t_Y/4$. Incluso $\min_Y t_Y/J\gg R_*^{1/6}\lambda^{-4/3}\to\infty$. Los umbrales varían en progresión geométrica de razón $2^{\pm1/3}$. Cada sitio solo puede contribuir si está en $H$ de §4, y la suma de sus umbrales es $O(D(x))$. Por ello
\[
  \sum_Y t_Y H_Y\ll\sum_H D\ll N .
\]
En (7), al dividir por $R_q^{1/3}$, el término $\sqrt A\,\lambda$ aporta $O(\lambda^{1/3})$ en la media. El término $h$ aporta a lo sumo
\[
  O\left(\sum_Y\frac{H_Y}{\lambda R_Y^{1/3}}\right)
   = O\left(\frac{\lambda^{1/3}}N \sum_Y t_Y H_Y\right)
   = O(\lambda^{1/3}) .
\]
Los primos excepcionales vuelven a pagarse con (A2).

### A.3. Centros de cuatro grupos por nivel

El ajuste logarítmico de las cotas inferiores requiere que el resto de las visitas sea casi constante en los nodos. Para cualquier subfamilia $P'\subseteq P$ con clases arbitrarias, sea $V_{P',q}$ su tabla y $s_{P'}$ su masa recíproca. Se tiene uniformemente en $P'$ y en sus clases
\[
 \frac1q\sum_z |V_{P',q}(z)-s_{P'}|^2\ll 1/K_q .                 \tag{A3}
\]

En efecto, completo al azar las clases restantes, independientemente y con residuos uniformes. La esperanza de $V_q(z)$ condicionada en las clases fijas es
\[
  V_{P',q}(z)+(s-s_{P'})\frac{|\{x\in I:x\equiv z\bmod q\}|}{K_q}
     = V_{P',q}(z)+s-s_{P'}+O(1/K_q).
\]
La convexidad del cuadrado, (14) y este error de extremo dan (A3).

Fijo una partición diádica y designo una banda especial. Tomo $c>0$ fijo pequeño. Para cada banda uso
\[
 m=\lfloor c R_Y^{1/3}\lambda^\alpha\rfloor,\qquad
 \alpha=
 \begin{cases}
  2/3&\text{en la banda especial},\\
  1/3&\text{en las demás}.
 \end{cases}
\]
En cada nivel $1\le j\le m$ reservo cuatro grupos de
\[
                 m_j=\left\lceil K_Y j^2/\lambda^2\right\rceil
\]
etiquetas por grupo. Las etiquetas son todas distintas, en $(c_0 n^v,n^v]\cap P$ con $c_0>0$ fijo pequeño. Hay al menos $N/2$ disponibles por Chebyshev. La suma de los tamaños por banda es $\ll K_Y m^3/\lambda^2$, pues $K_Y/\lambda^2\to\infty$. Esto cuesta $O(c^3N/\lambda)$ en cada banda ordinaria y $O(c^3N)$ en la especial. Se elige $c$ suficientemente pequeño para que el total sea $\le N/2$. La masa recíproca afectada es $O(1/\lambda)$ y la de cada grupo es
\[
  \ll \frac{N}{n^v} R_Y^{-1/3}\lambda^{-2/3}
    \ll R_Y^{-1/3}\lambda^{-5/3}=o(\lambda^{-5}).
\]

Fijo el exterior de todos los grupos arbitrariamente. Para cada grupo elijo independientemente un centro uniforme en $\{1,\ldots,\lfloor Y\rfloor\}$ e impongo las clases de sus primos por el centro. Con $q$ y $j$ fijos de esa banda, condiciono en todos los centros salvo los cuatro de ese nivel. En un centro $x_i$ de esos cuatro exijo que las visitas en su fila procedentes del exterior del cuarteto, y también las de **cada otro grupo** del cuarteto por separado, difieran a lo sumo en $\lambda^{-5}$ de las masas recíprocas respectivas.

Un fallo de uno de esos requisitos tiene probabilidad $O(\lambda^{10}/K_q)$ por (A3) y Markov, incluso fijando los otros tres centros. En efecto la distribución del centro probado está dominada por $3/q$ en cada resto. No se puede multiplicar esas probabilidades directamente para los cuatro fallos.

Si fallan los cuatro centros, para cada centro $i$ elijo una flecha $i\to j'$ hacia uno de los otros tres grupos culpables o hacia un vértice exterior fijo $0$. Hay $4^4$ elecciones. El suceso en cada flecha depende solo de sus dos extremos, pues el exterior está fijado. Elimino una flecha en cada ciclo dirigido, relajando las condiciones. Los ciclos son disjuntos y de longitud al menos dos, luego quedan al menos dos flechas. Integro primero un vértice sin flechas entrantes y con flecha saliente. Solo participa en su propio requisito, cuyo fallo cuesta $O(\lambda^{10}/K_q)$ dados los demás. Al eliminar esa flecha se sigue sin ciclos, lo que permite iterar hasta acabar. La probabilidad de cuatro fallos es así
\[
  \ll \lambda^{20}/K_q^2.
\]
Se mantuvo uniforme en la elección del exterior, de modo que se puede retirar el condicionamiento.

Por $m\le n^{0.001+o(1)}$ y $b+0.001<2(1-b)$ el coste sumado sobre todos los módulos y niveles es $o(1)$. Hay una elección en la que para cada $q$ y $j$ se puede tomar uno de los cuatro centros buenos. Se permite que el elegido dependa de $q$. En su fila, cada primo del grupo propio encuentra exactamente al centro por $pq>n$. Incluyendo el redondeo de $m_j$ y la masa del grupo propio resulta un valor
\[
  x_j'=s+(q/Y)j^2/\lambda^2+O(\lambda^{-5})                      \tag{A4}
\]
de $V_q$. Estos valores son distintos y mayores que $\Delta$ aun en el primer nivel para $n$ grande, pues $s\to\sigma>\Delta$ y el error es menor que el espaciamiento. Si se desea $L_q\ge\sigma/2$ siempre, se fija primero el exterior con el argumento de exposición de §2.2, válido al retirar cualquier masa $o(1)$ de etiquetas.

### A.4. Interpolación con el término constante

Al reescalar por $\lambda^2Y/q$, los nodos de (A4) quedan en
\[
   y_j=j^2+\beta+e_j,\qquad
   \beta=s\lambda^2Y/q,\qquad |e_j|\ll\lambda^{-3}.
\]
En los pesos de interpolación en cero la escala desaparece. La suma de los cambios logarítmicos en el denominador de cada peso respecto de los nodos $j^2$ es
\[
   \ll\lambda^{-3}\sum_{k\ne j}|k^2-j^2|^{-1}
   \ll\lambda^{-3}\log(2m)=o(1).
\]
Como $\sigma<0.004$, se tiene $0<\beta+e_k\le\lambda^2/100$ eventualmente. El aumento en los numeradores se acota por
\[
  \prod_{k\ge1}\left(1+\frac{\lambda^2}{100 k^2}\right)
   \le \exp((3+\log2)\lambda/10)\le\exp(0.4\lambda).
\]
Para la primera desigualdad mayoré la suma de logaritmos por la integral de la función decreciente desde cero. Hasta $t=\lambda/10$ uso $\log2+2\log(t/x)$ y a partir de $t$ uso $t^2/x^2$.

Los pesos para $j^2$ tienen módulo $\le2$ por §2.2. Si el grado fuera menor que $m$, al interpolar sobre (A4) se tendría
\[
  1\le |F(0)|\le 2m\exp(0.4\lambda+o(1))n^{-3}=o(1).
\]
Esto prueba $d_q\ge m$ simultáneamente. El mismo cálculo sirve para cualquier tramo inicial de los niveles.

### A.5. Nodos que no se alteran y suma de las cotas

Para los primeros
\[
     m'=\lfloor c\lambda\sqrt{J/K_Y}\rfloor
\]
niveles de cada banda la suma de visitas en la fila es
\[
    K_q x'_j \le O(K_Y)+c^2 J<J.
\]
En efecto $J/K_Y\gg n^{(v+1-b)/2-(1-a)}/\sqrt\lambda\to\infty$ y tomamos $c<1/2$. Se tiene $m'\to\infty$ y
\[
 \frac{m'}m\ll
   \lambda^{2/3}\frac{(R_Y Y/n^b)^{1/4}}{R_Y^{1/3}}
   \ll \lambda^{2/3}R_Y^{-1/12}=o(1)
\]
uniformemente. Ningún sitio de esas filas entra en $H$, luego $V_q^\circ$ conserva literalmente los $m'$ nodos. Por A.4 se sigue
\[
    d_q^\circ\ge m'\gg R_q^{1/4}(q/n^b)^{1/4}\lambda.          \tag{A5}
\]

Por (2) la masa recíproca de $Q$ tiende a $\log(b/a)>0$. La cota $d_q\ge m$ en todas las bandas da la primera cota inferior de (A1). Para las otras dos, por Chebyshev hay un $C>1$ fijo con $\gg n^b/\lambda$ primos en $(n^b/C,n^b]$. Entre las $O(1)$ bandas que lo tocan elijo como especial una con masa recíproca $\gg1/\lambda$ en ese intervalo. En esa parte $R_q\asymp R_*$, por lo que $d_q\ge m$ y (A5) dan las dos cotas inferiores restantes. Si se busca el orden puntual en una banda diádica prefijada, se inicia la partición con esa banda como especial y se usa (A2).

Dados $\xi>0$ y un $\epsilon\in(0,b-a)$ suficientemente pequeño para $(0.003-\epsilon)\xi>\epsilon/4$, en $q>n^{b-\epsilon}$ se deduce de (A5)
\[
   \frac{d_q^\circ}{R_q^{1/4-\xi}}
    \gg \lambda^{1-\xi} n^{(0.003-\epsilon)\xi-\epsilon/4}
      \longrightarrow\infty .
\]
La banda tiene masa recíproca de límite positivo por (2), como se necesitaba.

### A.6. Límite y siguiente ensayo

La perturbación por grupos altera el exceso normalizado en $O(1/\lambda)$ por §2.2. Por ello, de existir una sucesión de pérdida decreciente, se le podrían imponer los costes inferiores de (A1) conservando pérdida $o(1)$. La coexistencia con alta ocupación en todas las filas es otra elección inicial, sin pretender pérdida decreciente en esa elección.

Como paso siguiente propongo distinguir los nodos de A.3 mediante ventanas de **sitios distintos**. En cada fila el grupo propio entra con $m_j$ visitas y a lo sumo un sitio nuevo. Un ensayo concreto es repetir la contracción de §5.2 en dos intervalos disjuntos de la misma fila, exigiendo que una misma concentración no pague ambas ventanas. Sigue pendiente controlar el coste de los términos con $Z\ne0$ antes de tomar módulos.
