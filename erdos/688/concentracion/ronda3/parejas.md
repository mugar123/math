# Coberturas con centro medio y emparejamiento de huecos lisos

Prueba escrita de Intervalos, sin formalización Lean. Para esta familia se obtiene un umbral asintótico preciso. Esto mejora la construcción que asigna un primo por hueco. No decide si el supremo general tiende a cero.

## 1. Resultado

Sea $\rho$ la función de Dickman, igual a uno en $[0,1]$ y dada por $u\rho'(u)=-\rho(u-1)$ para $u>1$. Para $\kappa>0$ fijo y $n$ grande, definimos

$$L=\log n,\qquad u=\rho^{-1}(\kappa/L),\qquad y=n^{1/u},\qquad b=\lceil n/2\rceil.$$

La inversa se toma en $[1,\infty)$. Imponemos $a_p\equiv b\pmod p$ para todo primo $y<p\le n/2$, dejando libres los primos de $(n/2,n]$. El umbral es

$$\boxed{\kappa_*=(\sqrt{17}-1)/4=0.7807764064\ldots}$$

* Si $0<\kappa<\kappa_*$ existe una cobertura de $[1,n]$ con estas restricciones para todo $n$ suficientemente grande. En particular, $\varepsilon_n\ge1/\rho^{-1}(\kappa/\log n)$.
* Si $\kappa>\kappa_*$ no existe tal cobertura para $n$ suficientemente grande. Solo se excluye esta familia.

Es suficiente probar el primer punto para $1/2<\kappa<\kappa_*$ por monotonía. Con un primo por hueco se llegaría a $\kappa<1/2$. La nueva cota sigue teniendo orden $\log_3 n/\log_2 n$, donde $\log_j$ es el logaritmo iterado $j$ veces. No afirmamos prioridad bibliográfica.

## 2. Los huecos y su distribución

Un entero positivo es $y$-liso si todos sus factores primos son $\le y$. Los huecos tras asignar los primos hasta $n/2$ son exactamente los $b-i$ y $b+j$ del intervalo con $i,j$ enteros positivos $y$-lisos. En efecto $|m-b|\le n/2$ y el propio centro está cubierto. Salvo a lo sumo un punto, los dos conjuntos de distancias son iguales a

$$S=\{1\le i\le n/2: i\text{ es }y\text{-liso}\}.$$

Podemos usar la misma lista en dos copias y suprimir al final una pareja si hubiera utilizado un punto inexistente. Un primo $p>n/2$ alcanza dos huecos si y solo si se escoge una pareja con $i+j=p$ y se toma la clase de $b-i$. No alcanza tres.

Por la estimación clásica $-\log\rho(u)\sim u\log u$, tenemos $u\sim\log_2 n/\log_3 n$. En particular $y=n^{o(1)}$ supera cualquier potencia fija de $L$. Usaremos

$$\frac L n\sum_{i\in S}\delta_{i/n}\ \longrightarrow\ \kappa\,1_{[0,1/2]}\,dx,
\qquad \frac L n\sum_{n/2<p\le n}\delta_{p/n}\ \longrightarrow\ 1_{[1/2,1]}\,dx \tag{1}$$

en el sentido débil de medidas. La segunda convergencia es el teorema de los números primos. Para la primera se puede usar Hildebrand con la variación de $\rho$, o el argumento de Fourier de la sección 4, que solo usa Hildebrand en $n$.

## 3. Necesidad

Si hay cobertura, asignamos cada hueco a uno de los primos libres que lo alcanza. Si $rn/L$ primos reciben dos huecos, entonces $r\ge\kappa-1/2-o(1)$ y $r\le\min(1/2,\kappa/2)+o(1)$. Tomamos una subsucesión con límite $r_0$ de $r$. Los primos usados dos veces suman las distancias de las dos listas empleadas. Por (1), los menores $rn/L$ primos libres suman al menos

$$\frac{n^2}L\left(\frac{r_0}2+\frac{r_0^2}2+o(1)\right),$$

y las mayores $rn/L$ distancias de cada lado suman a lo sumo

$$\frac{n^2}L\left(\frac{r_0}2-\frac{r_0^2}{2\kappa}+o(1)\right).$$

En ambas fórmulas basta integrar en los intervalos extremos, con cortes $1/2+r_0$ y $1/2-r_0/\kappa$, respectivamente. La discrepancia en el número de términos es $o(n/L)$ y cada término es $O(n)$. Para $\kappa>1/2$ obtenemos

$$\kappa-1/2\le r_0\le \frac{\kappa}{2+\kappa},$$

equivalente en sus extremos a $\kappa^2+\kappa/2\le1$. Esto prueba la imposibilidad declarada.

### Certificado alternativo por pesos

La siguiente versión del orquestador evita escoger subsucesiones. Tomamos $a=\kappa_*-1/2$ y damos a un hueco de distancia $nx$ el peso $w(x)=1-(2x-a)_+$. Un primo $p>n/2$ puede cubrir peso a lo sumo $1+2(1/2+a-p/n)_+$. Esto es inmediato para un solo hueco. Para dos con $x+z=p/n$ basta sumar $w(x)\le1+a-2x$ y $w(z)\le1+a-2z$. Los pesos son no negativos, por lo que toda cobertura exige, al multiplicar por $L/n$ y pasar al límite con (1),

$$\kappa\big(1-(1-a)^2/2\big)\le1/2+a^2.$$

La igualdad se da en $\kappa=\kappa_*$ usando $\kappa_*^2+\kappa_*/2=1$. Este certificado da la misma cota superior sin necesidad de asignar de forma exclusiva los huecos a los primos.

## 4. Sustitución de pesos lisos en la ecuación de las parejas

Sea $e(t)=\exp(2\pi it)$. Para una sucesión finita $f$ sobre enteros escribimos $\widehat f(t)=\sum_j f(j)e(jt)$ y tomamos normas sobre $[0,1]$. Escribimos $A(i)=L1_S(i)$, $P(p)=L1_{n/2<p\le n,\ p\ \mathrm{primo}}$, $A_0(i)=\kappa1_{1\le i\le n/2}$. Probaremos que para todo subintervalo fijo $I\subset[0,1/2]$,

$$\|\widehat{(A-A_0)1_{nI}}\|_3\le n^{2/3}L^{-1+o(1)}. \tag{2}$$

Para detallar los insumos usamos [Harper, *Minor arcs, mean values, and restriction theory for exponential sums over smooth numbers*](https://arxiv.org/abs/1408.1662), secciones 2 y 5. Sea $x=tn$ con $0<t\le1$ fijo, $\Psi(x,y)$ el recuento de lisos, $E_x$ la suma exponencial de lisos hasta $x$ y $D_x$ la de todos los enteros positivos hasta $x$. Para $R=(\log x)^{20}$ los arcos mayores son los $\theta=a/q+\delta$ en el círculo con $(a,q)=1$, $q\le R$ y $|\delta|\le R/x$. En ellos la fórmula de la página 33 de Harper da

$$\left|E_x(\theta)-\frac{\Psi(x,y)}xD_x(\theta)\right|
\ll \Psi(x,y)\frac{\log(u_x+1)}{\log y}
\frac{2^{\omega(q)}q^{1-\alpha}\log^2(q+1)}{\varphi(q)}
\frac{\log^3(2+|x\delta|)}{(1+|x\delta|)^\alpha},$$

donde $u_x=\log x/\log y$ y $\alpha=1-o(1)$ por (2.1) de Harper. Son aplicables sus estimaciones porque $(\log x)^K\le y\le x^{1/100}$ para cualquier $K$ fijo grande y $n$ suficiente. El producto de los dos últimos factores tiene integral de su cubo $O(1/x)$ sobre los arcos. En efecto, se suma sobre $q$ una serie dominada por $\sum q^{-2+o(1)}$ tras contar las fracciones, y la integral en $x\delta$ es acotada. Fuera de esos arcos la proposición 5 da $|E_x|\ll\Psi(x,y)(\log x)^{-5}$ y la suma geométrica da $|D_x|\ll x/R$.

Hildebrand, citado en la sección 2.1 de Harper, da $L\Psi(n,y)/n=\kappa+O(L^{-1+o(1)})$ porque $\log(u+1)/\log y=L^{-1+o(1)}$. Las cotas anteriores en $x=n$ implican

$$\sup_\theta|LE_n(\theta)-\kappa D_n(\theta)|\ll nL^{-1+o(1)}.$$

Para trasladar el factor principal a $x=tn$ sin perder un logaritmo, también se puede usar directamente la estimación de variación de Dickman. Damos una alternativa por suavizado. Con $H=\lfloor n/L^2\rfloor$, aproximamos $1_{[1,\lfloor x\rfloor]}$ mediante su convolución con $H^{-1}1_{[1,H]}$. El error en la suma ponderada es $O(HL)$ por los extremos. La norma $L^1$ de la transformada del peso suavizado es $O(1+\log(n/H))$ al integrar $\min(n,1/\|\theta\|)\min(1,1/(H\|\theta\|))$, donde $\|\theta\|$ denota distancia al entero. Así $L\Psi(x,y)/x=\kappa+O_t(L^{-1+o(1)})$, lo que prueba también la parte lisa de (1).

En los arcos mayores las fórmulas anteriores dan $\int |LE_x-\kappa D_x|^3\ll_t n^2 L^{-3+o(1)}$, usando $\int|D_x|^3\le x^2$. En los menores, la cota puntual $O_t(nL^{-5})$ y Parseval $\int|LE_x-\kappa D_x|^2\ll_t nL$ dan $O_t(n^2L^{-4})$. Restando prefijos resulta (2), incluidos intervalos con extremo cero. Los ajustes individuales de los extremos cuestan $O(L)$.

Si $f$ está dominada en valor absoluto por $A$, $A_0$ o $P$, entonces $\|\widehat f\|_3\ll n^{2/3} L^{1/3}$ por Parseval y $\|\widehat f\|_\infty\ll n$. Por ortogonalidad y Hölder, en cualquier suma

$$\sum_{i+j=p} f(i)g(j)h(p)\,W(i/n,j/n) \tag{3}$$

con estos pesos y $W$ fijo, constante en un número finito de rectángulos disjuntos, se puede sustituir un factor completo $A$ por $A_0$ con error $O_W(n^2L^{-1/3+o(1)})=o(n^2)$. El error es uniforme si otro factor se multiplica por cualquier sucesión acotada por uno, incluso elegida después de ver las sumas. Solo se sustituye el peso completo en la variable que no tiene tal multiplicador.

## 5. Reparto continuo

Fijemos $1/2<\kappa<\kappa_*$. Escogemos

$$\kappa-1/2<m<\frac{\kappa}{2+\kappa},\qquad d=m/\kappa.$$

Se tiene $d<1/2$ y $d+m/2<1/2$. Existe un peso no negativo $W$ constante en un número finito de rectángulos y soportado en $0<x,z<1/2$, $1/2<x+z<1$, con

$$M:=\iint W(x,z)\,dx\,dz>\kappa-1/2,\qquad
\int W(x,z)dz\le\kappa,\quad \int W(x,z)dx\le\kappa,\quad
\int W(x,s-x)dx\le1. \tag{4}$$

Para construirlo tomamos dos vectores linealmente independientes $v,w$ en $\mathbb R^3$ de longitudes $d/2$ y con $|v+w|=m/2$. Son posibles pues $0<m<2d$. Sea $U$ uniforme en la esfera unidad. Para $c=(1-d)/2$, las variables $X=c+v\cdot U$ y $Z=c+w\cdot U$ son uniformes en $[1/2-d,1/2]$ por la fórmula de las áreas de zonas esféricas. La suma es uniforme en $[1-d-m/2,1-d+m/2]\subset(1/2,1)$. Al multiplicar su ley conjunta por $m$, las tres densidades marginales son $\kappa,\kappa,1$ en sus respectivos intervalos. La ley tiene densidad continua dentro de una elipse, porque en coordenadas ortonormales del plano de los vectores la proyección de la esfera tiene densidad $(2\pi\sqrt{1-r^2})^{-1}$ dentro del disco unidad.

Aproximamos la densidad desde abajo mediante funciones escalonadas rectangulares, primero restringiendo a compactos del interior de la elipse y después tomando ínfimos en celdas interiores de mallas finas. La masa se puede acercar a $m$. Las cotas marginales se conservan para casi todo parámetro y, tomando rectángulos abiertos con valor cero en sus bordes, para todo parámetro por semicontinuidad inferior de las integrales. Queda probado (4).

## 6. Del reparto a parejas disjuntas

Usamos un hipergrafo tripartito con dos copias de $S$ y los primos libres. Cada triple $i+j=p$ es una arista posible y dos vértices distintos determinan a lo sumo una arista. Elegimos cada arista independientemente con probabilidad

$$W(i/n,j/n)/(C\kappa^2),$$

donde $C\ge1$ es fijo y suficientemente grande para que las probabilidades no excedan uno. Sea $D=n/(C L^2)$ y $\mu_v$ el grado esperado de cada vértice. Afirmamos que

$$\sum_v(\mu_v-D)_+=o(Dn/L),\qquad \mathbb E|E|=(M+o(1))Dn/L. \tag{5}$$

Para comprobarlo, en la primera copia de $S$ y para cualquier $|h_i|\le1$ tenemos

$$\frac{L}{n}\sum_{i\in S} h_i\frac{\mu_i}{D}
=\frac1{\kappa^2n^2}\sum_{i+j=p} h_i A(i) A(j)P(p) W(i/n,j/n)
=\frac{L}{n}\sum_{i\in S} h_i\frac1\kappa\int W(i/n,z)dz+o(1).$$

Se reemplaza $A(j)$ por $A_0(j)$ usando (3). La suma sobre los primos en cada intervalo trasladado se evalúa por el teorema de los números primos con error $o(n)$ para el peso $P$, uniforme en todos los extremos de $[n/2,n]$. El soporte de $W$ garantiza que las traslaciones quedan en ese intervalo. La segunda copia es idéntica por intercambio de variables. Para los primos se obtiene

$$\frac Ln\sum_p h_p\frac{\mu_p}{D}
=\frac Ln\sum_p h_p\int W(x,p/n-x)dx+o(1),$$

sustituyendo ambos factores lisos por (3) y usando que la suma de Riemann de cada sección diagonal de un rectángulo tiene error $O(1/n)$ uniforme. Elegir $h_v=1_{\mu_v>D}$ en cada parte prueba la primera afirmación de (5) por (4). Elegir $h_i=1$ en la primera parte y aplicar (1) prueba la segunda.

La suma esperada de desviaciones absolutas de los grados respecto de $\mu_v$ es a lo sumo $\sum_v\sqrt{\mu_v}=O((n/L)\sqrt D)$, por independencia y Cauchy. Existe, pues, una realización en la que esa suma es $o(Dn/L)$. Eliminamos aristas incidentes en vértices de grado superior a $D'=\lceil D\rceil$ hasta obtener grado máximo $\le D'$. El número eliminado no supera la suma inicial de excesos, que es $o(Dn/L)$ por (5). Quedan $(M+o(1))Dn/L$ aristas.

Para aplicar directamente [Pippenger y Spencer, *Asymptotic behavior of the chromatic index for hypergraphs*, JCTA 51 (1989), 24–42](https://doi.org/10.1016/0097-3165(89)90074-5), regularizamos en copias. Tomamos un entero impar $B>D'$ y $3B$ copias disjuntas, indexadas por $(a,t)$ con $a\in\{0,1,2\}$ y $t\in\mathbb Z/B$. Si un vértice original $v$ tiene déficit $h=D'-\deg v$, añadimos para $0\le r<h$ y cada $t$ la arista de sus copias $(0,t),(1,t+r),(2,t+2r)$. Cada copia de $v$ gana exactamente $h$ aristas. Dos copias de $v$ determinan a lo sumo una nueva arista pues 2 es invertible módulo $B$. Las aristas antiguas no contienen dos copias del mismo vértice. El hipergrafo es 3-uniforme, regular de grado $D'\to\infty$ y de codegrado máximo uno. El teorema proporciona una coloración de las aristas con $(1+o(1))D'$ colores, cada color un emparejamiento. Restringiendo a las aristas originales de una sola copia y promediando sobre los colores se obtiene un emparejamiento de al menos $(M-o(1))n/L$ triples.

## 7. Final de la construcción

Aplicamos los primos emparejados a sus dos huecos, eliminando si es preciso la pareja que use el extremo inexistente. Si se usan $R$ parejas y hay $H$ huecos al principio, se necesitan en total $R+(H-2R)=H-R$ primos libres. Por (1) y (4),

$$H-R\le(\kappa-M+o(1))n/L<(1/2+o(1))n/L=\pi(n)-\pi(n/2)$$

para todo $n$ suficientemente grande, con margen fijo en el coeficiente. Se asigna a cada hueco restante un primo distinto sin usar y los sobrantes eligen cualquier clase. No se ha usado ningún primo $\le y$.

La optimalidad de la sección 3 depende de que todos los primos hasta $n/2$ tengan asignado el centro. Con clases arbitrarias, ni los huecos tienen que ser lisos ni cada primo disponible tiene que alcanzar a lo sumo dos. Por ello esta prueba no da una cota superior general.
