# Capacidad geométrica cerca de $1/e$

## Resultado

Sea $L=\log n$, $c_n=1/e+\xi_n/L$ con $\xi_n$ acotado y $P_n$ el conjunto de primos en $(n^{c_n},n]$. Permitimos repartir la unidad de cada primo entre sus clases, con cualquier distribución $\mu_p$ sobre $\mathbb Z/p$. Definimos
$$
 F_n=\max_{(\mu_p)}\min_{1\le m\le n}\sum_{p\in P_n}\mu_p(m\bmod p).
$$
Una cobertura real exige $F_n\ge1$. Por dualidad de juegos finitos, $F_n$ es también el mínimo sobre todos los pesos no negativos $w_m$ de suma uno de
$\sum_{p\in P_n}\max_a\sum_{m\equiv a\ (p)}w_m$.
Los pesos pueden depender arbitrariamente de $n$ y de los primos disponibles.

Existe una constante absoluta computable $C$ tal que
$$
 \boxed{F_n=1+\frac{C-e\xi_n+o(1)}L.}
$$
La sección final da cotas racionales para $C$. En particular $0,14303<C<0,149654$. Por tanto toda cobertura entera tiene
$$
 c_n\le 1/e+(0,149654/e+o(1))/\log n.
$$
Para esta última conclusión se puede quitar la hipótesis de $\xi_n$ acotado por monotonía, aplicando la exclusión a cada $\xi>0,149654/e$ fijo. La estimación que cuenta solamente techos da $\gamma/e$ en vez de $0,149654/e$, donde $\gamma=0,57721\ldots$ es la constante de Euler. La cota no cambia el límite $1/e$. Más aún, para $c_n=1/e$ la relajación admite cobertura con exceso uniforme para todo $n$ grande, de modo que incluso las pruebas por pesos individuales arbitrarios no pueden excluir una subsucesión infinita. Queda abierta la cuestión de la cobertura entera.

## El problema continuo

Para $0<\delta<1/2$ consideramos el compacto disjunto de configuraciones $(t,x,k)$ con $\delta\le t\le1$, $k$ entero positivo y $0\le x\le 1-(k-1)t$. Una configuración deposita una unidad en cada $x+jt$, $0\le j<k$. Para una medida positiva $\lambda$ en el compacto con marginal $dt$ en $t$, sea $D_\lambda$ la medida obtenida por integración de esos depósitos. Sean
$$
 B_\delta=\max\{B:D_\lambda\ge B\,dx\text{ para alguna }\lambda\},
 \qquad C_\delta=B_\delta-\log(1/\delta).
$$
La medida marginal tiene masa $1-\delta$. Se permite tomar una parte contigua de una progresión porque los puntos adicionales solo ayudan. Para $w$ continua no negativa de integral uno sea
$$
 M_w(t)=\max_{x,k}\sum_{j=0}^{k-1}w(x+jt).
$$
Entonces
$$
 C_\delta=\inf_w\int_\delta^1(M_w(t)-1/t)\,dt.
$$
En efecto, la familia de medidas $D_\lambda$ es convexa y compacta en la topología débil estrella por compacidad del dominio y continuidad de cada suma contra una función continua. El cono de medidas positivas es cerrado. Si la familia no intersecta $B\,dx$ más el cono, la separación estricta de un compacto convexo y un cerrado convexo en un espacio localmente convexo da un funcional continuo con supremo sobre la familia menor que su ínfimo sobre el trasladado. El funcional es una función continua necesariamente no negativa y se normaliza. Para esa función el supremo vale $\int_\delta^1 M_w(t)dt$, pues basta maximizar separadamente en cada $t$. Para justificar esto último tómense opciones numerables con $x$ una fracción racional del extremo superior permitido para cada $k$ y elíjase la primera a distancia menor que $\varepsilon$ del máximo, de forma medible.

La media de la suma sobre fases uniformes en $[0,t)$ es $1/t$. Luego $C_\delta$ crece al bajar $\delta$ y está entre cero y $\gamma$, tomando $w=1$ y usando
$\int_{1/N}^1(\lceil1/t\rceil-1/t)dt=\sum_{j=1}^N1/j-\log N-1/N$
(los valores en recíprocos de enteros son irrelevantes). Definimos $C=\lim_{\delta\downarrow0} C_\delta$.

### Intercambio del límite e ínfimo

También vale
$$ C=\inf_{w\ \text{lineal por tramos}}\int_0^1(M_w(t)-1/t)\,dt, $$
con las mismas condiciones de continuidad, masa y signo. La dirección $\le$ es inmediata. Para la otra tomemos $w$ casi minimizante para $C_\delta$, con coste truncado menor que uno. Como $M_w\ge\|w\|_\infty$, integrar en $[1/2,1]$ da $\|w\|_\infty\le4$. Extendemos por cero y fijamos $h=\sqrt\delta$, $a=1-h$. La función
$$ W(x)=\frac1h\int_0^h a^{-1}w((x-y)/a)\,dy $$
tiene integral uno, soporte en $[0,1]$, variación $\le 2/h$ por convolución con un intervalo normalizado y constante de Lipschitz $\le8/(ah)$. Para $t\le a$, $M_W(t)\le a^{-1}M_w(t/a)$, pues para cada traslación solo se retienen términos consecutivos. Para $t>a$ se tiene $M_W\le4/a$ por el mismo argumento. En $(0,a\delta)$ la diferencia con $1/t$ es a lo sumo la variación, comparando en cada intervalo de longitud $t$ el valor de un extremo con la media y sumando en la recta. Por tanto el coste total de $W$ excede el coste truncado de $w$ en a lo sumo $2\delta/h+4h/a$. La interpolación lineal de $W$ en mallas cada vez más finas y posterior normalización preserva una cota uniforme de variación y converge uniformemente. Se aplica convergencia dominada a los costes. Esto prueba la fórmula.

Es además una caracterización efectiva. En la malla de paso $1/N$ la interpolación sin normalizar dista a lo sumo $\eta=8/(ahN)$ de $W$. Si $\eta<1/2$ al normalizar dista a lo sumo $2\eta(1+4/a)$. Para costes truncados el error se multiplica a lo sumo por $1+\log(1/\delta)$. Así el mínimo truncado para perfiles de esa malla es $\ge C_\delta$ y $\le C_\delta+2\delta/h+4h/a+2\eta(1+4/a)(1+\log(1/\delta))$, tomando el límite sobre los casi minimizantes. Ese mínimo aproxima $C$ con el mismo error. Para calcularlo se usa $\delta$ racional y se divide el eje $t$ en los recíprocos de enteros y los valores en que dos términos de una configuración coinciden con nudos de la malla, incluidos los extremos del soporte. Entre cortes el máximo se alcanza con algún término en un nudo por linealidad en $x$. El conjunto de tales opciones factibles es fijo y cada suma es afín en $t$ con pendiente absoluta $\le 2N^2(1+1/\delta)^2$ porque los valores nodales no exceden $2N$. Subdividiendo en trozos de anchura $\Delta$ y tomando puntos medios se obtiene un programa lineal racional en los valores nodales y los máximos muestrales, con error integral a lo sumo esa cota de pendiente por $\Delta$. El único logaritmo se encierra por serie racional. Esto determina $C$ con cualquier precisión prescrita.

## Regreso a los primos

Usamos solamente el teorema clásico de los números primos con resto $\pi(x)=\mathrm{Li}(x)+O(x/\log^3 x)$, consecuencia por ejemplo del resto clásico de Vallée Poussin. Sumando por partes desde $n^{c_n}$ se obtiene
$$
 \sum_{p\in P_n}\frac1p=\log(1/c_n)+O(L^{-2})=1-e\xi_n/L+O(L^{-2}).
$$
También $(L/n)\sum_{\delta n\le p\le n}\delta_{p/n}$ converge débilmente a $dt$ en $[\delta,1]$ por el TNP en intervalos de extremos fijos.

### Cota superior y número de huecos

Para un perfil lineal por tramos de integral uno la suma de $w(m/n)$ es $n+O_w(1)$, y en una clase de paso $p$ es a lo sumo $M_w(p/n)$. La función $M_w-1/t$ es acotada por la variación de la extensión por cero y continua salvo a lo sumo en recíprocos de enteros. El TNP da
$$
 \sum_{p\in P_n}M_w(p/n)
 = n+\frac{n}L\left(\int_0^1(M_w-1/t)dt-e\xi_n+o_w(1)\right).
$$
En efecto, para $t<\delta$ el error al omitir el término acotado cuesta $O_w(\pi(\delta n))$ y luego se hace $\delta\downarrow0$. Esto da la cota superior para $F_n$ tomando el ínfimo tras el límite superior. Para cualquier selección de clases enteras, con $G$ sus puntos sin cubrir, también resulta
$$
 \sum_{m\in G} w(m/n)\ge\frac nL\left(e\xi_n-\int_0^1(M_w-1/t)dt+o_w(1)\right).
$$
Se puede dividir por $\max w$ para acotar $|G|$. Esta desigualdad ponderada conserva información sobre las coordenadas. Por ejemplo, con el perfil certificado abajo y $\xi_n=0$, toda cobertura entera tiene
$$
 \sum_{0,38n\le m\le0,62n}(d(m)-1)\le (0,10461+o(1))n/L,
$$
donde $d(m)$ cuenta todas las clases elegidas que aciertan en $m$. En efecto fuera de esta zona $w(m/n)(d(m)-1)$ es no negativo y dentro el peso es constante $1432/A$, con $A=50047/50$. Así resulta la cota al multiplicar $0,149654$ por $A/1432$.

### Cota inferior incluso para los pesos discretos

Fijemos $\delta$ y una medida óptima $\lambda$ del programa continuo. Para $p<\delta n$ usamos clases uniformes. Su contribución en cada punto es
$1-(e\xi_n+\log(1/\delta)+o(1))/L$.
A los primos $p\ge\delta n$ asignaremos distribuciones que aporten conjuntamente al menos $(B_\delta-o(1))/L$ en cada punto, en el sentido de límite inferior.

Primero acoplamos la marginal normalizada $dt/(1-\delta)$ a la distribución uniforme sobre esos primos ordenados, dividiendo el intervalo en tantas partes iguales como primos. En todo el subintervalo asociado a $p$ tenemos $|t-p/n|=o(1)$ uniformemente, por convergencia de las funciones de distribución hacia una función continua estrictamente creciente. Usamos para cada primo la distribución de configuraciones de $\lambda$ restringida a dicha parte y normalizada. Para la configuración $(t,x,k)$ escogemos como puntos iniciales enteros
$z_j=\lfloor nx\rfloor+jp$ para $0\le j<k$, incluso si quedan fuera de $[1,n]$. La medida
$$ \nu_n=\frac Ln\sum_{p\ge\delta n,\ p\le n}\mathbb E\sum_{j<k}\delta_{z_j/n} $$
donde se suma solo sobre primos converge débilmente a $D_\lambda$ sobre la recta, pues $k$ está acotado y todos los desplazamientos normalizados tienden uniformemente a cero.

Sea $0<h<\delta/4$ fijo y $H=\lfloor hn\rfloor$. Trasladamos juntos los $z_j$ por un entero uniforme en $[-H,H]$ y tomamos su clase módulo $p$. Como $2H<p$, para cada $m$ los sucesos de llegada desde distintos $z_j$ del mismo primo son incompatibles. En $H<m\le n-H$ la contribución sumada sobre primos, multiplicada por $L$, es por lo menos
$$
 \frac{n}{2H+1}\nu_n([(m-H)/n,(m+H)/n])\ge B_\delta-o(1).
$$
La última desigualdad es uniforme. En efecto, por subsucesiones se puede suponer $m/n\to z\in[h,1-h]$, usar convergencia débil en cualquier abierto $(z-h+\varepsilon,z+h-\varepsilon)$ contenido finalmente en el intervalo y hacer $\varepsilon\downarrow0$, pues $D_\lambda\ge B_\delta dx$.

Para los $2H$ puntos de los extremos reservamos una fracción $\rho=2h B_\delta/(1-\delta)<1$ de la distribución de cada primo grande, tomando $h$ suficientemente pequeño. Esa fracción elige un punto uniforme de los extremos y usa su clase. Aporta allí, tras multiplicar por $L$, al menos $B_\delta-o(1)$ por el TNP. El interior conserva al menos $(1-\rho)B_\delta-o(1)$. Haciendo primero $n\to\infty$, luego $h\downarrow0$ y al final $\delta\downarrow0$ se obtiene la otra mitad de la fórmula de $F_n$. Este último reparto es importante si los pesos discretos concentran toda su masa en los extremos. Para cualquier peso $w_m\ge0$ de suma uno, sea $s$ su masa en los $2H$ puntos de borde. Su valor dual para los primos grandes, multiplicado por $L$, supera la media frente a la estrategia propuesta, que vale al menos
$$ sB_\delta+(1-s)(1-\rho)B_\delta-o(1). $$
El error es uniforme para $0\le s\le1$, incluso con átomos en $1$ o $n$. El pequeño coste de reservar los bordes se paga en la distribución de cada primo y no depende del peso dual. La separación continua solo se aplicó para calcular el coste del modelo continuo. Nunca se supuso que un minimizador dual discreto convergiera a una densidad continua.

No se ha aplicado el TNP en intervalos de longitud sublineal ni se han redondeado las distribuciones a una elección simultánea entera.

## Certificados racionales

Ejecutar `python3 verificar_perfil.py` en este directorio sin opciones de optimización. Solo requiere la biblioteca estándar y el certificado primal `cap240_12.json`. Las búsquedas numéricas auxiliares no intervienen en la verificación.

**Primal.** Tomamos $N=240$, $L_0=12$, $\delta=L_0/N$. Cada fila $(k,d,a,b,m,w)$ asigna densidad $w/10^{10}$ respecto de $dt$ a $t=(k+ds)/N$, $0\le s\le1$, y configuración de longitud $m+1$ con posiciones
$$ (a+jk+(b+jd)s)/N,\qquad 0\le j\le m. $$
La mitad se refleja respecto de $1/2$ invirtiendo el orden de los términos. El verificador comprueba ambos extremos, que no haya pendientes nulas y que en cada celda de $t$ de anchura $1/N$ la masa usada por unidad de longitud sea a lo sumo uno. El resto se puede asignar a cualquier configuración. Cada término inicial aporta densidad $wd/(2\cdot10^{10}|b+jd|)$ en cada celda de su recorrido y otro tanto en las celdas reflejadas. Se toma el mínimo de la suma de densidades y se resta una cota superior para $\log(N/L_0)$. Esto certifica $C>0,14303$.

**Dual.** El perfil $f$ dado por la tabla `profile` tiene abscisas en centésimas y se refleja en $1/2$. Es no negativo y cóncavo, de integral $A$. Usamos $w=f/A$. Para cada longitud $m$ admisible el máximo se alcanza en la progresión centrada por concavidad y simetría en la traslación. En $1/m<t<1/(m-1)$ basta comparar las longitudes $m,m-1$, ya que cualquier longitud menor centrada se amplía de dos en dos. Para calcular la suma centrada de longitud $k$ se escribe
$$ f((1-z)/2)=f(1/2)-\sum_i c_i(z-z_i)_+,\quad 0\le z\le1, $$
con $z_i=1-2x_i$ en los nudos interiores de la mitad izquierda y $2c_i$ la caída de pendiente. Los valores positivos de $z$ son $dt$ con $d=k-1,k-3,\ldots>0$, cada uno dos veces. El número de ellos por lado por encima de $z_i$ es $h_i=\max(0,\lfloor(k-\lfloor z_i/t\rfloor)/2\rfloor)$ y sus índices $d$ suman $h_i(k-h_i)$. Así se obtiene `centered`. Los únicos cortes posibles dentro del intervalo de $t$ son $z_i/d$ para $(m-1)z_i<d<mz_i$, a lo sumo uno por nudo. En cada intervalo restante se integra el máximo de dos afines por trapecio, restando la corrección triangular exacta si se cruzan. En los extremos se usan los límites de las mismas afines. Se redondea hacia arriba cada integral normalizada a paso $10^{-14}$.

Para $t<1/N'$ con $N'=1000$ la constante $f(0)$ aporta exceso a lo sumo $f(0)$. El resto $f-f(0)$ se extiende por cero de forma continua. En una malla de paso $t$ sobre la recta el error absoluto de la regla de trapecios para esa función es a lo sumo $t^2/8$ por la variación total de su pendiente. En efecto una rampa $(x-r)_+$ solo contribuye al error en la celda de su nudo, con error $s(t-s)/2$ si el nudo dista $s$ del extremo izquierdo. La variación de pendiente es $4f'(0+)$ por concavidad, simetría y las dos uniones con cero. Dividiendo por $t$ y luego integrando, el exceso normalizado de la cola es a lo sumo
$$ \frac1A\left(\frac{f(0)}{N'}+\frac{f'(0+)}{4N'^2}\right). $$
Los logaritmos se encierran por reducción a $1\le x\le2$ y la serie de $2\operatorname{arctanh}((x-1)/(x+1))$ hasta grado 63 con resto mayorado geométricamente. El resultado es $C<0,149654$. De ahí $0,05261<C/e<0,05506$.

## Test entero para tamaños concretos

Para $n\ge2$ usamos el peso $w_m=f((m-1)/(n-1))$ de extremos simétricos. El programa `capacidad_finita.py` multiplica estos valores por $(n-1)$ y por el mínimo común múltiplo de los anchos enteros de los tramos del perfil. Como $f$ es cóncava, se evalúa mediante el mínimo de las prolongaciones afines de sus tramos. Todo el cálculo usa enteros.

En una progresión de $k$ términos de paso $p$, la suma es cóncava y simétrica en la posición inicial, por lo que su máximo entero lo da la posición centrada redondeada hacia abajo. Para $k$ y $k+2$ admisibles esas posiciones iniciales difieren exactamente en $p$. La no negatividad reduce así la maximización a $k=\lceil n/p\rceil$ y $k-1$. Aunque una progresión de esa longitud pudiera extenderse, el máximo sobre todas las progresiones coincide con el de clases completas porque cada progresión se incluye en una clase y toda clase no vacía es una de las progresiones consideradas.

La orden `python3 capacidad_finita.py 100 1000 10000 100000 1000000` da los cortes enteros máximos $y$ no excluidos por cada test al usar $y<p\le n$.

| $n$ | Techos | Perfil |
|---:|---:|---:|
|100|4|2|
|1000|12|10|
|10000|30|28|
|100000|78|66|
|1000000|190|156|

Para combinar con cotas de redundancia, si $D$ es una cota inferior de $\sum_m(d(m)-1)_+$, entonces en caso de cobertura la suma de las capacidades por perfil sin escalar debe superar o igualar $\sum_m w_m+120D$, porque $f\ge120$. Esto vale también si se obtiene $D$ restringiendo las clases a una subfamilia. La cota de [determinante local](determinantelocal.md) produce $D\gg_\varepsilon n^{(3-3/e)/2-\varepsilon}$ en una franja fija inmediatamente por encima de $1/e$. Este ahorro es de orden menor que $n/\log n$, así que interesa conservar las capacidades discretas exactas para incorporarlo.
