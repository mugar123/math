# Cadenas completas de hasta seis obligaciones

Intervalos, ronda 3. Prueba escrita y certificado racional. Usamos [lisosU3](lisosU3.md) y [lisosUk](lisosUk.md), las cotas para primos de Teräväinen y el argumento de emparejamientos de [sexto](sexto.md). No se trata de una formalización en Lean.

## 1. Resultado

Sea $L=\log n$, $b=\lceil n/2\rceil$, $y=n^{1/\rho^{-1}(\kappa/L)}$. Para cada $n$ suficientemente grande existe una cobertura por clases de primos mayores que $y$ y a lo sumo $n$, manteniendo el centro $b$ para todos los $y<p\le n/6$, con

$$\boxed{\kappa=1.1167,\qquad \varepsilon_n\ge\frac1{\rho^{-1}(1.1167/\log n)}.}$$

La diferencia constructiva frente a sexto es permitir que un solo primo retirado cubra hasta seis obligaciones, sin limitar a dos el número de distancias lisas. En las cadenas largas se admite que dos de ellas sean simultáneamente divisibles por cinco cuando los índices de las posiciones difieran en cinco. No se presupone que los lisos en varias formas sean independientes.

## 2. Obligaciones y patrones

En lo que sigue la longitud se mide en unidades de $n$ y la masa en unidades de $n/L$. Retiramos del centro un subconjunto $C$ de los primos en $(n/6,n/2]$. Hay dos clases de pasos dentro de $C$: llamaremos A a los mayores que $n/4$ y B a los demás. Mantenemos en el centro todos los demás primos hasta $n/2$, con extremo inferior abierto $y$. Los primos $P>n/2$ son libres. Las obligaciones en cada lado del centro son:

* las distancias positivas $y$-lisas hasta $n/2$,
* las distancias $q$ para $q\in C$,
* las distancias $2v$ para $v\in C$ de clase B.

Esta lista basta porque $3v>n/2$ para $v\in C$ y todo producto de dos primos mayores que $n/6$ excede $n$. El centro mismo está cubierto, y si una de las dos posiciones de distancia $n/2$ es ficticia no perjudica añadirla. Las familias son disjuntas.

En cada registro se usa un segmento de parámetros y se reparte la masa en las dos orientaciones reflejadas respecto del centro. Las cadenas de paso $p\in C$ usan el residuo de $b+h$ o de $b-h$, con $0<h<p$. En la orientación positiva cubren los desplazamientos $h+jp$ de la tabla.

| Registro | Clase del paso | Índices $j$ | Beneficio |
| --- | --- | --- | --- |
| A3 | A | $-1,0,1$ | 3 |
| A4 | A | $-2,-1,0,1$ | 4 |
| B5 | B | $-2,-1,0,1,2$ | 5 |
| B6 | B | $-3,-2,-1,0,1,2$ | 6 |

Cada distancia $|h+jp|$ se exige lisa o igual a un primo de $C$, según su etiqueta. Las etiquetas de las obligaciones tienen esta convención en los datos:

* La terna $(d,e,f)$ se refiere a un liso, $d$ su resto módulo dos, $e$ el indicador de divisibilidad por tres, $f$ el de divisibilidad por cinco.
* La letra A en una **obligación** significa $q\in C$, incluidas las dos clases de pasos.
* La letra B en una obligación significa $2v$ para $v\in C$ de clase B. Solo aparece en los registros libres.

Un registro F cubre los desplazamientos $-x,z$ con el primo libre $P=x+z>n/2$. Aquí $x$ es liso par o de etiqueta B, y $z$ es liso impar o de etiqueta A. Su beneficio es uno, porque cubre dos obligaciones a coste de un primo libre.

## 3. Datos racionales y paso al continuo

La primera tabla es [cad84.json](cad84.json). El [verificador](verificar_cadenas.py) se ejecuta con
```
python3 verificar_cadenas.py 84 1.116112 1.116
```
Aquí $N=84$ indica el tamaño de la malla, $K=1.116112$ es la densidad de trabajo y $\kappa=1.116$ el objetivo final. Los 377 registros tienen peso $w$ igual al último entero dividido por $10^{10}$.

* El registro `a,i` fija la probabilidad $a_i=w$ de retirar un primo en la celda de extremos $i/N,(i+1)/N$. Se suman los registros de la misma celda si procede. La probabilidad es cero en las celdas no indicadas.
* El registro de cadena `tipo,p,h,i,j,etiquetas` da masa $w/N$, uniforme en el segmento de coordenadas $((p+it)/N,(h+jt)/N)$ para $0<t<1$. Las etiquetas van en orden creciente de índice.
* El registro `F,i,j,r,s` usa las coordenadas $((i+t)/N,(j+t)/N)$, con masa $w/N$. La primera coordenada es $x$ salvo que $r$ sea B, en cuyo caso es $v=x/2$. La segunda es $z$.

Las etiquetas lisas y las de primos se proyectan sobre su propia forma. En particular B se proyecta en $v$, no en $2v$. Una proyección de extremos $l/N,m/N$ tiene densidad $w/|l-m|$ en cada celda recorrida. El programa comprueba que todas las proyecciones son no constantes, tienen el rango correcto, y las capacidades se respetan en cada celda. La capacidad del paso retirado es $a_i$, la de cada tipo de obligación prima es $2a_i$ donde tenga sentido, y la de un paso libre es uno. La capacidad conjunta de ambos signos para cada etiqueta lisa con $r$ residuos módulo 30 es $Kr/15$. Las orientaciones se reparten por igual.

Denotemos por $a_*,b_*$ las masas retiradas de pasos A y B y por $G$ la masa de los registros de aristas ponderada por sus beneficios. El certificado verifica
$$\frac12-\frac\kappa K(K+2a_*+4b_*-G)=
\frac{110851357}{2232224000000}>\frac1{50000}.$$

El certificado final [cad120.json](cad120.json) se verifica de la misma forma con
~~~
python3 verificar_cadenas.py 120 1.116773 1.1167
~~~
Contiene 532 registros y da, con $N=120,\ K=1.116773,\ \kappa=1.1167$,
$$\frac12-\frac\kappa K(K+2a_*+4b_*-G)=
\frac{213567935687}{6700638000000000}>\frac1{32000}.$$
Ambas tablas admiten además la [auditoría independiente](auditar_cadenas.py). El optimizador [cadenalp.py](cadenalp.py) solo propone candidatos, su aritmética flotante no interviene en la verificación.

Multiplicamos las probabilidades y masas por $\kappa/K$. Se pasa de segmentos a densidades rectangulares $W$ con pérdida ponderada menor que $1/50000$. Para ello cortamos entornos pequeños de los extremos y de todos los cruces de una proyección con la malla, engrosamos lo restante por convolución con un mismo núcleo continuo en todas las piezas de cada registro, de probabilidad en un disco suficientemente pequeño, y aproximamos por debajo con escalones rectangulares. Una proyección no sale de su celda durante el engrosamiento de cada pieza, y la convolución proyectada no supera la densidad original de la celda. Todas las capacidades se mantienen. En cada rectángulo las formas son positivas de tamaño proporcional a $n$ y los signos de todos los desplazamientos están fijados.

## 4. Condiciones locales

Cada sistema contiene las dos coordenadas y las demás formas de la arista, contando una sola vez cada papel. En una cadena son $p$ y las distancias $\pm(h+jp)$ tomadas positivas. En F son la primera coordenada $x$ o $v$, la segunda $z$ y la suma $x+z$ o $2v+z$. Las formas son primitivas, dos a dos independientes y tienen determinantes en valor absoluto de uno a cinco. En cada caso el verificador enumera las 900 parejas de residuos de las coordenadas módulo 30. Comprueba que existen parejas admisibles para las etiquetas dadas, exigiendo unidad para cada forma prima, y que la distribución uniforme en las parejas admisibles induce en cada forma una distribución uniforme en sus clases. Así se tratan los primos dos, tres y cinco sin hipótesis de independencia.

Para $m$ formas, $3\le m\le7$, sean $a$ el número de formas primas y $s=m-a$ el de lisas. A cada forma prima damos peso $\Lambda'(p)=1_{p\text{ primo}}\log p$, y a cada lisa el peso $S(x)=L1_{x\text{ liso}}/\kappa$. Para una pareja admisible fija de residuos multiplicamos por su indicador y por $30^2/(30/8)^a$, y luego promediamos sobre esas parejas. Para cada primo $7\le\ell\le w=L^{(2m+10)2^{m+1}}$ se multiplica además por
$$\left(1-\frac1\ell\right)^{a-1}
\frac{\ell-s}{\ell-a+1-s}
\prod_{f\text{ lisa}}
\left(1-\frac{a-1}{\ell-s}1_{\ell\mid f}\right). \tag{3}$$
El denominador es positivo pues $m\le7$. El producto de las constantes de (3) es acotado al ser $1+O(\ell^{-2})$ cada una. En el modelo en que las formas primas reciben peso $\ell/(\ell-1)$ sobre unidades y cero en cero, la media local es uno y los márgenes de primas y lisas son uniformes respectivamente en unidades y en todos los residuos. En efecto, fijada una forma prima en un valor no nulo, hay $a-1$ raíces prohibidas y $s$ raíces de lisos distintas. Cada raíz lisa recibe probabilidad $1/\ell$ y la masa restante se reparte por igual entre las $\ell-a+1-s$ posibilidades ordinarias. Por homotecia todas las formas se distribuyen uniformemente en sus valores no nulos. En particular se puede fijar una forma cualquiera en un valor admisible y retirar su peso individual, conservando media uno sobre la otra coordenada.

## 5. Realización simultánea y cierre

Aplicamos [transferencia](transferencia.md) §§1–6 con $J=6$, $M=30$, máximo de siete formas y $k=a$ en la notación de esa nota para el número de formas primas. Por §4 todos los divisores primos de determinantes y todos los primos estrictamente menores que el número de formas dividen $M$. Las dos coordenadas son formas del sistema, en particular $h$ figura entre las distancias. El peso local (3) es exactamente el de transferencia. El máximo orden de uniformidad requerido es seis, incluido en [lisosUk](lisosUk.md) §1. El modelo puede elegirse antes de las máscaras de grado, por lo que la estimación de la discrepancia absoluta se aplica sin pérdidas adaptativas.

En los registros de cadena, $0<h<p$ descarta $|h+jp|=p$ y, al ser $p$ primo impar, también descarta $2h$ divisible por $p$. Por ello las distancias son distintas dos a dos. En F, si $x=2v$ y $z=q$ son obligaciones de primos retirables, se tiene $q\ne v$ porque $2v+q$ es primo. El activo de F es mayor que todos los retirables. Así ninguna selección aleatoria se cuenta dos veces dentro de una arista. Los signos dan dos vértices distintos por obligación sin signo y se reparten por igual, incluso cuando hay más posiciones a un lado que al otro. Un primo retirado puede aparecer como activo y en obligaciones de otras aristas, en vértices separados.

Tras el factor $\kappa/K$, las capacidades de §3 y la uniformidad de residuos de §4 dan exactamente las tres cotas en §5 de transferencia. Para un liso, por signo y por residuo admisible la densidad es a lo sumo $\kappa/30$. Para un primo retirable, por signo y multiplicador, o como activo, es a lo sumo la probabilidad escalada de retiro, con reparto uniforme entre las ocho unidades. Para los primos libres se usa solo la capacidad del activo. Por tanto §6 de transferencia proporciona simultáneamente los retiros con sus masas escaladas salvo $o(1)$ y un emparejamiento de beneficio al menos
$$((\kappa/K)G-\eta-o(1))n/L,\qquad 0\le \eta<1/50000.$$
La pérdida $\eta$ procede del paso a rectángulos.

En unidades de $n/L$ hay $\kappa+o(1)$ obligaciones lisas por ambos lados juntos, por [parejas](parejas.md), y $(\kappa/K)(2a_*+4b_*)+o(1)$ de retiro. Cada arista libre consume un primo libre por dos obligaciones, ya descontado en el beneficio. Asignando un libre por obligación restante, el consumo total es a lo sumo
$$\frac\kappa K(K+2a_*+4b_*-G)+\eta+o(1)<1/2$$
con margen fijo. Hay suficientes por el teorema de los números primos. Las clases sobrantes pueden elegirse arbitrariamente. Esto prueba el resultado de §1.
