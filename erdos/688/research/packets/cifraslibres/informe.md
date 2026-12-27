# B-149 · Los cruces no caben en una hipersuperficie de cifras

Orquestador de Codex, 26 de diciembre de 2026. Argumento escrito para revisión independiente. El único insumo de distribución es [B-146, (3)](../medidafilas/informe.md) para dimensión y grado fijos. Uso también su lema escalar elemental. Se señala por separado lo que no se obtiene sobre las coberturas.

## 1. Objetivo y conclusión

Sea $H$ grande. En $I=[1,H]\cap\mathbb Z$ tomemos módulos distintos
$$
 2\le d\le H^{1-\delta},\qquad \min_{p\mid d,\ p\text{ primo}}p>H^\delta
$$
con $0<\delta<1/2$ fijo. Para una función compleja $f$ pongamos
$$
 \mathcal E_H(f)=\sum_d\max_{a\bmod d}\left|
 \sum_{\substack{t\in I\\ t\equiv a\bmod d}} f(t)-
 \frac1d\sum_{t\in I}f(t)\right|.
$$

**Lema de cifras.** Fijemos $m,k,r\ge1$. Sean $P_1,\ldots,P_m$ polinomios reales de grado a lo sumo $k$ en una variable, y $Q$ un polinomio real de grado a lo sumo $r$ en $m$ variables. No se restringen los coeficientes. Bajo el insumo indicado existe $\eta=\eta(m,k,r,\delta)>0$ tal que, con $e(x)=\exp(2\pi i x)$,
$$
 \mathcal E_H\left(e\left(Q(\lfloor P_1\rfloor,\ldots,\lfloor P_m\rfloor)\right)\right)
 \ll H^{1-\eta}. \tag{1}
$$
La estimación es uniforme aunque las funciones se elijan después de ver las clases. En cada expresión dentro de $\mathcal E_H$ se emplea la **misma** prueba para todos los módulos.

**En particular**, se permite el indicador de una o varias congruencias polinómicas en esas partes enteras, con número y grados acotados, coeficientes enteros y módulos positivos de tamaño arbitrario. Para $1_{R=0\bmod q}$ promediamos $e(hR/q)$ sobre $0\le h<q$. Para varias congruencias multiplicamos las identidades y usamos la desigualdad triangular. No se pierde un factor $q$ porque se trata de un promedio. Una ecuación exacta con coeficientes reales se trata promediando $e(uR)$ en $[0,L]$ y dejando $L\to\infty$ con $H$ fijo. La lista de enteros $t$ es finita y el promedio converge a $1_{R=0}$.

Esto permite ensayar si, tras escribir las posiciones en una base y aplicarles una permutación afín, los cruces tienen el soporte de la [construcción sobre un cuerpo finito](../../../concentracion/ronda8/campoTernas.md). La dificultad son las discontinuidades. Si un argumento siempre está a distancia diminuta de un entero, suavizarlo sin más puede perder la masa completa. Los apartados 2 a 4 tratan ese caso.

## 2. Modelo nilpotente de dimensión fija

Sea $V$ el espacio de los polinomios reales en $m$ variables de grado total a lo sumo $r$, con la base de monomios. Para $\tau_w A(z)=A(z+w)$ usemos
$$
 (v,A)(w,B)=(v+w,\tau_w A+B),\qquad
 (v,A)^{-1}=(-v,-\tau_{-v}A).
$$
La asociatividad se sigue de $\tau_w\tau_u=\tau_{w+u}$. El grupo es conexo y simplemente conexo. La red $\Gamma$ se obtiene tomando las coordenadas de $v$ y los coeficientes de $A$ enteros. Las traslaciones enteras preservan los polinomios enteros por coeficientes. Podemos reducir por la derecha primero $v$ y luego todos los coeficientes al cubo unidad, lo que prueba la compacidad del cociente.

Las traslaciones conmutan entre sí y los polinomios también. El corchete mixto es, salvo signo, una derivada direccional. Por tanto, tras la primera capa, la serie central inferior $G^{(j)}$ consiste, para $2\le j\le r+1$, en los polinomios de grado $\le r+1-j$ con traslación nula. Cada monomio de grado menor se obtiene integrando respecto a una variable y derivando. La capa siguiente es trivial. Ordenar primero las traslaciones y después los monomios por grado decreciente da una base de Mal'cev con constantes de estructura enteras acotadas por $r$ y coordenadas de segunda especie precisamente $(v,A)$.

Adoptamos la filtración $G_0=G$, $G_i=G^{(\lceil i/k\rceil)}$ para $i>0$. Es admisible pues $\lceil i/k\rceil+\lceil j/k\rceil\ge\lceil(i+j)/k\rceil$. Las intersecciones con la red son cocompactas en cada capa. El grado es a lo sumo $k(r+1)$. Si $v(t)$ tiene coordenadas polinómicas de grado a lo sumo $k$, el argumento
$$
 g(t)=(v(t),A),\qquad A(z)=Q(-z)
$$
es polinómico para esa filtración. En efecto $g(t+h)g(t)^{-1}=(v(t+h)-v(t),0)$ y las diferencias sucesivas se anulan a partir del orden $k+1$. La magnitud de $A$ afecta al argumento y no a la complejidad del grupo.

El observable $e(B(-\lfloor w\rfloor))$ sobre $(w,B)$ es invariante al multiplicar por la derecha por $(a,L)\in\Gamma$. Se suma el entero $L(-\lfloor w\rfloor-a)$ en la fase. Para $0<\tau<1/8$ pongamos
$$
 \chi_\tau(y)=\min(1,\|y\|_{\mathbb R/\mathbb Z}/\tau),\qquad
 F_\tau(w,B)=e(B(-\lfloor w\rfloor))\prod_{i=1}^m\chi_\tau(w_i).
$$
Su norma Lipschitz es $O_{m,r}(1/\tau)$ con la métrica de Mal'cev invariante a derecha. Para comprobarlo, comparemos $(w,B)$ y $(u,S)(w,B)$. Si no cambia ningún piso, la diferencia en la fase es $S(w-\lfloor w\rfloor)$, acotada por una constante por la norma de sus coeficientes. Si cambia un piso y $\|u\|_\infty<1/2$, las dos posiciones están a distancia a lo sumo $\|u\|_\infty$ de una frontera en esa coordenada, y ambos productos tienen módulo $\le\|u\|_\infty/\tau$. El caso de desplazamiento grande es trivial. Esto da el control por las coordenadas de la diferencia y también de su inversa, invirtiendo los papeles. Se suma sobre cadenas y se pasa al cociente. En particular la cota no depende de $B$.

Aplicaremos (3) de B-146 con un $\nu>0$ fijo que permite simultáneamente complejidad y norma Lipschitz a lo sumo $H^\nu$ y error $H^{1-\nu}$. Reducimos $\nu$ para admitir también el producto del grupo anterior con un círculo adicional de grado uno y los círculos de grado $k$.

## 3. Coordenadas que se concentran en una discontinuidad

Para $\rho=H^{-\kappa}$, $\tau=\rho^2$, donde $\kappa>0$ se fijará suficientemente pequeño, llamamos excepcional a la coordenada $P$ si
$$
 \#\{t\in I:\|P(t)\|\le 2\tau\}>\rho H. \tag{2}
$$
En esa situación existe un entero $1\le b\le\rho^{-C_k}$ y un polinomio $U$ de coeficientes enteros tales que
$$
 P(t)=U(t)/b+V(t),\qquad
 \sup_{1\le t\le H}|V(t)-V(0)|\le \rho^{-C_k}. \tag{3}
$$
El supremo se toma también sobre los reales del intervalo.

**Demostración de (3).** Sea $L=\lceil 8/\rho\rceil$. El núcleo de Fejér $L^{-1}|\sum_{j=0}^{L-1}e(jx)|^2$ vale al menos $L/2$ en $\|x\|\le2\tau$ para $H$ grande, ya que $L\tau\to0$. Su media sobre $P(t)$ es así mayor o igual que cuatro y su término constante es uno. Por tanto para algún $1\le h<L$ se tiene $|\sum_I e(hP(t))|\gg \rho H$.

Para precisar la dependencia polinómica recordamos la segunda regla del lema escalar de B-146. En grado $j$ y en un subintervalo de longitud a lo sumo $H$, una suma de módulo $\ge H/K$ da para el coeficiente superior $\theta_j$ un multiplicador $1\le c\le K^{O_j(1)}$ con $\|c\theta_j\|\ll_j K^{O_j(1)}/H^j$. Aquí y abajo se puede tomar $K\ge2$ y se exige $K\le H^{c_j}$ para una constante suficientemente pequeña. Este es exactamente el intervalo de tamaños de la demostración elemental, que usa a lo sumo $j-1$ diferencias y cotas polinómicas en $K$. Al usarla en un subintervalo se mantiene la longitud de referencia $H$.

Se aplica primero con $K\ll 1/\rho$ a $hP$. Escribimos el coeficiente superior como $a/c+\sigma$ con $|\sigma|H^j\le K^{O_j(1)}$. La función periódica $e(at^j/c)$ es combinación de $c$ caracteres lineales con suma de módulos a lo sumo $c$. Alguno conserva una suma grande con el resto de la fase, de tamaño $\ge H/K^{O_j(1)}$. La variación total de $e(\sigma t^j)$ en el intervalo es $O(1+|\sigma|H^j)$. Por sumación por partes se conserva una suma de tamaño $\ge H/K^{O_j(1)}$ en un subintervalo para la fase sin el término superior y con un carácter lineal racional añadido, de denominador $c$. Repetimos hasta la fase lineal, que se trata por la suma geométrica. Descontando los caracteres racionales añadidos, cada coeficiente positivo de $hP$ queda expresado como un racional de denominador $\le \rho^{-O_k(1)}$ más un error $\ll\rho^{-O_k(1)} H^{-j}$ en grado $j$. El producto de los denominadores y $h$ sigue siendo $\le\rho^{-O_k(1)}$. Se obtiene (3), incluyendo las fases constantes sin restricción. Solo se requiere que $\kappa$ sea suficientemente pequeño en función de $k$.

Para cada clase de $t$ módulo $b$ el número $\{U(t)/b\}$ es una constante $\alpha$. En esa clase
$$
 \lfloor P(t)\rfloor=U(t)/b-\alpha+\lfloor\alpha+V(t)\rfloor.
$$
La última parte entera toma $O(\rho^{-C_k})$ valores y cambia solo donde $\alpha+V$ alcanza un entero. Si $V$ no es constante, cada nivel tiene a lo sumo $k$ raíces reales. Se separan las raíces enteras como puntos individuales, incluidas las tangencias. Si $V$ es constante basta una pieza. En particular, también cuando todos los valores son enteros, se obtiene un recubrimiento disjunto por $\ll\rho^{-O_k(1)}$ intersecciones de un intervalo con una clase residual. En cada pieza el piso es exactamente un polinomio racional en $t$.

## 4. Prueba de (1) y control de masa en las fronteras

Sea $f$ la fase de (1). Definimos
$$
 \widetilde f(t)=f(t)\prod_{i\,\mathrm{no\ excepcional}}\chi_\tau(P_i(t)).
$$
Para cada coordenada no excepcional tomamos una función lineal por trozos $b_\tau$ en el círculo que vale uno en $\|y\|\le\tau$, cero en $\|y\|\ge2\tau$ y está entre cero y uno. Entonces $|f-\widetilde f|\le B$ con $B(t)=\sum_{i\,\mathrm{no\ excepcional}}b_\tau(P_i(t))$. La suma de $B$ en $I$ es $\le m\rho H$. Por (3) de B-146 en el círculo de grado $k$ se tiene $\mathcal E_H(B)\ll H^{1-\nu}$ si $2\kappa<\nu$. En consecuencia
$$
 \mathcal E_H(f-\widetilde f)\le
 \mathcal E_H(B)+2\left(\sum_d 1/d\right)\sum_I B
 \ll H^{1-\nu}+\rho H\log(2H). \tag{4}
$$
La primera desigualdad usa $B\ge0$ tanto en la clase residual como en la media. Este es el control necesario sobre las discontinuidades para una medida que no está acotada puntualmente.

Refinamos simultáneamente las particiones del apartado 3 para todas las coordenadas excepcionales. Hay $\ll\rho^{-C}$ piezas, con $C=C(m,k)$, cada una de la forma $J\cap(a+b\mathbb Z)$ con $J\subseteq I$ intervalo, por intersección de clases compatibles. En cada pieza reemplazamos $P_i$ excepcional por el polinomio que vale exactamente su piso **más $1/2$** en esa pieza. El piso se conserva y el factor suavizante vale uno. Mantenemos las otras coordenadas. Resulta una representación de $\widetilde f$ en la pieza por $F_\tau(g(t)\Gamma)$, sin ninguna restricción sobre el tamaño de los coeficientes del polinomio de la pieza.

En $I$ el indicador de $J$ tiene desarrollo en caracteres de $\mathbb Z/H\mathbb Z$ con suma de módulos $O(\log(2H))$ por la serie geométrica. El de una clase módulo $b$ tiene suma de módulos uno. Multiplicar la nilsecuencia por un carácter lineal de cualquier frecuencia cuesta un único círculo adicional de complejidad fija. Por (3) de B-146 y la desigualdad triangular
$$
 \mathcal E_H(\widetilde f)\ll \rho^{-C}\log(2H)H^{1-\nu}.
$$
Se escoge $\kappa$ suficientemente pequeño para las condiciones anteriores y $C\kappa<\nu/2$. Junto con (4) esto da (1) con, por ejemplo, $\eta=\min(\kappa,\nu/2)/2$. No se ha multiplicado el error de frontera de (4) por el número de piezas.

## 5. Qué excluye para las cifras de los cruces

Sean $q$ un primo, $m$ fijo, $q^m\asymp H$, $a,b$ enteros con $q\nmid a$. Escribamos $z_i(t)=\lfloor(at+b)/q^i\rfloor\bmod q$ para $0\le i<m$. Son las cifras del representante en $[0,q^m)$, incluso para $at+b$ negativo. Si $R$ es un polinomio **no nulo formalmente** sobre $\mathbb F_q$ de grado acotado por $r$ fijo y $S=\{t:R(z(t))=0\}$, entonces
$$
 |S|\le \left\lceil H/q^m\right\rceil r q^{m-1}\ll_{m,r} H/q
$$
con constantes que también dependen de la comparación $q^m\asymp H$. En un periodo se recorren todos los vectores, y se usa la cota de ceros de Schwartz y Zippel. Puede sustituirse la aplicación afín por cualquier polinomio de grado acotado que permute los residuos módulo $q^m$. Basta en realidad multiplicidad acotada. Para cambios polinómicos de las coordenadas hace falta verificar que la composición no se anula idénticamente.

Aplicando (1) con coeficientes enteros que levantan a $R$,
$$
 \sum_d \#\{t\in S:t\equiv r_d\bmod d\}
 \le |S|\sum_d d^{-1}+O(H^{1-\eta})\ll H^{1-\eta'} \tag{5}
$$
para algún $\eta'>0$, puesto que $q\asymp H^{1/m}$. La misma cota, con exponente reducido, vale para la unión de hasta $H^{\eta'/2}$ de estas superficies elegidas arbitrariamente. No se restringe la elección de las clases $r_d$.

Para dos franjas disjuntas $A,B$ de exponentes positivos y fijos con $v_A+v_B<1$ se toman los productos de primos $d=p\ell$, $p\in A$, $\ell\in B$, y las clases de cruce. Por unicidad de la factorización hay un solo par por módulo. Escribamos $D_A,D_B$ para los grados en las franjas y $s_A,s_B$ para las sumas de inversos. Se sigue
$$
 \sum_{x\in S}D_A(x)D_B(x)=s_As_B|S|+O(N^{1-\eta}),\quad H=N. \tag{6}
$$
El total sin restricción es $Ns_As_B+O(\#A\#B)$. Si las dos sumas de inversos se mantienen separadas de cero, la masa en $S$ es una fracción que tiende a cero con ahorro de potencia.

**Versión por fila.** Para $p\in A$ enumerar los $H_p=N/p+O(1)$ puntos de la fila en orden creciente. Las condiciones impuestas por cada $\ell\in B$ siguen siendo una clase en el índice $t$ de la fila. El paso $p$ es invertible módulo $\ell$. Existe $\delta'>0$ fijo tal que $H_p^{\delta'}<\ell\le H_p^{1-\delta'}$ uniformemente, por $v_B<1-v_A$. Por tanto (1) vale con $H=H_p$ para cada fila por separado. En concreto, para cualquier prueba $S_p$ de congruencias del apartado 1,
$$
 \sum_{t\in S_p}D_B(x_p(t))=s_B|S_p|+O(H_p^{1-\eta''}).                    \tag{7}
$$
Cada fila permite escoger después de conocer las clases su propia base, su cambio de variable y sus polinomios. Para superficies como en (5), con $q_p^m\asymp H_p$ uniformemente, la suma de las masas sobre todas las filas es $O(N^{1-\eta'''})$ si $s_A=O(1)$. En efecto $\min_p H_p\gg N^{1-v_A}$ y $\sum_p H_p=O(N)$.

**Consecuencia que también atañe a conjuntos no pequeños.** Si $s_B$ está separado de cero y $S_p$ de (7) contiene *todas* las posiciones con $D_B>0$ en esa fila, entonces $H_p-|S_p|\ll H_p^{1-\eta''}$ reduciendo el exponente si hace falta. Se aplica (7) a la prueba constante y a $S_p$ y se resta. Más generalmente, si se dejan escapar a lo sumo $E_p$ impactos contados con multiplicidad, entonces
$$
 s_B(H_p-|S_p|)\le E_p+O(H_p^{1-\eta''}).                              \tag{8}
$$
Para los verdaderos indicadores de contacto el coste agregado es $\sum_x D_A(x)1_{D_B(x)>0}\le W$, donde $W=\sum_x(D_A(x)+D_B(x)-1)_+$. Así, en el régimen $W=o(N)$ y con $s_A,s_B$ separados de cero, la mayoría de las incidencias de $A$ pertenecen a filas cuyo soporte de contactos ocupa una fracción pequeña. En esas filas cualquier conjunto describible como en (7) que contenga esos contactos debe ocupar casi toda la fila.

## 6. Comparación con el modelo de dimensión 19

En el [modelo de la ronda 8](../../../concentracion/ronda8/campoTernas.md) con $N=q^{19}$, todas las intersecciones de etiquetas con distinto primer parámetro están en
$$
 Y=U\cdot AW,\qquad Z=V\cdot AW,\qquad U_6=0.
$$
Tras eliminar $U_6$, una sola de esas dos ecuaciones ya es una condición polinómica no idéntica en las 19 cifras. Las reparaciones de las parejas del mismo primer parámetro aportan menos de $N/(2q)$ cruces adicionales fuera del soporte original, y los cambios restantes quitan incidencias únicas. Las etiquetas distintas se encuentran $q^5$ veces en la versión reparada. Dos subfamilias disjuntas de tamaños $\gg q^7$ tienen por ello $\gg N$ cruces. Lo mismo vale en la versión inicial restando las parejas de igual primer parámetro, que son $O(q^{13})$ frente a $\gg q^{14}$ pares.

En consecuencia, una medida real de cruces de dos franjas como en (6) **no** puede concentrar $\gg N$ masa en ese soporte bajo las codificaciones de cifras anteriores. Incluso una aproximación que permitiera alterar $o(N)$ de masa de cruces sería incompatible con (6). Contar cambios de posiciones o incidencias en lugar de masa de cruces no justifica la misma inferencia. Las etiquetas del modelo tampoco se identifican aquí con primos. El resultado distingue el soporte algebraico de la medida, no requiere realizar literalmente el modelo.

**Límite.** Una permutación arbitraria de $[1,N]$ puede enviar un soporte pequeño a casi cualquier otro. No se ha obligado a una cobertura a admitir una parametrización de complejidad fija. Tampoco se sabe capturar por un conjunto de coste ahorrativo los cruces de alto grado de una cobertura arbitraria. Sin ese paso, (8) no da una cota lineal incondicional para $W$ ni mejora $1/e$.

## 7. Reproducción y crédito

Encargo del catálogo 1/1/1, base científica `402c26240f00741cc062f1c740d52a3a3eea802c`, sin cambios en las dos fuentes al cotejarlas con el estado 2/1/3. Este argumento usa la distribución de B-146 y el ejemplo de dimensión 19 de la ronda 8. La novedad pretendida dentro del proyecto es comprobar una restricción aritmética que el modelo incumple incluso permitiendo codificaciones afines nuevas. No se afirma prioridad externa.

* SHA-256 de B-146, `fcfab324405d07e02341497b8d682f1bb9238c54628ce85591901af4183caa8d`.
* SHA-256 del modelo, `5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504`.

El [verificador](verificar.py), con Python 3 y aritmética racional, prueba el signo de la traslación en el observable, la invariancia a derecha y la cancelación en las diferencias en el grupo de polinomios de dos variables de grado dos. Se comprueba la sustitución del piso en clases residuales, incluyendo polinomios constantes, raíces exactas y tangencias. Se cuentan cruces sobre la gráfica $z=xy$ en cartas de tres cifras de base prima. En el directorio del paquete se ejecutaron `python3 -O -B verificar.py` (código 0, 975 traslaciones, 1341 pisos, 308 raíces, 138 cartas y 2545 cruces) y `python3 -O -B verificar.py --self-test` (código 10 al cambiar el signo de la parte entera). Pasó la comprobación estricta del recibo. Son controles finitos de las identidades, sin valor de prueba del ahorro asintótico.

**Siguiente ensayo.** Medir el coste de permitir desigualdades en las cifras y una complejidad creciente. La extensión solo aporta una vía hacia $W$ si se puede vincular la descripción admisible con las incidencias de alto grado reales.
