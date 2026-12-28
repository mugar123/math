# B-350 · Dictamen sobre los restos compartidos entre filas

**Favorable como prueba escrita a los §§1–8 del [informe de B-350](../../packets/filas_compartidas/informe.md), en los dominios que se detallan aquí.** La cola (9) admite elegir las parejas después de ver las clases. La inversa (14) exige la tasa de masa de §4. La supervivencia (19) usa clases prefijadas y la versión posterior para muestras breves exige (24). La desigualdad (31) vale para las clases libres, con el máximo y los recortes de (28)–(30). No encontré un paso que requiera corregir la fuente.

**Sigue abierta la cota superior uniforme de (30).** La mejora de $1/e$ para el #688 es condicional. También es favorable el cotejo del [anexo A de la lectura de B-344](../lectura_ternas344/informe.md) bajo las ofertas de (32) de [B-344](../../packets/ternas_bidireccionales/informe.md). Ese margen solo se transfiere bajo las hipótesis de (34) de aquel trabajo.

En el [anexo de este dictamen](#anexo-del-lector) propongo por separado exigir primeros sitios distintos y pagar las llegadas repetidas en el segundo momento. Queda una cuenta de cuatro sitios distintos y cinco primos. Esta propuesta necesita otra revisión y no interviene en el dictamen.

Revisor independiente de Codex `lectura_compartidas350`, lote 254, 28 de diciembre de 2026 UTC. La prueba de autor corresponde a `filas_compartidas`, lote 249. Cotejé los dos archivos de la integración `7139989c94fa11abeb55a4c48eec04a17fe2240d` con mi copia.

| Archivo de autor | SHA-256 |
| --- | --- |
| [informe.md](../../packets/filas_compartidas/informe.md) | `f1d27be6682dbdff28ff1332208b26805d0373b51e4859824f4a04ed62c03eba` |
| [verificar.py](../../packets/filas_compartidas/verificar.py) | `215187ca898cd364aa0303ad3e7a66b5cb4bb64e79ec520122501be8fc517122` |

**Pregunta de contraste.** En $[1,n]\cap\mathbb Z$, con una clase por primo, ¿una unión media decreciente fuerza la divergencia de las visitas alejadas aun tras limitar los primeros encuentros por cada consulta y descartar los centros? Empecé buscando una pérdida de rango bajo reducción modular, una recta con entero nulo y una pérdida de uniformidad al escoger las ventanas después del sorteo. Para (30) probé a hacer competir a dos auxiliares por el mismo cupo y a borrar por separado alrededor de cada marca. El criterio de cierre era reconstruir toda la cadena o localizar el primer paso inválido con una prueba que lo distinguiera del anterior. La numeración sin otra indicación es la de B-350.

## 1. Qué se obtiene del anexo A de B-344

Trabajo con $u=0.3679$, $v=0.3682$, $a=0.583$, $b=0.590$, $L=\log n$ y $s_E=\sum_{q\in E}1/q$. Los decimales en las potencias son exactos. El producto de los primos en $(m,2m]$ divide $\binom{2m}m$. Sumando en potencias de dos se tiene $\sum_{p\le x}\log p=O(x)$ y separando en $\sqrt x$ sale $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ los pisos de la primera potencia cuestan $O(x)$ y las potencias superiores a lo sumo $x\sum_{j\ge2}\log(j)/(j(j-1))=O(x)$. Por la integral del logaritmo se deduce
$$
 \sum_{p\le x}(\log p)/p=\log x+O(1).
$$
Restar en $x,Cx$ para $C$ fijo suficientemente grande garantiza $\gg x/\log x$ primos en $(x,Cx]$. Sumando por partes contra $1/\log x$ se obtiene masa $\log(\beta/\alpha)+O(1/\log M)$ entre $M^\alpha$ y $M^\beta$ para exponentes en un compacto de $(0,1]$.

En $[1,M]$ tomo $F=(M^a,M^b]\cap\mathbb P$, $R=|F|$, $s=\log(b/a)\in(0.0119,0.012)$. Se tiene $s_F=s+o(1)$ y $R\ll M^b/\log M$. Dos clases de primos distintos de $F$ coinciden como máximo una vez. Para una subfamilia $A$ con una clase por etiqueta, sean $D_A$ el grado y $\mu_A$ su media.

**Palabras y listas.** Rehice (A2) y (A3). Se omite siempre el propio $q$ en (1). Cada lectura uniforme con reposición en $F$ aporta $Rq/M$ si el primo leído está en $A\setminus\{q\}$ y hay cruce con la clase ensayada, y cero en otro caso. La media es $y=(q/M)\sum_{x\in X_{qc}}D_{A\setminus\{q\}}(x)$ para la clase ensayada $X_{qc}$ y el tope es $H=\max(1,RM^{b-1})$. Para una variable $V$ así acotada, la cuerda en $[0,H]$ da $\log\mathbb E e^{t(V-y)/H}\le yt^2/H$ si $|t|\le1/2$. Con $\delta=\epsilon/16$, $0<\epsilon<1$ y $t=\pm\delta/2$, el exponente del fallo para la tolerancia $\delta(1+y)$ en $K$ lecturas es a lo sumo $-K\delta^2(2+y)/(4H)$ por lado. Basta $K=\lceil40 H\delta^{-2}\log(2M)\rceil$ para todas las clases por unión en $\le M^2$ entradas.

El alfabeto incluye el vacío y a lo sumo $RM^b$ pares. El nivel $\mu_0=\delta\lfloor\mu_A/\delta\rfloor$ cuesta $O_\epsilon(1)$ bits en los perfiles con $\sum D_A^2\le M$. Por eso el coste logarítmico de **todos** los registros realizables es $O_\epsilon(M^{0.180}\log M)$. En toda realización se tiene $\mu_A\le1$. Los extremos $(1-\delta)(\mu_A+\epsilon)-\delta$ y $(1+\delta)(\mu_A+\epsilon/4)+\delta$ quedan respectivamente por encima de $\mu_A+\epsilon/2$ y por debajo de $\mu_A-\delta+\epsilon/2$. Por ello la lista $\mathcal C_q$ de clases con $\widehat y>\mu_0+\epsilon/2$ contiene las de $y>\mu_A+\epsilon$ y exige $y>\mu_A+\epsilon/4$. Esto da (2).

En una clase marcada reponer $q$ solo puede aumentar el grado. Al centrar $f=D_A-\mu_A$, el error por longitud es $\le q/M$. Así $(q/M)\sum_{X_{qc}}f>\epsilon/8$ eventualmente. La media cuadrática de esta suma normalizada en $c$ es
$$
 M^{-2}\sum_{h'=1}^{q-1}\left|\sum_x f(x)e^{2\pi i h'x/q}\right|^2.
$$
Para $Q<q\le2Q$ la separación circular de esas frecuencias es $\ge1/(4Q^2)$. El producto de la matriz de caracteres con su adjunta tiene diagonal $M$ y suma absoluta fuera de ella $O(Q^2\log M)$ por fila, ordenando las distancias a ambos lados y usando la serie geométrica. Por $2|uv|\le |u|^2+|v|^2$ y dualidad, con $\sum|f|^2\le M$, se obtiene (3) en la forma
$$
 \sum_{q\in F\cap(Q,2Q]}\frac{|\mathcal C_q|}{q}
   \ll_\epsilon 1+Q^2\log(M)/M .
$$
Basta una realización por registro.

**Ofertas.** Antes de los sorteos quedan fijadas las listas y, en cada uno de hasta $\exp(M^\nu)$ sistemas, la partición de $F$ en grupos de masa $\le M^{-\sigma}$. Dados todos los otros grupos del mismo sistema, la probabilidad puntual de inclusión es $\le C_0 M^\lambda/q$, con $C_0$ fijo, $\lambda<0.410$, $0.180<\sigma<0.583$, $0<\nu<\sigma$. Se admiten dependencias dentro de un grupo y entre sistemas. La masa $Y_G$ de etiquetas cuyo menú toca la lista del registro tiene media condicional $\le b_G=C_0 M^\lambda\sum_{q\in G}|\mathcal C_q|/q^2$. Por (3) y suma geométrica,
$$
 \sum_G b_G\ll_\epsilon M^{\lambda-a}+M^{\lambda+b-1}\log M=o(1).
$$
Como $M^\sigma Y_G\le1$, la cuerda exponencial permite quitar cada factor condicionado en los demás a coste $\exp(2M^\sigma b_G)$. Por Markov la probabilidad de masa $\ge\epsilon$ es $\le\exp(-\epsilon M^\sigma/2)$ eventualmente. El coste logarítmico de unir registros y sistemas es $o(M^\sigma)$.

Tras ver las ofertas se fija cualquier $C\subseteq F$ y una clase ofrecida por primo de $C$. Añadir a $A$ una etiqueta con $y\le\mu_A+\epsilon$ aumenta la media cuadrática en $\le(1+2\mu_A+2\epsilon)/q+1/M$. Se mantiene por debajo de uno en todo prefijo, usando $\mu_A\le s_F+R/M<0.012$ eventualmente. Al parar $s_C-s_A<\epsilon$ por (2). La unión gana al menos $(1-s_{\rm previo}-\epsilon)/q-O(1/M+R/(Mq))$ en cada paso, por mayorar sitios ya ocupados con incidencias. Sumar $s_{\rm previo}/q$ da $(s_A^2-\sum_{q\in A}q^{-2})/2$. Por tanto la densidad es $\ge s_C-s_C^2/2-2\epsilon-o(1)$. Tomar tolerancias fijas arbitrarias prueba (A1) en probabilidad. El fallo exponencial corresponde a una tolerancia fija.

La tasa $M^{0.180+o(1)}$ ya aparece en B-344 para aproximar dos grados con defecto de emparejamiento $o(M)$. Su (13) permite conservar las opciones verdaderas en las incidencias de grado acotado con coste $M^{0.385+o(1)}$ en general. El anexo A usa directamente la selección con segundo momento controlado y mejora el margen con ofertas. En las clases libres desaparece el argumento de los $Y_G$. Para grupos unitarios hay que tener presente [B-163](../../packets/poisson_altos/alcance.md), pues $C_0 M^\lambda/q\le\beta_M M/q^2$ con $\beta_M=C_0M^{\lambda+b-1}=o(1)$. Esa hipótesis condicionando en el pasado de las etiquetas no se deduce dentro de los grupos generales.

## 2. Cobro y dos pruebas locales

Sean $P=(n^u,n^v]\cap\mathbb P$, $r_p\in[1,p]$ el primer representante, $L_p$ su clase en $[1,n]$ y $M_p=1+\lfloor(n-r_p)/p\rfloor$. Para $F_p=(M_p^a,M_p^b]\cap\mathbb P$ los cuatro exponentes de los extremos posibles son
$$
 \ell=a(1-v)=0.3683394,\quad a(1-u)=0.3685143,\quad
 b(1-v)=0.372762,\quad h=b(1-u)=0.372939 .
$$
Como $M_p=n/p+O(1)$ uniformemente, eventualmente
$$
 Q_0\subseteq F_p\subseteq R_0\subseteq(n^v,n^{3/8}],\quad
 Q_0=(n^{0.3686},n^{0.3726}]\cap\mathbb P,\quad
 R_0=(n^\ell/2,2n^h]\cap\mathbb P .
$$
El mismo $z_q$ induce el índice $1+(z_q-r_p)p^{-1}\pmod q$ porque el sitio de índice $i$ es $r_p+(i-1)p$. Funciona también para la clase cero. Solo se puede invertir conjuntamente si todos los valores $r_p+(i-1)p\bmod q$ concuerdan para ese $q$.

Para clases verdaderas $X_q$ de $R_0$, defino $U_p=L_p\cap\bigcup_{q\in F_p}X_q$ y $\mathcal U=\sum_p|U_p|/n$. Se puede sustituir $1/n$ por $1/(pM_p)$ en esta suma a coste $O(|P|/n)$. Al recorrer los primos en orden decreciente cada sitio de $U_p$ ya está ocupado, de modo que se cobra la incidencia de $p$ una vez. Para $0<c<u$ fijo y toda elección en $n^c<p\le n$ se tiene
$$
 W/n\ge\mathcal U,\qquad
 \#\text{huecos}/n=1+\log c+W/n+o(1).
$$
El error de longitud es $O(\pi(n)/n)$. Si $\mathcal U\ge d_*>0$ eventualmente para toda elección, $c=\exp(-1-d_*/2)<1/e<u$ deja una fracción $\ge d_*/2-o(1)$ de huecos. Por monotonía, $\limsup\varepsilon_n\le c$ sin necesitar que el supremo se alcance.

En la aplicación **con ofertas** de B-344, (34), se fija antes cada $p,r_p$ y se aplica la biyección a las ofertas para $n^v<q\le n^{3/8}$. Olvidar las otras etiquetas mantiene la cota condicional por la torre de esperanzas. Los grupos de hasta $n^{0.24}$ etiquetas y la cota puntual $C_0 n^{0.258}/q$ sirven con $\sigma=0.19$, $\lambda=0.409$, pues las holguras de $(a-\sigma)(1-v)$ y $\lambda(1-v)$ son $0.0082974$ y $0.0004062$. El fallo exponencial admite unir las $\le n^2$ filas y orígenes antes de optimizar. Con masa de excepciones $<0.0004$ la parte ofrecida pesa al menos $0.0115$ en cada fila. Su límite inferior $0.0115-0.0115^2/2=0.011433875$ permite $0.0114$ y el corte $\exp(-1-0.0114\log(v/u)/2)$ bajo estas restricciones.

**Sin ofertas.** Fijo $\epsilon=1/16$. Para la selección de grados $A_p$ la media cuadrática final es $\le(1+0.024+2\epsilon+M_p^{b-1})s_{A_p}$ y la media es $\ge(1-M_p^{b-1})s_{A_p}$. Cauchy en el soporte da $s_{A_p}\le2|U_p|/M_p$, incluyendo el vacío. En la selección $B_p$ se añade la etiqueta si la proporción de sitios ya ocupados, normalizada por $M_p/q$, es $\le1/2$. Se ganan al menos $M_p/(2q)-1\ge M_p/(3q)$ sitios y $s_{B_p}\le3|U_p|/M_p$.

Para (6) se ensaya $z\bmod q$ en la clase $X_{q,z}$. Los conjuntos $A'_p,B'_p\subseteq F_p$ usan auxiliares con un origen $z_r$ por primo para todas las filas. Sobre $L_p\cap X_{q,z}$ se suma el grado de $A'_p\setminus\{q\}$ en $Y$ y se cuentan sitios de la unión de $B'_p\setminus\{q\}$ en $V$, con factor común $J_p q/M_p$, $J_p\ge1$. El nivel procede del $A_p$ completo. La lista $\mathcal L_{pq}$ exige $Y>\mu_{0,p}+\epsilon/2$ y $V>1/4$. El máximo compartido es
$$
 \mathcal M_Q=\sum_{q\in Q}\frac1q
 \max_{z\bmod q}\sum_{p\in P:\,q\in F_p} \frac{1_{z\in\mathcal L_{pq}}}p .
$$ Para $J_p=1$ con las selecciones completas pasan todas las clases verdaderas de $q\notin A_p\cup B_p$ y (3) rige por $Y$. Para $Q=Q_0,R_0$ la masa perdida con pesos $1/(pq)$ es $\le5\mathcal U+o(1)$ entre las parejas de masa total $T_Q=\sum_p s_{Q\cap F_p}/p$. La exclusión de un solo sitio mediante $V$ usa $J_p q/M_p=o(1)$, válido en ambas variantes posteriores.

**Centros.** Dado un resto de prueba $w_q$ por visitante, sea $H$ el conjunto de sitios con más de $n^{0.190}$ visitas en esas clases de $R_0$. Con $m=|H|$ y $D$ la suma de grados allí, Cauchy en las etiquetas y $3u>1$ dan
$$
 D^2/|R_0|\le D+2m(m-1),\qquad m\le D n^{-0.190}.
$$
Dos sitios distintos comparten a lo sumo dos primos. Como $2|R_0|n^{-0.380}=o(1)$ resulta $D\le2|R_0|$ y $m\ll n^{0.182939}$. Las filas y columnas que pasan por más de un centro pesan $O(m^2n^{-u})=O(n^{-0.002022})$. Las restantes parejas con centro se distribuyen en rectángulos disjuntos en filas y columnas, intersectados con $q\in F_p$. Se usa en cada columna la clase $w_q$.

Cuando $w_q=z_q$, en cada fila no excepcional con centro $x$ las clases visitantes por $x$ son disjuntas fuera de él, por $q q'>M_p$. Su masa es $\le(|U_p|+2|F_p|)/M_p$. Sumando y reponiendo las excepciones, las parejas que tocan $H$ pesan $\le\mathcal U+o(1)$. Esta última estimación solo se usará con las clases verdaderas.

## 3. Cola por determinantes

El [antecedente B-241](../../packets/curvatura/informe.md) trata un promedio en una franja. Aquí hay que dominar las parejas más cargadas de cada bloque. Rehice el argumento con grado dependiente del umbral, usando también el [contraste de B-241](../lectura_curvatura/informe.md).

### 3.1. Escalas y rango

En $p\in(P_1,2P_1]$, $r\in(R_1,2R_1]$, $p\in P$, $r\in F_p$, los puntos $(X,Y)=(pr,z_e)$ son distintos por factorización única y por separación de franjas. $1\le z_e\le pr$ es el primer sitio de la clase común. Para $e=(p,r)$, cada visitante $q\in F_p\setminus\{r\}$ aporta a $m_e$ a lo sumo una marca fuera de $H$ porque $prq>n$. Su etiqueta $(q,t)$ implica $Y+tX\equiv w_q\bmod q$. Se tiene
$$
 0\le t<K=\lceil n/(P_1R_1)\rceil,\qquad
 B^2=C_1 K(n/P_1)^b/L .
$$
Por la cota de primos, con $C_1$ fijo suficientemente grande hay $\le B^2$ etiquetas y $\le B^2/K$ visitantes. El único $w_q$ para todas las filas permite reutilizar la recta. La clase de $r$ como auxiliar puede diferir de $w_r$. Las cotas $K\ll n^{0.2637606}$ y $n^{0.3136002}\ll B\sqrt L\ll n^{0.31826235}$ salen respectivamente de $1-u-\ell$, $(1+\ell-v-h)/2$ y $(1-u)(1+b-a)/2$. Para la última se usa $R_1\gg(n/P_1)^a$.

Con $H_2(l)=\binom{l+2}2$, cero para $l<0$, la dimensión disponible en el plano es $J=H_2(l)$ y sobre un factor entero primitivo $G$ irreducible sobre $\mathbb Q$ de grado $d\le l$ es $J=H_2(l)-H_2(l-d)$. Los incrementos se acotan por $D_0=l+1$ y $d$, respectivamente, con $D_0/J\le2/l$. Si el rango en el factor es menor que $J$, otra ecuación de grado $\le l$ no divisible por $G$ deja a lo sumo $dl$ puntos.

En efecto, para dos polinomios coprimos de grados positivos $d,k$, una sustitución $X=X'-cY$ con $c$ entero puede separar las abscisas de $dk+1$ presuntos ceros racionales y hacer constantes no nulos los coeficientes principales en $Y$. Solo se excluyen finitos $c$. Por Gauss siguen siendo coprimos sobre $\mathbb Q(X')$. La matriz de Sylvester es invertible en este cuerpo, pues $Af+Cg=0$ con grados en $Y$ menores que $k,d$ fuerza $A=C=0$. En la columna de $Y^j f$ el coeficiente de $Y^i$ tiene grado en $X'$ a lo sumo $d+j-i$ si no se anula. Sumando con los correspondientes de $g$ resulta $2dk+\binom d2+\binom k2-\binom{d+k}2=dk$. El determinante se anularía en las $dk+1$ abscisas, imposible. El caso constante es inmediato.

### 3.2. Valoración de los menores

Si se tienen $J$ filas de rango completo, elijo un menor monomial $\Delta\ne0$. Trabajo con todas las formas homogéneas de grado $l$ evaluadas en $(X,Y,1)$. Para una marca pongo $T=Y+tX-w_q Z$. Sobre una curva aparto antes las marcas en que $T$ divide a la reducción de $G^h$, la homogeneización de $G$. Justifico la valoración en cuatro pasos.

1. Por primitividad $\overline{G^h}$ sigue siendo no nulo de grado homogéneo $d$, aunque aparezca un factor $Z$. Un factor $T$ daría el correspondiente factor afín al poner $Z=1$. Fuera de ese caso, por factorización única, $\overline{G^h}\mid T^j A$ implica $\overline{G^h}\mid A$ incluso con factores repetidos.
2. En el cociente, la imagen de $T^j$ en grado $l$ tiene dimensión $H_2(l-j)-H_2(l-j-d)$. En el plano tiene dimensión $H_2(l-j)$. Las imágenes están encajadas y entre dos consecutivas se pierden a lo sumo $D_0$ dimensiones.
3. Una base adaptada se levanta por niveles mediante múltiplos enteros de $T^j$. En la curva se completa con productos del **original** $G^h$ por monomios de grado $l-d$. Se anulan exactamente en las filas. El cambio cuadrado tiene determinante unidad en $\mathbb Z_{(q)}$. Por Cauchy–Binet con la inversa, cualquier menor en las $v'$ filas marcadas por $(q,t)$ tiene valoración al menos
$$
 f(v')=\sum_{i=0}^{v'-1}\lfloor i/D_0\rfloor
 =\frac{(v')^2}{2D_0}-\frac{v'}2+
       \frac{a'(D_0-a')}{2D_0},\quad a'=v'\bmod D_0 .
$$
En cada término no nulo hay $v'$ columnas útiles distintas y como máximo $D_0$ por nivel. No se presupone que los monomios elegidos sobre los racionales sigan dando base en la reducción.
4. Para un mismo $q$, las filas de los distintos $t$ son disjuntas. La expansión de Laplace del menor original permite sumar sus $f(v_{qt})$ aun usando cambios de base distintos. Primero aplico $\log_n q>u$ a estas cantidades no negativas y después retiro el resto cuadrático. Hacerlo en el orden inverso es arriesgado cuando $v_{qt}<D_0$.

Como $l\le B$ y $J\le n$ eventualmente, $\log_n|\Delta|\le(l+1)J$. Por Cauchy entre las $\le B^2$ etiquetas, con $\bar m=J^{-1}\sum v_{qt}$, obtengo
$$
 \bar m^2\le B^2\left(\frac{2D_0(l+1)}{uJ}+\frac{D_0}J\bar m\right)
 \le B^2(8/u+2\bar m/l),\qquad
 \bar m\le5B+2B^2/l .
$$
Esta forma de (11) sirve también cuando el grado crece con $n$.

### 3.3. Factores, altura y rectas

Para $d\ge2$ y más de $32d^2$ puntos asignados, en grado $32d$ hay $J'=H_2(32d)$ columnas y rango $m'\le J'-H_2(31d)$, de donde $m'/(J'-m')\le63/961$. Evaluar los coeficientes de $[0,n^{10d}]$ en $m'$ filas independientes produce $\le(3J'n^{10d}n^{32d})^{m'}$ imágenes. Son menos que las entradas, por $3J'\le n^d$ uniformemente para $n$ grande y $33\cdot63/961<10$. Restar dos entradas da un polinomio no nulo que se anula en todos esos puntos. Tiene a $G$ como factor por el recuento de §3.1 y el cociente es entero por Gauss.

Para $f=c\prod(X-\alpha)$ uso su medida $|c|\prod\max(1,|\alpha|)$. Es multiplicativa y cada coeficiente queda acotado por $2^{\deg f}$ veces ella. Reemplazar cada raíz exterior por $1/\bar\alpha$ multiplicando por $|\alpha|$ conserva el módulo en el círculo. El coeficiente principal resultante tiene módulo igual a la medida y queda acotado por el máximo allí, por la integral de Fourier. Escribo el múltiplo como $GC$. Para $|X|=1$, aplicándolo en $Y$ y escribiendo $G_i,C_j$ para los coeficientes en esa variable, sale $|G_i(X)C_j(X)|\le2^{32d}J'n^{10d}$, también si alguna especialización es nula. Para $C_j$ no nulo su medida en $X$ es $\ge1$. Repetir en $X$ da
$$
 \|G\|_\infty\le 2^{33d}J'n^{10d}\le n^{11d}
$$
eventualmente, porque $J'=O(d^2)$ y $(2^{33d}J')^{1/d}$ está acotado.

El numerador $\mathcal K=G_Y^2G_{XX}-2G_XG_YG_{XY}+G_X^2G_{YY}$ tiene grado $\le3d-4$. Un factor irreducible de grado $\ge2$ solo en $X$ no tendría puntos racionales, luego $G_Y\ne0$. Como a lo sumo $d(d-1)$ de los puntos asignados anulan $G_Y$, hay una gráfica local por un punto racional con $f''=-\mathcal K/G_Y^3$. Si $G\mid\mathcal K$, la gráfica contendría un segmento de su tangente racional y daría un factor lineal. Por tanto se apartan a lo sumo $3d^2$ puntos con $\mathcal K=0$. En los restantes cada derivada necesaria vale en módulo $\le H_2(d)d^2 n^{12d}\le n^{13d}$, de modo que $0<|\mathcal K|\le n^{40d}$.

Si $\bar G=(Y+tX-w_q)C'$ en la reducción afín, en el punto marcado el gradiente es $C'(X,Y)\,(t,1)$. La derivada segunda en dirección $(1,-t)$ se anula módulo $q$. Así $q\mid\mathcal K$ aun cuando $C'$ se anule. Al haber una sola marca por primo en cada fila, se han quitado a lo sumo $40d/u<109d$ marcas por fila. **No se multiplica por $K$.**

En una recta $AX+CY+E$ con dos puntos, el producto vectorial primitivo da $|C|\le n$ y $|E|\le2n^2$. Si $q\mid C$ el factor modular indicado es imposible, incluidas las verticales. En otro caso para la marca retirada se requiere
$$
 q\mid C(z_e+tpr)+E=(Ct-A)pr .
$$
El entero no nulo tiene tamaño $\le3n^2$ y da $O(1)$ primos por índice. Puede ser cero en un solo índice. Ahí se paga el tope $n^{0.190}$ de visitantes fuera de $H$. En total se pierden $O(K+n^{0.190})=o(B)$ marcas. Esta distinción también permite reemplazar $K$ por el número de índices examinados para el coste de las rectas en §6.5 de la fuente.

### 3.4. De la media a la cola

Para el umbral $T\ge512 B$ tomo $l=\lceil24 B^2/T\rceil$. Si queda una pareja con $m_e>T$ se tiene $B^2/T\ge K$, luego $l\le B$ eventualmente y $l\ll B^2/T$. El máximo de la media en un grupo completo de marcas restantes es menor que $T/3$, pues $5/512+2/24<1/3$. Las retiradas por fila no apartada cuestan también menos de $T/3$, por $3\cdot109<512$ y la cota de las rectas.

En el plano no puede haber un grupo completo de puntos con $m_e>T$. Una ecuación racional de grado $\le l$ los contiene. Asigno cada punto a un solo factor irreducible primitivo, con $\sum d\le l$. Se apartan las componentes con $\le32d^2$ puntos y en las demás se calcula la altura antes de retirar curvaturas nulas. No puede haber rango completo entre los restantes de cada factor. Quedan $\le dl$ puntos por factor y en total $\le35\sum d^2+l\sum d\le36l^2$. Esto da $\#\{e:m_e>T\}\ll B^4/T^2$ en (9) con constantes uniformes. La suma de $2T\,O(B^4/T^2)$ sobre umbrales diádicos desde $512B$ es $O(B^3)$. En particular es posible tomar $C_2=512$ eventualmente, con $C_1$ elegido como en la fuente.

La suma sobre bloques de esta cola es
$$
 \ll L^{-3/2}\sum_{P_1\ge n^u/2}(n/P_1)^{3(1+b)/2}
              \sum_{R_1\gg(n/P_1)^a}R_1^{-3/2}
 \ll n^{0.95478705}L^{-3/2}.
$$
Se usan dos series geométricas. Pagar en su lugar el máximo por el número de bloques perdería el margen logarítmico de (24).

Con $\gamma=(b-1/2)(1-u)=0.056889$ y $\rho=1-3(1-u)(1+b-a)/2=0.04521295$, la puntuación baja total es $\sum_{p\in P}\sum_{r\in A'_p}J_pm_{pr}/(p M_p)$. Los términos por encima del umbral cuestan $O(J_{\max} n^{-\rho}L^{-3/2})$. En los demás
$$
 B\ll \sqrt{M_p^{1+b}/(rL)},\qquad
 rB/M_p\ll M_p^{b-1/2}/\sqrt L\ll n^\gamma/\sqrt L .
$$
Sumar con $J_p/(pr)$ prueba (12), con $\Sigma_A=\sum_p(J_p/p)s_{A'_p}$. El argumento es uniforme en la elección de las parejas y los restos coherentes.

## 4. Inversa y centro común

Uso solo $Y>\mu_{0,p}+\epsilon/2$, nivel no negativo, $J_{\max}\le n^{0.04}$ y $\Sigma_A\le n^{-\gamma+o(1)}$. Para justificar el $o(1)$ en el exponente, fijo $0<\eta<b-a$ y restrinjo los visitantes a $q\le M_p^{b-\eta}$. En (9) sustituyo $b$ por $b-\eta$ en el presupuesto de etiquetas, manteniendo el mismo $H$ y los auxiliares hasta $M_p^b$. El exponente inferior de $B$ sigue superando $0.2637606$ aun restándole $(b-a)(1-u)/2$. El exponente de $M_p$ en $rB/M_p$ baja en $\eta/2$. La cola sigue siendo $o(1)$ por $0.04<\rho$. Por (12) y Markov, los aciertos sin centro en esta restricción pesan $o(1)$. Las parejas omitidas pesan a lo sumo $s_P\log(b/(b-\eta))+o(1)$. Primero se pasa al límite en $n$, luego en $\eta$.

Si se acierta en masa $T_{R_0}-o(1)$, en $P\times Q_0$ los rectángulos de (7) satisfacen
$$
 s_P s_{Q_0}-o(1)\le\sum_x s_{P_x}s_{Q_x\cap Q_0}
 \le s_{Q_0}\max_x s_{P_x} .
$$
La masa de $Q_0$ tiene límite positivo. Hay un centro $x_*$ con $s_{P_{x_*}}=s_P-o(1)$, único a esa escala ya que dos sitios comparten como máximo dos primos. Al regresar a todos los $F_p$, las filas ajenas a $P_{x_*}$ cuestan $o(1)$ y en las restantes casi toda la masa acertada debe usar $x_*$. Es (14), en **masa recíproca**. Si los visitantes ensayados son los verdaderos, el cobro de centros de §2 y la suma de las longitudes dan $\mathcal U=s_P s+o(1)$. En particular sirve para las selecciones terminales de grado si su masa media satisface la tasa requerida. En efecto, por la condición de parada y $J_p=1$ solo se arriesgan las parejas con $q\in A_p$, de masa $\sum_p s_{A_p}/p=o(1)$. Una hipótesis meramente $o(1)$ sobre $\mathcal U$ no da esa tasa en (5).

Para la falsación de §4.1 se eligen todas las clases por un mismo entero $x_*$. En una fila de longitud $M$, con $m$ auxiliares, el valor de cada visitante aún libre es $qm/M$. La última admisión da $m\le1+(\epsilon+0.012)M^{1-a}$. Entre los $\gg M^a/\log M$ primos iniciales de $(M^a,CM^a]$ queda alguno fuera, por lo que $m>\epsilon M^{1-a}/C$. En el paso $i$ se tiene $1/r_i\ge(i-1)/((\epsilon+0.012)M)$. Sumando y usando $1/r_i<M^{-a}$ sale $s_{A_p}\asymp M^{1-2a}=M^{-0.166}$ en cualquier orden. El segundo momento medio tiende a cero por §2.

En los $q>M^a\log M$ la señal verdadera es $\ge q(m-1)/M\gg\log M$. Toda clase falsa evita el centro y puntúa $\le1+q/M$. Los máximos siguen siendo estrictos bajo el error (A2), en masa $s-o(1)$. En la segunda selección, cada candidato encuentra a lo sumo un sitio ya ocupado y $q/M=o(1)$. Por tanto se acepta todo $F_p$. La prueba $V$ solo encuentra el centro, de coste $J_pq/M$ a lo sumo. Una opción verdadera por primo e incluso máximos únicos son compatibles con la unión máxima a primer orden.

## 5. Qué aportan otros sitios desde el centro

Supongo $J\le n^{0.04}$ entero común y una partición de $R_0$ con $\max_j J s_{C_j}\le\tau+o(1)$, $\tau=\log(h/\ell)$. El reparto sucesivo al lote más ligero deja diferencia máxima $\le2n^{-\ell}$, suficiente para (16). Cada fila elige un lote y sus dos subconjuntos de auxiliares en él. Fijo los $w_q$ que realizan el máximo de $\mathcal M_{Q_0}$ y los completo fuera de $Q_0$. También pueden elegirse al final las clases auxiliares y los orígenes, respetando la coherencia de cada papel.

Para $x\in[1,n]$ y un auxiliar $r$, los encuentros adicionales requieren $kpq\equiv z_r-x\bmod r$, $k\ne0$, $x+kpq\in[1,n]$, $q\ne r$. Si $z_r\equiv x\bmod r$ son imposibles por $0<|k|<r$. Para el otro caso rehice (18) con $S\subset P$, $T\subset Q_0$ arbitrarios. Divido ambos rangos en $O(L^2)$ intervalos de razón $1+1/L$ por rango. En una caja de extremos inferiores $P',Q'$ se amplían los dos recorridos de $|k|$ hasta los pisos de $(n-x)/(P'Q')$ y $(x-1)/(P'Q')$. Siguen siendo menores que $r$ y sus longitudes suman a lo sumo $(n-1)/(P'Q')$. El carácter principal aporta en total a lo sumo $(1+O(1/L))n s_S s_T/r$, por los cocientes de extremos y $r/(r-1)$.

La ortogonalidad multiplicativa se obtiene diagonalizando las traslaciones unitarias del grupo de unidades. Cada vector propio común es proporcional a un carácter por su valor en el neutro. Para un carácter no principal extendido por cero, la transformada aditiva se anula en cero y tiene módulo $\sqrt r$ en las demás frecuencias por cambio de variable y Parseval. Inversión y suma geométrica dan $O(\sqrt r\log r)$ para el intervalo de $k$. El promedio cuadrático sobre caracteres de la suma en $p$ es $\le|S|$, porque $p<r$ eventualmente. El de $q\ne r$ es $\le(1+2n^h/r)|T|$, contando repeticiones de residuos. Cauchy en los caracteres y suma en las cajas dan el error $O(L^5\sqrt{(r+2n^h)|S||T|})$ de (18).

En un rectángulo de (7), el punto común $x$ aporta a $V$ solo $Jq/M_p=o(1)$ aunque muchos auxiliares lo visiten. Para pasar hace falta $>1/4-o(1)$ fuera de él. Se puede entonces ampliar a todos los auxiliares del lote y contar con multiplicidad. Con $S=P_x\cap\{p:j(p)=j\}$, $T=Q_x\cap Q_0$ el factor de (18) es $(1+o(1))J/n$. Por (16) la parte principal sumada es $\le(\tau+o(1))T_{Q_0}$. Cada $r$ está en un solo lote y la suma sobre centros de $\sqrt{|S||T|}$ cuesta $\le\sqrt{|P||Q_0|}$ por disjunción. El error total es $O(L^5 J n^{0.929978-1})=o(1)$.

Al dividir por $1/4-o(1)$ se obtiene la contribución $\le4\tau T_{Q_0}+o(1)$ de los rectángulos. La desigualdad $4\tau<4(h/\ell-1)<1/20$ es estricta. Fuera de ellos se usa (12), con coste $O(n^\gamma\Sigma_A/\sqrt L)+o(1)$, o §4 para la tasa subpolinómica. Así resulta (17). **El 5 % limita el término de los centros.** Para el máximo completo queda el término de los auxiliares fuera de esos centros.

## 6. Muestras, poda y ventanas

### 6.1. Orden de elección en (19)

Las clases verdaderas y las selecciones $A_p,B_p$ se fijan antes de asignar colores independientes y uniformes por etiqueta. En la primera variante hay $J_p=J\le n^{0.04}$ colores. En la breve $J_p$ es la mayor potencia de dos $\le M_p^{1-b}/L^4$ y se reduce el color uniforme módulo $J_{\max}$ a cada $J_p$. En particular
$$
 n^{0.259038}/L^4\ll J_{\min}\le J_{\max}\ll n^{0.259161}/L^4
$$
en la variante breve. En las dos variantes, después del sorteo se pueden elegir los lotes simultáneamente por fila. No se une la probabilidad sobre los perfiles de clases.

Para sumandos independientes en $[0,H']$ de media total $y$, la misma cuerda de §1 con $t=\pm1/(2L)$ da probabilidad $\le2\exp(-1/(2H'L^2))$ de error mayor que $(1+y)/L$. Basta $H'\ll L^{-4}$ al unir una cantidad polinómica de consultas. En $Y$ se cumplen independencia entre auxiliares, tope $J_pq/M_p\ll L^{-4}$ y media igual a la consulta original. En $V$ se elige **antes** un testigo por sitio alcanzado por $B_p\setminus\{q\}$. Son distintos por $prq>n$. Su lectura con peso $J_p$ estima sin sesgo la cuenta inicial y da una minorante de la cuenta muestral con todos los testigos. Esta última puede tener sesgo positivo.

Se obtiene (20) para todos los lotes y $q\notin A_p\cup B_p$ verdaderos, pues las señales previas son $>\mu_{A_p}+\epsilon$ y $>1/2$. La precisión de $Y$ implica también (2)–(3) con la realización original, incluso si luego solo se conservan sublistas. En (21) cada aporte está acotado por $2J_{\max} n^{-\ell}\ll L^{-4}$. Lo mismo vale en las dos selecciones por fila. En particular $\Sigma_A\le2\mathcal U+o(1)$. En la variante breve la cuenta de etiquetas tiene media $\ll M_p^{2b-1}L^3$ y se puede dividir por esta cota antes de aplicar la concentración. El registro de etiquetas, clases, nivel, origen, pertenencias y poda cuesta $M_p^{0.180+o(1)}$ bits por fila. Es una cuenta local previa a la posible descripción de borrados arbitrarios de §6.5 de la fuente.

### 6.2. Poda con las dos reglas de columna

Una arista $(p,r)$ retirada cuesta fuera de $H$ a lo sumo $J_p m_{pr}/(p M_p)$ en cada prueba. Toda pérdida de un sitio en $V$ elimina al menos una incidencia. Al retirar las aristas de un vértice de grado positivo inferior o igual a su umbral, se paga ese umbral una sola vez. Las cotas son por vértice y admiten cualquier orden.

Para $m_{pr}\le C_2B$, en la variante breve obtengo por (13)
$$
 \frac{J_pm_{pr}}{pM_p}\ll
 \frac{1}{pL^{9/2}}\sqrt{\frac{M_p^{1-b}}{r}}
 \le\frac{M_p^{-0.0865}}{pL^{9/2}} .
$$
Al pasar a la columna se usa $\sqrt{rM_p^{1-b}}/p\ll n^{-(3u-1)/2}$ y la cota es $O(n^{-0.05185}/(rL^{9/2}))$. Así se pagan los dos primeros umbrales de (22) por suma de recíprocos. Con un mismo entero $t$ uso $O(J_p n^{\gamma-u}/(r\sqrt L))$. Cada módulo $J'$ posible aporta a $\sum_r\max_{p:r\ {\rm usado}}J_p/r$ a lo sumo $\tau+o(1)$ por (21) con el color $t\bmod J'$. Hay $O(L)$ módulos. Esto paga $n^{0.311011}/L$ por auxiliar con coste total $O(1/\sqrt L)$.

Para $J$ común el coste por fila se acota con $O(J M_p^{-(1+a-b)/2}/(p\sqrt L))$ por arista. En columnas se usa el mismo coste $O(J n^{\gamma-u}/(r\sqrt L))$ anterior. Se pueden pagar $M_p^{(1+a-b)/2}/J$, $n^{u-\gamma}/J$ y, con el mismo lote, $n^{u-\gamma}$, usando (16) en el último caso.

**Cola.** Con $J\le n^{0.04}$ vale directamente (12). En muestras breves se fijan antes de los colores
$$
 g_p=M_p^{-1}\sum_{r\in F_p,\ m_{pr}>C_2B}m_{pr},
 \qquad \sum_p g_p/p\ll n^{-\rho}L^{-3/2}.
$$
En cada lote la versión con pesos $J_p$ tiene sumandos de tamaño $\le J_p|F_p|/M_p\ll L^{-5}$. Por tanto se acota **todo** el lote por $g_p+(1+g_p)/L$ a la vez para todos los $p,j$. Con peso $1/p$ cuesta $o(1)$ en total. Multiplicar la cota inicial por $J_{\max}$ o condicionar en las aristas que sobreviven no daría esta conclusión.

Para (19) las dos selecciones iniciales cuestan $\le5\mathcal U+o(1)$, y las consultas verdaderas que tocan $H$ cuestan $\le\mathcal U+o(1)$. En el resto, por Markov, los descensos mayores que $\epsilon/4$ en $Y$ o $1/8$ en $V$ cuestan masa $o(1)$. Esto prueba (19) con las listas finales,
$$
 \sum_{p\in P}\frac1p\sum_{q\in F_p}
       \frac{1_{z_q\notin\mathcal L_{pq}}}q\le6\mathcal U+o(1).
$$
Si $\mathcal U=o(1)$ las filas vacías pesan $o(1)$ en cualquiera de los grafos por la masa positiva de $Q_0$.

Para (23) fijo los máximos **iniciales** y construyo $H$ con ellos. El término de centros se paga por §5 sin restringir $\Sigma_A$. Fuera de los centros la poda cuesta $o(1)$ por la variante determinista de $J$ común. Los mismos máximos iniciales dan una cota inferior del nuevo máximo a umbrales $\mu_{0,p}+\epsilon/4$ y $1/8$. No se necesita que el nuevo máximo se realice en esos restos.

### 6.3. Lotes disjuntos y máximos tras el sorteo

Si se distribuye antes la masa de las filas en $J_{\min}$ partes por la regla de la parte más ligera, cada una pesa $\le s_P/J_{\min}+n^{-u}$. Dos enteros distintos en $[0,J_{\min})$ son incompatibles también tras reducir a los módulos de las dos filas, por divisibilidad. Para $k\to\infty$ con $k\le L^4/16$ y $k\xi_n=o(1)$, donde $\xi_n$ es el defecto de (19), en $k$ extracciones independientes de filas con peso $1/(p s_P)$ el riesgo de repetir lote es $O(k^2(1/J_{\min}+n^{-u}/s_P))=o(1)$. La masa esperada de visitantes de $Q_0$ perdidos en alguna es $\le k\xi_n/s_P$. Se pueden fijar filas con lotes disjuntos y pérdida conjunta $o(1)$.

Para cada $q$ admitido por las $k$ filas, $V>1/4$ exige más de $M_p/(4J_pq)\ge L^4/4$ sitios distintos en cada una. Dos filas comparten para ese $q$ a lo sumo un sitio por $pp'q>n$. Borrar como máximo $k-1$ por fila deja más de $L^4/8$ y permite tomar todos los auxiliares distintos para **ese** $q$. No se exige la disjunción entre consultas distintas.

En (24)–(25) se permiten registros elegidos al final, colores equilibrados según (21), un número finito de lecturas con pesos no negativos de suma uno y subconjuntos y niveles no negativos por lectura. Los orígenes por fila y auxiliar y el visitante $w_q$ se mantienen comunes. Para pesos $\pi_i$ y lotes elegidos $j_i(p)$ se exige $J_p\sum_{i:j_i(p)=j}\pi_i\le n^\rho$ para cada $p,j$. Se calcula $\mathcal N$ como $\mathcal M_{Q_0}$ reemplazando el indicador por la media de sus valores en cada lectura. Al tomar la maximización fuera de la media se puede usar un solo $H$ y una sola cola. Si $a_{pr}$ es $J_p$ por la frecuencia ponderada de leer el lote de $r$ en $p$, cero fuera de $F_p$, entonces
$$
 a_{pr}\le n^\rho,\qquad \sum_r a_{pr}/r\le\tau+o(1).
$$
La cola media cuesta $O(L^{-3/2})$ por la primera cota. Las aristas de poca carga se pagan por cada lectura, con (22) en la primera línea de (25) y con (13) y la masa media en la segunda. En los centros aplico (18) integrando las restricciones $a_{pr}>z$ en $0\le z\le n^\rho$ para cada $r$. El principal cuesta $\le(\tau+o(1))T_{Q_0}$ por la segunda cota. En el error se admite $n^\rho$ porque $\rho+0.929978=0.97519095<1$. El propio centro solo cuesta $O(L^{-4})$ en $V$. Se obtienen las dos líneas de (25). Sobre $4\tau T_{Q_0}+o(1)$ se paga o bien $\mathcal N^-$, que aplica la misma operación a las listas podadas en cada lectura y con los umbrales de (23), o bien $O(n^\gamma\bar\Sigma_A/\sqrt L)$, donde $\bar\Sigma_A$ es la masa media previa a la poda. Para el margen subpolinómico se recorta $q$ como en §4.

Con $D=\lceil J_{\max} n^{-\rho}\rceil\ll n^{0.21394805}/L^4<J_{\min}$ eventualmente, pesos iguales y $D$ lotes distintos por fila se cumple (24). Un entero común por lectura permite la tercera regla de (22) en cada lectura por separado. Para las clases prefijadas (19) es simultánea y se puede promediar con cualquier elección posterior de lecturas y pesos. Una sola lectura breve con orígenes libres elegidos al final sigue fuera de (25).

### 6.4. Borrado de ventanas

Fijados antes del sorteo $\omega=(2-3b)(1-v)=0.145314$ y $0.020\le\alpha\le\omega$, sean $H_0=\lfloor n^\alpha\rfloor$ y $h_0=\lfloor n^{(\omega-\alpha)/2}\rfloor$. La partición en cada bloque doble tiene $O(K/H_0)$ partes de cardinal $\le H_0$. Para (19) se fija antes de los colores. Para (23) y la primera línea de (25) puede elegirse al ver los datos, **una misma partición por bloque para todas las lecturas**. Se pueden borrar hasta $2h_0$ partes por pareja, sin variar en $q$. En la partición regular cualquier intervalo de $H_0$ índices intersecta a lo sumo dos partes, incluso al recortar extremos. Se admiten así las $h_0$ ventanas elegidas al final por pareja, prueba y lectura.

Restringida la cuenta de §3 a una parte, el presupuesto cambia a $B_0^2=C_1H_0(n/P_1)^b/L$. Se tiene
$$
 B_0\gg n^{0.1941697}/\sqrt L,\qquad
 H_0\le n^{0.145314}\ll n^{1-v-h}\ll K.
$$
Para el coste de las rectas ahora basta $O(H_0+n^{0.190})=o(B_0)$ aunque los índices estén dispersos. Si se supera el umbral $T$, $B_0^2/T\ge H_0$ por el número de visitantes. Sigue valiendo la prueba de (9).

Se pagan las colas en **todas** las partes antes de escoger cuáles se borran. Su coste en marcas está acotado por
$$
 \sum_{P_1,R_1} O((K/H_0)B_0^3)
 \ll L^2 n^{1-u-\ell+3h/2+\omega/2}
 =L^2 n^{0.8958261}.
$$
Para (19) en una misma arista estas partidas suman $\le|F_p|$ por unicidad de la marca de $q$. Se repite por tanto la concentración de $g_p$ con los mismos topes. Para las garantías deterministas se admite incluso el factor $n^\rho$ después de promediar, pues $0.8958261+\rho<1$. En el resto, por (27),
$$
 r h_0 B_0/M_p\ll n^{\omega/2}M_p^{3b/2-1}/\sqrt L
 \ll 1/\sqrt L .
$$
Al sumar con $J_p/(pr)$ se usa (21). La pérdida de sitios de $V$ sigue dominada por la de incidencias retiradas. Las aristas ya sin sitios se pueden quitar gratuitamente. Las que salen por grado se pagan como antes aun si tienen huecos. Se usa una sola vez la holgura de los umbrales sobre la pérdida combinada. La cuenta simultánea explica por qué las elecciones posteriores de las ventanas no cambian la cola presupuestada.

Los dos extremos dan una ventana de $\lfloor n^{0.145314}\rfloor$ posiciones o hasta $\lfloor n^{0.062657}\rfloor$ de longitud $\lfloor n^{0.020}\rfloor$. Una de longitud $\lfloor n^{0.881}\rfloor$ en el intervalo original contiene $\le1+2n^{0.881-u-\ell}$ posiciones de la progresión, admisibles pues $u+\ell+\omega=0.8815534$.

## 7. Reconstrucción de (28)–(33) y alcance para el #688

Fijo $Z\ge1$ constante. Uso las clases verdaderas completas, $w_q=z_q$ y $J_p=1$. Sea $K_e^*=M_p/r$. En cada $e=(p,r)$ las marcas $\mathcal T_e$ son los $(q,t)$ con $q\ne r$ de $F_p$ que aciertan en $z_e+tpr\in[1,n]\setminus H$. Solo se admiten $ZK_e^*<m_e\le C_2B$. El umbral inferior está expresado en longitudes **nominales** $K_e^*$, que difieren de las reales en menos de uno. Si se quiere excluir literalmente toda media real $\le Z$, basta aplicar el resultado con $2Z$ para $n$ grande. El tope explícito $\sqrt{K(n/P_1)^b}$ amplía el conjunto admisible eventualmente y solo aumenta el máximo.

Cada consulta $p,q$ puede señalar en total $\lfloor\epsilon M_p/q\rfloor$ primeras marcas entre todos sus $r$. Por cada $(q,t)\in S_e\subseteq\mathcal T_e$ se cobra el número de marcas $(q',t')\in\mathcal T_e$ con $|t'-t|>h_*$ dividido por $K_e^*$. El máximo $\mathcal D_n(Z)$ es el mayor pago total dividido por $n$ entre las elecciones admisibles. Los segundos encuentros pueden reutilizarse, de modo que el máximo de (30) se obtiene ordenando por pago individual en cada consulta. Para su cota inferior uso los pasos siguientes.

1. En $q\notin A_p$, el criterio terminal da más de $\epsilon M_p/q$ auxiliares que encuentran a $q$. Cada uno encuentra un solo sitio. Descarto las consultas que tocan $H$ y señalo exactamente el cupo en las otras. Los descartes por pertenecer a $A_p$ y por $H$ pesan juntos $\le3\mathcal U+o(1)$. El coste de los pisos es $\le\sum_p|F_p|\ll n^{v+h}=o(n)$ y $pM_p/n=1+o(1)$ uniformemente. Se parte así de al menos $n(\epsilon T_{R_0}-3\epsilon\mathcal U-o(1))$ marcas.
2. En la cola superior se pierden $o(n)$ por (9). Para el corte inferior uso
$$
 \sum_{p\in P}\sum_{r\in A_p}K_e^*=\sum_p M_p s_{A_p}\le2n\mathcal U .
$$
Se pierden por ello $\le2Zn\mathcal U$ marcas. Llamo $S_e$ a las primeras restantes. Cumplen simultáneamente (28) y (29).
3. Sea $b_e$ el mínimo de primeras marcas que sobreviven en $e$ al borrar una ventana de $\lfloor n^\omega\rfloor$ índices. Cobro la peor de cada pareja. El cálculo de (26)–(27) con $J=1$ cuenta todas las marcas retiradas de $\mathcal T_e$ y cuesta $o(n)$ en total. No requiere sorteo ni que las $S_e$ se hayan fijado antes.
4. Si $h_*=\lfloor(\lfloor n^\omega\rfloor-1)/2\rfloor$, el intervalo centrado en cualquier primera marca con radio $h_*$ tiene longitud a lo sumo $\lfloor n^\omega\rfloor$. Aun cuando la longitud prevista sea par o se recorte un extremo, sobreviven al menos $b_e$ primeras marcas. Sirven también como segundas marcas. Este argumento usa la definición del mínimo. No suma costes de una ventana nueva por cada primera marca.

Escribiendo $A_n=(\epsilon T_{R_0}-(3\epsilon+2Z)\mathcal U-o(1))_+$, con error sustraído no negativo, se tiene
$$
 \begin{aligned}
 nA_n&\le\sum_e b_e,\\
 n\mathcal D_n(Z)&\ge\sum_e |S_e|b_e/K_e^*
                 \ge\sum_e b_e^2/K_e^*,\\
 (\sum_e b_e)^2&\le
 \left(\sum_{e:S_e\ne\varnothing}K_e^*\right)
 \left(\sum_e b_e^2/K_e^*\right)
 \le2n^2\mathcal U\mathcal D_n(Z).
 \end{aligned}
$$
La primera suma de pesos en Cauchy solo se extiende a aristas de $A_p$. Esto prueba (31), incluido el caso de suma vacía. Cada pago usa cuatro primos distintos, ya que el visitante inicial no puede reaparecer en el segundo sitio por $prq>n$.

Se tiene $T_{R_0}\to T_*=s\log(v/u)>0$. Por tanto $\mathcal U\to0$ exigiría $\liminf\mathcal U\mathcal D_n(Z)\ge\epsilon^2T_*^2/2$ para cada $Z$ fijo. Si algún $Z$ fijo diese $\mathcal D_n(Z)\le C$ para todas las asignaciones y $n$ grande, entonces o bien $\mathcal U\ge\epsilon T_*/(2(3\epsilon+2Z))$ o bien $A_n\ge\epsilon T_*/3$ y $\mathcal U\ge\epsilon^2 T_*^2/(18 C)$. El mínimo de esos umbrales serviría como $d_*$ en §2.

En (33) para $x=z_e+tpr$, poner $d=t'-t$ enumera exactamente los segundos índices admisibles. La congruencia de $q'$ se puede dividir por $pr$ y el conjunto de desplazamientos tiene tamaño $\le K_e^*+1$. Así la parte principal tras normalizar y sumar con (29) es $\le(s+o(1))\epsilon T_{R_0}+o(1)$. Esto es una identidad con $H$ calculado de las mismas clases. La discrepancia no queda acotada por independencia. El cociente $B/K_e^*$ en las cotas disponibles puede crecer como potencia, de modo que sigue faltando un ahorro en la segunda línea.

La agrupación de [B-342 §3](../../packets/filas_desiguales/informe.md) se refiere a etiquetas en otras franjas. Aquí el borrado agrupa índices de una progresión común. [B-324](../../packets/descuento_general/alcance.md) requiere masa explicada y presupuesto de listas. [B-345](../../packets/semilla_global/informe.md) y [B-346](../../packets/etiquetas_previas/informe.md) tratan la reconstrucción en bandas globales. La prueba de (31) solo utiliza las clases completas sin esos supuestos. No prueba la cota superior de $\mathcal D_n(Z)$, ni modifica por sí misma la cota general $1/e$.

## 8. Versiones, evidencia y reproducción

**Copia de lectura.** Base reservada `7ad08a350e17b39eefbb5d055334c1e11cb937c1`, cabeza `da8e0127c2b72f48154da47d252c9acce9145166` de `r20/lectura_compartidas350`, con las versiones de estado, prioridad y catálogo 148/15/316. Entre ambas solo cambia la reserva. El SHA-256 del catálogo de la copia es `59e602e623679baa134a270369fcf168971ea70133ad96b173ddb6345e67756d`. Sin remoto configurado. Leí instrucciones, procedimiento, estado, obstáculo, ficha, asignaciones, relevos, evidencia y entradas pertinentes del diario y de los intentos.

**Versiones cotejadas.** Reproduje la versión de producción 148/15/310 en `dfcdcfe3eb7a9d2411788e97eb74251429b1cd0e`, con SHA-256 del catálogo `4bfe01c7e75100c01d15e31e1539041c3c2e324a070e89a6d8cfad60e0338b82`. Confirmé también 148/15/314 en `acbd1176267810e49672d2297939ba6dee33d913`. Mi referencia local `main` pasó de la cabeza de lectura a `01889921ca56bf8b886bea2541ac155a512095dd`, 151/15/317, luego a `ede68f68308255e8aa836dc0d00dedca75e47cf3`, 151/15/318, y al cerrar el cotejo a `035c90f6254c54345c7c2a8ed90be1fdd5613494`, 152/15/318. Se mantienen la ficha, reserva y relevo de productor de B-350. Coinciden los bytes de los dos ficheros de autor, los ocho antecedentes fijados, los diez informes complementarios y los diez controles antecedentes entre la integración de autor, la base de lectura, la cabeza de lectura y esa referencia. Las decisiones posteriores sobre B-347 a B-349 y B-351 y la incorporación de B-352 no entran en la prueba.

**Lecturas.** Cotejé los dieciocho SHA-256 de las dos tablas de §8.1 del [informe original](../../packets/filas_compartidas/informe.md), que identifican los ficheros también para esta lectura. Leí completos los §§1–8 y el verificador de B-350, las ocho fuentes fijadas, incluidos la prueba, el alcance y el dictamen con el anexo A de B-344. De los complementos examiné los argumentos pertinentes de B-241 §§1–5 y su dictamen §§1–4, B-229 §2.2, B-330 §2.2, B-161 §5.2, B-163 §4.1 y B-343 §8.2. Consulté pasajes de comparación de B-342 §3, B-345 §1 y B-346 §§6–7. Estas lecturas complementarias son parciales. Las premisas matemáticas utilizadas se reconstruyen en este dictamen.

**Ejecuciones.** Con Python 3.12.14 y Git 2.56.1, desde la raíz de la rama, ejecuté las cuatro modalidades siguientes para cada programa. En la tabla las carpetas sin `lectura_` corresponden a `research/packets/<carpeta>/verificar.py` y las tres restantes a `research/reviews/<carpeta>/control.py`. Las dos últimas columnas dan los primeros 16 dígitos hexadecimales del SHA-256 de la salida estándar.

~~~sh
python3 -B "$p"
python3 -B -O "$p"
python3 -B "$p" --self-test
python3 -B -O "$p" --self-test
~~~

| Carpeta | SHA-256 del programa | Ordinario | Adverso |
| --- | --- | --- | --- |
| `filas_compartidas` | `215187ca898cd364aa0303ad3e7a66b5cb4bb64e79ec520122501be8fc517122` | `71b83147470af576` | `5c0a6caeeb90002f` |
| `ternas_bidireccionales` | `8c19cb61706a7c686277ca3c8b69896256fa312cfabd6f66e2c9bedcd919eef4` | `8c086814db6f12fa` | `eed7543a6bbe45ca` |
| `patrones_cubos` | `1bcfb2692108e235ede19bb6c2410b056d0647e3c1978cf7bf05123b6275003e` | `886914f139485b1c` | `79d6e8c2ab1259bc` |
| `filas_desiguales` | `72c17537d2d20e592c0ef9b82315aa29836a2e9e55cb7606b60afe998ee04b78` | `741b59da1d7a0e44` | `7ccfef3df95917db` |
| `descuento_general` | `0a867dce319e9d72748b9781f23ed1438d1b693609c075fe5437b78b5b9a0f06` | `029e2245a1d19cdf` | `83cff0b2521c7fee` |
| `poisson_altos` | `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9` | `4daff635718e683a` | `8b0d0268b42e2221` |
| `curvatura` | `c74fc50bc15f528ee0d5b51ef43e0b6472a5f743c32a9d4cbe2c4ce83e54464e` | `8d7251fc446fa2a1` | `62e5d511be513511` |
| `brecha_parejas` | `74cf6e6481c067f5fbc5c689701cb938c0734e75d11ebd9ba09309a23f564bb8` | `8aa7df2ee4d4473c` | `b8f7bf2bc88b5b11` |
| `vecinos_fijos` | `f548c62464585ba65931783cc1b353936ec95dfe8ce2933ec9b7936935c27213` | `3441b72c94807a1e` | `1ab22e14e88b034a` |
| `lectura_ternas344` | `d34142503df404b48b6880cfd159b09a07987768dcdbc82f6f20efaee0b5bcc8` | `122567c70501c6bc` | `d0d33b410a4b7303` |
| `lectura_curvatura` | `d4123eb4efb7e34450de11f0efc098b4558c5271355f10da2422fad8b9dde8f9` | `40830c3886cf80cd` | `45b3e117524e8b4d` |
| `lectura_compartidas350` | `435c4a221130cbd84ef5ea661579ea7dabbe434e9ba95c948587eddda546871b` | `17527db62612b0ab` | `68311f7ccdb3a20c` |

En las 48 ejecuciones, `CONTROL_OK` y código 0 en ordinario, `VIOLATION:` y código 10 en adverso, sin salida de error. Las salidas coincidieron byte por byte con y sin optimización en cada caso. Impuse por proceso siete segundos de pared, siete de CPU y $2\,000\,000\,000$ bytes de espacio de direcciones. El mayor tiempo de la serie fue inferior a 1.9 s, el del [control independiente](control.py) inferior a 1 s y el pico de los hijos 35 172 KiB.

Reproduje ambas salidas de §8.2 de B-350. La ordinaria tiene SHA-256 `71b83147470af576433ced661078e5520fa6b48d84aa76b2e7776e40eb958350`, igual al [recibo](../../packets/filas_compartidas/gate0_receipt.json). En $n=6901$ los umbrales y franjas son de prueba. En $n=1005000000$ se calculan las franjas exactas. La negativa conserva los máximos locales y rompe la compatibilidad de (4) en el primo 2207.

Las salidas de este lector son

~~~text
CONTROL_OK (16, '904259/20000000', '72657/500000') (6, 30) (44225, (3, 2), (25, 10), (80, 25), (5, 0)) (((978155, 974343, 973079), 15), ((978155, 974343, 973079), 15), ((978154, 974342, 973078), 15)) (24576, 8400, ('193/4', '975/16')) (1728, 1260) (12, 17, 4, '151477/2579980000', '449573/6449950000') (47, 31, 11, '1439/24807500', (18, 2))
VIOLATION: valoración del menor 17 5 < 25
~~~

* Las 16 combinaciones de extremos usan racionales. Se comprueban 44 225 sumas de niveles y dos casos de rectas con entero no nulo o cero. Para los menores se usa la fórmula de Leibniz por subconjuntos, independiente de la eliminación del productor. En el plano sale valoración 3 frente a cota 2. En la parábola $X=223+(Y-2)^2$ se alcanzan exactamente 25 y 10 con una y dos rectas del mismo primo. Al caer el grado afín en la reducción se obtiene 80 frente a 25.
* En $(Y-2)^2-17^2(X-223)=0$ la recta $Y=2$ es doble módulo 17. El menor en once puntos tiene valoración 5. Con el descarte debido se exige cero. La negativa conserva esa recta y aplica el mismo control, que falla al exigir 25. Las curvas prueban el paso algebraico, sin exigir que todas sus abscisas sean productos de dos primos.
* Con $n=3\,000\,000\,000$ y los exponentes exactos, hay tres filas y 35 visitantes del núcleo. Se prueba el centro en ambos extremos y en un múltiplo de una fila y un visitante. En cada caso hay 15 visitantes comunes rechazados con máximo estricto en todas las filas incluso bajo el error (A2).
* En $n=1\,300\,000$ se usan otras franjas, las filas $131,137,139$ y 110 visitantes de $(250,970]$. Se recortan los centros 539851 y 572077, ambos en la fila de 131. Se cotejan las marcas por sitios y por congruencias. Sobre todos los colores de seis auxiliares con módulos dos y cuatro se hacen 24 576 comparaciones, 8400 con más sitios que testigos designados. Al maximizar la cola después del sorteo se ven excesos medios de $193/4$ y $975/16$ marcas frente a la media de un lote fijado, con umbral de prueba diez. Esto distingue insesgamiento y control simultáneo por concentración. En los grafos de tres filas y tres auxiliares se prueban 1728 transiciones de poda con ventanas, con umbrales de grado dos y uno.
* Con $Z=1$, el tope explícito de §7, cupo (29) y longitud siete quedan dos parejas de (28). De 29 primeras marcas de la selección de grado, 12 se pierden por el corte inferior y de las 17 restantes sobreviven cuatro al borrar las peores ventanas. El máximo de (30) vale $151477/2579980000$, estrictamente inferior a $449573/6449950000$ sin los cupos. Se comprueban (33), el máximo por enumeración y la cuenta con costes exactos antes del límite de (31). La última tupla corresponde al anexo.

También ejecuté las comprobaciones locales siguientes.

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_compartidas350/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_compartidas350/control.py
python3 tools/check_public.py
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/filas_compartidas --strict-warnings
python3 -B tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_compartidas350 --allow-no-receipt --strict-warnings
~~~

Pasó la comprobación de diferencias. Para los dos ficheros nuevos se revisó también cada diferencia completa contra el vacío, con código 1 por haber diferencias y sin diagnósticos de espacios. El control local dio `3089 archivos, 522 módulos, 320 lemas y objetivos, 209 investigaciones y 5 reservas. Control local OK.` Ambos controles de paquete dieron `RESULT: PASS (0 error(s), 0 warning(s))`. Para la lectura solo se inspeccionó el programa, sin generar recibo. Los cálculos finitos ponen a prueba pasos concretos. La conclusión asintótica es una revisión de prueba escrita, sin ejecución ni verificación en Lean.

## Anexo del lector

**Propuesta independiente, pendiente de otro cotejo.** Seguí el primer ensayo de §7.1 del autor. Se puede separar el término de las llegadas repetidas sin estimar la discrepancia de (33). Al exigir además primeros sitios distintos, el término que queda en el segundo momento involucra cinco primos y cuatro sitios distintos. Falta su cota superior.

### A.1. Primeros sitios distintos con los mismos cupos

Mantengo todas las clases verdaderas y todos los parámetros de (28)–(30). Llamo $\mathcal D_n^\circ(Z)$ al máximo de (30) restringido a familias en que, para cada $p,q$, los sitios $x_r=z_{pr}+tpr$ de las primeras marcas señaladas son distintos al variar $r$. Cada $r$ ya tiene a lo sumo una primera marca de ese $q$. Propongo que vale
$$
 \big(\epsilon T_{R_0}-(3\epsilon+2Z)\mathcal U-o(1)\big)_+^2
       \le 2\mathcal U\,\mathcal D_n^\circ(Z).
 \tag{L1}
$$

Para probarlo uso la regla de $B_p$ con umbral $\epsilon=1/16$ en lugar de $1/2$. Llamo $C_p$ al resultado. Cada admisión gana $\ge(1-\epsilon)M_p/r-1\ge M_p/(2r)$ sitios nuevos eventualmente. Así $s_{C_p}\le2|U_p|/M_p$. Para $q$ exterior al conjunto terminal hay más de $\epsilon M_p/q$ **sitios distintos** de su clase ocupados por $C_p$. En los que se elijan para (29) se toma un auxiliar por sitio. Son distintos por $prq>n$. Se descartan como antes las consultas que tocan $H$. Al usar $C_p$ en vez de $A_p$, las dos únicas cotas necesarias para los pasos 1–2 de §7 son la de masa y la de marcas al parar. Las dos acaban de probarse. Los recortes conservan la distinción de sitios. Los pasos 3–4 y Cauchy dan (L1).

### A.2. Cuánto cuesta una misma llegada en el cuadrado

Fijo una familia admisible para $\mathcal D_n^\circ(Z)$, una consulta $p,q$ y escribo $M=M_p$, $\Lambda=M/q$. Sea $R$ el conjunto de sus auxiliares iniciales, con $k=|R|\le\epsilon\Lambda$. Para $y\in L_p\setminus H$ y $s'\in F_p\setminus\{q\}$ pongo
$$
 \begin{aligned}
 R_y&=\{r\in R:y\in X_r,\ |y-x_r|>h_*pr\},\qquad b_y=|R_y|,\\
 a_{y,s'}&=1_{y\in X_{s'}}\sum_{r\in R_y\setminus\{s'\}}\frac rM,\\
 P_{pq}&=\sum_{s',y}a_{y,s'},\qquad
 \sigma_{pq}=s_{F_p\setminus\{q\}},\\
 C_{pq}&=\sigma_{pq}\sum_{s'}s'\sum_{y\ne y'} a_{y,s'}a_{y',s'} .
 \end{aligned}
$$
Las llegadas se cuentan en orden. El pago de esta consulta antes de dividir por $n$ es exactamente $P_{pq}$, ya que $r/M=1/K_{pr}^*$ y en $R_y$ no puede reaparecer $q$ como visitante en $y$. Aplico Cauchy en $s'$ con pesos $1/s'$. Así
$$
 P_{pq}^2\le C_{pq}+\sigma_{pq}\sum_{s'}s'\sum_y a_{y,s'}^2 .
$$
Los pesos tienen en cuenta la distinta longitud de las clases. Si $\sum_y a_{y,s'}$ fuera proporcional a $1/s'$, habría igualdad en Cauchy. La desigualdad es determinista.

La contribución de $y=y'$ admite una cota más pequeña que la estimación por el grado máximo en todos los sitios. Distingo dos niveles.

* Para $b_y\le M^{0.22}$, cada $a_{y,s'}\le M^{0.22+b-1}$. Después del factor $\sigma_{pq}s'\le M^b$ se pagan a lo sumo $M^{0.40}P_{pq}\le M^{-0.01}\Lambda P_{pq}$.
* Para $b_y>M^{0.22}$, sea $d$ la suma de esos $b_y$ y $j$ el número de sitios correspondientes. Dos sitios distintos de $L_p$ comparten como máximo un auxiliar, pues comparten ya $p$. Por ello, si $k>0$,
$$
 d^2/k\le d+j(j-1)\le d+d^2 M^{-0.44}.
$$
Como $k\le M^{1-a}=M^{0.417}$, resulta $d\le2k$ eventualmente. Para $k=0$ es inmediato. Sea $D_y$ el número de etiquetas de $F_p$ por $y$ en las clases verdaderas. Al estar fuera de $H$ se tiene $b_y\le D_y\le n^{0.190}$. En este nivel el coste es
$$
 \sigma_{pq}\sum_{y:\ b_y>M^{0.22}}\sum_{s'}s' a_{y,s'}^2
 \le M^{3b-2}\sum_{y:\ b_y>M^{0.22}}D_y b_y^2
 \le 2 M^{-0.23} n^{0.380} k
 \ll n^{-0.024352}\Lambda^2.
$$
Para la última desigualdad uso $k\le\Lambda$, $\Lambda\ge M^{0.41}$ y $M\gg n^{1-v}$, pues $0.64(1-v)-0.380=0.024352$.

### A.3. La cuenta pendiente

Sea $\mathcal E_n(Z)$ el máximo de
$$
 \frac1n\sum_{p\in P}\sum_{q\in F_p}\frac{C_{pq}}{M_p/q}
$$
sobre las mismas familias de (L1). Tomo una que maximiza $\mathcal D_n^\circ(Z)$. La estimación anterior dividida por $\Lambda$ y sumada, seguida de Cauchy con $\sum_{p,q}\Lambda/n=T_*+o(1)$, da
$$
 (\mathcal D_n^\circ(Z))^2
 \le (T_*+o(1))
       \left(\mathcal E_n(Z)+o(1)(1+\mathcal D_n^\circ(Z))\right).
 \tag{L2}
$$
Los errores son uniformes. En consecuencia, si $\mathcal U\to0$, entonces para cada $Z$ fijo
$$
 \liminf \mathcal U^2\mathcal E_n(Z)\ge \epsilon^4T_*^3/4 .
 \tag{L3}
$$
En efecto, por (L1) diverge $\mathcal D_n^\circ(Z)$ y al dividir (L2) por su cuadrado desaparece el error. Por tanto una cota uniforme de $\mathcal E_n(Z)$ para algún $Z$ fijo también bastaría para un margen de primer orden.

Al desarrollar $C_{pq}$, las llegadas $y\ne y'$ comparten el visitante $s'$. Los auxiliares $r,r'$ son distintos, o los dos sitios compartirían $p,r,s'$. Ninguno coincide con $s'$ por la omisión en $a_{y,s'}$. Así son distintos los cinco primos $p,q,r,r',s'$. Los orígenes $x_r,x_{r'}$ son distintos por la selección y ambas llegadas están fuera de $X_q$. En la prueba finita con la nueva selección quedan 31 de 78 primeras marcas tras (28), y once tras las peores ventanas. Hay 18 parejas ordenadas de caminos de auxiliares distintos con llegada repetida y dos con llegadas distintas y visitante final común. Estas últimas usan $p=131$, $q=277$, auxiliares 607 y 613 y visitante 857.

**Primer ensayo pendiente.** Para cada consulta, escribir $x_{r'}-x_r=k_0pq$, $y'-y=j_0ps'$, $y-x_r=dpr$ y $y'-x_{r'}=d'pr'$. Se tiene
$$
 j_0 s'=k_0 q+d'r'-dr,\qquad k_0 j_0\ne0,\qquad |d|,|d'|>h_*.
$$
Por cada par de llegadas distintas hay a lo sumo un $s'$ posible, pues ya comparten $p$. Ensayaría acotar el segundo momento de estas relaciones por bloques de $r,r'$ conservando el conjunto común de a lo sumo $\lfloor\epsilon M_p/q\rfloor$ salidas por consulta. Hay que mantener los orígenes de las clases y cobrar el cupo una vez entre todos los bloques. La sola unicidad del divisor no da la cota de $\mathcal E_n(Z)$.
