# B-203 · Aproximación de la cobertura con un ahorro de potencia

Orquestador, 26 de diciembre de 2026. Base `8ec808bfcb5dcf9ca166417e96e60db54d9934d9`, copia `6f10a3b862465bd7fd79981361f3207955817de0`, versiones 44/6/74. Prueba de autor para lectura independiente. Se conserva el problema de [B-200](../sustitucion/alcance.md) con una tolerancia arbitraria **fijada antes de $n$**.

## 1. Resultado

Sea $\kappa\in(0,1/2)$ racional fijo. En $I=\{1,\ldots,n\}$ usamos la media $E=n^{-1}\sum_{x\in I}$. Sea $P$ un conjunto de $N$ primos en $[n^\kappa,n^{1-\kappa}]$, con menús no vacíos de clases admitidas, posiblemente completos. Se elige una clase por primo. Sean $s=\sum_{p\in P}1/p$, $X_{p,z}(x)=1_{x\equiv z\bmod p}$, $D_R^a=\sum_{p\in R} X_{p,a_p}$ y $D^a=D_P^a$. Para $0\le h(x)\le 1$ racionales prescritos,
$$
 V_h(a)=E h\,1_{D^a>0}.
$$

**Teorema.** Fijado $\epsilon>0$, existe $\delta=\delta(\kappa,\epsilon)>0$ y un algoritmo determinista que a partir de una palabra devuelve una elección válida en tiempo polinómico en $n$ y en el tamaño binario de los datos. Para todos los tamaños suficientemente grandes y toda elección $a$ hay una palabra formada con clases de $a$ y datos auxiliares que da una elección $b$ con
$$
 V_h(b)\ge V_h(a)-\epsilon s,\qquad
 \log\#\{\text{palabras}\}=O_{\kappa,\epsilon}((N n^{-\delta}+1)\log n). \tag{1}
$$
La familia, los menús, los pesos y el algoritmo de lectura se fijan antes de conocer $a$. La palabra puede depender de $a$. No hay condición de segundo momento ni necesidad de que $P$ quede por debajo de la raíz. Se aproxima el valor de la cobertura. No se recuperan necesariamente las clases originales ni los mismos enteros.

La prueba da para enteros pares $r$ suficientemente grandes
$$
 \delta=\frac{\kappa}{32(r+1)},\qquad
 \epsilon=O\left(\frac{(\log r)^2}{r}\right).
$$
Las constantes del coste y el umbral inicial en $n$ pueden depender de $r$. Al elegir $r$ fijo y $P=(n^u,n^v]\cap\mathbb P$ contenido en la banda del teorema, la longitud es $O_{\kappa,r}(n^{v-\delta})$ por la cota elemental del número de primos. En [B-200](../sustitucion/informe.md) se tenía un ahorro logarítmico y era posible tomar una precisión que mejoraba con $n$.

**Idea.** Intentar invertir la ausencia de aciertos con probabilidad de muestra $n^{-\gamma}$ hace enormes los coeficientes del estimador de B-200. Aquí se estiman solo polinomios de grado fijo. Una primera secuencia de consultas descubre, sin observar cada grado verdadero, un peso reducido $F\le h$ que pierde poca masa y bajo el cual el momento de orden $r$ de $D^a$ queda acotado. Se aproxima entonces la ausencia por un polinomio. El error podría concentrarse en las clases propuestas por el algoritmo. Para evitarlo se cobra explícitamente el cuadrado de su grado. El calendario de cambios también se modifica para que sus índices no agoten la longitud permitida por (1).

## 2. Qué permite estimar una muestra

Fijo $r$ par, que será constante al crecer $n$, y pongo
$$
 \gamma=\frac{\kappa}{16(r+1)},\qquad
 \theta=\frac{1}{\lceil n^\gamma\rceil},\qquad \eta=n^{-\gamma/5}.
$$

Sean $R\subseteq P$, $a$ la elección oculta, $f:I\to[0,1]$ un peso fijado y $G$ un polinomio racional fijo de grado $t\le r$. Para $p\in R$, $z\bmod p$, ponemos $d=D^a_{R\setminus\{p\}}$ como función de $x$ y
$$
 M_{p,z}(G,f)=p E f X_{p,z} G(d).
$$
Se marca cada primo de $R$ de forma independiente con probabilidad $\theta$ y se dan las clases originales de los marcados $S$. Si $(x)_i=x(x-1)\cdots(x-i+1)$ y $(x)_0=1$, escribimos $G(x)=\sum_{i=0}^t a_i(x)_i$ y estimamos
$$
 \widehat M_{p,z}(G,f)
  =p E f X_{p,z}\sum_{i=0}^t a_i (J)_i\theta^{-i},
 \qquad J=D^a_{S\setminus\{p\}}.
$$
Para todo $A>0$ fijo y salvo probabilidad $\le n^{-A}$ para $n$ grande, simultáneamente
$$
 |\widehat M_{p,z}(G,f)- M_{p,z}(G,f)|
 \le\eta\big(1+p E f X_{p,z}d^t\big).                                  \tag{2}
$$
Se admite cualquier número polinómico de pesos $f$ y un número fijo de polinomios, elegidos antes de las marcas de esta consulta. Pueden depender de todas las consultas anteriores. En particular la misma muestra permite comparar una tabla de pesos conocidos en una sola etapa.

**Prueba.** La esperanza del sumando interior es $G(d)$ por el momento factorial de la binomial. En los puntos de $d>n^{2\gamma}$ se tiene $\theta d\ge n^\gamma/2$. La cota exponencial para una binomial da
$$
 |J-\theta d|\le n^{-\gamma/4}\theta d
$$
salvo probabilidad $2\exp(-n^{\gamma/2}/6)$ por punto y etiqueta omitida. Esta cota se obtiene con $\mathbb E e^{vJ}\le\exp(\theta d(e^v-1))$ y $v=\log(1\pm n^{-\gamma/4})$ según la cola. En el suceso bueno cada factor $(J-j)/\theta$ para $0\le j<r$ es $d(1+O_r(n^{-\gamma/4}))$. La misma comparación con $d$ vale para los factores de $(d)_i$. El error puntual en el estimador es $O_G(n^{-\gamma/4}d^t)$. La unión necesita a lo sumo $n^2$ puntos y etiquetas.

Para la parte de grado $d\le n^{2\gamma}$, la magnitud del estimador puntual es $O_G(n^{3r\gamma})$ aun para la peor muestra. A consulta fija, cambiar una marca $q\ne p$ tiene efecto acotado por
$$
 c_q=C_G n^{3r\gamma} p E 1_{d\le n^{2\gamma}}X_{p,z}X_{q,a_q}.
$$
Por el resto chino $pE X_{p,z}X_{q,a_q}\le1/q+p/n\le2n^{-\kappa}$. Por la restricción de grado y $pE X_{p,z}\le2$, la suma de esas intersecciones truncadas y multiplicadas por $p$ es $\le2 n^{2\gamma}$. Luego
$$
 \sum c_q^2\ll_G n^{(6r+2)\gamma-\kappa}.
$$
La desigualdad de diferencias acotadas con tolerancia $n^{-\gamma/4}$, como en [B-200 §3](../sustitucion/informe.md), da probabilidad de fallo $\le2\exp(-c_G n^{\kappa-(6r+5/2)\gamma})$. El exponente interior es positivo. Las colas permiten tomar la unión sobre todas las consultas de la tabla. Sumando ambos errores y absorbiendo los factores fijos en $\eta$ queda (2). Los cortes en el grado de esta prueba no intervienen en el algoritmo.

## 3. Retirar poca masa y controlar un momento de orden alto

Escribo $d=D^a$, $Z(F)=E F d^r$ y $M_{p,z}(F)=M_{p,z}(x^r,F)$ con $R=P$ en §2, de manera que **el primer $d$ incluye a $p$ y el momento de la fila lo excluye**. En esta sección $F$ empieza en $h$ y solo puede disminuir. Sea $K\ge r$ entero fijo.

**Lema.** Con $O_r(\log^2 n)$ muestras nuevas de §2 se obtiene, en el suceso de estimaciones correctas, un peso racional $0\le F\le h$ para el cual
$$
 E(h-F)\le 4000\,s r/K,\qquad
 E F d^r\le 10s K^{r-1}.                                             \tag{3}
$$
Las consultas usan solo las clases marcadas y los datos comunes. No se conoce $Z(F)$ y no se decide la parada a partir de él.

### 3.1. De un tope por clase al momento

Si para todas las clases admitidas se tiene $M_{p,z}(F)\le 2T$ con $T\ge K^r$, sumamos las verdaderas con pesos $1/p$:
$$
 E F d(d-1)^r=\sum_{p\in P}p^{-1}M_{p,a_p}(F)\le2sT.
$$
Para $d>T^{1/r}\ge r\ge2$ vale $(d-1)^r\ge d^r/4$, pues $(1-1/r)^r\ge1/4$. En la parte de grado menor o igual a $T^{1/r}$ usamos $E d\le2s$. Por tanto
$$
 Z(F)\le 2s T^{1-1/r}+4T^{-1/r}(2sT)=10s T^{1-1/r}.                  \tag{4}
$$
El control de todas las clases se utiliza solo para alcanzar, en particular, las del perfil oculto.

### 3.2. Una etapa con umbral $T$

Se busca imponer $M_{p,z}\le2T$ al menor coste. Con una muestra se calcula $\widehat M$ para el peso actual. Formamos una lista $\mathcal C$ de las opciones $(p,z)$ con estimación al menos $T$. Mientras la lista sea no vacía, se realiza el paso que sigue. Al terminar el paso se pueden descartar opciones y **no se incorporan nuevas** hasta cambiar de umbral.

Denoto por $c=\sum_{(p,z)\in\mathcal C}1/p$ su masa y por $C(x)=\sum_{(p,z)\in\mathcal C}X_{p,z}(x)$ su grado. Una etiqueta puede aportar varias clases distintas, pero solo una acierta en cada punto. Así $C(x)\le N\le n$, $E C\le2c$. La estimación que permitió entrar o mantenerse en $\mathcal C$ implica $M_{p,z}(F)\ge T/2$ si $\eta\le1/32$. Toda opción descartada tenía $M_{p,z}<2T$ al salir y sigue cumpliendo el mismo tope por monotonía.

Para $\lambda\in\{0,1/(4n),\ldots,1\}$ pongo
$$
 F_\lambda=F(1-\lambda)^C
$$
con $0^0=1$. Una muestra **nueva** permite consultar $M_{p,z}(F_\lambda)$ para toda la tabla de pesos y todas las opciones de la lista. Elijo el primer $\lambda$ cuya sublista con estimación $\ge T/4$ tiene masa $\le c/2$. En $\lambda=1$ todas esas estimaciones son cero, porque el peso se anula en las filas de la lista. En $\lambda=0$ y en $1/(4n)$ todas pasan el umbral, ya que el factor de atenuación vale al menos $3/4$, el momento verdadero vale al menos $3T/8$ y se aplica (2). Así $\lambda'=\lambda-1/(4n)\ge\lambda/2>0$. En $\lambda'$ una masa mayor que $c/2$ tiene $M_{p,z}(F_{\lambda'})\ge T/8$ por (2).

Sustituimos $F$ por $F_\lambda$ y conservamos de $\mathcal C$ solamente las opciones con estimación $\ge T$ en ese mismo $\lambda$. Su masa es a lo sumo la mitad de la inicial. Al principio $c\le N$ y una lista no vacía tiene masa $\ge1/n$, de modo que $2\lceil\log_2 n\rceil+2$ pasos son suficientes. Al terminar, todas las clases cumplen el tope verdadero $2T$.

En cada paso
$$
\begin{aligned}
 E(F-F_\lambda)&\le2\lambda c,\\
 Z(F)-Z(F_\lambda)&\ge
    \lambda' E F_{\lambda'} C d^r
 \ \ge\ \lambda'\sum_{(p,z)\in\mathcal C}p^{-1}M_{p,z}(F_{\lambda'})
 \ \ge\ \lambda c T/32 .
\end{aligned}                                                       \tag{5}
$$
La primera desigualdad de la segunda línea usa $1-(1-\lambda)^C\ge\lambda' C(1-\lambda')^C$, válida incluso para $C=0$ por la serie geométrica. La segunda usa el grado sin retirar $p$ como mayorante del grado retirado. Por (5) el coste en peso de toda la etapa es a lo sumo $64 Z(F_{\rm entrada})/T$.

### 3.3. Todos los umbrales

Tomamos $T_j=2^j K^r$ para $j=0,\ldots,J$, con $J$ el primer índice tal que $T_J\ge n^r$. Se procesan en orden decreciente. Al inicio $M_{p,z}(h)\le2n^r$. Por (4), antes del paso de umbral $T$ se tiene $Z(F_{\rm entrada})\le10s(2T)^{1-1/r}$, incluso para el primer umbral. El coste total de peso es a lo sumo
$$
 1280s\sum_{j=0}^J T_j^{-1/r}
 \le \frac{1280s}{K}(1+r/\log 2)\le 4000s r/K.
$$
La última aplicación de (4) da el otro lado de (3). Todo el cálculo usa un número de muestras acotado de antemano por $(J+1)(2\lceil\log_2 n\rceil+3)$. Si en una palabra arbitraria se viola alguna regla de terminación, la salida por defecto son las menores clases admitidas. El control de tiempo se aplica también a esas palabras.

**Por qué atenuar en lugar de tachar de golpe.** Si muchas propuestas aciertan en los mismos puntos, sumar sus momentos puede atribuir a la eliminación de un solo punto todo el coste de sus filas. La tabla de valores de $\lambda$ descuenta precisamente ese solapamiento antes de la comparación en (5). No se necesita independencia entre las propuestas de los distintos primos.

## 4. Aproximar la ausencia después de retirar la cola

Sea $\ell_r=\lceil\log_2 r\rceil$ y elíjase
$$
 K=\left\lfloor \left(\frac{r}{100\ell_r}\right)^2\right\rfloor,\quad
 t=r/2,\quad \xi=r^{-20}.
$$
Suponemos $r$ par suficientemente grande para que $K\ge r$. En adelante se conserva el $F$ de (3). En particular
$$
 E F d^2\le K E d+ K^{2-r} E F d^r\le12sK.                             \tag{6}
$$

Denoto por $T_t$ el polinomio de Chebyshev con $T_t(\cos u)=\cos(tu)$ y defino
$$
 G(x)=\frac{T_t(1+2(1-x)/(8K-1))}{T_t(1+2/(8K-1))}.
$$
Tiene coeficientes racionales y $G(0)=1$. Para cada entero $x\ge0$,
$$
 |G(x)-1_{x=0}|\le \xi(1+(x/K)^t).                                    \tag{7}
$$
En efecto, para $y\ge1$ se tiene $T_t(y)=(z^t+z^{-t})/2$ si $z=y+\sqrt{y^2-1}$. Para $y=1+2/(8K-1)$ resulta $z=(\sqrt{8K}+1)/(\sqrt{8K}-1)$, luego $\log z\ge2/\sqrt{8K}$. El inverso del denominador es $\le2\exp(-r/\sqrt{8K})\le r^{-20}$. El numerador tiene módulo $\le1$ en el intervalo $[1,8K]$. Para $x>8K$, el argumento del numerador tiene módulo $\ge1$, y el doble de ese módulo es a lo sumo $4x/(8K-1)\le x/K$, de modo que el módulo del numerador es $\le(x/K)^t$. Estas fórmulas también se deducen de la recurrencia $T_{j+1}=2yT_j-T_{j-1}$, con $T_0=1$, $T_1=y$.

### 4.1. Las consultas de la sustitución

Sean $R$ los primos aún no sustituidos y $0\le f\le F$ el peso no cubierto por las clases fijadas. Para la etiqueta $p\in R$ escribo $d_p=D^a_{R\setminus\{p\}}$. Las cantidades deseadas y sus estimaciones son
$$
 A_{p,z}=E f X_{p,z}1_{d_p=0},\qquad \widehat A_{p,z}=p^{-1}\widehat M_{p,z}(G,f).
$$
Para cualquier propuesta de clases $b$ en $R$ pongo $A(b)=\sum_{p\in R} A_{p,b_p}$, y análogamente para $\widehat A$. Escribo $B=D_R^b$, $Y_b=E f B^2$. Con una muestra reciente del §2 y $\eta K^t\le \xi$ se obtiene simultáneamente para todas las propuestas
$$
 \begin{aligned}
 |\widehat A(b)-A(b)|
 &\le \eta s_R+\xi E f B+(\xi+\eta K^t) E f B(d/K)^t\\
 &\le 3\xi s+2\xi\sqrt{10sY_b/K}.                                    \tag{8}
 \end{aligned}
$$
Se usan $d_p\le d$, $E B\le 2s$, Cauchy y (3), con $2t=r$. El máximo de los residuos se puede elegir después de las estimaciones porque el suceso (2) es simultáneo. No estamos estimando el error uniformemente en valor absoluto por primo con un polinomio que sería descontrolado para grados muy grandes. El último término de (8) depende de la concentración de la propuesta.

Para $0<\alpha\le1$ resulta en particular
$$
 \alpha|\widehat A(b)-A(b)|\le 3\alpha\xi s+
          \frac{\alpha^2}4Y_b+40\xi^2s/K .                            \tag{9}
$$
La desigualdad se obtiene completando un cuadrado. El pago $Y_b$ se incluirá en la propia elección de la propuesta.

## 5. Alcanzar una elección mediante sustituciones

### 5.1. Propuesta penalizada

Con probabilidades $y_{p,z}$ en cada menú, $F_y=\sum y_{p,z}X_{p,z}$, se maximiza aproximadamente
$$
 \Phi(y)=\sum y_{p,z}\widehat A_{p,z}-\alpha E f F_y^2 .
$$
En $4n^3$ pasos racionales se halla un punto de error en valor $\le1/n$. En el paso $j$ se toma un vértice $v$ que maximiza la derivada, por separado en cada primo, y se actualiza con $\lambda=2/(j+2)$ a $(1-\lambda)y+\lambda v$. Se empieza con las menores clases, con el mismo criterio para los empates. El resto de esta actualización es $\ge-\alpha\lambda^2 n^2$. La distancia $u_j$ en valor al máximo cumple $u_{j+1}\le(1-\lambda)u_j+\lambda^2 n^2$. El primer paso da $u_1\le n^2$ y por inducción $u_j\le4n^2/(j+2)$ para $j\ge1$.

Al elegir en la ley producto con esos marginales, el grado aleatorio de cada punto tiene segundo momento a lo sumo $F_y^2+F_y$ por suma de varianzas de Bernoulli independientes. Como $E f F_y\le 2s$, el redondeo por esperanzas condicionadas de $\widehat A(b)-\alpha Y_b$ como en [B-200 §4](../sustitucion/informe.md) produce una propuesta determinista $b$ con
$$
 \widehat A(b)-\alpha Y_b\ge\widehat A(a)-\alpha Y_a-2\alpha s-1/n.      \tag{10}
$$
Aquí $a$ en las sumas por clase denota su restricción a $R$. Compárese con el cargo de parejas de B-200. El cuadrado completo permite controlar también el error de aproximación polinómica en (9).

### 5.2. Cambio del valor

Se elige una parte de $R$ con probabilidad marginal $\alpha$ por primo e independencia **por parejas**, después de calcular la propuesta. Se fijan definitivamente las clases sugeridas en esa parte y se retiran sus etiquetas de $R$. Para el análisis, las demás etiquetas conservan sus clases verdaderas. Al empezar, el peso es $F$ y el perfil intermedio es $a$. Tras cada cambio el nuevo peso $f$ vale $F$ donde no hay acierto de las clases que ya se fijaron y cero fuera. Todo esto se puede calcular sin conocer las clases de las etiquetas no seleccionadas.

La disminución de cobertura ponderada por $F$ en la elección intermedia cumple
$$
 \mathbb E_{\rm selección}(V_{\rm viejo}-V_{\rm nuevo})
 \le\alpha(A(a)-A(b))+\frac{\alpha^2}2(Y_a+Y_b).                     \tag{11}
$$
En un punto sin aciertos de $R$ se gana la unión de los aciertos propuestos que se elijan. Se usa inclusión y exclusión hasta las parejas. Con un solo acierto se puede perder el punto únicamente si se elige la etiqueta que acierta y su propuesta falla. El cambio de $A$ en ese punto cuenta solo esa etiqueta por la exclusión de la propia. Con dos o más aciertos se pierde el punto únicamente si se elige una pareja de aciertos, como condición necesaria. En ese caso $A$ no aporta nada. Estas comparaciones prueban (11) por la cota $\binom j2\le j^2/2$, sin usar independencia de más de dos etiquetas.

En el suceso de estimación correcta, (9)–(11) dan la cota
$$
 \begin{aligned}
 \mathbb E_{\rm selección}(V_{\rm viejo}-V_{\rm nuevo})
 &\le \frac{7\alpha^2}4Y_a-\frac{\alpha^2}4Y_b+
    2\alpha^2 s+\alpha/n+6\alpha\xi s+80\xi^2s/K\\
 &\le 23\alpha^2sK+\alpha/n+6\alpha\xi s+80\xi^2s/K .                \tag{12}
 \end{aligned}
$$
En el último paso se usa $Y_a\le E F d^2\le12s K$. No se ha supuesto cota sobre $Y_b$. En particular, una propuesta que acumula errores en las mismas posiciones paga por ello en su propio objetivo.

### 5.3. Un calendario con pocos bits

Hacemos $m=r^6$ etapas. Se fija un primo auxiliar $l$ con $n<l\le2n$, que se puede encontrar en tiempo polinómico en $n$ por ensayo de divisiones y el postulado de Bertrand. En cada etapa se toman dos residuos independientes $u,v$ uniformes en ese primo, nuevos respecto de las observaciones y decisiones anteriores. La selección de un primo restante $p$ se produce si
$$
 (up+v)\bmod l < \lceil l/r^5\rceil.
$$
Para dos primos distintos de $P$ las dos formas lineales en $u,v$ dan un par uniforme por invertir una matriz de determinante no nulo módulo $l$. Las selecciones de la etapa tienen independencia por parejas con
$$
 \alpha=\lceil l/r^5\rceil/l,\qquad r^{-5}\le\alpha\le2r^{-5}
$$
para $n$ grande. Solo se necesitan dos índices auxiliares por etapa, y el algoritmo los usa tras calcular la propuesta. Cada etapa emplea una muestra nueva, con probabilidad $\theta$ por cada primo aún no seleccionado, para las estimaciones $\widehat A$.

Un primo queda al final con probabilidad $(1-\alpha)^m\le e^{-r}$. A los que queden se les asigna por defecto la menor clase de su menú. Aunque se pierda toda su cobertura previa, cuesta en esperanza $\le2s e^{-r}$ por la longitud de las filas. Los sorteos de selección se pueden realizar independientemente de todos los demás datos, incluso para trayectorias donde alguna estimación haya fallado.

### 5.4. Suma de errores

Para justificar (12) en esperanza no se condiciona a que todas las muestras futuras salgan bien. Se consideran primero las consultas de la fase de reducción de pesos. Por (2) con $A=15$, dada la historia de cada consulta, el fallo total tiene probabilidad $\le n^{-12}$ para $n$ suficientemente grande en función de $\kappa,r$. Se permite cobrar uno en esa eventualidad, puesto que la cobertura ponderada pertenece a $[0,1]$. En las demás trayectorias (3) y (6) valen para el peso $F$ ya fijado y se conservan en forma de cotas superiores para $f\le F$ y $D^a_R\le d$.

En cada etapa de sustitución, dado el pasado, se cobra a lo sumo uno en el fallo de la estimación actual y (12) en los demás casos. De nuevo la probabilidad total de esos fallos es $\le n^{-12}$ para $n$ grande. Al final se suma el coste de los primos restantes. La reducción del peso cuesta solo una vez, pues
$$
 V_h(a)-V_h(b)\le E(h-F)+V_F(a)-V_F(b).
$$
Para la palabra aleatoria completa antes de limitar su longitud, por (3) y (12),
$$
 \begin{split}
 \mathbb E[V_h(a)-V_h(b)]\le {}&
 4000s r/K+2s e^{-r}+2n^{-12}\\
 &+ m(23\alpha^2sK+\alpha/n+6\alpha\xi s+80\xi^2s/K).
 \end{split}                                                        \tag{13}
$$
Como $m\alpha^2K\le4K/r^4\le4/r^2$ y $m\alpha\le2r$, los términos en $s$ son en total $O(s(\log r)^2/r)$. Para $P$ no vacío, $s\ge n^{\kappa-1}$, luego los términos de orden $r/n$ y menores son $o_{\kappa,r}(s)$. El caso vacío se resuelve sin datos. Primero se escoge $r$ y luego $n$ suficientemente grande.

## 6. Presupuesto real de las palabras

### 6.1. Coste de las muestras y su descripción

Si $N\le n^{\kappa/2}$ el método de la palabra vacía de [B-200 §7](../sustitucion/informe.md) ya basta. Se maximiza por separado $E h X_{p,z}$ en cada primo. Toda pérdida frente al mejor valor está acotada por $(s^2+N^2/n)/2\le s n^{-\kappa/2}$ al contar las parejas.

Para $N>n^{\kappa/2}$ fijamos un número de consultas
$$
 B_0=(J+1)(2\lceil\log_2 n\rceil+3)+r^6.
$$
Se pueden rellenar con listas vacías las etapas no usadas. El número total de entradas de las listas está dominado por las marcas de $B_0$ muestras independientes en todo $P$, de media $\mu=B_0 N\theta$. Se realiza cada sorteo nuevo al hacer una consulta, sin utilizar información de futuros sorteos para decidir el peso de la tabla. Es equivalente tener todas las monedas preparadas y en cada ocasión conservar solo las últimas marcas que correspondan a los primos aún disponibles en esa consulta.

La palabra consta de hasta $\lceil 2\mu\rceil$ triples (índice de consulta, primo, clase) y de $2r^6$ índices de selección en $[0,l-1]$. Se conservan las mismas clases cuando reaparece un primo. El número de entradas excedería el tope con probabilidad a lo sumo $\exp(-\mu/3)$ por la cota exponencial para Bernoulli utilizada en B-200. Como $\gamma<\kappa/2$ esta probabilidad es $\le n^{-12}$ eventualmente. Sustituimos tales palabras por una válida con listas vacías y semillas fijas. El coste en (13) es a lo sumo otro $n^{-12}$. Esta modificación se hace al final de la prueba de existencia. No se condiciona el cálculo de las probabilidades anteriores a que la palabra vaya a ser corta.

Alguna palabra con el tope satisface la garantía de (1) por (13). Una palabra se codifica en
$$
 O_{\kappa,r}((N n^{-\gamma}\log^2 n+1)\log n)
 = O_{\kappa,r}((N n^{-\gamma/2}+1)\log n)
$$
bits usando espacios vacíos y el orden fijo de las consultas. La semilla de cada etapa se ha incluido. Para contextos en que una palabra no satisfaga la coherencia de los índices o de los residuos se usa la salida por defecto. No hay que indicar cuál de los enteros está en el conjunto de grado alto. Tampoco hay que dar un índice independiente de etapa por cada etiqueta, que habría costado en general más que el presupuesto de (1).

### 6.2. Tiempo y aritmética

El techo de $n^\gamma$ se obtiene por comparaciones de potencias enteras. Los coeficientes del polinomio y su expansión en factoriales descendentes se calculan sobre los racionales con $r$ fijo. El grado $C$ de cada lista es $\le n$. Una actualización del peso por $F(1-\lambda)^C$ con $\lambda$ de denominador $4n$ añade $O(n\log n)$ bits por posición. Se hacen $O_r(\log^2 n)$ actualizaciones, y todas las tablas de pesos tienen tamaño polinómico. Las adiciones de pesos con denominadores distintos se pueden calcular sobre un denominador producto por encima de las $n$ posiciones. Es polinómico en bits, incluidos los pesos iniciales.

En la parte cóncava un denominador común para el paso $j$ divide el producto de los denominadores $2,\ldots,j+1$. En el redondeo se evalúan sumas por clase y parejas de clases. Se recalculan a partir de las coordenadas del estado y los datos. Ni las comparaciones de objetivos ni los redondeos generan cadenas de sustituciones de coste exponencial. Se puede verificar la sintaxis de la palabra, recorrer los menús y hallar las propuestas en tiempo polinómico en $n$ y en el tamaño binario de los datos para $\kappa,r$ fijos. No se afirma tiempo polinómico al enumerar todas las palabras.

## 7. Consecuencias para la pérdida y para los huecos

Tomemos $h=1$ y $P=(n^u,n^v]\cap\mathbb P$, para $0<u<v<1$ fijos, y todas las clases disponibles. Sean $s_\infty=\log(v/u)$, $w_*$ la menor pérdida libre $E(D^a-1)_+$ y $R_n^\epsilon$ la menor pérdida entre las salidas a tolerancia $\epsilon$. Se tiene
$$
 w_*\le R_n^\epsilon\le w_*+\epsilon s_\infty+o(1) .                   \tag{14}
$$
Esto usa $E D^a=s+O(N/n)$, $N/n\to0$, y Mertens. Las cotas son simultáneas en las clases. Por consiguiente,
$$
 \liminf_n w_*=\lim_{\epsilon\downarrow0}\liminf_n R_n^\epsilon.
$$
En cada límite interior basta una familia con exponente $v-\delta$ para algún $\delta>0$. No se asegura el mismo $\delta$ para todas las tolerancias.

Si $\liminf_n R_n^\epsilon\ge \rho$ y $e^{-1-\rho+\epsilon s_\infty}<u$, la [cota de capacidad](../sustitucion/alcance.md) da
$$
 \limsup_n\varepsilon_n \le e^{-1-\rho+\epsilon s_\infty}.
$$
Se completa primero con cualquier clase cada primo no usado por encima del corte. La pérdida de la franja es a lo sumo la total, y en una cobertura la segunda es a lo sumo $\log(1/c)-1+o(1)$ para cada corte $c$ fijo. Se aplica (14) y la monotonía de los cortes.

Por ejemplo, con $u=0{,}36$, $v=0{,}48$ y $\epsilon=1/1000$, bastaría probar $\liminf_n R_n^\epsilon\ge0{,}021939$ para pasar de $0{,}36$ estrictamente, pues
$$
 \log(25/9)-1+\log(4/3)/1000=0{,}02193892960\ldots<0{,}021939 .
$$
En la misma franja, [B-197](../penalizacion/alcance.md) sigue teniendo palabras de una potencia mucho menor. La ventaja de (14) es la posibilidad de aproximar el umbral libre con tanta precisión fija como se quiera y obtener una mejora en potencia también por encima de la raíz. El valor teórico de $\delta$ en esta prueba puede ser muy pequeño.

Para una región de huecos prefijada se toma su indicadora como $h$. Sin necesidad de Mertens, el mínimo de la fracción de huecos restante entre las salidas está entre el mínimo libre y ese mínimo más $\epsilon s$. La normalización es siempre por $n$. El control a precisión fija no construye una cobertura ni alcanza el tamaño de error $O(1/\log n)$ necesario para ciertos argumentos de reparación.

**Sigue abierto** probar una separación uniforme para esas salidas. Ni (14) ni el algoritmo por sí solos mejoran el límite superior general de $1/e$.

## 8. Precisión variable y consultas por parejas

El enunciado (1) se refiere a precisión fija. Con un ahorro menor en el número de bits se puede hacer que la tolerancia tienda a cero. Aparece una diferencia cuando las intersecciones de dos filas tienen longitud creciente. Escribamos $L=\lfloor\log_2 n\rfloor$ y $\ell=\lceil\log_2 (L+1)\rceil$.

**Teorema adicional.** Con los mismos datos, para algún $c_\kappa>0$ el logaritmo del número de palabras se puede acotar por
$$
 O_\kappa\big((N\exp(-c_\kappa L^{3/5})+1)\log n\big).                    \tag{15}
$$
La pérdida de valor admisible $V_h(a)-V_h(b)$ es entonces
$$
 \begin{cases}
 O_\kappa(s\ell^2/L^{2/5}) & \text{en general},\\
 O_\kappa(s\ell^4/L^{6/5}) & \text{si } p q\le n^{1-\kappa}
                         \text{ para todo }p\ne q\text{ de }P .
 \end{cases}                                                            \tag{16}
$$
Cada palabra se sigue leyendo en tiempo polinómico. En la segunda fila el error es $o(1/\log n)$, puesto que $s=O_\kappa(1)$ por Mertens. Por ejemplo, sirven todos los primos de una banda fija de extremos estrictamente entre cero y $1/2$, eligiendo $\kappa$ suficientemente pequeño.

### 8.1. Modificación de las filas en la segunda versión

Solo se cambia la reducción de pesos de §3. La primera fila de (16) conserva el procedimiento original. En la segunda se usan todas las parejas ordenadas de primos distintos $p,q\in P$ y todas las elecciones admitidas de clases $z,w$. La fila se representa por
$$
 X=X_{p,z}X_{q,w},\qquad \pi=pq .
$$
En la estimación (2) se pone el factor $\pi$ en lugar de $p$, se usa esta $X$ y se excluyen **ambos** primos en el grado y en la muestra. Tenemos $\pi E X\le2$. Cambiar la marca de otro primo $j$ afecta solo a una fila triple con
$$
 \pi E X X_{j,a_j}\le 1/j+\pi/n\le2n^{-\kappa}.
$$
La suma de las intersecciones truncadas sigue siendo $\le2n^{2\gamma}$ en esa normalización. Así se obtiene (2) con las mismas constantes posibles para cada fila. Hay a lo sumo $n^4$ consultas por peso y $n^3$ comparaciones de grado alto por muestra. Es suficiente la misma unión con fallo menor que cualquier potencia inversa de $n$.

Se pone $c=\sum_{\mathcal C}1/\pi$, $C=\sum_{\mathcal C}X$. Toda lista no vacía tiene $c\ge1/n$, y $C\le N(N-1)\le n$, $c\le n$ pues hay a lo sumo un acierto por pareja ordenada en una posición, y $N(N-1)\le n^{1-\kappa}$ cuando $N\ge2$ por tomar los dos primos mayores. En efecto, dos enteros distintos máximos de un conjunto de $N$ enteros positivos son por lo menos $N,N-1$. El paso de §3.2 y (5) sigue literalmente con esta notación. En la comparación del momento, el grado tras retirar los dos primos está acotado por $d$.

En vez de (4), al sumar sobre las filas **verdaderas** de las parejas cuando el tope es $2T$ se obtiene
$$
 E F d(d-1)(d-2)_+^r\le 2s^2T .
$$
Para $d>T^{1/r}\ge K\ge r\ge4$, $d(d-1)(1-2/d)^r\ge d^2/32$, pues $(1-2/r)^r\ge1/16$. Además $E d^2\le2s+2s^2$ por la cuenta de parejas sobre todo el intervalo. Separando en $T^{1/r}$,
$$
 Z(F)\le (2s+2s^2)T^{1-2/r}+64s^2T^{1-2/r}
         \ll_\kappa s T^{1-2/r}.
$$
De nuevo vale al comenzar el primer umbral. Ahora la suma geométrica de §3.3 es de razón $2^{-2/r}$. Esto demuestra
$$
 E(h-F)\ll_\kappa s r/K^2,\qquad
 E F d^r\ll_\kappa s K^{r-2}.                                           \tag{17}
$$

En las sustituciones se vuelve a las consultas por **un** primo, con el mismo polinomio de Chebyshev. Por (17), en (8) se puede reemplazar $10s/K$ bajo la raíz por $C_\kappa s/K^2$ y en (9) ajustar el último término a $4 C_\kappa\xi^2s/K^2$. Además $Y_a\le E d^2\ll_\kappa s$, por lo que la contribución $m\alpha^2sK$ de (13) pasa a ser $O_\kappa(m\alpha^2s)=O_\kappa(s/r^4)$. Esta cantidad es $O_\kappa(s r/K^2)$, pues $K\le r^2$. Los demás costes de las sustituciones se absorben también en esta cota para los parámetros siguientes.

### 8.2. Uniformidad al crecer el grado

En ambas versiones tomamos $r$ como el mayor entero par que no supera $L^{2/5}$. Se mantienen exactamente las definiciones de $\gamma,\theta,\eta,K,t,\xi,m,\alpha$ en §§2–5. Basta considerar tamaños suficientemente grandes. Se cumple
$$
 \gamma\log n\asymp_\kappa L^{3/5},\qquad
 r\log r=o(\gamma\log n),\qquad \eta K^t\le\xi,\qquad K\ge r .
$$

Detallo la dependencia en (2). La suma de los módulos de los coeficientes ordinarios de $G$ es a lo sumo $7^r$ tanto para $x^r$ como para el polinomio de §4. En este último caso el argumento afín tiene suma de módulos a lo sumo tres, el denominador es al menos uno y se aplica la recurrencia. Pasar de $x^i$ a factoriales descendentes multiplica la suma a lo sumo por $r^r$ para $1\le i\le r$, contando las particiones en bloques no vacíos de un conjunto de $i$ elementos. La identidad correspondiente se obtiene contando las funciones de ese conjunto a un conjunto de $x$ elementos. Por tanto basta un factor $\exp(O(r\log r))$ en la magnitud puntual y las diferencias para grados bajos, incluso incluyendo el $2^r$ de $\theta^{-r}$. Para grados altos el error relativo en cada factor es a lo sumo $n^{-\gamma/4}+2r n^{-\gamma}$. Un producto de hasta $r$ de esos factores normalizados difiere de uno en a lo sumo $4r n^{-\gamma/4}$ para $n$ grande, por la desigualdad $(1+x)^r\le\exp(rx)$ para $x\ge0$. Sirve el mismo tipo de factor $\exp(O(r\log r))$ al sumar.

Esos factores se absorben en $n^{\gamma/20}$ incluso con las constantes de suma de errores. Para la parte de grado bajo, $\kappa-(6r+5/2)\gamma\ge\kappa/2$ y el factor exponencial en $r\log r$ es $n^{o(1)}$. Para grado alto, $n^{\gamma/2}$ domina toda potencia de $\log n$. Ambas probabilidades de fallo siguen siendo menores que cualquier potencia inversa de $n$ tras todas las uniones. La tabla de pesos se fija antes de la muestra de cada consulta. Ahora $J=O(rL)$ y se usan $B_0=O(rL^2+r^6)$ muestras. El cobro de fallos de §5.4 y el truncamiento de la longitud de §6.1 siguen siendo válidos.

La parte del error $O(r/n+n^{-12})$ es $o(s L^{-2})$ para $P$ no vacío. En la versión original de §3 queda $O(s r/K)$ y en la de parejas $O_\kappa(s r/K^2)$. Al sustituir $r,K$ se obtiene (16). En la rama de $N\le n^{\kappa/2}$ el error de §6.1 ya es menor. En la otra rama, las $2r^6$ semillas y las $\lceil 2 B_0N\theta\rceil$ entradas de la palabra quedan dentro de (15), reduciendo $c_\kappa$ si hace falta. Se usa $N>n^{\kappa/2}$ para las semillas. La longitud binaria de los racionales solo aumenta en factores polinómicos en $n$. El cálculo de $r,\ell_r$ y las comparaciones de potencias con denominadores $O_\kappa(r)$ se pueden hacer con enteros. La aritmética de los coeficientes de Chebyshev y los factoriales usa $O(r\log(rK))$ bits por coeficiente antes de la evaluación, por la recurrencia con denominador común $(8K-1)^t$ y la división final por el valor en cero. Esto completa la prueba.

## 9. Relación con la parte II

Fijemos $0<v<1/2$. Basta tratar cortes racionales $0<u<v$. Para cada elección libre de las clases de $n^v<p\le n$ sea $h$ la indicadora de sus huecos. En los primos $n^u<p\le n^v$ permitimos solo las salidas de la segunda versión de §8 con ese peso y $\kappa$ racional fijo positivo menor que $\min(u,1-2v)$. Sea $H'_n(u,v)$ el mínimo número de huecos después de ambas elecciones y $H_n(u)$ el mínimo sin restricción. Se tiene
$$
 0\le H'_n(u,v)-H_n(u)=o_{u,v}(n/\log n).                             \tag{18}
$$
En efecto, para la cota superior se parte de una elección óptima, se mantiene su parte alta y se aplica (16) con la misma indicadora de huecos. La constante es independiente de la elección alta. Para la cota inferior, cada salida es admisible. Aquí se fija $\kappa$ como función de $u,v$.

Por el [criterio de reparación de B-119](../reparar/alcance.md), formalizado en [RepairLimit](../../../RepairLimit.lean), se sigue la equivalencia
$$
 \varepsilon_n\longrightarrow0\quad\Longleftrightarrow\quad
 \forall u\in\mathbb Q\cap(0,v),\qquad
 \frac{H'_n(u,v)}{n/\log n}\longrightarrow+\infty .                    \tag{19}
$$
En la vuelta se usa además que $H_n(a)\ge H_n(u)$ cuando $a\ge u$, de modo que sirven exponentes racionales arbitrariamente pequeños. La equivalencia de B-119 con clases libres está en Lean. La reducción a las palabras de (15) es una prueba escrita adicional.

En (18) y (19) las clases de la franja alta siguen siendo libres. La familia de salidas de la franja baja depende de esas clases. No se afirma que la sustitución conserve todos los enteros cubiertos ni los huecos concretos. Tampoco se sabe si los mínimos de (19) divergen en la escala indicada.

## 10. Cotejos y relevo

El [control racional](verificar.py) ensaya 594 identidades de momentos por diferencias finitas, una reducción real de peso por cada tipo de consulta con tabla exacta, el polinomio sobre enteros dentro y fuera del intervalo y las 1024 configuraciones locales de cinco etiquetas con todas las semillas afines módulo siete. En las reducciones usa menús unitarios con una posición común y comprueba la última comparación previa a la salida, los dos cargos y las sumas por umbral. El control negativo conserva indebidamente los dos primos al calcular la suma para una pareja. Los ensayos finitos de Chebyshev usan el inverso exacto del denominador en vez de la cota asintótica en $r$. Las constantes logarítmicas de §7 se contrastan con sumas de potencias impares con resto geométrico. Las comprobaciones no acreditan por sí solas la existencia de las palabras.

Las fuentes directas son [B-200](../sustitucion/informe.md) y su [revisión](../../reviews/sustitucion/dictamen.md), el [resultado multiplicativo de B-197](../penalizacion/alcance.md), el [obstáculo actual](../../../docs/research/bottleneck-brief.md) y la equivalencia de [B-119](../reparar/alcance.md). Es una contribución al proyecto, sin afirmación de prioridad respecto de otros trabajos.

**Siguiente ensayo.** Para conservar la escala de (18) en toda banda fija interior, considerar la posibilidad de fijar desde el principio las clases verdaderas de una muestra más grande. Esto debería permitir controlar el error de un polinomio de ausencia por la baja probabilidad de que un punto con muchos aciertos haya sobrevivido a esa muestra. Hay que pagar todas las muestras posteriores y controlar las propuestas adaptativas sin usar el tope para parejas.
