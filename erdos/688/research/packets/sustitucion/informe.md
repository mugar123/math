# B-200 · Recuperar la cobertura con error aditivo que tiende a cero

Orquestador, 26 de diciembre de 2026. Base `3720ddadf0faf6886f6fc0d1f789d1c24b761e16`, copia `6c21a4af0752e268879bccd586f8d697cfe0c873`, versiones 40/6/69. Prueba de autor para lectura independiente. Se estudia un criterio de cobertura para el #688, sin hipótesis de aleatoriedad en las clases admitidas ni en las del perfil que sirve de comparación.

## 1. Resultado

Sean $0<\kappa<1/2$ racional fijo, $I=\{1,\ldots,n\}$ y $P$ un conjunto de $N$ primos en $[n^\kappa,n^{1-\kappa}]$. Cada primo $p$ tiene un menú no vacío de residuos admisibles, que puede ser el conjunto completo. Una elección $a$ asigna una de sus clases a cada primo. Escribo $X_{p,z}(x)=1_{x\equiv z\bmod p}$, $D_R^a=\sum_{p\in R}X_{p,a_p}$, $s_R=\sum_{p\in R}1/p$, $s=s_P$, $E=n^{-1}\sum_{x\in I}$. Para pesos racionales $0\le h(x)\le1$ fijados antes de escoger la palabra, el valor de una elección es
$$
 V(a)=E h\,1_{D_P^a>0}.
$$
Se permiten por ejemplo los indicadores de los huecos dejados por otros primos. Toda la familia de menús, los pesos, $P,n$ y la precisión son datos comunes. Los pesos y los menús pueden ser adversarios.

Sean $L=\lfloor\log_2 n\rfloor$, $\ell=\lceil\log_2(L+1)\rceil$ y $1\le H\le L/\ell$ entero. Construyo una familia determinista de palabras y una regla que devuelve una elección válida por palabra. Para $n$ suficientemente grande en función de $\kappa$ se tiene lo siguiente.

* Para cada $a$ hay una palabra formada con **sus propias clases** que devuelve $b$ con
$$
 V(b)\ \ge\ V(a)- C_\kappa s/H .                                      \tag{1}
$$
La garantía es sobre el valor total. Las posiciones cubiertas por $b$ pueden ser distintas.
* En general hacen falta como máximo $O_\kappa(N\sqrt{H\ell/L})$ clases de $a$. El logaritmo del número de palabras, incluidos todos los índices auxiliares, es
$$
 O_\kappa(N\sqrt{H L\ell}).
$$
* Si todos los primos son $\le\sqrt n$ bastan $O_\kappa(NH\ell/L)$ clases y
$$
 \log\#\{\text{palabras}\}=O_\kappa(NH\ell).                          \tag{2}
$$
La misma conclusión vale con un coste en la constante cuando se conoce de antemano una cota $E h(D_P^a)^2\le C s$ para el perfil que se desea alcanzar. En esta última interpretación la garantía se pide en la subfamilia que satisface la hipótesis, y las salidas pueden ser perfiles cualesquiera de los menús.

La regla es polinómica en $n$ y en el tamaño binario de los datos **por palabra**. Los algoritmos empleados son racionales. Si $H=\ell$, el error es $O_\kappa(s/\log\log n)$, frente a una longitud de $O_\kappa(N\sqrt{\log n}\log\log n)$ bits en general y $O_\kappa(N(\log\log n)^2)$ antes de la raíz. En ambos casos se lee una fracción de clases que tiende a cero. La garantía de existencia se aplica tras fijar los datos comunes. No se afirma que la misma palabra sirva a distintos perfiles o pesos.

**Por qué probar esta variante.** La [aproximación por el factor 39/25](../penalizacion/alcance.md) usa un número de clases menor en las bandas bajas que cubre. Su error multiplicativo no da una aproximación aditiva arbitraria cuando la pérdida mínima está separada de cero. Tampoco se extiende directamente a la zona alta. La primera tentativa aquí fue actualizar los primos uno a uno manteniendo un estimador del espacio libre entre las clases restantes. El estimador es preciso sobre una fila fijada, pero una historia de cambios dependiente de sus propias observaciones podría invalidarlo. La solución usa muestras nuevas en pocas etapas. Dentro de cada etapa se vigila la coincidencia entre las propuestas de los distintos primos. En la zona alta incluso las clases verdaderas pueden coincidir mucho. Una primera muestra deja suficiente control de ese segundo momento.

## 2. Un estimador racional con soporte finito

Fijo
$$
 k=\lfloor\kappa L/32\rfloor,\quad \theta=8\ell/k,\quad r=1-\theta,\quad t=1-r^2,
$$
para $n$ tan grande que $k>0$ y $0<\theta<1/2$. Sea $Z\sim{\rm Bin}(k,t)$ y pongo
$$
 W_j=(-r/\theta)^j\,\mathbb P(Z\ge j), \qquad j\ge0 .
$$
En particular $W_0=1$, $W_j=0$ para $j>k$ y, para todo $j$,
$$
 |W_j|\le E_Z(r/\theta)^Z=(1-t+tr/\theta)^k\le 3^k=:B\le n^{\kappa/16}.
$$
La letra $E_Z$ denota aquí esperanza sobre $Z$. Las probabilidades se calculan sumando el binomio racional. Es una inversión binomial suavizada, emparentada con los estimadores de Good y Toulmin y con la idea del [§2 de B-180](../primer_acierto/informe.md). Doy la demostración para estos pesos, sin usar ningún resultado de estimación como caja negra.

Si $K\sim{\rm Bin}(d,\theta)$, escribo $q_d=\mathbb E W_K$. Entonces
$$
 q_0=1,\qquad |q_d|\le r^{k+1}/\theta\le L^{-6} \qquad(d\ge1).       \tag{3}
$$
En efecto, para $d\ge1$ la suma alternada parcial del binomio da
$$
 q_d=r^d\,\mathbb E\sum_{j=0}^{Z}(-1)^j\binom dj
    =r^d\,\mathbb E(-1)^Z\binom{d-1}Z.
$$
Para $|z|\le1$ la serie siguiente converge absolutamente y
$$
 \sum_{d\ge1} q_d z^{d-1}
  =\frac{r}{1-rz}\left(1-\frac{t}{1-rz}\right)^k
  =\frac{r^{k+1}}{1-rz}\left(\frac{r-z}{1-rz}\right)^k .
$$
El cociente entre paréntesis tiene módulo uno en el círculo unidad. Se acota cada coeficiente integrando sobre ese círculo y usando $|1-rz|\ge\theta$. Para la última desigualdad de (3) basta $r^k\le e^{-8\ell}$ y $1/\theta\le L$. El valor de $Z$ nunca se sortea en la construcción. Solo se usan sus probabilidades.

## 3. Consultas simultáneas frente a una historia fija

Supongamos que los primos que quedan son $R\subseteq P$, con sus clases verdaderas $a$, y que $0\le f\le1$ es el peso aún disponible. Todavía no hemos cambiado las clases de $R$. Queremos saber cuánto puede cubrir una propuesta $z$ para $p$ si se conservan **todos los demás** primos de $R$. Defino
$$
 A_{p,z}= E f X_{p,z}1_{D^a_{R\setminus\{p\}}=0}.
$$
Marco independientemente cada primo de $R$ con probabilidad $\theta$. La palabra revela la lista de primos marcados $S$ y sus clases verdaderas. Pongo
$$
 \widehat A_{p,z}= E f X_{p,z} W_{D^a_{S\setminus\{p\}}}.
$$
Se quita siempre la propia etiqueta, también si ha sido marcada. Por (3) y $pE X_{p,z}\le1+p/n\le2$, el sesgo en $p\widehat A_{p,z}$ es a lo sumo $2L^{-6}$. Más aún, salvo probabilidad $\le n^{-10}$ para $n$ suficientemente grande,
$$
 \max_{p\in R,\ z<p} p\,|\widehat A_{p,z}-A_{p,z}|\le L^{-2}.           \tag{4}
$$
Cuando $R$ es vacío se toma máximo cero.

**Prueba.** Fijar $p,z$ y separar los puntos con $d=D^a_{R\setminus\{p\}}>L^3$. Allí el valor buscado es cero. Salvo probabilidad $\le n\exp(-\theta L^3/8)$, en todos ellos el grado marcado supera $k$ y el estimador vale exactamente cero. Se usa $k<\theta L^3/2$ y la cota binomial de cola inferior. Esta separación es solo para la prueba.

En los demás puntos el cambio de la marca de $q\ne p$ tiene efecto a lo sumo
$$
 c_q=2B p E\,1_{d\le L^3}X_{p,z}X_{q,a_q}.
$$
Por el resto chino $c_q\le 2B(1/q+p/n)$ para cada $q$ y por tanto $\max c_q\le4B n^{-\kappa}$. Por la restricción de grado,
$$
 \sum c_q\le4B L^3,\qquad \sum c_q^2\le16 B^2 L^3 n^{-\kappa}.
$$
La desigualdad de diferencias acotadas con tolerancia $1/(2L^2)$ da probabilidad de fallo a lo sumo $2\exp(-n^\kappa/(32 B^2 L^7))$. Se aplica a la parte de grado bajo, cuyo sesgo frente al valor buscado está acotado por $2L^{-6}$. Ambas probabilidades permiten sumar sobre las $\le n^2$ consultas. Para las desigualdades probabilísticas basta la estimación exponencial de las diferencias de la martingala de revelación. Una diferencia centrada, de intervalo de longitud $c_q$ condicionalmente a las anteriores, tiene momento exponencial a parámetro $y$ acotado por $\exp(y^2 c_q^2/8)$ por convexidad, y se optimiza $y$ después de multiplicar. Para una binomial de media $\mu$ se obtiene $\mathbb P(K\le\mu/2)\le e^{-\mu/8}$ por Markov sobre $2^{-K}$.

El suceso (4) se garantiza **condicionado a todo el pasado** al usar una lista recién sorteada. No se toma una unión sobre todas las historias posibles.

## 4. Propuestas de reemplazo que no se estorban demasiado

Se fija una probabilidad $\alpha\in(0,1]$ de pasar al siguiente estado en esta etapa para cada etiqueta restante. Solo se dispone de las estimaciones $\widehat A$ de §3 y del peso $f$. Para una propuesta integral $z=(z_p)_{p\in R}$ defino
$$
 A(z)=\sum_{p\in R} A_{p,z_p},\qquad
 \widehat A(z)=\sum_{p\in R}\widehat A_{p,z_p},\qquad
 J(z)=E f\binom{D_R^z}{2}.
$$
El término $J$ es observable sin las clases ocultas. Si elegimos cada $z_p$ por separado para maximizar $\widehat A_{p,z}$, muchas filas podrían ir a los mismos huecos. Para evitarlo construyo determinísticamente $z$ con
$$
 \widehat A(z)-\alpha J(z)\ \ge\
 \widehat A(a)-\frac{\alpha}{2}E f(D_R^a)^2-\frac1n.                     \tag{5}
$$
La comparación se mantiene para cualquier vector de clases admitidas en el lado derecho.

Para ello tomo distribuciones $y_{p,z}$ sobre cada menú y $F_y=\sum_{p,z} y_{p,z}X_{p,z}$. Uso la función cóncava
$$
 \Phi(y)=\sum_{p,z}y_{p,z}\widehat A_{p,z}-\frac{\alpha}{2} E f F_y^2 .
$$
Se empieza en un vértice, por ejemplo el de las menores clases. En el paso $j=0,1,\ldots$ se elige un vértice $v$ que maximiza la derivada linealizada. Por primo se maximiza $\widehat A_{p,z}-\alpha E f F_y X_{p,z}$, eligiendo el residuo menor en los empates. Con $\lambda_j=2/(j+2)$ se cambia $y$ por $(1-\lambda_j)y+\lambda_j v$. Si $u_j$ es la distancia en valor al máximo de $\Phi$,
$$
 u_{j+1}\le(1-\lambda_j)u_j+\tfrac12\lambda_j^2 n^2.
$$
En efecto, la derivada en la dirección elegida es al menos la distancia al máximo por concavidad y el resto es $-\alpha\lambda_j^2E f(F_v-F_y)^2/2$. Basta $|F_v-F_y|\le |R|\le n$. El primer paso da $u_1\le n^2/2$ y por inducción $u_j\le2n^2/(j+2)$ para $j\ge1$. Tras $2n^3$ pasos el error es a lo sumo $1/n$.

Para ver el redondeo, sortéense por un instante los residuos con esas probabilidades, independientemente por primo. La esperanza de $J$ es
$$
 \frac12 E f\left(F_y^2-\sum_p\left(\sum_z y_{p,z}X_{p,z}\right)^2\right)
 \le \frac12 E f F_y^2.
$$
Por tanto el valor medio de $\widehat A(z)-\alpha J(z)$ es al menos $\Phi(y)$. Fijamos las clases por primo en orden creciente para maximizar la esperanza restante, siempre entre opciones de peso positivo y con desempate por el menor residuo. Evaluar la esperanza solo pide sumas por clase y parejas de primos. Se obtiene (5), pues el vértice de $a$ era una posibilidad en el problema cóncavo.

**Coste.** Los parámetros de §2 son racionales de longitud polinómica. Las potencias y colas binomiales son sumas de a lo sumo $k+1$ términos de longitud polinómica. En $j$ pasos un denominador común de $y$ divide $\prod_{i<j}(i+2)$, con $O((j+1)\log(j+2))$ bits. Las evaluaciones y comparaciones se rehacen con esas coordenadas y los datos de entrada. Las fracciones evaluadas no se reincorporan al estado. En cada etapa $f$ es $h$ multiplicado por una indicadora. Así se preserva coste polinómico en bits por palabra. El número de pasos es deliberadamente conservador.

## 5. Qué se pierde en una etapa

Considérese la elección intermedia que mantiene las clases ya fijadas y usa $a$ en $R$. Su valor actual es $V_{\rm viejo}$. El peso $f$ es $h$ donde no hay acierto de ninguna clase ya fijada y cero en los demás puntos. El algoritmo no conoce $V_{\rm viejo}$. Una vez calculada la propuesta $z$ de §4, cada primo de $R$ se elige para su sustitución con probabilidad $\alpha$, de forma independiente de las demás selecciones y de la propuesta dada la historia. A los elegidos les fijamos definitivamente la clase propuesta y los retiramos de $R$. El resto conserva por ahora sus clases verdaderas. Sea $V_{\rm nuevo}$ el valor de esta elección intermedia.

El cálculo esencial es
$$
 \mathbb E_{\rm selección}(V_{\rm nuevo}-V_{\rm viejo})
 \ge \alpha\big(A(z)-A(a)\big)-\alpha^2 J(z)
                -\frac{\alpha^2}2 E f D_R^a(D_R^a-1).                   \tag{6}
$$
Se puede comprobar punto por punto, escribiendo $d=D_R^a(x)$.

* Cuando $d=0$ se gana la unión de las filas seleccionadas que cubren el punto. Su probabilidad es al menos $\alpha D_R^z(x)-\alpha^2\binom{D_R^z(x)}2$ por las dos primeras sumas de inclusión y exclusión. Los sumandos de $A(z)$ en este punto corresponden a **todas** esas filas.
* Cuando $d=1$, sea $p$ la única etiqueta que acierta. Se pierde como máximo $\alpha(1-X_{p,z_p}(x))$. Es exactamente la contribución a $\alpha(A(a)-A(z))$ antes de multiplicar por el peso. No se cuenta una fila propuesta distinta de $p$ como reparación segura.
* Cuando $d\ge2$ solo hay pérdida si se eligen todas las etiquetas que aciertan. La probabilidad es a lo sumo $\alpha^2\binom d2$. En ese punto tanto $A(a)$ como $A(z)$ tienen contribución cero.

Los cargos de parejas que se han incluido en puntos donde no son necesarios tienen el signo favorable para esta minoración. En el suceso (4) todo vector $z$ verifica $|\widehat A(z)-A(z)|\le L^{-2}s_R$, incluido el verdadero. De (5) y (6),
$$
 \mathbb E_{\rm selección}(V_{\rm viejo}-V_{\rm nuevo})
 \le 2\alpha L^{-2}s_R+\alpha/n+\alpha^2 E f(D_R^a)^2.                \tag{7}
$$
La muestra de §3 es independiente de la selección de esta etapa y nueva respecto al pasado. En su fallo se puede cobrar uno adicional, de modo que (7) sigue siendo válida en esperanza sobre ambas fuentes de azar añadiendo $n^{-10}$. No hay que codificar $A(a)$ ni las mediciones del verdadero grado.

## 6. Cómo repartir las etapas y sus muestras

El método general utiliza una probabilidad inicial $\beta\in(0,1]$ y $m\ge1$ etapas. Se marcan primero primos $S_0\subseteq P$ con probabilidad $\beta$ independiente por primo, se revelan sus clases y se dejan fijadas. No se ha modificado la elección verdadera. Sean $R_0=P\setminus S_0$ y $f_0=h\,1_{D_{S_0}^a=0}$. La razón para empezar así es
$$
 \mathbb E E f_0(D_{R_0}^a)^2
    =E h(D_P^a)^2(1-\beta)^{D_P^a}
    \le 2s/\beta .                                                  \tag{8}
$$
En cada punto de grado $d$ el peso desaparece si se marca cualquiera de sus aciertos. Se usa $d(1-\beta)^d\le1/\beta$ y $E D_P^a\le2s$. Si hay una cota previa $E h(D_P^a)^2\le C s$, se omite la fase inicial y sustituyo $2s/\beta$ por $C s$. Para $p\le\sqrt n$ esto es automático. En efecto
$$
 E (D_P^a)^2\le 2s+s^2+N^2/n\le 2s+2s^2=O_\kappa(s).
$$
El resto chino controla términos con dos primos distintos, $N/\sqrt n\le s$ y la suma recíproca en la banda fija es acotada por Mertens.

Se numeran las etapas en orden decreciente $j=m,m-1,\ldots,1$. Para cada primo restante se sortea independientemente una sola vez su etapa $J_p$ según
$$
 \mathbb P(J_p=j)=(2j-1)/m^2.
$$
El algoritmo utiliza las etapas futuras solo al llegar a ellas. Es equivalente revelar al final de cada etapa si se elige un primo que todavía quedaba, con probabilidad
$$
 \alpha_j=(2j-1)/j^2\le2/j,
$$
pues el suceso de que quede al empezar la etapa $j$ es $J_p\le j$, de probabilidad $(j/m)^2$. **Primero** se leen las marcas nuevas de §3, se calcula (5) y **luego** se consulta la selección de esta etapa. La muestra no incluye productos de selecciones futuras. Se guarda la etapa en la palabra, pero no se utiliza para calcular la propuesta antes del momento indicado. La última etapa retira todas las etiquetas restantes.

Escribo $R_j,f_j$ para el conjunto y el peso al entrar en la etapa $j$. Para $j=m$ son $R_0,f_0$ de la fase inicial. Siempre $0\le f_j\le f_0$. Condicionalmente a $S_0$,
$$
 \mathbb E s_{R_j}=(j/m)^2s_{R_0},\quad
 \mathbb E E f_j(D_{R_j}^a)^2\le (j/m)^2 E f_0(D_{R_0}^a)^2.            \tag{9}
$$
Para la segunda desigualdad se quita la dependencia de los pesos mediante el mayorante $f_0$, se desarrolla el cuadrado y se observa que una pareja de primos distintos sobrevive con probabilidad $(j/m)^4$. No se condiciona a las clases propuestas en pasos anteriores en esta cuenta.

Se suman (7) y su probabilidad de fallo sobre las etapas, y se emplean (8)–(9). Como $\sum_j\alpha_j(j/m)^2=1$ y $\sum_j\alpha_j^2(j/m)^2\le4/m$, para la salida final $b$ resulta
$$
 \mathbb E[V(a)-V(b)]
 \le 2s/L^2+m/n+m n^{-10}+
 \begin{cases}
  8s/(m\beta),&\text{método general},\\
  4Cs/m,&\text{con control previo}.
 \end{cases}                                                       \tag{10}
$$
Una distribución uniforme de las etapas habría introducido una suma armónica en lugar de la cota $4/m$. Las estimaciones de §3 usan las clases originales de $R_j$ en cada etapa, aunque una etiqueta ya se haya leído y vuelto a ocultar.

## 7. Presupuesto de la palabra

En el método general tomo $m=\lceil\sqrt{HL/\ell}\rceil$, $\beta=H/m$. En el de segundo momento previo tomo $m=H$, $\beta=0$. Son comparaciones racionales o de cuadrados. Por $1\le H\le L/\ell$ siempre $m\ge H$, de modo que $\beta\le1$. Si $N>0$, $s\ge n^{\kappa-1}$, luego los términos $m/n+m n^{-10}$ de (10) son $o_\kappa(s/H)$. El caso vacío ni siquiera requiere una palabra.

La palabra consta de la etapa de cada primo de $P$ (se ignora para los de $S_0$) y de las listas $S_0,S_m,S_{m-1},\ldots,S_1$ con las clases originales de sus miembros. Cada $S_j$ para $j\ge1$ debe estar contenido en $R_j$. Se permiten repeticiones de un primo de una lista a otra, con la misma clase. No se envían las propuestas. Cada nuevo peso se calcula tachando las posiciones de las clases que se fijan. Los sorteos se utilizan para demostrar la existencia de una palabra, no para calcular la salida de una palabra dada.

Hay dos detalles para convertir la media en una palabra corta.

1. Si $N\le n^{\kappa/2}$ basta una única palabra vacía. Se maximiza por separado $E h X_{p,z}$ en cada primo. El coste de haber contado dos veces o más se acota para cualquier elección por
$$
 E\binom {D_P^a}2\le(s^2+N^2/n)/2\le s N n^{-\kappa}.
$$
Aquí $s\le N n^{-\kappa}$ y $N\le s n^{1-\kappa}$. La diferencia con el verdadero máximo es pues $o_\kappa(s/H)$.
2. En otro caso se restringe la longitud total de las listas a $\lceil 2N(\beta+m\theta)\rceil$. El número de entradas está dominado por la suma de las marcas de la fase inicial y de las $m$ muestras independientes hechas en todo $P$ antes de descartar las entradas que no estén en $R_j$. Es una suma de Bernoulli independientes de media $\mu=N(\beta+m\theta)$. La probabilidad de superar el tope es $\le\exp(-\mu/3)$ por la desigualdad exponencial para Bernoulli, usando $\mathbb E 2^{\#\text{marcas}}\le e^\mu$. Es menor que $n^{-10}$ para $n$ grande, pues $N>n^{\kappa/2}$ y $\theta\gg_\kappa \ell/L$. En la demostración se sustituyen las palabras largas al terminar por una palabra válida fija sin marcas. Esto cuesta a lo sumo $n^{-10}$ en la esperanza de (10), incluso si en algún caso se habría mejorado mucho el perfil original. No se afirma que la ley de etapas después de esa modificación conserve la independencia usada en (6).

Por (10), alguna palabra de longitud admitida verifica (1). Cada entrada se codifica como un triple de etapa, primo y residuo en $O(\log n)$ bits, con posiciones vacías permitidas hasta el tope. Es suficiente dar las etapas de los primos en su orden habitual en $O(N\log(2m))$ bits adicionales. Se conserva solo lo coherente y se producen las palabras también por enumeración de todas las cadenas de esa longitud, sustituyendo cadenas no válidas por la palabra por defecto. El factor $\beta+m\theta$ es $O_\kappa(\sqrt{H\ell/L})$ en general y $O_\kappa(H\ell/L)$ con control previo. Se obtienen ambas longitudes anunciadas.

## 8. Qué aporta al problema 688

### 8.1. Umbral exacto en una franja fija

Tomo $h=1$, todas las clases disponibles, $P=(n^u,n^v]\cap\mathbb P$ con $0<u<v<1$ fijos y $H=\ell$. Sea $w_*=\min_a E(D_P^a-1)_+$ y $R_n$ la menor pérdida entre las salidas. En todo perfil $E D_P^a=s+O(N/n)$, de modo que
$$
 w_*\ \le\ R_n\ \le\ w_*+O_\kappa(s/\ell+N/n)=w_*+o(1).              \tag{11}
$$
Se usa $\kappa$ fijo menor que $\min(u,1-v)$. En particular, el criterio por límite inferior sobre estas salidas tiene **exactamente** el mismo umbral que el mínimo libre en esa banda. Si $\liminf R_n\ge \rho$ y $e^{-1-\rho}<u$, la [cota de capacidad](../penalizacion/informe.md) da
$$
 \limsup_n\varepsilon_n\le e^{-1-\rho}.
$$
En efecto, para cada corte fijo $c$ entre ese exponencial y $u$, la pérdida de la franja sería a lo sumo $\log(1/c)-1+o(1)$ en toda cobertura, contradicción. La monotonía en el corte permite emplear el supremo aunque no se alcance.

En concreto, para $u=0{,}36$ y $v=0{,}48$ bastaría $\liminf R_n\ge 0{,}021651248$ para pasar estrictamente por debajo de $0{,}36$. La diferencia decisiva es $\log(25/9)-1=0{,}02165124753198\ldots$ y se certifica por la serie de $\operatorname{atanh}$. En esta banda $\log\#\{\text{palabras}\}=O(n^{0{,}48}(\log\log n)^2/\log n)$ por la cota elemental sobre el número de primos. En [B-197](../penalizacion/alcance.md) la potencia era solo $0{,}22$ y el umbral suficiente $0{,}033776$. Las dos reducciones tienen ventajas distintas.

### 8.2. También sobre los huecos

Sea $h_*(n;u,v)$ la menor fracción de huecos para los primos entre $n^u$ y $n^v$, y sea $H_n(u,v)$ el mínimo correspondiente en las salidas. El argumento con el peso uno da $H_n(u,v)-h_*(n;u,v)\to0$ para toda banda fija interior, incluso si $u>1/2$. Más generalmente vale para la fracción de huecos que queda en un subconjunto prescrito de $I$, siempre normalizada por $n$.

Si $0<u<v<1$, la cola $(n^v,n]$ aporta como máximo $\log(1/v)+o(1)$ en esa escala. Luego
$$
 H_n(u,v)-\log(1/v)-o(1)\le h_*(n;u,1)\le H_n(u,v).
$$
La segunda desigualdad usa que se pueden añadir clases. Al tomar límites inferiores en $n$ y luego $v\uparrow1$ se obtiene
$$
 \liminf_n h_*(n;u,1)=\lim_{v\uparrow1}\liminf_n H_n(u,v).
$$
De aquí saldría una exclusión de cortes si se probara una separación positiva que pague el coste de la cola. Esta estimación no acredita una cobertura exacta aun si el límite de la derecha fuese cero. Tampoco da la escala $1/\log n$ que se necesita para aplicar directamente la reparación de los huecos con primos adicionales.

### 8.3. Alcance y siguiente obstáculo

Quedan abiertas las dos preguntas de Erdős. El ahorro es logarítmico en el exponente del coste de enumeración. La prueba no da un nuevo límite inferior de pérdida ni una mejora de $1/e$. La familia puede seguir siendo exponencialmente grande. Un algoritmo por palabra que gestione todas las decisiones en menos datos no fuerza por sí mismo la dispersión de los cruces. Para una mejora adicional en el tamaño, el primer obstáculo es el coste de estimar el evento de grado cero con una probabilidad de marca mucho menor que $1/\log n$. Otra posibilidad es aprovechar que para calcular la propuesta solo se usan las consultas de la misma etapa, junto con un único peso ya fijado.

## 9. Procedencia, controles y relevo

Se han usado la [inversión para primeras clases](../primer_acierto/informe.md), el [alcance de B-180](../primer_acierto/alcance.md), el [argumento de B-190](../recuperacion/alcance.md), el [contraste de B-197](../penalizacion/alcance.md) y el [obstáculo de capacidad](../../../docs/research/bottleneck-brief.md). Se trata de una derivación dentro del proyecto. No se reivindica prioridad bibliográfica del estimador ni de la actualización por derivadas. El cálculo de §2 parte de la inversión binomial y se verifica directamente. La forma de (5), la comparación (6) con retirada de una etiqueta, el calendario cuadrático y el uso de (8) permiten sacar la estimación de cobertura sin una hipótesis sobre el grado máximo.

El [programa](verificar.py), con Python ordinario y con optimización, verifica por fracciones 336 identidades de la inversión, 220 leyes de sustitución por enumeración de los subconjuntos, 150 casos del calendario y del descarte inicial y el intervalo del logaritmo en §8.1. En un ejemplo con $n=11$ y $P=\{2,3,5,7\}$ ejecuta los $2n^3$ pasos de (5), el redondeo por esperanzas condicionadas y la selección independiente. La variación esperada es $-3/44$. El error real de las consultas en esta muestra pequeña es mayor que cuatro en la normalización por fila. El test usa ese error observado en la versión finita de (7). No es un ejemplo de precisión asintótica ni del valor del mínimo buscado.

En el modo `--self-test`, dos propuestas van al mismo hueco, con $\alpha=3/4$. Sin el pago simultáneo de parejas, (6) exigiría $15/16\ge3/2$. El fallo se señala con código 10. Los controles de autor a pequeña escala se han contrastado con `tools/verification/packet_gate.py`, sin advertencias. El paquete se entrega para revisión independiente. El enunciado aún no ha sido formalizado en Lean.
