# Revisión independiente de la cota para el número de etiquetas de un torneo

28 de diciembre de 2026. Arbitraje matemático y computacional por un subagente de Codex ajeno a la autoría.

## Veredicto y alcance

**Acepto el teorema de [la nota corregida](../notes/tournament-gap.md) con las hipótesis indicadas.** Para un torneo con elecciones marginalmente uniformes en una lista de $N$ etiquetas, aunque haya repeticiones, se obtiene $r\le N-cN/\log N$ con $c>0$ absoluto y $N$ suficientemente grande. La objeción terminológica del §3 ha quedado resuelta. No quedan objeciones pendientes.

La [formulación formal del 810](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean) pide algún $\epsilon>0$ común a todos los órdenes suficientemente grandes. Exige cuatro colores distintos en todo ciclo de cuatro vértices distintos, también si tiene cuerdas. En la [reducción a orientaciones](../notes/orientations.md) se permiten pares sin arcos. Para $r\ge3$, (1) fuerza en cambio que todas las filas estén equilibradas, porque las medias de cualesquiera dos filas suman cero. Además, $N$ cuenta las posiciones de una lista equiprobable, incluso si hay columnas idénticas. La cota es compatible con $N=2r$. **El resultado deja abierto el 810.** No he comprobado prioridad bibliográfica ni formalizado la prueba en Lean.

Tomé como antecedentes los resultados identificados en los informes de [ciclos](cycles.md) y [listas](swap-lists.md). Cotejé los hashes y las hipótesis de las notas correspondientes. En particular, el argumento para las aristas paralelas se aplica tanto por encima como por debajo de $r=N$ cuando $r/N\to1$.

## Separación de los espacios singulares, §§2–4

**Promedios y umbrales.** En cada ronda una etiqueta puede ser elegida a lo sumo dos veces. El número de columnas reales de $W$ es $r$. Después del relleno, los cuadrados de los errores de los dos momentos de (3) suman
$$
 N(r/N-1)^2+(n-N)+(n-r)+\sum_{i\ne j}p_{ij}^2=o(n).
$$
Tomar diagonales en las bases de $V$ y $U$ y aplicar Cauchy–Schwarz da (4). Es crucial tomar el valor absoluto después de la esperanza. En $I_m\times I_m$ la suma de las diferencias de cuadrados se anula exactamente. Las dos sumas cruzadas de (5) difieren por tanto en $o(n)$ en media. Para $l>m$ fijo, la contribución con $j\in I_l\setminus I_m$ a la suma de $B_{ji}^2$ es a lo sumo $2|I_l\setminus I_m|$. Para $\sigma_j>l$ uso $\sigma_j B_{ji}=2J_{ij}-\sigma_i B_{ij}$. El límite superior normalizado de la suma de ambos sentidos está acotado por
$$
 4(\beta_l-\beta_m)+2(8+2m^2)/l^2.
$$
Primero se toma $l\to\infty$ y después $m\to\infty$. No se necesita una tasa de convergencia.

**Forma cuadrática.** En (6), sumar en los dos órdenes da el factor cuatro. Cada entrada de la diagonal promedia el producto de las dos entradas de la misma celda, con peso $1/N$. La expresión obtenida es a lo sumo $4mn/N$ para $m$ fijo. Si $X_m$ denota la suma cruzada de cuadrados de (5) antes de promediar, la esperanza de la suma de valores absolutos de los términos cruzados de (6) es a lo sumo $4\sqrt{n\mathbb E X_m}$. No aparece un factor $m$ en esta última cota.

Con $x=\sigma_i$, $y=\sigma_j$, $u=B_{ij}$ y $v=B_{ji}$, obtuve por expansión la identidad
$$
 2(1+x)(1+y)L_{ij}
 =(xu+yv)^2+(yu+xv)^2+xy(x+y)(u+v)^2 .
$$
Da (7) directamente, también en las direcciones nulas y cuando $x=y$. Para el borde de (8),
$$
 (y^2-x^2)(v^2-u^2)=(xu+yv)^2-(yu+xv)^2,\qquad
 2(g(m)-g(x))=(m-x)\left(1-\frac1{(1+m)(1+x)}\right).
$$
Con $x\le m<y$ se tiene $y^2-x^2\ge m(m-x)$. Por tanto la contribución de borde es al menos $-4J_{ij}^2/m$ por par, incluido $x=m$. Para pasar a ese borde, la suma interior de la corrección es dos veces la suma de las diferencias de cuadrados por filas con peso $g_i-g(m)$ sobre $I_m$. Al completar cada fila, (4) cuesta $o_m(n)$ y queda la suma exterior con peso de signo contrario.

En particular, para todo $m\ge k$ fijo,
$$
 \frac{2}{(1+k)^2}\mathbb E\sum_{i,j\in I_k}J_{ij}^2
 \le 4\sqrt{n\mathbb E X_m}+4n/m+o_m(n).
$$
Dividir por $n$ y tomar primero el límite superior en $n$, luego $m\to\infty$, prueba el paso requerido para cada $k$. Se conserva el factor con $k$ fijo.

**Observación resuelta.** La [versión inicial](versions/tournament-gap-input.md) llamaba a $J=U^\top D U$ matriz de signos. Sus entradas no tienen por qué pertenecer a $\{\pm1\}$. Verifiqué que el único cambio entre versiones sustituye «sign» por «symmetric». La matriz es simétrica, tiene norma de operador a lo sumo uno y norma de Frobenius al cuadrado $r$. Cada fila o columna borrada cuesta por tanto a lo sumo uno. Esto da $2|I_k|\le 2n-r+o_k(n)$ y, tras los límites, $h\ge1/2$.

**Elección diagonal y conmutadores.** Se puede mantener $m$ fijo hasta que las dos proporciones relativas a $m,m^2$ disten de sus límites menos de $1/m$ y la media de $X_m/n$ esté por debajo de su límite superior más $1/m$, para todos los términos posteriores. Aumentando los puntos de corte se obtiene la sucesión del §4. Las proyecciones sobre valores mayores que $m$ anulan las coordenadas añadidas, aun si las bases nulas mezclan coordenadas. En bases singulares el error de (9) tiene exactamente los dos bloques cruzados, con signos opuestos.

Multiplicar por $W^\top$ da un error cuadrático medio a lo sumo doble. Las entradas diagonales adicionales de $W^\top W P$ cuestan en esperanza como máximo $\|p\|_F\|P\|_F=o(n)$ en valor absoluto total, con $p_{ii}=0$. La uniformidad da la comparación de todas las parejas $P_{ii},Q_{yy}$ y las medias de las dos diagonales reales tienden a $h$. Por convexidad se deduce (10). Al comparar con la traspuesta se obtiene $\|[P,A_t]\|_F^2\le8\|W P-QW\|_F^2$. La identidad de $E_t$ y $\|A_t\|_{\rm op}\le1$ dan (11).

## Trazas y dimensiones, §5

En una componente de $v$ vértices las diferencias de aristas generan el hiperplano de suma cero. La intersección exige signos opuestos sobre cada arista y valor nulo en todo vértice sin pareja en alguna de las rondas. Su dimensión es cero en caminos y uno en ciclos, incluidas las aristas paralelas. La contribución de una arista $ij$ a $\operatorname{tr}(PE_t)$ es $(P_{ii}+P_{jj})/2-P_{ij}$, de modo que (10) y la cota de parejas justifican la sustitución por $h$ en el promedio total.

Para (12) contrasté la compacidad con un argumento por promedio. En una componente de tamaño a lo sumo $K$, las involuciones $I-2E_t,I-2E_s$ permutan sus vértices. Promediar la compresión de $P$ por conjugación bajo el grupo que generan da una matriz simétrica que conmuta con ambas proyecciones. La distancia de Frobenius a la compresión inicial está acotada por una constante de $K$ por la suma de las normas de los dos conmutadores comprimidos. Basta escribir las permutaciones como palabras de longitud a lo sumo $K!$ y sumar los errores. En cada espacio propio del promedio vale la fórmula de dimensiones de suma e intersección. El error total esperado de la sustitución es $o_K(n)$ por Cauchy–Schwarz y (11), ya que los cuadrados de las normas comprimidas suman como máximo los de las normas globales. En las componentes grandes, al comparar con la identidad local, $I-T$ y $C$ tienen rango a lo sumo uno cada uno. El defecto diagonal de $E_t+E_s$ cuesta a lo sumo uno por componente y los términos restantes cuestan la suma de $|P_{ij}|$ en las parejas con multiplicidad. Esto justifica el paso $K\to\infty$.

Para (13) se toman $\lceil v/L\rceil$ piezas en cada componente, con pérdida de dimensión $\lceil v/L\rceil-1\le v/L$. En $Z$ la matriz de diferencias de aristas tiene sumas absolutas máximas por fila y columna de dos y cuatro. La suma parcial por piezas tiene ambas cotas a lo sumo $L$. Como los vectores de $T_L$ suman cero en cada pieza, resulta (14).

Sea $d$ la dimensión retenida tras los dos recortes del §5. La compresión de $P$ es una contracción positiva. Las direcciones con valor propio menor que $\delta^2$ contribuyen como máximo $\delta^2 n$ a la traza y la intersección con el complemento de la franja intermedia pierde a lo sumo $|I_{m^2}\setminus I_m|$. Todo vector $u$ retenido satisface $\|Pu\|\ge\delta\|u\|$ y toda su parte en $P$ tiene valores singulares mayores que $m^2$. Así $H^\top$ es inyectiva allí. Para un vector unitario $v$ de su imagen,
$$
 \|(I-F)v\|\le 2\sqrt2 L/(m^2\delta),\qquad
 \|(I-Q)v\|\le 1/(m\delta).
$$
La primera desigualdad usa que la imagen se anula en las columnas añadidas. Sea $\eta$ la suma de ambas cotas. Se tiene $\|FQv\|\ge1-\eta$ por la desigualdad triangular, sin suponer que $F,Q$ conmuten. Para $\eta<1$, sumar sobre una base ortonormal de la imagen da
$$
 \operatorname{tr}(PT)\le r/L+\delta^2n+|I_{m^2}\setminus I_m|+
 \frac{\operatorname{tr}(FQ)}{(1-\eta)^2}.
$$
El control de (10) vale uniformemente para todos los subconjuntos de columnas, por lo que permite elegir $F$ con las propias rondas. Se toma primero $n\to\infty$ a $L,\delta$ fijos, y luego $\delta\to0$, $L\to\infty$. Al combinar (12) y (13) aparece en (15) el término adicional $-2h(N-r)=o(n)$, válido a ambos lados de $N=r$.

## Excepciones, cuerdas y cobro, §§6–8

**Eliminación.** Las hipótesis de los §§1–3 de [la nota de ciclos](../notes/tournament-cycles.md) se conservan. Se toman dos rondas independientes con la misma ley. Cada extremo de una cuerda marca una arista del ciclo y la columna correspondiente cambia de signo justamente en sus dos apariciones. Los pares de apariciones adyacentes de la misma cuerda, los cruces con extremos contiguos y los ciclos dobles ya se controlaron en aquella nota. Para (16), $P$ está fijada antes de muestrear. Hay a lo sumo $r/\epsilon^2$ entradas reales grandes en total y el coste esperado de las coincidencias de etiqueta es a lo sumo $r/(N\epsilon^2)$.

Fijada una marca $y$, todo cruce con $z$ obliga al desacuerdo en $z$ entre los dos representantes del $y$, pues un camino entre ellos atraviesa una sola aparición de $z$. Cualquier desacuerdo en las columnas comunes requiere un cambio en el ciclo. De aquí los $KN^2$ triángulos por signo en un grafo de $3N$ vértices. El lema de eliminación de triángulos da una cubierta de tamaño a lo sumo $\gamma_K(N)N^2$ con $\gamma_K(N)\to0$ uniformemente, incluso si se escoge después del muestreo.

Escoger un testigo $z$ por pareja adversa a partir de las dos rondas basta. Fijada la ronda izquierda y $z$, hay a lo sumo $A=2\epsilon^{-2}$ vértices donde la derecha debe escoger $z$. Fijada la derecha y $z$, hay a lo sumo $A$ vértices donde la izquierda debe escoger $y$. En ambos sentidos el segundo momento de la multiplicidad está acotado por $A+A^2$ por independencia de las muestras del lado opuesto. Los enlaces tienen multiplicidad a lo sumo uno. Por Cauchy–Schwarz, por signo, la esperanza de triángulos seleccionados es a lo sumo
$$
 N^2\sqrt{\gamma_K(N)(1+2A+2A^2)}.
$$
Dividir por $N^2$ y sumar sobre $y$ da $o_{K,\epsilon}(n)$ ciclos excepcionales en esperanza. Para distancia dos se usa $\|p^2\|_F\le\|p\|_{\rm op}\|p\|_F$ y $\|p\|_{\rm op}\le1$ por simetría y las sumas por filas. Para distancia uno basta la cota de parejas. Las condiciones restantes de diagonal y conmutadores se siguen de (10) y (11) a $\epsilon$ fijo.

**Cuatro huecos.** Si $f=2$, en cada arco abierto de cada cuerda se puede pasar a una cuerda mínima del lado considerado. Las dos posiciones vecinas interiores son distintas, de paridades opuestas y no pueden emparejarse dentro por minimalidad ni fuera por el cruce adyacente. Por tanto cada arco inicial contiene exactamente dos huecos, uno de cada tipo. Se deduce que las cuerdas unen rachas opuestas. El orden de parejas en rachas opuestas debe ser inverso, porque una inversión de esa regla en dos posiciones consecutivas daría un cruce adyacente.

Con longitudes $a,b,a,b$, $a\ge1$, las distancias desde la primera racha a la tercera son $2a+b+1-2i$, $0\le i<a$. Así $b$ es par. Para $b=0$ aparecen todas las distancias impares requeridas. Para $b>0$, también $a$ es par. Todo par entre las dos primeras rachas cruza y sus distancias cubren $2,\ldots,k-2$. El valor $k-1$ se obtiene en la primera familia con $i=a/2$. Sin cuerdas, $k=2$ y las distancias uno y dos bastan.

Como contraste adicional, los diagramas admisibles con $f=2$ en posiciones numeradas son exactamente $k$ si $k$ es impar y $k^2/4$ si es par. Se fija un hueco inicial de $2k$ maneras y se cuentan los pares $a+b=k-2$ de longitudes no negativas. Si hay una longitud cero la otra es libre. Si ambas son positivas han de ser pares. Para $k$ impar hay dos pares y para $k$ par hay $k/2$, incluido $(0,0)$ para $k=2$. La inversión de orden en las rachas opuestas da en cada caso un único diagrama válido. Hay que dividir por cuatro por la elección del hueco inicial.

**Transporte y traza.** El producto de los dos emparejamientos conserva la suma de dos vértices de paridad opuesta y recorre todas las posiciones de su vértice par. Toda suma impar admite un par contiguo. Para dos vértices de igual paridad el producto conserva la diferencia y una sola involución cambia la paridad de ambos sin alterarla. Los errores acumulados son $O_K(\epsilon)$ por conjugación. Para una distancia impar $d$ entre las aristas suministradas por el argumento anterior, (16) cubre los desplazamientos pares $d-1,d+1$. Con la distancia dos y la simetría esto agota los desplazamientos pares no nulos. Resulta $hI+O_K(\epsilon)$ entrada a entrada. La evaluación en el vector alternante unitario amplifica el error a lo sumo por $K$.

La contribución por marca cobrada es a lo sumo $h/2+O_K(\epsilon)$ si $f=2$ y $1/3$ si $f\ge3$. Las marcas de $t$ son distintas incluso entre componentes. Tras tomar $n\to\infty$, luego $\epsilon\to0$ y después $K\to\infty$, el coeficiente $\max(h/2,1/3)$ queda por debajo de $h$ en al menos $1/6$. Con $b_y=\Pr(y\in B_t)$ la uniformidad da $\Pr(y\in R_t)=b_y+r/N-1$. El error al sustituir la cuenta media de $R_t\cap B_s$ por la de $B_t\cap B_s$ es a lo sumo $|r-N|$. Por (15) se tiene $\sum_y b_y^2=o(n)$, y por Cauchy–Schwarz $\sum_y b_y=o(n)$ y $\mathbb E q_t=o(n)$. El argumento es válido para cualquier subsucesión inicial con límite de la proporción media de repeticiones.

**Condicionamiento.** Si $\Pr(q_t>0)$ quedara separada de cero, en una subsucesión la esperanza condicional sería $o(n)$. La ley de etiquetas tiene soporte finito y daría una ronda del soporte con $0<q_t=o(n)$, excluida por el §5 de la nota de ciclos para $r/N\to1$. Por tanto se puede condicionar en la inyectividad con probabilidad al menos $1/2$ para órdenes grandes. Se tiene entonces $r\le N$. Añadir $N-r$ filas de signos arbitrarios que nunca se usan da biyecciones parciales sobre dos lados de tamaño $N$. Cada incidencia tiene probabilidad a lo sumo $2/N$ y los signos opuestos satisfacen la prohibición en ambos órdenes. En el [teorema 2 de listas](../notes/swap-lists.md), $C=2$, $a=1-r/N$, $b=r/N^2$ por las diagonales y $0<d=a+b\le1/2$ eventualmente. Dos aplicaciones de su estimación dan primero $d\gg1/\log^2 N$, luego $d\gg1/\log N$, que se mantiene al restar $b\le1/N$. Si el teorema fallara se podrían elegir órdenes crecientes con $r>N-N/(j\log N)$ para $j\to\infty$. La [cota espectral previa](../notes/tournament-spectrum.md) fuerza $r/N\to1$ y la contradicción es uniforme.

## Reproducción

Con Python 3.12.14 y NumPy 2.3.5 para el [programa original](../experiments/tournament_gap.py), ambas comparaciones dieron coincidencia byte a byte desde la raíz del proyecto. El [control independiente](gap-check.py) sólo usa la biblioteca estándar y el [testigo de seis vértices](../outputs/tournament6.json).

~~~sh
set -euo pipefail
python3 -B experiments/tournament_gap.py | cmp - outputs/tournament-gap.txt
python3 -B review/gap-check.py | cmp - outputs/gap-review.txt
~~~

El original usa la semilla 810128043 para las formas racionales. Las últimas 192 comprobaciones de rondas y umbrales son numéricas con error absoluto inferior a $10^{-8}$. La [salida independiente](../outputs/gap-review.txt) recoge controles enteros.

* Las cuatro identidades polinómicas que justifican (7) y el borde de (8), tras quitar denominadores, tienen grado a lo sumo dos en cada variable. La evaluación en tres puntos distintos por variable determina cada polinomio.
* Por promedio de grupo verifiqué entrada a entrada que la media de los conjugados de $2v(E_t+E_s-T-C)$ es cero en caminos de 1 a 36 vértices y en ciclos pares de 2 a 36. Para $f=2$ conté por subconjuntos los diagramas sin extremos de igual marca contiguos. Otra recursión descarta cada cruce adyacente al introducirlo. Hasta longitud 24, todos los supervivientes tienen las distancias requeridas y cada órbita de pares ordenados distintos contiene una entrada controlada. En longitud 24 sobreviven 36 de 2 731 968 564 candidatos.
* En las restricciones del testigo a 3, 4, 5 y 6 filas y sus versiones con dos copias de cada etiqueta, la copia se desplaza según la paridad de la fila y un bit común uniforme. Así pueden coexistir etiquetas distintas de columnas idénticas. Calculé los proyectores de $H H^\top$ y $H^\top H$ por interpolación sobre $0,N,2N$, multiplicados por $2N^2$, y verifiqué sus productos. Si $M_{ab},J^2_{ab}$ son los cuadrados de las normas de Frobenius de los bloques de $B,J$ entre las direcciones de valores singulares al cuadrado $aN,bN$, el coeficiente de $f(\sqrt{aN})$ en (6) es $\sum_b[N(aM_{ab}-bM_{ba})+4J^2_{ab}]$. Se comprobó cada coeficiente sin aproximar radicales, la desigualdad de borde, (9) como igualdad de errores en las dos bases y la cota del conmutador. Hubo 144 pruebas de corte de las cuales 38 tuvieron conmutador no nulo.

Estos ensayos finitos complementan la demostración de los límites.

## Huellas SHA-256

~~~text
0879e755c946048f720adf757cc8114a7d129e198528afb39d06f1c6fc1d5c61  notes/tournament-gap.md
28b553cb35e5643379aebfed72ea08eebcf3ea343b4dfc2c6d8213a0ef2f329e  review/versions/tournament-gap-input.md
262660467a84adeaa7c91736fc66f1d8393419766392814a5774052927e0593f  notes/tournament-cycles.md
02fe86ca7285e0dd61795b798473a1ebd156ec362537bd5c15e134e1a56467c4  notes/tournament-spectrum.md
a8ef531e21e3b6ab88a6243ffbd4d742f8a3d3223fbe5e12955c4456e4bd95df  notes/swap-lists.md
8e70f5d0f69d98a6a5ab6c220279a19ba18d25b28bc124129bb1207f142ba9e0  notes/orientations.md
8fae76ff21a29959d1fff63b71030a00cef9f95bbab629ac17ac1488d094fa17  review/cycles.md
5e15ae59b8063b6f4c340c2f56c41b30ada722056bee180b2fcdd91f3a19cbd7  review/swap-lists.md
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
f04c72ea5bec6e019739cf51161e77046e81455bce6d23617c7f4337c4934c9b  experiments/tournament_gap.py
24da9790e0329c4a8007b1653f5990e847235568a3b39f1602bc778a1fb3f32e  experiments/tournament_cycles.py
b12299c6292f407300836c99a12a3337b1f715c8d3eeac1e48e9bbfc46988ac7  experiments/tournament_spectrum.py
d113e1fd71e0bc732658484d1a56eed8fe62c6df902e433488164ece299f90c3  outputs/tournament6.json
10484f705f54acb2f34a700fe54dd1642124f229ea611dd01c07227ee23b146e  outputs/tournament-gap.txt
76b14037b198a08aee77343d6e6f86c9f30260c61c55a36d14d4c29db8b35a98  review/gap-check.py
3610a83a5bd4c49f252bb5f1ce542a147a14dde79ede476d341dfba0d5e75a2f  outputs/gap-review.txt
~~~
