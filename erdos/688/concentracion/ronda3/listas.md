# Compatibilidad de las filas por listas de residuos

Intervalos, ronda 3. Prueba escrita. En una cobertura las clases de franjas disjuntas deben permitir predicciones recíprocas. El criterio siguiente no usa modelos polinómicos ni limita la complejidad de las clases elegidas.

## 1. Predicción desde una sola franja

Tomemos $c=0.36$, $S$ los primos entre $n^c$ y $n^{0.42}$ y $Q$ los de $(n^{0.42},\sqrt n]$. El extremo izquierdo de $S$ es abierto. Una vez conocidas únicamente las clases de $S$, calculamos

$$g(m)=(d_S(m)-1)_+,\qquad d_S(m)=\#\{p\in S:m\equiv a_p\pmod p\}.$$

Para cada $q\in Q$ ordenamos sus clases $b$ por valores decrecientes de

$$G_q(b)=\frac qn\sum_{1\le m\le n,\ m\equiv b\pmod q}g(m),$$

desempatando por el menor representante no negativo. Esta operación es independiente de las elecciones en $Q$. Sea $r_q$ la posición, empezando en 1, que ocupa la clase finalmente elegida.

**Si quedan como máximo $10^{-5}n$ huecos**, para $n$ suficientemente grande se tiene

$$\boxed{\sum_{q\in Q,\ r_q\le1000}1/q>0.020.}$$

El total disponible es $\log(25/21)+o(1)=0.17435\ldots+o(1)$. Así se exige concentrar más de una décima parte de la masa en listas de tamaño absoluto, aun cuando cada módulo tenga más de $n^{0.42}$ clases. La suma solo exige conocer la redundancia en la primera franja. Los demás primos siguen siendo arbitrarios.

En el caso límite, supongamos que en una sucesión hay coberturas para cortes $c_n\to1/e$. Sea $S$ **cualquier** subconjunto de los primos admisibles hasta $\sqrt n$ tal que $s_n=\sum_{p\in S}1/p$ esté separado de cero. Sea $Q$ su complemento entre esos primos. Entonces, para todo $K\ge1$ fijo,

$$\boxed{\sum_{q\in Q,\ r_q>K}\frac1q\le\frac{1-s_n}{K+1}+o(1).} \tag{1}$$

La afirmación es uniforme en $S$ si se fija una cota positiva inferior para $s_n$. También vale si solo se cubren $n-o(n)$ posiciones. Al ser uniforme se pueden permutar los papeles de las franjas y aplicar el criterio simultáneamente a varias particiones. La excepción se mide por suma recíproca, no por una proporción no ponderada de módulos.

## 2. Identidad de las pérdidas y cota puntual

En ambos casos escribimos $s=\sum_{p\in S}1/p$, $W=\sum_m(t_m-1)_+$ para la redundancia global y $\mu=n^{-1}\sum_m g(m)$. Para cada $q\in Q$ y toda clase $b$,

$$0\le G_q(b)\le\frac qn\sum_{m\equiv b\pmod q} d_S(m)=s+O(q|S|/n)=s+o(1), \tag{2}$$

por el teorema chino del resto y $\pi(\sqrt n)=o(\sqrt n)$. La media sobre las $q$ clases es exactamente $\mu$. Para todo subconjunto $B\subseteq Q$ de peso $v=\sum_{q\in B}1/q$ se cumple

$$\boxed{\sum_{q\in B}\frac{G_q(a_q)-\mu}{q}\ge sv-W/n+(1-v)\mu+o(1).} \tag{3}$$

En efecto, $d_S=1_{d_S>0}+g$. Los pares entre $S$ y $B$ suman $(sv+o(1))n$ por el recuento uniforme del resto chino. En cualquier posición, $g+1_{d_S>0}d_B\le(t_m-1)_+$. Por tanto la suma de $1_{d_S>0}d_B$ es a lo sumo $W-\mu n$. El otro término de los pares es $\sum_m g(m)d_B(m)=n\sum_{q\in B}G_q(a_q)/q$. Esto da (3).

## 3. Coste cuadrático de las alternativas

Usamos la siguiente estimación simultánea.

$$\sum_{q\in B}\frac1q\sum_{b\bmod q}|G_q(b)-\mu|^2
\le s^2-\mu-\mu^2-s(s-\mu)^2+o(1) \tag{4}$$

para $B\subseteq Q$ restringido a $q\le R=\sqrt n/(\log n)^2$. El recorte retira $o(1)$ en suma recíproca por Mertens. Para la prueba, la ortogonalidad aditiva da

$$\frac1q\sum_b|G_q(b)-\mu|^2=\sum_{a=1}^{q-1}\left|\frac1n\sum_{m=1}^n g(m)e(am/q)\right|^2.$$

Las fracciones no nulas con denominador primo $\le R$ y la frecuencia cero distan entre sí al menos $R^{-2}$. La gran criba da para el total de cuadrados, incluida la frecuencia cero, a lo sumo $(1+o(1))n^{-1}\sum_m g(m)^2$. Para verlo directamente, la matriz con entradas $e(m\theta)/\sqrt n$ tiene producto con su adjunta de diagonal uno y suma absoluta fuera de la diagonal por fila $O(R^2\log n/n)=o(1)$ por separación y la suma geométrica. Cauchy da la cota para su norma cuadrática. Por la identidad $g^2=d_S(d_S-1)-g$, el segundo momento normalizado es $s^2-\mu+o(1)$.

Restamos $\mu^2$ por la frecuencia cero. Restamos también las frecuencias de los primos $p\in S$ hasta $R$, disjuntas de las de $B$. En la clase elegida de cada uno de ellos $g=d_S-1$, así que $G_p(a_p)=s-1/p+O(p|S|/n)=s+o(1)$ por el recuento de las demás clases. Su contribución conjunta es al menos $s(s-\mu)^2+o(1)$. Esto demuestra (4).

Sea $B=\{q\in Q:q\le R,\ r_q>K\}$ y $v$ su suma recíproca. Cuando $G_q(a_q)>\mu$ hay al menos $K+1$ clases con discrepancia positiva no menor. Cauchy aplicado a (4) y (3) da

$$sv-W/n+(1-v)\mu
\le\sqrt{\frac{v}{K+1}(s^2-\mu-\mu^2-s(s-\mu)^2)}+o(1). \tag{5}$$

Si por redondeo el contenido del radical fuera negativo se entiende su parte positiva. En el régimen $c_n\to1/e$ se tiene $W/n=o(1)$ por capacidad y $0\le\mu\le W/n$. Como $s$ está separado de cero, (5) prueba (1), incluyendo la posibilidad $v=o(1)$.

En el corte $0.36$ se puede ignorar la resta de la contribución de $S$ y usar $\mu\ge0$, $v\le\log(25/21)+o(1)<0.175$. Si a lo sumo $0.020$ de la masa estuviese en las mil primeras opciones se tendría $v\ge\log(25/21)-0.020-o(1)>0.1543$. Por (5) con $K=1000$,

$$v\le\frac{\log(25/9)-1+10^{-5}}{\log(7/6)}+\sqrt{0.175/1001}+o(1)<0.1540,$$

contradicción. Los redondeos se verifican incluso con $\log(25/9)-1<0.021652$, $\log(7/6)>0.1541$ y $\sqrt{0.175/1001}<0.01323$.

## 4. Interpretación y límite

En una clase $b$ de $q$, la suma de $d_S$ está fijada salvo $o(n/q)$ uniformemente, de modo que un $G_q(b)$ grande corresponde a una unión pequeña de las clases de $S$ al restringirlas a esa fila. El recuento no considera independientes las elecciones que hacen pequeñas esas uniones. Todas se someten simultáneamente a la misma matriz de Fourier de $g$. En particular, si $c_n\to1/e$, para todo $\epsilon>0$ la masa de los $q$ con $G_q(a_q)<s-\epsilon$ es $o(1)$ por (3) y $W/n=o(1)$. En esas condiciones no basta con seleccionar clases que estén bien situadas en el orden de cada lista. También deben tener valores casi máximos en sentido absoluto.

Este criterio prohíbe muchas elecciones, pero todavía permite que las clases se tomen sistemáticamente de las listas preferidas. No prueba por sí mismo una mejora de $1/e$.

## 5. Una obstrucción en los primos grandes, aun adaptando todos los demás

Para el corte $0.36$ tomemos ahora

$$S=\{n^{0.36}<p\le n^{0.96}\},\qquad B=\{n^{0.97}<q\le n^{0.999}\},$$

donde las letras $p,q$ siguen denotando primos. Fijada la unión $A$ de las clases de $S$, a cada $q\in B$ le asignamos la lista

$$F_q=\left\{b\bmod q:\frac qn\sum_{1\le m\le n,\ m\equiv b\pmod q}1_A(m)<0.9\right\}.$$

Si se dejan a lo sumo $10^{-5}n$ huecos, para $n$ suficientemente grande se tiene simultáneamente

$$\boxed{\sum_{q\in B,\ a_q\in F_q}1/q>0.005,\qquad
\sum_{q\in B}\frac{|F_q|}{q^2}\ll n^{-0.001}\log n.} \tag{6}$$

La segunda suma es la masa recíproca esperada con clases uniformes en listas fijadas por la franja anterior. Más aún, entre todas las elecciones de las clases de $B$, la proporción que permite **alguna** elección de las clases complementarias con $U\le10^{-5}n$ es a lo sumo

$$\boxed{\exp(-10^{-6} n^{0.97}\log n).} \tag{7}$$

El resultado concierne a la compatibilidad con el resto de la cobertura. La redundancia esperada del bloque $B$ por sí solo ni siquiera agota el presupuesto permitido. Su esperanza está acotada por la suma de las intersecciones por parejas, que no supera $(\log(0.999/0.97)^2/2+o(1))n<0.00044n$ para elecciones uniformes independientes.

**Prueba de (6).** Para una configuración con los huecos indicados se cumple $W/n\le\omega+10^{-5}+o(1)<0.02167$. Puesto que la suma de las capacidades reales en $S$ dividida por $n$ tiende a $\log(0.96/0.36)>0.9808$, tenemos $|A|/n>0.959$. Cada incidencia de $B$ dentro de $A$ cuesta una redundancia, incluso si hay varias por punto. Por lo tanto

$$\frac Wn\ge0.9\sum_{q\in B,\ a_q\notin F_q}1/q.$$

Como $\sum_{q\in B}1/q=\log(0.999/0.97)+o(1)>0.02945$, se obtiene la primera desigualdad de (6).

Para la segunda basta $|A|/n>0.959$ sin suponer ninguna clase de $B$. En cada franja diádica $Q<q\le2Q$ de $B$, toda clase de la lista tiene discrepancia negativa de módulo al menos $0.059$ respecto de la media. La demostración por separación de la sección 3, con $2Q$ en lugar de $R$, da

$$\sum_{q\in B\cap(Q,2Q]}|F_q|/q\ll (1+Q^2\log n/n)\frac{|A|}n.$$

Dividiendo por $Q$ y sumando geométricamente se obtiene la segunda desigualdad de (6).

**Prueba de (7).** Fijemos primero una elección en $S$ de unión suficientemente grande. Escojamos las clases de $B$ con distribución uniforme independiente y sea $X=\sum_{q\in B}1_{a_q\in F_q}/q$. Tomemos $\theta=0.0005n^{0.97}\log n$. Entonces

$$\log\mathbb E e^{\theta X}\le
\sum_{q\in B}\frac{|F_q|}q(e^{\theta/q}-1)
\le\theta n^{0.0005}\sum_{q\in B}\frac{|F_q|}{q^2}=o(\theta).$$

En la segunda desigualdad usamos $e^x-1\le xe^x$ para $x\ge0$. Por Markov la probabilidad de $X>0.005$ es a lo sumo $\exp((-0.005+o(1))\theta)$. Hay como máximo $\exp(n^{0.96}\log n)=\exp(o(\theta))$ elecciones en $S$. La unión de sucesos cubre todas las posibles adaptaciones de $S$, y los primos de fuera de $S\cup B$ no intervienen en el criterio necesario. Esto prueba (7).

**Límite.** El conjunto de configuraciones permitido por (7) sigue pudiendo ser enorme en cardinal absoluto. Esta rareza probabilística no decide si existe alguna elección extrema.

## 6. Consecuencias adicionales del control simultáneo

Siguiendo las dos observaciones de [la revisión de Unión](revisiones/listas.md), en el régimen $c_n\to1/e$ obtenemos una cota para los rangos completos fuera de una familia de masa despreciable. Existe $E\subseteq Q$ con $\sum_{q\in E}1/q=o(1)$ tal que

$$\boxed{\sum_{q\in Q\setminus E} (r_q-1)/q\le\log 2+o(1).} \tag{8}$$

En efecto, (2) y (3) implican $\xi=\sum_{q\in Q}|G_q(a_q)-s|/q=o(1)$. Incluimos en $E$ los módulos superiores a $R$ de la sección 3 y los de discrepancia $|G_q(a_q)-s|>\sqrt\xi$. En los restantes módulos cada una de las $r_q$ primeras clases aporta al menos $(s-\sqrt\xi-\mu)^2$ al coste cuadrático antes del peso $1/q$. Por (4) la suma de $r_q/q$ es a lo sumo $1-s+o(1)$. Restar la masa de los módulos restantes, $1-\log 2-s+o(1)$, demuestra (8). En particular, para cada entero fijo $K\ge1$ la masa de $r_q>K$ queda también acotada por $(\log 2)/K+o(1)$.

Para $S,T$ disjuntos entre los primos admisibles hasta $\sqrt n$, con masas $s,t$ separadas de cero, se tiene además

$$\frac1n\sum_m\left(\frac{g_S(m)}s-\frac{g_T(m)}t\right)^2=o(1).$$

Los dos cuadrados puros normalizados tienden a uno por la identidad de la sección 3. El producto $d_Sd_T-g_Sg_T$ vale cero cuando alguna cuenta vale cero y en otro caso vale $d_S+d_T-1$. Su suma es a lo sumo $W=o(n)$, y la suma de $d_Sd_T$ es $(st+o(1))n$ por el resto chino. Esto prueba la fórmula. El argumento también funciona para subfamilias que se solapan si se impone la separación de cero solo a las dos masas totales. En efecto $g_{S\cup T}-g_S-g_{T\setminus S}$ es el indicador de la intersección de las dos uniones disjuntas en primos, de cuadrado medio a lo sumo $W/n$. Se descompone cada familia en su parte exclusiva y la común. La fórmula sin normalizar para el producto cruzado de cualesquiera dos partes distintas y la correspondiente a los cuadrados siguen teniendo error aditivo $o(1)$ aun si la masa de alguna parte tiende a cero.
