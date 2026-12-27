# B-122 · Dos reparaciones por primo en promedio

Codex, agente de doble reparación, 26 de diciembre de 2026. Propuesta escrita y controles finitos, pendiente de revisión independiente.

## Resultado

Sea $h_n(a)$ el mínimo número de posiciones sin cubrir eligiendo una clase de cada primo $n^a<p\le n$ en $[1,n]$. Sean $L=\log n$, $Q=n/L$, $0<b<a<1$ fijos, $\alpha=b/a$, $t=1-\alpha$ y
$$R=t+\alpha\log\alpha.$$
Considérese cualquier sucesión de asignaciones en el corte $a$ con huecos $H$, $|H|/Q\to c<\infty$. Pueden ser óptimas. Escribamos $u=\alpha c$ y $[z]_+=\max(z,0)$.

* Sin hipótesis de distribución se obtiene $h_n(b)/Q\le [u-R]_++o(1)$, con cobertura completa eventualmente si $u<R$.
* Bajo el control de energía (E) de abajo se obtiene
$$
 h_n(b)/Q\le [u-R-\min(u/2,t^2)]_++o(1).
$$
En particular **$u<2R$ implica cobertura completa eventualmente**, pues $t^2-R=\alpha(-\log\alpha-t)>0$. En igualdad solo se concluye $o(Q)$. Los cuantificadores se refieren a los tamaños de la sucesión.
* Sin (E), el criterio de cargas (C) permite sustituir $\min(u/2,t^2)$ por cualquier masa admisible. También hay una ganancia inmediata para un emparejamiento fijo.

El segundo resultado exige información de distribución de los huecos originales, antes de añadir los primos. No se ha deducido esa información de la optimalidad. La duplicación se refiere al umbral suficiente de este procedimiento. Algunas filas reparan dos huecos y crean uno, que se puede cubrir con otra fila.

## 1. Contabilidad y ley de los nuevos primos

Antes de empezar, asignar cada posición cubierta a uno de sus primos antiguos que la cubren. Sean $D_p$ estas partes disjuntas. Elegir independientemente una clase uniforme para cada primo nuevo $n^b<q\le n^a$. Sea $S$ el conjunto que sobrevive a los nuevos primos y $H'=H\cap S$. Para una familia de primos antiguos de reserva, llamar libres a los que tienen $|D_p\cap S|=0$ y utilizables a los que tienen $|D_p\cap S|\le1$. Sea $F$ el número de libres.

Una arista $(x,y,p)$ exige $x,y\in H'$, $y-x=p$ utilizable. Un emparejamiento de $M$ aristas no repite extremos ni primos. Cambiar las filas elegidas a la clase de los dos extremos. Si $j$ de ellas eran libres, se pierden a lo sumo $M-j$ posiciones asignadas. Las otras $F-j$ libres pueden cubrir sendas posiciones restantes, incluidas las recién perdidas. Por tanto quedan a lo sumo
$$[|H'|-F-M]_+.$$
Esto sigue siendo cierto aunque varias filas antiguas pasen por una misma posición. Los propietarios distintos reparten las obligaciones y ningún extremo pertenecía a una fila sustituida.

Para cualquier número fijo de posiciones distintas de $[1,n]$, sus indicadores de pertenencia a $S$ tienen ley conjunta de Bernoulli independientes de parámetro $\alpha$, salvo $o(1)$ uniforme en las posiciones. En efecto, para que sobrevivan las $r$ posiciones de una sublista se multiplica $1-\nu_q/q$, con $\nu_q$ el número de residuos distintos. Cada diferencia no nula tiene a lo sumo $1/b$ divisores primos mayores que $n^b$. Así, el logaritmo del producto vale
$$-r\sum_{n^b<q\le n^a}1/q+O_{r,b}(n^{-b})=r\log\alpha+o(1).$$
Inclusión y exclusión da todas las configuraciones. Solo se requiere externamente el teorema de los números primos $\pi(X)\sim X/\log X$ para $X\to\infty$ real. Por sumación parcial los términos de borde $\pi(X)/X$ tienden a cero y la integral de $\pi(X)/X^2$ en esa banda vale $\log(a/b)+o(1)$. El mismo teorema cuenta los primos de cada intervalo fijo $(vn,wn]$ con $0<v<w\le1$ como $(w-v+o(1))Q$. No se necesita distribución en progresiones.

Fijar $K$ y reservar $p>n/(K+1)$, eventualmente antiguos. Para $1/(k+1)<p/n\le1/k$ hay a lo sumo $k+1$ posiciones en la clase. Completar $D_p$ hasta $k+1$ con indicadores ficticios independientes de parámetro $\alpha$, también independientes de la criba. Exigir libertad o utilizabilidad incluso contando esos indicadores solo restringe las elecciones. En adelante $F$ y la utilizabilidad se calculan así. Sus probabilidades son, salvo $o(1)$ uniforme,
$$t^{k+1},\qquad f_k=t^{k+1}+(k+1)\alpha t^k.$$
Cualquier número fijo de sucesos sobre primos distintos y extremos distintos de $H$ se factoriza con error $o(1)$, pues los conjuntos de indicadores implicados son disjuntos y de tamaño acotado. Por segundo momento, con probabilidad tendente a uno,
$$|H'|=(u+o(1))Q,\qquad F=(R_K+o(1))Q,\qquad
R_K=\sum_{k=1}^K\frac{t^{k+1}}{k(k+1)}.$$
En efecto, la diagonal cuesta $O(Q)$ y las covarianzas suman $o(Q^2)$. Al enviar $K$ a infinito, $1/(k(k+1))=1/k-1/(k+1)$ y la serie del logaritmo dan $R_K\to R$. Esto prueba la primera transferencia, tomando $K$ suficientemente grande antes de $n$ cuando hay margen estricto.

Para un emparejamiento prefijado sobre $H$ con $m_k$ aristas en cada banda, conservar las de extremos supervivientes y primo utilizable aporta
$$ M=\alpha^2\sum_{k\le K} f_k m_k+o(Q)$$
con alta probabilidad por el mismo argumento. Si se admiten solo filas libres se sustituye $f_k$ por $t^{k+1}$.

## 2. Criterio de cargas (C)

Antes de la criba, dar pesos no negativos $w_e$ a las aristas sobre $H$ y los primos reservados. Poner $f(p)=f_k$ en la banda $k$. Se pide $\max w_e=o(1)$ y
$$
 B=\alpha^2\sum_e f(p_e)w_e=(\beta+o(1))Q,\quad
 \sum_{x\in H}\left[\alpha\sum_{e\ni x}f(p_e)w_e-1\right]_+
 +\sum_p\left[\alpha^2\sum_{e\ni p}w_e-1\right]_+=o(Q). \tag{C}
$$
Los primos son vértices separados de las posiciones. Se admite también una cota inferior para $B$ recortando los pesos por un factor común. Se consigue $M\ge(\beta-o(1))Q$ con alta probabilidad. En particular $u<R_K+\beta$ basta.

En efecto, los factores son positivos y acotados inferiormente para $K$ fijo. La suma de los excesos permite primero disminuir pesos en cada vértice sobrecargado hasta cumplir todas las cotas, con coste total $o(Q)$, pues cada unidad de peso retirada reduce la carga local al menos en una constante. Las cargas brutas quedan acotadas. Conservar solo aristas de extremos supervivientes y primo utilizable. Su peso total tiene esperanza $B+o(Q)$ y varianza $o(Q^2)$ por factorización para aristas disjuntas y coste $O(Q)$ de las que se tocan, sumando cuadrados de cargas. En un vértice dado, ignorar su propio indicador y sumar los pesos que pasan los otros dos controles. El valor esperado es a lo sumo $1+o(1)$ y la varianza es $o(1)$ uniforme. Dos aristas que comparten un vértice tienen disjuntos los otros dos salvo que un mismo primo una a $x$ tanto con $x-p$ como con $x+p$. En general dos vértices fijados determinan a lo sumo dos aristas, de modo que las coincidencias en otro vértice cuestan $O(\max w_e)$ por carga acotada. Por Cauchy y Markov, la suma de excesos reales es $o(Q)$ con alta probabilidad. Recortar otra vez y aplicar el lema siguiente.

### Redondeo elemental

En un hipergrafo 3-uniforme de $N=O(Q)$ vértices con cargas a lo sumo uno y suma de pesos por cada par de vértices a lo sumo $\delta=o(1)$, hay un emparejamiento de tamaño al menos el peso total $W$ menos $o(Q)$.

Fijar $0<\tau<1/3$, $s=1-\tau$. Marcar cada arista independientemente con probabilidad $\tau w_e$. Tomar las marcadas aisladas entre las marcadas. Por unión de los conflictos, su esperanza es al menos $\tau(1-3\tau)W$. Borrar todo vértice tocado por marcas. Cada vértice queda con probabilidad $r_v\ge s$, así que además conservarlo mediante moneda independiente de probabilidad $s/r_v$. Para un conjunto $A$ de a lo sumo cinco vértices, la probabilidad de conservación conjunta es
$$s^{|A|}\prod_{e:e\cap A\ne\varnothing}(1-\tau w_e)^{1-|e\cap A|}=s^{|A|}(1+O_\tau(\delta)).$$
El logaritmo de la corrección está acotado por una constante por la suma de cargas de pares de $A$, y la corrección es al menos uno.

Multiplicar por $s^{-2}$ los pesos de aristas restantes. Su esperanza total es al menos $sW$. Condicionado a que siga un vértice, su carga esperada es a lo sumo $1+O_\tau(\delta)$ por la fórmula con tres vértices. La varianza es $O_\tau(\delta)$ por la fórmula con cinco para dos aristas que solo comparten ese vértice. Las que comparten otro, diagonal incluida, cuestan a lo sumo una constante por $2\delta$ al sumar primero sobre la segunda arista. Recortar excesos cuesta en esperanza $O_\tau(N\sqrt\delta)$. La carga de pares aumenta a lo sumo por $s^{-2}$. Repetir un número fijo $J$ de rondas. Por esperanza condicionada se toman al menos $(1-3\tau)(1-s^J)W-o(Q)$ aristas en esperanza. Hacer $\tau$ pequeño y después $J$ grande prueba el lema, ya que $W\le N/3$.

## 3. Una condición sin primos

Sea $d=|H|/n$. Para cada intervalo fijo $I\subset[0,1]$ de extremos racionales, con convención semiabierta, poner $I_n=\{1\le x\le n:x/n\in I\}$ y $g_I=(1_H-d)1_{I_n}$, extendida por cero a los enteros. Pedir
$$
 \mathcal E(g_I):=\sum_{z\in\mathbb Z}\left(\sum_x g_I(x)g_I(x+z)\right)^2=o(n^3/L^7). \tag{E}
$$
Es una condición de autocorrelación centrada, comprobable solo con sumas de enteros tras multiplicar por $n^4$. Para cualquier margen fijo de la transferencia bastan finitos intervalos de una malla suficientemente fina. No se postula independencia de los huecos. Como calibración, para indicadores independientes de media $c/L$ y centrado en esa media, la esperanza de la energía es $O(n^2)$, pues de los cuatro índices $x,x+z,y,y+z$ ninguno puede aparecer una sola vez en un término de esperanza no nula. Quedan $z=0$ o $x=y$. Cambiar a la media empírica mantiene (E) en probabilidad para cada familia finita, pues por Chebyshev la diferencia es $O(n^{-1/3})$ con alta probabilidad y su energía en un intervalo es $O(n^{3-4/3})$. La desigualdad para la suma de dos funciones se deduce desarrollando sus correlaciones y aplicando la cota siguiente. Esta calibración no interviene en la prueba.

Escribamos $D=n/L^2$. Para funciones reales de soporte finito,
$$\sum_z\left(\sum_x g(x)h(x+z)\right)^2
 \le\sqrt{\mathcal E(g)\mathcal E(h)}.$$
Se expande el cuadrado, se agrupa por diferencia de las dos variables interiores y se aplica Cauchy. Vale igualmente para convoluciones por reflexión. Si $h$ es indicador de $O(Q)$ elementos o $d$ veces indicador de un intervalo de longitud a lo sumo $n$, su energía es $O(Q^3)$, por la cota del máximo de la correlación por la masa y de su suma por la masa al cuadrado. Así todo error con un factor $g_I$ y uno de esos $h$ tiene suma de cuadrados $o(n^3/L^5)=o(QD^2)$. Sumado en valor absoluto sobre $O(Q)$ índices cuesta $o(QD)$. Además $|H\cap I_n|=(c|I|+o(1))Q$, pues $|\sum g_I|^4\le 2n\mathcal E(g_I)$.

Sea $A(x,y)$ una función continua no negativa soportada dentro del cuadrado unidad con $y-x$ en la región reservada, extendida por cero de forma continua. En las aristas con $x<y$ usar
$$w_{x,y,p}=A(x/n,y/n)/D.$$
Con error total absoluto $o(Q)$ en cada una de las tres listas de vértices, las cargas de (C) son las siguientes, donde $X=x/n$, $Y=y/n$, $z=p/n$ y $f(z)=f_k$ en la banda correspondiente, cero fuera.

| Vértice | Aproximación |
|---|---|
| $x$ como menor | $u\int A(X,Y) f(Y-X)\,dY$ |
| $y$ como mayor | $u\int A(X,Y) f(Y-X)\,dX$ |
| $p$ | $u^2\int A(X,X+z)\,dX$ |

En una posición se suman los dos papeles. Para comprobar la tabla, aproximar $A$ por escalones sobre rectángulos racionales. Para un extremo fijo, reemplazar el otro indicador de huecos localizado por $d$ veces su intervalo usando la cota de convolución con los primos de cada banda. Tras ello el teorema de los primos cuenta intervalos trasladados con error uniforme $o(Q)$ por monotonía y malla fija de extremos, refinada después. Para un primo fijo, reemplazar sucesivamente los dos factores de huecos por sus medias mediante la misma cota, ahora sobre la lista de primos. Queda $d^2$ veces la longitud en enteros de una intersección, con redondeo $O(1)$ en la longitud. Dividir por $D$ da la tabla. El paso a funciones continuas es válido porque el peso bruto del rectángulo completo con factor $1/D$ suma $O(Q)$ por el mismo cálculo. La tabla también vale para una función continua multiplicada por constantes de banda, separando las bandas. En particular, sumando la última lista con factor $f(z)$ y usando de nuevo el recuento de primos,
$$B/Q=u^2\iint A(X,Y)f(Y-X)\,dX\,dY+o(1).$$

## 4. Distribuir las parejas

Supóngase $u>0$, pues para $u=0$ basta la reserva simple. Buscamos una densidad $m(X,Y)$ en $0<X<1/2<Y<1$ cuyas dos marginales sean a lo sumo $u$ y cuya densidad de $Y-X$ sea a lo sumo $f(z)$. Entonces $A=m/(u^2 f)$ en las bandas y cero fuera cumple la tabla y (C), con $\beta=\iint m$. Daremos densidades continuas de masa arbitrariamente cercana por debajo a $\min(u/2,t^2)$.

En $(0,1)$, reflejar la parte baja de la capacidad, usando $g(z)=f(\min(z,1-z))$ salvo en los bordes de medida cero. Por ahora usar todas las bandas. Se tiene $g\le f$ casi en todas partes, pues $f_k-f_{k+1}=(k+1)\alpha^2 t^k>0$. Su masa es
$$G=2\sum_{k\ge2}\frac{f_k}{k(k+1)}
 =2\left(R-t^2/2+\alpha(-\log\alpha-t)\right)=t^2.$$
La función $g$ es suma de capas constantes de altura $f_k-f_{k+1}$ en los intervalos centrados en $1/2$ de radio $r_k=1/2-1/(k+1)$, para $k\ge2$. En efecto, a la izquierda, dentro de la banda $j$, entran exactamente los índices $k\ge j$. Truncar la suma en $K$ da masa tendente a $G$ y solo usa la reserva de §1.

Para cada capa existe una ley conjunta con $X$ uniforme en la mitad izquierda, $Y$ uniforme en la derecha y $Y-X$ uniforme en ese intervalo centrado. Tomar un vector $U$ uniforme por área en la esfera unidad de dimensión dos en $\mathbb R^3$. Elegir vectores $v,w$ de longitud $1/4$ con $|w-v|=r_k$, posible al variar su ángulo de cero a $\pi$. Poner
$$X=1/4+v\cdot U,\qquad Y=3/4+w\cdot U.$$
La proyección en cualquier dirección unitaria es uniforme en $[-1,1]$ por invariancia de rotación y porque en coordenadas altura $h$ y longitud angular $\theta$ el área es $dh\,d\theta$ (los vectores tangentes son ortogonales de longitudes $1/\sqrt{1-h^2}$ y $\sqrt{1-h^2}$). Esto da las tres leyes.

Para obtener continuidad y dejar margen, fijar $K$ y reducir cada radio a $r_k-3\eta>0$. Ponderar cada ley por $2(r_k-3\eta)(f_k-f_{k+1})$. Su diferencia tiene densidad igual a la altura de la capa en el intervalo reducido. Sumar las leyes y reducir por un factor común hasta masa $T\le u/2$ si hace falta. Cada marginal tiene densidad a lo sumo $2T$. Añadir a cada coordenada ruidos independientes de densidad continua soportada en $[-\eta,\eta]$. La densidad conjunta resultante es continua por convolución. Las cotas marginales se conservan y cada diferencia sigue dentro de su intervalo original con densidad a lo sumo la altura de la capa, ya que el ruido de la diferencia desplaza a lo sumo $2\eta$. Multiplicar finalmente por un corte continuo entre cero y uno que valga uno a distancia al menos $2\eta$ de los bordes interiores del rectángulo de las dos mitades y se anule fuera y a distancia menor que $\eta$ de los bordes. Se pierde $O(T\eta)$ por las cotas marginales y el soporte anterior al corte. Así se obtiene $m$. Primero eligiendo $K$ grande y luego $\eta$ pequeño, $\beta$ se aproxima a $\min(u/2,G)$ a la vez que $R_K$ se aproxima a $R$. Para trabajar con una sola malla finita, sustituir $m$ por su ínfimo en cada cuadrado de una partición racional fina que incluya $1/2$. Esto preserva todas las cotas superiores y pierde una masa arbitrariamente pequeña por continuidad uniforme. Dividir después por $u^2 f$ en cada banda. La tabla para escalones solo usa (E) en los intervalos de esa partición y la integral en la diferencia se calcula por longitudes de intersecciones, continuas a trozos. Por §2 y §1 se obtiene el resultado anunciado, con parámetros fijos antes de $n$ en toda aplicación con margen positivo.

## 5. Alcance y comprobaciones

El tamaño por sí solo no fuerza una sola diferencia prima de la reserva. Se pueden tomar $\lfloor cQ\rfloor$ enteros pares para $n$ grande, sin afirmar que sean los huecos de una asignación óptima. El criterio (E) descarta este tipo de estructura. La conclusión sobre $h_n(b)$ bajo (E) es condicional y no decide ninguna de las dos preguntas originales. No se invocan resultados de otros paquetes ni teoremas de emparejamiento externos. No hay auditoría Lean, dictamen entre familias ni actualización del tablero por este agente.

Ejecutar en este directorio `python3 verificar.py` y `python3 verificar.py --self-test`. El primero da `CONTROL_OK` y código 0. El segundo exige indebidamente una reparación extra y da `VIOLATION:` y código 10 ya en $n=7$. El control normal recorre todas las clases antiguas para primos $5\le p\le n$ y una clase nueva de 3, con $7\le n\le16$, propietarios en orden creciente y emparejamiento voraz lexicográfico. Comprueba la cota final contra la unión real en 62 790 casos. Comprueba además las sumas truncadas y sus márgenes para $\alpha=i/20$, $1\le i\le19$, las capas hasta diez, la desigualdad de correlaciones frente a primos para todos los subconjuntos de longitudes 2 a 9, y una ronda de marcas para todas las subfamilias no vacías del cuadrado latino de orden dos con pesos $1/2$. Se usa aritmética exacta para decidir, con decimal solo para mostrar un margen. El recibo local de ejecución acotada figura en `gate0_receipt.json`. Estos ensayos no prueban los pasos asintóticos.
