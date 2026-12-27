# B-241 · Dictamen sobre el recuento por curvatura y la brecha efectiva

27 de diciembre de 2026 UTC. Codex, revisión independiente de `lectura_curvatura`. El orquestador es el autor del [informe](../../packets/curvatura/informe.md) y su [control](../../packets/curvatura/verificar.py). Las ecuaciones sin prefijo se refieren a ese informe.

**Pregunta fijada al inicio.** Para cada entero $n$ con $L=\log n\ge1000$ y el primo $P=n^F$ del salto fraccionario, ¿vale (4) con constante 8 sobre $[1,n]$ para toda elección de una clase por primo de $(P,1{,}21P]$? ¿Basta en el §7 de [B-240](../../packets/efectivo/informe.md) para deducir (1) con el mismo $P$ y todas las clases libres del problema 688? Mi primer ensayo fue reconstruir la caja de coeficientes del múltiplo y buscar un menor que perdiera divisibilidad al bajar el grado o al coincidir factores módulo un primo. Un coste superlineal en el grado de la componente, una suma injustificada de valoraciones o un cambio de corte en la aplicación invalidaría el paso correspondiente. El criterio de cierre exige localizar el primer fallo o reconstruir ambas implicaciones con constantes y extremos comprobados.

## Dictamen

**Favorable para (4), (10) y (1) con las hipótesis del informe.** No encontré un paso inválido en la prueba escrita. Es decisivo que el recorte superior de (4) se haga antes de contar las marcas y que la distribución dual permanezca fija en todas las traslaciones. El control de autor incluye 540 reducciones idénticamente nulas en un barrido de 8.046 fórmulas. Preciso su cobertura en §7 y doy una falsación con una cónica primitiva de reducción no nula.

| Afirmación de B-241 | Resultado de la revisión |
|---|---|
| (2), (3) y preparación de (4) | Válidas desde $L=1000$. Se cuenta el representante positivo de cada par. Las ternas son ordenadas. |
| §3.1 y (6) | Válidos para factores primitivos irreducibles sobre $\mathbb Q$. Importan el umbral estricto de $32d^2$ puntos y el tope de grado $32d$ del múltiplo. |
| §3.3 y (7) | Válidos. El coste $<19d$ se paga una vez por fila asignada a un factor de grado $d\ge2$, fuera de los ceros de $\mathcal K_G$. Se trata aparte la igualdad en las rectas. |
| (8) y (9) | Válidas para cada grupo completo con las marcas permitidas. Las bases se adaptan por separado y la expansión se hace en las columnas originales. |
| (4) | Válida para todas las elecciones enteras, aun con huecos arbitrarios. Las filas sin agrupar aportan menos de $0{,}01B$ en la media sobre todas las filas. |
| B-240 (21) y (10) | Válidas con $\lambda=0{,}0175/\sqrt{RL}$, para cada distribución admisible. La desigualdad entre supremos en (10) es débil. |
| (1), factibilidad y potencias puras | Válidas con signos estrictos en la separación y los huecos. El extremo $F$ queda excluido de la factibilidad fraccionaria. |
| §7, controles y comparación | Reproducidos. La constante $0{,}09520$ de B-228 conserva su umbral no especificado. El umbral de B-241 pertenece a la prueba escrita. |

## 1. Familia y recuento en filas

En $I=[1,n]\cap\mathbb Z$ hay una clase por cada primo $n^c<p\le n$. La relajación reparte una unidad por primo y pide carga al menos uno en cada posición. Escribo $E,F$ para los respectivos supremos de cortes positivos factibles, cero en vacío, y $g(c,a)$ para el número de huecos de la elección entera $a$. Uso $L=\log n$ natural, $\alpha=1/e$, $\delta=(3\alpha-1)/2$ y $\sigma=n^{-\delta}/\sqrt L$.

Mantengo $P=n^F$, $R=n/P^3$, $S=(P,1{,}21P]\cap\mathbb P$, $s=|S|$, $K=\lceil n/P^2\rceil$ y $B=\sqrt{sK}$. En §5 reconstruyo la entrada aritmética para este mismo $P$. Da (2) y $s>0{,}02P/L$. El intervalo tiene menos de $P$ enteros, pues $P>e^{360}$. De $P<n^{0{,}3685}$ resulta $n/P^2>n^{0{,}263}$, así que el techo cuesta un factor menor que $1{,}001$. También
$$
 \frac Ks < 50{,}05\,L R < 50{,}05\,L e^{-0{,}08L}<10^{-28}.
$$
La última función decrece desde 1000. Por tanto $B/s=K/B<10^{-14}$ y $B\ge\sqrt K>e^{131}>10^{50}$. Se obtiene (3).

Cada pareja no ordenada $e=\{p,q\}$ da un producto distinto $M=pq$ y por el resto chino un $z\in[1,M]$ único, incluido $z=M$ para la clase cero. Si $i$ pertenece a la intersección, $t=\lfloor(i-1)/M\rfloor$ da $i=z+tM$ y $0\le t<K$. Además $M,z\le1{,}21^2P^2<P^{2{,}002}$ por $2\log(1{,}21)<0{,}4<0{,}002\log P$. Sea $x(i)$ el grado en $S$. En los sitios $x(i)\le 2\sqrt s$ marcamos la fila con cada tercero $r\in S\setminus e$ incidente. Como $pqr>P^3>n$, en una fila un mismo $r$ no puede marcar dos sitios. En particular para cada $r$ son disjuntos sus grupos de filas con etiquetas $(r,t)$ distintas. En el punto $(M,z)$ tenemos $Y+tX-a_r\equiv0\bmod r$, con $a_r$ propio de $r$.

Hay $N=\binom s2$ filas y $sK=B^2$ etiquetas disponibles. El número de marcas en cada sitio retenido es $\binom{x(i)}2(x(i)-2)$. Al multiplicar por dos recuperamos exactamente $x(i)(x(i)-1)(x(i)-2)$. De ahí que una media global de a lo sumo $8B$ marcas por fila implique (4), usando $2N=s(s-1)<s^2$.

## 2. Intersecciones, altura y curvatura

### 2.1. Rango y altura del múltiplo

Para dos polinomios racionales coprimos de grados positivos $d,k$ basta descartar $dk+1$ ceros racionales distintos. Al poner $X=X'-bY'$, $Y=Y'$, se evitan las finitas pendientes enteras que colapsan dos abscisas o anulan una de las formas principales en $(-b,1)$. Los coeficientes principales en $Y'$ son constantes no nulas. Sobre $\mathbb Q(X')$ la coprimalidad se mantiene por Gauss. La aplicación $(A,C)\mapsto Af+Cg$, con grados en $Y'$ menores que $k,d$ respectivamente, es inyectiva porque $Af=-Cg$ obliga a $g\mid A$ y por tanto $A=C=0$. En la matriz de Sylvester cada columna de $(Y')^j f$ y fila de grado $i$ usa como máximo $d+j-i$ grados de $X'$ cuando no se anula la entrada. Para $g$ se cambia $d$ por $k$. El grado de cada producto del determinante está acotado por
$$
 2dk+\binom k2+\binom d2-\binom{k+d}2=dk .
$$
El determinante no nulo desaparecería en todas las abscisas distintas porque la imagen especializada se anula en la raíz común. Esto es imposible. Una constante no nula no tiene puntos que contar.

Sea $G$ irreducible sobre $\mathbb Q$, primitivo entero de grado $d$. Pongo $H(j)=\binom{j+2}2$ para $j\ge0$, cero en otro caso. Los múltiplos de $G$ hasta grado $l$ forman un espacio de dimensión $H(l-d)$. El rango de evaluación en los puntos asignados a $G$ es a lo sumo $h_d(l)=H(l)-H(l-d)$. Si es menor, una relación no divisible por $G$ deja a lo sumo $dl$ puntos por el párrafo anterior. No interviene una hipótesis de irreducibilidad absoluta.

Supónganse ahora $2\le d\le P$ y más de $32d^2$ puntos asignados. Con $l=32d$, $J=H(l)$ y rango $m$,
$$
 \frac m{J-m}\le\frac{H(32d)}{H(31d)}-1\le\frac{63}{961}.
$$
En efecto $2(1024H(31d)-961H(32d))$ tiene coeficientes no negativos. Tómense solo $m$ filas independientes para la caja $[0,T]^J\cap\mathbb Z^J$, $T=\lfloor P^{4{,}21d}\rfloor$. Hay a lo sumo
$$
 (2JTP^{2{,}002l}+1)^m\le (3JP^{2{,}002l})^m(T+1)^m
$$
salidas. Como $3J\le1800d^2\le2^{15d/2}\le P^{0{,}02d}$ y
$$
 (2{,}002\cdot32+0{,}02)\frac{63}{961}
 =\frac{1009323}{240250}<4{,}21,
$$
la cantidad anterior es estrictamente menor que $(T+1)^J$, incluso si $P^{4{,}21d}$ fuese entero. La diferencia de dos entradas con igual imagen da $A\ne0$, de grado $\le l$ y altura $\le T$. Desaparece en toda la lista por dependencia de las filas. Si $G$ no lo dividiera quedarían a lo sumo $dl=32d^2$ ceros comunes. Así $A=GC$ y $C$ es entero por primitividad. El menor usado para extraer filas independientes no interviene en la altura.

### 2.2. Altura del factor

Hay que pagar el paso de $A$ a $G$. Incluso $G=Y-(X+1)^2$ y $C=X-1$ dan alturas respectivas $2$ y $1$ para $G$ y $A$. Para $f=c\prod(Z-a)$ tomo $M(f)=|c|\prod\max(1,|a|)$ y $M(0)=0$. Es multiplicativa y $|[Z^i]f|\le 2^{\deg f}M(f)$ por las sumas simétricas. En el círculo, reemplazar cada $Z-a$ exterior por $|a|(Z-1/\bar a)$ conserva el módulo y deja coeficiente principal de módulo $M(f)$. La media sobre más raíces de la unidad que el grado, multiplicando por la fase inversa, recupera ese coeficiente. Luego $M(f)\le\max_{|z|=1}|f(z)|$.

Escríbanse $G_i,C_j$ los coeficientes en $Y$. Para $|z|=1$ la suma de grados en $Y$ de las especializaciones no nulas es $\le l$, así que
$$
 |G_i(z) C_j(z)|\le 2^l M(A(z,\cdot))\le 2^l JT .
$$
Si una especialización es cero, el lado izquierdo también. Fijado un $C_j\ne0$, su medida en $X$ es al menos uno por integridad del principal. Aplicar de nuevo las cotas, ahora en $X$, da $M(G_i)\le M(G_i C_j)\le2^l JT$ y $\|G\|_\infty\le 2^{33d}JT$. El exponente por grado en base $P$ es a lo sumo
$$
 4{,}21+0{,}02+\frac{33\cdot0{,}694}{360}
 =\frac{257617}{60000}<4{,}30 .
$$
Esto prueba (6) para todos esos grados simultáneamente.

### 2.3. Componente modular y singularidades

En característica cero $G_Y\ne0$, pues una ecuación irreducible de grado al menos dos solo en $X$ carecería de abscisas racionales. A lo sumo $d(d-1)$ puntos asignados anulan $G_Y$. En uno de los demás hay una gráfica local $Y=f(X)$, con $f'=-G_X/G_Y$. Dos derivaciones de $G(X,f(X))=0$ dan
$$
 -G_Y^3 f''=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}=\mathcal K_G .
$$
Si $G\mid\mathcal K_G$, la gráfica tendría segunda derivada nula en un intervalo. Su recta tiene punto y pendiente racionales. La sustitución en $G$ se anularía en todo el intervalo, dando un factor lineal racional. La contradicción prueba la no divisibilidad. El grado de $\mathcal K_G$ es a lo sumo $3d-4$, de modo que se retiran a lo sumo $d(3d-4)\le3d^2$ puntos, incluidas todas las singularidades.

Para los demás, cada derivada necesaria en $v=(M,z)$ está acotada por
$$
 H(d)d^2 P^{(4{,}30+2{,}002)d}\le16^d P^{6{,}302d}<P^{6{,}31d}
$$
por $\log16/360<0{,}008$. Sale $0<|\mathcal K_G(v)|\le4P^{18{,}93d}<P^{19d}$.

Si la reducción contiene $T=Y+tX-a_r$, escribo $\bar G=TQ$. En $v$ las dos derivadas primeras son $(tQ,Q)$ y $(\partial_X-t\partial_Y)^2(TQ)$ es múltiplo de $T$ porque la primera derivada de $T$ en esa dirección es cero. Por tanto
$$
 \mathcal K_G(v)\equiv Q(v)^2(\partial_X-t\partial_Y)^2\bar G(v)\equiv0\pmod r .
$$
No se divide por $Q(v)$ ni se exige que el grado afín se conserve. Esto incluye $T^2\mid\bar G$, otros factores repetidos y singularidades de la reducción. La primitividad garantiza $\bar G\ne0$. El producto de los primos retirados divide un solo entero no nulo. Cada primo excede $P$ y aparece a lo sumo una vez en la fila, así que se retiran menos de $19d$ marcas en total. No se afirma la implicación recíproca.

### 2.4. Rectas

Con dos puntos distintos para $AX+CY+E=0$, el producto vectorial primitivo da $|C|\le P^{2{,}002}$ y $|E|\le2P^{4{,}004}$. Si $r\mid C$ la reducción no nula no admite el factor $T$ por el coeficiente de $Y$. Esto cubre las verticales. En cualquier incidencia retirada, $E\equiv-Ca_r$ y por tanto $r\mid Ci+E$ en el sitio real $i=z+tM$. Como $n<P^{25/9}$, el módulo de ese entero es menor que $3P^{4{,}8}<P^5$. Fuera de cero bastan cinco marcas por término. Para $C\ne0$ la igualdad $Ci+E=0$ puede ocurrir en un único término y allí el recorte limita el coste a $2\sqrt s$. La pérdida por fila dividida por $B$ es a lo sumo $5B/s+2/\sqrt K<0{,}01$. Con clases centradas en un entero común se entiende por qué no cabe tratar cero como un entero de pocos divisores.

## 3. Valoración de los menores

El [antecedente de pendientes, §2](../../../concentracion/ronda5/pendientes.md) agrupa varias rectas en un producto. [B-104, §2](../../packets/recortefila/informe.md) introduce la filtración en el cociente. [B-218, §2](../../packets/incidencias_altas/informe.md) y su [revisión, §2](../lectura_incidencias/informe.md) explican la separación por pendiente. La siguiente deducción usa solo álgebra finita y admite grado $d$ creciente.

Para un grupo de filas de rango completo en grado $l$, elijo $J$ columnas monomiales con determinante entero $\Delta\ne0$. Trabajo con todas las formas homogéneas de grado $l$ en $X,Y,Z$, evaluadas en $(M,z,1)$. Fijados $r,t$, sea $v$ el número de filas con esa marca permitida, $T=Y+tX-a_r Z$.

1. En el plano la dimensión en grado $k$ es $H(k)$. En la curva es $h_d(k)$ también sobre $\mathbb F_r$, porque el homogeneizado primitivo $G^h$ se reduce a una forma no nula de grado $d$. La caída del grado afín puede introducir un factor $Z$. La divisibilidad por $T$ daría la divisibilidad afín al poner $Z=1$, ya excluida.
2. En la curva, de $\bar G^h\mid T^j A$ se deduce $\bar G^h\mid A$ por factorización única, con todas las multiplicidades. Así multiplicar por $T^j$ es inyectivo en el cociente. La imagen en grado $l$ tiene dimensión $h_d(l-j)$, o $H(l-j)$ en el plano. Son subespacios encajados. Las dimensiones perdidas en un paso son como máximo $D=d$ o $D=l+1$, respectivamente, incluso al pasar por el grado cero.
3. En cada nivel $j$, una base del complemento del nivel siguiente puede levantarse con columnas enteras divisibles por $T^j$. Para completar en el espacio entero de todas las formas se añaden los productos del **original** $G^h$ por monomios de grado $l-d$ en el caso de la curva. El cambio cuadrado tiene determinante unidad en $\mathbb Z_{(r)}$. Las columnas añadidas se anulan exactamente al evaluar. Las del nivel $j$ tienen en las $v$ filas entradas divisibles por $r^j$.
4. Cada menor de orden $v$ en esas filas, expresado por Cauchy–Binet con el cambio inverso, es combinación con coeficientes en $\mathbb Z_{(r)}$ de menores adaptados. En un término no nulo aparecen $v$ columnas útiles distintas y a lo sumo $D$ por nivel. Para $v=qD+a$, $0\le a<D$, el exponente garantizado es al menos
$$
 f_D(v)=\sum_{j=0}^{v-1}\lfloor j/D\rfloor
 =D\binom q2+qa
 =\frac{v^2}{2D}-\frac v2+\frac{a(D-a)}{2D}.
$$
Esto evita exigir que las columnas elegidas sobre $\mathbb Q$ sigan dando base en el cociente reducido.

Para cada $r$ expando el determinante original por los grupos disjuntos de filas y las filas sin marca de ese primo. Cada producto de la expansión de Laplace contiene un menor de cada grupo. Así $\nu_r(\Delta)\ge\sum_t f_D(v_{r,t})$ aunque las bases usadas para demostrarlo sean distintas. Al pasar al logaritmo en base $P$ puedo quitar primero los factores $\log_P r>1$ porque $f_D\ge0$. Después retiro el residuo $a(D-a)/(2D)$. Este orden justifica (8) incluso para $0<v<D$. Con $m=J^{-1}\sum_{r,t}v_{r,t}$ y las $B^2$ etiquetas,
$$
 \log_P|\Delta|\ge\frac{m^2J^2}{2DB^2}-\frac{mJ}{2},
 \qquad
 \left(\frac mB\right)^2\le
 \frac{2D}{J}\frac{\log_P|\Delta|}{J}+\frac DJ\,m .
$$
Queda reconstruida (9).

## 4. Grupos completos y filas sueltas

Tomo $l_0=\lfloor0{,}29 B\rfloor$ y $l_1=\lceil100B\rceil$. Por (3), $10^4\le l_0<l_1<P$. Como $P$ es entero, $H(l_i)\le P(P+1)/2\le P^2$, y $\log_P(J!)\le2J$ para cualquier grupo.

* En el plano, la suma de grados afines es $\sum_{j=0}^{l_0}j(j+1)=2l_0J/3$. La expansión del determinante da $\log_P|\Delta|/J\le2+2{,}002\cdot2l_0/3<1{,}34l_0$. Con $D/J=2/(l_0+2)$ y $l_0+2>0{,}29 B$, (9) da para $z=m/B$ la cota $z^2\le5{,}36+2z/0{,}29$. La diferencia de izquierda menos derecha es creciente desde $7{,}7$ y allí vale $2397/2900>0$.
* Sobre $G$ de grado $d\le l_0$, $\log_P|\Delta|/J\le2+2{,}002l_1<2{,}01 l_1$ y $D/J=1/(l_1+(3-d)/2)\le1/(99B)$. Como $l_1\le101 B$, sale $z^2\le(4{,}02\cdot101+z)/99$. La diferencia es creciente desde $2{,}1$ y allí vale $949/3300>0$. Al devolver las marcas excepcionales, la media es menor que $(2{,}1+19\cdot0{,}29)B=7{,}61B$ para $d\ge2$ y menor que $2{,}11B$ para rectas.

Se extraen grupos completos en el plano hasta que el rango sea insuficiente. Si quedan puntos hay una relación racional no nula y no constante. De sus factores irreducibles primitivos distintos se obtiene una asignación de cada punto a un solo factor, con $\sum_G d\le l_0$. Se separan las componentes con $\le32d^2$ puntos asignados. En las no lineales restantes se aplica (6) **antes** de apartar las a lo sumo $3d^2$ filas de curvatura nula. El coste de las malas rectas por fila ya se ha incluido en las medias. Se extraen grupos completos en el cociente en grado $l_1$ hasta que falte rango. La cuenta de §2.1 deja entonces $\le dl_1$ filas en ese factor. No se repite el cálculo de la altura con los restos.

El total de filas sin grupo es a lo sumo
$$
 35\sum_G d^2+l_1\sum_Gd\le(35\cdot0{,}29^2+101\cdot0{,}29)B^2
 =32{,}2335B^2<33B^2.
$$
Con $\le s$ marcas por fila y $N\ge s^2/3$, su aportación a la media es $\le99B^2/s<0{,}01B$. Por tanto la media global es menor que $7{,}71B<8B$. La identidad de §1 prueba
$$
 \sum_{i\in I,\ x(i)\le 2\sqrt s}x(i)(x(i)-1)(x(i)-2)\le8s^2B .
$$
El control funciona en la ventana de (2), incluso si $F<1/e$. No se importa el dominio asintótico $u\ge1/e$ de B-218, ni su cota por arcos, ni su estimación para etiquetas mixtas.

## 5. Reconstrucción de las entradas de B-240

La letra $r$ del salto en B-240 designa aquí $P=n^F$, mientras que su conjunto de primos antiguos es $\mathcal P=(P,n]\cap\mathbb P$. Para impedir circularidad compruebo la localización de $F$ antes de requerir un certificado en el salto.

### 5.1. Localización a tamaño finito

Sigo [B-240, §§2–3](../../packets/efectivo/informe.md) con $L\ge1000$. Sean $\Lambda$ la función de von Mangoldt, $\psi(x)=\sum_{d\le x}\Lambda(d)$, $\vartheta(x)=\sum_{p\le x}\log p$, $\ell(x)=\log(\lfloor x\rfloor!)$. La integral de $\log t$ hasta el suelo, y el último logaritmo para la cota superior, dejan
$|\ell(x)-x\log x+x|\le1+\max(0,\log x)$, también para $0<x<1$ directamente. En
$$
 \ell(x)-\ell(x/2)-\ell(x/3)-\ell(x/5)+\ell(x/30)
$$
el peso de $\Lambda(d)$ es la misma combinación de suelos en $x/d$. Tiene período 30, valores cero o uno y valor uno en $[1,6)$. La combinación es $\gamma x$ con error $\le5(1+\log x)$ para $x\ge1$, donde
$30\gamma=\log(2^{15}3^{10}5^6/30)$ y $0{,}9212<\gamma<0{,}9214$. Está entre $\psi(x)-\psi(x/6)$ y $\psi(x)$. Iterar la cota superior para $\psi$ cuesta a lo sumo $5(1+\log x)^2$ además de $6\gamma x/5$. Para la inferior de $\vartheta$ se descuenta $\psi(x)-\vartheta(x)\le\sqrt x\log x$ por agrupación de las potencias de cada base. Con $A=0{,}921$, $D=1{,}106$,
$$
 Ax\le\vartheta(x)\le\psi(x)\le Dx\qquad(\log x\ge50).
$$
El cociente de cada error por $x$ decrece desde ese umbral. Por sumación parcial desde $\sqrt x$, $\pi(x)\log x/x\le(\log x)/\sqrt x+D(1+4/\log x)$, menor que $1{,}12$ para $\log x\ge440$ y que $1{,}111$ para $\log x\ge998$.

Escribo $U_0(x)=\sum_{d\le x}\Lambda(d)/d$, $V(x)=x^{-1}\sum_{d\le x}\Lambda(d)\{x/d\}$ y $T_0(x)=\sum_{p\le x}\log(p)/p$. Como $U_0-V=\ell(x)/x$, para $\log x\ge100$
$$
 U_0=\log x-1+V+e_1,\qquad
 T_0=\log x-1-C+V+e_2,\qquad
 C=\sum_p\frac{\log p}{p(p-1)},\quad |e_i|<10^{-6}.
$$
Para $e_2$ se añade la cola de potencias, a lo sumo $\log(x)/\sqrt x$ por las bases hasta $\sqrt x$ y $6x^{-1/4}$ para las demás, con $\log j\le\sqrt j$ y comparación integral. El error factorial es $\le(1+\log x)/x$. En
$$
 \sum_{X<p\le Z}1/p=\frac{T_0(Z)}{\log Z}-\frac{T_0(X)}{\log X}
       +\int_X^Z\frac{T_0(t)}{t\log^2t}\,dt
$$
las constantes se cancelan. Como $0\le V\le D$, el error sobre $\log(\log Z/\log X)$ es $\le1{,}107/\log X$ para $\log X\ge100$. Los extremos respetan la izquierda abierta.

Para el extremo superior de $F$ se necesita más precisión. Al integrar en $u\in(0,1)$ las condiciones $x/(j+1)<d\le x/(j+u)$ se recupera $\{x/d\}$ para los $d$ con parte entera $j$. Para $j=1,2,3$ integro la minoración positiva $A/(j+u)-D/(j+1)$ hasta $u=A(j+1)/D-j\in(0,1)$. El resultado conjunto es
$$
 V(x)\ge A\log(4(A/D)^3)-\sum_{j=1}^3(A-Dj/(j+1))>0{,}1278 .
$$
Por otra parte $\int_1^\infty\{v\}\,dv/v^2\le 1+\log500-\sum_{j=1}^{499}1/j<0{,}424$. En $\int_X^Z V(t)\,dt/t$ la sustitución $t=dv$ cobra a los $d\le X$ como máximo $\psi(X)/X$ y a los demás $0{,}424(U_0(Z)-U_0(X))$. La suma es $\le0{,}424\log(Z/X)+2$, uniformemente en el extremo $Z$. Integrando por partes contra la función decreciente $1/\log^2t$, el error superior de la primitiva aporta a lo sumo $2/\log^2X$. Se deduce B-240 (12).

Con $a_0=\alpha-1{,}12/L>0{,}36$, la desigualdad
$\log(\alpha/a_0)\ge1-a_0/\alpha>1{,}107/(a_0L)$ da una carga uniforme superior a uno. La familia permanece constante en un intervalo a la derecha, de modo que $F>a_0$. Con $a_1=\alpha+\log(7/4)/L$, $X=n^{a_1}$, se tiene $0{,}367<a_1<0{,}3685$. Las potencias superiores y los primos $\le X$ cuestan en $V(n)$ a lo sumo $(\sqrt n+X)L/n<10^{-6}$. Al sumar $\lceil n/p\rceil\le n/p+1-\{n/p\}$ en $(X,n]$, la suma de las partes fraccionarias dividida por $n$ es al menos $(V(n)-10^{-6})/L$. Cancela el término $V(n)/L$ de la fórmula de sumación parcial. Con $\log(a_1/\alpha)\ge1-\alpha/a_1$, el exceso de la capacidad normalizada sobre uno, multiplicado por $a_1 L$, queda acotado por
$$
 -0{,}55961+(1{,}111+10^{-6})0{,}369-0{,}127
    +0{,}424\cdot0{,}633+2/367+2\cdot10^{-6}<-0{,}0028 .
$$
Se excluye la factibilidad en $a_1$ porque la suma de los techos debe ser al menos $n$ aun para mezclas. Se sigue $F\le a_1$, de donde
$$
 n^{0{,}36}<P\le (7/4)n^\alpha<n^{0{,}3685},\qquad
 (4/7)^3 n^{1-3\alpha}\le R<n^{-0{,}08}.
$$

### 5.2. Un solo certificado, el primo de frontera y las franjas

Por monotonía, todo corte positivo inferior a $F$ admite la mezcla. La continuidad local por la derecha de la familia finita prueba que $F$ falla y que $P$ es primo. Al reinsertarlo se obtiene una familia fraccionariamente factible. En $\mathcal P$, el compacto convexo de cargas y $[1,\infty)^I$ son disjuntos. De un par de puntos de distancia mínima $u,v$ resulta el funcional $v-u$ con salto $\|v-u\|^2$ por variación en segmentos. El mínimo sobre el ortante implica que sus coordenadas son no negativas. La normalización por la suma da $w_i\ge0$, $\sum w_i=1$ y
$$
 M_p=\max_{a\bmod p}\sum_{i\equiv a\bmod p} w_i,\qquad
 \sum_{p\in\mathcal P}M_p<1.
$$
Los máximos se realizan independientemente por una clase de cada primo. Es el argumento finito de [B-228, §2](../../packets/brecha_entera/informe.md), sin recurrir a su separación asintótica.

Para $A_p=\lceil n/p\rceil$ se tiene $-A_P<\sum_{\mathcal P}(A_p-nM_p)$, usando la factibilidad con el primo $P$ y la desigualdad estricta del certificado. Si $nw_i\ge b=3{,}05$ para algún sitio, todos los $nM_p$ dominan $b$ y $n/p$. Bajo $n/3$ e incluyendo ese extremo basta una unidad por sumando. En los dos tramos de la cola se usan $3-b$ y $2-b$. La suma se acota entonces por
$$
 (2-b)\pi(n)+\pi(n/2)+(b-2)\pi(n/3)
 \le(-1{,}05\cdot0{,}921+0{,}557+1{,}05\cdot0{,}372)n/L
 =-0{,}01945\, n/L .
$$
Esto contradice $A_P\le2n/P<0{,}019 n/L$. Así **todo** certificado tiene $w_i<b/n$.

Tomo $T=(n^{0{,}37},n^{0{,}44}]\cap\mathbb P$, $t=|T|$, $m_S=\sum_S1/p$, $\beta=\sum_T1/p$. La desigualdad $1{,}21P<n^{0{,}37}$ se mantiene en $L=1000$ y en adelante. Por las cotas anteriores
$$
 s\ge\frac{(1{,}21A-D)P}{0{,}37L}>0{,}02P/L,\quad
 m_S\ge\frac{s}{1{,}21P},\quad
 t<3n^{0{,}44}/L,\quad
 \beta\ge \log(44/37)-1{,}107/(0{,}37L)>0{,}17 .
$$
Quedan justificadas todas las entradas de (2), para el mismo $P$ que delimita los primos antiguos.

## 6. De (4) a (1), con las clases desplazadas juntas

### 6.1. Parámetros y momento recortado

Pongo $\lambda=0{,}0175/\sqrt{RL}$ y $U=\lambda R$. Con $s/K>0{,}02/(1{,}001LR)$ se cumple $8B<s/\lambda$, pues $0{,}14^2\cdot1{,}001<0{,}02$. Además $\lambda>1$ y $U\le10^{-9}/L^3$. Para ello bastan $L e^{-0{,}08L}<0{,}0175^2$ y $0{,}0175 L^{5/2} e^{-0{,}04L}\le10^{-9}$, ambas decrecientes desde el umbral y comprobadas allí. Esto satisface la hipótesis de B-240, §7. La elección $\lambda=1/\sqrt{RL}$ del ensayo final de aquel trabajo era una meta con coeficiente mayor.

Para una elección arbitraria en las dos franjas, traslado todas las clases por el **mismo** entero $1\le j\le h=\lceil n^{0{,}88}\rceil$. Con la medida $w_i/h$ sobre $(i,j)$, escribo $x,y$ para sus grados, $Z=(x+y-1)_+$, $Y=\mathbb E Z$ y
$$
 \Omega=\{y>0,\ (10^5LU)^{-1}<x\le2\sqrt s\}.
$$
Se aplica (4) por separado a cada elección trasladada en $I$. Al imponer las condiciones adicionales de $\Omega$ solo se restan cantidades no negativas. La suma sin pesos es a lo sumo $8s^2B<s^3/\lambda$. Por el tope de §5.2 al ponderar y promediar se obtiene
$$
 \mathbb E[x(x-1)(x-2)\mathbf1_\Omega]\le 3{,}05\,s^3/(n\lambda).
$$
Queda verificada B-240 (21) con una distribución común para todas las elecciones.

### 6.2. El cruce que queda al recortar

Para cada $i$ y dos primos distintos la condición conjunta sobre $j$ es una clase módulo su producto. Entre $1$ y $h$ hay un error de a lo sumo uno. Como $S,T$ son disjuntas, esto da
$$
 \mathbb E xy\ge m_S\beta-st/h,\quad st/h\le m_S\beta n^{-0{,}07},
 \qquad
 \mathbb E[x(x-1)]\le m_S^2+s^2/h,\quad
 \mathbb E[y(y-1)]\le\beta^2+t^2/h .
$$
Por el certificado, $m_S,\beta,\mathbb E x,\mathbb E y<1$. Se tiene $s^2/h\le n^{-0{,}14}$ y $t^2/h\le9/L^2$.

Supongo $Y\le0{,}0313U$. En $x>0$ vale $y\le Z$, por lo que la pérdida de cruce para $x\le(10^5 LU)^{-1}$ es a lo sumo $0{,}0313/(10^5L)$. Para cada $j$ fijo, si $J$ sitios con $x>2\sqrt s$ suman $V_*$ incidencias, sean $a_p$ los recuentos en esos sitios por primo. Dos sitios distintos no comparten tres primos de $S$ por $P^3>n$. Así
$$
 V_*^2/s\le\sum_S a_p^2\le V_*+2J(J-1)\le V_*+V_*^2/(2s).
$$
Resulta $V_*\le2s$ y en esos sitios $\sum x^2\le sV_*\le2s^2$, también si el conjunto es vacío. Por Cauchy, $\mathbb E y^2<3$ y el tope de peso, la pérdida alta es menor o igual que $\sqrt{6b}\,s/\sqrt n<5s/\sqrt n$. La pérdida total, incluido el error de redondeo, dividida por $m_S\beta$, no excede
$$
 n^{-0{,}07}+\frac{37873}{340000000}+36 n^{-0{,}13}<0{,}001 .
$$
Por ello $\mathbb E[xy\mathbf1_\Omega]\ge0{,}999m_S\beta$.

Uso $x^3=x(x-1)(x-2)+3x(x-1)+x$. Para $C_*=s^3/(n\lambda)\ge 0{,}02^3/(L^3U)\ge8000$ se obtiene
$$
 \mathbb E[x^3\mathbf1_\Omega]\le3{,}05 C_*+5<3{,}051 C_* .
$$
La diagonal se paga solo en el cruce,
$$
 \mathbb E[y^2\mathbf1_\Omega]\le\beta^2+9/L^2+Y<1{,}001\beta^2,\qquad
 \mathbb E[y\mathbf1_\Omega]\le Y .
$$
Hölder en la misma medida restringida a $\Omega$, para $x,y^{2/3},y^{1/3}$, da
$$
 Y\ge \frac{(0{,}999 m_S\beta)^3}{3{,}051 C_*\cdot1{,}001\beta^2}
 \ge \frac{0{,}999^3\cdot0{,}17}{3{,}051\cdot1{,}001\cdot1{,}21^3}\,U
 >0{,}03132U .
$$
Se contradice la hipótesis y queda $Y>0{,}0313U$. Los promedios se han combinado en el espacio de pares, sin seleccionar traslaciones distintas para cotas diferentes.

### 6.3. Descenso y gasto de borde

Rehago la criba de B-240, §6, en el caso $U$. Para $H$ enteros consecutivos positivos, $\ell=\log H\ge250$, $z=\lfloor\sqrt H/\ell\rfloor$, pongo
$$
 G_*=\sum_{d\le z}\frac{\mu^2(d)}{\varphi(d)},\quad
 v_j=\frac{\mu(j)}{\varphi(j)G_*},\quad
 b_d=d\sum_{d\mid j,\ j\le z}\mu(j/d)v_j .
$$
Agrupar los recíprocos de los enteros por su radical da $G_*\ge\sum_{k\le z}1/k\ge\log(z+1)$. Por inversión, $b_1=1$ y $\sum_{i\mid d,\ d\le z} b_d/d=v_i$. Para $d$ con divisor cuadrado no trivial vale $b_d=0$. Para los demás
$$
 |b_d|=\frac d{\varphi(d)G_*}
 \sum_{k\le z/d,\ (k,d)=1}\frac{\mu^2(k)}{\varphi(k)}\le1,
$$
pues en $G_*$ se pueden contar los $ek$ con $e\mid d$ y esos $k$, todos distintos, y $\sum_{e\mid d}1/\varphi(e)=d/\varphi(d)$. Al sumar $(\sum_{d\mid m,\ d\le z}b_d)^2$ en el intervalo se cuenta al menos una unidad por primo mayor que $z$. El error al contar múltiplos de cada mínimo común múltiplo es $\le1$, y el término principal dividido por $H$ es $\sum_i\varphi(i)v_i^2=1/G_*$ por la identidad de divisores para el máximo común divisor. Se llega a
$$
 H/G_*+z^2\le \frac H\ell\left(\frac1{1/2-6/250}+\frac1{250}\right)<2{,}11H/\ell.
$$
Se usó que $\log(\ell)/\ell$ decrece aquí. La cota precisa $|b_d|\le1$ reduce el coste de redondeo respecto de [B-209, §5.1](../../packets/cola_exacta/informe.md).

Para $0\le\kappa\le 0{,}0312/8{,}3<0{,}004$, en $c_0=F-\kappa U>0$ los primos adicionales están en $(Pe^{-\kappa LU},P]$. Si $\kappa=0$ no entra ninguno. Para $\kappa>0$ se incluye $P$. Con $H=\lceil(\kappa+10^{-6})LPU\rceil$ toda la franja cabe en $(P-H,P]$ por $1-e^{-x}\le x$ para $x\ge0$. Hay exactamente $H$ enteros. De $PU\ge PR=n/P^2>n^{0{,}263}$ resulta $\log H\ge0{,}263L+\log(10^{-6}L)\ge0{,}256L$. Como $10^{-6}LPU>1$ y $U\le10^{-9}/L^3$,
$$
 H\le(\kappa+2\cdot10^{-6})LPU<10^{-5}P .
$$
Luego $P-H>H>z$. En la elección completa a corte $c_0$, traslado juntas las clases antiguas y las nuevas. Para un primo añadido el coste medio es $\le1/p+1/h<1{,}001/P$, ya que $P/h\le n^{-1/2}$. La criba acota en consecuencia la carga añadida por
$$
 C_{\rm nueva}\le\frac{1{,}001\cdot2{,}11}{0{,}256}
       (\kappa+2\cdot10^{-6}) U
 <8{,}3(\kappa+2\cdot10^{-6}) U .
$$
La restricción de cada elección a $\mathcal P$ conserva el certificado y las dos franjas. La carga de los antiguos es estrictamente menor que uno para cada $j$.

Sea $g=g(c_0,a)$. Un hueco tras el traslado con $i>j$ procede inyectivamente de $i-j$ en la elección completa original. Quedan a lo sumo $j$ sitios en el borde, de modo que el peso medio de los huecos es $\le b(g+h)/n$. La identidad de carga para el grado entero y la monotonía del exceso dan
$$
 1-b(g+h)/n+Y\le\mathbb E D_{\rm total}<1+C_{\rm nueva}.
$$
Además $bh/n\le6{,}1n^{-0{,}12}<10^{-5}R\le10^{-5}U$ por $3F-1<0{,}1055$. Se obtiene
$$
 b\,g/n>(0{,}0312734-8{,}3\kappa)U>(0{,}0312-8{,}3\kappa)U .
$$
Extender con clases arbitrarias la elección de cualquier corte mayor a $c_0$ solo puede reducir los huecos. Así la cota vale para todo $c\ge c_0$, también si $c>1$. En el extremo $\kappa=0{,}0312/8{,}3$ excluye toda cobertura en el intervalo cerrado superior. Se sigue $F-E\ge(0{,}0312/8{,}3)U$. El paso al supremo por sí solo permite igualdad. Queda (10).

### 6.4. Márgenes finales

Por la cota superior de $P$,
$$
 U/\sigma\ge0{,}0175(4/7)^{3/2}>0{,}00755 .
$$
De ahí $(F-E)/\sigma>5889/207500000>0{,}000028$. Para los huecos se puede tomar $\kappa=0{,}000020\,\sigma/U<0{,}0312/8{,}3$, dependiente del tamaño. Resulta
$$
 \frac{g(c,a)}{n\sigma}>\frac{0{,}0312\cdot0{,}00755-8{,}3\cdot0{,}000020}{3{,}05}
 =\frac{1739}{76250000}>0{,}000020
$$
para cada $c\ge F-0{,}000020\,\sigma$ y cada elección $a$. En $[F-0{,}000020\,\sigma,F)$ hay carga fraccionaria suficiente por positividad de los cortes y por monotonía bajo el supremo. Esto prueba (1).

Si $\rho\ge0{,}067$, entonces $\rho-\delta>0{,}015$ y $\sqrt L e^{-0{,}015L}$ decrece desde 1000, donde es menor que $32/e^{15}<0{,}000020$. Así $n^{-\rho}<0{,}000020\,\sigma$. Se obtienen $F-E>n^{-\rho}$ y más de $n^{1-\rho}$ huecos en todo $c\ge F-n^{-\rho}$, incluido $\rho=0{,}10364$. La condición $(\rho-\delta)L\ge\log50000+\frac12\log L$ también basta para cualquier $\rho>\delta$, pues en igualdad se dispone de los signos estrictos ya probados.

## 7. Controles, fuentes exactas y alcance de la lectura

### 7.1. Qué comprueban los programas

Leí íntegramente el informe y el programa de B-241, y el informe y el programa de B-240. El [control del autor de B-241](../../packets/curvatura/verificar.py) usa aritmética exacta, un determinante por eliminación entera y recorridos de filas. En el primer caso, con $M=10403$, $a=31280$, $b'=107\cdot109$, la curvatura en $(M,71)$ vale $2b'(M+1)^2=2524881256416$. Reemplazar el dos del término mixto por uno añade $3(M+1)^2$, de resto 56 módulo 107. Pasan los 634 determinantes, con 310 ganancias positivas y cuatro igualdades positivas. Se cuentan 891 marcas y 1.782 ternas en 143 perfiles, con 1.320 ternas excluidas por el grado.

Una precisión sobre las líneas 102–113 del programa de autor. En la reducción $T(c_0X+h)$, si $c_0=0$ y $h=0$ queda el polinomio cero. Para cada primo $p$ del bucle ocurre $p^2+p(p-1)/2$ veces. De las 8.046 fórmulas, 540 son de esta clase, 3.483 son rectas no nulas y 4.023 tienen grado dos. Entre las últimas hay 2.031 puntos singulares. Los 540 casos quedan fuera de la hipótesis de primitividad exigida para el argumento del cociente. La cuenta de fórmulas y el argumento escrito son correctos.

El [control independiente](control.py) usa únicamente la biblioteca estándar de Python. No importa funciones del autor. Contrasta los siguientes pasos.

* En $Y=X^2$ y grado 64, los exponentes tras sustituir recorren de 0 a 128. Son 129 dimensiones en 129 abscisas distintas por Vandermonde. Para 128 puntos, al levantar cada $X^k$ de $\prod_{i=1}^{128}(X-i)$ a $X^{k\bmod 2}Y^{\lfloor k/2\rfloor}$ se logra una relación de grado 64 que deja de valer en 129. Esto distingue $>32d^2$ de $\ge32d^2$. En otra parábola se enumeran polinomios binarios de grado hasta tres sobre siete puntos. Tras 672 imágenes distintas, la primera colisión reproduce exactamente el producto de §2.2.
* Para cónicas y cúbicas se calcula el gradiente por diferencias centradas con pasos uno y dos. La segunda diferencia en la dirección $(G_Y,-G_X)$ da $\mathcal K_G$ exactamente en esos grados. Se prueban la inflexión de $Y=X^3$, la singularidad de $Y^2=X^3$, un descenso de grado y dos factores distintos tras la reducción.
* Se calculan **todos** los menores máximos en las filas de cada etiqueta y en el grupo completo por producto exterior. Cada coordenada de ese producto es el determinante de una elección de columnas. La valoración del máximo común divisor es el mínimo sobre los menores no nulos. Se consideran 1.861 menores en cinco casos. Sus valores mínimos en el grupo completo son $2,12,15,3,3$ para los casos de recta doble prohibida, recta doble con otras pendientes, caída de grado afín, parábola lisa y plano. En la parábola $Y=(X-7000)^2$ módulo 7 con intercepto 6 se obtienen pendientes 1 y 6 en grupos de cuatro y tres filas, con igualdad $f_2(4)+f_2(3)=2+1=3$.
* Para el mutante uso una cónica con filas de primos reales. Detallo el contraste en §7.2.
* Con $n=15000$, $P_0=97$, los cinco primos de $(97,1{,}21\cdot97]$, apoyo $\{127,131\}$ y el propio 97 como primo añadido, se contrastan 234 traslaciones. Se reconstruyen las ternas por tres vías, a partir de los grados, las filas y el resto chino de la terna. Hay 780 marcas retenidas y 3.120 ternas ordenadas descartadas. Se cubren el representante cero, el último índice y un sitio en $n$, además de la diagonal del apoyo, el balance ponderado y el borde. Aquí $P_0$ es un parámetro de ensayo. No se le atribuye la identidad $P_0=n^F$.
* Para las constantes comparo el argumento de cada logaritmo con dos exponenciales racionalmente acotadas. Si $0<t<30$ la suma hasta orden 90 es cota inferior de $e^t$ y la cola es a lo sumo $(t^{90}/90!)\,t/(91-t)$ por la razón entre términos. La monotonicidad de $L^a e^{-bL}$ para $L>a/b$ justifica los extremos empleados en las potencias. Las comprobaciones finitas apoyan la prueba escrita sin sustituir sus cuantificadores.

### 7.2. Una recta doble con 156 filas de primos

Sea $P_0=70000$, $n_0=2P_0^2$ y $S_0=(P_0,1{,}21P_0]\cap\mathbb P$. Por división exacta hasta la raíz, $s_0=1318$ y $r=\max S_0=84697$. Se cuentan 156 enteros $u$ con $u-1,u+1\in S_0$ y $u+1<r$. Las 312 entradas de las parejas son distintas y ninguna es $r$. Es un ensayo finito de la geometría con $K=2$. No se impone $P_0=n_0^F$, ni se cumplen las hipótesis globales de tamaño de (1)–(4).

En los dos primos de cada pareja elijo la clase de $ru-1$. Para todo primo restante de $S_0$, incluido $r$, elijo la clase de $-1$. El sitio $i=ru-1$ tiene grado exactamente tres. En efecto, si un primo de otra pareja de parámetro $v$ acertase, dividiría $r(u-v)$ a pesar de ser distinto de $r$ y mayor que $|u-v|>0$. Un primo restante distinto de $r$ tendría que dividir $u$, lo que es imposible porque $u$ es par y $u<2P_0$. El programa recuenta estos aciertos en toda la franja. Se verifica $i\le n_0$ y $x(i)^2\le4s_0$. Las filas tienen
$$
 M=u^2-1,\qquad z=ru-u^2\in[1,M],\qquad i=z+M,\qquad t=1 .
$$
Por tanto las 156 filas son puntos de
$$
 G=(Y+X+1)^2-r^2(X+1).
$$
El cambio de coordenadas $(X+1,Y+X+1)$ muestra que $G$ es primitivo e irreducible. Hay más de $32\cdot2^2=128$ puntos, la cifra de Bézout de §2.1. En todos $\mathcal K_G=2r^4\ne0$, mientras que la reducción es el cuadrado de $T=Y+X+1$ y ambas derivadas se anulan módulo $r$. La poda correcta elimina las marcas de $r$.

Con las primeras 129 filas en orden de $u$ tomo $l=64$ y $J=h_2(64)=129$. Uso las columnas $1,Y,X,XY,\ldots,X^{63}Y,X^{64}$. A cada $X^j Y$ le sumo $X^{j+1}+X^j$ y extraigo un factor $r$ porque $Y+X+1=ru$. Quedan las potencias $(u^2-1)^j$ y $u(u^2-1)^j$ intercaladas, polinomios mónicos de grados consecutivos de cero a 128. En consecuencia
$$
 \Delta=r^{64}\prod_{a<b}(u_b-u_a),\qquad
 \nu_r(\Delta)=64 .
$$
Las diferencias son no nulas y de módulo menor que $r$. La eliminación en $\mathbb F_r$ y el producto de Vandermonde por separado dan $\Delta/r^{64}\equiv44501\bmod r$. En las primeras cinco filas, con $l=2$, se obtiene análogamente valoración 2. El mutante admite el factor cuando ambas derivadas se anulan. Así exigiría $f_2(129)=4096$ en el primer caso, o $f_2(5)=4$ en el segundo. La falsación comprueba la necesidad de la retirada en el lema local de divisibilidad. No afirma una violación de (8) para las etiquetas permitidas.

### 7.3. Procedencia y huellas

Rama local `r20/lectura_curvatura`, reserva `36ece321dd9351053026b7526e0c9d205e932b7f`, copia `e3185e7e8f7abae14e83b37783eaa5243cb3858a`, versiones **73/11/124**. Solo cambió el catálogo entre ambas. Sin remoto configurado. Ficha y relevo de [B-241](../../../docs/research/priority-state.json), clave `40450af4bb4705d21d04470765fbb843c7ce863e3be3f4118553435befbda8fe`. La evidencia del productor coincide en la reserva, la copia y la referencia local `main` cotejada en `96f48a95068e39f393a752ff82f21cddbac4e351`, versiones **76/11/124**. Esa referencia recoge la decisión sobre B-240. Al cotejar después `d5a38acb1509ae0403ff58a884c0d0c1be86cb70`, versiones **76/11/125**, tampoco cambian las fuentes, la ficha ni la evidencia de B-241. Las cinco fuentes y dos controles previos coinciden además en la reserva de autor `12829dfe76d025e929e1244ab49d1129d50bcaac` y su copia `09652407b0575ac70b056698ff380872c3a88e9f`, versiones **73/10/122**.

| Archivo | SHA-256 |
|---|---|
| [B-241, informe](../../packets/curvatura/informe.md) | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |
| [B-241, programa](../../packets/curvatura/verificar.py) | `c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e` |
| [B-241, recibo](../../packets/curvatura/gate0_receipt.json) | `482ceff44d1c47db7681b1a9a860e422007fb359b97c8f1c9dfe99cc6dd0944a` |
| [B-240, informe](../../packets/efectivo/informe.md) | `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0` |
| [B-240, programa](../../packets/efectivo/verificar.py) | `5b2ddc24a45bf606cb8c9902a5a0d546e07fd0fe04407e602abcbc4eed64a379` |
| [B-218, informe](../../packets/incidencias_altas/informe.md) | `f8c79fd8e1afbda24a1e077ee14fa9a334d9923f45db1a2f1a716b644f3d391d` |
| [B-218, programa](../../packets/incidencias_altas/verificar.py) | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` |
| [B-218, dictamen](../lectura_incidencias/informe.md) | `c474cc48aa90f6150d54e9d42a627be7e366197b9d59973d319191d4c573feec` |
| [B-228, informe](../../packets/brecha_entera/informe.md) | `91e2fbe354de2eeeb636603f6eb55bef9356d1be7b249fd572a8a6d2a892a585` |
| [B-228, alcance](../../packets/brecha_entera/alcance.md) | `9302eaba012ea6bde7c2f29eb5bf404c852864096bf27af34ea5897fbc45eea0` |
| [Control de esta revisión](control.py) | `d4123eb4efb7e34450de11f0efc098b4558c5271355f10da2422fad8b9dde8f9` |

La lectura de B-218 y su dictamen fue parcial y cubrió en particular el recorte, la valoración por pendiente, las componentes y el método de arcos que aquí se evita. Para B-228 comprobé el alcance completo y las secciones pertinentes de §§1–2 y 6–7.1. No audité su constante asintótica ni la entrada externa de intervalos cortos. La inspiración de Xu para la valoración procede de B-218. La prueba de los menores que se usa aquí está reconstruida en §3.

Otras lecturas, limitadas a sus fines, fueron [pendientes §2](../../../concentracion/ronda5/pendientes.md), [B-104 §§1–2](../../packets/recortefila/informe.md), [B-209 §5.1](../../packets/cola_exacta/informe.md) y [B-227 §3.4](../../packets/energia_espectral/informe.md) para antecedentes, [B-236](../../packets/brecha_lean/informe.md) y [GapResult](../../../GapResult.lean) para la comparación de enunciados, y [B-239 §§1 y 8](../../packets/listas_dobles/informe.md) para el paso siguiente. El SHA-256 de las siete líneas de `sha256sum` ordenadas por ruta desde la raíz, dos espacios entre huella y ruta y finales LF, es `e76a9137763a6a1f091a7fc6d0626524a47ce5e1ea234966ab8c25d4dd5465a4`. Comprobé también las huellas de fuentes y evidencias de las fichas B-218, B-228, B-236, B-239 y B-240. El cotejo de identificadores no implica revisión matemática de todo lo enumerado.

### 7.4. Reproducción

Python 3.12.14 desde la raíz de la copia. Cada una de las cuatro invocaciones por programa se contrastó por separado, con códigos esperados 0, 10, 0 y 10.

~~~sh
for programa in research/packets/curvatura/verificar.py research/packets/efectivo/verificar.py research/packets/incidencias_altas/verificar.py research/reviews/lectura_curvatura/control.py
do
  python3 -B "$programa"
  python3 -B "$programa" --self-test
  python3 -B -O "$programa"
  python3 -B -O "$programa" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/lectura_curvatura/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_curvatura/control.py
git diff --no-index --check /dev/null research/reviews/lectura_curvatura/informe.md
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

El autor de B-241 y el revisor obtienen respectivamente las salidas siguientes. Cada una se reproduce sin cambios con y sin optimización.

~~~text
CONTROL_OK curvatura (2524881256416, 8046) menores (634, 310, 4) marcas (143, 891, 1782, 200, 1320) constantes (Fraction(5889, 207500000), Fraction(1739, 76250000))
VIOLATION: factor modular y numerador de curvatura 107 56
CONTROL_OK rango (129, 672) reducciones (540, 3483, 2031) gemelas (156, 129, 64, 44501) menores ((2, 12, 15, 3, 3), 1861) filas (234, 780, 3120) márgenes (Fraction(5889, 207500000), Fraction(1739, 76250000))
VIOLATION: recta doble v84697 = 64 < 4096 filas 129
~~~

La salida normal de B-241 tiene SHA-256 `8d7251fc446fa2a112e069b59baa45ddae4214eacb85e65a93c78bc3b67bca0f`, idéntica al recibo. B-240 reproduce 96 intervalos, 264 casos y 65.840 traslaciones, con el fallo de la diagonal en $n=6$. B-218 reproduce el bloque de valoraciones `(56, 2083, 34, 7)` y detecta su mutación por pendiente. El análisis estático del control independiente da cero errores y avisos. El control de Git sobre la copia da código 0. En cada fichero nuevo contra `/dev/null` se obtuvo código 1 por diferencia de contenido y ningún diagnóstico de espacios. El control público de esta copia registra 2.309 archivos, 436 módulos, 236 lemas y objetivos, 102 investigaciones y ocho reservas.

## 8. Qué queda abierto

La [separación de B-228](../../packets/brecha_entera/alcance.md) es mayor que $0{,}09520\,\sigma$ para todos los enteros suficientemente grandes. Su cálculo de coste y de pesos es distinto. En la aplicación de su §6 se usa $n^{\max(F,\alpha)}$ como base de la franja. Aquí se usa siempre $n^F$, aun cuando $F<\alpha$. No se puede trasladar el umbral $L=1000$ a la constante de B-228. [B-236](../../packets/brecha_lean/informe.md) tiene formalización de eventualidad para $\rho>3/e-1$. Este dictamen concierne a la demostración escrita de B-241. No ejecuté Lean ni decidí una promoción de estado. Como $\sigma\to0$, el nuevo término no decide si $F-E$ tiende a cero, no baja la cota general $1/e$ y deja abiertas ambas preguntas de Erdős 688.

**Siguiente ensayo delimitado.** Partir de las filas de (4) con el recorte original, antes de las retiradas por curva. Para ensayar un ahorro $n^{-0{,}01}$ en la media, los índices $0\le t<\lfloor n^{0{,}12}\rfloor$ pueden apartarse directamente. Por el recorte cuestan a lo sumo $2N\sqrt s\,n^{0{,}12}<2NB n^{-0{,}0115}$ ya que $K>n^{0{,}263}$. En las marcas restantes agrupar por $(r,t,M_e\bmod r)$. Si las multiplicidades son $a_j$ y hay $M_*$ marcas restantes, contar dentro de cada etiqueta los pares ordenados de marcas diferentes con el mismo sitio y con sitios distintos, de totales $C_{\mathrm{igual}}$ y $C_{\mathrm{dist}}$. Por Cauchy se obtiene
$$
 M_*^2\le 1{,}21P B^2(M_*+C_{\mathrm{igual}}+C_{\mathrm{dist}}),
$$
pues hay a lo sumo $K\sum_{r\in S}r\le1{,}21PB^2$ etiquetas y $\sum_j a_j^2=M_*+C_{\mathrm{igual}}+C_{\mathrm{dist}}$. Un objetivo de ensayo suficiente sería $C_{\mathrm{igual}}+C_{\mathrm{dist}}\le N^2n^{-0{,}02}/P$. Daría
$$
 M_*\le1{,}21PB^2+\sqrt{1{,}21}\,NB n^{-0{,}01}=O(NB n^{-0{,}01})
$$
ya que por (2)–(3) $PB/N=O(L^{3/2}n^{-0{,}04})$. Esta condición adicional está abierta. El primer paso sería acotar la diagonal en la franja $\lfloor n^{0{,}12}\rfloor\le t<K$ sin retirar sitios de la mitad inferior. El argumento de [B-218, §6.5](../../packets/incidencias_altas/informe.md) usa la mitad superior y filtros adicionales. Tampoco se pueden suprimir las hipótesis de pérdida, dominio de $u$ y traslación de [B-239](../../packets/listas_dobles/informe.md) para controlar los dos sitios distintos en toda la población de (4). Este ensayo no interviene en el dictamen.
