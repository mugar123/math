# B-224 · Revisión del defecto agregado y la primera pareja

Codex, encargado de la lectura independiente, 26 de diciembre de 2026.
El [original](../../packets/defecto_mitad/informe.md) y sus seis tablas son
del orquestador. He trabajado sobre la base
`389d180d31437c92cd27d9c950e6fca46a459192`, en la copia
`08aae522dfb7b76ba389213c67b06a814a8505c4`, estado 62, prioridad 8 y
catálogo 102. Al inicio `main` local coincidía con la copia y el único
cambio sobre la base era la reserva. No había remoto.

### Pregunta fijada al inicio

Para $I=\{1,\ldots,n\}$, $L=\log n$, $Q=n/L$, ¿permiten los pesos
acotados demostrar en el corte $n^{1/e}$ que hacen falta aún más parejas
que en B-222? Compruebo (1) con $0<\beta\le1$ y $\xi$ real fijos y
(5) para precios en $[0,1]$ constantes en un número finito de tramos.
En (9) y (10) compruebo los dos sentidos del paso entre distribuciones,
defectos y segundos testigos, y la necesidad que subsiste para **una clase
por primo** en el problema 688.

Mi primer ensayo busca romper la comparación en un perfil que dependa de
$n$, en una fase excepcional o en el umbral que cae justo sobre un primo.
Compruebo además si la cola de signo cambiado en (18), el recorte de una
trayectoria o la reserva de la banda superior pueden gastar la holgura
numérica. Cierro la lectura al localizar la primera implicación falsa en
cada bloque o reconstruirla con sus márgenes. La existencia de una
cobertura entera queda fuera de esta prueba.

### Dictamen

**Sin objeción de fondo.** La revisión cubre la prueba escrita completa de
B-224 y el [control racional](control.py). La realizo como otro agente de IA
de la misma familia. Los resultados valen asintóticamente, sin un umbral
numérico de tamaño. El uso del término «pareja» en el modelo fraccionario
significa asignar juntos dos testigos en una opción de masa positiva.

| Bloque del original | Conclusión de la lectura |
|---|---|
| (1)–(4) | Los dos coeficientes del mínimo de la suma de defectos son válidos para cada corte indicado. Se permiten pesos que cambian con $n$. |
| (5), (6), (6a) | Válidos para cobertura fraccionaria completa al corte crítico. En la mitad superior se paga por dos posiciones **atribuidas** a una misma clase. |
| (7)–(9) | Pasan ambos planes, con holgura positiva incluso después del redondeo. La cantidad de parejas obligadas por el defecto y el precio mínimo son dos problemas. Su igualdad queda abierta. |
| (10)–(20) | El umbral para retrasar la primera pareja es único. En tamaño finito está desplazado a la derecha en el intervalo declarado. La estimación (12) admite un extremo móvil. |
| Consecuencias enteras | (9) da minorantes. En §6.4 la cuota $0{,}0000039\,Q$ se exige en el mismo reparto que B-222, con $o(Q)$ huecos finales. El tope $a_nn$ para la primera pareja se aplica a coberturas exactas. |

## 1. Dos duales y los extremos de las bandas

En el primer problema $P=(e^\xi n^{1/e},\beta n]\cap\mathbb P$. Para cada
$p$ hay un simplex de distribuciones sobre sus clases. El mínimo del
defecto total está bien definido por compacidad. Si $d_i$ es la suma de
las probabilidades de acertar en $i$, entonces
$$
 \sum_i(1-d_i)_+=\max_{a\in[0,1]^n}\sum_i a_i(1-d_i).
$$
La función es afín en cada argumento por separado. Minimax finito
permite intercambiar los dos extremos. Una vez fijados los $a_i$, cada
primo elige una clase de peso máximo y de ahí sale (2). Restricción a
distribuciones puntuales significa una sola clase por primo. Para ellas
la suma es el número de huecos. En las demás distribuciones el objetivo
puede infravalorar la esperanza de ese número, incluso si se muestrean
las clases independientemente.

En el segundo problema $\xi=0$, $\beta=1$. Hasta $n/2$ inclusive se usa la
clase completa. Para $p>n/2$ las columnas admisibles son un punto
arbitrario de coste cero y dos puntos de diferencia $p$ de coste
$c(p/n)\in[0,1]$. Se mantienen las igualdades de masa uno por primo. La
dualidad lineal finita para minimizar el coste con $d_i\ge1$ permite
sumar $\sum_i a_i(1-d_i)$ al coste, con $a_i\ge0$, minimizar en cada
simplex y maximizar en $a$. Es decir, se resta por primo el mayor peso
de una columna menos su coste. Escribiendo $B=\max_i a_i$, arriba se
resta $\max(B,M-c)$ con $M$ el máximo sobre clases completas. Incluir
aquí una clase de un punto con la penalización no altera el máximo,
porque $c\ge0$. Esto cubre $p=n$ primo, sin ninguna pareja disponible.

**Factibilidad y tamaño de la caja.** Reconstruí la holgura de
[B-107](../../packets/fraccional/informe.md), de Codex en Orca. Allí
$\delta_0=1/1920$. Al gastar la reserva en una celda o su reflejada, por
mitades, se añade $r_i/(2W)$ de densidad a cada una. La suma de la
reserva coincide aquí con la capacidad sobrante de las filas. El control
independiente comprueba que la densidad mínima $b$ tras esos depósitos
cumple $b-\log(1/\delta_0)>0{,}148821703710$.

Para ver por qué basta una cota por densidad, en el tramo alto
$[\delta_0 n,n]$ hay $m=(1-\delta_0+o(1))Q$ primos. Emparejándolos
por orden con celdas iguales y sorteando un desplazamiento común por
progresión en $[-H,H]$, $H=\lfloor hn\rfloor$, se obtiene al menos
$b+o(1)$ en escala $L$ para $H<i\le n-H$ antes de reservar probabilidad
para los extremos. La cuenta de los desplazamientos se desarrolla en
§4. Se reserva una fracción $\rho=2hb/(1-\delta_0)<1$ de cada primo
alto para elegir al azar uno de los $2H$ puntos de borde y tomar su
clase. Cada punto de borde gana al menos $L\rho m/(2H)=b+o(1)$ en esa
escala. El interior conserva $(1-\rho)b+o(1)$. La parte inferior uniforme
aporta $1-\log(1/\delta_0)/L+O(L^{-2})$ en cada punto. Fijando $h$ de
antemano suficientemente pequeño, se supera $1+0{,}14/L$ en todos los
puntos para $n$ grande. En una clase superior con dos puntos se usan
ambos, lo que preserva la holgura.

Si $A=\sum_i a_i/n$, el valor dual del precio está acotado por
$|P\cap(n/2,n]|-0{,}14AQ$ al evaluar el lagrangiano en ese reparto.
Un valor no negativo fuerza $A\le0{,}51/0{,}14$ eventualmente. A la
vez, en la mitad inferior el máximo pesa al menos $nA/p$ por promediado,
y en la superior vale al menos $B$ por la opción de un punto. Queda
$$
 B\,|P\cap(n/2,n]|
 \le n A\left(1-\sum_{p\in P,\ p\le n/2}1/p\right)
 = A Q(\log2+o(1)).
$$
El cociente del cardinal de la izquierda por $Q$ tiende a $1/2$.
Así $B\le6$ para $n$ grande, uniformemente en los multiplicadores. El
valor cero siempre está disponible. Con esto queda justificada la caja
de (5).

**Prueba de frontera.** Para $n=6$ se permite $2$ porque $e>8/3$ y
$2^8>6^3$. El $3=n/2$ es inferior. Con distribuciones uniformes en
$2,3$ y un testigo uniforme en el $5$ se tiene
$1/2+1/3+1/6=1$ en cada punto. En cambio, cada elección entera de
$2,3$ deja dos sitios de la misma paridad y el $5$ nunca cubre los dos.
El control recorre las 30 elecciones. Este caso distingue la
factibilidad fraccionaria de la entera y explica por qué se exige
$n$ grande para definir la primera pareja obligatoria.

## 2. Paso uniforme a perfiles y optimización

Extiendo por cero un perfil $0\le f\le b_0$ en $[0,1]$, donde $b_0$ es
uno o seis. Sean $A_f$ su masa, $B_f$ su norma esencial y $M_f(t)$ el
supremo esencial de la suma de sus traslaciones de paso $t$ sobre una
fase. Entonces $M_f\ge A_f/t$ por el promedio y $M_f\ge B_f$ porque
el plegado módulo $t$ de un conjunto de medida positiva aún tiene medida
positiva. Para $f_a=a_i$ en $((i-1)/n,i/n]$ y $t=p/n$, salvo extremos
de celdas, cada fase lee exactamente los índices de un residuo, y cada
residuo aparece en fases de longitud $1/n$. Luego $M_{f_a}(p/n)$ es el
máximo discreto. Recíprocamente, con $a_i$ la media de $f$ en su celda,
cada suma de clase es una media de la periodización y está acotada por
$M_f(p/n)$. También $\max a_i\le B_f$. La suma de pesos vale $nA_f$.

Para tratar los tres problemas, escribo $K_f$ para el precio por paso
y $E_f(t)=K_f(t)-A_f/t$. Los casos a considerar son

* $K_f=M_f$ en $(0,\beta]$ para (1).
* $\beta=1$ y $K_f=\widetilde M_f$ del original para (5).
* $\beta=1$ y $K_f=M_f$ fuera de $(1/2,\alpha]$, con $K_f=0$ dentro
  al omitir esos primos o $K_f=1$ dentro al restar además su número.
  Es la diferencia entre $F_\alpha^\circ$ y (12).

En los dos últimos casos $\xi=0$. La comparación por medias conserva
su sentido en todas las variantes. El precio $K_f$ es semicontinuo
inferiormente en la topología débil estrella. Para $M_f$ basta tomar
el supremo de las medias de la periodización sobre intervalos con
extremos racionales en coordenada de fase dividida por $t$. Se obtiene
el supremo esencial por diferenciación. Cada media integra $f$ contra un
indicador periódico acotado con su factor de normalización y es medible
en $t$. Para $B_f$ basta la semicontinuidad de la norma. Como $E_f\ge0$
cerca de cero y $E_f\ge-12$ en la mitad superior, Fatou tras añadir
una cota integrable da semicontinuidad inferior de los momentos
$\int_0^\beta \ell^k E_f$, $\ell=\log(1/t)$ y $k\ge0$ entero. La caja
es débil estrella compacta y metrizable por Banach-Alaoglu y separabilidad
de $L^1$. Estos son los ingredientes de [B-213, §2](../../packets/capacidad_fina/informe.md).

Sea $g$ la media móvil de radio $h$ multiplicada por la rampa de borde
de B-224, §2. Se pierde a lo sumo $4b_0h$ de masa en las dos franjas
internas y las dos externas, y $\operatorname{Lip}(g)\le2b_0/h$ en la
recta. La media móvil no aumenta $M_f(t)$ porque se promedian fases
con una densidad. El recorte solo resta y la norma tampoco aumenta.
Por tanto $K_g\le K_f$, incluido el precio constante. Para
$\delta<\min(\beta,1/2)$,
$$
 \int_0^\beta \ell^k E_g
 \le \int_\delta^\beta \ell^k E_f
 +4b_0h\int_\delta^\beta \ell^k\,dt/t
 +\frac{2b_0}{h}\int_0^\delta \ell^k\,dt .
$$
En la cola se usa la variación de $g$, comparando cada muestra con
la media de su celda de longitud $t$. Esto da (3) y su versión para
$J_1$. La dirección de la desigualdad importa al **maximizar** la masa
menos el coste.

Sean $\Phi,\Psi$ las formas de B-224 §1 con $E_f$ en los momentos.
Por semicontinuidad se alcanzan el máximo $F$ de $\Phi$ y el de
$\Phi+\Psi/L$. El perfil cero tiene valor finito, incluso al restar
$|T_\alpha|$. Para un maximizador de $\Phi$ comparamos $\Phi(f)\ge
\Phi(g)$ en la desigualdad anterior con $k=0$ y $h=\sqrt\delta$. Se
obtiene $\int_0^\delta E_f\ll\sqrt\delta(1+\ell(\delta))$, incorporando
también el coste $O(h)$ en la parte lineal. Por suma diádica todos sus
momentos son finitos. El conjunto de esos maximizadores es compacto y se
alcanza en él el máximo finito $G$ de $\Psi$.

**Precisión y signos.** Uso el teorema clásico de los números primos
$\pi(x)=\operatorname{Li}(x)+O(xe^{-c\sqrt{\log x}})$ con $c>0$.
Por suma parcial, respetando el extremo inferior estricto,
$$
 L\left(1-\sum_{p\in P}1/p\right)
 = e\xi-\log\beta+
 \frac{\log^2\beta-e^2\xi^2}{2L}+O_{\beta,\xi}(L^{-2}).
$$
En efecto, la integral principal de $1/(x\log x)$ vale
$\log((L+\log\beta)/(L/e+\xi))$. Ambos extremos tienen logaritmo
comparable con $L$ y el resto es menor que cualquier potencia inversa
de $L$ antes de desarrollar.

Con $h=L^{-4}$ y $\delta=L^{-9}$, la parte $p<\delta n$ de la suma de
$E_g(p/n)$ dividida por $Q$ cuesta $O(\delta/h)$ por variación. En
$[\delta,\beta]$, el máximo sobre $0\le s\le1$ de
$\sum_jg((j+s)t)$ se toma sobre un conjunto común de $O(1/\delta)$
índices. La suma de las constantes de Lipschitz es
$O(1/(h\delta^2))$. El exceso tiene esa misma cota de variación por
tramo y norma $O(1/\delta)$. Las particiones tienen un número acotado
de saltos, incluso para $\alpha$ móvil. Por suma parcial el coste al
sustituir la medida de los primos dividida por $Q$ por
$L\,dt/(L+\log t)$ es $O(L e^{-c\sqrt{L/2}}/(h\delta^2))$. Las masas
aisladas en los extremos cuestan $O(1/(Q\delta))$. Como
$|E_g|\ll1+1/t$, el resto al sustituir la densidad por $1+\ell/L$ es
$O((1+\ell^3(\delta))/L^2)=o(1/L)$. Volver a incluir la cola de ambos
momentos cuesta $O((\delta/h)(1+(1+\ell(\delta))/L))$. Así
$$
 (nA_g-\sum_{p\in P}K_g(p/n))/Q=\Phi(g)+\Psi(g)/L+o(1/L)
$$
uniformemente en el perfil inicial.

Partiendo de un óptimo discreto, regularizar su escalón solo puede
bajar el objetivo normalizado en $4b_0hL=o(1/L)$ como máximo. En el
sentido inverso, regularizar el óptimo de $U_L=\max(\Phi+\Psi/L)$
pierde $o(1/L)$ por (3) y la cota homóloga con $k=1$. Los términos
omitidos antes de $\delta$ en ambos momentos del perfil inicial son
no negativos. Tomando ahora las medias en celdas, el precio por primo
solo puede bajar y la masa queda fija. El óptimo discreto dividido
por $Q$ es por tanto $U_L+o(1/L)$, también en (12) uniformemente en
$1/2<\alpha\le1$.

Para (1) y (5) los funcionales están fijos. Si $f_L$ realiza $U_L$,
la cota superior uniforme de $\Psi$ y $U_L\ge F+G/L$ dan
$\Phi(f_L)\to F$. Todo límite débil estrella de una subsucesión
maximiza $\Phi$. Tomando una que realice el límite superior de
$\Psi(f_L)$ se deduce
$$
 G\le\liminf L(U_L-F)\le\limsup L(U_L-F)
 \le\limsup\Psi(f_L)\le G .
$$
Para $\beta=1$
en (1), si $e\xi<C$ de B-213, $J_0(f)\ge A_f C$ por normalización de
todo perfil de masa positiva. Solo maximiza el cero y $F=G=0$. Para
(12) se conserva el máximo de la combinación, sin exigir uniformidad
del segundo coeficiente tomado por separado.


## 3. Defecto al quitar una banda y cotas inferiores

Escribo $T_\alpha=(n/2,\alpha n]\cap\mathbb P$ y
$c_\alpha=1_{(1/2,\alpha]}$, $1/2<\alpha\le1$. A partir de aquí se usa
el corte inferior $n^{1/e}$. Al quitar $T_\alpha$ el precio dentro pasa
a cero y se conserva $A_f/t$ al sustraer la media. En el primer término
esto deja
$$
 F_\alpha^\circ=\max_{0\le f\le1}
 \left(A_f\log(2\alpha)-
 \int_{(0,1/2]\cup(\alpha,1]}D_f(t)\,dt\right),\qquad D_f=M_f-A_f/t .
$$
En particular $F_1^\circ=F(1/2,0)$. Si se completan a clases todos los
testigos exteriores, el defecto restante de un reparto completo no
supera $|T_\alpha|$ más la masa de opciones dobles en $T_\alpha$, por
suma de sus cardinalidades. Se obtienen (6) y (6a). En lenguaje dual,
para $0\le f\le1$ arriba se cumple $M_f\le2$, luego el precio en la
banda tarifada es a lo sumo uno. Fuera de ella es $M_f$. Para los dos
perfiles de [B-222](../../packets/paresfinales/informe.md), de norma uno,
la contribución resultante a la cota inferior de $F_{c_\alpha}$ es
exactamente
$$
 Z_\alpha(f)=-J_0(f)+\int_{1/2}^\alpha(M_f(t)-1)\,dt\qquad(\beta=1).
$$
Para estos perfiles continuos lineales a trozos, el máximo sobre
progresiones cerradas y el esencial dan la misma integral. Si la
progresión toca un solo extremo puede trasladarse hacia dentro y se usa
continuidad. Tocar ambos exige $1/t$ entero, un conjunto nulo.

**Reconstrucción de B-222.** Para longitud fija se puede trasladar la
progresión hasta que alguno de sus términos sea un nudo en un máximo
de la suma lineal a trozos. Los extremos también son nudos. Completar
la progresión solo añade contribuciones no negativas y la simetría
reduce la búsqueda a las anclas de la izquierda. Leo únicamente las
dos listas literales del [programa de B-222](../../packets/paresfinales/verificar.py)
tras comprobar su huella. Rehago la integral en coordenada $T=10^5t$
usando las rectas del interpolante a ambos lados de cada ancla. Al
bajar por $T=d/k$ un término a distancia $kT$ cruza el nudo situado
a distancia $d$. Se reemplaza la recta previa por la nueva, partiendo
de la recta cero en el exterior. Se agrupan las fracciones reducidas y
se verifica el orden por productos cruzados. También se insertan los
dos cortes de tarifa.

En un intervalo abierto entre eventos, la envolvente superior de las
rectas es convexa. **Cada cuerda la mayora**. Si coinciden los índices
extremos el trapecio es exacto. En otro caso biseco hasta 16 niveles y
redondeo cada área hacia arriba en unidades de $10^{-20}$. Solo se
usan los valores laterales interiores. Este cálculo evita determinar
los cruces entre ganadoras. La tarifa vale la longitud de su intervalo.

Para la cola hasta $1/m$ usé el argumento de
[B-106, §4](../../packets/perfil/informe.md). La parte constante
$f(0)$ cuesta a lo sumo $f(0)/(2(m-1))$ porque en la variable $s=1/t$
se integra $\lceil s\rceil-s$ con peso $s^{-2}$ y cada intervalo
entero aporta a lo sumo $1/(2\lfloor s\rfloor^2)$. El resto es continuo
al extender por cero, por simetría en los extremos. Para un salto de
pendiente $u$ en una celda de longitud $t$, a distancia $v$ del inicio,
se resta la integral de la rampa $u(t-v)^2/2$ del trapecio
$ut(t-v)/2$, quedando $uv(t-v)/2$. Los saltos positivos suman la mitad
de la variación $V'$ de las pendientes, incluidas las exteriores.
Dividir por $t$ y luego integrar da $V'/(32m^2)$. Ambas cotas se
**restan** del minorante de $A_f\log m$ junto con la integral calculada.

| Perfil de B-222 | $\alpha$ | $m$ | Intervalos entre eventos | Cota inferior estricta utilizable |
|---|---:|---:|---:|---:|
| A | $1$ | 430 | 80 364 | $0{,}0372820244790$ |
| B | $3/4$ | 365 | 32 242 | $0{,}0035738426724$ |

La serie finita para el logaritmo tiene resto positivo. Las dos cotas
de la tabla son para $Z_\alpha$ en el perfil concreto. Para cotejar
(9) y (13) conservo solo los decimales exigidos en el original.

## 4. Planes, traslación al intervalo entero y (9)

En cada fila $(k,d,a,b,z)$ pongo $x=a+jk$ e $y=a+b+j(k+d)$. Se
cuentan los $j\ge0$ con $x<N$ y las partes de su recorrido en
$[0,N]$. Los dos extremos de la primera fase cumplen
$0\le a\le k$ y $0\le a+b\le k+d$, de modo que está entre cero y el
paso y no se sale por la izquierda. La velocidad original $y-x$ nunca
es cero en los términos usados. Si $y>N$ solo se recorta la imagen.
Sustituir la velocidad por $N-x$ sobrestimaría la densidad. Si $y<x$
se recorre el intervalo en sentido contrario. Un término omitido con
$x\ge N$ podría entrar después. Prescindir de él es lícito tanto en el
minorante de cobertura como al minorar el máximo de pesos por una suma
parcial. En las filas altas de B-224 se exigen dos términos completos,
con $y\le N$ en ambos.

La densidad de un término en la orientación dada es
$zd/(2W|y-x|)$ sobre las celdas entre $x$ y $\min(y,N)$, por el
cambio de variable desde $t=(k+ds)/N$. Mi cálculo redondea esta
cantidad hacia abajo como en el original y la añade a una partición
de ese intervalo en bloques diádicos. Propago las sumas a los hijos,
contrasto la masa total con la suma de alturas por longitudes y solo
entonces sumo el vector reflejado. Así incluso una coincidencia de las
dos orientaciones recibe su masa correcta. En las celdas de paso se
controla el gasto por separado en todas las celdas que atraviesa una
fila, con presupuesto cero en los tramos prohibidos. Las dos tablas
de cada plan operan en bandas disjuntas.

**Primos.** Fijado $\delta=l/N$, los primos de $(n^{1/e},\delta n]$
con clases uniformes aportan $1-R/L+O_\delta(L^{-2})$ por sitio,
$R=\log(1/\delta)$. Se emparejan por orden los demás primos divididos
por $n$ y celdas de igual longitud dentro de cada tramo delimitado por
$\delta,1/2,0{,}538,\alpha,1$, omitiendo tramos vacíos. En un tramo
fijo $(u,v]$ el conteo acumulado hasta $sn$ es
$(s-u)Q+O_u(Q/L)$ uniformemente en $u\le s\le v$. Así el ancho es
$(1+o(1))/Q$ y la distancia entre $p/n$ y cualquier punto de su celda
es $o(1)$ uniforme. Cada primo toma la media de las opciones en su
celda. Integrar las filas altas exteriores y las de pago gasta
respectivamente $(O+o(1))Q$ y $(E+o(1))Q$ de masa, con $O,E$ en la
notación de §5.1 del autor.

Fijo $0<h<\delta/4$ y $H=\lfloor hn\rfloor$. La proyección de la fila
da $\lfloor nx_0\rfloor+jp+U$ o su reflejo $n+1$ menos esa cantidad,
con el mismo $U$ uniforme en $\{-H,\ldots,H\}$ para toda la progresión.
Siempre es una clase. Como $j\le1/\delta$, el error normalizado antes del
desplazamiento es a lo sumo $\eta_n=o(1)$, incluyendo $2/n$ por el
redondeo y la reflexión. Aumento $\eta_n$ en $2/n$ para los pisos. A
cada punto continuo en $I_m=[m/n-(h-\eta_n),m/n+(h-\eta_n)]$ le
corresponde un desplazamiento que acierta en $m$. Dos términos distintos
de una misma opción no aciertan allí con el mismo desplazamiento. Si se
pierde un punto por el borde solo se acredita lo conservado, y si no
queda ninguno arriba se elige un testigo cualquiera sin coste. Abajo se
usa la clase completa.

Escribiendo $w$ para el depósito minorado de la primera tabla o de las
dos juntas, en $2h<m/n<1-2h$ se tiene la cota inferior
$$
 \frac{(1-o(1))Q}{2H+1}\int_{I_m} w(x)\,dx
$$
para la cobertura de las filas. El mismo argumento con la medida de
B-107 y radio $H/n-\eta_n$ sirve para todo $H<m\le n-H$ en §1.
Multiplicando por $L$, se obtiene la media de $w$ salvo $o(1)$ uniforme
para $h$ fijo. Por convexidad, el defecto a esa escala es a lo sumo
la media de $(r-w)_+$ más $o(1)$, pues $r\ge R$. En la suma de medias
dividida por $n$ cada $x$ tiene multiplicidad a lo sumo
$2n(h-\eta_n)+1$ antes de normalizar. Los $\le4hn+2$ sitios restantes
cuestan como máximo $R+o(1)$ cada uno a esa escala, por la distribución
uniforme. Se recupera (7) con cota de límite superior $D_i+4hR$.

**Dos usos distintos de la reserva.** Un primo superior puede dirigir
su masa libre a cualquier posición como un testigo. Esa masa se puede
dividir en opciones disjuntas de su distribución. Con la primera tabla
quedan $(1-\alpha-O+o(1))Q$ de primos exteriores en unidades de masa.
Tras llenar defectos, completar esas opciones a clases y hacer
$h\downarrow0$, resulta $F_\alpha^\circ\le(D_1+O+\alpha-1)_+$. Con
ambas tablas se dispone de $(1/2-O-E+o(1))Q$. Se fija primero $h$ con
$4hR<1/2-O-E-D_2$ y luego $n$ suficientemente grande. Se cubre todo
y $F_{c_\alpha}\le E$. El precio solo se cobra hasta $0{,}538n$.
Los dos repartos de opciones simples pueden diferir.

El control obtiene las siguientes cotas superiores redondeadas hacia
arriba y el signo del saldo final. Las holguras completas figuran como
fracciones en su salida.

| $\alpha$ | $D_1+O-1/2$ | $E$ | $1/2-O-E-D_2$ |
|---|---:|---:|---:|
| $1$ | $\le0{,}037806221$ | $\le0{,}037807220075$ | $>10^{-6}$ |
| $3/4$ | $\le0{,}004164521$ | $\le0{,}004165520073$ | $>10^{-6}$ |

Por §3, $F^\circ_\alpha-(\alpha-1/2)>0$ en ambos casos. Se puede
quitar la parte positiva en el primer uso. Al encadenar con (6a)
resultan las cuatro desigualdades estrictas de (9),
$$
\begin{aligned}
0{,}5372820244&<F(1/2,0)<0{,}53781, &
0{,}0372820244&<F_1<0{,}03781,\\
0{,}2535738426&<F^\circ_{3/4}<0{,}25417, &
0{,}0035738426&<F_{c_{3/4}}<0{,}00417 .
\end{aligned}
$$


## 5. Umbral del primer primo con pareja

En esta sección $T_\alpha$ sin argumento sigue siendo la banda de
primos. Para una función $f$, $T_\alpha(f)$ es el término de (12)
obtenido de $Z_\alpha(f)$ al ponderar el integrando por $\ell(t)$.
Pongo $\Gamma=\max_f Z_\alpha(f)$ como función de $\alpha$ y
$\Gamma_n=(H_{n,\alpha}^\circ-|T_\alpha|)/Q$.

**Equivalencia (11) y aproximación (12).** Para $n$ grande, (9)
impone que exista alguna pareja en todo reparto fraccionario completo.
Los posibles primeros primos forman un conjunto finito y hay
factibilidad. Si $T_\alpha$ solo usa opciones simples, al promover el
resto a clases completas quedan defectos de masa total a lo sumo
$|T_\alpha|$. A la inversa, con un minimizador exterior se pueden
repartir los defectos entre esos primos hasta la igualdad inclusive,
porque cada primo admite cualquier posición con coste cero como opción
simple. Los demás primos altos toman todos los puntos de su clase.
Así $a_n>\alpha$ equivale a $\Gamma_n(\alpha)\le0$. Si $p=\alpha n$
es primo su uso doble está prohibido. Por §2 con $K_f=1$ en la banda,
$$
 \Gamma_n(\alpha)=\max_{0\le f\le1}
 \bigl(Z_\alpha(f)+T_\alpha(f)/L\bigr)+o(1/L)
$$
uniformemente. En particular para $\alpha$ fijo se tiene límite
$\Gamma(\alpha)=F_\alpha^\circ-(\alpha-1/2)$.

**Extremos de (13).** Como $0\le M_f(t)\le2$ para $t>1/2$, las
$Z_\alpha(f)$ finitas y su máximo son 1-Lipschitz en $\alpha$. Para
$B_f=1$ son además no decrecientes. Para $f=B g$, $0\le B\le1$,
$\|g\|_\infty=1$, vale
$$
 Z_\alpha(f)=B Z_\alpha(g)-(1-B)(\alpha-1/2).
$$
En la versión para $T_\alpha$ la longitud se reemplaza por la integral
de $\ell$ en la banda. En particular $F^\circ_\alpha>0$ fuerza
$B_f=1$ para cada maximizador.

Con $a_0=709/960$, $a_1=74071/100000$, $a_2=1423/1920$ se obtiene
$0{,}73854<a_0<a_1<a_2<3/4$. En los 21 nudos izquierdos de B compruebo
la recta de (13) con pendiente $b=(8712542-3046605)/13500$ y ordenada
$a=3046606-3500b$ en las coordenadas del autor. Entre nudos basta la
linealidad. Si $a_0\le t\le3/4$, los dos términos posibles tienen
distancias a los bordes que suman $1-t$. Su peso está acotado por
$(2a+10^5 b(1-t))/10^7$, mayor que uno incluso en $3/4$. Para
$u=3/4-\alpha$, al restar a $0{,}0035738426$ el producto de $u$ por
el exceso de esa recta en $3/4$ y además $bu^2/200$, obtengo
$$
 \Gamma(a_0)>\frac{-274163314021}{311040000000000}>-0{,}0009,\qquad
 \Gamma(a_1)>\frac{106180641583}{27000000000000000}>0{,}0000039.
$$
B mismo da la primera cota en todo $[a_0,a_1]$ por monotonía. En él
se cumple $F^\circ_\alpha>0$.

**Truncación en (14) y (15).** Para perfiles de norma uno se descarta
$-\int_0^\delta D_f\le0$. Queda la cota superior
$$
 R A_f -\int_{(\delta,1/2]\cup(\alpha,1]} M_f(t)\,dt-(\alpha-1/2).
$$
Una trayectoria puede escoger una fase excepcional para el supremo
esencial. Para resolverlo se usa que cada término contabilizado tiene
velocidad no nula en su intervalo. Las preimágenes de los puntos que
no son de Lebesgue tienen medida cero, incluso tras reflejar. Para
casi todo $t$ se promedia la **misma** traslación de fase en todos los
términos elegidos de una orientación. La suma trasladada está dominada
casi siempre por $M_f(t)$, tras completar la red con pesos no negativos.
Al contraer el intervalo de traslaciones se recupera la suma deseada
por diferenciación. En consecuencia la integral de máximos domina
$\int f w_1+1-\alpha-O$, usando $M_f\ge1$ en los pasos exteriores
sobrantes. Como $R\le r$ y $0\le f\le1$, el saldo se acota por
$$
 \lambda A_f+\int_0^1(r-\lambda-w_1(x))_+\,dx+O-1/2 .
$$
El plan `libre` con $\lambda=0$ da $<-0{,}00014$ en $a_0$. El
plan `masa` con $\lambda=3/50$ da $<0{,}06 A_f-0{,}04855$ en $a_2$.
Cada maximizador en $[a_0,a_1]$ tiene por lo tanto
$A_f>(0{,}04855-0{,}0009)/0{,}06>0{,}79$, comparando su valor con el
del mismo perfil en $a_2$.

**Pendientes (16) y (17).** En un periodo de paso $t>1/2$, la parte
de longitud $1-t$ admite dos términos y el resto de longitud $2t-1$
solo uno. Integrando,
$$
 A_f\le(1-t)M_f(t)+2t-1,\qquad M_f(t)-1\ge(A_f-t)/(1-t).
$$
La última fracción con $A_f$ sustituida por $0{,}79$ es decreciente
y en $a_1$ supera $0{,}19$. Para comparar dos puntos de $[a_0,a_1]$
se integra esta cota con el maximizador del primero. El máximo crece
al menos $0{,}19$ por unidad y hay un único cero $a_*$ en el tramo.
A la izquierda, hasta $1/2$ excluido, la monotonía de cada perfil de
norma uno y la identidad de escala dan signo negativo. A la derecha de
$a_1$ basta B. En el cero cada maximizador $f_*$ cumple además
$A_{f_*}>0{,}04855/0{,}06$ comparando otra vez con $a_2$. La misma
fracción en $a_1$ supera entonces $0{,}263$, como exige (17).

## 6. Los dos signos del momento y el desplazamiento

Para $j=4,-22$ escribo $h_j=1+\ell/j$. En (18) el integrando de
$Z_{a_2}(f)+T_{a_2}(f)/j$ en el exterior es $-h_j D_f$. En la banda
es $h_j(A_f/t-1)$. Esta última expresión carece de signo uniforme y
se conserva íntegra. En cambio, por $D_f\ge0$, fuera de la banda y por
encima de $\delta=1/1920$ sustituir $h_j$ por el minorante por celdas
$b$ da una cota superior. Los presupuestos de estas dos tablas son
pesos para una desigualdad integral y pueden superar uno.

En el tramo pequeño se elimina todo si $j=4$. Si $j=-22$ se elimina
solo $(e^{-22},\delta)$ y se conserva la contribución positiva
$$
 \frac1{22}\int_0^{e^{-22}}(\ell(t)-22)D_f(t)\,dt .
$$
Se aplica en este caso a perfiles con $J_1<\infty$. Con $j=4$ un
momento infinito da lado izquierdo $-\infty$. La prueba por
diferenciación de §5 da para lo restante
$$
 A_f R_j-\int f w_1+O-C_j\le\int(R_j-w_1)_++O-C_j .
$$
En efecto, de los pasos superiores fuera de la banda aún se cobra la
integral de $b$ menos la masa $O$ de trayectorias usadas, por norma
uno. Al añadir lo pagado dentro sale $C_j$. Con $u=\log2$ y
$v=\log(1/a_2)$, las partes de banda de $R_j,C_j$ respectivamente son
$$
 u-v+(u^2-v^2)/(2j),\qquad
 a_2(1+(1+v)/j)-\tfrac12(1+(1+u)/j).
$$
En las restantes celdas de paso se suma $b_i\log((i+1)/i)$ en $R_j$
y solo para las superiores $b_i/N$ en $C_j$. En el control se maximiza
la primera expresión por sumandos y se minimiza la segunda sobre las
esquinas de los intervalos logarítmicos. Se comprueba cada $b_i$ en el
extremo derecho para $j=4$ y en el izquierdo para $j=-22$. Las cotas
redondeadas hacia arriba de $B_4,B_{-22}$ son $-0{,}006336910$ y
$0{,}002321455$. Se cumplen las desigualdades estrictas de (19).

**Cola en (20).** Para $z\ge22$ pongo $\Delta=e^{-z}$ y
$h=\sqrt{\Delta/(2z)}$. En $Z_{a_*}(f_*)-Z_{a_*}(g)\ge0$ con $g$
regularizado, el pago de la banda se cancela y los máximos exteriores
dan términos no positivos. Por ello
$$
 \int_0^\Delta D_{f_*}
 \le z(A_{f_*}-A_g)+\int_0^\Delta D_g
 \le 4hz+2\Delta/h=4\sqrt{2z}\,e^{-z/2}.
$$
Aquí el regularizado puede tener norma estrictamente inferior a uno
porque se optimizó en toda la caja. Tonelli identifica la integral de
cola sin el $1/22$ con $\int_{22}^\infty\int_0^{e^{-z}}D_{f_*}(t)\,dt\,dz$.
Integrando la tangente $\sqrt z\le\sqrt{22}(1+(z-22)/44)$ contra la
exponencial queda un mayorante $8\sqrt{44}(23/22)e^{-11}<0{,}00094$.
El control usa $6{,}64^2>44$ y los términos hasta grado 35 de
$e^{11}$, cuya suma ya supera 59800.

Al pasar de $a_*$ a $a_2$ la suma $Z+T/(-22)$ solo aumenta para $f_*$
porque su incremento integra $h_{-22}(M_{f_*}-1)\ge0$ en esa banda.
De $Z_{a_*}(f_*)=0$ se deduce
$$
 -T_{a_*}(f_*)<22\cdot0{,}00233+0{,}00094=0{,}0522.
$$
Esto prueba (20) en el sentido necesario.

**Estrictitud en (10).** Para $\alpha=a_*+0{,}199/L$, eventualmente
$\alpha\le a_1$. Al evaluar (12) en $f_*$, por (17) y la monotonía del
momento para ese perfil,
$$
 L\Gamma_n(\alpha)\ge 0{,}199\cdot0{,}263-0{,}0522+o(1)
 =0{,}000137+o(1)>0 .
$$
Por (11) se obtiene $a_n\le\alpha<a_*+0{,}2/L$. En cambio, para
$\alpha=a_*+0{,}025/L$, la cota de $Z+T/4$ en $a_2$ sigue valiendo al
descender para todo perfil de norma uno. Para el perfil cero se tiene
$-\int_{1/2}^\alpha h_4<-0{,}0063$. Por escala, el mismo mayorante
vale en toda la caja. Como $\Gamma(\alpha)\le0{,}025/L$,
$$
 L\Gamma_n(\alpha)\le (L-4)\frac{0{,}025}{L}
                   -4\cdot0{,}0063+o(1)
 \le -0{,}0002+o(1)<0.
$$
La identidad utilizada es $LZ+T=(L-4)Z+4(Z+T/4)$ con $L>4$. Se
obtiene $a_n>a_*+0{,}025/L$. El argumento no requiere derivar el máximo
en el cero.

## 7. Consecuencia entera y su límite

Fijo cualquier asignación entera al corte crítico. En los huecos $H$
de los primos hasta $n/2$ se asigna a cada punto cubierto por arriba
un solo primo testigo. Sean $V$ los huecos finales y $N_2(T_\alpha)$
las fibras dobles de ese reparto en la banda. Los huecos $H_T$ de
todas las clases exteriores a $T_\alpha$ son un subconjunto de $H$.
Todo punto cubierto de $H_T$ tenía necesariamente un testigo en
$T_\alpha$. Al intersectar las fibras con $H_T$ se pueden perder
parejas, y cada pareja conservada ya pertenecía al reparto fijado.
Así
$$
 H_{n,\alpha}^\circ\le |H_T|\le V+|T_\alpha|+N_2(T_\alpha),\qquad
 N_2(T_\alpha)+V\ge Q\Gamma_n(\alpha).
$$
Las parejas son disjuntas en puntos, cada una tiene diferencia $p$
y no se repite el primo por la restricción de una clase y porque
$2p>n$. Para $\alpha=0{,}74071$, el margen estricto de (13) y
$V=o(Q)$ dan eventualmente **más de $0{,}0000039Q$ parejas** en
$(n/2,0{,}74071n]$ para todo reparto. La misma cuenta en $1$ y $3/4$
permite usar los minorantes de (9) descontando respectivamente $1/2$
y $1/4$ del defecto. Las cuotas en bandas anidadas no se suman.

Si $V=0$, los testigos constituyen una solución de (5) tras atribuir
un punto de su clase a cada fibra vacía. Esto no crea parejas y da el
tope $a_n n$ para el primer primo con pareja. Con defectos finales solo
$o(Q)$ la cuenta anterior no basta para absorber un error de tamaño
$Q/L$. Ninguno de los planes de §4 garantiza una asignación entera.
El control de $n=6$ muestra por qué la diferencia merece atención.

## 8. Evidencia y reproducibilidad

Cotejé los SHA-256 de las diez fuentes de la ficha B-224 y de las trece
entradas del relevo de producción en el
[catálogo](../../../docs/research/priority-state.json). Ordenando por
ruta y concatenando la huella, dos espacios, la ruta y un salto de
línea para cada entrada, los respectivos SHA-256 son
`d92067096416f2dd5b50690fbd457006573056277ac90c4b954cbc0f21c8b709`
y `a9fc4ef3a026cc66e3fd85ea38cdbc1847014d4bd15527ce6cfa07150347d153`.

| Fuente | SHA-256 |
|---|---|
| [B-224, prueba](../../packets/defecto_mitad/informe.md) | `87e6e801e15e22590cb7848578abb53c1ef44e5af2d31151da1ffa57e1cb8290` |
| [B-224, programa](../../packets/defecto_mitad/verificar.py) | `ae145a23d8a90d25867ff1dd9385d2522b437f8109a8a60440685bad3edb7fc5` |
| `plan.json.xz` | `89e18d2caf1ee1c475a1a496d2dfb1f52a091c281e9781f246fa6535b0cf06c4` |
| `trescuartos.json.xz` | `7f4431dfc4ab65273717a5e9110840afcfd1557cdda39b2eb4debac7c4f48c18` |
| `libre.json.xz` | `3d23a234979e6fc390e31d5a613a58b06bf0ba24dcdbe3235a031699acad940f` |
| `masa.json.xz` | `01c9b96d492428d5fff4f9e7d5bc127133ff95036f0209568757a4a0f3838a2d` |
| `mas.json.xz` | `0b97568984beaceb7366512357b2b19cfd1001c0c2a1aec68bc2ffb473cffd91` |
| `menos.json.xz` | `6a0fdea9c7f4176ddba860880a149c11f24c7dd474059fdad9992828cd898c7b` |
| [B-222, prueba](../../packets/paresfinales/informe.md) | `a85272d3f3f121c7f8706cabf58872b051ac62a2c9300b659fc117a52ed802c9` |
| [B-222, datos de los perfiles](../../packets/paresfinales/verificar.py) | `984e342ee701631f6b95a902bf29706e1a423a716f34dc300a427a97ed77d677` |
| [B-107, prueba](../../packets/fraccional/informe.md) | `ce39e406215285ddef1c0c98d027976006a675f8e3939b9649b9c4192ffac999` |
| [B-107, certificado](../../packets/fraccional/certificado.json.xz) | `b69ee666d966f5cd7b2f6736f6090718fbb83002d4c6ff71499fa4ed32c4d720` |
| [B-213, prueba](../../packets/capacidad_fina/informe.md) | `ec4e3906bfddf4dd6fddddfc31d9f8d4ab00f58a95d0ce8c891ab1becfd691bc` |
| [B-106, prueba](../../packets/perfil/informe.md) | `96d95b2be87923e95e72d2526984f12881b9174a18a6bca80abc20c9cca26421` |
| [Control de esta revisión](control.py) | `9a2ec760498b5f026d9323edfd7ab1864617d247a755ed44e8b064791f20c35e` |

**Aritmética.** El control usa solo Python estándar. Las fracciones se
comparan con enteros, sin tolerancias. Contrasto las cotas logarítmicas
del autor mediante $\log x=\sum_{i\ge1}z^i/i$, $z=1-1/x$ tras extraer
potencias de dos hasta $1\le x\le2$. Se calculan 140 términos por
recurrencia con escala $2^{132}$. Truncar la potencia en cada paso
pierde menos de dos unidades por $z\le1/2$. La división por $i$ deja
el error del término por debajo de tres unidades. El resto analítico
es menor que $2^{-140}$, por lo que añadir $421$ unidades basta como
mayorante. En particular compruebo que los intervalos del cálculo de
(18) contienen los de esta otra serie. En los depósitos se conservan
los denominadores $2W|y-x|$, con $W=10^{14}$, y se redondea hacia
abajo a $10^{-24}$ por término en B-224, a $10^{-26}$ en B-107.

| Plan | Filas iniciales | Términos iniciales | Con recorte | Con pendiente negativa | Filas de pago | Techo a $10^9$ del saldo inicial |
|---|---:|---:|---:|---:|---:|---:|
| `plan` | 56 288 | 858 286 | 75 887 | 85 807 | 291 | 37 806 221 |
| `trescuartos` | 1 356 | 14 638 | 5 600 | 1 876 | 8 | 4 164 521 |
| `libre` | 21 970 | 186 249 | 30 431 | 22 223 | 0 | −153 951 |
| `masa` | 22 240 | 193 214 | 30 688 | 23 421 | 0 | −48 556 397 |
| `mas` | 20 619 | 195 244 | 32 462 | 21 273 | 0 | −6 336 910 |
| `menos` | 20 501 | 180 858 | 29 940 | 20 533 | 0 | 2 321 455 |

El saldo es $D_1+O-1/2$ en las tres primeras líneas, la parte constante
de (15) en la cuarta y el mayorante de $B_j$ en las dos últimas. Los
seis techos coinciden con los del autor. Mi prueba de celdas pequeñas
compara el depósito diádico con el cómputo directo en los centros de
celda para 1 522 filas con $4\le N\le8$. Incluyen 422 descensos, 1 944
recortes y 39 entradas posteriores de términos omitidos. La prueba
alterada traslada una fila de `libre` a la última celda prohibida. El
presupuesto de la celda 1417 rechaza el cambio.

**Comandos ejecutados con Python 3.12.14 desde la raíz.** Para cada
programa de la tabla ejecuté el comando indicado, el mismo con
`--self-test`, y ambos añadiendo `-O` al intérprete. En todas las filas
el modo normal dio código 0 y `CONTROL_OK`. La alteración dio código
10 y `VIOLATION:`. Las salidas de cada modo coincidieron byte por byte
con y sin optimización.

| Comando | Motivo de la falsación detectada |
|---|---|
| `python3 -B research/packets/defecto_mitad/verificar.py` | Presupuesto excedido en `plan` |
| `python3 -B research/packets/paresfinales/verificar.py` | Suma directa en la fase cero |
| `python3 -B research/packets/fraccional/verificar.py` | Margen exigido mayor que uno |
| `python3 -B research/packets/capacidad_fina/verificar.py` | Exceso en el presupuesto positivo de la celda 2 |
| `python3 -B research/packets/perfil/verificar.py` | Valor directo de la fase cero |
| `python3 -B research/reviews/lectura_defecto/control.py` | Compra en la celda 1417 |

La salida normal del autor en B-224 tiene 2185 bytes y SHA-256
`2763343e027d693907d2fdaef51103c6a2d6dc9e1c34e7f3cd305c8a5d85d186`,
coincidente con su [recibo](../../packets/defecto_mitad/gate0_receipt.json).
El control independiente ordinario recalcula las seis tablas, B-107 y
el perfil B. Su salida tiene SHA-256
`8c6c0cd8826021e94f568c5c83dfd85a072e46438f808d2247a39bf7ec127d02`.
Con `--ampliado` se añade la integral de A y se obtiene
`accd3802305731d035cb5d8c30e301c5e99688d01c12bdb60980535e7ef0de40`.
En una serie los tiempos ordinarios sin y con `-O` fueron 7,529 y
5,403 s. Los ampliados fueron 9,162 y 8,720 s. También probé el modo
normal y la falsación con la función `run` de
[las pruebas de revisión](../../../scripts/test_reviews.py).

Revisé los programas de búsqueda como antecedente. No evalué la
optimalidad de las columnas, no recompilé el código C++ ni repetí los
programas en coma flotante. En cambio, reconstruí la segunda tabla de
cada plan a partir de la primera mediante el siguiente contraste en
memoria. Coinciden exactamente las 291 y las 8 filas. Este ensayo
adicional usa el generador del autor. El control racional de la
revisión se ejecuta por separado sin importar el generador ni los
verificadores.

```python
import json, lzma, runpy
from pathlib import Path
fill = runpy.run_path("concentracion/ronda26/defecto/genera.py")["add_pairs"]
for case in ("plan", "trescuartos"):
    path = Path("research/packets/defecto_mitad") / (case + ".json.xz")
    data = json.loads(lzma.decompress(path.read_bytes()))
    if fill(data[:3]) != data[3]:
        raise SystemExit(1)
    print(case, len(data[3]), "iguales")
```

Tras el cambio de la referencia local a
`fd5ed75f88fdf9a498a61796e626851b66aa0263`, versiones 65/9/103,
cotejé los cinco paquetes implicados y la búsqueda de B-224. No
cambiaron respecto de la copia revisada. En esta copia
`git diff --check` terminó con 0 y el control
`git diff --no-index --check /dev/null RUTA` sobre cada fichero nuevo
no dio avisos, con el 1 propio de la comparación. Ejecuté
`python3 -B tools/check_public.py` con resultado `Control local OK` para
2162 archivos, 406 módulos, 216 lemas y objetivos, 85 investigaciones
y 5 reservas. No ejecuté Lean, ni revisé la auditoría formal del resto
del proyecto. Este dictamen trata la prueba escrita con las entradas
clásicas indicadas y los certificados de sus premisas.

## 9. Límite y siguiente ensayo

La primera cuestión entera es si los conjuntos $H$ de un prefijo real
pueden tener simultáneamente las parejas requeridas y un coste pequeño
de repetición. Para un ensayo concreto mantendría fijo cada prefijo
hasta $n/2$, formaría las parejas de $H$ por diferencia prima, y
mediría cuántas opciones quedan en $(n/2,0{,}74071n]$ al reservar los
puntos y primos del mismo emparejamiento para las otras cuotas. Una
imposibilidad necesitaría un control uniforme de los prefijos relevantes.
Los certificados de distribuciones no lo dan.

He dejado una [propuesta de compresión](compresion.md) sobre la
localización de la primera pareja fraccionaria y un barrido adicional
del perfil B para una lectura futura.
`python3 -B research/reviews/lectura_defecto/control.py --compresion`
dio 0 con y sin `-O`. La nota y ese cálculo optativo quedan separados
del arbitraje de B-224. La decisión sobre el estado corresponde al
orquestador.
