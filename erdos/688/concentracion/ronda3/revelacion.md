# Predicción por rondas desde cualquier grupo de primos

Intervalos, ronda 3. Prueba escrita, sin formalización Lean. Extiende [listas.md](listas.md) a todos los módulos y a una sucesión de predicciones. La elección de qué primos se revelan en cada ronda sí puede depender de la solución.

## 1. Enunciados

Sea $P$ el conjunto de primos de $(n^c,n]$. Una asignación elige una clase $a_p$ por primo y deja $U$ posiciones de $[1,n]$ sin cubrir. La masa de un grupo es la suma de los inversos de sus primos.

**Predicción.** Si $c=0.36$, $U\le10^{-5}n$ y $n$ es suficientemente grande, partiendo de **cualquier** grupo de masa al menos $0.022$ cuyas clases se conocen, basta un número absoluto de rondas para revelar todos los demás primos salvo un grupo de masa inferior a $0.022$. En cada ronda se ofrecen simultáneamente a cada primo $q$ aún desconocido las primeras

$$\min\{q,\lceil K\max(1,q^2/n)\rceil\} \tag{1}$$

clases en orden creciente de su número de puntos ya cubiertos, con desempate por representante no negativo. La constante $K$ es absoluta. Se revelan aquellos primos cuya clase correcta aparece en la lista, comunicando esa clase. Para cada $q$ las listas se calculan sin conocer las elecciones pendientes. El procedimiento requiere saber qué primos pueden revelarse y qué entradas elegir. Por tanto proporciona una restricción simultánea, no un algoritmo que encuentre una cobertura.

Vale también para cortes $c_n\to1/e$ y $U=o(n)$ reemplazando ambos $0.022$ por cualquier constante fija $r\in(0,1/2)$, con constantes dependientes de $r$. En tal régimen cualquier franja inicial de masa fija positiva, por pequeña que sea, da por este procedimiento listas que aciertan salvo en masa arbitrariamente pequeña. En (1) las listas pueden ser triviales para primos comparables a $n$, cuya masa es $o(1)$.

**Rareza.** Para el corte $0.36$ ponemos

$$\lambda=\log(25/9),\quad w=\lambda-1+10^{-5},\quad
r_0=\frac{\lambda-\sqrt{\lambda^2-4w}}2,\qquad
\alpha=e^{-r_0}=0.9785714558\ldots .$$

Entre las elecciones de clases de los primos $n^{0.97}<q\le n$, la proporción que permite **alguna** asignación del resto con $U\le10^{-5}n$ es

$$\boxed{\le\exp(-\Omega(n^\alpha)).} \tag{2}$$

También se puede reemplazar $0.97$ por cualquier exponente fijo en $[0.36,\alpha)$. Se alcanza la potencia indicada en el exponente sin pérdida $n^{o(1)}$. Este resultado por sí solo no da una cota superior para el supremo de cortes admisibles.

## 2. Déficit forzado por las clases reveladas

Sea $S\subset P$ el conjunto conocido, $A$ la unión de sus clases en $[1,n]$, $a=|A|/n$, $B=P\setminus S$ y $s,v$ las masas de $S,B$. Escribimos $W_S$ para el exceso de incidencias sobre la unión de $S$, y $W$ para el análogo de todo $P$. Sean

$$D_q(b)=a-\frac qn\sum_{1\le m\le n,\ m\equiv b\ (q)}1_A(m).$$

Su media sobre $b$ es cero. Se tiene $D_q\le1$ y $D_q\ge-2$. Cada incidencia de $B$ dentro de $A$ cuesta una unidad de $W-W_S$. Puesto que $a=s-W_S/n+O(1/\log n)$, resulta

$$\sum_{q\in B}\frac{D_q(a_q)}q
\ge sv-W/n+(1-v)W_S/n+O(1/\log n). \tag{3}$$

Los errores son uniformes por $\pi(n)\ll n/\log n$. Además $s+v=\lambda+O(1/\log n)$ y $W/n\le w+O(1/\log n)$, por Mertens para primos y el presupuesto de huecos. En el régimen límite se usan $\lambda=1$, $w=0$ y errores $o(1)$.

Fijamos $r=0.022$ o la constante elegida en el límite. Mientras $s,v\ge r$, se tiene $v\le1$ para $n$ grande, pues $\lambda-r<1$ en los dos casos. La función $v(\lambda-v)$ es cóncava, y (3) da una cota inferior $\gamma+o(1)$ con

$$\gamma=r(\lambda-r)-w>0.$$

En el primer caso $\gamma=0.0003310799\ldots$ y en el segundo $\gamma=r(1-r)$. El primer signo también se verifica con $1.02165<\lambda<1.02166$, por ejemplo por la serie $\log x=2\sum_{j\ge0}((x-1)/(x+1))^{2j+1}/(2j+1)$.

## 3. Gran criba con pesos para denominadores primos

Para $0<\eta<1/2$ y $n$ suficientemente grande en función de $\eta$ se cumple uniformemente para $A\subset[1,n]$

$$\sum_{q\le\sqrt n}\frac1q\sum_b D_q(b)^2+
\sum_{n^{1/2+\eta}<q\le n}\frac n{q^2}\frac1q\sum_b D_q(b)^2\ll \frac a\eta . \tag{4}$$

Ambas sumas recorren primos. La dificultad es evitar que el número de escalas diádicas multiplique la segunda cota. Para ello probamos que en todo arco de longitud $1/n$ la masa de las fracciones $j/q$ con $1\le j<q$ y pesos respectivamente $1$ y $n/q^2$ es $O(1/\eta)$. Para $q\le\sqrt n$ basta la separación $1/n$.

Para los denominadores mayores, sea $\theta$ el centro y tomemos representantes reales con $|q\theta-j|\le q/n$. Por Dirichlet elegimos $(b,r)=1$ con $1\le r\le\sqrt n$ y $|b-r\theta|\le2/\sqrt n$. Sea $\delta=b-r\theta$. En un bloque $Q<q\le2Q$ con $Q\ge n^{1/2+\eta}$, ponemos

$$H=Q^2/n,\qquad J=Q\max(|\delta|,r/n).$$

El entero $h=bq-rj$ es no nulo, ya que las dos fracciones reducidas tienen denominadores distintos. Es coprimo con $r$ pues $q>r$ es primo. Se cumple

$$|h|\le4J,\qquad |h-q\delta|\le 2rQ/n.$$

Para cada $h$ los $q$ están en una sola clase reducida módulo $r$, dentro de un intervalo de longitud a lo sumo $4rH/J$. En efecto si $|\delta|\le r/n$ se usa el bloque entero, y de lo contrario la segunda desigualdad. Como $J\le 2Q/\sqrt n$, se tiene $H/J\ge n^\eta/2$. La desigualdad de Brun–Titchmarsh para un intervalo de longitud $4rH/J$ da a lo sumo

$$\ll \frac{r}{\varphi(r)}\frac{H}{J\eta\log n}$$

primos de esa clase. Se puede ampliar el intervalo a esa longitud antes de aplicarla. El caso $r=1$ está incluido. Al multiplicar por $n/q^2\le1/H$ y sumar los bloques que pueden aportar a un $h$ fijo, la suma de $1/J$ es $O(1/|h|)$ por crecimiento geométrico. Finalmente

$$\sum_{1\le h\le 8\sqrt n,\ (h,r)=1}\frac1h
\le\prod_{\ell\le 8\sqrt n,\ \ell\nmid r}(1-1/\ell)^{-1}
\ll\log n\,\frac{\varphi(r)}r$$

por Mertens, donde $\ell$ recorre primos. Esto prueba la cota local también con ambos signos de $h$.

Para pasar a (4), ponemos $F(\theta)=n^{-1}\sum_{m\in A}e(m\theta)$. En una partición en $n$ arcos $I$ de longitud $1/n$,

$$\sum_I\sup_I|F|^2
\le n\int|F|^2+2\int|F F'|
\ll n\int |F|^2=a$$

por el teorema fundamental del cálculo, Cauchy y Parseval. Por ortogonalidad $q^{-1}\sum_b D_q(b)^2=\sum_{j=1}^{q-1}|F(j/q)|^2$. Basta aplicar la cota local de masas. En la última fórmula de estimación el signo $\ll$ permite una constante absoluta antes de $a$.

## 4. Prueba de la predicción

Tomemos $\eta$ tan pequeño que $\log(1+2\eta)<\gamma/8$. Eliminar de la suma de (3) los primos $\sqrt n<q\le n^{1/2+\eta}$ cuesta a lo sumo $\gamma/8+o(1)$, pues $D_q\le1$. En el resto, si la clase correcta queda fuera de (1) y tiene $D_q(a_q)>0$, al menos $K\max(1,q^2/n)$ clases tienen discrepancia de ese tamaño o mayor. Por (4) la suma sobre esos fallos de $D_q(a_q)^2/q$ es $O(1/(K\eta))$. Cauchy y $v\le1$ acotan su aportación positiva a (3) por $O(1/\sqrt{K\eta})$. Fijamos $K$ suficientemente grande para que esto sea menor que $\gamma/8$. En consecuencia las clases acertadas en una ronda tienen masa al menos $\gamma/2$ para $n$ grande. El razonamiento es uniforme en $S$ y por ello se aplica tras cada ampliación. Bastan $\lceil 4/\gamma\rceil$ rondas.

## 5. Prueba de rareza

Sea $D>0$ una constante grande y $y=e^{-D}n^\alpha$. Fijamos como semilla todos los primos admisibles hasta $y$, con clases arbitrarias. En una extensión con los huecos requeridos,

$$v=\log(\log n/\log y)+O(1/\log n)
=r_0+\frac{D}{\alpha\log n}+O(1/\log n)+O_D(1/\log^2 n).$$

Aquí y en (3) las constantes de $O(1/\log n)$ son independientes de $D$, porque $y\ge n^{0.97}$ para $n$ suficientemente grande según $D$. Por $r_0(\lambda-r_0)=w$ y $\lambda-2r_0>0$, existe una constante $c_1>0$ independiente de $D$ tal que, para $D$ fijo suficientemente grande y luego $n$ grande,

$$X:=\sum_{q>y}\frac{D_q(a_q)}q\ge c_1D/\log n,$$

con suma hasta $n$. Al elegir independientemente y uniformemente las clases de los $q>y$, las variables $D_q(a_q)$ están centradas. Para $\theta=(1-\alpha)y\log n/2$, Taylor con resto y $D_q(a_q)\le1$ dan

$$\log \mathbb E e^{\theta X}\le
\frac{\theta^2}2 e^{\theta/y}\sum_{q>y}\frac{\mathbb E D_q(a_q)^2}{q^2}
\ll \theta^2 e^{\theta/y}/n=o(y).$$

Se emplea (4) con $\eta=0.4$, y $y n^{(1-\alpha)/2}\log^2 n/n\to0$. Aquí también bastaría la gran criba por bloques diádicos con pérdida polilogarítmica. Por Markov la probabilidad para la semilla fija es a lo sumo

$$\exp\left(\left[-c_1 D(1-\alpha)/2+o(1)\right]y\right).$$

Hay a lo sumo $\exp(2y)$ semillas, por el teorema de los números primos. Elegimos $D$ para absorber ese coste. La condición resultante solo depende de las elecciones en $q>y$ y por tanto vale como condición necesaria para los grupos mayores indicados en (2), aunque las clases intermedias se adapten libremente. Como $y$ es un múltiplo fijo de $n^\alpha$, se obtiene (2).
