# B-189 · Cuántas ternas debe admitir una muestra de primos

Orquestador, 26 de diciembre de 2026. Argumento de autor para revisión. Base `e5e09246d65bb99079c950c73da8b4a81b553b43`, copia `d07c9371e1881d846e38a72b9b0e9d118683b497`, versiones 29/6/49. Parto de [B-176 §§1, 4 y 5](../listas_intervalo/informe.md), de los [límites de B-166](../poisson_minimo/alcance.md) y de [B-182 §6](../../reviews/separadas/informe.md) con el [alcance de B-186](../../reviews/grados/alcance.md).

## 1. Objetivo y resultado

¿Bastaría probar un límite en **algunas** muestras muy dispersas, sin cubrir simultáneamente todas las subfamilias de la banda? Hay dos dificultades. El tamaño de la muestra debe permitir que las ternas sigan siendo detectables. Además, una sola clase puede cambiar muchos registros, de modo que no se puede invocar una ley de los grandes números sin controlar esa influencia.

Fijo
$$
 1/e<u<v<1/2,\qquad P=\{p\text{ primo}:n^u<p\le n^v\},
 \qquad s=\log(v/u),\quad Q=n^v,\quad \ell=\log n ,
$$
$$
 \tau=(1-v)/2,\qquad a=v-\tau=(3v-1)/2,\qquad
 \beta=n^{-\tau},\quad m=n\beta^3=n^a=Q\beta,\quad n\beta^2=Q.
$$
Los extremos de la banda y todas las constantes de los enunciados se fijan antes de pasar al límite. Formo $C$ eligiendo cada primo de $P$ con probabilidad $\beta$, independientemente. Escribo $s_A=\sum_{p\in A}1/p$, $D_A(x)$ para el número de aciertos de una clase por primo de $A$ y $w_*=w_*(n)$ para el mínimo de $\sum_{x\le n}(D_P(x)-1)_+/n$ entre las elecciones libres de toda la banda. Los enteros de los recuentos están en $I=\{1,\ldots,n\}$.

Para $\kappa>0$ fijo pongo
$$
 U_p=\kappa s Q/p,\qquad
 c_\kappa=\max_{j\in\mathbb Z,\ j\ge2}j\left(\kappa-\frac{j-2}2\right)_+ .
$$
En particular $c_1=2$ y $c_{5/2}=6$. Una elección en la muestra consiste en **una clase por primo**, y un conjunto de posiciones llamadas registros, que cumplen simultáneamente

* cada registro tiene exactamente tres aciertos. Se etiqueta por la terna correspondiente,
* cada pareja de etiquetas se usa a lo sumo una vez y cada producto de dos primos que figuren en un mismo registro supera $n^{1-\tau}\ell$,
* el número de registros que usan $p$ es a lo sumo $U_p$.

Sea $J(C)$ el máximo de registros en una **parte** cualquiera de $C$ con esas reglas. En §5 se puede exigir que se usen todos los primos de $C$. Para $x_0=(1-\tau-2u)_+/u$ pongo
$$
 b_0=\frac{x_0^2}4-\frac{x_0^3}6+\frac{x_0^4}8 .
$$
Cuando $2u\ge 1-\tau$ se tiene $b_0=0$ y el corte sobre los productos cuesta $o(1)$ en la escala final.

**Teorema.** Para cada $\epsilon>0$ fijo hay $c>0$ tal que, para $n$ suficientemente grande,
$$
 \mathbb P\!\left(
  \frac{3J(C)}{m}<\kappa s^2 - c_\kappa w_* - 6\kappa b_0-\epsilon
 \right)\le \exp(-c\,n^{u-\tau}).                                           \tag{1}
$$
Se puede mantener (1) si, después de ver $C$, se permiten las exclusiones descritas en §4. En particular, si para todo $n$ grande, con probabilidad al menos $\exp(-o(n^{u-\tau}))$, se tiene $J(C)\le (K+o(1))m$ para alguna constante $K$ con los errores deterministas, entonces
$$
 \liminf_n w_*\ \ge\ \frac{\kappa s^2-6\kappa b_0-3K}{c_\kappa}.              \tag{2}
$$
Basta que la probabilidad sea positiva y separada de cero, o incluso inversamente polinómica. Una cota inferior positiva $w_0$ da $\limsup\varepsilon_n\le \exp(-1-w_0)$ por la capacidad de la banda completa, como se detalla en §6.

**Lectura del caso $b_0=0$.** Si $w_*\to0$, para cada $\kappa$ fijo se llega asintóticamente al máximo permitido por la suma de las cotas por primo. En efecto $3J(C)\le\sum_{p\in C}U_p=\kappa s Q s_C=(\kappa s^2+o_{\mathbb P}(1))m$. Bastaría, pues, una fracción fija de déficit en esas cotas para **algún** valor fijo de $\kappa$ en una fracción positiva de muestras. El muestreo es sobre los primos. Las clases se eligen adversarialmente después de conocer la muestra.

* En $(0{,}368,0{,}3681]$ se tiene $a=0{,}05215$. El tamaño medio de $C$ es de orden $n^{0{,}05215}/\log n$. Se permiten fuertes restricciones aritméticas en estas muestras, como se precisa en §5.
* En $(0{,}37,0{,}495]$ resulta $a=0{,}2425$. Con $\kappa=5/2$ bastaría $K=1/38$ en (2) para bajar de $0{,}36$. En esta aplicación hay descuento por los productos pequeños.

**Estado.** No he probado el déficit ni el tope con $K=1/38$. La conclusión principal es una condición necesaria con alta probabilidad y una nueva vía suficiente. Sigue abierta la mejora incondicional del exponente.

## 2. Construir los registros antes de la selección de clases

Fijo una elección libre minimizante en $P$ y escribo $d=D_P(y)$ en cada $y$. Dos primos distintos $p,q$ tienen $n/(pq)+O(1)$ aciertos comunes, y los aciertos comunes de una misma terna están en una sola posición, pues $3u>1$. Como en [B-176 §1](../listas_intervalo/informe.md), $N=|P|\ll Q/\ell$ y $s_P=s+o(1)$ por Chebyshev y Mertens. En particular
$$
 \sum_{y\in I}d(d-1)=n s^2+o(n),\qquad
 \sum_{y\in X_p}(d-1)=\frac np(s_P-1/p)+O(N)
                 \le (s+o(1))n/p                                             \tag{3}
$$
uniformemente, donde $X_p$ es la clase elegida en $p$.

En cada posición de grado $d\ge3$ doy a **toda** terna incidente peso
$$
 g_d=\min(1,2\kappa/(d-2)).
$$
El peso de las ternas que contienen un acierto fijado allí es $(d-1)\min((d-2)/2,\kappa)$. Por la definición de $c_\kappa$ se tiene
$$
 3\binom d3 g_d\ge \kappa d(d-1)-c_\kappa(d-1)_+ .                          \tag{4}
$$
La expresión izquierda se define como cero para $d<3$. En $d=2$ es importante que $c_\kappa\ge2\kappa$. La suma de los pesos de las ternas incidentes a $p$ sobre todo el intervalo es a lo sumo $(\kappa s+o(1))n/p$. La suma en una pareja fija está acotada por $2\kappa(n/(pq)+1)$.

### 2.1. Recortes previos

Pongo $H=\lfloor n/\ell\rfloor$. Conservo solo las posiciones $H<y\le n-2H$, a coste $O_\kappa(H+N^2)=o(n)$ en el peso por el recuento de parejas de los extremos. Excluyo también las posiciones con $d\ge n^\rho$ para un $\rho$ fijo tal que $v/2<\rho<\tau$. Existe porque $v<1/2$. Basta el argumento elemental de [B-182 §1](../../reviews/separadas/informe.md). Para dar los detalles, si hay $M$ de esas posiciones y $V$ incidencias en ellas, dos posiciones distintas comparten a lo sumo dos primos, de modo que
$$
 V^2\le N(V+2M^2),\qquad M\le V/n^\rho.
$$
La primera desigualdad aplica Cauchy a los números de incidencias por primo. Por $2N/n^{2\rho}=o(1)$ queda $V\le 2N$ para $n$ grande. El coste en la suma de los cuadrados de los grados es a lo sumo $NV=o(n)$.

Excluyo las ternas que contienen una pareja $p<q$ con $pq\le n^{1-\tau}\ell$. El coste en peso es a lo sumo
$$
 2\kappa\sum_{\substack{p<q\\pq\le n^{1-\tau}\ell}}
 \left(\frac n{pq}+1\right)\le (2\kappa b_0+o(1))n .
$$
En efecto los unos cuestan $O(N^2)=o(n)$. Para los recíprocos se pasa al límite en los exponentes por sumas sobre rectángulos y Mertens, acotando el borde entre dos bandas de ancho fijo y dejando luego dicho ancho tender a cero. La suma de la diagonal es $o(1)$. Si $R=(1-\tau-2u)_+$, la mitad de la integral sobre toda la zona simétrica se acota por
$$
 \frac12\int_0^R\int_0^{R-h}\frac{dk\,dh}{(u+h)(u+k)}
 \le\frac12\int_0^R\frac{R-h}{u(u+h)}\,dh
 \ \le\ \frac{R^2}{4u^2}.                                                   \tag{5a}
$$
Para obtener el $b_0$ ligeramente más pequeño que se usa en (1) usamos la estimación simétrica
$$
 (u+h)(u+k)\ge u(u+h+k),\qquad
 \frac12\int_0^R\frac{r}{u(u+r)}\,dr
    =\frac{x_0-\log(1+x_0)}2\le b_0 .                                       \tag{5b}
$$
La serie alternada se aplica con $0\le x_0<1$. Es la cuenta de [B-182 §6.2](../../reviews/separadas/informe.md) con el nuevo umbral. No se cuenta una posición perdida como una sola terna si allí había más ternas incidentes.

Si $\mathcal T$ denota el conjunto de ternas no excluidas y $g_e$ sus pesos, de (3) y (4) resulta
$$
 3\sum_{e\in\mathcal T}g_e
 \ge \big(\kappa s^2-c_\kappa w_*-6\kappa b_0-o(1)\big)n.                    \tag{6}
$$

### 2.2. Muestreo y cota por etiqueta

Además de sortear $C$, marco cada terna $e$ de $\mathcal T$ con probabilidad $g_e$, usando monedas independientes entre sí y de la muestra. Retengo inicialmente las ternas marcadas que tienen sus tres primos en $C$. Su número esperado es $\beta^3\sum g_e$. Los casos en que se use una terna se refieren a sus testigos en la elección inicial.

Condicionando en que una terna dada se retiene inicialmente, un cuarto acierto en su posición sobrevive con probabilidad a lo sumo $\beta n^\rho=o(1)$. Fijada una de sus parejas, la esperanza condicional del número de otras ternas retenidas que la contienen es a lo sumo
$$
 2\kappa\beta\left(\frac n{pq}+1\right)\le 2\kappa(\ell^{-1}+\beta).
$$
Las demás ternas tienen tercer primo distinto y la selección respeta el recorte de los productos. Quito todos los registros que fallen alguna de las dos pruebas. El coste esperado es $o(m)$ por (3) y la cota superior por etiqueta.

Ahora controlo lo que costará imponer $U_p$. Sea $Z_p$ el grado de $p$ **antes** de las dos últimas supresiones, contando solo las ternas inicialmente retenidas. Condicionalmente en $p\in C$ la media es
$$
 \mu_p=\beta^2\sum_{e\ni p}g_e\le(\kappa s+o(1))Q/p.
$$
Para la varianza, dos ternas incidentes a $p$ con los otros primos disjuntos son condicionalmente independientes. Dos distintas que comparten $p,q$ tienen covarianza a lo sumo $\beta^3 g_e g_f$. Poniendo $l_{pq}=\sum_{e\supset\{p,q\}}g_e$ resultan
$$
 \mathrm{Var}(Z_p\mid p\in C)
 \le\mu_p+\beta^3\sum_{q\ne p} l_{pq}^2
 \le (1+o(1))\mu_p.                                                       \tag{7}
$$
En la última cuenta se usa $\beta\max_q l_{pq}=o(1)$ por el recorte y $\sum_q l_{pq}=2\mu_p/\beta^2$. No hace falta concentración relativa en el extremo $p\asymp Q$.

Cuando un primo excede su capacidad se quitan las ternas necesarias para bajar a $\lfloor U_p\rfloor$. La cantidad perdida se acota en esperanza por
$$
 \begin{aligned}
 \sum_{p\in P}\beta\,\mathbb E[(Z_p-\lfloor U_p\rfloor)_+\mid p\in C]
 &\le \beta\sum_{p\in P}\left((\mu_p-U_p)_++1+O(\sqrt{\mu_p})\right)\\
 &\le o(m)+O(\beta N)+O\!\left(\sqrt{\beta N\cdot\beta\sum_p\mu_p}\right)
 =o(m).                                                                    \tag{8}
 \end{aligned}
$$
Se usan $\beta N=O(m/\ell)$, $\beta\sum_p\mu_p=O(m)$ y la uniformidad del $o(1)$ de la media. Este es el paso que permite alcanzar la densidad crítica sin perder los términos de la cota. Borrar un registro no borra ninguna clase.

## 3. Probabilidad de fallo exponencialmente pequeña

Con las clases iniciales fijas defino $F(C)$ como el máximo de registros en alguna parte $A\subseteq C$, con esas clases, las tres reglas del §1 y posiciones $H<y\le n-2H$. Todos los registros del §2 satisfacen esas reglas con $A=C$. Por tanto
$$
 3\,\mathbb E F(C)/m\ge \kappa s^2-c_\kappa w_*-6\kappa b_0-o(1).             \tag{9}
$$
No se requiere que el máximo se obtenga mediante el algoritmo de marcado. Las marcas son solo un modo de minorar su esperanza.

Para $p\notin C$, el incremento $F(C\cup\{p\})-F(C)$ está en $[0,U_p]$. En efecto es posible no usar el nuevo primo. En sentido contrario se elimina ese primo de la parte elegida y se quitan los registros incidentes. Los demás registros siguen teniendo exactamente tres aciertos. La cota superior de grado se conserva. Imponer un grado mínimo en este paso sin otras modificaciones sería incorrecto.

Revelo las monedas de los primos en un orden fijo. Los incrementos de la esperanza condicional del máximo son $(I_p-\beta)\Delta_p$, donde $I_p$ indica $p\in C$ y $\Delta_p\in[0,U_p]$ es la diferencia entre las dos esperanzas para los posibles valores de $I_p$, dada la historia. Para $0\le\lambda\max U_p\le1$ uso $\exp(x)\le 1+x+x^2$ en $[-1,1]$ y la media condicional cero. Por iteración y la desigualdad de Markov,
$$
 \mathbb P(F\le \mathbb E F-r)
 \le\exp\left(-\lambda r+\lambda^2\beta\sum_p U_p^2\right).                 \tag{10}
$$
Se tiene $\max U_p\le\kappa s Q n^{-u}$, $\beta\sum U_p^2\le(\kappa s)^2 m Q n^{-u}s_P$. Con $r=\delta m$ para $\delta>0$ fijo y $\lambda=c' n^u/Q$ para $c'>0$ suficientemente pequeño, el exponente es a lo sumo $-c n^{u-\tau}$. Esto demuestra (1) porque $J(C)\ge F(C)$. El mismo cálculo con incrementos de ambos signos y coeficientes $Q/p$ da, para cada $\delta>0$,
$$
 \mathbb P\big(|s_C/\beta-s|>\delta\big)\le 2\exp(-c_\delta n^{u-\tau})      \tag{11}
$$
para $n$ grande, usando $s_P=s+o(1)$.

La estimación sirve para un perfil fijo por tamaño, elegido **antes** de conocer $C$. Al elegir un minimizante por tamaño, basta ese perfil para obtener el lado derecho de (9). No se ha tomado una unión sobre los perfiles. En cambio la cota superior que se querría probar debe controlar el máximo sobre todas las clases de la muestra elegida.

## 4. Exclusiones que pueden depender de la muestra

Se puede dar más información al que intenta impedir registros. Dado $C$ elige para cada $\varnothing\ne T\subseteq C$ un conjunto de tuplas prohibidas $\mathcal F_T\subseteq\prod_{p\in T}\mathbb Z/p\mathbb Z$. Puede dejarlas todas vacías. Impongo el coste
$$
 B_C=\sum_{\varnothing\ne T\subseteq C}
 \frac{|\mathcal F_T|}{\max T}\left(\frac1{\prod_{p\in T}p}+\frac1H\right)
 \le \eta_n\beta,\qquad \eta_n\to0                                          \tag{12}
$$
con sucesión determinista no negativa. Además, por cada terna $e$ se pueden vetar hasta $\eta_n H$ posiciones de $I$, independientemente de lo vetado en las demás ternas. Para contar, se debe elegir una parte $A\subseteq C$, evitar las prohibiciones para todo $T\subseteq A$ y no usar posiciones vetadas para su terna. Las listas de prohibiciones se fijan **antes** de la respuesta en clases de la parte que se elija. (1) y (2) siguen valiendo para el **mínimo** sobre todo este tipo de exclusiones del máximo de registros permitidos.

Para probarlo parto de la elección que realiza $F(C)$, junto con sus registros. Traslado todas las clases por un entero $j$ uniforme en $\{0,\ldots,H-1\}$. Cada registro en $y$ sigue siendo de grado exactamente tres en $y+j\in I$. Para cada tupla prohibida la condición de encontrarla al trasladar es una sola congruencia de $j$ módulo el producto de los primos de $T$. La probabilidad es a lo sumo $1/\prod_{p\in T}p+1/H$. Si se encuentra una prohibición, elimino de la parte el primo mayor de esa tupla y quito sus registros. La regla depende solo de los residuos de esa tupla y sigue siendo válida al borrar otros primos. El coste esperado total de las eliminaciones es a lo sumo
$$
 \kappa s Q B_C\le\kappa s\,\eta_n m .
$$
Se quitan también los registros cuya posición trasladada esté vetada. El coste esperado de este segundo paso es $\le\eta_n F(C)$. En consecuencia el nuevo máximo es al menos $(1-\eta_n)F(C)-\kappa s\eta_n m$ **para cada** familia de exclusiones. Vale para el mínimo. La estimación probabilística resulta de (9)–(10) sin pagar por el número de familias. Si se permite un presupuesto constante $\eta_n=\eta<1$, queda la misma cota determinista, con su descuento explícito.

En particular, en las muestras con $s_C\le 2s\beta$, se permiten menús que supriman una proporción $o(1)$ de los residuos en cada primo. También se permiten restricciones entre pares de coordenadas. Por ejemplo, se pueden fijar rotaciones y, en cada lista reducida de coordenadas de $0$ a $p-1$, exigir diferencias de tamaño al menos $n^\gamma$ entre las coordenadas de los primos elegidos, con $0<\gamma<u-a$. Para $p<q$ se vetan a lo sumo $p(2n^\gamma+1)$ pares, pues la rotación es biyectiva. Como $p q/H=o(1)$, el coste es
$$
 O\!\left(\sum_{q\in C}\frac1q\,|C|n^{\gamma-u}\right)
 = O\big(\beta\, n^{a+\gamma-u}\big)=o(\beta).
$$
Se usa $|C|\le Q s_C=O(m)$. No se pierde probabilidad significativa en la restricción de masa por (11).

## 5. Qué se puede pedir sin cambiar la prueba

### 5.1. Asignar una clase en todos los primos y normalizar por el tamaño de la muestra

Si no hay exclusiones, en una muestra con $s_C\le 2s\beta$ el máximo de §1 se alcanza usando **todos** los primos de $C$. De hecho, tras fijar los registros en la parte óptima, hay $O(m)$ posiciones que se deben proteger. Al añadir un primo falta evitar como máximo una clase por posición. Esto es posible porque $m=o(n^u)$. Con las exclusiones de clases de densidad $o(1)$ y las diferencias mínimas $\ge n^\gamma$ del último párrafo de §4 también funciona. Se excluyen a lo sumo $o(p)+O(m n^\gamma)=o(p)$ clases más por primo. El argumento requiere esta cota para cada elección previa sobre las restantes coordenadas. No se afirma la posibilidad de completar con prohibiciones generales (12). El coste de las muestras con exceso de masa está en (11).

Por el teorema de los números primos $\mathbb E |C|\sim m/(v\ell)$. Como $|C|$ es binomial, las desviaciones de proporción fija tienen probabilidad $\le 2\exp(-c m/\ell)$, por la misma prueba de (10) con incrementos unitarios. Esta probabilidad es $\exp(-\omega(n^{u-\tau}))$ por $v>u$. En particular es equivalente en (2) pedir el tope con $(K+o(1))m$ o con $(K+o(1))v|C|\log n$ en el sentido de poder ajustar los $o(1)$ deterministas. Para justificar el ajuste, la desviación relativa $1/\log n$ ya falla con probabilidad $\le2\exp(-c m/\log^3 n)$ y el teorema de los números primos da un error relativo determinista que tiende a cero.

Si se quiere una muestra de cardinal determinista, se puede condicionar en que tenga el entero inferior a su media. Esa probabilidad es $\gg(\mathbb E |C|)^{-1/2}$, por Stirling para la binomial con media y media del complemento tendiendo a infinito. También se ve sin Stirling. Chebyshev da una ventana de $O(\sqrt{\mathbb E|C|})$ enteros con probabilidad al menos $3/4$. La moda se obtiene por el cociente de dos masas consecutivas, dista como máximo una unidad del entero inferior a la media y ese cociente tiende a uno en los dos enteros. Condicionalmente se tiene la ley uniforme sobre todos los subconjuntos de ese cardinal. La cota de probabilidad en (1) se mantiene cambiando $c$. No se condiciona en las clases.

### 5.2. Forzar grado mínimo y limitar el déficit

Cuando $b_0=0$ y $w_*=o(1)$, sea $\kappa$ fijo cualquiera. Con probabilidad tendente a uno hay una realización en toda la muestra tal que
$$
 \sum_{p\in C}(U_p-d_p)=o(m),\qquad 0\le d_p\le U_p,                       \tag{13}
$$
donde $d_p$ es el número de registros incidentes, por (1) y (11). En particular para cada $\theta>0$ fijo la masa de los primos con $d_p<(1-\theta)U_p$ es $o(\beta)$. Esta es una afirmación sobre masa recíproca. No implica que solo fallen $o(|C|)$ primos.

Se puede reducir a una parte de masa $(s+o(1))\beta$ donde **todos** los grados sean al menos $c_0 U_p$ para cualquier $0<c_0<1/3$ fijo. Quito sucesivamente un primo que falle y todos sus registros. Al suprimirlo, la suma del déficit de la parte actual disminuye en $U_p-3d_p>(1-3c_0)U_p$. Por tanto la suma de las capacidades de los primos quitados es $o(m)$. Queda la misma conclusión con todas las posiciones de grado tres y todas las cotas por pareja. Una supresión no puede aumentar el grado de otro primo en los registros. La regla de eliminación se aplica a los registros, sin añadir nuevos si pasan a tener grado tres otras posiciones.

Incluso se puede exigir $d_p\to\infty$ uniformemente en la parte de masa casi completa. Primero quito todos los primos $p>Q/f(n)$ donde $f(n)\to\infty$ y $\log f(n)=o(\ell)$. Su masa esperada en $C$ es $o(\beta)$ por Mertens entre potencias fijas, acotando el tramo superior por $(n^{v-\delta},n^v]$ para cada $\delta>0$. Por Markov la masa es $o_{\mathbb P}(\beta)$ y la eliminación aumenta el déficit a lo sumo en dos veces la suma de las capacidades eliminadas. Aplico después la poda anterior. Cada primo restante tiene al menos $c_0\kappa s f(n)$ registros. Así se puede imponer por ejemplo una potencia arbitraria fija de $\log n$ en el mínimo sin variar el exponente de la muestra. Estas últimas consecuencias cualitativas son con probabilidad tendente a uno bajo $w_*\to0$. La cota de (1) se invocó sobre la selección anterior a las podas.

### 5.3. Separación de primos y exclusiones algebraicas

Para $0<\delta<1-2v$, la probabilidad de dos primos de $C$ a distancia $\le n^\delta$ es $O(\beta^2 N n^\delta)=o(1)$. Esta separación es entre las etiquetas, distinta de la de los residuos de §4. Se pueden excluir relaciones mucho más generales.

Fijemos un entero $j\ge2$ con $ja<v$, un grado fijo $D$ y para cada $n$ hasta $n^\lambda$ polinomios no nulos con coeficientes enteros de tamaño $\le n^A$ y grado $\le D$, con $A$ fijo y $0\le\lambda<v-ja$. Antes de ver la muestra se pueden señalar las siguientes relaciones prohibidas en $j$ primos distintos de $C$, en cualquier orden:
$$
 F(p_1,\ldots,p_j)=0,\qquad
 p_j\mid G(p_1,\ldots,p_{j-1}).
$$
Los polinomios $F,G$ tienen las respectivas variables indicadas. Con probabilidad $1-o(1)$ **no se da ninguna** de las relaciones señaladas. Para una igualdad, el número de soluciones en $[1,Q]^j$ es $O_D(Q^{j-1})$. En efecto, se considera el polinomio en su última variable y se usa inducción sobre una de sus funciones coeficientes no idénticamente nula, contando como máximo $D$ raíces si ese coeficiente no se anula. Para la divisibilidad con $G=0$ vale la misma cuenta. Para $G\ne0$ hay $O_{u,A,D,j}(1)$ divisores primos posibles de tamaño $>n^u$ por la cota de altura. La unión sobre relaciones tiene probabilidad
$$
 O(n^\lambda Q^{j-1}\beta^j)=O(n^{\lambda+ja-v})=o(1).
$$
Así, por ejemplo, en $u=0{,}368$, $v=0{,}3681$ podemos exigir simultáneamente que no se cumplan las siguientes condiciones:

* dos etiquetas a distancia $\le n^{0{,}26}$,
* una relación lineal entera no trivial, incluso con término independiente, entre dos y siete etiquetas distintas con coeficientes de módulo $\le n^{1/4000}$,
* la divisibilidad por una de hasta siete etiquetas de una forma lineal no nula en las demás con esos límites de coeficientes,
* cualquiera de las congruencias $a_1 p q\equiv\pm b_1\bmod r$ y $a_1 p\equiv\pm b_1\bmod r$ con $p,q,r$ distintos y $1\le a_1,b_1\le n^{1/10}$.

En efecto $1-2v=0{,}2638$, $v-7a=0{,}00305>8/4000$ y $v-3a=0{,}21165>2/10$. No se afirma que la probabilidad de una relación prohibida sea exponencialmente pequeña. Para combinar con (1) se puede trabajar en la ley condicionada a la ausencia de relaciones, de probabilidad $1-o(1)$, y pedir un éxito de probabilidad $\ge\exp(-o(n^{u-\tau}))$ dentro de esa ley. No bastaría un éxito de probabilidad muy pequeña solo en conjuntos con relaciones que después se eliminan.

### 5.4. Vetos algebraicos en las clases

En la misma banda del ejemplo, se puede además evitar en cada terna de primos un listado arbitrario de hasta $n^{0{,}15}$ relaciones polinómicas no nulas de grado acotado entre sus tres residuos, tomados en $[0,p)$, $[0,q)$ y $[0,r)$ respectivamente. Las relaciones pueden depender de toda la muestra. En efecto, en una caja de longitudes $p,q,r$ el argumento de raíces anterior, con grado fijo, da $O(pqr/n^u)$ soluciones. Con $s_C\le 2s\beta$ se tiene $|C|=O(m)$. Cargando cada tupla al primo mayor como en (12), resulta
$$
 B_C\ll s_C |C|^2 n^{0{,}15-u}(1+Q^3/H)
   \ll \beta n^{2a+0{,}15-u}(1+n^{3v-1}\ell)=o(\beta),
$$
pues $2a+0{,}15-u+3v-1=-0{,}0094$. Las exclusiones solo se exigen en la parte elegida. Por ejemplo se pueden impedir todas las relaciones afines de altura $\le n^{0{,}03}$ entre cada tres coordenadas. La estimación por número de raíces también vale si se aplica primero una permutación fijada a cada conjunto de residuos. La regla de contar soluciones se aplica a la caja después de la permutación.

## 6. Consecuencias numéricas y ensayos de falsación

La deducción de (2) es por contradicción en una subsucesión. Si la cota inferior fallara por un margen fijo, se elige $\epsilon>0$ menor que el margen trasladado al lado derecho de (1). La probabilidad de éxito del tope superior sería a lo sumo $\exp(-c n^{u-\tau})$, que contradice el supuesto. Para cada $c<u$ fijo y positivo una cobertura en ese corte incluye toda la banda $P$. La pérdida aumenta al añadir primos. La capacidad total dividida por $n$ es $\log(1/c)+o(1)$ por Mertens y el redondeo de una fila por primo. Por tanto una cobertura exigiría $1+w_*\le\log(1/c)+o(1)$. Si $\liminf w_*\ge w_0>0$, se excluye toda $c$ estrictamente entre $\exp(-1-w_0)$ y $u$, y por monotonía se obtiene $\limsup\varepsilon_n\le \exp(-1-w_0)$. Esta dirección es la misma que en [B-186](../../reviews/grados/alcance.md).

Para $u=0{,}37$, $v=0{,}495$, $\kappa=5/2$, $\tau=0{,}2525$ y $x_0=3/148$, el [control racional](verificar.py) certifica
$$
 \frac{(5/2)s^2-15 b_0-3/38}{6}>0{,}0218857,
 \qquad
 \frac{(5/2)s^2-15 b_0-3/39}{6}>0{,}02222.
$$
Los términos exponenciales dan respectivamente límites estrictamente inferiores a $0{,}36$ y $0{,}3599$. En el primer caso, para una asignación con $h\le n/50000$ en el corte $0{,}36$ se puede usar directamente $w_*\le\log(25/9)-1+1/50000+o(1)$ en (1). Con probabilidad $\ge 1-\exp(-c n^{0{,}1175})$ se fuerza $J(C)>m/38$ en esa hipótesis. No se afirma que el tope $J(C)\le m/38$ se cumpla.

**Un centro y los grados intermedios.** Si todas las clases se eligen en torno al mismo centro de $I$, esa posición puede albergar $\binom N3$ ternas. El recorte de $d\ge n^\rho$ es legítimo para los pesos de (4) porque la suma allí tiene orden $O(d^2)$, no $O(d^3)$. Si se reemplazan por ternas sin peso, la primera poda ya no está justificada. La cota máxima por etiqueta es importante en (10). Una cota mínima se puede recuperar después de demostrar concentración, con el margen de §5.2.

**Por debajo de la densidad crítica.** Sustituir $\beta$ por $\beta'=n^{-\tau'}$ con $\tau<\tau'<v$ y mantener el objetivo $O(m')$, $m'=n(\beta')^3$, cambia el problema. Sin cotas por etiqueta, con probabilidad tendente a uno se podrían producir $\gg\beta' Q/\ell$ registros aun si cada pareja se permite una sola vez. Hay ese orden de primos elegidos en $(Q/2,Q]$ por el teorema de los números primos y Chebyshev para la muestra. Agrupo tantas ternas disjuntas como pueda y asigno a la terna número $i$ la clase de $i$ en sus tres primos. Todos los índices son menores que cualquiera de esos primos. En $x=i$ se producen exactamente los tres aciertos. Los productos superan $n\beta'\ell$ porque $2v>1-\tau'$. Como $\beta' Q/(\ell m')=n^{2(\tau'-\tau)}/\ell\to\infty$, esto excluye una cota $O(m')$ sin grados máximos. Con cotas proporcionales a $n(\beta')^2/p$, en cambio, todo el tramo $p>n^{1-2\tau'+\delta}$ para $\delta>0$ fijo queda sin participación para $n$ grande, pues la capacidad entera es cero. Se puede perder una fracción positiva de la masa original. Es el problema que evita el último paso de (8).

**Primer ensayo siguiente.** En la banda del §5.3 la hipótesis $w_*\to0$ obliga a que las muestras típicas admitan casi saturación simultánea de las cotas $U_p$ con elecciones de clases sin las relaciones indicadas, aun con capacidades que no son constantes en $p$. El siguiente objetivo es demostrar que toda elección deja una fracción fija de la capacidad sin usar. Una forma concreta de intentarlo es partir los primos en tres franjas de masa positiva, contar el coste de imponer compatibilidad de cuatro parejas incidentes a cada primo y demostrar que demasiados de esos tests no se pueden pasar con una misma elección de clases. Una estimación para una sola etiqueta no controla ese máximo.

## 7. Reproducción y alcance

En la rama de autor ejecuté desde la raíz:

```sh
f=research/packets/soporte_critico
python3 tools/verification/packet_gate.py lint-verifier --strict-warnings "$f/verificar.py"
python3 -B "$f/verificar.py"
python3 -B "$f/verificar.py" --self-test
python3 -O -B "$f/verificar.py"
python3 -O -B "$f/verificar.py" --self-test
python3 tools/check_public.py
```

Se usan fracciones, la serie de $\log t$ en $(t-1)/(t+1)$ y términos positivos para la exponencial. Se comprobaron los umbrales de §6, 3006 instancias de (4) y, para tres perfiles con siete primos, los 384 soportes, la monotonía, los incrementos de §3 y el coste medio de varias clases y tuplas prohibidas con un movimiento común. Para la varianza se integra exactamente sobre las marcas independientes y se calcula la distribución del número local con su polinomio generador. El ejemplo finito conserva los pares sin el recorte de los productos para que haya parejas de registros que compitan. Verifica las identidades y desigualdades dependientes de las cargas efectivas en (7), sin invocar su estimación asintótica.

Resultados normales con y sin optimización, código 0. Al obligar a usar todas las clases **fijas**, el cuarto acierto en el ejemplo de un centro destruye la monotonía del máximo. El control adversario detecta ese incremento negativo y termina con código 10 en ambos modos. No contradice §5.1, donde los primos añadidos se asignan libremente. El primer control adversario, separado del cálculo, fue descartado en la comprobación estática. Esta versión recorre la propia función de optimización. SHA-256 del programa `6fb77385a6a87cc94860b9e79fe5df3cf62c809a8d5dee531770237414c81cbc`. Las fuentes matemáticas citadas se conservan sin cambios en la referencia `4080dccc45eaec3a4598fc3fb0e0547d0ff746bc`, versiones 29/6/51. No se ha ejecutado Lean para esta prueba escrita. La comprobación finita no prueba los límites, la transferencia de una hipótesis de probabilidad pequeña ni el tope de (2).
