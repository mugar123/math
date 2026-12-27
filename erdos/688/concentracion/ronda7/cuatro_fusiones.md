# Cuatro clases en un intervalo corto

## 1. Alcance y revisión de la prueba de tres etiquetas

Usamos exactamente los requisitos bidireccionales de `fusiones.md`. Para los primos $n^c<p\le n$, $R_p$ es una clase restringida a $[1,n]$ y $A_p$ un conjunto de llegada. Cuando $pq\le n$ se exige que cada punto de $R_p\cap R_q$ quede a distancia a lo sumo $L(p,q)$ de algún punto de $A_p\cap A_q$, y recíprocamente. No se suponen correspondencias inyectivas. Escribimos $W_A$ para la suma de las multiplicidades de llegada menos uno en los lugares ocupados.

**Dictamen sobre fusiones.** Las dos estimaciones de fusiones son válidas. Para evitar ambigüedad, los índices $i,j$ de §2 enumeran todos los puntos de $R_q$ antes de seleccionar las marcas. El signo en $r\mid dq+kp$ es correcto porque el dividendo es $t_j-u$. Al enumerar $p,d,k$ queda una cantidad acotada de $r$, y en la prueba determinista $p,r,d,q$ fijan tres congruencias para $t_i$, con producto $>n$. Para la prueba aleatoria, condicionar en la fase de $q$ deja independientes los testigos, y la selección por emparejamientos permite McDiarmid incluso con la fase de $q$ adaptativa. En (5) los factores $B^2q$ y $n^{-2a}$ se cancelan exactamente. En (6) la cantidad de $k$ se acota por $O(\delta q)$ porque $q>n^c$, y si $2\delta r<1$ no hay $d$ no nulo. Las integrales se obtienen separando en $1/2$ en el primer caso y por integración directa en el segundo. La transferencia de las cotas deterministas citadas en §3 usa los exponentes $2b+2v<0,96$ o bien el ahorro de dos logaritmos al restringirse a la primera diádica.

**Mejora.** Con $c=9/25$ se obtienen las dos conclusiones siguientes con probabilidad $1-o(1)$ sobre fases independientes uniformes en la franja indicada, simultáneamente para todas las demás fases y todas las elecciones de llegada.
$$
\begin{array}{c|c|c}
 L(p,q)&\text{franja aleatoria}& W_A/n-(\log(25/9)-1)\\\hline
 n^{1/5}\max(p,q)&(n^c,\sqrt n]&>0,00035\\
 n^{-11/50}pq&(n^c,n^{0,44}]&>0,00022
\end{array}
$$
La cobertura es imposible con $|A_p|\le\lceil n/p\rceil$. Para $c_n\to1/e$ obtenemos incompatibilidad con $W_A=o(n)$ si $B=n^b$ con $b<3/10$ en la primera tolerancia o $\delta=n^{-\sigma}$ con $\sigma>2/(5e)$ en la segunda, aleatorizando hasta la raíz.

## 2. Cuenta con cuatro escalas distintas

Consideremos primos $p_i\in[P_i,2P_i]$, $i=1,2,3,4$, y seis enteros $t_{ij}=t_{ji}$, uno por pareja, en un intervalo de longitud $D$. En cada vértice $i$ las tres posiciones son congruentes módulo $p_i$. Suponemos $\max P_i\ll D=o((\min P_i)^2)$, las escalas polinómicas en $n$, y excluimos la concurrencia total. Contamos las elecciones de los primos y las seis posiciones **salvo traslación común**, con $K_i=D/P_i$, $V=P_1P_2P_3P_4$, $R=\min P_i$. El número es
$$
 \ll n^{o(1)}\left(\frac{D^5}{V}+\frac{D^3}R\right). \tag{1}
$$
Todos los argumentos de `cuatro_anclas.md` se usan con las siguientes precisiones para las distintas escalas.

* Con tres clases concurrentes y la cuarta externa, fijados $p_4,p_1,j_1$ hay $O(K_4)$ opciones para cada producto $j_i p_i$ restante por la congruencia módulo $p_4$. Cada producto no nulo determina el primo por $D<R^2$. Así el coste es $O(P_4 D K_4^2)=O(D^3/P_4)$.
* Sin terna concurrente, mantenemos las variables de §§2–4 de aquella nota. La condición de rango es invariante al permutar vértices. En efecto para un vector de incógnitas $z_i$ exigimos que las diferencias entre encuentros en el vértice $i$ sean los coeficientes enteros de esa fila multiplicados por $z_i$. Las seis posiciones se reconstruyen a partir de una salvo las tres condiciones lineales de §2. El espacio de $z$ para el cual existe esta reconstrucción no depende de la numeración. Por tanto en rango dos se puede ordenar por alturas primitivas y en rango tres por $P_1\le P_2\le P_3\le P_4$.
* En rango dos, fijados $j_4,k_4$ hay $\ll n^{o(1)}K_3 K_4$ elecciones de los otros coeficientes por el argumento de alturas. Para cada $p_4$ la recta tiene
$$
 \ll 1+\sqrt{P_1P_2}\,\frac{\gcd(j_4,k_4)}{\sqrt{|j_4 k_4|}}
$$
puntos posibles tomando la media geométrica de los dos incrementos máximos en coordenadas. La suma de la fracción es $\ll n^{o(1)}\sqrt{K_1K_2}$ para $0<|j_4|\le K_1,0<|k_4|\le K_2$, por suma sobre el divisor común. Como $K_1 K_2\le D$ y $\sqrt{P_1P_2K_1K_2}=D$, el coste es $\ll n^{o(1)}K_3 K_4 P_4 D\le n^{o(1)}D^3/R$.
* En rango tres, consideremos la primera familia $D_1=g p_1$ en §3 de aquella nota. La caja de $k_3,k_4$ tiene radio $K_2$, la de $a,m_3$ radio $K_3$ y la de $b,m_4$ radio $K_4$. El coste cuadrático por vectores colineales es $\ll n^{o(1)}K_2^2 K_3^2 K_4^2$. El de vectores independientes es
$$
 \ll n^{o(1)} K_2^3 P_1 K_3 K_4
$$
por la misma interpolación de áreas, con $|U|,|V|\le2K_3K_4$. El primer término queda absorbido por el segundo pues $K_3 K_4\le K_2 P_1$ por el orden de escalas y $D<R^2$. El otro menor intercambia los índices uno y dos. Cauchy da
$$
 \ll n^{o(1)}(K_1 K_2)^{3/2}(P_1P_2)^{1/2}K_3K_4=n^{o(1)}D^5/V.
$$
Esto prueba (1).

## 3. Tres marcas distintas de una fila

Sea $q$ una etiqueta de exponente $x$, y seleccione testigos $p<q$ con $pq\le n$. Una marca es una posición de $R_q$ en alguna clase testigo. Supongamos que todas las tolerancias entre etiquetas seleccionadas, incluido $q$, son $\le D/2$. Construimos un hipergrafo sobre los índices de $R_q$. Una terna de marcas distintas es una arista si se pueden elegir tres testigos distintos, uno por marca, y tres encuentros originales entre sus tres parejas, de forma que las seis posiciones originales estén en un intervalo de longitud $D$. Son configuraciones no concurrentes. Si tres marcas se asignan al mismo lugar de llegada, forman una arista por la condición recíproca. Un testigo no puede repetirse pues $D$ es menor que cualquier producto de dos etiquetas presentes.

Sea $M_q$ el número de marcas y $\nu_q$ el máximo número de ternas disjuntas del hipergrafo. Eliminando los vértices de un emparejamiento máximo, a lo sumo dos marcas pueden acabar en cada lugar. Por ello la contribución de la fila a $W_A$, contando los aciertos de $q$ con alguna etiqueta menor, es al menos
$$ (M_q-3\nu_q)/2. \tag{2} $$

Para justificar que $\sum_q\nu_q=o(n)$, fijemos cualquier fase de $q$ y tomemos esperanza en las fases testigo independientes. En franjas diádicas, dada una configuración de (1) con $q$ especificado en ella, hay $O(n/q)$ opciones de traslación que colocan una de sus posiciones en $R_q$. La probabilidad de las restantes tres fases cuesta $q/\prod_i p_i$. Por tanto la suma sobre $q$ de las esperanzas de $\nu_q$, cada una maximizada primero sobre el residuo de $q$, está acotada en esas franjas por
$$
 n^{1+o(1)}\left(\frac{D^5}{V^2}+\frac{D^3}{RV}\right). \tag{3}
$$
Se usa una cota $D$ común en la franja, ampliable por factores constantes. Basta que ambos cocientes ahorren una potencia fija. Los factores diádicos se absorben. Para pasar a todas las fases de todas las filas a la vez se aplica exactamente la concentración de `fusiones.md`, pues al alterar un testigo solo pueden cambiar aristas que contengan un índice marcado por él antes o después. En particular la existencia de las tres posiciones testigo adicionales depende únicamente de los tres testigos que forman la arista. La sensibilidad de $\nu_q$ es $O((n/q)/p)$ y la unión de McDiarmid con error $(n/q)/\log n$ es válida. El mismo control de $M_q$ da $M_q/(n/q)=1-a/v+o(1)$ para testigos de exponentes entre $a$ y $v$.

En la variante proporcional al producto, $D$ se elige **para cada terna de testigos** en la definición de arista, según su testigo mayor. Es suficiente agrupar después por franjas diádicas de los cuatro primos. La cota de sensibilidad vale igualmente porque el umbral depende solo de los testigos de la terna.

## 4. Parámetros

Para $b=1/5$ se toma $D=2n^b q$. Con $v=\min(x,1-x)$, elegimos testigos entre $a=\max(c,x/2+5b/6)+\epsilon$ y $v$ siempre que $a<v$, para $\epsilon>0$ fijo pequeño. Escribamos $d=\log_n D$ y $S=\log_n V$, ignorando los factores constantes. Tenemos
$$
 5d-2S\le5(x+b)-2(x+3a)\le-6\epsilon,\qquad
 3d-\log_n R-S\le3(x+b)-x-4a\le-b/3.
$$
Además $2a-d\ge2b/3$. Así se verifica (3). Tomando para cada fila la mejor de (2) y la cota de `fusiones.md`, y haciendo tender $\epsilon$ a cero al final, se obtiene en probabilidad la cota inferior
$$
 W_A/n\ge\int_c^{0,56}\max\left(0,1-\frac{x/2+b}{v},
 \frac12\left(1-\frac{\max(c,x/2+5b/6)}{v}\right)\right)\frac{dx}{x}-o(1).
$$
El término de tres etiquetas solo es positivo donde se cumplen sus requisitos.

Para $\sigma=11/50$ usamos la cota de tres etiquetas hasta $2\sigma$ con el recorte logarítmico de `fusiones.md`. Por encima elegimos testigos entre $c$ y $v=(5\sigma+4c)/3-x-\epsilon$ si $v>c$. Siempre $v<2\sigma<x$ y $x+v<1$. Si el mayor testigo tiene exponente $z$, elegimos $D=2n^{x+z-\sigma}$. Entonces
$$
 5d-2S\le3(x+z)-5\sigma-4c\le-3\epsilon,\qquad
 3d-\log_n R-S\le 2(x+z)-3\sigma-3c\le(\sigma-c)/3.
$$
También $2c-d\ge2(c-\sigma)/3$. De nuevo se aplica (3), lo que da
$$
 W_A/n\ge\int_c^{2\sigma}(1-c/x)\frac{dx}{x}
 +\frac12\int_{2\sigma}^{0,56}\left(1-\frac c{(5\sigma+4c)/3-x}\right)_+\frac{dx}{x}-o(1).
$$
El archivo `verificar_cuatro_fusiones.py` verifica ambos márgenes con fracciones usando sumas inferiores de 5000 subintervalos y serie de $\operatorname{arctanh}$ para el presupuesto. Los dos límites inferiores certificados son mayores que $0,0220465$ y $0,0218976$ respectivamente.

Finalmente, si $c_n\to1/e$, para $0\le b<3/10$ elegimos una banda fija suficientemente estrecha de exponentes alrededor de $w\in(1/e,1/2)$ con $b<3w/5$. En la banda $5(w+b)<8w$, $3(w+b)<5w$ y $w+b<2w$, con holgura para las perturbaciones dentro de la banda. Las etiquetas de la mitad superior usan como testigos la mitad inferior. Se obtiene coste lineal por (2) y (3). Para $\sigma>2/(5e)$ basta elegir $w$ con $2w/5<\sigma$ y usar $d$ cercano a $2w-\sigma$. Podemos disminuir $\sigma$ si hace falta para que $d>w$. Para $b<0$ podemos ampliar la tolerancia a $b=0$. Ninguna de estas conclusiones excluye fases excepcionales.
