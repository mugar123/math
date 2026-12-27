# B-106 · Una cota de segundo orden por perfiles lineales por tramos

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Resultado

Sea $L=\log n$, $Q=n/L$, $c=1/e+\xi/L$, con $\xi$ real fijo. A cada primo $n^c<p\le n$ se le permite asignar una unidad de masa repartida entre sus clases, con cualquier distribución $\mu_p$. Sean
$$
 d_i=\sum_p\mu_p(i\bmod p),\qquad W=\sum_{i=1}^n(d_i-1)_+,\qquad h=\sum_{i=1}^n(1-d_i)_+ .
$$
En una asignación entera $W$ cuenta aciertos repetidos y $h$ cuenta las posiciones sin cubrir. Entonces para cualquier asignación
$$
 e\xi+\frac{0{,}0715\,W-1{,}4321\,h}{Q}\ \le\ J+o(1),\qquad
 J<0{,}14923041,\qquad J/e<0{,}0548988. \tag{1}
$$
El término $o(1)$ es uniforme en las asignaciones. Si $\varepsilon_n$ es el supremo de los cortes de exponente con cobertura entera, se deduce
$$
 \limsup_{n\to\infty}(\log n)(\varepsilon_n-1/e)\le J/e<0{,}0548988 .
$$
En efecto, para cada $\xi>J/e$ se descarta la cobertura a ese corte para todo $n$ suficientemente grande. Los cortes mayores disponen de menos primos. La misma conclusión vale para el supremo fraccionario. La mejora está en el segundo término. La estimación deja abierta la posibilidad de tener $\varepsilon_n$ cerca de $1/e$.

## 2. El funcional que certificamos

Para $f$ continua lineal por tramos no negativa en $[0,1]$ de integral $A>0$, escribimos $w=f/A$. Sea $M_f(t)$ la mayor suma de $f$ sobre una progresión finita de paso $t$ contenida en $[0,1]$, permitiendo un solo término. Usamos el funcional
$$
 J(w)=\int_0^1\left(\frac{M_f(t)}A-\frac1t\right)dt .
$$
Para $t>0$, las fases uniformes de una red de paso $t$ dan suma media $A/t$. El exceso sobre la media está acotado por la variación de la extensión por cero, por comparación en cada intervalo de longitud $t$ entre la media y el valor en un extremo. En el interior de cada rango con longitud máxima constante, se parametrizan las traslaciones en un intervalo fijo. Cada máximo por longitud es continuo por compacidad, y lo mismo vale para el máximo de la lista finita. Los recíprocos de enteros carecen de masa.

Por el teorema de los números primos con resto $O(x/\log^3 x)$ para $\pi(x)-\mathrm{Li}(x)$ y suma parcial,
$$
 n\sum_{n^c<p\le n}1/p=n-e\xi Q+o(Q).
$$
En $[\delta,1]$ para $\delta>0$ fijo, la medida $Q^{-1}\sum_{p\le n}\delta_{p/n}$ converge a la medida de longitud al restringirla al intervalo, por el mismo teorema. Para $t<\delta$ la contribución normalizada del exceso es $O_w(\pi(\delta n)/Q)$. Primero se hace tender $n$ a infinito y luego $\delta$ a cero. De aquí
$$
 \sum_{i=1}^n w(i/n)d_i\le\sum_{n^c<p\le n}M_w(p/n)
 = n+Q(J(w)-e\xi+o(1)).
$$
Cada clase tiene suma acotada por el máximo y los promedios convexos conservan la desigualdad. Por otra parte $\sum_i w(i/n)=n+O_w(1)$ y se pueden acotar por abajo los excesos con $\min w$ y por arriba los defectos con $\max w$. Así se obtiene (1) con $J=J(w)$ una vez verificados los valores de este perfil. También $C\le J$ para la constante continua de la ronda 5. En efecto si al integrar sobre $t\in[\delta,1]$ una distribución de progresiones se domina $B\,dx$, integrar contra $w$ da $B-\log(1/\delta)\le J(w)$, para todo $\delta$.

## 3. Barrido exacto para un perfil sin restricción de concavidad

El [verificador](verificar.py) contiene los datos enteros en la tabla DATA. Con $R=10^5$ se reflejan los 30 nudos de la mitad izquierda por $X\mapsto R-X$, sin repetir el del centro. Se multiplican las alturas por el mínimo común múltiplo $D$ de los anchos. Sea $g$ la interpolación afín de las alturas $y_j$ así obtenidas en los nudos $X_j$, y $f(x)=g(Rx)$. El área duplicada de $g$ es
$$
 a_2=\sum_j(X_{j+1}-X_j)(y_j+y_{j+1}),\qquad
 A=a_2/(2R).
$$
La suma de la misma expresión con las alturas originales en la mitad izquierda da $RA/D=1000000014020$. Se comprueba $0{,}0715<\min w\le\max w<1{,}4321$ por comparación con los valores en nudos.

Para $T=Rt>0$ y un nudo $X_i$ ponemos
$$
 S_i(T)=\sum_{d\in\mathbb Z}g(X_i+dT),
$$
extendiendo por cero fuera de $[0,R]$. El máximo de estas sumas es $M_f(t)$. Para cada longitud factible trasladar el primer punto da una función continua lineal por tramos. En un máximo se puede elegir un extremo de intervalo de linealidad, luego al menos un punto es un nudo, incluidos 0 y $R$. Completar la progresión en ambos sentidos solo puede aumentar la suma. Por simetría basta usar las 30 anclas de la primera mitad.

El procedimiento recorre $T$ desde $R$ hasta $R/M$ para $M=1550$. Para $T>R$ la única contribución en la fase $i$ es $y_i$. En cada intervalo abierto entre eventos las sumas se escriben como $A_i+B_iT$. Los eventos tienen la forma $a/d$ con $a=|X_j-X_i|>0$, $1\le d\le aM/R$. El salto de la pendiente de $g$ en $X_j$ es $c_j=g'_+(X_j)-g'_-(X_j)$, con pendientes exteriores nulas. Al atravesar el evento hacia abajo se añade a la recta
$$
 c_j(a-dT)+y_j\,1_{\{X_j=0\text{ o }R\}}.
$$
Para un término a la derecha del ancla se pasa del tramo derecho al izquierdo y para uno a la izquierda se pasa del izquierdo al derecho. En ambos casos la diferencia de las dos prolongaciones afines es la indicada. En los extremos se suma también el valor de entrada. Las fracciones distintas difieren en al menos $1/M^2$ al ser $d\le M$. Por eso la clave entera $\lfloor aM^2/d\rfloor$ ordena los eventos y agrupa todas las coincidencias. Los valores aislados en los eventos se pueden ignorar. Los dos límites laterales se calculan con su recta respectiva.

En un intervalo $(c/d,a/b)$ entre eventos, se eligen rectas máximas $i,j$ en el extremo alto y bajo, respectivamente, con desempate por el índice mayor. Si coinciden, dominan en todo el intervalo. En otro caso $B_i>B_j$ y se cruzan en $p/q=(A_j-A_i)/(B_i-B_j)$ dentro del intervalo cerrado. Si al cruzarse siguen siendo máximas, cada una de las dos domina en su subintervalo por linealidad. Si una tercera es estrictamente mayor en el cruce, se divide en ese punto y se repite. La pendiente de la nueva recta ganadora está estrictamente entre las otras dos, por comparación en el cruce y en ambos extremos. La recursión es finita. La integral normalizada de un tramo recto entre $a/b$ y $c/d$ con valores $m/b,n'/d$ en esos extremos es
$$
 \frac{(m d+n' b)(a d-b c)}{a_2 (b d)^2}.
$$
Se redondea cada fracción hacia arriba añadiendo una unidad tras truncar a 16 decimales. Este paso solo aumenta la integral. El control de menor tamaño $M=8$ compara además cada recta con el cálculo directo de la suma en un punto interior de cada intervalo.

## 4. La cola que falta

Separamos $f(0)$ constante en el intervalo cerrado y $F=f-f(0)$ en él. Extendemos $F$ por cero fuera. Es continua por simetría y sus saltos de pendiente son $R c_j$. Para el término constante, salvo en recíprocos enteros, el exceso máximo se acota por $f(0)(\lceil1/t\rceil-1/t)$. Al integrar en $(0,1/M)$, sustituyendo $s=1/t$ y sumando por los intervalos $[j,j+1]$ da a lo sumo
$$
 f(0)\sum_{j\ge M}\frac1{2j^2}\le\frac{f(0)}{2(M-1)} .
$$
En una celda de longitud $t$, la diferencia entre el área del trapecio de extremos y la integral es, para un cambio de pendiente de tamaño uno a distancia $s$ del extremo izquierdo, $s(t-s)/2$. Se comprueba integrando la rampa positiva que parte del punto de cambio. Para varios cambios se suman los términos con su signo por linealidad. La suma de los trapecios en toda la red es $t$ veces la suma de $F$ en esa fase. Como las pendientes inicial y final son cero, la suma de los saltos positivos es la mitad de la variación total $R\sum_j|c_j|$. La contribución al exceso de la suma sin normalizar es por tanto a lo sumo $tR\sum_j|c_j|/16$, para cualquier fase. Integrando ambas cotas y dividiendo por $A$, el exceso omitido es a lo sumo
$$
 \frac1A\left(\frac{y_0}{2(M-1)}+\frac{R\sum_j|c_j|}{32M^2}\right).
$$

## 5. Comparaciones racionales y alcance

A la integral calculada en el barrido se resta una cota inferior de $\log M$. Se escribe $M=2^k v$ con $1\le v<2$ y se usa para $x=2,v$ la serie de $\log x$ en $(x-1)/(x+1)$, con los 19 primeros términos positivos o nulos. Se añade la cota de la cola. Las comparaciones finales usan solo enteros y fracciones, con $\sum_{i=0}^{12}1/i!<e$. El resultado tras 239380 intervalos, con el redondeo hacia arriba incluido, es
$$
 J(w)<0{,}14923041,\qquad J(w)/e<0{,}0548988 .
$$
El programa compara directamente con los dos umbrales estrictos, y muestra como aproximación del mayorante racional la cifra 0,14923040452188516. El modo alterado suprime los cambios de pendiente, algo que detecta el control contra las sumas directas. La búsqueda numérica del perfil es prescindible para comprobar el resultado, y no se afirma que el perfil sea óptimo. La transición a los primos y las cotas del barrido se justifican en la prueba escrita. El certificado racional no formaliza estos pasos en Lean.

