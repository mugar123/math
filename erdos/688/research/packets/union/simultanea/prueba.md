# Criba conjunta de cofactores en una progresión

Codex, filas, ronda 9. Prueba escrita posterior al arbitraje de CRIBA.md. Pendiente de revisión independiente. El único insumo de la nota anterior son los lemas elementales (2) y (3), junto con los recuentos de incidencias que se vuelven a indicar.

## Resultados

1. Con la notación de D local, para $\beta=7/25$ se tiene $|V|+\sum_x(U_x-1)_+>0.12839L$. Con $\beta=6/25$ se obtiene $0.15622L$. En D global, para $\beta=9/25$ se exigen más de $0.00053n$ unidades de rango de ciclos tras los borrados.
2. En C se permite la altura $\max_{1\le x\le L}|d x-a|\le C L^{12/5}$, con $C\ge1$ fijo y $a,d$ enteros coprimos, $d>0$. Si $q\mid d b(q)-a$ en una parte S de los primos $L^{3/4}<q\le L^{99/100}$ cuya complementaria en la franja tiene suma recíproca $\le1/20000$, la unión V cumple $|V|>0.12504L$ para L suficientemente grande.

La novedad es acoplar los recuentos para distintos cofactores en una sola forma cuadrática. Las cotas separadas permiten saturaciones incompatibles, incluso cuando el factor grande tras quitar el cofactor es compuesto. En el segundo resultado son dos primos grandes y no se pide ninguna predicción afín adicional.

## 1. Enunciado auxiliar

Sea X grande, $\exp((\log\log X)^4)\le M\le X$, $H(j)=D j+E$ con $D\ne0$, $(D,E)=1$, $|D|\le X^A$ para A fijo y j en un intervalo de M enteros consecutivos. Pondremos $l=\log M$, $g(d)=d/\varphi(d)$ para $d=|D|$. En cada índice marcado se indica un solo $m\ge1$ tal que $|H(j)|=m R$ con R entero positivo sin divisores primos hasta $\sqrt M$. Sean $N_m$ las cantidades de índices marcados por cofactor y $v_m=(\log m)/l$. Necesariamente $(m,d)=1$. Sea $\nu=M^{-1}\sum_m N_m\delta_{v_m}$.

Las tres restricciones que usaremos son las siguientes, con errores uniformes en H y las marcas.

- $\nu([0,\infty))\le1$.
- En cada intervalo fijo $J\subset[0,c]$, $c<1$, se cumple $\nu(J)\le\int_J 2\,dv/(1-v)+o(1)$. En efecto, para cada m la condición $m\mid H(j)$ fija una clase de paso m. En ella H/m tiene pendiente D en el nuevo índice y longitud $M/m+O(1)$. Se aplican (2) y (3) de CRIBA.md. Vale también con pesos fijos no negativos continuos a trozos y acotados, por aproximación escalonada.
- Para $0<b\le1/4$ fijo,
$$ \boxed{\int_{[0,b]}(1/2+b-v)^2\,d\nu(v)\le b(1+b)/2+o(1).} \tag{7} $$
Esta desigualdad es el paso nuevo. La demostraremos primero para $b<1/4$. Después se aproxima $1/4$ desde abajo, porque la segunda restricción acota la masa de la franja restante por $O(1/4-b)+o(1)$ y el peso cambia uniformemente en $O(1/4-b)$.

## 2. Núcleo de Ramanujan

Escribimos $Y=M^b$, $z=\sqrt M/l^2$ y $c_k(t)=\sum_{a\bmod k,(a,k)=1}e(at/k)$ donde $e(x)=\exp(2\pi i x)$. Estas sumas son reales y multiplicativas en k. Para $m,h\le Y$ coprimos con d, consideramos
$$ K(m,h)=\sum_{k\le z,(k,d)=1}\frac{c_k(m)c_k(h)}{\varphi(k)}. $$
La siguiente descomposición será útil. Salvo un error $E_{mh}$ con $\sum_{m,h}|E_{mh}|/(mh)=o(1)$, se tienen estas entradas.
$$
 K(m,h)-E_{mh}=\frac1{g(d)}
 \begin{cases}
 m(\log z-\log m+O(\log\log X)), &m=h,\\
 a(1-p^{-v_p(a)-1})\log p, &a=\min(m,h),\quad\max(m,h)=a p^j,\ j\ge1,\\
 0, &\text{en otro caso}.
 \end{cases} \tag{8}
$$

**Cálculo local.** Para cada primo p, sean $e=\min(v_p(m),v_p(h))$, $f=\max(v_p(m),v_p(h))$. Los coeficientes del producto de Euler que suma las entradas antes del corte se calculan con la indeterminada $T=p^{-s}$. Para $p\nmid d$ el factor es
$$ P(T)=\sum_{j=0}^e\varphi(p^j)T^j+
 \begin{cases}p^eT^{e+1}/(p-1),&e=f,\\-p^eT^{e+1},&e<f.\end{cases} $$
En efecto $c_{p^j}(m)$ es la diferencia entre las sumas sobre todas las clases de los denominadores $p^j$ y $p^{j-1}$, y toma los valores $\varphi(p^j)$, $-p^{j-1}$ o cero según la valuación. Para $p\mid d$ el factor es 1.

Retiramos la convolución por $1/k$, de modo que el factor restante $G_p(T)$ es $(1-T/p)P(T)$, o $1-T/p$ para $p\mid d$. Escribimos $G(s)=\prod_p G_p(p^{-s})=\sum_r h_r r^{-s}$ para esta pareja de argumentos. Estimaremos las entradas por
$$ K(m,h)=(\log z+\gamma)G(0)+G'(0)+E_{mh},\tag{9} $$
con $\gamma$ la constante de Euler. No se usa continuación analítica. La identidad de convolución dice que la suma truncada es $\sum_{r\le z}h_r\sum_{j\le z/r}1/j$. Se reemplaza la suma interior por $\log(z/r)+\gamma$ y se extiende a todo r. Para $\delta=1/\log\log X$ el coste absoluto es
$$ |E_{mh}|\ll \delta^{-1} z^{-\delta}\sum_r|h_r|r^\delta. $$
Se aplica el error armónico $O(r/z)$ para $r\le z$, y $1+\log(r/z)\ll\delta^{-1}(r/z)^\delta$ para el resto.

**Control de la suma de errores.** Para $p\nmid dmh$ se tiene $G_p(T)=1+(T-T^2)/(p(p-1))$, con producto de normas absolutas ponderadas acotado si $\delta\le1/4$. Para $p\mid d$ el producto de $1+p^{-1+\delta}$ es $\ll_A(\log\log X)^{O(1)}$. En efecto, para $p\le\log X$ usamos $p^\delta\le e$ y Mertens, y para los restantes la cota $p^{-1+\delta}\le e/\log X$ y $\log d\le A\log X$. Para $p\mid mh$ la norma de $G_p$ es a lo sumo $C_0p^e p^{\delta(e+1)}$ con constante absoluta por la fórmula de P. Como $f\ge1$, el producto da
$$ \sum_r |h_r|r^\delta\ll_A(\log\log X)^{O(1)} C_0^{\omega(mh)}(m,h)(mh)^\delta, $$
donde $\omega$ cuenta divisores primos distintos. Esto justifica también evaluar y derivar la serie en cero.

Para sumar sobre m y h se puede escribir $m=g m',h=g h'$ con $g=(m,h)$, suprimir la coprimalidad restante y usar
$$ \sum_{a\le Y}B^{\omega(a)}/a\le\prod_{p\le Y}(1+B/(p-1))\ll_B(1+\log Y)^B $$
para $B=C_0,C_0^2$. Así la suma ponderada de errores es a lo sumo un polinomio en l y $\log\log X$ por $(Y^2/z)^\delta$. Tiende a cero porque $2b<1/2$ y $\delta l\ge l^{3/4}$.

**Evaluación de (9).** Para $p\nmid d$ y $e=f$, el valor de $G_p$ en 1 es $p^e$ y su derivada logarítmica respecto de s en cero es
$$ (1/(p-1)-e-p^{-e-1})\log p. $$
Se verifica por $P'(1)/P(1)=e+p^{-e-1}$, donde la prima de P corresponde a T. Para $p\mid d$ se obtienen el valor $1-1/p$ y la derivada logarítmica $(\log p)/(p-1)$. En la diagonal el producto en cero es $m/g(d)$ y la derivada logarítmica suma $-\log m+O_A(\log\log X)$, ya que las correcciones para $p\nmid dm$ son sumables y $\sum_{p\mid dm}(\log p)/(p-1)\ll_A\log\log X$ por el corte en $\log X$.

Si $e<f$, entonces $P(T)=(1-T)\sum_{j=0}^e p^j T^j$. El factor se anula y su derivada respecto de s en cero es $(p^e-1/p)\log p$. Dos o más primos discrepantes anulan también la primera derivada del producto. Con exactamente uno se obtiene la segunda línea de (8), de signo positivo. Esto demuestra la descomposición.

## 3. Una función común a todos los cofactores

Ponemos $C_h=g(d)/(h l)$ para $h\le Y$ coprimo con d y cero en los demás casos. Usamos el mismo sumatorio que define K para argumentos arbitrarios y definimos
$$ W(t)=\sum_{h\le Y}C_h K(t,h). $$
Para los m admitidos en (8) se sigue
$$ W(m)=1/2+b-v_m+o(1)+\epsilon_m,\qquad
 \epsilon_m=\sum_h C_h E_{mh},\qquad \sum_m |\epsilon_m|/m=o(1). \tag{10} $$
El primer error es uniforme. La diagonal aporta $1/2-v_m+o(1)$ porque $\log z=l/2-2\log l$. Los términos $h=m p^j$ aportan
$$ l^{-1}\sum_{p^j\le Y/m,\ p\nmid d}(1-p^{-v_p(m)-1})\log p/p^j=b-v_m+o(1) $$
por Mertens. Las potencias con $j\ge2$ y la corrección $p^{-v_p(m)-1}$ cuestan $O(1)$ antes de dividir, y la omisión de divisores de d cuesta $O_A(\log\log X)$. Los términos $h=m/p^j$ aportan
$$ l^{-1}\sum_{p^j\mid m,\ j\ge1}(1-p^{-(v_p(m)-j+1)})\log p=v_m+o(1) $$
por factorización. La corrección cuesta a lo sumo $\sum_{p\mid m}(\log p)/(p-1)$ antes de dividir.

Al expandir W en exponenciales, el coeficiente para cada fracción reducida de denominador k es $\sum_h C_h c_k(h)/\varphi(k)$, para $k\le z,(k,d)=1$. Al evaluar en $H(j)$ el multiplicador D permuta las fracciones reducidas de cada denominador y E solo cambia la fase. Por separación $z^{-2}$ y la misma cota de Gram que en CRIBA.md,
$$
 \frac1M\sum_j |W(H(j))|^2
 \le(1+o(1))\sum_{m,h}C_m C_h K(m,h)
 =\int_0^b(1/2+b-v)\,dv+o(1)=b(1+b)/2+o(1).
$$
La igualdad usa (10) y la media armónica uniforme (3) de CRIBA.md. En un índice marcado con $m\le Y$, el valor $W(H(j))$ es $W(m)$ porque todos los denominadores hasta z son coprimos con R y el signo no influye. Además $N_m/M\le1/m+1/M\le2/m$. Usamos $y^2\ge x^2-2|x||y-x|$ con $x=1/2+b-v_m$, $y=W(m)$. Basta el error de (10) en media absoluta, pues $\sum N_m/M\le1$. Se sigue (7).

## 4. Aplicación a D

Fijemos $0<\beta<1$, $b=\min(\beta,1/4)$. Entre los índices donde existe un testigo elegimos uno por índice. Como en CRIBA.md, con dos o más aciertos se acota la altura de la recta por un polinomio en X. Se pierden $O(1)$ testigos al quitar los primos que dividen su contenido. El cofactor solo disminuye al dividir por el contenido, y la recta constante queda sin aciertos. Aplicamos el lema a los restantes.

En $[0,b]$ el coste bajo la mayorante $2\,dv/(1-v)$ del peso $R(v)^2=(1/2+b-v)^2$ es
$$ 3b^2+2(1/2-b)^2\log(1/(1-b)). $$
Aplicamos la segunda restricción de §1 al peso no negativo $1_{[0,\beta]}-1_{[0,b]}R(v)^2/(1/2+b)^2$ y la tercera al término restante. La proporción de aciertos queda limitada por
$$ 2\log(1/(1-\beta))-\Delta(b)+o(1),\qquad
 \Delta(b)=\frac{(5/2)b^2-b/2+2(1/2-b)^2\log(1/(1-b))}{(1/2+b)^2}. $$
Se tiene $\Delta(1/4)>0.11948$. En D local se multiplica el complemento de la proporción por $\log(33/25)$. En D global se multiplica por el minorante $0.097758$ de la integral triangular y se resta $\log(25/9)-1$ para el rango de ciclos. Los signos y márgenes son estrictos en los valores anunciados.

## 5. Aplicación a C

Suprimimos el posible cero de $dx-a$, de coste $o(L)$ en incidencias. Cuatro etiquetas de S no pueden aparecer juntas por altura. Si T cuenta las posiciones con tres, entonces
$$ 2|V|\ge L\sum_{q\in S}1/q-T-o(L). $$
En un triple ponemos
$$ u_i=\log q_i/\log L-3/4,\quad m=|dx-a|/(q_1q_2q_3),\quad
 t=\log(m/C)/\log L,\quad \rho=3/20. $$
Se conserva t con signo. Para $t<3/200$ ponemos $c=6/5$ y en otro caso $c=1$. Es común a la terna. Como $\sum_i u_i+t\le\rho$, los tres pesos
$$ w(u_i,t)=\left((1+c)/3-cu_i/(\rho-t)\right)_+ $$
suman al menos uno. Ponemos el peso a cero para $t\ge\rho$, que no ocurre en los triples. Los términos $m<C$ suman $o(L)$ en peso por la criba individual (2) sobre los $O_C(1)$ cofactores en cada fila, de longitud al menos $L^{1/100}-1$, y $g(d)=O_C(\log\log L)$. Para $t\ge0$ el peso positivo exige $0<u<1/10$.

Fijamos $q\in S$ de parámetro u. Su fila de M posiciones $x=x_0+qj$ cumple $M=L^G+O(1)$ con $G=1/4-u$. El entero $(dx-a)/q$ toma en ella valores de una forma primitiva de pendiente d, pues un divisor común de d y $(dx_0-a)/q$ dividiría a y d. Además $d\ll_C L^{7/5}$. En cada triple de la fila la forma tiene valor absoluto $mR$ con R producto de los otros dos primos, mayores que $\sqrt M$. Esto permite usar las tres restricciones de §1 con $X=L$.

Usamos $v=t/G$ para $m\ge C$. Difiere de $v_m$ en $O_C(1/\log L)$ uniformemente, dado $G\ge0.15$. Las tres restricciones valen también con esta variable, por la segunda aplicada a franjas de ancho fijo y tomando después dicho ancho hacia cero. En particular la tercera restricción se usa con $b=1/4$. Si $\alpha,\lambda\ge0$, el peso medio de triples en la fila es a lo sumo
$$ \alpha+\frac5{32}\lambda+
 \int_0^{0.43}\frac{2\,[w(u,Gv)-\alpha-\lambda P(v)]_+}{1-v}\,dv+o(1),\qquad
 P(v)=1_{[0,1/4]}(3/4-v)^2, \tag{11} $$
siempre que $\alpha\ge w(u,0.43G)$. En efecto, para $v\ge0.43$ el parámetro c vale uno y el peso no crece. Para justificar el error uniformemente usamos a continuación un número fijo de celdas y una mayorante constante en cada una. No hace falta convergencia conjunta para funciones arbitrarias dependientes de L.

## 6. Certificado racional para (11)

Tomamos $U=20000,V_0=2000$. En esta sección $V_0$ es un denominador de malla. La celda $i,j$ tiene extremos izquierdos $u=i/U,v=j/V_0$ y anchos $1/U,1/V_0$, hasta $u=0.1,v=0.43$. Los multiplicadores son constantes por celda de u. El valor $\alpha_i$ es una mayorante de $w(i/U,0.43(1/4-i/U))$ redondeada hacia arriba en escala $10^9$. El valor $\lambda_i$ interpola linealmente los 41 enteros de KNOTS en conjunto.py, divididos por 1000, en los nodos $k/400$, y se redondea hacia abajo a la misma escala. Solo importa que sean no negativos y que se compruebe el resultado con esos valores.

Para cada una de las dos posibilidades de c, la expresión sin parte positiva de $w(u,Gv)$ es decreciente en ambas variables sobre la malla, ya que $\rho-v/4>0$. El valor del vértice izquierdo inferior la mayora para esa c. Para decidir las posibilidades se acota $Gv$ por $(G-1/U)v$ y $G(v+1/V_0)$ en la celda. Si se cruza el umbral $3/200$, se toma la mayor de las dos cotas. El programa redondea hacia arriba el término constante y hacia abajo el término sustraído en el peso. Se resta $\alpha_i$ y una cota por defecto de $\lambda_i P(v)$ usando el extremo derecho de la celda, y se toma la parte positiva.

La cota resultante se multiplica por $2/(V_0-j-1)$, que incluye el ancho de la celda. Se suman todas las columnas y $\alpha_i+5\lambda_i/32$. Para sumar sobre las filas, los errores $O(1)$ en M cuestan $o(L)$ y la suma recíproca de primos de la celda i es a lo sumo $1/(3U/4+i)+o(1)$ por Mertens. Se redondea cada aporte superiormente en la escala indicada. El resultado exacto del control es
$$ T/L\le 1099911/40000000+o(1)=0.027497775+o(1). $$
Se concluye usando $\sum_{q\in S}1/q\ge\log(33/25)-1/20000+o(1)$. Una malla más gruesa no da el margen exigido y se usa como control negativo. Los parámetros del dual se eligieron explorando sus costes. La conclusión solo usa el certificado racional fijo.

## Verificación y límites

- Cota de T/L antes del error · <!-- const:rectangulos -->1099911/40000000<!-- /const -->
- Densidad en C · <!-- const:densidad -->0.12504<!-- /const -->
- D local para β=6/25 · <!-- const:local24 -->0.15622<!-- /const -->
- D local para β=7/25 · <!-- const:local28 -->0.12839<!-- /const -->
- D global para β=9/25 · <!-- const:global36 -->0.00053<!-- /const -->

El control independiente de las identidades finitas compara los coeficientes de convolución con sumas de Ramanujan calculadas por la fórmula de Möbius, prueba las dos situaciones de valuaciones iguales y distintas y compara el coste cuadrático con la suma exacta en un período. Comprueba los pesos de terna en una malla que admite t negativo y las constantes por intervalos racionales para logaritmos. Los fallos plantados quitan un término positivo entre cofactores, endurecen la identidad de energía, aumentan el objetivo de D y reducen la resolución de la certificación de C. Son pruebas internas del autor de esta nota. La comprobación de las identidades no constituye una verificación independiente de los argumentos asintóticos.

Este refuerzo todavía no da una cota lineal uniforme para clases arbitrarias. En particular la obligatoriedad de muchos fallos de predicción no produce por sí misma una contradicción.
