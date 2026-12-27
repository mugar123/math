# B-197 · Recuperación con factor 39/25

Orquestador, 26 de diciembre de 2026. Argumento de autor para lectura independiente. Base `5038303f65a7d445e29c384f574146bc929dfa55`, copia `2fee7434596d9a5982d1d405c8887d92611ab332`, versiones 37/6/62. El punto de partida es el [muestreo de B-190](../recuperacion/informe.md), su [revisión](../../reviews/puntuacion/informe.md) y el [análisis finito en Lean de B-194](../recupera_lean/informe.md). Cambian tanto el potencial como la regla que produce la salida.

## 1. Resultado

Sea $P$ un conjunto no vacío de primos con $n^{1/3}<\min P\le Q=\max P\le\sqrt n$ y $s=\sum_{p\in P}1/p\le1$. Una elección asigna un residuo por primo. Su grado es la suma de las indicadoras correspondientes en $I=\{1,\ldots,n\}$. Uso $E$ para la media sobre $I$, $g(d)=(d-1)_+$, $w_D=E g(D)$, $w_*=\min_D w_D$. Sea $\delta\in(0,1]$ racional. Con las palabras de B-190 §3 en $A=P$, hay un algoritmo determinista, polinómico en $n,1/\delta$ y la longitud binaria de $\delta$ **por palabra**, con la siguiente garantía. Para cada perfil $D$ alguna palabra extraída de $D$ produce un perfil $B$ con
$$
 \boxed{\qquad w_B\ \le\ \frac{39}{25}w_D+4\delta+\frac{|P|(|P|-1)}n .\qquad}      \tag{1}
$$
La salida solo usa la palabra y los parámetros públicos. La potencia en el logaritmo del número de palabras se conserva. El factor $39/25=1{,}56$ permite plantear un criterio cuantitativo para el corte $0{,}36$ que no contradice la cota trivial de todos los perfiles. Se mantiene abierta la demostración del criterio.

**Primer ensayo.** En (8) de B-190 se puede pasar de cinco a tres sin modificar la parada. Para los excesos enteros de un vértice $B$ y de $D$ se tiene $(g_B-g_D)^2\ge g_B-g_D$. La media del lado izquierdo se suma con $w_B$ en (8) antes de promediar en los vértices. Queda $2E_B w_B\le6w_D+2R+12\delta$. Pero tres todavía exigiría para $0{,}36$ más que el máximo posible. Para seguir se modifica el estado de parada. Se emplea una ley producto sobre perfiles en lugar de la mezcla de los vértices recorridos. La concavidad global ya no hace falta.

## 2. La desigualdad de tres enteros

Sean $d,b$ los grados de dos perfiles en un punto y sea $c$ el número de etiquetas que aciertan en ambos, $0\le c\le\min(d,b)$. Defino
$$
 h_0=h_1=0,\qquad h_3=67/100,\qquad h_j=1-1/j\quad(j=2\ \text{o}\ j\ge4).
$$
Para $d\ge2$ defino las pendientes
$$
 k_d=\begin{cases}
  1/(2d),&d=2,3,\\
  1/(2(d-1))-1/(d-1)^3,&d\ge4.
 \end{cases}
$$
Pongo $k_0=k_1=0$. En $d\ge2$ la sucesión es positiva decreciente. Desde $d=4$ esto se ve derivando en $d-1\ge3$, y $k_4=7/54<1/6$. También $1/2\le d k_d\le1$ para $d\ge2$, pues para $j=d-1\ge3$ se tiene $j^2-2j-2\ge0$.

**Lema.** Con el convenio de omitir el primer término si $d<2$ se tiene
$$
 \begin{split}
 &d(d-1)k_d\left(d-2-b+\frac{2c}d\right)
 +(b-c)h_b-(d-c)h_{b+1}+\frac{db-c-d(d-1)}2 \\
 &\hspace{35mm}\ge g(b)-\frac{39}{25}g(d).
 \end{split}                                                                \tag{2}
$$

**Demostración.** Denoto por $S$ el lado izquierdo menos el derecho y escribo $u_b=bh_b-g(b)$, que vale $1/100$ si $b=3$ y cero en los demás casos.

* En $d=0$ queda $S=u_b$. Si $d=1$ y $c=0$ queda $b/2+u_b-h_{b+1}\ge0$, mirando aparte $b=0,1$. Para $d=c=1$ queda $(b-1)(h_b-1/2)\ge0$.
* Para $d\ge2$ el coeficiente $2(d-1)k_d-1/2+h_{b+1}-h_b$ de $c$ es no negativo. Basta $c=0$. Sea $a_d=d/2-d(d-1)k_d$. Abriendo las cuentas queda
$$
 S=a_d(b+1-(d-1))+\frac d{b+1}+\frac{3d}{50}-\frac{39}{25}
   +u_b-\frac d{300}1_{b=2}.
                                                                      \tag{3}
$$
Para $d=2,3$ se tiene $a_d=1/2$. La parte variable sin las dos correcciones es $(b+1)/2+d/(b+1)$. En $d=2$ vale al menos $2$ por media aritmética y geométrica, y $2-1/2+6/50-39/25-2/300>0$. En $d=3$ vale al menos $\sqrt6>12/5$, y $12/5-1+9/50-39/25-3/300>0$.
* Para $d\ge4$ se tiene $a_d=d/(d-1)^2$. Con $j=d-1$ y $z=b+1$, (3) pasa a ser
$$
 S=\frac{d(z-j)^2}{j^2 z}+
   \left(\frac1j+\frac{3j}{50}-\frac12\right)
    +\frac1{100}1_{b=3}-\frac d{300}1_{b=2}.                              \tag{4}
$$
El paréntesis vale $1/75,-1/100,0$ para $j=3,4,5$ y es positivo creciente después. Si $b=2$ y $j=3$ se anula la suma. Si $b=2$ y $j\ge4$ el primer término vale al menos $d/48$, que cubre $d/300+1/100$. En el único caso de paréntesis negativo restante, $j=4$, para $b=3$ la corrección lo cancela, y para $z\ne4$ el primer término es al menos $1/16$, pues $(z-4)^2/z\ge1/5$ en enteros $z\ne4$. Esto prueba (2).

## 3. Qué pide la muestra

Se fijan dos listas de $m$ etiquetas con sus residuos, permitiendo repeticiones coherentes. Pongo
$$
 L=\lceil 10\log_2(2n)\rceil,\quad R_0=Q^3/n>1,\quad
 m=\lceil 256\sqrt{R_0}\,L/\delta^2\rceil .
$$
Por cada pareja $\iota$ de índices, uno por lista, con primos $p\ne r$, pongo $F_\iota=s^2pr X_p X_r/m^2$ y $P_\iota=P\setminus\{p,r\}$. Se omiten las parejas de primos iguales. Los $X_p$ son los indicadores de las clases registradas. Para cualquier palabra se tiene $E\sum_\iota F_\iota\le2$, por el resto chino y $Q^2\le n$.

Para un perfil verdadero $D$ fijo extraigo cada entrada independientemente con ley $1/(sp)$ y con la clase de $D$. En particular $D\ge2$ donde hay peso positivo. Con probabilidad positiva se cumplen simultáneamente
$$
 E\sum_\iota F_\iota k_D(D-2)
 \ \ge\ E[D(D-1)k_D(D-2)]-\delta,                                          \tag{5}
$$
y para cada $q$ y cada clase $z$ con indicador $X_{q,z}$,
$$
 q E X_{q,z}\sum_{\iota:q\in P_\iota} F_\iota k_D
 \ \le\ q E X_{q,z}(D-X_q)(D-X_q-1)k_D+2\delta.                             \tag{6}
$$
En (6) $X_q$ es siempre la clase de $D$, incluso si $q$ no se anotó. Es importante conservar las dos exclusiones del lado derecho, pues dan el $2c/d$ de (2).

**Prueba del muestreo.** Al promediar en la palabra, $E_{\rm listas}\sum_\iota F_\iota=D(D-1)$ punto a punto, y cuando se prohíbe $q$ se obtiene $(D-X_q)(D-X_q-1)$. Para (5) los $m^2$ términos antes del promedio están en $[0,2]$, usando $0\le(d-2)k_d\le1$ en el soporte. Solo las parejas de términos que comparten un índice pueden tener covarianza no nula. Hay a lo sumo $2m^3$ de ellas, luego la varianza es $\le8/m$ y la probabilidad de fallo $\le8/(m\delta^2)$.

Para (6) uso la concentración de B-190 §3 y detallo el cambio de pesos. Con $q,z$ fijos la matriz
$$
 M(p,r)=s^2prq E(X_pX_rX_{q,z}k_D)
$$
se toma cero si algún primo se repite. Está en $[0,R_0]$ porque la terna tiene producto mayor que $n$. Sus medias por fila y columna tienen tope dos con la ley declarada. Por ejemplo, al promediar en $r$ queda como máximo $spq E(X_pX_{q,z})\le2$ para $p\ne q$, ya que $D k_D\le1$. Para variables independientes de la misma ley en $[0,U]$ y media $a$, la probabilidad de que el promedio supere $a+y$ es a lo sumo $\exp(-my^2/(4U(a+y)))$ para $y>0$. Se deduce de Markov exponencial con parámetro $y/(2U(a+y))$, segundo momento $\le Ua$ y $e^x\le1+x+x^2$ en $[0,1]$.

Al revelar la primera lista, la media de las medias de fila sube a lo sumo $\delta$ salvo probabilidad $e^{-L}$. Para cada columna, la media sobre esa lista queda por debajo de $M'=4+8R_0L/m$ salvo la misma probabilidad, tomando $y=2+8R_0 L/m\ge a$. Condicionalmente a esos éxitos, la lista restante aumenta la media total a lo sumo $\delta$ salvo probabilidad $e^{-L}$. Basta $m\delta^2\ge16LM'$, cierto por la elección de $m$. Hay a lo sumo $n^2(n+2)$ eventos a sumar. Con el fallo de (5) la suma sigue siendo menor que uno. Las condiciones (5)–(6) solo se usan para la garantía. El algoritmo no las verifica.

## 4. Potencial y parada calculables

El estado $z$ consta de probabilidades $z_{p,a}$ sobre los residuos de cada primo. Escribo $f_p(x)=z_{p,x\bmod p}$ y $f^\iota=\sum_{p\in P_\iota} f_p$. Dado el estado, elijo un perfil aleatorio $B$ con estas leyes **independientes entre primos**. Denoto la esperanza en esas elecciones por $\mathbb E_z$. Pongo $H(b)=\sum_{j=1}^b h_j$. Sea $\phi(0)=0$ y defino $\phi'$ por interpolación lineal de
$$
 \phi'(j)=k_{j+2}\quad(j=0,1,\ldots).
$$
La derivada es positiva, decreciente y de constante de Lipschitz a lo sumo uno. El potencial a aumentar es
$$
 \mathcal L(z)=E\sum_\iota F_\iota\,\phi(f^\iota)
              - E\mathbb E_z H(B).                                         \tag{7}
$$
No se usa que sea cóncavo. En un punto $x$, el segundo término antes del signo es la esperanza para la suma de Bernoulli de parámetros $f_p(x)$. Al diferenciar con respecto a uno de ellos sale la media de $h_{1+B_{-p}}$, donde se omite la etiqueta $p$. Se calcula con los coeficientes del polinomio $\prod_{q\ne p}(1-f_q+f_q Z)$. Vale también para parámetros cero o uno.

**Algoritmo.** Se empieza con todos los residuos cero. En cada paso se elige un vértice $y$ maximizante de $\nabla\mathcal L(z)\cdot(y-z)$, por separado en cada primo, desempatando con el menor residuo. Se para si ese máximo es $\le\delta$. Si excede $\delta$, se avanza a $z+\lambda(y-z)$ con $\lambda=\delta/(3|P|^2)$.

En ese segmento la derivada de la primera parte tiene constante de Lipschitz $\le2|P|^2$, por la masa total de los $F_\iota$ y la cota $|P|$ para la pendiente de $f^\iota$. La parte producto es multiafín en los parámetros. Cada segunda derivada mixta es una esperanza de $h_{2+j}-h_{1+j}$ en $[0,1]$, y las puras se anulan. Resulta una constante total $\le3|P|^2$ para la derivada direccional. Integrando, cada paso mejora el potencial al menos en $\lambda\delta/2$. Como $0\le H(b)\le b$ y $0\le\phi(t)\le t$, el recorrido es $\le3|P|$, de modo que se hacen a lo sumo $18 |P|^3/\delta^2$ actualizaciones.

También se puede probar por orden decreciente los pasos $1,1/2,1/4,\ldots$ mayores que $\lambda$ y usar el primero en el que el incremento de (7) sea al menos la mitad del paso por la derivada inicial, con el paso fijo de respaldo. Se evalúa la mejora **en el potencial**, pues el signo de la derivada en el extremo no controla por sí solo el segmento. Se mantiene la cota de duración. En lo sucesivo fijamos esta versión acelerada. La garantía vale igualmente para la versión fija.

Todos los cálculos son racionales. Las integrales de la interpolación se calculan por trapecios. En $j$ pasos un denominador común para las coordenadas divide la potencia $j$ del producto del denominador de $\lambda$ por $2^{\lceil\log_2(1/\lambda)\rceil}$. Los coeficientes de cada polinomio de probabilidades se calculan por multiplicación sucesiva, y sus denominadores dividen el producto de los de los parámetros. Usar sumas y productos de un número polinómico de estas cantidades en la evaluación de cada paso conserva longitud polinómica. Los denominadores de las evaluaciones no se arrastran al estado siguiente. La enumeración de primos de una banda con exponentes racionales fijos y las comparaciones de techos se hacen por enteros en tiempo polinómico en $n$.

## 5. Comparación de la derivada

Tómese la palabra de (5)–(6). En el estado de parada se puede comparar la derivada de (7) con el vértice del perfil verdadero $D$. En el soporte de $F_\iota$ ambas anclas aciertan, así que la derivada de $f^\iota$ hacia ese vértice es $D-2-f^\iota$. Para todo $d\ge2$ y $y\ge0$, la monotonía de $\phi'$ da
$$
 (d-2-y)\phi'(y)\ge(d-2-y)k_d .
$$
Por (5) y (6), sumando la última con pesos $z_{q,a}/q$, la derivada de la primera parte es al menos
$$
 E\left[D(D-1)k_D(D-2)
   -k_D\sum_q f_q(D-X_q)(D-X_q-1)\right] - (1+2s)\delta.
$$
Para $D\le1$ la expresión en el corchete es nula. Para $D=d\ge2$ se tiene $(d-X_q)(d-X_q-1)=d(d-1)-2(d-1)X_q$. En la ley producto, para cada $x$ escribo $b=B(x)$ y $c=\sum_q X_q^D(x)X_q^B(x)$. Entonces $\mathbb E_z b=\sum_q f_q$ y $\mathbb E_z c=\sum_q X_q f_q$. El corchete es la esperanza del primer término de (2).

La derivada de la parte de penalización **con su signo** es exactamente
$$
 E\mathbb E_z \left[(b-c)h_b-(d-c)h_{b+1}\right].
$$
En efecto, en la sustitución de una etiqueta del perfil $B$ por la de $D$, se pierde un acierto en $b-c$ casos y se gana uno en $d-c$. Los demás no alteran el grado. Por multiafinidad el promedio de la suma de esas diferencias es la derivada, sin hacer la sustitución de varias etiquetas a la vez. Este razonamiento es el que necesita la ley producto.

Para cada perfil $B$, al contar los pares de primos distintos de $D$ y $B$ por el resto chino, se obtiene
$$
 |E(db-c)-E[d(d-1)]|\le2|P|(|P|-1)/n.
$$
En ambas expresiones se han quitado todas las parejas de una misma etiqueta, incluso cuando coinciden las clases. El centro teórico para cada par distinto es $1/(pq)$ en ambos recuentos. Promediando (2), la cota superior $\delta$ de la derivada al parar da
$$
 \mathbb E_z w_B-\frac{39}{25}w_D
 \le (2+2s)\delta+|P|(|P|-1)/n.
$$

**Salida determinista.** Se condiciona una etiqueta cada vez, por orden creciente de los primos. Entre las clases con peso positivo se elige la que minimiza la esperanza restante de la pérdida y, en caso de empate, la menor. El suplemento por incluir la clase $a$ del primo $p$ es
$$
 \frac1n\sum_{x\in I,\ x\equiv a\bmod p}\left[1-\prod_{q\ne p}(1-f_q(x))\right],
$$
usando las coordenadas deterministas para las clases ya fijadas. Es la probabilidad de que el nuevo acierto se sume a uno previo. El mínimo no aumenta la esperanza y al terminar se tiene (1). La salida no consulta $D$.

## 6. Consecuencia y alcance numérico para el 688

Fijemos $1/3<u<v\le1/2$, $P=(n^u,n^v]\cap\mathbb P$, $\delta=L^{-4}$ y sea $R_n$ la menor pérdida normalizada entre los perfiles devueltos al recorrer todas las palabras. Mertens da $s\to\log(v/u)<1$ y la cota elemental $\pi(\sqrt n)\ll\sqrt n/\log n$ hace despreciable el error de redondeo incluso en el extremo. Así,
$$
 w_*\le R_n\le \frac{39}{25}w_*+o(1),\qquad
 \log\#\{\text{palabras}\}=O(n^{(3v-1)/2}\log^{10} n).
$$
No se afirma tiempo polinómico conjunto. La enumeración de todas las clases libres tendría logaritmo de orden $n^v$ por el teorema de los números primos. Para la reducción del umbral, si $R_n$ tiene límite inferior al menos $\rho$ y $e^{-1-25\rho/39}<u$, la [cota de capacidad](../recuperacion/alcance.md) da
$$
 \limsup_n\varepsilon_n\le e^{-1-25\rho/39}.
$$
En efecto, en una cobertura con corte fijo $c<u$ se tendría $1+w_*\le\log(1/c)+o(1)$ por el número total de incidencias y la monotonía de la pérdida. Por tanto se excluyen todos los cortes fijos estrictamente entre ese exponencial y $u$. La monotonía de la cobertura da el resultado, incluso para un supremo no alcanzado.

En $(0{,}36,0{,}48]$ la potencia en el logaritmo es $0{,}22$. Bastaría $\liminf R_n\ge0{,}033776$ para bajar estrictamente de $0{,}36$, pues
$$
 (39/25)\big(\log(25/9)-1\big)=0{,}03377594614\ldots .
$$
En esa banda la cota trivial de pérdida es $\log^2(4/3)/2+o(1)=0{,}04138048\ldots+o(1)$. La media con clases independientes uniformes tiende a $\log(4/3)-1+3/4=0{,}03768207\ldots$ por el producto de las probabilidades de no acierto. Ambas cifras superan el umbral. Esta comparación verifica que esas dos referencias numéricas no descartan la estrategia. No demuestra una cota inferior sobre las salidas. En la banda completa hasta la raíz, el factor cinco tropezaba ya con el máximo trivial de la [comparación anterior](../recuperacion/informe.md).

## 7. Ensayo de refutación y límite del argumento puntual

Esta tabla usa pesos enteros auxiliares sobre triples $(d,b,c)$. No representa una familia de progresiones.

| $d$ | $b$ | $c$ | Peso |
|---:|---:|---:|---:|
| 0 | 5 | 0 | 6 |
| 1 | 1 | 0 | 34 |
| 1 | 2 | 1 | 28 |
| 4 | 2 | 0 | 3 |
| 5 | 3 | 0 | 4 |
| 6 | 4 | 0 | 5 |
| 1 | 0 | 0 | 34 |

En estas masas las sumas de $d,b$ coinciden. Las de $d(d-1),b(b-1),db-c$ son todas 266. El primer término de (2) se anula en cada fila para cualquier $k_d$. Las sumas de los coeficientes de cada $h_j$ también se anulan. Pero los excesos son 50 y 78. Por tanto, en una desigualdad puntual que use esos términos y combinaciones lineales de las tres diferencias de momentos mencionadas, la constante no puede bajar de $78/50$.

La tabla no respeta todas las restricciones de la aritmética. Por ejemplo, la suma ponderada de $c(b-d)$ es 28. En perfiles verdaderos $c$ cuenta las coincidencias en las etiquetas comunes a ambos perfiles, por lo que $|E c(b-d)|\le2|P|(|P|-1)/n$ por el recuento de parejas. Investigar un refinamiento que utilice las etiquetas comunes exige controlar también lo que sucede si grados grandes concentran el momento omitido. No se afirma optimalidad del algoritmo.

## 8. Procedencia y controles

Se han usado el [potencial anterior](../global/logaritmica.md), [B-190 §§2–4 y 7](../recuperacion/informe.md), la [precisión de su revisor sobre las anclas](../../reviews/puntuacion/informe.md), y la perspectiva de la derivada en [RecoverStop](../../../RecoverStop.lean). La forma de (2) se buscó mediante programación lineal auxiliar sobre grados acotados. La demostración escrita para todo grado es independiente de los cálculos de optimización. Para esta comparación las palabras se extraen de $D$, de manera que en cada posición de peso positivo aciertan **ambas** anclas. No se sustituye esta propiedad por una desigualdad de cocientes.

El [control](verificar.py) usa aritmética racional sobre 10.951 configuraciones extremas y reconstruye la tabla. Para $n=512$, $P=\{11,13,17,19\}$ y $\delta=1/1000$, da dos ejecuciones con las longitudes literales, guardando cada lista por multiplicidades enteras. Calcula la derivada con el producto de polinomios y, por otra vía, enumera los vértices del soporte final para contrastar la derivada y el redondeo. La salida ordinaria es 0 en los modos normal y optimizado. Con `--self-test` se resta $10^{-5}$ a la constante y la tabla produce la violación esperada con código 10. Los ejemplos no estiman ningún mínimo asintótico. Esta presentación requiere aún revisión independiente. El factor nuevo no se deduce de los doce módulos de B-194.
