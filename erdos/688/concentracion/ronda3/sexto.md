# Liberar primos hasta un sexto y superar el umbral de paridad

Prueba escrita, sin formalización Lean. La comprobación de la relajación utiliza [sexto.json](sexto.json) y [verificar_sexto.py](verificar_sexto.py), con aritmética exacta. Para la parte analítica usamos [innovacion.md](innovacion.md) y sus referencias.

Fijamos $L=\log n$, $b=\lceil n/2\rceil$, $\kappa=21/20$, $y=n^{1/\rho^{-1}(\kappa/L)}$. Para todo $n$ suficientemente grande se obtiene una cobertura con el centro fijado hasta $n/6$. En consecuencia
$$\boxed{\displaystyle \varepsilon_n\ge\frac1{\rho^{-1}(1.05/\log n)}}.$$
Se mejora el coeficiente, sin variación en el orden de magnitud. La idea es mover un primo $p\in(n/6,n/4]$ por un liso impar $h$ y aprovechar tres distancias impares $h,2p-h,2p+h$. Los puntos liberados de distancia $2p$ los recuperaremos con otras clases.

## Clases y obligaciones

Retiramos del centro subconjuntos de primos $A\subset(n/4,n/2]$ y $B\subset(n/6,n/4]$. Mantenemos en el centro los restantes primos entre $y$ y $n/2$. Llamemos $C=A\cup B$. Además de los lisos, la lista de obligaciones incluye las distancias $q\in C$ y $2v$ con $v\in B$, cada una en los dos lados de $b$. Son todas las obligaciones posibles, pues $3v>n/2$ si $v\in B$. Aceptamos un punto ficticio de borde. Las familias son disjuntas porque $y<n/6$ y los primos de $C$ son impares.

En la tabla se dan desplazamientos con signo respecto de $b$. Se pone la mitad de la masa en esa orientación y la otra mitad en la reflexión. Las letras $p,v,P$ denotan respectivamente un primo de clase retirado, un primo de $B$ y un primo libre $>n/2$. El significado del tipo A en los datos para una **distancia** es pertenencia a $C$. Las distancias señaladas como lisas son positivas. Los números de tipo $0,1,2,3$ representan los residuos módulo 6 de las distancias positivas en $\{0\},\{1,5\},\{2,4\},\{3\}$ respectivamente.

|Registro y parámetros|Clase|Desplazamientos cubiertos|Tipos y condiciones|
|---|---|---|---|
|`mixed,p,h,d,i,j,r`|$p\in A$|$h,d(p+dh),-d(p-dh)$|$d=\pm1$, $h$ liso tipo $r=0,2$, $p+dh\in C$, $p-dh$ liso tipo $r+1$|
|`side,p,h,j,d,r,t`|$p\in A$|$d(p+dh),-d(p-dh)$|$d=\pm1$, distancias de tipos $r,t\in\{1,3,\mathrm A\}$|
|`odd4,p,h,i,j,d`|$p\in B$|$h,2p+h,-(2p-h),d(p+dh)$|$d=\pm1$, $h$ liso tipo 3, $2p\pm h\in C$, $p+dh$ liso tipo 2|
|`slot4,p,v,i,j,r,t`|$p\in A$|$2(p-v),-2v,-(2v-p),3p-2v$|$v\in B$, $2v-p,3p-2v$ de tipos $r,t$, $2(p-v)$ liso divisible por 4, tipo 2 si $r=3$ y tipo 0 en otro caso|
|`slot5,p,h,i,j,z`|$p\in A$|$h,-(2p-h),-(p-h),p+h$|$p\pm h\in C$, $h,2p-h$ lisos pares de tipos 0 y 2, respectivamente. Si $z=1$ solo $h$ es múltiplo de 4, si $z=0$ solo $2p-h$ lo es|
|`free,i,j,r,t`|$P=x+z$|$-x,z$|$x$ liso par tipo $r$, $z$ impar tipo $t$|
|`twice,i,j,t`|$P=2v+z$|$-2v,z$|$v\in B$, $z$ liso impar tipo $t$|

En cada fila las posiciones son congruentes módulo la clase indicada. En particular los cuatro desplazamientos de `slot4` son $2(p-v)+kp$ con $k=0,-2,-1,1$. Para `side` solo interesan los dos extremos. No se exige que el desplazamiento $h$ sea liso en ese caso. El parámetro $h$ se toma positivo. En `slot4`, por ser $p,v$ impares, el liso $2(p-v)$ necesariamente es múltiplo de cuatro. La capacidad del conjunto de estos múltiplos se controla por separado.

## Comprobación racional

Usamos la escala $1/n$ para las posiciones y $L/n$ para las cardinalidades. Inicialmente usamos $K=1.050567$ en vez de $\kappa$. La malla tiene paso $1/N$ con $N=120$. En cada registro la última entrada, omitida en la tabla, es un entero $m$ y escribimos $w=m/10^8$. En los registros `a,i` y `b,i` fijamos en $w$ la probabilidad $a$ de selección en la celda $i$ del respectivo intervalo de primos. Fuera de las celdas indicadas la probabilidad es cero. Las restantes filas tienen masa $w/N$, uniforme en un segmento. Los dos primeros parámetros de la tabla son el origen, medido en unidades de malla. El vector director en las mismas unidades es $(i,j)$, salvo en `side` donde es $(1,2j)$, y en `free`, `twice` donde es $(1,1)$. En todos los casos se suma el vector multiplicado por una variable uniforme en $(0,1)$.

La proyección entre nodos $x,x'$ carga densidad $w/|x-x'|$ en cada celda recorrida. Con `python3 verificar_sexto.py` se comprueban los rangos, la no constancia de cada proyección y las capacidades siguientes.

* Para un primo retirado las capacidades de clase, de las dos obligaciones conjuntas de distancia $q$ y de las dos de distancia $2q$ si procede, son $a,2a,2a$. En esta última se proyecta en $q$.
* Para los libres la capacidad es 1.
* Para los lisos las capacidades conjuntas de ambos signos son $K(1,2,2,1)/3$ según el tipo. Para cada tipo par se reserva a `slot4` y `slot5` la capacidad que utilizan en cada clase módulo 4, sin exceder la mitad de la capacidad del tipo en cada una. Se carga tanto en el tipo completo como en la clase específica.

Denotemos por $a_*,b_*$ las masas de $A,B$. Una arista de clase retirada tiene beneficio igual al número de obligaciones de la fila. Una de clase libre tiene beneficio 1 al costar un primo libre. Para la suma ponderada $G$ de beneficios se verifica exactamente
$$
\frac{\kappa}K(K+2a_*+4b_*-G)
=\frac{2000002787}{4002160000}<\frac12-\frac1{4000}.
$$
Se multiplican todas las masas y probabilidades de selección por $\kappa/K$. Al pasar de segmentos a densidades rectangulares $W$ se permite una pérdida de beneficio menor que $1/4000$. Se procede como en innovacion, cortando cerca de todos los cruces de malla, engrosando por convolución y aproximando por debajo. Se mantienen los soportes en las celdas correspondientes y todas las capacidades. En `side` se puede hacer este paso en coordenadas $(p,p+dh)$ de determinante absoluto uno, para no imponer cortes en una forma extra.

## Residuos pequeños

En cada celda y tipo par distribuimos el uso liso ordinario entre las clases módulo 4 de 0 y 2, en proporción a las capacidades sobrantes después de reservar a `slot4` y `slot5` sus cargas específicas. Esto es posible por las dos cotas simultáneas. Si la carga ordinaria es cero se omite. Fuera de esas dos familias hay a lo sumo un liso par por arista. Al engrosar los segmentos, las cotas por celda siguen siendo válidas también para cada reparto fijo, porque cada contribución proyectada estaba acotada por su densidad en el segmento original.

En `slot4` trabajamos con la forma primitiva $t'=p-v$ y el peso de lisura de $t'$. Como $y\ge2$, la lisura de $2t'$ es equivalente a la de $t'$. El vértice de obligación es siempre la distancia real $2t'$. Las clases permitidas de $t'$ módulo 12 son $\{0,6\}$ si $2t'$ es de tipo 0 y $\{2,4,8,10\}$ si es de tipo 2. Al duplicar, ambas listas dan márgenes uniformes en las clases de su tipo múltiplos de cuatro.

Para cada fila y cada reparto de paridad se distribuye su masa uniformemente entre todos los pares de residuos módulo 12 de las dos coordenadas que cumplan los tipos. Cada forma prima debe ser una unidad. El verificador enumera los 144 pares, exige al menos uno y comprueba la uniformidad de **cada** forma en sus clases, incluida $t'$. También verifica que las formas de la arista son primitivas, dos a dos independientes, con determinantes de valor absoluto en $\{1,2,3,4\}$, que son a lo sumo cinco y que como máximo dos son lisas.

## Pesos a partir de 5

Damos el detalle de la transferencia, incluidas las variaciones frente a innovacion. Para un par de residuos admisible fijo módulo 12 asignamos peso $\Lambda'$ a cada forma prima y $S=L1_{\rm liso}/\kappa$ a cada forma lisa en los enteros positivos. Multiplicamos por $12^2/3^k$, donde $k$ es el número de formas primas. Sea $s$ el número de formas lisas. Para cada primo $5\le\ell\le w=L^{1024}$ introducimos la corrección
$$
\left(1-\frac1\ell\right)^{k-1}\frac{\ell-s}{\ell-k+1-s}
\prod_{f\text{ lisa}}
\left(1-\frac{k-1}{\ell-s}1_{\ell\mid f}\right).
$$
El denominador es positivo porque $k+s\le5$. La constante inicial es $1+O(\ell^{-2})$ y los factores variables están en $[0,1]$. Es una función acotada que se factoriza por las formas lisas.

Consideremos el modelo local en el que cada forma prima recibe el peso $\ell/(\ell-1)$ fuera de cero y cero en cero. Después de fijar una forma prima en un residuo no nulo, las $\ell$ posibilidades de la segunda coordenada incluyen $k-1$ raíces prohibidas y $s$ raíces de lisos, todas distintas por los determinantes. Cada raíz lisa recibe probabilidad $1/\ell$ tras la corrección y las $\ell-k+1-s$ posibilidades ordinarias se reparten $1-s/\ell$ por igual. De aquí que la masa media sea uno y cada forma prima uniforme sobre unidades. Cada forma lisa es uniforme en todos los residuos, pues su probabilidad de anularse es $1/\ell$ y los valores no nulos se reparten por homotecias. Por tanto, si se fija una forma cualquiera en un valor admisible y se omite su peso primo individual cuando lo tiene, la media sobre la otra coordenada vuelve a ser uno. Esto incluye el caso de tres o cuatro primos.

## Identidad de grado

Sea $B$ el producto corregido, incluida la restricción del par de residuos. Si $v$ es una forma del sistema, $r$ su residuo módulo 12 y $B_v$ su peso individual, escribimos $d_v=3$ para primo y $d_v=1$ para liso. Para una densidad rectangular $W$ y su proyección $W_v$ sobre esta forma primitiva se cumple, uniformemente en la máscara $|f|\le1$,
$$
\frac1{n^2}\sum W B f(v)=
\frac{12}{d_v n}\sum_{v\equiv r\ (12)} B_v(v) f(v)W_v(v/n)+o(1).
\tag{1}
$$
La primera suma es sobre las dos coordenadas enteras, con $W$ evaluado tras dividirlas por $n$. En `side` usamos las coordenadas indicadas arriba, manteniendo el mismo sistema de formas por el cambio unimodular.

Sustituimos todos los pesos primos salvo el de $v$ si corresponde por $B_w$ de ternas. Para $m$ formas, $3\le m\le5$, se usa el teorema 1.1 de [Teräväinen](https://arxiv.org/abs/2610.03707v2) con orden $m-1$, $\epsilon=1/10$ y $w=L^{1024}$. Los cortes de cada forma prima son intervalos fijos positivos a escala $n$, particionables para que $X^{5/8+\epsilon}\le H\le X$. El término $w^{-2^{-(m-1)-2}}$ es $O(L^{-16})$. En la eliminación del modelo de Siegel basta usar $1-\beta\gg q^{-1/2048}$ para $q\le w$, lo que da $X^{\beta-1}\ll\exp(-c\sqrt L)$. La restricción módulo 12 de una forma sustituida se expande en fases lineales que conservan las normas enteras de orden al menos dos. El argumento de ternas, sección 3, en un grupo cíclico de tamaño primo entre $50n$ y $100n$ sigue siendo válido. Las dos coordenadas de los rectángulos son formas del sistema, no hay vuelta modular en las demás y los cubos en cada intervalo se elevan por unicidad de sus diferencias. Se aplica Cauchy–Schwarz por el núcleo de cada una de las $m-1$ formas restantes. Las otras funciones son $O(L)$, de modo que el coste es $o(n^2)$, incluido el de descartar potencias propias. Los residuos de las coordenadas de cada rectángulo fijan los de todas las formas.

Queda la criba. Indicamos por qué no aparece ninguna nueva hipótesis sobre lisos en cinco formas. Elegimos una coordenada $t$ que complete $v$ a un cambio unimodular, posible por primitividad. Los residuos de $v,t$ módulo 12 están fijados. Si hay una o dos formas lisas no enmascaradas elegimos una de ellas $u=av+ct$ con $c\ne0$ y aproximamos los dominios en coordenadas $(v,u)$ por rectángulos interiores y exteriores fijos. Si no queda ninguna, usamos $(v,t)$. Se hace tras la sustitución por $B_w$ y con máscara no negativa, extendiendo después por signos. La diferencia de áreas es arbitrariamente pequeña y las proyecciones principales con máscara uno convergen por el recuento en clases fijas. Los cortes pueden mantenerse dentro de los rangos positivos de todas las formas. Al proyectar sobre $v$, un intervalo en $u$ de longitud $n\lambda$ da longitud $n\lambda/|c|$ en $t$.

Como en innovacion, cada factor local de la criba es $C_\ell(v)(1-r_\ell(v,t))$ con $0\le r_\ell\le1$. Se extraen en $C_\ell$ las normalizaciones de los primos sustituidos, la constante inicial de corrección y el factor correctivo de $v$ si es liso. Las restantes exclusiones o reducciones de peso se concentran en a lo sumo cuatro clases de $t$ módulo $\ell$. Tenemos
$$
g_\ell(v):=\mathbb E_{t\bmod\ell} r_\ell(v,t)=1-1/C_\ell(v)\le4/\ell
$$
por la cuenta local. Si $v$ es primo, es mayor que $w$ en el soporte. El producto de los $C_\ell$ es $L^{o(1)}$ por Mertens.

Para cada término $\prod_{\ell\mid d}r_\ell$ de la criba con $d$ libre de cuadrados de primos entre 5 y $w$ y $d\le L^D$ para $D$ fijo, fijamos clases de $v,t$ módulo $M=12d$. Hay $O(d\,4^{\omega(d)})$ pares relevantes. Se mantienen los factores que dependen solo de $v$. En ausencia de lisos adicionales el recuento en $t$ es inmediato. Con uno solo, $u$ recorre una progresión de módulo $|c|M$ para cada $v$ fijo. Por (9) de margen, válida para todo exponente fijo en el módulo, el peso $S(u)$ puede sustituirse por uno con error $O((n/d)L^{-1+o(1)})$ por clase de $t$ y valor de $v$. Sumando para cada $v$ las $\le4^{\omega(d)}$ posibilidades de $t\bmod M$ se obtiene coste total $O(n^2d^{-1}L^{-1+o(1)})$.

Con dos lisos adicionales, $v$ es primo. Sea $u'=a'v+c't$ el segundo liso. El sistema se transforma en
$$
cu'=(ca'-c'a)v+c'u
$$
con tres coeficientes no nulos. Para un par fijo $v\equiv v_0,t\equiv t_0\pmod M$ se impone exactamente la pertenencia a la red entera exigiendo
$$v\equiv v_0\pmod M,\qquad u-av\equiv ct_0\pmod{|c|M}.$$
En efecto recuperamos $t=(u-av)/c$ en su clase y después $u'$ es único. Se descompone en $O(1)$ pares de clases de $v,u$ módulo $|c|M$. Para $u'$ basta imponer un intervalo positivo fijo que contenga todas sus posiciones. Para usar la ortogonalidad se puede descomponer también $u'$ en clases módulo $M$, pues la clase de $u'$ ya queda fijada por $v_0,t_0$. Con esos tres módulos, iguales salvo un factor acotado, los índices de progresión satisfacen una ecuación lineal de coeficientes enteros no nulos fijos tras dividir por $M$. El lema (1) de innovacion y Hölder permiten sustituir sucesivamente ambos pesos lisos por uno, con coste por par de clases $O((n/d)^2L^{-1/3+o(1)})$. El coste agregado es $O(n^2d^{-1}L^{-1/3+o(1)})$. Este paso resuelve también el caso de determinantes mayores que uno. No se ha eliminado la condición de red entera.

En consecuencia, el término principal de la suma en $t$ es su longitud dividida por 12, multiplicada por $\prod_{\ell\mid d}g_\ell(v)$. Los errores de redondeo están absorbidos por las cotas anteriores. Aplicamos la misma criba por bloques de innovacion, con truncamientos pares $2(K'+j)$ en los bloques $w^{2^{-j-1}}<\ell\le w^{2^{-j}}$. Para $K'$ fijo los módulos son potencias acotadas de $L$ y el coste normalizado queda acotado por
$$
L^{-1/3+o(1)}(1+\log\log w)\prod_{5\le\ell\le w}(1+1/\ell)=o(1).
$$
El argumento de Bonferroni con las medias funciona porque $g_\ell\le4/\ell\le4/5$ y las sumas por bloque están uniformemente acotadas. La normalización $\prod C_\ell$ cancela $\prod(1-g_\ell)$ al tomar primero el límite en $n$ y luego en $K'$. Queda $12^2 3^{-k}3^{k-1_{v\text{ primo}}}/12=12/d_v$. Esto prueba (1).

## Del recuento al emparejamiento

Se añade un vértice por cada primo que puede escoger clase y uno por cada obligación en cada lado, manteniendo separadas las distintas funciones de un mismo primo. Antes de seleccionar $A,B$ se usan todos los primos en sus intervalos. Para las obligaciones de distancia $2v$ la etiqueta de cálculo es $v$. Para los lisos la etiqueta es la distancia real, también cuando se representan mediante $t'$ en `slot4`.

Asignamos peso $WB/L$ a la arista, con $W$ ya repartido entre orientaciones y pares de residuos. La identidad (1), con máscara igual al signo del error de grado, da discrepancia absoluta total $o(n^2/L)$ en los grados ponderados para cada tipo de arista y cada papel, pues solo hay un número fijo de repartos. El objetivo es $n$ veces la carga marginal dividida por la densidad de vértices antes de la selección. Para los primos esta densidad es 1, con residuos uniformes entre las cuatro unidades y $\log p/L=1+O(1/L)$. Para una distancia lisa de residuo fijo es $\kappa/12$ en cada lado. En `slot4` la proyección en $t'$ tiene densidad doble que la de la distancia $2t'$, pero cada residuo admisible de $2t'$ tiene dos preimágenes equiponderadas. Los factores se cancelan. Así se pueden sumar los grados de todas las familias en un mismo vértice de obligación. Por las capacidades, los objetivos totales son a lo sumo $n$ en los lisos y primos libres, y $na$ en los papeles de primos retirables. La masa ponderada total de cada familia es su masa continua por $n^2/L$, con error $o(n^2/L)$, tomando máscara uno en el primo de clase.

Seleccionamos cada primo de los dos intervalos independientemente con su probabilidad $a$ ya escalada. Exigimos que todos los primos retirables de la arista estén seleccionados y dividimos su peso por el producto de dichas probabilidades, acotadas inferiormente en los soportes utilizados. Los primos son distintos en cada arista. En `odd4` se tiene $0<h<p$ porque $2p+h<n/2$ y $p>n/6$. En `slot4` se tiene $2v-p<v<p<3p-2v$. En las demás familias la distinción se deduce de los intervalos y $h>0$. De ser preciso las fronteras se suprimen en el engrosamiento. Por tanto, en los vértices seleccionados la esperanza condicionada del grado es el anterior dividido por $a$, y en los demás vértices que no requieren selección se conserva.

Hay $O(n)$ términos por vértice de peso $O(L^4)$. Condicionada la selección del primo del vértice cuando corresponda, cada término aleatorio comparte selecciones no fijadas con $O(1)$ otros términos, pues el papel de ese segundo primo y el del vértice determinan las dos coordenadas. Los términos deterministas tienen varianza nula. Sumando las desviaciones absolutas esperadas para cada familia y papel se obtiene $O((n/L)\sqrt n L^4)=o(n^2/L)$. Como en innovacion, los tamaños y las sumas de objetivos de grado en las clases seleccionadas se concentran por independencia y varianza, con error $o(n/L)$ y $o(n^2/L)$ respectivamente. Se elige una realización con esas estimaciones. En particular el exceso total sobre $n$ es $o(n^2/L)$ y se conserva la masa ponderada por familia, leyéndola en el papel de clase de esa familia.

Se suman los pesos de las aristas repetidas si las hubiera, con multiplicidad acotada. Muestreamos cada arista independientemente con probabilidad su peso dividido por $C_0L^4$ para una constante suficiente. Para $D=n/(C_0L^4)$ los grados tienen desviación absoluta total esperada $O((n/L)\sqrt D)=o(Dn/L)$, también por familia. Eliminando excesos sobre $\lceil D\rceil$ se pierden $o(Dn/L)$ aristas, de beneficio a lo sumo cuatro. Queda beneficio total $((\kappa/K)G-\eta+o(1))Dn/L$ con $0\le\eta<1/4000$ la pérdida del engrosamiento. Se completa cada arista hasta tamaño cinco con vértices privados. El codegrado es acotado, porque dos vértices en papeles fijos determinan los parámetros, también cuando uno se representa por una distancia doble.

La regularización de octavo funciona con cinco índices de copia por bloque y un módulo primo mayor que $\max(5,\lceil D\rceil)$. El codegrado queda acotado y el grado es $\lceil D\rceil\to\infty$. El teorema de Pippenger–Spencer, citado en parejas, permite promediar el beneficio de las aristas originales de una copia sobre $(1+o(1))D$ colores. Resulta un emparejamiento de beneficio al menos $((\kappa/K)G-\eta-o(1))n/L$.

Los primos de clases libres usados en el emparejamiento cubren dos obligaciones cada uno. Se destinan los demás a las obligaciones pendientes, uno por cada una. La necesidad total de primos libres tiene coeficiente a lo sumo
$$
\frac{\kappa}K(K+2a_*+4b_*-G)+\eta+o(1)<1/2
$$
con margen fijo. Por el teorema de los números primos hay suficientes. Esto termina la construcción.
