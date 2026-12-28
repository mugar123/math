# D · Qué parte de la elección simultánea es realmente necesaria

**B-381. Tercera sesión.** Base b99d929d7d7b7311aa58db19475d794e4d03b882, estado 179, prioridad 16 y catálogo inicial 372. Usamos [(L) de B-379](../../contactos_consecutivos/d/informe.md), [las listas de B-380](../../visitas_aritmeticas/listas.md) y [la identidad de B-196](../../choque_entre_bandas/informe.md). El §4 usa adicionalmente la [transferencia de A en esta sesión](../a/informe.md). Las dos condiciones aritméticas del §3 y del §4 siguen abiertas.

**Resultados.** Las columnas de coste individual tendente a cero son compatibles incluso si se toman todas juntas y la pérdida inicial es pequeña. Para (L), una vez que existe alguna selección barata de $T$, la saturación de las visitas se puede estudiar sin imponer ese coste al selector. Hay un criterio equivalente de extracción de masa. Para **bajar de $1/e$**, una prueba suficiente aún más simple usa el promedio explícito de cada lista. Solo requiere fijar las clases de $P$. Desaparece la búsqueda de combinaciones de $T$ y de $S$. La conclusión no es que el criterio se cumpla.

## 1. Sumar todas las opciones baratas

En $[1,n]$ con $n=5^j$, $P,T,S$ son los intervalos de primos de exponentes $(.368,.369]$, $(.490,.493]$ y el bloque $(n^{.4975},2n^{.4975}]$, respectivamente. Sean $d=D_P$, $t=D_T$, $s=D_S$ los números de clases incidentes. Denotamos las masas recíprocas por $a,b,\sigma$, dependientes de $n$. Tenemos $a\to\log(369/368)>0$, $b\to\log(493/490)>0$, $\sigma\sim(\log 2)/(.4975\log n)$. Escribimos $\mathbb E$ para la media sobre los $n$ enteros, $U=1_{d>0}$, $G=d-U$, $w_P=\mathbb E G$. Sea $X_{qz}=1_{x\equiv z\bmod q}$ y definamos
$$
 u_q(z)=q\,\mathbb E U X_{qz},\qquad
 M(P)=\sum_{q\in T}\frac1q\min_z u_q(z).
$$
Una selección de clases de $T$ tiene coste $\mathbb E U t\le W_{P\cup T}/n$. Las clases que minimizan por separado alcanzan $M(P)$.

Consideremos cualquier colección $J$ de columnas distintas de $T\cup S$, incluso varias de un primo, y pongamos
$$
 m_q=\#\{z:(q,z)\in J\},\quad \beta=\sum m_q/q,\quad y=\sum_{(q,z)\in J} X_{qz},
 \quad C=\mathbb E U y,\quad r=\beta/a .
$$
Con $U_y=1_{y>0}$, $g=y-U_y$, $h=\mathbb E UU_y$, $F=g+UU_y$, la identidad (1) de B-196 es algebraica y sigue valiendo aquí. En efecto $F=y$ cuando $U=1$ y $F=g$ fuera, por lo que $\mathbb E FG=\mathbb E dy-C$ y $\mathbb E F^2=\mathbb E y(y-1)-\mathbb E g+2C-h$. Por tanto
$$
 \mathbb E(F-rG)^2+\mathbb E g+r^2 w_P+h+\sum_q(m_q/q)^2
   =2(1+r)C+O(n^{-.005}\beta^2).                                    \tag{D1}
$$
Se ha usado $\mathbb E d(d-1)=a^2+O(n^{-.005})$, $\mathbb E dy=a\beta+O(n^{-.005}\beta)$ y $\mathbb E y(y-1)=\beta^2-\sum(m_q/q)^2+O(n^{-.005}\beta^2)$. El resto chino da un error de a lo sumo $1/n$ por pareja de columnas de primos distintos. Hay a lo sumo $2n^{.4975}\beta$ columnas en $J$. En un mismo primo las distintas son disjuntas.

En particular $M(P)=o(1)$ equivale a que exista una elección de $T$ con $W_{P\cup T}/n=o(1)$, pues para una clase por primo $r=b/a$ queda separado de cero y de infinito, y la pérdida normalizada es $w_P+\mathbb E g+h$. No hace falta pedir $w_P=o(1)$ además de $M(P)=o(1)$.

Supongamos $w_P=o(1)$ y tomemos **todas** las columnas con $u_q(z)\le\eta_n\to0$. Entonces $\beta=O(1)$. Para verlo, $\mathbb E Gy=(a+o(1))\beta$ por $C\le\eta_n\beta$. Además $\mathbb E y=(1+o(1))\beta$, $\mathbb E G^2\le a^2+o(1)$ y $\operatorname{Var}y\le(1+o(1))\beta+O(n^{-.005}\beta^2)$. Cauchy aplicado a la covarianza da la cota, absorbiendo el error cuadrático. Así (D1) implica
$$
 \mathbb E(d+y-1)_+=o(1),\qquad
 \sum_q(m_q/q)^2=o(1),\qquad \mathbb E(F-rG)^2=o(1).
$$
Esto incluye cualquier subcolección por monotonía de la pérdida en la primera conclusión y por aplicación directa de (D1) en las demás. Completar etiquetas de masa recíproca $o(1)$ con una clase cualquiera por etiqueta añade $o(1)$ a la pérdida normalizada. Las listas de B-380 con umbral constante no se han supuesto de coste tendente a cero. La compatibilidad anterior se refiere al refinamiento por $u_q$ y no controla aún la escala $\sigma$.

## 2. Diluir una selección

Fijadas las clases de $P,S$, sea $\mu(x)=d(x)s(x)/V$ con $V=\sum ds=(1+o(1))na\sigma$. El resto chino da este equivalente uniformemente. Negar (L) equivale por diagonalización a encontrar una sucesión $n=5^j\to\infty$ con $W_{P\cup T}/n\to0$ y $t\to\infty$ en probabilidad para $\mu$. Basta elegir los parámetros $K=i,\tau=c_0=1/i$ para extraerla. Para la implicación recíproca basta recordar $V\asymp n/\log n$.

**Separación.** En esta caracterización se puede sustituir la condición sobre $W$ por $M(P)\to0$ y permitir para la saturación $t\to\infty$ una selección de $T$ totalmente libre, aunque sea cara. En efecto, sea $H\to\infty$ suficientemente lento para que $\mu(t<H)=o(1)$. Conservar cada clase de la selección libre independientemente con probabilidad $H^{-1/2}$ y completar las demás con las de coste mínimo. La masa recíproca esperada de los primos conservados es $b/\sqrt H$. En cada sitio con $t\ge H$ el grado conservado tiene media al menos $\sqrt H$ y varianza a lo sumo su media. La probabilidad de que sea inferior a $\sqrt H/2$ es a lo sumo $4/\sqrt H$. La esperanza de la suma de la masa recíproca conservada y la masa $\mu$ de sitios con grado nuevo inferior a $\sqrt H/2$ tiende a cero. Existe una realización con ambas cantidades tendiendo a cero. Cambiar respecto a la selección barata las columnas de masa $o(1)$ cuesta $o(1)$ en pérdida normalizada. Esto demuestra la separación.

El argumento no conserva necesariamente las listas de la selección libre. Explica por qué ignorar directamente una masa recíproca pequeña puede ser peligroso en (L). Un conjunto de ese tamaño bastaría para mantener la saturación si alguna selección la consiguiera.

## 3. Criterio equivalente a (L) sin elegir clases en la hipótesis del test

Para $0\le f\le1$ definimos
$$
 \mathcal C(f)=\sum_{q\in T}\max_z\sum_x\mu(x) f(x) X_{qz}(x).
$$
**(L) equivale** a que existan $\delta,c>0$ y $B<\infty$ tales que, para todas las potencias de cinco suficientemente grandes y toda elección de $P,S$ con $M(P)\le\delta$, haya un conjunto $E$ con
$$
 \mu(E)\ge c,\qquad \mathcal C(1_E)\le B.                                \tag{D2}
$$
La segunda desigualdad implica $\mu(t\le K)\ge c-B/(K+1)$ para cualquier elección de $T$. Elegir $K\ge2$ con $B/(K+1)\le c/2$ y recordar el equivalente de $V$ demuestra (L).

Para el otro sentido usemos $H_0=0$ y $H_j=\sum_{i=1}^j 1/i$. Existe una elección con grado $t_*$ que maximiza $\sum_x\mu(x)H_{t_*(x)}$ por finitud. Basta un máximo respecto a los cambios de una columna. Se tiene
$$
 \mathcal C\left(\frac1{1+t_*}\right)\le \mu(t_*>0)\le1 .                 \tag{D3}
$$
En efecto, si el indicador actual de una columna es $A$ y el alternativo es $B'$, punto a punto, escribiendo $j=t_*(x)$ y usando $0/0=0$,
$$
 B'/(j+1)-A/j \ \le\ H_{j-A+B'}-H_j .
$$
Hay igualdad si $A\ne B'$ o ambos valen cero. El máximo local da la desigualdad entre las integrales de los dos términos del lado izquierdo. Para cada primo escoger el mejor $B'$ para la medida $\mu/(1+t_*)$ y sumar. Las retiradas suman $1_{t_*>0}$. Este paso se ha [verificado en Lean](lean.md) hasta la cota por la masa total.

Sea $R=\sum_x\mu(x)/(1+t_*(x))$. Si (L) vale, hay constantes $\delta,r_0>0$ con $R\ge r_0$ para toda elección bajo $M(P)\le\delta$ y todo $n$ del rango suficientemente grande. De lo contrario habría por diagonalización $M(P)\to0$ y $R\to0$, luego $t_*\to\infty$ en probabilidad, contradiciendo el §2. Tomar $E=\{1/(1+t_*)\ge r_0/2\}$ da (D2) con $c=r_0/2$ y $B=2/r_0$ por (D3).

La cota (D3) vale también con listas de opciones fijadas por primo si se maximiza y se compara dentro de las mismas listas. En (D2) se usan todos los residuos, pues restringirlos sin controlar las omisiones cambiaría la prueba.

## 4. Un criterio intermedio que solo tiene como entrada las clases de P

Usemos la versión determinista de las listas de B-380. Fijada la entrada $P$ completa, para $q\in T$ sean
$$
 h_q(z)=\frac{q}{na}\sum_{x\equiv z\bmod q} d(x)1_{d(x)\le3},
 \qquad L_q=\{z:h_q(z)\le .05\}.
$$
El mismo argumento sirve para cualquier lista entre los niveles $.025$ y $.1$ en el sentido de inclusión, como las muestreadas con éxito en B-380. Si $M(P)=o(1)$, se tiene $w_P=o(1)$ y $\sum |L_q|/q=O(1)$ por [el presupuesto de B-380](../../visitas_aritmeticas/listas.md). En efecto, el coste $u_q$ en una columna listada es a lo sumo $.1a+(a+o(1))/4$ separando los grados hasta tres del resto. Se aplica el argumento de covarianza del §1 con $.65a$ en lugar de $a$ en la cota inferior. Si las clases auténticas satisfacen $W_{P\cup T}/n=o(1)$, las etiquetas cuya clase queda fuera tienen masa recíproca $o(1)$ por $\mathbb E d1_{d\le3}t\le3W_{P\cup T}/n$.

Formamos el promedio de los indicadores dentro de cada lista y luego sumamos
$$
 m(x)=\sum_{\substack{q\in T\\ |L_q|>0}}\frac{1_{x\bmod q\in L_q}}{|L_q|}.
$$
No se elige ninguna de las opciones. Definimos el número no negativo
$$
 \mathcal D_n(P)= M(P)+\frac{1}{na\sigma}
       \sum_{r\in S}\min_{z\bmod r}\sum_{x\equiv z\bmod r}\frac{d(x)}{1+m(x)}.
                                                                            \tag{D4}
$$
Todos los sumatorios sobre posiciones se restringen a $[1,n]$. Cada mínimo es individual. El segundo término es, salvo un factor $1+o(1)$ uniforme, el mínimo de $\int (1+m)^{-1}d\mu$ al elegir las clases de $S$. En efecto el mínimo del numerador se separa por $r$ y $V/(na\sigma)=1+o(1)$ uniformemente.

**Dos implicaciones.** Para las listas deterministas definidas arriba,
$$
 \boxed{ \quad (L)\quad\Longrightarrow\quad
 \liminf_{j\to\infty}\ \min_{P}\mathcal D_{5^j}(P)>0
 \quad\Longrightarrow\quad \limsup_N\varepsilon_N<1/e .\quad}                \tag{D5}
$$
Aquí $\min_P$ recorre los vectores de clases de la primera familia. No se afirma ninguna de las dos recíprocas.

**Primera flecha.** Si el límite inferior fuese cero, en una sucesión tendríamos $M(P)\to0$ y, tomando los mínimos de $S$, $m\to\infty$ en probabilidad para $\mu$. Sortear una clase uniforme e independiente en cada lista no vacía, omitiendo las vacías por ahora. En un sitio $x$ el grado resultante $Z$ tiene media $m(x)$ y varianza a lo sumo $m(x)$. Por tanto $\Pr(Z<m(x)/2)\le4/m(x)$ cuando $m(x)>0$. Integrando y tomando un umbral que crezca suficientemente despacio, hay selecciones de grado divergente en probabilidad para $\mu$. Se pueden completar las listas vacías arbitrariamente. El §2 permite reparar la pérdida, lo que contradice (L). Esta flecha no necesita la transferencia de A ni la cota de tamaños.

**Segunda flecha.** Si el límite superior fuera $1/e$ (la capacidad da la desigualdad débil), por [A](../a/informe.md) se extraen ventanas y clases auténticas con $W_{P\cup T}/n\to0$, $t\to\infty$ en probabilidad para $\mu$ y la siguiente propiedad. Elegir un sitio según $\mu$ y después un testigo uniforme entre los $t$ de ese sitio, o un símbolo vacío si $t=0$. Para cualquier subconjunto $J$ de etiquetas de $T$, incluso dependiente de todos los datos, la probabilidad de hallar una de $J$ es
$$
 \frac1b\sum_{q\in J}\frac1q+o(1)
$$
uniformemente en $J$. En efecto la ley transferida de $T,S$ tiene esa marginal con error $o(1)$ por el resto chino. Esta conclusión se aplica solo a las ventanas extraídas. No se presupone para una negación general de (L).

Fijemos $H\ge1$. Las etiquetas omitidas junto con aquellas cuyas listas tienen más de $H$ opciones forman un conjunto $J$ de masa recíproca $o(1)+O(1/H)$ por el presupuesto. Sea $t_J$ su grado auténtico. Por la propiedad anterior,
$$
 \mu(t>0,\ t_J>t/2)\le 2\int_{t>0}\frac{t_J}{t}\,d\mu
                          \le O(1/H)+o(1).
$$
Donde $t>0$ y $t_J\le t/2$ se tiene $m\ge t/(2H)$. Para cualquier $K$ fijo resulta
$$
 \mu(m\le K)\le\mu(t\le 2HK)+O(1/H)+o(1).
$$
Pasar primero al límite superior para $H$ fijo y después hacer $H\to\infty$ prueba $m\to\infty$ en probabilidad. El segundo término de (D4) tiende a cero probando las clases auténticas de $S$. También $M(P)\to0$. Esto contradice la hipótesis central de (D5).

**Alcance de la aleatoriedad.** En esas ventanas, en vez de localizar una combinación especial de $T$, una selección uniforme independiente en las listas no vacías ya daría grado divergente en masa, en probabilidad sobre la selección. Lo mismo vale si se añaden representantes en las listas vacías. La reparación del §2 sí puede salir de las listas.

## 5. Qué queda

Para avanzar por (D4) se necesita una cota inferior aritmética que fuerce muchos cruces con $m$ acotado o haga caro $M(P)$. Un presupuesto sobre los tamaños de las listas no controla dónde se concentran los aciertos. Si solo se impone el recuento por parejas se obtiene la media de $m$ a lo largo de cada clase de $S$, sin el factor $d$. No se obtiene la media de $d/(1+m)$ que hace falta aquí. El [control racional](control.py) ensaya las identidades y los límites de los pasos finitos, sin abordar ese problema asintótico.
