# B-240 · Separación efectiva en la potencia $3/e-1$

**Dictamen independiente.** Es válido el [§5 del ensayo de lectura_brecha](../../statement_checks/lectura27b/revision.md) para **todo** $n$ con $\log n\ge10^9$ y $\rho=0{,}10364$. Reconstruyo su prueba en el §2. La conclusión atañe a la propuesta escrita adicional. La conclusión final de [B-236](../brecha_lean/informe.md) afirma eventualidad.

**Resultado propio, pendiente de otra revisión.** Desde $\log n\ge1000$ obtengo la potencia $3/e-1$ con una constante absoluta en cada una de las dos desigualdades, sin factores de $\log n$ en el denominador. La prueba de §§3–6 es elemental. Para el ejemplo de $\rho=0{,}10364$ permite sustituir $10^9$ por $4\,600\,000$. No ejecuté Lean.

## 1. Pregunta, hipótesis y comparación

Sea $n\ge2$ entero, $L=\log n$ su logaritmo natural, $I=\{1,\ldots,n\}$ y $P(c)=\{p\text{ primo}\mid n^c<p\le n\}$. Cada elección entera $a$ da una clase $a_p\bmod p$ por primo de $P(c)$. Sea $g(c,a)$ el número de sitios de $I$ que no toca ninguna de esas clases. Sean $E=\varepsilon_n$ y $F=\varepsilon_n^*$ los supremos entero y fraccionario para este mismo $n$, sobre cortes positivos y con valor cero en vacío. En el modelo fraccionario se reparte una unidad no negativa entre todos los residuos de cada primo y se pide carga total al menos uno en cada sitio. Escribo
$$
 \alpha=1/e,\qquad \delta=3\alpha-1,\qquad r=n^F,\qquad R=n/r^3.
$$

Para $L\ge1000$ demuestro
$$
 \alpha-\frac{1{,}12}{L}<F\le\alpha+\frac{\log(7/4)}{L},\qquad
 \boxed{F-E\ \ge\ \frac{0{,}0312}{8{,}3}R\ >\ 0{,}0007\,n^{-\delta}} . \tag{1}
$$
Para todo $0\le\kappa\le 0{,}0312/8{,}3$, todo $c\ge F-\kappa R$ y toda $a$,
$$
 \boxed{\quad g(c,a)>\frac{0{,}0312-8{,}3\kappa}{3{,}05}\,nR .\quad} \tag{2}
$$
En particular se pueden leer las siguientes cotas sin conocer el valor de $r$ por separado.

| Si el corte es al menos | El número de huecos supera |
|---|---:|
| $F$ | $0{,}0019\,n^{1-\delta}$ |
| $F-0{,}0005\,n^{-\delta}$ | $0{,}0005\,n^{1-\delta}$ |
| $F-0{,}0006\,n^{-\delta}$ | $0{,}00025\,n^{1-\delta}$ |

La elección de todas las clases puede cambiar con el corte y el tamaño. Los sitios descubiertos pueden depender de esa elección. En el intervalo $[F-(0{,}0312/8{,}3)R,F)$ se cubre fraccionariamente y falla toda elección entera. La desigualdad estricta de (2) importa también cuando su lado derecho es cero.

**Ensayo y falsación.** En el §5 ajeno había que probar que el peor resto en la ventana y el coste de devolver el último primo seguían dentro del presupuesto para todo $L$ superior al anunciado. En la ampliación, el primer intento fue una sola franja de primos de tamaño comparable con $r$. Con $s$ primos, masa $m\asymp 1/L$, $s\asymp r/L$ y peso máximo $O(1/n)$, el cociente $m^4/(s^3/n)$ solo da la escala $R/L$. Ensayé cruzar esa franja con otra de masa fija, como propuso el orquestador. El objetivo era conservar al menos una tasa efectiva en $n^{-\delta}$ salvo logaritmos, o localizar el primer coste que lo impidiese. Dos ensayos discriminantes son retirar la diagonal del grado de apoyo y tratar la anchura real de la franja añadida como si ya contase todos sus enteros.

## 2. Reconstrucción independiente del §5 de B-236

### Paso finito común

La factibilidad decrece al subir $c$ y es constante a la derecha en algún entorno de cada corte, por el extremo estricto y la finitud de los primos. Toda cobertura permite aumentar algo el corte. Para $F>0$ el corte $F$ falla y en todo $0<c<F$ se cubre con fracciones. Como tiene que haber cambio de familia en $F$, $r=n^F$ es primo, $P=P(F)$ lo excluye y $P\cup\{r\}$ sí cubre fraccionariamente. Esto último se usará en el §4. La mezcla uniforme basta cuando la suma de recíprocos llega a uno. Toda cobertura fraccionaria exige $\sum_p\lceil n/p\rceil\ge n$, sumando las cargas de los sitios.

En $P$ hay una distribución $w_i\ge0$ de masa uno tal que
$$
 M_p=\max_{a\bmod p}\sum_{i\equiv a\bmod p} w_i,\qquad
 \sum_{p\in P}M_p<1 . \tag{3}
$$
Para obtener el certificado de [B-233](../../../DualCut.lean) por el argumento geométrico de B-228 §2, tómese un par de puntos de distancia mínima $u,v$ en el compacto convexo de cargas y en el ortante cerrado $[1,\infty)^I$, respectivamente. Existe por compacidad del primer conjunto y se puede acotar la región del segundo donde se busca el mínimo. La distancia es positiva. Por variación sobre segmentos, $v-u$ maximiza su producto escalar con las cargas en $u$ y lo minimiza sobre el ortante en $v$, con salto $\|v-u\|^2$. Sus coordenadas son no negativas por las direcciones libres del ortante. Al dividir por su suma positiva, el mínimo sobre el ortante vale uno y el máximo sobre las cargas es la suma de máximos de (3), al realizar cada uno con una clase pura. No se precisa un peso óptimo.

Sean $h\ge1$ entero, $0\le w_i\le b$ para $i\in I$, $S\subseteq P$ con $p>n^{9/25}$ para cada $p\in S$, $s=|S|$, $m=\sum_S1/p$, $\Delta=\sum_S1/p^2$. Fijamos una asignación arbitraria y trasladamos **todas** sus clases sumándoles $j$, con $1\le j\le h$ entero. Para un sitio $i$ fijo, la condición sobre $j$ es $j\equiv i-a_p\bmod p$. Dos primos distintos dan una clase módulo $pq$ por coprimalidad, con al menos $h/(pq)-1$ soluciones en la ventana. Si $D$ es el grado trasladado en $S$, el promedio en $j$ de $T=\sum_i w_iD(i)(D(i)-1)$ es al menos $m^2-\Delta-s^2/h$. Primero se cuentan los pares ordenados y luego se elige un único traslado con $T\ge k$ si $0<k\le m^2-\Delta-s^2/h$.

Sea $Y=\sum_i w_i(D(i)-1)_+$. Una terna de primos distintos de $S$ puede aparecer a lo sumo en un sitio, pues su producto excede $n$ y dividiría la diferencia. Cauchy con pesos $w_i(D(i)-1)_+$ da
$$
 T^2\le Y\left(2T+\sum_iw_iD(i)(D(i)-1)(D(i)-2)\right)\le Y(2T+bs^3).
$$
Como $t^2/(2t+bs^3)$ es creciente para $t>0$, resulta $k^2\le Y(2k+bs^3)$. En $P$ el grado entero $D_P$ satisface $(D_P-1)_+=D_P-1+\mathbf1_{D_P=0}$. Su precio ponderado es estrictamente menor que uno por (3), incluso después del traslado. Así $Y$ es menor que el peso de los huecos trasladados. Cada hueco $i>j$ procede del hueco original $i-j$, inyectivamente. Los demás son a lo sumo $j$. Por tanto,
$$
 b(h+H)(bs^3+2k)\le k^2\quad\Longrightarrow\quad g(F,a)>H . \tag{4}
$$
Siempre se puede usar un $b\ge0$ tal que $b|P|\ge1$, pues $M_p\ge w_i$ para cada $i$.

Si $c\le F\le1$, al restringir la asignación del corte $c$ a $P$ solo pueden aparecer nuevos huecos entre los impactos de los primos de $(n^c,r]$. Hay a lo sumo $\lfloor r\rfloor-\lfloor n^c\rfloor\le r-n^c+1$ y cada clase tiene a lo sumo $2n/n^c$ sitios. En consecuencia
$$
 g(F,a)\le g(c,a)+2n\big(n^{F-c}-1+n^{-c}\big). \tag{5}
$$
Una cota inferior uniforme para todo $a$ en $c$ también vale en cualquier corte mayor, completando la asignación del corte mayor en los primos que falten. Esto incluye cortes por encima de uno.

### Control de la masa y de las potencias del ensayo

Pongo $\Lambda(p^j)=\log p$ para $j\ge1$ y $\Lambda(d)=0$ en el resto, $\psi(x)=\sum_{d\le x}\Lambda(d)$ y $T_0(x)=\sum_{p\le x}\log(p)/p$. En la valoración de $\binom{2m}{m}$ cada potencia prima entre $m$ y $2m$ con la izquierda excluida aporta una unidad y los demás coeficientes son no negativos. Por tanto $\psi(2m)-\psi(m)\le2m\log2$. Sumando en potencias de dos hasta la primera que alcanza a $x$ resulta $\psi(x)\le4x$.

Para $x\ge2$, la integral de $\log t$ hasta $\lfloor x\rfloor$ da $\log(\lfloor x\rfloor!)\ge x\log x-x+1-\log x\ge x\log x-2x$. La cota superior $x\log x$ es inmediata. En la identidad con $\sum_{d\le x}\lfloor x/d\rfloor\Lambda(d)$, redondear cuesta a lo sumo $\psi(x)$, y las potencias de orden $\ge2$ sin suelos cuestan a lo sumo $x\sum_{j\ge2}\log(j)/(j(j-1))\le4x$ por $\log j\le\sqrt j$ e integración de $2t^{-3/2}$. Luego $-6\le T_0(x)-\log x\le4$. Para $2\le X<Z$,
$$
 S(X,Z):=\sum_{X<p\le Z}\frac1p
 =\frac{T_0(Z)}{\log Z}-\frac{T_0(X)}{\log X}
     +\int_X^Z\frac{T_0(t)}{t\log^2t}\,dt . \tag{6}
$$
Los coeficientes positivos del resto suman $1/\log X$ y los negativos $-1/\log X$. Así el error respecto de $\log(\log Z/\log X)$ es a lo sumo $10/\log X$, también con extremos dependientes de $n$. Separar en $\sqrt n$ da $\pi(n)/n\le n^{-1/2}+8/L\le9/L$ en el rango del ensayo.

Con $L_0=10^9$, tomo exactamente
$$
 u=0{,}36787950,\quad v=0{,}36787960,\quad
 \eta=0{,}0000002,\quad y=1-\eta/2,\quad
 \tau=0{,}1036394,\quad \sigma=0{,}1036397,\quad
 k=10^{-14}.
$$
Para $e_-=\sum_{i=0}^{10}1/i!$ y $e_+=5/2+2/9$ se tiene $e_-<e<e_+$ por la progresión geométrica desde $1/3!$. Usando $\log z\ge 1-1/z$, estos son los cuatro márgenes exactos antes de redondear por abajo.

| Cantidad minorada | Cota inferior | Supera |
|---|---:|---:|
| $\log 3-1$ | $1-e_+/3=5/54$ | $30/L_0$ |
| $1+\log u$ | $1-1/(ue_-)=120851/806400120851$ | $(10/u+9)/L_0$ |
| $S(n^u,n^v)$ | $1-u/v-10/(uL_0)=16554577/67667681654100$ | $m_0=2\cdot10^{-7}$ |
| $S(n^y,n)$ | $1-y-10/(yL_0)=8999999/99999990000000$ | $t_0=8\cdot10^{-8}$ |

Las dos primeras filas garantizan $1/3<F\le u$, por factibilidad estrictamente por debajo del supremo y por insuficiencia de la suma de techos en $u$. Con $S=(n^u,n^v]\cap\mathbb P$ queda $S\subseteq P$, $u>9/25$ y $P(y)\subseteq P$. No se ha supuesto que $F$ sea fijo al variar $n$.

Rehice los ocho productos $d L_0$ en el orden $\eta/2,u,1-\tau-2v,\tau-(3v-1+2\eta),\tau-\eta,\sigma,\sigma-\tau,1/4-\tau$. Son
$$
 100,\quad367879500,\quad160601400,\quad200,\quad
 103639200,\quad103639700,\quad300,\quad146360600.
$$
Para todo $L\ge L_0$, $e^{dL}\ge2^{100}(1+d(L-L_0))\ge2^{100}L/L_0$. Con $q=2^{-100}$, $H=n^{1-\tau}$, $h=\lceil H\rceil$, $b=n^{\eta-1}$, se sigue

* $b|P|\ge n^{\eta/2}t_0>1$.
* $\Delta\le m n^{-u}$, de donde $m^2-\Delta\ge m_0(m_0-q)>2k$. Como $s^2/h\le q<k$ sirve el traslado de (4).
* $H\ge1$ y $h\le2H$, luego $b(h+H)(bs^3+2k)\le(3+6k)q<k^2$.

Así $g(F,a)>H$. Para $c=F-n^{-\sigma}>1/4$, $x=Ln^{-\sigma}\le qL_0n^{-\tau}<n^{-\tau}/16$. Con $0\le x\le1/2$, $e^x-1\le2x$ por la serie geométrica. También $n^{-\sigma},n^{-c}\le q n^{-\tau}<n^{-\tau}/8$. El objetivo $n^{1-\sigma}$ más el coste de (5) es menor que $5H/8$. Se excluye toda cobertura en $c$ y por monotonía en cortes mayores, así que $F-E\ge n^{-\sigma}$. Como $\sigma<0{,}10364$, se obtienen ambos signos estrictos solicitados, incluido $g(c',a)>n^{0{,}89636}$ para todo $c'\ge F-n^{-0{,}10364}$. **Con esto acaba el dictamen del §5 ajeno.**

## 3. Prueba propia de (1)–(2) · Localización del corte fraccionario

Desde aquí $L\ge1000$. Para que $r/n^\alpha$ quede acotado por una constante pequeña, conservo la parte fraccionaria del factorial hasta compararla con el redondeo de las clases. Denoto por $\{t\}$ la parte fraccionaria de $t$ y por $\vartheta(x)$ la suma de $\log p$ sobre los primos $\le x$.

### Cotas de Chebyshev con umbral explícito

Para $\ell(x)=\log(\lfloor x\rfloor!)$ y $x>0$ vale
$$
 |\ell(x)-(x\log x-x)|\le 1+\max(0,\log x).
$$
Para $x\ge1$ se compara con la integral de $\log t$ hasta el suelo, añadiendo para la cota superior el último logaritmo. Entre cero y uno se comprueba directamente. En la combinación clásica
$$
 B(x)=\ell(x)-\ell(x/2)-\ell(x/3)-\ell(x/5)+\ell(x/30)
$$
el coeficiente de $\Lambda(d)$ es $\lfloor z\rfloor-\lfloor z/2\rfloor-\lfloor z/3\rfloor-\lfloor z/5\rfloor+\lfloor z/30\rfloor$ con $z=x/d$. Es periódico de período 30, toma valores cero y uno y vale uno en $[1,6)$. Basta evaluar los 30 enteros de 0 a 29. Luego
$$
 \psi(x)-\psi(x/6)\le B(x)\le\psi(x),\qquad
 |B(x)-\gamma x|\le5(1+\log x)\quad(x\ge1),
$$
donde $\gamma=(\log2)/2+(\log3)/3+(\log5)/5-(\log30)/30$ está entre $0{,}9212$ y $0{,}9214$. Iterando hasta que $x/6^j<1$ se tiene $\psi(x)\le6\gamma x/5+5(1+\log x)^2$. Como $\psi(x)-\vartheta(x)\le\sqrt x\log x$ por agrupación por la base prima, para $x\ge e^{50}$ queda
$$
 A x\le\vartheta(x)\le\psi(x)\le D x,\qquad A=0{,}921,\quad D=1{,}106 . \tag{7}
$$
Todos los restos divididos por $x$ decrecen desde el extremo indicado. Para $\log x\ge440$, sumando por partes desde $\sqrt x$,
$$
 \frac{\pi(x)\log x}{x}
 \le\frac{\log x}{\sqrt x}+D\left(1+\frac4{\log x}\right)
 <\begin{cases}1{,}12&(\log x\ge440),\\1{,}111&(\log x\ge998).\end{cases} \tag{8}
$$
Se han acotado la integral de $\vartheta(t)/(t\log^2t)$ usando $\log t\ge\frac12\log x$ y el tramo inicial por $\sqrt x$.

### Parte fraccionaria y su media

Defino
$$
 U(x)=\sum_{d\le x}\frac{\Lambda(d)}d,\qquad
 V(x)=\frac1x\sum_{d\le x}\Lambda(d)\{x/d\},\qquad
 C=\sum_p\frac{\log p}{p(p-1)} .
$$
En $x\ge e^{100}$,
$$
 U(x)=\log x-1+V(x)+e_1(x),\qquad
 T_0(x)=\log x-1-C+V(x)+e_2(x),\qquad |e_j(x)|<10^{-6}. \tag{9}
$$
En efecto $U-V=\ell(x)/x$. Para $p\le\sqrt x$ la parte de $C$ de las potencias que superan $x$ cuesta a lo sumo $2(\log p)/x$ por base, en total $\le(\log x)/\sqrt x$. Para $p>\sqrt x$ la suma se acota por $2\sum_{j>\sqrt x}j^{-3/2}\le6x^{-1/4}$. Estos dos términos más $(1+\log x)/x$ cumplen el margen. Como $0\le V\le D$, (6) da
$$
 \left| S(X,Z)-\log\frac{\log Z}{\log X}\right|
 \le\frac{1{,}107}{\log X}\qquad(e^{100}\le X<Z). \tag{10}
$$

Necesitamos dos precisiones. Para $x\ge e^{100}$ se cumple $V(x)>0{,}127$. En efecto, para $j=1,2,3$ integro en $0<u<1$ las contribuciones de $x/(j+1)<d\le x/(j+u)$. Cada $d$ de ese tramo tiene parte entera $j$ en $x/d$ y cuenta en longitud $\{x/d\}$ al integrar. Por (7), poniendo $u_j=A(j+1)/D-j\in(0,1)$, se obtiene
$$
 V(x)\ge\sum_{j=1}^3\int_0^{u_j}
 \left(\frac A{j+u}-\frac D{j+1}\right)du
 =\sum_{j=1}^3\left(A\log(1+u_j/j)-\frac{D u_j}{j+1}\right)>0{,}127 . \tag{11}
$$

Por otra parte, para $e^{100}\le X<Z$,
$$
 \int_X^Z\frac{V(t)}{t\log^2t}\,dt
 \le 0{,}424\left(\frac1{\log X}-\frac1{\log Z}\right)
          +\frac2{\log^2 X}. \tag{12}
$$
Para probarlo, $K=\int_1^\infty\{v\}\,dv/v^2$ satisface
$$
 K\le 1+\log500-\sum_{j=1}^{500}1/j+1/500<0{,}424
$$
por integración entre enteros y cota de la cola por $1/500$. En $\int_X^Z V(t)\,dt/t$ hago $v=t/d$ para cada $d$. Los $d\le X$ cuestan a lo sumo $\psi(X)/X$, usando $\int_{X/d}^\infty dv/v^2=d/X$. Los demás cuestan a lo sumo $K(U(Z)-U(X))$. Por (9), la suma es $\le0{,}424\log(Z/X)+2$, pues $D+0{,}424(D+2\cdot10^{-6})<2$. Integrando por partes con $1/\log^2t$ decreciente y la primitiva de $(V(t)-0{,}424)/t$ desde $X$, acotada superiormente por 2 en todo el intervalo, sale (12).

### Comparar con los techos

Con $a_0=\alpha-1{,}12/L>0{,}36$ tenemos $\log(\alpha/a_0)\ge1-a_0/\alpha>1{,}107/(a_0L)$. Por (10) la mezcla uniforme cubre en $a_0$, luego $F>a_0$.

Sea ahora $a_1=\alpha+\log(7/4)/L$, $X=n^{a_1}$. Entonces $0{,}367<a_1<0{,}3685$. De $V(n)$, los primos hasta $X$ y las potencias de orden $\ge2$ cuestan juntos a lo sumo $(X+\sqrt n)L/n<10^{-6}$. Como $\log p\le L$,
$$
 \frac1n\sum_{X<p\le n}\{n/p\}\ge\frac{V(n)-10^{-6}}L .
$$
La suma de los techos dividida por $n$ es, pues, a lo sumo
$$
 S(X,n)+\frac{\pi(n)}n-\frac{V(n)-10^{-6}}L .
$$
Si $p\mid n$ la desigualdad sigue siendo válida, pues se ha usado $\lceil t\rceil\le t+1-\{t\}$. Al insertar (9) en (6) el término $V(n)/L$ se cancela. Para el otro extremo se usa (11) y para la integral (12). Los términos de error en ambos extremos y la integral del error de (9) cuestan juntos a lo sumo $2\cdot10^{-6}/\log X$. Usando $\log(a_1/\alpha)\ge1-\alpha/a_1$, el exceso de esta capacidad sobre uno, multiplicado por $a_1L$, es a lo sumo
$$
 -\log(7/4) + (1{,}111+10^{-6})a_1-0{,}127
       +0{,}424(1-a_1)+\frac2{a_1 L}+2\cdot10^{-6}<0.
$$
Basta usar $a_1<0{,}369$ en $(1{,}111+10^{-6})a_1$ y $a_1>0{,}367$ en los demás términos. Resulta $F\le a_1$. En particular,
$$
 n^{0{,}36}<r\le(7/4)n^\alpha<n^{0{,}3685},\qquad
 (4/7)^3 n^{-\delta}\le R<n^{-0{,}08}. \tag{13}
$$

## 4. Peso máximo con la capacidad anterior al salto

Mantengo **cualquier** certificado (3). Escribo $B_0=3{,}05$. Voy a probar $n\max_i w_i<B_0$. Para todos los primos antiguos $M_p\ge1/p$ por la media de las $p$ clases. Si algún $w_i\ge B_0/n$, también $M_p\ge B_0/n$ para cada primo. Sea $A_p=\lceil n/p\rceil$. Al reinsertar $r$ sí hay cobertura fraccionaria, luego
$$
 -A_r<\sum_{p\in P}(A_p-n M_p).
$$
En la cola $p>n/3$ cobro $B_0$ en cada sumando, y en los demás el precio medio $n/p$. Los techos son a lo sumo dos por encima de $n/2$ y tres hasta $n/2$ en la cola. Como $r<n/3$, la suma anterior es a lo sumo
$$
 (2-B_0)\pi(n)+\pi(n/2)+(B_0-2)\pi(n/3)
 <-0{,}019\, n/L.
$$
En unidades de $n/L$ se usaron $\pi(n)\ge0{,}921\,n/L$ por (7) y las cotas superiores $0{,}557$ y $0{,}372$ para los otros dos recuentos por (8). Esto contradice $A_r\le2n/r<0{,}019\,n/L$. Se ha gastado solo el margen disponible tras descontar los recíprocos de los primos menores de la familia. En particular no se necesita suponer $|P|B_0/n\ge1$ al invocar la parte de la prueba que depende del tope puntual.

## 5. Exceso medio por dos franjas

Fijo una elección entera a corte $F$ y el certificado anterior. Tomo las franjas disjuntas de primos
$$
 S=(r,1{,}21r]\cap\mathbb P,\qquad
 T=(n^{0{,}37},n^{0{,}44}]\cap\mathbb P,\qquad
 h=\lceil n^{0{,}88}\rceil .
$$
Por (13) ambas están en $P$ y $1{,}21r\le n^{0{,}37}$. Escribo $s,t$ para sus cardinales y $m,\beta$ para sus masas recíprocas. De (7), (8) y (10),
$$
 s\ge\frac{(1{,}21 A-D)r}{0{,}37L}>0{,}02\,r/L,\quad
 m\ge\frac s{1{,}21r},\qquad
 \beta\ge\log(44/37)-\frac{1{,}107}{0{,}37L}>0{,}17,\qquad
 t<3n^{0{,}44}/L. \tag{14}
$$

En el espacio de pares $(i,j)$, $i\in I$, $1\le j\le h$, uso la medida $w_i/h$ y escribo $\mathbb E$ para su media. Sean $x,y$ los grados de $S,T$ en $i$ tras sumar $j$ a cada clase y sea
$$
 Z=(x+y-1)_+,\qquad Y=\mathbb E Z .
$$
El mismo traslado afecta a todas las clases. Trabajar con los pares $(i,j)$ evita exigir que varias estimaciones de promedios se cumplan simultáneamente para un $j$ elegido por separado.

Aplicar el recuento en $j$ del §2, ahora por ambos lados y con las dos franjas, da
$$
 \mathbb E[xy]\ge m\beta-st/h\ge0{,}999\,m\beta,\qquad
 \mathbb E[y(y-1)]\le \beta^2+t^2/h,\qquad
 \mathbb E[x(x-1)]\le m^2+s^2/h . \tag{15}
$$
Para el error relativo del primer par se usa $st\le m\beta n^{0{,}81}$. En los dos últimos productos se quitó la diagonal y se mayoró la contribución principal por el cuadrado completo.

Tenemos $m\le\sum_P M_p<1$ y $\mathbb E x<1$ por (3). Para cada $j$, una terna ordenada de primos distintos de $S$ coincide a lo sumo en un sitio de $I$, pues $r^3>n$. El tope de peso del §4 y (15) dan
$$
 \mathbb E x^3\le\frac{3{,}05s^3}n+3(m^2+s^2/h)+1
 <\frac{3{,}051s^3}n. \tag{16}
$$
En efecto $s^2/h\le n^{-0{,}14}$ y $s^3/n\ge0{,}02^3 n^{0{,}08}/L^3>5000$, usando (13)–(14). Para comprobar estas desigualdades en todo el rango basta $L=1000$, pues $e^{0{,}08L}/L^3$ es creciente allí.

**Pagar la diagonal solo en el cruce.** En $\{x>0\}$, $y\le Z$ por integridad y disjunción. Por tanto
$$
 \mathbb E(y^2\mathbf1_{x>0})\le\mathbb E[y(y-1)]+Y,\qquad
 (\mathbb E[xy])^3\le
   (\mathbb E x^3)\,\mathbb E(y^2\mathbf1_{x>0})\,Y . \tag{17}
$$
La segunda desigualdad es Hölder para $x,y^{2/3},y^{1/3}$ restringidos al cruce positivo. Si $Y\le0{,}0313R$, la primera con (15) da $\mathbb E(y^2\mathbf1_{x>0})\le1{,}001\beta^2$, pues $9/L^2+0{,}0313\,n^{-0{,}08}<0{,}001(0{,}17)^2$. Insertando (14)–(16) en (17),
$$
 Y\ge\frac{0{,}999^3\,\beta}{3{,}051\cdot1{,}001\cdot1{,}21^3}\,
               \frac n{r^3}>0{,}0313R .
$$
La contradicción prueba
$$
 \boxed{Y>0{,}0313R.} \tag{18}
$$
El cruce con $\beta>0{,}17$ produce tres factores de $m$ en (17). Su minorante $s/(1{,}21r)$ cancela el $s^3$ de (16).

## 6. Descenso efectivo y huecos

### Cuántos primos pueden entrar

Dar un paso $\kappa R$ en el exponente cuesta una anchura proporcional a $\kappa L R r$ en los módulos. Contar todos los enteros perdería el factor $L$. Pruebo la cota necesaria por la criba cuadrática de Selberg, en la forma elemental de [B-209 §5.1](../cola_exacta/informe.md) con una cota más precisa de los coeficientes.

Sea $J$ un intervalo de $H$ enteros positivos consecutivos, $\ell=\log H\ge250$, $z=\lfloor\sqrt H/\ell\rfloor$. Entonces
$$
 \#\{p\in J:\ p\text{ primo},\ p>z\}\le 2{,}11\,H/\ell . \tag{19}
$$
En efecto, para la función de Möbius $\mu$ y la de Euler $\varphi$, sean
$$
 G=\sum_{d\le z}\frac{\mu^2(d)}{\varphi(d)},\quad
 v_j=\frac{\mu(j)}{\varphi(j)G},\quad
 b_d=d\sum_{\substack{j\le z\\d\mid j}}\mu(j/d)v_j .
$$
Para $d$ libre de cuadrados, la suma de $1/k$ en todos los naturales con radical $d$ vale $\prod_{p\mid d}1/(p-1)=1/\varphi(d)$, incluido $d=1$. Luego $G\ge\sum_{k\le z}1/k\ge\log(z+1)$. Por inversión de divisores $\sum_{d\le z,\ i\mid d} b_d/d=v_i$, ya que $\sum_{i\mid d\mid j}\mu(j/d)=\mathbf1_{j=i}$. Tenemos $b_1=1$ y $b_d=0$ si $d$ tiene factor cuadrado. Para $d$ libre de cuadrados,
$$
 |b_d|=\frac d{\varphi(d)G}
 \sum_{\substack{k\le z/d\\(k,d)=1}}\frac{\mu^2(k)}{\varphi(k)}\le1.
$$
Para ver el último paso, se usa en $G$ la subfamilia de enteros $ek$ con $e\mid d$ y estos $k$. Son distintos porque $e=\gcd(ek,d)$, y $\sum_{e\mid d}1/\varphi(e)=d/\varphi(d)$ por el producto sobre los primos de $d$.

La suma sobre $m\in J$ de $(\sum_{d\le z,\ d\mid m} b_d)^2$ domina el recuento buscado. Al contar los múltiplos de $[d,e]=\operatorname{mcm}(d,e)$ el error total es a lo sumo $z^2$, incluso si un extremo es múltiplo. Dividido por $H$, el término principal es
$$
 \sum_{d,e\le z}\frac{b_d b_e}{[d,e]}=
 \sum_{i\le z}\varphi(i)v_i^2=\frac1G.
$$
Se usó $\gcd(d,e)=\sum_{i\mid d,\ i\mid e}\varphi(i)$, que se obtiene clasificando por máximo común divisor los enteros hasta $\gcd(d,e)$. Así la cuenta es a lo sumo $H/G+z^2$. Como $\log(z+1)\ge\ell/2-\log\ell\ge(1/2-6/250)\ell$ y $z^2\le H/\ell^2$, basta $1/(1/2-6/250)+1/250<2{,}11$. Solo se ha usado una cota superior en un intervalo corto, demostrada para toda posición.

### Aplicación con el primo del extremo

Tomo $0\le\kappa\le0{,}0312/8{,}3<0{,}004$, $c_0=F-\kappa R>0$ y una asignación arbitraria a corte $c_0$. Al pasar de $P$ a $P(c_0)$ se añaden los primos de $(r e^{-\kappa LR},r]$. El intervalo es vacío si $\kappa=0$. Para dar una sola cota incluso con $\kappa$ minúsculo, agrando la franja a los $H$ enteros de $(r-H,r]$ con
$$
 H=\left\lceil(\kappa+10^{-6})LrR\right\rceil .
$$
La inclusión sigue de $1-e^{-x}\le x$ para $x\ge0$. Incluye a $r$ cuando se incorpora. Como $rR=n^{1-2F}>n^{0{,}263}$ por (13),
$$
 \log H\ge0{,}263 L+\log(10^{-6}L)\ge0{,}256L,\qquad
 H\le(\kappa+2\cdot10^{-6})LrR<10^{-5}r.
$$
Se ha usado $\log1000<7$, $10^{-6}LrR>1$ y $R<n^{-0{,}08}$. En particular todos los primos nuevos son mayores que $z$ en (19), ya que $r-H>H$.

Traslado la asignación completa y vuelvo a la medida del §5 con su mismo $w$ y $h$. En cada sitio el nuevo primo $p$ tiene a lo sumo $h/p+1$ traslaciones que lo tocan. Así su carga media es a lo sumo $1/p+1/h<1{,}001/r$, pues $p>r-H$ y $r/h\le n^{-1/2}$. La carga media total añadida $C_{\rm nueva}$ satisface
$$
 C_{\rm nueva}
 \le\frac{1{,}001}{r}\frac{2{,}11H}{\log H}
 <8{,}3(\kappa+2\cdot10^{-6})R . \tag{20}
$$
Esta media de cada clase nueva evita multiplicar el coste de todas ellas por $B_0$. Las clases antiguas tienen juntas precio menor que uno para **cada** traslado por (3).

Sea $g=g(c_0,a)$. El peso medio de los huecos trasladados es a lo sumo $B_0(g+h)/n$ por la inyección del §2. El grado total trasladado es entero y su exceso domina el de $S\cup T$. Por la identidad puntual del §2,
$$
 1-\frac{B_0(g+h)}n+Y\le\mathbb E D_{\rm total}
 <1+C_{\rm nueva}.
$$
Tenemos $B_0 h/n\le 6{,}1 n^{-0{,}12}<10^{-5}R$ porque $3F-1<0{,}1055$ y $6{,}1e^{-14}<10^{-5}$. Por (18) y (20),
$$
 3{,}05\,g/n>(0{,}0313-10^{-5}-8{,}3(\kappa+2\cdot10^{-6}))R
 >(0{,}0312-8{,}3\kappa)R .
$$
La restricción a $P$ de cada elección en $P(c_0)$ es una asignación admitida en §5. Extender arbitrariamente a $P(c_0)$ cualquier elección en un corte superior prueba (2) con todos sus cuantificadores. En $\kappa=0{,}0312/8{,}3$ hay huecos incluso en el extremo incluido. Esto da $E\le F-(0{,}0312/8{,}3)R$ sin suponer que $E$ se alcance. (13) da (1).

Para un descenso $k n^{-\delta}$ de la tabla de §1 se aplica (2) con $\kappa=k n^{-\delta}/R\le k(7/4)^3$. Se obtiene $g(c,a)/n^{1-\delta}>(0{,}0312(4/7)^3-8{,}3k)/3{,}05$. Más generalmente, si $\rho>\delta$ y
$$
 L\ge \max\left(1000,\frac{\log2000}{\rho-\delta}\right),
$$
entonces $n^{-\rho}\le0{,}0005 n^{-\delta}$. La tabla y (1) dan las dos conclusiones de B-236, aun para parámetros $\rho$ que varíen con $n$ sujetos a esta condición. Para $\rho=0{,}10364$, se verifica $(1+0{,}10364-3/\sum_{j=0}^{15}1/j!)\,4\,600\,000>\log2000$.

## 7. Qué recuento mejoraría la potencia

Este apartado es una **implicación condicional** para precisar el siguiente ensayo. Mantengo $L\ge1000$ y tomo $\lambda\ge1$ tal que $U=\lambda R\le10^{-9}/L^3$. Con las franjas y la medida del §5, defino
$$
 \Omega=\{(i,j):\ y>0,\quad (10^5 LU)^{-1}<x\le2\sqrt s\}.
$$
Supóngase que, para algún certificado (3) y **toda** elección de las clases de $S,T$,
$$
 \mathbb E\big[x(x-1)(x-2)\mathbf1_\Omega\big]
       \le \frac{3{,}05}{\lambda}\,\frac{s^3}n . \tag{21}
$$
Entonces se puede reemplazar $R$ por $U$ en (2) y en $F-E\ge(0{,}0312/8{,}3)R$. Basta incluso probar que la suma de las ternas sin peso, en el mismo rango de grados para toda elección en $I$, es $\le s^3/\lambda$. Se aplica a cada asignación trasladada y se usa el §4.

**Prueba.** Si $Y\le0{,}0313U$, la parte de $\mathbb E[xy]$ con $x\le(10^5LU)^{-1}$ es a lo sumo $0{,}0313/(10^5 L)$, pues en el cruce $y\le Z$. Para el otro extremo reproduzco el recorte de [B-218 (1)](../incidencias_altas/informe.md). Con $j$ fijo, si $J$ sitios tienen grado $x>2\sqrt s$ y suman grado $V$, sean $a_p$ sus números de impactos por primo de $S$. Dos sitios distintos comparten a lo sumo dos primos, de modo que
$$
 V^2/s\le\sum_S a_p^2\le V+2J(J-1)\le V+V^2/(2s).
$$
Luego $V\le2s$ y en esos sitios $\sum x^2\le2s^2$. Por el tope de peso, $\mathbb E[x^2\mathbf1_{x>2\sqrt s}]\le 2 B_0s^2/n$. Por (15), $\mathbb E y^2\le\beta^2+t^2/h+1<3$, ya que $\beta<1$ y $\mathbb E y<1$ por (3). Cauchy acota la pérdida alta por $5s/\sqrt n$. Al sumar también el error de redondeo de (15), la pérdida relativa a $m\beta$ es a lo sumo
$$
 n^{-0{,}07}+\frac{0{,}0313\cdot1{,}21}{10^5\cdot0{,}02\cdot0{,}17}
     +36 n^{-0{,}13}<0{,}001 .
$$
Por tanto $\mathbb E[xy\mathbf1_\Omega]\ge0{,}999m\beta$. Por (21) y la identidad cúbica de (16),
$$
 \mathbb E[x^3\mathbf1_\Omega]\le3{,}05\,s^3/(n\lambda)+5
 <3{,}051\,s^3/(n\lambda),
$$
pues $s^3/(n\lambda)\ge 0{,}02^3/(L^3U)\ge8000$. El error de la diagonal en (17) se acota por $9/L^2+0{,}0313U<0{,}001\beta^2$. Aplicar Hölder en $\Omega$ da la contradicción $Y>0{,}0313U$. En §6, usar $H=\lceil(\kappa+10^{-6})LrU\rceil$ conserva la cota inferior de $\log H$ porque $U\ge R$, y $H/r<10^{-5}$ por la cota superior de $U$. El borde se mantiene y (20) tiene ahora $U$ a la derecha. Esto prueba la implicación.

**Límite y prueba de estrés.** Para $\lambda=1$ la hipótesis es automática y $R\le10^{-9}/L^3$. Para entender por qué importa el recorte, en cualquier certificado (3) elijamos un centro $u\in[1,n-h]$ y todas las clases de $S,T$ por $u$. Al sumar en $u$ la media $h^{-1}\sum_{j=1}^h w_{u+j}$ se obtiene al menos $1-B_0 h/n$, pues cada $j$ deja fuera solo $h$ sitios. Para algún centro, el momento factorial **sin el límite superior de grado** es al menos
$$
 s(s-1)(s-2)\frac{1-B_0h/n}{n-h}.
$$
En efecto $x=s$, $y=t>0$ en el centro trasladado, y $s>(10^5LU)^{-1}$ por (14), $U\ge R$ y $r^2<n$. Esto impide ganar un factor que diverja en el momento completo incluso manteniendo el mismo peso que en el último salto.

**Paso siguiente.** Intentar (21) sin peso con $\lambda=1/\sqrt{RL}$, es decir, $\le s^3\sqrt{RL}$ ternas en ese rango, para cada elección. Esta escala cumple $U=\sqrt{R/L}\le10^{-9}/L^3$ porque $L^5e^{-0{,}08L}<10^{-18}$ en $L\ge1000$. Daría una versión efectiva del orden $n^{-\delta/2}/\sqrt L$ por (1). Queda sin probar ese tope. [B-228](../brecha_entera/alcance.md) ya obtiene una separación asintótica de ese orden mediante resultados adicionales. La tasa incondicional de §§3–6 es menor. Ninguna de las cotas inferiores aquí implica que la distancia real tienda a cero, ni reduce $1/e$ en el término principal, ni resuelve las partes I o II.

## 8. Comprobaciones, autoría y relevo

**Registro.** Codex, agente `efectivo`, rama `r20/efectivo`, 26 de diciembre de 2026. Reserva `e9f1566f7624ff81cc663b29dbe9b6a77bb321f2` y copia `1cb4c97415f133f06799a585fc0f0dd187d43e01`. Versiones de estado, prioridad y catálogo 72/10/118. Entre reserva y copia solo se añadió la asignación al catálogo. Sin remoto configurado. Cotejé los diez SHA-256 de la ficha y las 59 entradas de evidencia de los ocho relevos de B-233 a B-236. Los manifiestos de [B-233](../../statement_checks/lectura27/fuentes.sha256) y [B-236](../../statement_checks/lectura27b/fuentes.sha256) reúnen 39 módulos distintos y dos extractos con huellas verificadas. Al comparar con `main` en `9781dc5e95be6511a0d42cffa23e1083a9fa6b7c`, versiones 73/10/119, coinciden la ficha, la reserva y sus fuentes. La decisión sobre B-236 separó expresamente el §5 del dictamen.

**Créditos y lectura.** El enunciado entero viene de Formal Conjectures según [RealBridge](../../../RealBridge.lean). Leí las diez fuentes de la ficha, los informes de B-233 a B-236, los módulos de la alternativa y del paso finito utilizados, y los dictámenes sobre momentos y traslados. Las pruebas necesarias se han reconstruido en este informe. El contraste con [GapProof](../../../GapProof.lean) y [GapResult](../../../GapResult.lean) es de lectura. No he auditado toda la cadena asintótica de módulos ni Mathlib. El estado, las conversaciones, los intentos y las investigaciones auxiliares se consultaron en lo pertinente.

El uso de la capacidad restante tras descontar recíprocos y la propuesta de una segunda banda proceden del orquestador. El cruce mediante Hölder figura sin pesos en [la ronda 6](../../../concentracion/ronda6/redundancia.md) y [B-218 §7](../incidencias_altas/informe.md). Para B-218 la lectura fue parcial, en particular (1) y §7. Para [B-228](../brecha_entera/informe.md) se leyeron las partes pertinentes de §§1–2, 4 y 7 sobre precios, traslados, región de grado múltiple y variantes elementales. Para la criba se consultaron B-209 §5.1 y [B-227 §3.4](../energia_espectral/informe.md). No se invocan las estimaciones de determinantes de esos trabajos, un teorema asintótico de primos ni una hipótesis de cobertura entera. La combinación de factoriales es la clásica de Chebyshev y (19) usa el cuadrado de Selberg con prueba incluida.

**Verificación exacta.** [verificar.py](verificar.py) usa enteros y fracciones, sin depender de datos externos ni del directorio actual. Para $\log x$ con $x\ge1$ extrae potencias de dos hasta $1\le t\le2$. Con $z=(t-1)/(t+1)$ suma $2\sum_{j=0}^{19}z^{2j+1}/(2j+1)$ y acota el resto por $2z^{41}/(41(1-z^2))$ por la serie geométrica integrada. Para $e$ en la ampliación usa el polinomio hasta grado 15 y cola menor que $17/(16\cdot16!)$. En los productos de potencias se usa que $L^a e^{-bL}$ decrece para $L>a/b$, con $a,b>0$. Los controles racionales certifican los redondeos y márgenes numéricos. La deducción para todos los $n$ es la prueba escrita.

* Se verifican el período de los coeficientes del factorial, los límites en (7)–(14), los márgenes de los momentos, la conversión al descenso y los parámetros del §7. En la criba se reconstruyen los pesos para $1\le z\le32$ y se contrasta la suma de cuadrados, con su error, en tres intervalos por $z$.
* El ensayo de $n=5$ usa las clases $1\bmod2,2\bmod3,4\bmod5$. En $n^c=19/10$ cubren y al pasar a $n^d=2$ quedan los huecos $1,3$. Quitar $n^{-c}$ en (5) daría $2\le10/19$. Sumar uno a las tres clases deja el hueco 1, lo cual exige vigilar el borde.
* Para $n=6$ se usan $S=\{2\}$, $T=\{3\}$ y seis traslaciones. Para $n=20$ se usan $S=\{5,7,11\}$, $T=\{13,17,19\}$, se añade 3 y se toman 257 traslaciones. En ambos casos se prueban los residuos cero y uno por primo con representantes aumentados, pesos uniformes y proporcionales a $20+(i\bmod 3)$. Se exige (3) en las familias de prueba. En el primer caso, con peso uniforme, $y(y-1)=0$ siempre pero $\mathbb E[y^2\mathbf1_{x>0}]=1/6$. La mutación suprime $Y$ en la primera desigualdad de (17) y queda refutada. En $n=1000$ se prueban además dos centros de grado 9 entre 16 primos con los primos 13 y 17 compartidos, y se contrasta el recorte de (21) para 257 traslaciones. Son ensayos de las identidades finitas, fuera del rango de la conclusión numérica.

Desde la raíz, con Python 3.12.14, se ejecutaron los dos programas en las cuatro modalidades siguientes, y se repitieron las cuatro del propio desde `docs/` con ruta absoluta.

~~~sh
for programa in research/statement_checks/lectura27b/anexo.py research/packets/efectivo/verificar.py
do
  python3 -B "$programa"
  python3 -B "$programa" --self-test
  python3 -B -O "$programa"
  python3 -B -O "$programa" --self-test
done
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings research/packets/efectivo/verificar.py
git diff --check
python3 tools/check_public.py
~~~

El anexo del ensayo previo reprodujo 494 asignaciones, 14 622 cambios de corte, 32 770 traslaciones y 52 088 balances con código 0. La omisión del primo del extremo en $n=3$ produjo `VIOLATION` y código 10. En el control propio las dos salidas, con códigos 0 y 10 respectivamente, fueron idénticas con y sin optimización y en ambos directorios.

~~~text
CONTROL_OK intervalos 96 casos 264 traslados 65840 dos_centros 257 log_n_min 1000 ejemplo 4600000
VIOLATION: diagonal en el apoyo, n = 6 1/6 > 0
~~~

La inspección estricta del programa dio cero errores y cero avisos. Pasaron `git diff --check` y `python3 tools/check_public.py` con 2 295 archivos, 436 módulos, 233 lemas y objetivos, 98 investigaciones y cuatro reservas en la copia. También se compararon ambos archivos nuevos contra `/dev/null` con `git diff --no-index --check`, sin diagnósticos y con código 1 por diferencia. No se generaron recibos ni se modificaron las fuentes, el estado o los relevos del catálogo.

### Huellas SHA-256

| Ruta relativa a la raíz | SHA-256 |
|---|---|
| `research/statement_checks/lectura27b/revision.md` | `3ba5a3ae88d93af02d584413c17a81a4a416b7a1f038f1857d2997474772f2cc` |
| `research/statement_checks/lectura27b/anexo.py` | `83389af984a7c2a90b13330104aace4eb6dda9154d66bb18bd12ca4ad3a85d4a` |
| `research/packets/brecha_lean/informe.md` | `b111a5f54a183fe01a977332e7db4474ec0261d3c0a5ea7f2d4ec8c79b15ca40` |
| `GapFinite.lean` | `abf41d7c60623ef4ee422078e8ea71e26e377f2972cce0f94ee69c4290e4a1c0` |
| `GapBudget.lean` | `96e3c49fb20315bc2bdc78ee91200442e575e3b4d7c691e1df3cdd4ab142c4a5` |
| `GapPrices.lean` | `a7bc4b9550f2472de02001146e9ab18368cc20a50dead7e5221fa71239a43df5` |
| `GapShift.lean` | `b8ad6f639f8244a0e2cbc825367d56dce53dae6dc68ef29a8966133ce2fc9568` |
| `GapUniform.lean` | `1088cc4b02f81fce0a82998d2c9728487393f3201769db506afdb47e44e1a253` |
| `DualCut.lean` | `a530e0d8b8c7fcb81b8fa8af2991b6677247731a22b9469a3821a38563630b57` |
| `research/packets/brecha_entera/alcance.md` | `9302eaba012ea6bde7c2f29eb5bf404c852864096bf27af34ea5897fbc45eea0` |
| `GapMoment.lean` | `9ab1f31d3f410e92f85a9eca9677a746c81daa5d454ed44682d4253a1da43884` |
| `GapTranslate.lean` | `d5e82a1637725aa014d849b97e5565b0e39faf4f142fbf92c36b068b43b42d4d` |
| `GapRepetitions.lean` | `a45e2dc2b43e8d93d6e8e2deb3b42860a8718c69337a421d2d043ba524225f23` |
| `GapHoles.lean` | `fbe68f3b650632a0d6e7c519569e104c9d771b15e20e07c8770a5bc2015c2e7d` |
| `research/statement_checks/lectura27/fuentes.sha256` | `a6bb3575d2261faa4ddb920439b987344d9c6827095ad5455362921a06c25c19` |
| `research/statement_checks/lectura27b/fuentes.sha256` | `a2e1f9474a402a18b53d22c59614639fad125d942154abf17f756af959730673` |
| `research/packets/dual_lean/informe.md` | `95cefed36a64865ecdf416d0b74637a8b6b3f1ff447468811ec8e3db0e8d2c24` |
| `research/packets/momento_ponderado/informe.md` | `7f7e0e8629cce645b9e786bac5439d0c1b91d9588f6cd16b7225b5129f585bbb` |
| `research/packets/media_traslados/informe.md` | `734bcfe39ecf3140da5f4d35955de13d3eca2e5d4c8768ec1eabbea855196eb5` |
| `research/reviews/lectura_momento/informe.md` | `5118f0230eda259fc3e528c5a18c9c4b3a2f79a3b9f6072d96b8a78f88dfdf8d` |
| `research/reviews/lectura_giro/informe.md` | `f60bc7fa292992726b8146e6edc6e1a5377ec73b5340e08b6b3f32c52761f95b` |
| `concentracion/ronda6/redundancia.md` | `8d17eb27073565a3ee279f59410103e0ce85b8a037a08480b191cfd17683adbc` |
| `research/packets/brecha_entera/informe.md` | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| `research/packets/incidencias_altas/informe.md` | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| `research/packets/cola_exacta/informe.md` | `9eb173ed8aff02377de9fab0a9b172ccdf566a3652ab17b5a7a5cf41ff2d629b` |
| `research/packets/energia_espectral/informe.md` | `8d28340b3f9d4c1fe9a4a9799368034782ec1a564a18ab371f1c9b944b4a3b03` |
| `research/packets/efectivo/verificar.py` | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
