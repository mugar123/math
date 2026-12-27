# B-80 · Una propuesta de residuo por primo, con correcciones sucesivas

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Qué información recibe el lector

Fijemos $c=9/25$. Para cada primo $n^c<p\le n$ se elige una clase módulo $p$. El conjunto de posiciones es $[1,n]\cap\mathbb Z$ y llamamos $h$ al número de huecos. La masa de un conjunto $A$ de primos es $s_A=\sum_{p\in A}1/p$. Llamemos bajos a los primos admisibles hasta $\sqrt n$ inclusive. Su masa tiende a $a=\log(25/18)$ y la masa total a $S=\log(25/9)$.

**Resultado para asignaciones arbitrarias.** Para cada fila de la tabla existe una regla fija que, recorriendo los primos bajos en orden creciente, propone **un solo residuo** por primo. Antes de pasar al siguiente se le comunica el residuo correcto. La regla recibe además un mensaje preparado con conocimiento de la asignación completa. Para cada uno de los dos casos de la tabla hay una constante $\lambda>0$ con las propiedades siguientes, para todo $n$ suficientemente grande.

| Hipótesis sobre los huecos | Máxima masa de predicciones incorrectas | Fracción de la masa baja con acierto |
|---|---:|---:|
| $h=0$ | $0,02189086$ | $>93,33\,\%$ |
| $h\le n/50000$ | $0,023287$ | $>92,91\,\%$ |

Los primos se agrupan en bloques $P<p\le 2P$ con $P$ potencia de dos, recortados por los extremos de la franja baja. Hasta el final de cada bloque el mensaje utilizado para predecir tiene a lo sumo $O(P n^{-\lambda})$ bits **acumulados**. No hace falta enviar la etapa de cada primo ni un índice dentro de una lista. Las correcciones son aparte. También se puede leer como una descripción de todas las clases bajas enviando la lista de primos errados y su residuo literal, y manteniendo el mensaje. La lista puede ser costosa. La regla de predicción no la consulta, solo utiliza las correcciones anteriores.

**Consecuencia probabilística.** Supongamos que en los primos bajos se elige un residuo, en orden creciente, con probabilidad condicional de cada valor a lo sumo $0,929$, dada la historia de elecciones bajas anteriores. Se admite, por ejemplo, tirar una moneda entre dos residuos distintos que pueden depender del pasado, con probabilidades entre $0,071$ y $0,929$. Incluso escogiendo después libremente todas las clases de los primos mayores, la probabilidad de conseguir $h\le n/50000$ es
$$
 \le \exp\big(-\Omega(n^{9/25}/\log n)\big).
 \tag{1}
$$
La exigencia sobre cada valor es constante y no depende del tamaño del primo. La clase que se usa en cada primo bajo es la que resulta de esa elección. No se ofrece la posibilidad de cambiarla después.

**En el umbral.** Para $c_n\to1/e$, $h=o(n)$, se puede sustituir la masa de errores de la tabla por cualquier constante positiva prefijada, con $\lambda$ y la regla dependientes de ella. El lector conoce la franja de primos admisibles. En particular, para cualquier $0<\alpha<1$ fijo, la cota análoga a (1), con $n^{c_n}$, es válida con probabilidad condicional máxima $\alpha$ y cualquier cota prefijada $h\le z_n n$ con $z_n\to0$.

Estas conclusiones son condiciones necesarias. Se sigue sin saber si existen coberturas en esos regímenes. El mensaje puede escogerse mirando los residuos futuros. El avance sobre una descripción por listas es que aquí una única propuesta, condicionada al mensaje y a los aciertos y correcciones pasados, da la garantía de la tabla. El argumento se desarrolla a continuación sin usar como premisa otro manuscrito.

## 2. Notación y recorte

Sea $c$ fijo como arriba o variable como en el umbral, y supongamos $h\le zn$ con $z=0$, $z=1/50000$ o $z=z_n\to0$ según corresponda. Consideremos una constante racional $0<\tau<1/100$ que se tomará pequeña. Retiremos provisionalmente los primos $q>n^{1-5\tau}$. Denotemos por $H$ las posiciones sin cubrir tras el recorte, $h_0=|H|/n$, y por $w$ el número de incidencias repetidas, dividido por $n$, tras el recorte. Una posición que recibe $k$ aciertos aporta $(k-1)_+$ a dicho número.

Por Mertens para primos, $\sum_{n^u<p\le n^v}1/p=\log(v/u)+o(1)$ uniformemente para exponentes separados de cero y acotados, y $\pi(x)\ll x/\log x$. Cada clase aporta $n/p+O(1)$ incidencias. Luego
$$
 h_0\le z+\log(1/(1-5\tau))+o(1),\qquad
 w\le \log(1/c)-1+z+o(1).
 \tag{2}
$$
La segunda cota aplica la identidad incidencias menos tamaño de la unión **antes** del recorte, pues la redundancia no puede crecer al retirar clases. Escribamos $S=\log(1/c)$ también si $c$ varía. La masa de los primos bajos es menor que $0,34$ para $n$ grande en todos los casos.

## 3. Una etapa y una muestra por bloque

Sean $A$ cualesquiera primos bajos y $B$ el resto de los primos **recortados**, incluidas las clases bajas fuera de $A$. Escribimos $R(p,d)$ para la clase $d$ en el intervalo, $N_p(Y,d)=|R(p,d)\cap Y|$ y $a_p$ para el residuo elegido. Sean $D(x)$ el número de incidencias de $B$ y
$$
 W_p=[1,n]\setminus\bigcup_{q\in A,\ q<p}R(q,a_q),\qquad
 C=[1,n]\setminus\Big(H\cup\bigcup_{q\in A}R(q,a_q)\Big).
$$
Usamos siempre posiciones enteras. Tenemos $C\subseteq W_p\cap\{D>0\}$, también si $p$ es bajo y está fuera de $A$. En el bloque $P$ sea $U_P$ el conjunto de posiciones retiradas por primera vez por primos de $A$ del bloque, en el orden creciente de $A$. Así los $U_P$ son disjuntos y particionan la unión de $A$.

Ponemos
$$
 L=\lceil\log_2 n\rceil,\quad \ell=\lfloor n^{4\tau}\rfloor,\quad
 M=P\lfloor n^\tau\rfloor,\quad \beta=M/n .
$$
Se tiene $0<\beta\le1$, y $2\ell<p$ para todo primo bajo. Cada clase de $B$ es una progresión con al menos $\ell$ posiciones, por el recorte. La partimos en segmentos de entre $\ell$ y $2\ell$ posiciones, agregando un resto corto al último segmento completo. Hay a lo sumo $3n/\ell$ segmentos, por el recuento de las incidencias. Un mismo punto puede pertenecer a varios de ellos.

Para cada bloque $P$ existe una unión $Z_P$ de a lo sumo $100 M/\ell$ de estos segmentos con ambas propiedades
$$
 \begin{split}
 \frac{p}{M}N_p(W_p\cap Z_P,d)&\ge
          \frac pn N_p(C,d)-\frac1L
       &&\text{para todo primo bajo del bloque y }d\ne a_p,\\
 |U_P\cap Z_P|&\le (1+1/L)\beta\sum_{x\in U_P}D(x).
 \end{split}
 \tag{3}
$$
En la primera línea se han incluido expresamente los primos del bloque que no están en $A$. Se enviarán los segmentos, mediante inicio, paso y longitud, no las clases de $B$.

**Prueba.** Elegimos cada segmento de forma independiente con probabilidad $\beta$ y tomamos la unión. A cada posición de $C$ le asignamos por adelantado uno de los segmentos que la contienen. En la clase $R(p,d)$ con $d\ne a_p$, los segmentos asignados a puntos diferentes son distintos. Ninguno puede tener paso $p$, ni siquiera si $p\in B$, pues la clase de $B$ con ese paso sería $a_p$. Todo paso diferente es primo con $p$ y la longitud es menor que $p$.

Por tanto $N_p(W_p\cap Z_P,d)$ domina una suma de Bernoulli independientes de media $\mu=\beta N_p(C,d)\le 2M/p$. Fallar en la primera línea exige una desviación hacia abajo de al menos $M/(pL)$. Si la meta es positiva, Chernoff da probabilidad $\le \exp(-M/(4pL^2))$. En efecto, para una suma de Bernoulli de media $\mu$ y $0<t\le\mu$ se usa Markov sobre su exponencial con parámetro $-t/\mu$, junto con $e^{-x}\le1-x+x^2/2$ para $x\ge0$. Las metas no positivas se cumplen automáticamente. Basta sumar sobre a lo sumo $n^2$ pares $(p,d)$, pues $M/p\ge \lfloor n^\tau\rfloor/2$.

El número de segmentos elegidos tiene media $\le3M/\ell$. La probabilidad de elegir más de $100M/\ell$ es $\le\exp(-\Omega(M/\ell))$, por la cota $(e\mu'/k)^k$ para al menos $k$ éxitos de media total $\mu'$ que se obtiene enumerando subconjuntos de tamaño $k$. Aquí $M/\ell\gg n^{c-3\tau}$, pues $P\ge n^c/2$. Los dos sucesos buenos tienen probabilidad conjunta $1-o(1/L)$. La media no condicionada de $|U_P\cap Z_P|$ es a lo sumo $\beta\sum_{U_P} D$ por subaditividad. Condicionar a los sucesos buenos aumenta esa cota como máximo en un factor $1+1/L$. Alguna muestra concreta satisface (3). Esto vale para cada etapa ya fijada sin exigir independencia de las anteriores.
## 4. La puntuación y los competidores falsos

Dado un conjunto $A$ de la etapa, comunicamos solo su masa total redondeada hacia arriba $\widehat s_A=\lceil Ls_A\rceil/L$, además de las muestras de (3). Para cada primo bajo $p$ del bloque $P$ y cada $d\bmod p$ calculamos
$$
 \boxed{\,T_p(d)=\frac pn N_p(W_p,d)
       -\frac pM N_p(W_p\cap Z_P,d)
       -\Big(\widehat s_A-\sum_{q\in A,\,q<p}\frac1q\Big).\,}
 \tag{4}
$$
La última resta aproxima la masa futura **incluido** $p$ si pertenece a $A$. Al puntuar todos los residuos de un primo, el lector necesita solamente la pertenencia a $A$ de los primos estrictamente anteriores, no la del propio primo. El número $T_p(d)$ puede ser negativo.

Para cada $d\ne a_p$ vale, uniformemente en todas las etapas,
$$
 T_p(d)\le \frac pn N_p(H,d)+O(1/L).
 \tag{5}
$$
En efecto, $W_p\setminus C$ está contenido en los huecos y las clases de $A$ de índices $q\ge p$. En $R(p,d)$ quitamos de esta cuenta a $q=p$ por ser una clase distinta. Los demás aportan a lo sumo $n/(pq)+1$ cada uno, por el teorema chino del resto. El error tras multiplicar por $p/n$ es $\le \pi(\sqrt n)/\sqrt n=O(1/L)$. Sustituimos el segundo término de (4) por la primera cota de (3) y descontamos la masa restante. La prueba funciona para cualquier $p$ bajo, esté o no en $A$.

## 5. Qué cuesta mantener valores verdaderos con puntuación baja

Para cada subconjunto $F\subseteq A$ de masa $r$ se tiene
$$
 \sum_{p\in F}\frac{T_p(a_p)}p
 \ \ge\ r-w-\frac{r^2}{2}-r(s_A-r)-O(1/L).
 \tag{6}
$$
Para verlo, pongamos $U=\bigcup_P U_P$. Las posiciones en $R(p,a_p)\cap W_p$ para $p\in A$ son precisamente las que se retiran por primera vez en $p$. El número que falta, sumado sobre $p\in F$ respecto de los tamaños completos de sus clases, no supera la redundancia $w_A n$ de las clases de $A$. Así el primer sumando de (4), con pesos $1/p$, da al menos $r-w_A-O(\pi(\sqrt n)/n)$.

Por disjunción de las primeras retiradas, la suma del coste de las muestras sobre $F$ es a lo sumo
$$
 \sum_P\frac{|U_P\cap Z_P|}{M_P}
 \le \frac{1+1/L}{n}\sum_{x\in U}D(x),
 \qquad M_P=P\lfloor n^\tau\rfloor.
$$
Para $x\in U$, cada incidencia de $B$ ya es redundante, además de las de $A$ que lo fueran. Se tiene $w_A+n^{-1}\sum_{x\in U}D(x)\le w$. Esta suma conjunta evita cobrar dos veces la misma pérdida. Por último,
$$
 \sum_{p\in F}\frac1p\sum_{q\in A,\,q\ge p}\frac1q
 \le \frac12\Big(r^2+\sum_{p\in F}p^{-2}\Big)+r(s_A-r).
$$
El término diagonal es $O(n^{-c})$ y el redondeo de la masa cuesta $O(1/L)$. Esto demuestra (6).

## 6. Etapas sin etiquetas individuales

Elegimos un umbral racional $d_0$ con $0<d_0\le 1/10$ y $d_0^2>z$. El número de etapas es $L$. El autor del mensaje parte de $A_1$ igual a la franja baja completa. En la etapa $j$ aplica los apartados anteriores con $A=A_j$ y define
$$
 A_{j+1}=\{p\in A_j:T_{p,j}(a_p)\le d_0\}.
$$
Guarda las muestras y las masas redondeadas. La selección de muestras se puede hacer por búsqueda finita. Los primos que salen de la sucesión tienen al menos una puntuación verdadera estrictamente superior al umbral.

Denotemos por $r$ la masa de $A_{j+1}$ en una etapa con $s_{A_j}-s_{A_{j+1}}\le 1/L$. Tal etapa existe por telescopado y $s_{A_1}<0,34$. La elección de $A_{j+1}$ y (6) aplicada a $F=A_{j+1}$ dan
$$
 (1-d_0)r-r^2/2\le w+O(1/L).
$$
La función del lado izquierdo es estrictamente creciente hasta $0,34$, con derivada al menos $0,56$. En particular, si $S-1+z$ tiene límite $w_0$ en los casos tratados, por (2)
$$
 s_{A_{L+1}}\le r\le R(d_0,w_0)+o(1),\qquad
 R(d_0,w_0)=(1-d_0)-\sqrt{(1-d_0)^2-2w_0}.
 \tag{7}
$$

**Lectura del mensaje.** Al llegar a un primo $p$, para cada etapa se conocen los primos menores de ella y sus valores reales. Se pueden calcular **todas** las puntuaciones de $p$ sin saber si $p$ continúa en la etapa. Se propone el residuo que maximiza $\max_{1\le j\le L}T_{p,j}(d)$, desempatando por el menor representante no negativo. Solo ahora se recibe la confirmación o corrección de $a_p$. Con las puntuaciones ya calculadas en $a_p$ se determina su pertenencia a cada una de las etapas. Así se mantiene la hipótesis de inducción para el siguiente primo. El inicio no requiere respuestas previas.

Si se falla en un primo que ha salido de la sucesión, el residuo incorrecto propuesto $b_p$ supera el umbral en alguna etapa. Por (5), aunque hubiera salido antes, $pN_p(H,b_p)/n\ge d_0-O(1/L)$. Sean $t$ la masa de estos fallos y $D_*$ el grado de las clases incorrectas que se han propuesto en ellos. Por CRT, con $\mathbb E$ la media en el intervalo,
$$
 \mathbb E D_*(D_*-1)\le t^2+\pi(\sqrt n)^2/n=t^2+o(1).
$$
Si $y=\mathbb E 1_H D_*$, entonces $y\ge(d_0-O(1/L))t$ y Cauchy da
$$
 y^2\le h_0\,\mathbb E 1_H D_*^2
       \le h_0(y+t^2+o(1)).
 \tag{8}
$$
Sea $z_0$ el límite de $z$ y $b=z_0+\log(1/(1-5\tau))$. Tomamos $\tau$ tan pequeño que $b<d_0^2$. De (2) y (8) se sigue
$$
 t\le \frac{b d_0}{d_0^2-b}+o(1).
 \tag{9}
$$
En efecto, en un límite parcial con $t>0$ escribimos $u=y/t\ge d_0$ para los valores límite. Se obtiene $t\le bu/(u^2-b)$, que es decreciente en $u\ge d_0$. Con límite cero la conclusión es inmediata.

Hasta el bloque de referencia $P$ se usan $L$ masas redondeadas y, en cada etapa, $O(Pn^{-3\tau})$ segmentos acumulados, sumando una progresión geométrica. Podemos reservar un número fijo de registros por bloque con un contador y rellenar el resto con ceros. Cada registro cuesta $O(L)$ bits. Incluyendo las masas iniciales y los contadores, el coste es
$$
 O(L\log L+L^3+P n^{-3\tau} L^2)=O(P n^{-2\tau}).
$$
La cota se refiere al prefijo leído para predecir, sin las respuestas correctas de los primos anteriores. El procedimiento puede calcular $n^\tau$ con los redondeos requeridos por comparación de potencias enteras. Los datos se pueden organizar por bloque y dentro de cada bloque por etapa, después de las masas.

## 7. Elección de constantes

Por (7) y (9) la masa de fallos es a lo sumo
$$
 R(d_0,w_0)+\frac{b d_0}{d_0^2-b}+o(1).
 \tag{10}
$$
Para cobertura completa tomamos primero $d_0$ suficientemente pequeño y después $\tau$ suficientemente pequeño. El límite sucesivo de esta expresión es
$$
 1-\sqrt{1-2(\log(25/9)-1)}=0,0218908522\ldots
$$
Para $h\le n/50000$ tomamos $d_0=3/100$, $w_0=\log(25/9)-1+1/50000$ y $\tau$ suficientemente pequeño. Con $b=1/50000$ el valor es $0,0232867026\ldots$. Las desigualdades estrictas de la tabla admiten por continuidad valores fijos positivos de $\tau$ en ambos casos. Se puede tomar $\lambda=2\tau$. El control racional adjunto verifica elecciones concretas, sin estimar el tamaño inicial de $n$. Los valores de $\lambda$ pueden ser muy pequeños.

En el umbral $w_0=z_0=0$ y $s_{A_1}\to\log(e/2)>0$. Fijamos, por ejemplo, $d_0=3/100$. Al disminuir $\tau$ el segundo término de (10) se puede hacer tan pequeño como se quiera y el primero es cero.

## 8. Alta probabilidad con incertidumbre constante

Tomamos un bloque bajo $P$ y un prefijo de mensaje fijado de antemano. La acción de la regla en cada primo del bloque es previsible, pues utiliza solo el mensaje y los resultados anteriores. En mensajes mal formados usamos la propuesta cero si en algún paso la lectura no está definida. La probabilidad condicional de acierto es a lo sumo $\alpha$. Para cualquier $\xi>0$ fijo, la probabilidad de que la masa de aciertos del bloque supere el producto de $\alpha$ y la masa de ese bloque más $\xi/\log n$ es
$$
 \le \exp(-\Omega_\xi(P/\log n)).
$$
En detalle, sea $I_p$ el indicador de acierto y $\mathcal F_{p-}$ la historia de primos anteriores. Los incrementos $(I_p-\mathbb E[I_p\mid\mathcal F_{p-}])/p$ tienen media condicional cero y módulo $\le 1/p$. Aplicamos la desigualdad de Azuma–Hoeffding con $\sum_{\rm bloque}1/p^2\ll 1/(P\log n)$, también en bloques incompletos.

Unimos sobre $\exp(O(P n^{-\lambda}))$ posibles prefijos y $O(\log n)$ bloques. Si hay a lo sumo $C\log n$ bloques, salvo con probabilidad $\le\exp(-\Omega_\xi(n^c/\log n))$ toda regla con cualquiera de los mensajes permitidos acierta una masa total a lo sumo $\alpha s_{A_1}+C\xi$. No se condiciona la ley al mensaje real. Se ha hecho una unión sobre mensajes fijos. Con $\alpha=0,929$, la segunda fila de la tabla contradice ese resultado para $\xi$ suficientemente pequeño, pues $0,9291>0,929$. Para el umbral, elegimos la masa permitida de fallos estrictamente menor que $(1-\alpha)\log(e/2)$ y a continuación $\xi$ suficientemente pequeño. Esto da (1) y su variante.

El programa adjunto comprueba con aritmética exacta las desigualdades de constantes, casos finitos de las puntuaciones, la lectura sucesiva y el límite de los competidores falsos. No comprueba por sí solo las afirmaciones asintóticas. Tampoco se deduce una cota general estrictamente inferior a $1/e$.
