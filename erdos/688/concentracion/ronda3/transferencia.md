# Transferencia de sistemas lineales de dos variables a coberturas

Prueba escrita, con el insumo de [uniformidad de lisos de orden fijo](lisosUk.md), §1, que a su vez usa [el modelo de lisos](lisosU3.md). Se trata el régimen $L=\log n$, $y=n^{1/\rho^{-1}(\kappa/L)}$ con $\kappa>0$ fijo. El argumento permite cadenas largas de longitud acotada, una clase activa por cadena y un número fijo cualquiera de lisos. La normalización de los pesos de grado es importante para las formas marcadas.

## 1. Datos de una familia

Fijamos $m=k+s\ge3$ formas lineales enteras homogéneas primitivas $v_i$ de dos variables, independientes dos a dos. De ellas $k\ge1$ representan primos y $s\ge0$ representan lisos. Las dos coordenadas figuran entre las formas. Fijamos un módulo $M$ divisible por todos los primos que dividen algún determinante y por todos los primos inferiores a $m$. Puede incluir otros factores y potencias. Fijamos un par de residuos de las coordenadas módulo $M$ que haga unidades a todas las formas primas, y denotamos por $r_i$ el residuo inducido de cada forma.

Sea $W$ una combinación lineal fija de indicadores de rectángulos acotados del plano, en cuyas clausuras todas las formas toman valores positivos. Su proyección $W_v$ sobre $v$ es la densidad de la imagen de $W(x)\,dx$ por $v$. En particular se obtiene integrando en la otra coordenada de cualquier cambio unimodular que empiece por $v$. Ponemos
$$
B_i(a)=
\begin{cases}
\Lambda'(a)=(\log a)1_{a\text{ primo}} &\text{para primos},\\
S(a)=(L/\kappa)1_{a\text{ liso}} &\text{para lisos},
\end{cases}
\qquad
d_i=\begin{cases}d=M/\varphi(M)&\text{para primos},\\1&\text{para lisos}.\end{cases}
$$
Todos los soportes respecto de $a$ quedan dentro de intervalos $[c_0n,C_0n]$ con $c_0>0$ fijo.

Elijamos $w=L^T$ con $T=(2m+10)2^{m+1}$. Para todo primo $\ell\le w$ que no divide a $M$, pongamos
$$
Q_\ell(x)=\left(1-\frac1\ell\right)^{k-1}
\frac{\ell-s}{\ell-k+1-s}
\prod_{v_i\text{ lisa}}
\left(1-\frac{k-1}{\ell-s}1_{\ell\mid v_i(x)}\right).
$$
Definimos $B(x)$ como el producto de los $B_i(v_i(x))$ por todos los $Q_\ell(x)$, por el indicador del par de residuos fijado y por $M^2/d^k$. Los denominadores son positivos porque $\ell\ge m$. El prefactor de $Q_\ell$ es $1+O_m(\ell^{-2})$ y cada factor restante pertenece a $[0,1]$. Por tanto la corrección conjunta está acotada por una constante fija.

Para cualquier forma $v=v_i$ y cualquier máscara $|f|\le1$, uniforme incluso si se elige conociendo todos los datos, se tiene
$$
\boxed{
\frac1{n^2}\sum_{x\in\mathbb Z^2} W(x/n) B(x) f(v(x))
=
\frac{M}{d_i n}\sum_{a\equiv r_i\ (M)}
 B_i(a)f(a) W_v(a/n)+o(1).
}\tag{1}
$$

## 2. Cálculo local

En $\mathbb F_\ell^2$ demos a cada forma prima el peso $\ell/(\ell-1)$ fuera de cero y cero en cero, y a las demás peso uno, además de $Q_\ell$. Fijada una forma prima en un valor no nulo, hay $\ell$ valores de una segunda coordenada. Las otras $k-1$ raíces prohibidas y las $s$ raíces de lisos son todas distintas. Tras omitir el peso de la forma fijada, cada raíz lisa tiene peso uno y las $\ell-k+1-s$ posibilidades ordinarias tienen peso $(\ell-s)/(\ell-k+1-s)$. Así la media condicional es uno. La masa media del modelo completo es también uno. Para cada liso su probabilidad de anularse es $1/\ell$ y los demás residuos se reparten por igual por homotecias. Por tanto fijar **cualquier** forma en un valor permitido y omitir su peso individual da media uno sobre la segunda coordenada. La corrección de un liso fijado se mantiene dentro de $Q_\ell$.

## 3. Sustituciones globales

Se dejan intactos el peso de $v$ y la máscara. Las otras formas primas se sustituyen por el modelo de Cramér
$$
\Lambda_w(a)=\prod_{\ell\le w}\left(\frac{\ell}{\ell-1}1_{\ell\nmid a}\right)
$$
donde el producto abarca los factores completos para cada primo. Las lisas restantes se sustituyen por funciones $g_i$ con $\|g_i-1\|_\infty\le L^{-1+o(1)}$. Las pérdidas en (1) son $o(1)$.

En efecto para orden $m-1$ usamos el teorema 1.1 de [J. Teräväinen](https://arxiv.org/abs/2610.03707v2) con $\epsilon=1/10$ en intervalos $(X,X+H]$ de longitud $H\asymp X\asymp n$, $H\le X$. Se permiten cortes en un número acotado de tales intervalos. El error en norma normalizada es $O(L^{-2m-10})$ porque $w^{-2^{-(m-1)-2}}=L^{-2m-10}$. Si existe el cero excepcional de conductor $q\le w$, la cota de Siegel $1-\beta\gg_T q^{-1/(2T)}$ hace despreciable su corrección en el soporte. Las potencias propias cuestan $O(n^{-1/2}L^{O_m(1)})$ en la media original por conteo. Para cada liso utilizamos el resultado de [lisosUk](lisosUk.md), §1, con el mismo orden y $A=B=2$, tomando como progresión el intervalo completo. Se obtiene un error en norma menor que cualquier potencia negativa fija de $L$.

Justificamos la aplicación de esas normas. Por linealidad basta un rectángulo. Se incorporan los indicadores de sus lados y los de las dos clases de residuos a las coordenadas, que son formas del sistema. Se extiende cada factor por cero fuera de un intervalo positivo adecuado. Si el factor sustituido lleva una clase fija, se expande esta en fases lineales con suma de módulos de coeficientes uno. Si es liso puede llevar además su parte variable de la corrección local. Esta función unidimensional admite expansión en fases lineales con suma de módulos de coeficientes acotada por
$$
\prod_{\ell\le w,\ \ell\nmid M}\left(1+\frac{k-1}{\ell-s}\right)
\le(1+\log w)^{O_m(1)}=L^{o(1)}
$$
por Mertens, pues cada divisibilidad tiene expansión de coste uno. No hay que enumerar clases del producto de todos los primos. La multiplicación por cada fase preserva la norma entera de orden al menos dos. Cuando interviene una restricción de intervalo se aplica el resultado correspondiente sobre esa restricción, particionando en un número fijo de intervalos de longitud proporcional a $n$.

Se trabaja en un grupo cíclico de orden primo $P$ entre $C n$ y $2C n$ para una constante fija suficientemente grande. Los dos factores de coordenadas fijan representantes enteros del rectángulo y en las demás formas no hay vuelta modular. Cada cubo modular contenido en el intervalo de una forma se eleva a un cubo entero porque las diferencias de lados paralelos, acotadas por la longitud del intervalo, han de coincidir como enteros. Esto controla la norma normalizada de grupo por la de intervalo, aun para fases de períodos que no dividen a $P$. Para acotar una sustitución se aplica Cauchy–Schwarz sucesivamente en el núcleo de cada una de las otras $m-1$ formas. En un paso se promedia la traslación por ese núcleo, se extrae el factor invariante con su supremo y al cuadrar aparecen dos copias de los demás factores con diferencia de traslaciones uniforme en el núcleo. El incremento proyectado en la forma sustituida es uniforme en el grupo por independencia modular para $P$ grande. Iterar produce su norma de orden $m-1$ y el producto de los demás supremos, $O(L^{m-1})$. El paso entre medias en el grupo y en (1) cuesta una constante. Las pérdidas son admisibles.

Después de ambas series de sustituciones se puede reemplazar cada $g_i$ por uno. Los pesos restantes excepto el enmascarado están acotados conjuntamente por $L^{o(1)}$ al usar Mertens. El peso enmascarado tiene media $O(1)$ por el teorema de los números primos o por el recuento de lisos en intervalos macroscópicos. Este último se deduce también de la uniformidad de lisos y la aproximación puntual del modelo. Cada valor de $v$ se representa $O(n)$ veces. El error normalizado adicional es $L^{-1+o(1)}$.

## 4. Promedio en la variable libre

Completamos $a=v(x)$ con una forma $t$ para obtener coordenadas unimodulares. El par fijado módulo $M$ determina exactamente un par $a\equiv r_i,t\equiv t_0\pmod M$. En una contribución no nula $a$ es primo mayor que $w$ si la forma marcada es prima. Para cada $a$, el rectángulo determina un intervalo en $t$ de longitud $nW_v(a/n)$ cuando $W$ es su indicador. Todos los factores primos del modelo correspondientes a divisores de $M$ producen $d^{k-1_{v\text{ prima}}}$. Para los demás primos escribimos la contribución local como
$$
C_\ell(a)(1-r_\ell(a,t)),\qquad 0\le r_\ell\le1.
$$
Se extraen en $C_\ell$ los normalizadores primos, el prefactor de $Q_\ell$ y la corrección del liso marcado si procede. Solo quedan en $r_\ell$ exclusiones o reducciones de peso en a lo sumo $m-1$ clases de $t$ módulo $\ell$. Esto vale incluso si algunas raíces coinciden al fijar un liso nulo módulo $\ell$. Por §2 se tiene
$$
g_\ell(a):=\mathbb E_{t\bmod\ell} r_\ell(a,t)=1-1/C_\ell(a)
\le (m-1)/\ell.
$$
En particular $\prod C_\ell(a)\le L^{o(1)}$ uniformemente.

La criba ahora es elemental. Usamos Bonferroni de órdenes $R$ y $R+1$, con $R=2\lceil(\log L)^2\rceil$, en el producto $\prod(1-r_\ell)$. Es válido para factores fraccionarios por interpretación con sucesos independientes. El término asociado a un conjunto $E$ de a lo sumo $R+1$ primos, sumado en el intervalo de $t$ sobre la clase fijada, vale
$$
\frac{nW_v(a/n)}M\prod_{\ell\in E}g_\ell(a)+O((m-1)^{|E|})
$$
por el resto chino. Hay a lo sumo $(1+w)^{R+1}=n^{o(1)}$ términos. La anchura entre los dos truncamientos de la media es a lo sumo
$$
\frac{(\sum g_\ell(a))^{R+1}}{(R+1)!}\le
\frac{(O_m(1+\log\log w))^{R+1}}{(R+1)!},
$$
menor que cualquier potencia negativa fija de $L$. Al multiplicar por $\prod C_\ell$ queda la media uno con error total $o(n)$ por $a$, uniformemente. Se suma contra el peso marcado de media acotada. Las constantes pendientes son $M^2d^{-k} d^{k-1_{v\text{ prima}}}/M=M/d_i$, como afirma (1).

## 5. Interfaz de los certificados de cadenas

Consideremos un corte fijo $n/J$ para el centro, con $J>2$ fijo. Cada primo $q\in(n/J,n/2]$ se retira del centro con una probabilidad $a(q/n)$ constante en celdas de una malla fija. En caso de retiro se añade una obligación por cada distancia $jq\le n/2$ en cada lado del centro, con $j\ge1$ entero. La proyección para esta obligación se computa en $q$, no en $jq$. La lista es suficiente porque todo entero de distancia a lo sumo $n/2$ que no sea liso tiene algún divisor primo mayor que $y$. Dos primos retirables distintos no pueden dividir la misma distancia cuando $n>J^2$. Basta añadir, si procede, el punto ficticio de borde del intervalo simétrico. El centro mismo queda cubierto por los primos conservados.

Se usan un número finito de familias como en §1, cada una con una forma prima activa y las demás formas correspondientes a obligaciones en posiciones congruentes módulo ese primo. Las posiciones de cada arista son distintas. El activo es o bien un primo retirable o bien un primo libre $>n/2$, que actúa en dos obligaciones. Una forma prima de obligación representa el primo retirable, con un multiplicador fijo para la distancia. Una forma lisa representa su distancia. Cada registro puede repartirse entre orientaciones y pares de residuos con marginales dadas. En particular para cadenas se usan las dos orientaciones con igual peso, todos los pares permitidos con igual peso y marginales uniformes entre unidades para primos o en un conjunto $R_i$ de residuos para lisos. Los tipos lisos forman una partición por residuos. Dos etiquetas primas que coincidan accidentalmente se excluyen si las dos requieren selección. En cada pareja de papeles la coincidencia impone una ecuación lineal no nula. Hay $O(n)$ aristas excepcionales en el recuento entero y su peso es despreciable. Se pueden excluir también antes de engrosar por un corte del segmento, salvo si el segmento está contenido en tal recta, en cuyo caso basta excluirlas en el recuento entero.

Las cargas, en medidas de longitud normalizadas por $n$ y cardinalidades por $n/L$, respetan las capacidades siguientes.

* Para clases de retirables la densidad es a lo sumo $a$ y para las de libres, uno.
* Para obligaciones primas la densidad por signo y por multiplicador es a lo sumo $a$ en la etiqueta prima.
* Para los lisos del tipo $R_i$ la densidad por signo es a lo sumo $\kappa |R_i|/M$ en la distancia.

Cuando la propuesta original es una colección de segmentos con todas las proyecciones no constantes, se corta una longitud arbitrariamente pequeña alrededor de los cruces de celdas, los extremos y las fronteras de las condiciones de soporte. En cada trozo restante se engrosa por convolución con una misma aproximación continua y positiva de la identidad en las dos coordenadas, de masa uno y soporte suficientemente pequeño para conservar todas las celdas. La proyección en cada forma es la convolución de su proyección por una probabilidad. En particular la carga de un registro en cada celda no puede exceder su cota original si era constante en todo el interior proyectado antes del corte. Para esto se engrosan conjuntamente los trozos de un mismo registro con el mismo núcleo, pues antes de engrosar su suma proyectada está acotada por la proyección original. Se aproximan las densidades por debajo por combinaciones positivas de rectángulos interiores y se conserva la distribución de orientaciones y residuos. La pérdida de beneficio puede ser tan pequeña como se requiera. Las formas cambian de signo solo donde se corta previamente. El soporte de cada etiqueta prima que exige selección queda en celdas donde $a$ tiene cota fija positiva.

## 6. Del certificado continuo al emparejamiento

Se crea un vértice por cada clase activa posible, identificada por su primo, y por cada obligación de cada signo, usando antes de seleccionar todos los primos del intervalo correspondiente. Un mismo primo puede etiquetar distintos vértices según su papel. Cada realización entera de un rectángulo con las formas exigidas lleva peso $W(x/n)B(x)/L$, donde $W$ incluye su reparto entre orientaciones y pares de residuos. Se escribe $r$ para la máxima cantidad de formas en una arista. Los pesos son $O(L^{r-1})$. Al sumar sobre un papel marcado con máscara igual al signo del error de grado, (1) prueba que la discrepancia absoluta total de los grados ponderados es $o(n^2/L)$ frente a los objetivos
$$
\frac{nM}{L d_i} B_i(a)W_v(a/n)
$$
por valor $a$ en su residuo. Se suman los objetivos de todos los repartos y familias para el mismo vértice. En un papel primo hay $\varphi(M)$ residuos equiponderados y $\log a/L=1+O(1/L)$. En uno liso hay $|R_i|$ y $B_i(a)=L/\kappa$ sobre sus vértices. Así, salvo error total $o(n^2/L)$, los objetivos están acotados por $na$ para los papeles que exigen retiro y por $n$ para los restantes, entendiendo aquí $a$ como la probabilidad de selección. La masa de aristas de cada familia es la masa continua multiplicada por $n^2/L$ con error $o(n^2/L)$, usando en (1) máscara uno para el activo y el teorema de los números primos en clases de módulo fijo.

Seleccionamos independientemente los primos retirables con sus probabilidades. Conservamos solo las aristas con sus primos retirables seleccionados, dividiendo su peso por el producto de las probabilidades exigidas. Para el vértice de un primo retirable, condicionando a su selección, la esperanza de su grado es el anterior dividido entre su probabilidad. Para los demás no se altera. En cada vértice hay $O(n)$ posibles aristas. Una vez condicionada la selección del vértice, un término aleatorio comparte selecciones no fijadas con $O(1)$ otros términos, ya que el vértice y un segundo primo en papeles fijos determinan las dos coordenadas. Por tanto la suma esperada de desviaciones absolutas respecto de esas medias condicionales es $O((n/L)\sqrt n L^{r-1})=o(n^2/L)$, incluso por familia. Hay $O(n/L)$ vértices por el teorema de los números primos y el recuento global de lisos en [parejas](parejas.md). Las cantidades seleccionadas y las sumas de objetivos seleccionados divididos por la probabilidad se concentran con errores $o(n/L)$ y $o(n^2/L)$ respectivamente por independencia, dado que los objetivos individuales son $O(n)$. Son un número fijo de estimaciones. Hay una selección con todas ellas y con discrepancia total de grados $o(n^2/L)$. Se conserva así la masa por familia, leyéndola en el activo, y el exceso total sobre grado $n$ es $o(n^2/L)$.

Tras sumar los pesos de las aristas idénticas, de multiplicidad acotada por la independencia de dos papeles, se muestrea cada arista independientemente con probabilidad igual a su peso dividido por $C L^{r-1}$, con $C$ suficiente. Aristas con el mismo conjunto de vértices tienen el mismo beneficio porque la clase activa figura en el conjunto. Sea $D=n/(C L^{r-1})$. Por Cauchy y la cota de la varianza por la media, la desviación absoluta total esperada de los grados es $O((n/L)\sqrt D)=o(Dn/L)$, también por grupos de igual beneficio. Se escoge una realización con esos errores y se borran los excesos sobre $\lceil D\rceil$, con pérdida $o(Dn/L)$. Se completa cada arista a tamaño $r$ con vértices privados. El codegrado es acotado por la independencia de papeles dos a dos.

Para regularizar se toman $rP$ copias disjuntas indexadas por $(j,s)$, $0\le j<r$ y $s\bmod P$, con $P$ primo mayor que $\max(r,\lceil D\rceil)$. Si un vértice tiene déficit $h$ hasta $\lceil D\rceil$, se añaden aristas de sus copias $(j,s+ju)$ para $0\le j<r$, una por $s\bmod P$ y $0\le u<h$. El grado pasa a ser exactamente $\lceil D\rceil$, conservando codegrado acotado por la invertibilidad de diferencias de índices. Por [Pippenger y Spencer, JCTA 51 (1989), 24–42](https://doi.org/10.1016/0097-3165(89)90074-5), el hipergrafo admite una coloración de aristas con $(1+o(1))D$ colores. Promediamos el beneficio original de una sola copia entre los colores. Un emparejamiento alcanza al menos $(G-o(1))n/L$ si $G$ era el beneficio continuo tras engrosar.

El beneficio de una arista activa retirable es su número de obligaciones, y el de una libre es ese número menos uno. Como quedan $(1/2+o(1))n/L$ primos libres inicialmente, basta verificar
$$
\kappa + 2\int_{1/J}^{1/2} a(t)\left\lfloor\frac{1}{2t}\right\rfloor dt -G <\frac12 .
$$
En efecto los primos libres no consumidos se asignan de uno en uno a las obligaciones pendientes. Los primos retirados sin arista pueden recibir cualquier clase. Esta prueba admite pérdidas arbitrariamente pequeñas frente a un margen fijo.

## 7. Control de dependencias y de los dos pesos simultáneos

Se detallan los insumos usados para (1) y las hipótesis de la aplicación a [cadenas](cadenas.md). El artículo T es [Teräväinen, arXiv:2610.03707v2](https://arxiv.org/abs/2610.03707v2), con la numeración de la [versión 2](https://arxiv.org/pdf/2610.03707v2). La verificación contrasta enunciados e hipótesis. No comprende una nueva prueba de los teoremas del artículo.

### 7.1. Dependencias de la transferencia

**Peso primo.** T, teorema 1.1, pp. 1–2, para orden entero $b\ge2$, $\epsilon>0$ fijo, $2\le X^{5/8+\epsilon}\le H\le X$, $2\le w\le\exp((\log X)^{1/10})$, da
$$
\|\Lambda-\widetilde\Lambda_w\|_{U^b((X,X+H])}
\ll_{b,\epsilon} w^{-2^{-b-2}}+\exp(-(\log X)^c)
$$
con $c=c(b,\epsilon)>0$. La norma es la entera tras extensión por cero dividida por la norma del indicador. Su modelo es el de Cramér, multiplicado por $1-\chi(a)a^{\beta-1}$ si se ha seleccionado un cero real de nivel $w$, de carácter real primitivo no principal módulo $q\le w$. La cota clásica de Siegel para ceros reales afirma que para cada $\delta>0$ fijo existe $c_\delta>0$ tal que $1-\beta\ge c_\delta q^{-\delta}$. Su constante puede ser inefectiva. También basta la formulación $L(1,\chi)\gg_\delta q^{-\delta}$, usando en el intervalo $[\beta,1]$ la cota $|L'(t,\chi)|\ll (1+\log q)^2$ para $1-\beta\ll1/\log q$, por el mismo argumento de truncamiento que en [lisosU3](lisosU3.md), §3, y reduciendo el exponente. La consecuencia que usamos es puntual en $a\asymp n$ y requiere $w$ a lo sumo una potencia fija de $L$. Mertens aporta $\sum_{\ell\le X}1/\ell=\log\log X+O(1)$ y $\prod_{\ell\le X}(1-1/\ell)^{-1}\ll1+\log X$ para primos $\ell$ y $X\ge2$. Por tanto la diferencia entre ambos modelos primos es $O((1+\log w)\exp(-c_T\sqrt L))$ con $w=L^T$ y $\delta=1/(2T)$. Esta eliminación del término de Siegel solo se usa en la sustitución del peso primo.

**Peso liso.** Se usa el resultado interno de [lisosUk](lisosUk.md), §1 y §§2–4, con los intervalos macroscópicos positivos de §3 y $P=I$. Sus hipótesis son $b\ge2$ entero fijo, $A,B\ge2$ fijos, $\kappa>0$ fijo, $y=n^{1/\rho^{-1}(\kappa/L)}$, $I=(X,X+H]$ de extremos enteros con $H\le X$, $H\asymp X\asymp n$. Se pide $g$ con $\sup_I |g-1|\le L^{-1+o(1)}$ y $\|S-g\|_{U^b(I)}\le\exp(- (\log L)^2)$. Es la especialización $A=B=2$, con $|I|\ge n/\exp((\log L)^2)$ para $n$ grande. El modelo puede variar entre intervalos y órdenes. No hace falta la extensión hasta el origen de §5 para los pesos de las aristas. La formulación para lisos y su demostración son trabajo de las notas del proyecto. El teorema 1.1 de T no contiene esta afirmación para lisos.

**Costes simultáneos en las cadenas.** Los sistemas tienen $3\le m\le7$. En el peor caso $b=6$, $T=6144$, $w^{-1/256}=L^{-24}$ y $(\log w)^{O(1)}=L^{o(1)}$. Cada coste de sustitución por norma es a lo sumo $L^{6+o(1)}$ veces el error respectivo, con constantes fijas. Para cada sistema se usa $b=m-1$ y la elección correspondiente de $T$. Es posible particionar cada intervalo de forma de antemano y tomar un mismo modelo por piezas en cada forma. Los límites de la malla, los rectángulos y el módulo se fijan **antes** de hacer tender $n$ a infinito. El límite superior para $w$ de T se cumple porque $T\log L=o(L^{1/10})$ para $T$ fijo.

El peligro en una sustitución directa de $g$ por uno sería pagar $L^{-1+o(1)}$ multiplicado por otros factores de tamaño $L$. Por ello el orden de las operaciones en §3 es el siguiente.

1. Reemplazar por Cramér las formas primas sin máscara, manteniendo las otras formas con sus pesos originales. La diferencia se controla por su norma.
2. Reemplazar por sus $g_i$ las formas lisas sin máscara. La diferencia con el factor correctivo se controla por la expansión en fases, incluso en los primos para los cuales el liso se anula. Los otros pesos admiten la cota por supremo en esta operación.
3. Reemplazar los $g_i$ por uno. Solo aquí se usa su error puntual. Todos los factores salvo el marcado tienen ya supremo conjunto $L^{o(1)}$. Se suma el valor absoluto del peso marcado usando $O(n)$ preimágenes por valor y $\sum_{a\asymp n} B_i(a)=O(n)$.
4. Promediar en la variable libre por la criba elemental de §4, manteniendo la máscara y el peso marcado. El error por valor de la forma marcada es uniforme.

Por tanto no se postula independencia probabilística entre los primos y los lisos, ni coincidencia entre el carácter excepcional de los dos modelos. La máscara puede ser el signo de una discrepancia que dependa de la arista considerada a través del grado total de su vértice. Debe ser función solo del valor de **una** forma en esa aplicación de (1). Dos máscaras arbitrarias simultáneas quedarían fuera de este argumento.

**Conteos escalares.** Para primos basta el teorema de los números primos en progresiones de módulo fijo, $\pi(x;M,r)\sim x/(\varphi(M)\log x)$ para $(r,M)=1$ cuando $x\to\infty$. El paso a densidades rectangulares proyectadas es por sumación parcial o aproximación escalonada, pues las proyecciones son lineales a trozos con un número acotado de saltos. El recuento de lisos hasta $t n$ para $t>0$ fijo también se deduce de [lisosU3](lisosU3.md), §2, sin usar uniformidad en intervalos que toquen el origen. En efecto para $X=t n$, $E=\exp((\log R)^3)$ como allí,
$$
\Psi(X,y)=\sum_{d\le X/E}\mu_y(d)\lfloor X/d\rfloor
+\sum_{e\le E}\sum_{X/E<d\le X/e}\mu_y(d).
$$
El primer término es $X\rho(\log(X/E)/\log y)+O(X/E+X\exp(-L^{0.05}))$ por (4) de esa nota. El segundo es $O(X L^{-2+o(1)})$ por la fórmula (3) del carácter principal, ya que $F_0$ es $O(L^{-2+o(1)})$ en $[X/E,X]$ y $\log E=L^{o(1)}$. La ecuación de Dickman da así $\Psi(t n,y)=t n(\kappa/L+O(L^{-2+o(1)}))$. Este argumento justifica también el tamaño total de las obligaciones empleado en §6. Para los residuos lisos en intervalos positivos basta (8) de la misma nota con módulo fijo. Ningún cero excepcional de la descomposición de los lisos se descarta por una cota destinada a $w=L^T$.

**Redondeo.** Se usa la forma asintótica del teorema de Pippenger–Spencer, para hipergrafos finitos $r$-uniformes con $r$ fijo, grado máximo $D'\to\infty$, grado mínimo $(1-o(1))D'$ o mayor y codegrado máximo $o(D')$. El índice cromático es $(1+o(1))D'$. La regularización de §6 da grado mínimo y máximo exactamente $\lceil D\rceil$, codegrado $O(1)$ y tamaño de arista fijo $r$ incluso cuando se añaden vértices privados. La reducción a esas hipótesis, el uso de los colores para el beneficio y el muestreo ponderado son pasos de esta prueba.

### 7.2. Dependencias del resultado interno para lisos

Para distinguir con precisión lo que se reutiliza de T, el siguiente es el inventario de las aplicaciones no elementales en la rama lisa. Solo se necesita el caso de intervalos positivos a escala $n$ y un número fijo de órdenes. Escribimos $R(C)=\exp((\log L)^C)$ y $Z$ para una cota $R(C')$ cuyo exponente fijo puede aumentarse en cada una de un número acotado de operaciones. En este apartado $b$ denota el orden de uniformidad, $s_0$ el paso nilpotente, $D_0$ la cota de dimensión y $V$ la cota de complejidad.

**Distribución inicial de los primos grandes.** T, proposición 6.8 y fórmula (6.54), pp. 41–43, utiliza $0<\epsilon\le1/12$, $X$ suficientemente grande en función de $\epsilon$, un intervalo en $[X,3X]$ de longitud $H\ge X^{7/12+\epsilon}$, un nivel $2\le w_0\le\exp((\log X)^{1/10})$ y una progresión no vacía de módulo $r\le w_0$. Para (6.54) se pide además una clase reducida y longitud abarcada $Y\ge X^{7/12+\epsilon/2}$. La suma de $\Lambda$ da $Y/\varphi(r)$ menos la integral del término de Siegel si el conductor excepcional divide $r$, con error $O_\epsilon(Y\exp(-2(\log X)^{1/10}))$. En [lisosU3](lisosU3.md), §2, se puede tomar $\epsilon=1/24$, $X\ge y/2$, clases reducidas en tramos diádicos y cortes de longitud al menos $X^{0.95}$. Al pasar del tramo a la longitud abarcada por la clase y viceversa se pierden $O(r)$ extremos. Los tramos más cortos se acotan trivialmente. Como $\log y=L^{1-o(1)}$, se admite el nivel $w_0=R(C_b)$ de la elección jerárquica de esa nota para todos los tramos. El nivel es el mismo incluso si finalmente el modelo se construye con el parámetro menor $R(C_a)$. La posible pareja excepcional es la de T, definida por el cero real $\beta\ge1-c_0/\log w_0$ de un carácter real primitivo de conductor $\le w_0$, única por Landau–Page con su constante absoluta. La descomposición de $\mu_y$, las convoluciones, el tratamiento del carácter en el modelo liso, el modelo puntual y su precisión en progresiones se prueban en §§2–4 de aquella nota. Se usa el equivalente clásico de Dickman $-\log\rho(u)\sim u\log u$ para $u\to\infty$, junto con $u\rho'(u)=-\rho(u-1)$ y la ecuación de Buchstab. El régimen es $u\sim\log L/\log\log L$.

**Inversión y reducción vertical.** T, lema 3.9, vale para un intervalo entero finito no vacío y una función de módulo a lo sumo uno de norma normalizada $U^b\ge\delta$, $0<\delta\le1/2$, $b\ge2$ entero. Da un nilmanifold filtrado de grado y paso a lo sumo $b-1$, sucesión polinómica, test de módulo a lo sumo uno, correlación normalizada $\ge\rho_0>0$ y cotas $D_0,\log V,\log(1/\rho_0)\le(\log(2/\delta))^{O_b(1)}$ para dimensión, complejidad y norma Lipschitz acotada por $V$. Se aplica a $1_P(S-g)/(C_1L)$ sobre el intervalo ambiente, con $C_1$ fijo suficiente. Una violación de la cota en la aplicación $P=I$ da $\delta\ge1/Z$. Así $D_0=(\log L)^{O(1)}$ y $V,1/\rho_0\le Z$.

El lema 3.10 de T requiere $1\le s_0\le b-1$, grado $\le b-1$, $D_0,V\ge2$, función y test acotados por uno, sucesión polinómica, test $V$-Lipschitz y correlación $\ge\rho_0$ con $0<\rho_0\le1/2$. Se reduce $\rho_0$ si hace falta. Se pasa a un cociente de paso menor, o a uno de paso $s_0$ con último grupo central unidimensional y un nilcarácter vertical de frecuencia no nula $|\xi|\le Q$, con $2\le Q\le(V/\rho_0)^{D_0^{O_b(1)}}$. La correlación persiste con cota $\rho_0/Q$ y la complejidad y norma Lipschitz son $\le Q$. La progresión corriente se incorpora al peso en el intervalo ambiente. El indicador evita aplicar inversión en un nuevo intervalo corto.

**Descenso por tipos.** Tras la reducción no nula se usa la descomposición de [lisosU3](lisosU3.md), §5. En T, definición 4.1, ambos tipos exigen $\sum_{a\le Y}|\alpha(a)|^2\le\delta^{-1}Y$ para todo $Y\ge1$. El tipo I pide soporte hasta $A_I\ge1$ y $\|\beta\|_{\rm TV(\mathbb N;q)}\le\delta^{-1}$ para un entero $1\le q\le\delta^{-1}$. El tipo II pide soporte en el rango correspondiente y $\sum_{a\le Y}|\beta(a)|^4\le\delta^{-2}Y$ para todo $Y\ge1$. Para I basta $|\alpha(a)|\le L^{10}\tau(a)$ hasta $E^2$ y cero después, la cota $\sum_{a\le Y}\tau(a)^2\ll Y\log^3(2Y)$ y el carácter periódico de período $\le Z$ o la función uno. En II ambas sucesiones tienen módulo a lo sumo uno. El parámetro común $0<\delta\le1/10$ puede tomarse de tamaño $1/Z$ reduciéndolo para satisfacer a la vez la correlación máxima de tamaño $\delta H$ en subprogresiones y todas las cotas.

Las proposiciones 4.3 y 5.2 de T requieren $2\le H\le X$, una sucesión polinómica y nilcarácter vertical no nulo en el cociente anterior, $|\xi|\le V/\delta$, norma Lipschitz $\le V$, módulo a lo sumo uno, $D_0,V\ge2$ y el último grupo central unidimensional. Se amplía $V$ para incluir el $Q$ del lema 3.10.

* Para I, proposición 4.3, grado $\le b-1$ y $1\le s_0\le b-1$. El parámetro de salida es $R_*=(V\log X/\delta)^{D_0^{O_b(1)}}$. La alternativa $H\le R_*A_I$ es imposible con $A_I=E^2=n^{o(1)}$.
* Para II no abeliano, proposición 5.2, $D_0,X,H,A_{II}$ enteros, $1\le A_{II}\le X$, $2\le s_0\le b-1$, grado $\le b-1$ y soporte de $\alpha$ en $(A_{II},2A_{II}]$. El parámetro de salida es $Q_*=(V/\delta)^{D_0^{O_b(1)}}$. La alternativa $H\le Q_*\max(A_{II},X/A_{II})$ es imposible con $n^{0.39}\le A_{II}\le n^{0.42}$.

Ambas proposiciones dan factorización por un subgrupo conectado racional de paso menor, con complejidad, suavidad y período del factor racional módulo la red acotados por el parámetro de salida. El paso geométrico tras (7.12) en T, pp. 48–49, es el que permite congelar el factor suave en intervalos y cambiar la red por conjugación con un elemento racional. La aplicación concreta con el peso $S-g$ se da en [lisosUk](lisosUk.md), §4. La proposición 7.1 de T no se aplica al peso liso. El tipo II **abeliano** se resuelve en §§2–3 de esa nota por el argumento propio de fases y refinamiento. Se vuelve a la correlación del peso original tras obtener la factorización o aproximación de fase. El paso disminuye a lo sumo $b-1$ veces. Los costes permanecen de tamaño $Z$ porque $D_0$ es una potencia fija de $\log L$. El exponente de $Z$ se determina antes de elegir el parámetro final $C$ de las progresiones pequeñas, con la jerarquía de dos niveles indicada en dicha nota. Este orden de elección evita una suposición circular de uniformidad de los lisos frente a su propio modelo.
