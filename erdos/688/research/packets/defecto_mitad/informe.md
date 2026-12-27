# B-224 · Límite de los pesos de posición para contar huecos

Orquestador, 26 de diciembre de 2026. Base `4c8fbaf791b7904121dbad93da944c97381100d6`, copia `fe4c74c310314c53c58697f95072fa6310ebe350`, versiones 57/8/96. Parto de los [perfiles de B-222](../paresfinales/informe.md), de los [recorridos de B-107](../fraccional/informe.md) y del [argumento variacional de B-213](../capacidad_fina/informe.md). Cambia el objetivo de optimización. Se suman los defectos positivos de todas las posiciones para una banda que puede acabar antes de $n$.

## 1. Problema y fórmula

Sean $L=\log n$, $Q=n/L$, $0<\beta\le1$ y $\xi\in\mathbb R$ fijos. Usamos los primos
$$
          P=(e^\xi n^{1/e},\beta n]\cap\mathbb P.
$$
Para cada $p\in P$ se admite una distribución $\mu_p$ sobre sus clases. Con $d_i=\sum_{p\in P}\mu_p(i\bmod p)$ escribo
$$
 H_n^*(\beta,\xi)=\min_\mu\sum_{i=1}^n(1-d_i)_+ .
$$
En una elección entera la suma es el número de huecos. En esta relajación es el **defecto agregado** y no la esperanza del número de huecos al sortear independientemente las clases. El mínimo da una cota inferior para todas las elecciones enteras.

Se permiten perfiles medibles $0\le f\le1$ en $[0,1]$, extendidos por cero y tomados salvo igualdad casi en todas partes. Escribo
$$
 A_f=\int_0^1 f,\quad
 M_f(t)=\mathop{\rm ess\,sup}_{0\le x<t}\sum_{j\in\mathbb Z} f(x+jt),\quad
 D_f(t)=M_f(t)-A_f/t,\quad
 J_k(f)=\int_0^\beta\log^k(1/t)D_f(t)\,dt .
$$
Se usa $1$ como factor para $k=0$. El promedio sobre la fase es $A_f/t$, luego $D_f\ge0$. Defino
$$
 \Phi(f)=(e\xi-\log\beta)A_f-J_0(f),\qquad
 \Psi(f)=\frac{\log^2\beta-e^2\xi^2}{2}\, A_f-J_1(f),\qquad
 F=\max_f\Phi(f),\quad G=\max_{\Phi(f)=F}\Psi(f).
$$
Entonces existen ambos máximos, son finitos y
$$
              H_n^*(\beta,\xi)=Q\big(F+G/L+o(1/L)\big).                 \tag{1}
$$
La segunda constante no se identifica con la de B-213, que optimizaba el mínimo del grado fraccionario para la banda completa. En particular $F\ge0$ porque se admite el peso cero. Para $\beta=1$ y $e\xi<C$ de B-213, solo el peso cero maximiza $\Phi$, de modo que $F=G=0$. En efecto, para $A_f>0$ basta aplicar la cota de $C$ al perfil normalizado $f/A_f$.

## 2. Dualidad y regularización

La dualidad finita del problema es
$$
 H_n^*(\beta,\xi)
 =\max_{0\le a_i\le1}\left(\sum_i a_i
    -\sum_{p\in P}\max_{z\bmod p}\sum_{i\equiv z\bmod p}a_i\right).      \tag{2}
$$
Escribimos la parte positiva de cada $1-d_i$ como el máximo de $a_i(1-d_i)$ en $0\le a_i\le1$. Se intercambian mínimo y máximo de una función bilineal más una forma lineal sobre productos de politopos compactos por minimax finito. Con el peso fijo cada primo elige una clase de peso máximo. En particular (2) es el mejor recuento en toda esta familia, incluso permitiendo que el perfil dependa de $n$.

Para un vector $a$ usamos la función constante $f_a=a_i$ en $((i-1)/n,i/n]$. El máximo de la clase en (2) vale exactamente $M_{f_a}(p/n)$, pues cada fase fuera de los extremos de la malla lee un residuo, y cada residuo ocupa un intervalo de fases. En el otro sentido, dado un perfil $f$ se pone $a_i=n\int_{(i-1)/n}^{i/n}f$. El peso de cada clase es el promedio de la periodización de $f$ en una de esas celdas, luego está acotado por $M_f(p/n)$. En ambos casos $\sum_i a_i=n A_f$ para el perfil en cuestión.

Para $0<h<1/4$ se regulariza por convolución con $1_{[-h,h]}/(2h)$ y multiplicación en $[0,1]$ por $\min(1,x/h,(1-x)/h)$, extendiendo por cero. Llamando $g$ al resultado se tiene
$$
 0\le g\le1,\quad 0\le A_f-A_g\le4h,\quad
 \operatorname{Lip}(g)\le 2/h,\qquad M_g(t)\le M_f(t).
$$
La convolución conserva la masa sobre la recta. Solo se puede perder masa en dos intervalos interiores y dos exteriores de longitud $h$ y altura uno. La última comparación se obtiene periodizando primero la convolución y usando que la fase promediada tiene una densidad. El recorte reduce cada sumando. Por comparación entre cada muestra y la media de su celda se tiene $D_g(t)\le\operatorname{Var}(g)\le 2/h$. Así, para $0<\delta<\beta$,
$$
  J_0(g)\le\int_\delta^\beta D_f(t)\,dt+4h\log(1/\delta)+2\delta/h.      \tag{3}
$$
Para $J_1$ se reemplazan los dos últimos sumandos por $2h\log^2(1/\delta)$ y $2\delta(1+\log(1/\delta))/h$.

El conjunto $0\le f\le1$ es compacto metrizable en la topología débil estrella de $L^\infty$ con predual separable $L^1$. Para $t$ fijo el máximo esencial es el supremo de las medias de la periodización sobre intervalos con extremos racionales en coordenadas $x/t\in[0,1]$, por diferenciación. Cada media es lineal y continua en esa topología y medible en $t$. Como $D_f\ge0$, el lema de Fatou da semicontinuidad inferior de cada $J_k$. Esta es la versión con masa libre del [§2 de B-213](../capacidad_fina/informe.md).

Se alcanza $F$, que es finito por el peso cero y $J_0\ge0$. Para cualquier maximizador $f$, la desigualdad $\Phi(f)\ge\Phi(g)$ en (3), con $h=\sqrt\delta$ y $\delta$ pequeño, da
$$
       \int_0^\delta D_f(t)\,dt
           \ll_{\beta,\xi}\sqrt\delta(1+\log(1/\delta)).
$$
Descomponiendo en intervalos diádicos se obtiene $J_k(f)<\infty$ para todo $k$ fijo. El conjunto de maximizadores es compacto y la semicontinuidad da por tanto la existencia y finitud de $G$.

## 3. Comparación uniforme con el dual discreto

Pongamos
$$
      B_n(f)=\left(nA_f-\sum_{p\in P}M_f(p/n)\right)/Q,
      \qquad h=L^{-4},\quad \delta=L^{-9}.
$$
Para $g$ regularizado como en §2, uniformemente en el perfil inicial,
$$
           B_n(g)=\Phi(g)+\Psi(g)/L+o(1/L).                           \tag{4}
$$
Para verlo, el teorema de los números primos con resto clásico y suma parcial dan
$$
 \sum_{p\in P}\frac1p=
 \log\frac{L+\log\beta}{L/e+\xi}+O_{\beta,\xi}(L^{-4})
 =1+\frac{\log\beta-e\xi}{L}
   +\frac{e^2\xi^2-\log^2\beta}{2L^2}+O_{\beta,\xi}(L^{-3}).
$$
Para $t=p/n<\delta$ se pierde $O(\pi(n\delta)/(hQ))=O(\delta/h)$ al omitir $D_g$ del sumatorio dividido por $Q$. El intervalo $[\delta,\beta]$ contiene solo primos por encima del corte inferior al reescalar, eventualmente. En él $D_g$ tiene norma suprema $O(1/\delta)$ y constante de Lipschitz $O(1/(h\delta^2))$. En efecto, se escriben los términos como $g((j+y)t)$, $0\le y\le1$, y se suman los módulos de continuidad para $-1\le j\le1/\delta+1$, un conjunto común de índices suficiente para todos los pasos. La función es continua en la recta y tomar el máximo sobre $y$ conserva esa cota. Por el resto de la forma clásica $\pi(x)=\operatorname{Li}(x)+O(x\exp(-c\sqrt{\log x}))$, suma parcial permite sustituir la medida de los primos dividida por $Q$ por $L\,dt/(L+\log t)$ con error menor que cualquier potencia inversa de $L$ en esa integral. Los posibles extremos se absorben en el mismo error.

Al expandir la densidad como $1+\log(1/t)/L+O(\log^2(1/t)/L^2)$ el error integrado es $O((1+\log^3(1/\delta))/L^2)=o(1/L)$, pues $0\le D_g(t)\le1+1/t$. Para volver a incluir $(0,\delta)$ en los dos momentos se usa $D_g\le 2/h$. Sale (4).

Sea $U_L=\max_f(\Phi(f)+\Psi(f)/L)$. Se alcanza por semicontinuidad y la cota del peso cero. En (2), para cada perfil escalonado $f_a$, la regularización da $B_n(f_a)\le B_n(g)+4hL$ por el control de masa y la monotonía de los máximos. Así $H_n^*/Q\le U_L+o(1/L)$. Para el otro sentido se regulariza un maximizador de $U_L$ y se toman como $a_i$ las medias de $g$ en las celdas. La versión de (3) para ambos momentos da
$$
 H_n^*/Q\ge B_n(g)\ge U_L-o(1/L).
$$
Por último $U_L\ge F+G/L$. Si $f_L$ maximiza $U_L$, la cota superior uniforme de $\Psi$ da $\Phi(f_L)\to F$. Todo punto límite débil estrella de $f_L$ maximiza $\Phi$. Por semicontinuidad, $\limsup L(U_L-F)\le\limsup\Psi(f_L)\le G$. Esto prueba (1) sin hipótesis de unicidad ni de regularidad del optimizador.

## 4. Precio mínimo de las parejas fraccionarias

Fijamos ahora el corte crítico $\xi=0$ y todos los primos hasta $n$. Se pregunta si la cota de parejas de B-222 se debe ya a las distribuciones fraccionarias. Sobre los primos inferiores, hasta $n/2$, se usan clases fraccionarias como antes. Para $p>n/2$ se permite una distribución sobre los siguientes **testigos**.

* Un punto cualquiera de $I$. Se usa su clase y solo se le atribuye ese punto.
* Dos puntos de diferencia $p$. Se usa su clase y se le atribuyen ambos.

Se exige que todas las posiciones tengan cobertura fraccionaria al menos uno, sumando las clases inferiores y los testigos superiores. Para una función de precio fija $c:[1/2,1]\to[0,1]$ constante a trozos con un número finito de piezas, sea $P_n^*(c)$ el mínimo, entre esos recubrimientos, de la suma sobre $p>n/2$ de $c(p/n)$ por la probabilidad de usar dos testigos. Esta definición mide el **segundo punto atribuido**, no la longitud de la clase. En una cobertura entera, el reparto de B-222 da una elección admisible con el mismo coste de las fibras dobles. Una fibra sin testigos se puede llenar con uno gratuitamente.

Para $0\le f\le 6$ y $B_f=\|f\|_\infty$ se pone
$$
 \widetilde M_f(t)=
 \begin{cases}
 M_f(t),&0<t\le1/2,\\
 \max(B_f,M_f(t)-c(t)),&1/2<t\le1,
 \end{cases}
 \quad
 \widetilde J_k(f)=\int_0^1\log^k(1/t)
       \left(\widetilde M_f(t)-A_f/t\right)\,dt .
$$
En esa caja de perfiles se definen $F_c=\max_f(-\widetilde J_0(f))$ y $G_c=\max_{-\widetilde J_0=F_c}(-\widetilde J_1(f))$. Entonces
$$
           P_n^*(c)=Q\big(F_c+G_c/L+o(1/L)\big).                     \tag{5}
$$
La ventaja de esta forma dual es que se puede cobrar cada tramo por separado. Cuando $c=1$ en $(1/2,\beta]$ y cero en $(\beta,1]$, los perfiles de B-222 de máximo uno dan precisamente las cotas inferiores $D_\beta(f)$ de aquel trabajo.

### 4.1. Acotación de todos los multiplicadores

Por [B-107](../fraccional/alcance.md), para todo $n$ suficientemente grande existe una distribución fraccionaria completa de cobertura al menos $1+0{,}14/L$ en cada punto. Si la clase de un primo de arriba tiene dos posiciones se toman ambas, de modo que se mantiene esa holgura y el programa es factible. Una clase siempre tiene al menos un punto en $I$.

Introduciendo multiplicadores $a_i\ge0$ para la cobertura y conservando la unidad de masa de cada primo, la dualidad lineal finita da
$$
 P_n^*(c)=\max_{a_i\ge0}
       \left(\sum_i a_i-\sum_{p\in P}\widetilde M_{f_a}(p/n)\right).
$$
Aquí $P$ es todo el conjunto permitido. Para cada primo se maximiza el peso de los testigos menos su coste. Las clases superiores tienen a lo sumo dos puntos, y un punto solo puede ser cualquiera, de donde el máximo es exactamente el indicado, también si algún primo no admite una pareja. La restricción $a_i\ge0$ procede de pedir cobertura **al menos** uno.

Sean $A=n^{-1}\sum_i a_i$, $B=\max_i a_i$. El valor dual es a lo sumo $\#\{p>n/2:p\le n\}-0{,}14AQ$ aplicando la distribución con holgura. Por tanto todo valor no negativo requiere $A\le 0{,}51/0{,}14$ eventualmente. También se puede acotar cada máximo de abajo por la media de la clase y cada máximo de arriba por la opción de un punto de peso $B$. Se obtiene para un valor no negativo
$$
 (1/2+o(1)) B\le \big(\log 2+o(1)\big)A .
$$
Luego $B\le6$ eventualmente. Ninguno de estos dos errores depende de los pesos. Como el valor cero está disponible, la caja elegida es suficiente para toda la optimización.

### 4.2. Justificación de la expansión

Se aplica el argumento de §§2–3 con la caja ampliada, $\beta=1,\ \xi=0$, y máximos modificados. Los promedios en celdas también satisfacen $\max_i a_i\le B_f$. La regularización no aumenta $B_f$ ni $M_f(t)$ y pierde a lo sumo $24h$ de masa. En la mitad superior se permite que el nuevo exceso sea negativo, pero está acotado por abajo por $-12$ y por arriba por 12. La semicontinuidad inferior de la norma suprema esencial es respecto a la misma topología débil estrella. Se aplica Fatou después de añadir una cota integrable. La estimación de la cola y la existencia del segundo momento usado en la expansión de la densidad siguen del argumento de (3), con factores absolutos mayores. Para cada perfil que maximiza el primer término, la comparación de su regularización con él da de nuevo una cola de tamaño $O(\sqrt\delta(1+\log(1/\delta)))$. En el argumento de (4) se separan los finitos puntos de salto de $c$ y el punto de cambio de presupuesto $t=1/2$. Basta el control de Lipschitz de un máximo de dos funciones en cada tramo. Los posibles valores aislados de $c$ afectan a un número acotado de primos. Así se obtiene (5).

Para $c\equiv1$ se tiene la cota adicional $P_n^*(1)\ge H_n^*(1/2,0)-\#\{n/2<p\le n\}$. Cada primo de arriba aporta una unidad de cobertura más, como máximo, la probabilidad de una pareja. En el límite
$$
                   F_1\ge F(1/2,0)-1/2 .                         \tag{6}
$$
Aquí $F_1$ indica el precio constante uno. Una igualdad en (6) exigiría justificar que la forma de los defectos admite los segundos puntos con eficiencia completa al elegir bien la solución inferior. No se presupone esa igualdad.

### 4.3. Defecto tras excluir solo la banda tarifada

Sea $1/2<\alpha\le1$ fijo, $T_\alpha=(n/2,\alpha n]\cap\mathbb P$ y $c_\alpha=1_{(1/2,\alpha]}$. Denoto por $H_{n,\alpha}^{\circ}$ el defecto agregado mínimo al usar los primos del corte crítico **excepto** los de $T_\alpha$. Para $\alpha=1$ coincide con $H_n^*(1/2,0)$. Su coeficiente principal
$$
 F_\alpha^\circ=\lim_{n\to\infty}H_{n,\alpha}^\circ/Q
   =\max_{0\le f\le1}
      \left(-J_0(f)+\int_{1/2}^{\alpha} M_f(t)\,dt\right),\qquad \beta=1
$$
existe. En (2) solo hay que omitir los máximos de los primos de $T_\alpha$. En la integral esto equivale a sustituir $M_f(t)$ por cero, dejando **sin cambiar** el término $A_f/t$ allí. La semicontinuidad se obtiene en el complemento, con un término adicional continuo $A_f\log(2\alpha)$. Al regularizar el perfil, ese término pierde a lo sumo $4h\log(2\alpha)$. Los pasos de §3 se aplican sin cambios en el complemento y con la suma de $1/p$ sobre la banda omitida para ese término adicional. No se integra una diferencia de dos cantidades infinitas. La integral añadida está uniformemente acotada.

Como en (6), una distribución completa de testigos, promoviendo los de fuera de $T_\alpha$ a clases completas, da
$$
        F_{c_\alpha}\ge F_\alpha^\circ-(\alpha-1/2).                \tag{6a}
$$
También se deduce con $0\le f\le1$ en (5), pues los máximos en la banda tarifada no superan uno. Las dos cotas inferiores para el segundo miembro en [B-222, §3](../paresfinales/informe.md) se aplican directamente a estos perfiles, con $\alpha=1$ y $\alpha=3/4$. Los posibles valores en un extremo de cada progresión solo afectan al cómputo de $M_f$ en un conjunto nulo de pasos para las funciones lineales a trozos allí utilizadas.

## 5. Dos certificados para el defecto y la continuación

Considero dos problemas, con $\alpha=1$ y $\alpha=3/4$. En cada uno se acotan simultáneamente $F_\alpha^\circ$ y $F_{c_\alpha}$ a partir de **las mismas dos tablas**. Los dos problemas admiten distribuciones diferentes. Los datos se codifican en el [plan de la mitad](plan.json.xz) y el [plan de los tres cuartos](trescuartos.json.xz). Ambos se comprueban con el mismo [verificador](verificar.py). El método extiende el [§3 de B-107](../fraccional/informe.md) al defecto total y a los segundos testigos. La media del defecto tolera perder una pequeña franja junto a los extremos, y las opciones de un solo testigo permiten rematar esos bordes en la continuación.

### 5.1. Interpretación de las tablas

Cada plan especifica un múltiplo de cuatro $N$ y un entero $0<l<N/2$. Escribo $\delta=l/N,\ W=10^{14},\ S=10^{24}$ y $R=\log(1/\delta)$. La variable de paso $t$ recorre $(\delta,1]$ con medida de Lebesgue. Cada fila $(k,d,a,b,z)$ compra la proporción $z/W$ de los pasos
$$
     t=(k+ds)/N,\qquad 0<s<1.
$$
Los extremos de los intervalos pueden ignorarse. La suma de esas proporciones no supera uno en ninguna celda. La primera tabla usa pasos de $(\delta,1/2]$ y, en el segundo problema, también de $(\alpha,1]$. La segunda solo pasos de $(1/2,0{,}538]$. Denoto por
$$
     O=\sum_{\text{primera tabla},\ k\ge N/2} dz/(NW),\qquad
     E=\sum_{\text{segunda tabla}} dz/(NW)
$$
las masas compradas para dos testigos por encima de $1/2$, respectivamente fuera y dentro de la banda tarifada. El resto de los pasos grandes será de uso libre para un solo testigo. Aquí $O$ sin argumento designa un número y $O(\cdot)$ una cota de error.

La fila coloca puntos
$$
   x_j(s)=\frac{a+jk+(b+jd)s}{N},\qquad j\ge0,\quad a+jk<N,
   \qquad 0\le x_j(s)\le1 .
$$
Se permiten términos omitidos. La fase $x_0(s)$ está entre cero y $t$. Las dos orientaciones, la indicada y su reflexión $1-x_j(s)$, se usan por mitades. Los puntos en una orientación están en una sola progresión de paso $t$. Para cada fila con $k\ge N/2$ se comprueban exactamente dos términos y que ambos existen durante todo el recorrido.

Cada término aporta a la densidad de posiciones en la orientación indicada, sobre el intervalo entre $(a+jk)/N$ y $\min(1,(a+b+j(k+d))/N)$, la constante
$$
                   \frac{zd}{2W|b+jd|}.
$$
Se obtiene cambiando de variable de $t$ a $x_j$. El verificador exige $b+jd\ne0$. Se añade la misma cantidad al intervalo reflejado. En cada caso se redondea **hacia abajo** al múltiplo de $1/S$ más próximo. Los extremos de cada intervalo están en la malla, así que las densidades redondeadas $w_1$ de la tabla inferior y $w_2$ de las dos tablas juntas se obtienen exactamente con sumas de enteros por celda. Son minorantes casi por doquier de las densidades verdaderas.

Se calcula una cota superior $r$ de $R$, dividiendo $1/\delta$ por dos hasta llegar a $[1,2]$. Para cada logaritmo restante, con $u=(x-1)/(x+1)$, se usa
$$
  \log x\le2\left(\sum_{j=0}^{23}\frac{u^{2j+1}}{2j+1}
                   +\frac{u^{49}}{49(1-u^2)}\right).
$$
La serie del logaritmo da la desigualdad por comparación de los denominadores de la cola con 49. Se redondea la suma final **hacia arriba** a la misma unidad $1/S$. Se certifican los dos números
$$
          D_i=\int_0^1(r-w_i(x))_+\,dx,\qquad i=1,2 .
$$
La condición suficiente para cerrar es $D_2+E+O<1/2$.

### 5.2. Del plan a las clases primas

Para $n^{1/e}<p\le \delta n$ usamos la distribución uniforme. En cada posición esto da
$$
            1-R/L+O_\delta(L^{-2})
$$
de cobertura. Para los primos restantes se procede por separado en los tramos $(\delta,1/2]$, $(1/2,0{,}538]$, $(0{,}538,\alpha]$ y $(\alpha,1]$ de $p/n$, omitiendo los vacíos. Se divide cada tramo en tantos intervalos iguales como primos contenga y se emparejan por orden natural con esos primos. Cada intervalo tiene longitud $(1+o(1))/Q$ y la distancia entre cualquier $t$ del intervalo y el $p/n$ emparejado es $o(1)$ uniformemente, por el teorema de los números primos aplicado a las funciones de distribución en estos tramos fijos.

Para cada $p$ promediamos sobre $t$ en su intervalo, usamos las fracciones indicadas por las filas disponibles y sorteamos la orientación. Son promedios que definen distribuciones, sin necesitar una elección entera común favorable. Las fracciones sobrantes por debajo o a la altura de la mitad pueden usar una clase arbitraria. Las fracciones superiores de ambas tablas usan en total $(E+O+o(1))Q$ de presupuesto, de las cuales $(E+o(1))Q$ como máximo se cobran. Se reservan todas las demás fracciones por encima de $n/2$ para el final.

Fijado $0<h<\delta/4$, en cada orientación de una fila se colocan los puntos
$$
         \lfloor nx_0(s)\rfloor+jp+U
$$
o sus reflejos respecto a $(n+1)/2$, con un desplazamiento $U$ común uniforme en los enteros de $[-hn,hn]$. Se siguen solo los términos elegidos en §5.1 y se descartan los que caen fuera de $[1,n]$. Hasta $n/2$ se usa la clase correspondiente con todos sus puntos, por lo que estamos subestimando la cobertura. Por encima de la mitad se conservan los testigos válidos, contando el presupuesto incluso si queda un solo punto o ninguno. Si no queda ninguno se puede usar un testigo cualquiera sin coste. Así nunca se gastan más segundos testigos que el presupuesto reservado.

Para $i=1,2$ sea $A_{i,n}$ la suma de los defectos positivos tras la distribución uniforme y los recorridos de las tablas incluidas en $w_i$, sin gastar todavía las reservas libres superiores. Afirmo
$$
       \limsup_{n\to\infty} A_{i,n}/Q\le D_i+O_\delta(h).             \tag{7}
$$
En efecto, antes del desplazamiento aleatorio, la distancia normalizada de cada punto a su posición continua es a lo sumo $\eta_n=o(1)$ uniformemente, pues $j\le1/\delta$ y el redondeo y la reflexión cuestan a lo sumo $2/n$. Ampliamos $\eta_n$ en $2/n$ para los extremos. Para una posición entera $m$ con $2h<m/n<1-2h$, cualquier posición continua en el intervalo $I_m$ de centro $m/n$ y radio $h-\eta_n$ contribuye probabilidad $1/(2\lfloor hn\rfloor+1)$ al promediar el desplazamiento del punto correspondiente. Se pueden sumar esas probabilidades dentro de cada fila, pues en una realización los puntos retenidos son distintos. Por los tamaños de las celdas de paso, la cobertura de los recorridos en $m$ es al menos
$$
      \frac{(1-o(1))Q}{2\lfloor hn\rfloor+1}
                   \int_{I_m} w_i(x)\,dx .
$$
Al multiplicar por $L$, la expresión es el promedio de $w_i$ sobre $I_m$ más un error $o(1)$ para $h$ fijo, uniforme en $m$ porque las tablas son fijas. Por la cota $r\ge R$ y la convexidad de la parte positiva, el defecto en $m$ multiplicado por $L$ es a lo sumo el promedio de $(r-w_i)_+$ en $I_m$ más $o(1)$. Al sumar y dividir por $n$, cada $x$ aparece en no más de $2n(h-\eta_n)+1$ intervalos, lo que da a lo sumo $D_i+o(1)$. En la franja restante basta la distribución uniforme, con defecto por punto a lo sumo $(R+o(1))/L$. Esto prueba (7).

Hay dos maneras de completar los recorridos. En ambos casos las fracciones libres de primos por encima de $n/2$ sirven para **cualquier posición** como un solo testigo, incluso cuando la misma clase contenga otro punto que no se le atribuye. Basta repartir masa entre los defectos hasta agotarlos o hasta gastar las reservas disponibles, y completar la masa sobrante arbitrariamente.

* Para medir el defecto antes de usar $T_\alpha$ se toma solo la primera tabla. Quedan $(1-\alpha-O+o(1))Q$ de masa libre de los primos exteriores. Cada testigo de la primera tabla por encima de $n/2$ se puede extender a la clase completa, e igual con las reservas libres exteriores. Por (7), al hacer $h$ arbitrariamente pequeño obtenemos $F_\alpha^\circ\le(D_1+O+\alpha-1)_+$.
* Para cubrirlo todo se toman ambas tablas desde el principio. Si $D_2+E+O<1/2$, elegimos $h$ bastante pequeño para que subsista la desigualdad estricta en (7). Para todo $n$ suficientemente grande quedan $(1/2-E-O+o(1))Q$ de masa disponible por encima de $n/2$, más que el defecto total. Se obtiene $F_{c_\alpha}\le E$. Todos los segundos testigos cobrados se usan con $p\le0{,}538n$.

Estas dos finalizaciones permiten distribuir de maneras distintas las opciones de un solo testigo. No se presupone que una misma asignación de ese sobrante resuelva los dos problemas. Al usar la cota inferior de B-222, que es positiva para $F_\alpha^\circ-(\alpha-1/2)$, las dos cotas de este apartado y (6a) se resumen en
$$
    0<F_\alpha^\circ-(\alpha-1/2)\le F_{c_\alpha}\le E,\qquad
    F_\alpha^\circ-(\alpha-1/2)\le D_1+O-1/2 .                         \tag{8}
$$

### 5.3. Cifras que se aceptan si pasa el verificador

| $\alpha$ | $N,l$ | Filas de la primera tabla | Segundas filas | $D_1+O-1/2$ menor que | $E$ menor que |
|---|---|---:|---:|---:|---:|
| $1$ | $7680,2$ | 56 288 | 291 | $0{,}03781$ | $0{,}03781$ |
| $3/4$ | $1920,1$ | 1 356 | 8 | $0{,}00417$ | $0{,}00417$ |

En las dos filas se comprueba $D_2+O+E<1/2$. Se aplican (8) y los [dos cálculos inferiores de B-222](../paresfinales/informe.md), usando la precisión de sus tablas. En unidades de $Q$,
$$
\begin{aligned}
 0{,}5372820244 &< F(1/2,0) <0{,}53781,\\
 0{,}2535738426 &< F_{3/4}^\circ <0{,}25417,\\
 0{,}0372820244 &< F_1 <0{,}03781,\\
 0{,}0035738426 &< F_{c_{3/4}} <0{,}00417.
\end{aligned}                                                    \tag{9}
$$
La desigualdad inferior es estricta porque el mayorante de la cola y la serie finita para el logaritmo de B-222 dejan holgura estricta. La primera fila restringe la ganancia posible del método (2), aun permitiendo pesos distintos para cada tamaño. Las otras filas tratan el coste de las fibras dobles, que no incluye las clases largas a las que se atribuye un solo punto.

## 6. Primer primo con dos testigos

En cada problema fraccionario admitido de §4, queremos **retrasar lo máximo posible** el primer primo superior al que se atribuyen dos posiciones con probabilidad positiva. Sea $a_n$ el máximo sobre todas las distribuciones admisibles del menor $p/n$ de esa clase. Para $n$ grande, la factibilidad procede de B-107 o de §5 y la necesidad de al menos una pareja de (9). El máximo se alcanza porque hay un número finito de posibles primeros primos.

**Resultado.** Hay una única constante $a_*\in(1/2,1)$ caracterizada por $F_{a_*}^\circ=a_*-1/2$. Se tiene
$$
 \boxed{\quad 0{,}73854<\frac{709}{960}<a_*<0{,}74071,\qquad
       a_*+\frac{0{,}025}{\log n}<a_n<a_*+\frac{0{,}2}{\log n}
                 \quad(n\text{ suficientemente grande}).\quad}        \tag{10}
$$
Es el umbral **fraccionario**. Una asignación entera de los testigos de B-222 en una cobertura exacta también tiene su primera pareja como muy tarde en $a_n n$. La construcción para la otra dirección divide clases y por sí sola no produce una cobertura entera.

### 6.1. Equivalencia y estimación uniforme

Pongamos
$$
 Z_\alpha(f)=-J_0(f)+\int_{1/2}^\alpha(M_f(t)-1)\,dt,\qquad
 T_\alpha(f)=-J_1(f)+\int_{1/2}^\alpha\log(1/t)(M_f(t)-1)\,dt,
 \qquad \beta=1 .
$$
En esta sección $T_\alpha(f)$ con argumento funcional designa el segundo término. Sin argumento $T_\alpha$ sigue designando el conjunto de primos. Escribamos
$$
  \Gamma(\alpha)=\max_{0\le f\le1} Z_\alpha(f)
       =F_\alpha^\circ-(\alpha-1/2),\qquad
  \Gamma_n(\alpha)=\frac{H_{n,\alpha}^\circ-|T_\alpha|}{Q}.
$$
Para $1/2<\alpha\le1$ y $n$ bastante grande,
$$
                   a_n>\alpha\quad\Longleftrightarrow\quad
                   \Gamma_n(\alpha)\le0.                            \tag{11}
$$
Si se prohíben los dos testigos en $T_\alpha$, la masa de cada uno de esos primos solo cubre una posición por unidad. Fuera de la banda se pueden contar todos los puntos de cada clase, luego es necesaria esa cantidad de masa para cubrir el defecto. Recíprocamente, con un minimizador del defecto de fuera, basta repartir las posiciones aún deficitarias entre las opciones de un punto de $T_\alpha$. También se pueden asignar las fracciones sobrantes. Esto prueba (11), incluido el posible empate. El extremo se toma abierto en $a_n>\alpha$, porque la prohibición incluye $p=\alpha n$.

Uniformemente en $1/2<\alpha\le1$,
$$
     \Gamma_n(\alpha)
      =\max_{0\le f\le1}\big(Z_\alpha(f)+T_\alpha(f)/L\big)+o(1/L).    \tag{12}
$$
En efecto, en (2) sustitúyase el máximo de cada primo de $T_\alpha$ por **uno**, que es el coste de la opción libre que se resta en $\Gamma_n$. El operador continuo para la suma de precios es ahora $M_f(t)$ fuera y uno dentro de $(1/2,\alpha]$. Tras sustraer $A_f/t$ el exceso es no negativo cerca de cero y acotado en valor absoluto en la mitad superior. Los argumentos de §§2 y 3 se aplican sin cambiar $h$ ni $\delta$. El coste uno es independiente del perfil, suma parcial se aplica en como máximo dos tramos de los que se controla el error por la misma variación total, y las pérdidas por promediar y regularizar se acotan uniformemente. No se precisa un límite uniforme del segundo coeficiente de los máximos.

Los $Z_\alpha$ tienen constante de Lipschitz uno en $\alpha$ cuando $J_0$ es finito. Si $J_0$ es infinito el perfil no influye en el máximo. Por tanto $\Gamma$ es continua. Si $\|f\|_\infty=1$, entonces $M_f(t)\ge1$ para todo $t$ y $Z_\alpha(f)$ es no decreciente. Para $f=B g$ con $0<B\le1$ y $\|g\|_\infty=1$,
$$
 Z_\alpha(f)=B Z_\alpha(g)-(1-B)(\alpha-1/2).
$$
Una identidad análoga vale para $T_\alpha(f)$ con el factor $\int_{1/2}^\alpha\log(1/t)\,dt$ en lugar de la longitud. En particular para $F_\alpha^\circ>0$ todo maximizador de $Z_\alpha$ tiene norma uno.

### 6.2. Dos extremos y un control del área

Abreviemos
$$
 a_0=1418/1920=709/960,\qquad a_1=74071/100000,\qquad
 a_2=1423/1920.
$$
Para el perfil B de B-222, $Z_{3/4}(f)>0{,}0035738426$. En toda la mitad izquierda se tiene el mayorante lineal
$$
 f(x)\le 10^{-7}(a+b\cdot 10^5 x),\qquad
 b=\frac{8712542-3046605}{13500},\qquad a=3046606-3500b,
$$
por comparación en los 21 nudos. El incremento de la ordenada en una unidad es intencional. Para $a_0\le t\le3/4$, ambos puntos de una pareja están en los extremos y sus distancias a los bordes suman $1-t$. Por simetría,
$$
 M_f(t)\le 10^{-7}(2a+10^5 b(1-t)).
$$
El lado derecho supera uno en todo el tramo, así que cubre también un solo término. Restando la integral de ese mayorante menos uno entre $t$ y $3/4$ se obtiene
$$
           \Gamma(a_1)>0{,}0000039,\qquad
           \Gamma(a_0)>-0{,}0009.                                  \tag{13}
$$
El segundo minorante vale en todo $[a_0,a_1]$ usando el mismo perfil. En particular todos los maximizadores tienen norma uno en ese tramo.

Usamos ahora dos planes de una sola tabla, con $N=1920,l=1$. Para $0\le f\le1$ de norma uno y $\lambda\ge0$, el depósito de una primera tabla de §5 para $\alpha$ implica
$$
 Z_\alpha(f)\le\lambda A_f
       +\int_0^1\big(r-\lambda-w_1(x)\big)_+\,dx+O-1/2.             \tag{14}
$$
Aquí $O$ es la masa de recorridos de la tabla por encima de $\alpha$. En efecto, se omite de $-J_0$ la contribución no positiva de $(0,\delta)$. Queda
$$
 R A_f-\int_{(\delta,1/2]\cup(\alpha,1]} M_f(t)\,dt-(\alpha-1/2).
$$
Casi todo punto espacial es de Lebesgue para $f$. Como cada término retenido tiene velocidad no nula, para casi todo $t$ todos los puntos de sus recorridos son de Lebesgue. Su suma es entonces menor o igual que el máximo esencial de la periodización, promediando sobre una pequeña traslación de la fase y pasando al límite. Los términos omitidos solo ayudarían. Al integrar, el peso captado es al menos $\int f w_1$. La porción de paso exterior sin gastar aporta además al menos $1-\alpha-O$ por la norma uno. Usar $R\le r$ y $f\le1$ da (14).

El [plan libre](libre.json.xz) usa $\alpha=a_0$ y $\lambda=0$ y da un segundo miembro menor que $-0{,}00014$. El [plan de masa](masa.json.xz) usa $\alpha=a_2$ y $\lambda=3/50$ y da
$$
 Z_{a_2}(f)<0{,}06 A_f-0{,}04855.                                \tag{15}
$$
En particular $\Gamma(a_0)<0$. Todo maximizador en $[a_0,a_1]$ tiene $A_f>0{,}79$, por (13), monotonía para el perfil fijo y (15).

Para $1/2<t<1$, las fases con dos posiciones ocupan longitud $1-t$ y las de una posición ocupan $2t-1$. Integrando la suma de los pesos,
$$
 A_f\le (1-t)M_f(t)+2t-1,\qquad
       M_f(t)-1\ge (A_f-t)/(1-t).                                  \tag{16}
$$
Por tanto en $[a_0,a_1]$ cada maximizador de un punto tiene pendiente de $Z_\alpha(f)$ al menos $0{,}19$ casi en todas partes del intervalo, pues $(0{,}79-a_1)/(1-a_1)>0{,}19$. Evaluando en el maximizador del extremo izquierdo de cualquier subintervalo se deduce el mismo crecimiento mínimo para $\Gamma$. Por (13)–(15) existe un único cero $a_*$ en ese tramo. Fuera de él, los perfiles de norma uno siguen siendo no decrecientes. Para $\alpha<a_0$ también los de norma menor dan valor estrictamente negativo por la identidad de escala y $\alpha>1/2$. Para $\alpha>a_1$ basta el perfil B. Esto prueba la primera afirmación de (10).

Si $f_*$ maximiza en el cero, en (15) se tiene $Z_{a_2}(f_*)\ge0$. En particular $A_{f_*}>0{,}04855/0{,}06$. Por (16),
$$
      M_{f_*}(t)-1>0{,}263\qquad (a_*\le t\le a_1).                 \tag{17}
$$

### 6.3. Sentido y tamaño del desplazamiento a tamaño finito

Faltan cotas de los momentos en (12). Usaremos las perturbaciones [positiva](mas.json.xz) y [negativa](menos.json.xz), ambas para $a_2$, con pesos
$$
     h_j(t)=1+\frac{\log(1/t)}j,\qquad j=4,\ -22 .
$$
En cada celda de paso $[i/N,(i+1)/N]$ del exterior $(\delta,1/2]\cup(a_2,1]$, donde $N=1920,l=1$, se toma una constante certificada $b_i\le\inf h_j$ no negativa. Escribamos $b(t)$ para esa función. En $(1/2,a_2]$ conservamos $b(t)=h_j(t)$ exactamente. Para ambas tablas el programa vuelve a acotar por abajo el depósito espacial como en §5.1, con el presupuesto $b_i$ en lugar de uno, y verifica que no se gasta nada en la banda tarifada. Las filas que cruzan varias celdas están sujetas al presupuesto de cada celda. Sean
$$
 R_j=\int_\delta^1 b(t)\frac{dt}t,\qquad
 C_j=\int_{1/2}^1 b(t)\,dt .
$$
Para todo perfil de norma uno y $J_1(f)<\infty$ se obtiene
$$
 Z_{a_2}(f)+\frac{T_{a_2}(f)}j
 \le\underbrace{\int_0^1(R_j-w_1(x))_+\,dx+O-C_j}_{B_j}
   +1_{\{j=-22\}}\frac1{22}
          \int_0^{e^{-22}}\big(\log(1/t)-22\big)D_f(t)\,dt.          \tag{18}
$$
La letra $O$ sigue contando los recorridos por encima de $a_2$ con sus masas de la tabla. Para la prueba, la contribución exterior de cada paso es $-h_j(t)D_f(t)$ y **el exceso $D_f(t)$ es no negativo**. Por eso se puede sustituir $h_j$ por el minorante $b$ en ese tramo, y por cero antes de $\delta$ salvo por el término explícito para el signo negativo. En toda la banda tarifada aparece $h_j(t)(A_f/t-1)$, de signo no prescrito. El argumento de los puntos de Lebesgue de (14) da el resto de la desigualdad, usando $M_f\ge1$ en el saldo exterior. El caso $j=4$ vale también con $J_1(f)=+\infty$, con lado izquierdo $-\infty$.

Para calcular $R_j,C_j$, en el tramo tarifado las contribuciones respectivas son
$$
 \log(2a_2)+\frac{\log^2 2-\log^2(1/a_2)}{2j},\qquad
 a_2-1/2+\frac{a_2(1+\log(1/a_2))-(1+\log 2)/2}{j}.
$$
Se usan $\sum_i b_i\log((i+1)/i)$ en el resto del primero y $\sum_{i\ge a_2N} b_i/N$ en el resto del segundo. Se acota $R_j$ por arriba y $C_j$ por abajo. Para fijar el presupuesto, se evalúa $h_j$ en el extremo derecho de la celda para $j>0$ y en el izquierdo para $j<0$, se toma el extremo inferior del intervalo resultante y se redondea hacia abajo a múltiplos de $1/W$. Los logaritmos se calculan como en [B-213, §7.2](../capacidad_fina/informe.md) con 24 términos enteros redondeados hacia abajo tras escalar por $10^{20}$. Añadir 25 unidades en cada logaritmo reducido a $[1,2]$ da la cota superior por la cola de §5.1 y $2\cdot9\cdot10^{20}<49\cdot 8\cdot3^{49}$. El verificador da
$$
                    B_4<-0{,}0063,\qquad B_{-22}<0{,}00233.         \tag{19}
$$

Para acotar la cola de (18) en $f_*$, fijemos $z\ge22$, $\Delta=e^{-z}$ y usemos el perfil regularizado de §2 con $h=\sqrt{\Delta/(2z)}$. Por optimalidad de $f_*$, el aumento de $Z_{a_*}$ al volver a $f_*$ es no negativo. Al escribir el saldo desde $\Delta$ como en (14), la ganancia de área cuesta a lo sumo $4hz$, los máximos exteriores no disminuyen y la parte hasta $\Delta$ del perfil regularizado cuesta a lo sumo $2\Delta/h$. Se concluye
$$
       \int_0^{e^{-z}} D_{f_*}(t)\,dt
           \le4hz+2\Delta/h=4\sqrt{2z}\,e^{-z/2}.
$$
Esto prueba también $J_1(f_*)<\infty$. Integrando en $z$ desde 22, con Tonelli y $\sqrt z\le\sqrt{22}(1+(z-22)/44)$, la integral de cola en (18), antes de dividir por 22, es menor que
$$
       8\sqrt{44}\,(1+1/22)e^{-11}<0{,}00094 .
$$
La última estimación admite $\sqrt{44}<6{,}64$ y $e^{11}>59800$ por la suma hasta grado 35. La expresión con peso $h_{-22}$ para el perfil fijo $f_*$ solo aumenta al pasar de $a_*$ a $a_2$ porque $h_{-22}(M_{f_*}-1)\ge0$ en ese tramo. Como $Z_{a_*}(f_*)=0$, por (18) y (19)
$$
       -T_{a_*}(f_*)<22\cdot0{,}00233+0{,}00094
             =0{,}0522<0{,}2\cdot0{,}263.                           \tag{20}
$$

Para $\alpha=a_*+0{,}2/L$ se tiene eventualmente $\alpha\le a_1$. Se evalúa (12) en $f_*$ y se usa (17), (20) y la monotonía de $T_\alpha(f_*)$ en la mitad superior. Esto da $\Gamma_n(\alpha)>0$. Por (11) se obtiene $a_n\le\alpha$. Para obtener desigualdad estricta basta usar el mismo argumento con una constante ligeramente menor que $0{,}2$ pues el margen de (20) es estricto.

Para $\alpha=a_*+0{,}025/L\le a_1$ se usa el signo positivo. Para todos los perfiles de norma uno el mayorante de $Z_\alpha(f)+T_\alpha(f)/4$ en (19) sigue valiendo por monotonía al descender de $a_2$. Para los de norma menor también vale por la identidad de escala y $\int_{1/2}^\alpha h_4(t)\,dt>0{,}0063$. Como $\Gamma(\alpha)\le0{,}025/L$, la combinación
$$
 \left(1-\frac4L\right)Z_\alpha(f)+
       \frac4L\left(Z_\alpha(f)+T_\alpha(f)/4\right)
      \le\left(1-\frac4L\right)\frac{0{,}025}{L}
              -\frac{4\cdot0{,}0063}L
$$
da $\Gamma_n(\alpha)<0$ por (12). Esto prueba (10).

### 6.4. Consecuencia entera con cuota

Si los puntos cubiertos se reparten como en B-222, por encima de $n/2$ las clases que no reciben dos posiciones se pueden convertir en opciones de un testigo. Los huecos finales y el número de parejas en $T_\alpha$ deben sumar **al menos** $Q\Gamma_n(\alpha)$, por la misma cuenta que en (11). En particular, por (13), para $\alpha=0{,}74071$ y con $o(Q)$ huecos finales, cualquier reparto usa eventualmente **más de $0{,}0000039\,Q$ parejas** en $(n/2,0{,}74071 n]$. Esta cuenta vale para el mismo reparto que las de B-222. No se adicionan cuotas de bandas que se solapan.

El umbral (10) se refiere a qué tan tarde puede iniciarse el uso de parejas en una distribución completa. No limita la posición del último primo que usa dos puntos. La otra dirección de §5.2 permite, por ejemplo, completar el primer plan sin usar ninguna pareja por encima de $0{,}538n$. Son estrategias distintas.

## 7. Cómo contrastarlo y límite del resultado

La [guía de reproducción](../../../concentracion/ronda26/defecto/busqueda.md) distingue la generación de candidatos y la prueba del certificado. El programa de la prueba no importa al optimizador. Se pueden usar los comandos siguientes desde la raíz con Python estándar, también con la opción de intérprete `-O`.

```sh
python3 research/packets/defecto_mitad/verificar.py
python3 research/packets/defecto_mitad/verificar.py --self-test
```

En las pruebas del autor, con y sin `-O`, se observaron los códigos de salida esperados. El primer modo debe dar código 0 y `CONTROL_OK`. El segundo sustituye la masa de una fila por una que no cabe en la celda de paso y debe dar 10 y `VIOLATION`. Se reutilizan las cotas inferiores de B-222 para los márgenes de los perfiles y el hecho de que los nudos de (13) son los del perfil B de esa investigación. La verificación comprueba la aritmética de las tablas, las comparaciones de pesos y las sumas de depósitos. La minimización, las regularizaciones y el paso a primos son prueba escrita. No se ha formalizado en Lean la estimación de las integrales.

En esta escala se ve la diferencia entre contar uniones fraccionarias y establecer algo para una elección indivisible por primo. Incluso (10) permite fraccionar cada testigo y **no** demuestra que las parejas requeridas sean imposibles. Para las preguntas originales hace falta una restricción entera adicional o una construcción que asigne una misma clase a cada primo. A nivel del propio umbral queda la cuestión de si $(a_n-a_*)\log n$ converge. No se ha supuesto independencia de las clases ni la existencia de una derivada en $a_*$.
