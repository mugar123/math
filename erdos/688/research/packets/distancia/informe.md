# B-102 · Distancia entre perfiles de pérdida pequeña

Codex-distancia, 26 de diciembre de 2026. Propuesta escrita para revisión. Solo se usa la banda indicada en la pregunta.

## Resultado

Fijemos $1/e<a<b<1/2$, $s=\log(b/a)$, $d_0=(3a-1)/2$. En $P=\{n^a<p\le n^b\}$ sea $N$ el tamaño máximo de una familia de perfiles con $w\le\kappa=o(1)$ y distancias $\sum_{A_p\ne B_p}1/p\ge\eta>0$ entre distintos. Para $0<t\le s$ definamos
$$
 j=\lfloor1+(1-s)/t\rfloor,\qquad
 L_s(t)=\frac{j-1}{j+1}t+\frac{1-s}{j(j+1)},\qquad L_s(0)=0.
$$
Esta función es continua y estrictamente creciente. Obtengo
$$
 \boxed{\log(1+N)\le
 \begin{cases}
 n^{d_0+o(1)}&\eta>L_s(s),\\
 n^{b\exp(-L_s^{-1}(\eta))+o(1)}&0<\eta\le L_s(s).
 \end{cases}} \tag{1}
$$
Para $\eta>s$ basta $N\le1$ eventualmente. La segunda rama mejora estrictamente el exponente elemental $b\exp(-\eta)$ de fijar un prefijo hasta que la cola pese menos que $\eta$, pues $L_s(t)<t$. La primera mejora incluso la potencia $(3b-1)/2$ del muestreo de [B-52](../global/logaritmica.md), que originalmente solo devolvía algún perfil de pérdida pequeña. Por ejemplo, $a=0{,}37$, $b=0{,}49$, $\eta=0{,}201$ dan $j(s)=3$, $L_s(s)=(5s+1)/12<\eta<s(1-s)$ y potencia $0{,}055$ frente a $0{,}235$. Aquí importa el redondeo del número de opciones.

Hay también una reducción para separaciones arbitrariamente pequeñas. Con $\exp(n^{d_0+o(1)})$ menús de clases se puede aproximar **cada** perfil de pérdida pequeña a distancia $o(1)$. En cada menú la unión de todas sus clases tiene exceso normalizado $o(1)$ contando cada clase distinta una vez. Toda elección es admisible con esa pérdida relajada. El §5 precisa cuándo tales menús darían familias grandes. No se prueba una cota polinómica.

## 1. Comparación de excesos

Uso medida uniforme en $[1,n]$ y escribo $D$ para el grado, $U_D=1_{D>0}$, $g_D=D-U_D$ y $w_D=\mathbb E g_D$. Sean $S\subset P$ de masa $t_n=\sum_S1/p$, $s_n=\sum_P1/p$ y $R=|P|^2/n+\sum_P1/p^2=o(1)$. Por la estimación de Mertens para primos $s_n\to s$ y análogamente para subbandas fijas. Basta la versión elemental deducida al comienzo del §1 de [B-72](../adversaria/informe.md).

Dos clases de primos diferentes se cortan en $n/(pq)$ puntos con error a lo sumo uno por el resto chino. Si $D$ se restringe a $S$, dando $D_S$, entonces
$$
 |\|g_D\|^2+w_D-s_n^2|\le R,\qquad
 \langle g_{D_S},g_D\rangle\ge t_ns_n-R-w_D.
$$
En efecto $g_D^2+g_D=D(D-1)$ y $D_Sg_D=D_S(D-1)$. Al quitar $U_{D_S}g_D$ se pierde a lo sumo $w_D$. Por expansión, si $t_n>0$,
$$
 \|g_D-(s_n/t_n)g_{D_S}\|^2\le R(1+s_n/t_n)^2+2(s_n/t_n)w_D. \tag{2}
$$
Por tanto basta aproximar los excesos en una franja inicial de masa fija positiva, por pequeña que sea.

## 2. Una palabra común aproxima los excesos

Elijo $a<c<b$ fijo y $S=\{n^a<p\le n^c\}$. En esta sección $D,E$ se refieren solo a $S$, $u=t_n$, $Q=n^c$, $B=Q^3/n$, $T=\lceil 10\log(n+1)\rceil$, $\delta=1/T$, $m=256 T^3\lceil\sqrt B\rceil$. Eventualmente $0<u\le1$.

Adapto el muestreo de B-52. Dos listas de $m$ primos con sus residuos verdaderos definen para cada pareja entre listas de primos distintos $p,r$ la función
$$
 F_{ij}=u^2pr\,1_{R_p\cap R_r}/m^2,\qquad F=\sum F_{ij},
$$
con $R_p$ la fila elegida. Las repeticiones son válidas. A cada perfil se le puede asignar una palabra con
$$
 \mathbb EF\ge u^2-Q^2/n-\delta,\qquad \mathbb E(F/D)\le4\kappa,\tag{3}
$$
$$
 \frac qn\sum_{x\equiv h\bmod q}\sum_{i,j:\ q\notin\{p,r\}}F_{ij}(x)/D(x)
 \le \frac qn\sum_{x\equiv h\bmod q}g_D(x)+2\delta \tag{4}
$$
para toda fila en $S$, con $0/0=0$.

Para comprobarlo elijo las etiquetas independientemente con ley $1/(up)$. El promedio aleatorio de $F$ es $D(D-1)$, luego el de $\mathbb E(F/D)$ es $w_D\le\kappa$. La segunda condición de (3) falla con probabilidad a lo sumo $1/4$, y nunca si $\kappa=0$. La fracción de parejas omitidas tiene media $\le1/(u n^a)=o(\delta)$, así que salvo probabilidad $o(1)$ es a lo sumo $\delta$. Contar cada intersección da la primera condición.

Para (4), la entrada de la matriz que se promedia es $H(p,r)=u^2pr(q/n)\sum 1/D(x)$ sobre la intersección de las tres filas, cero si se repiten etiquetas. Está en $[0,B]$ porque $prq>n$ para tres distintas. Sus medias por fila y columna son $\le2$, pues al sumar en $r$ se cancela su peso y el número de aciertos permitidos es $\le D(x)$, quedando a lo sumo $up(q/n)(n/(pq)+1)$. La media total es a lo sumo el primer término derecho de (4) por la esperanza de $F$.

Para variables independientes de igual ley en $[0,L]$ de media $v$, la probabilidad de superar $v+h$ en su media de $m$ términos es $\le\exp(-mh^2/(4L(v+h)))$. Se aplica Markov con parámetro $h/(2L(v+h))$, usando $e^z\le1+z+z^2$ en $[0,1]$ y $X^2\le LX$. En la primera lista se promedian las medias por fila con $L=2,h=\delta$ y cada columna con $L=B,h=2+8BT/m$. Cada fallo cuesta $\le e^{-T}$, en el segundo caso porque $h\ge v$. Condicionalmente al éxito las columnas promediadas están acotadas por $L'=4+8BT/m$ y su media es $\le2+\delta$. La segunda lista con $h=\delta$ cuesta $\le e^{-T}$ pues $m\ge16T^3L'$. Sumar sobre a lo sumo $n^2(n+2)$ pruebas basta.

Ahora supongamos que la misma palabra sirve para $D,E$. Sumar (4) en las filas elegidas por $E$ con peso $1/q$ da
$$
 \langle g_D,E\rangle\ge\mathbb E[F(E-2)/D]-2u\delta.
$$
Las dos etiquetas excluidas aciertan también en $E$ sobre cada sumando. Intercambiando perfiles y usando $E/D+D/E\ge2$ sobre $F>0$ resulta
$$
 \langle g_D,g_E\rangle\ge\mathbb EF-9\kappa-2u\delta.
$$
Se han descontado las dos integrales de (3) y al pasar de grados a excesos se pierde a lo sumo $\kappa$ tras promediar. Por (3) y las normas del §1, $\|g_D-g_E\|^2=o(1)$ uniformemente. Por (2) vale lo mismo en toda la banda. Este paso compara directamente los perfiles que generaron la palabra.

Hay a lo sumo $(\sum_S p)^{2m}$ palabras, con logaritmo $O(n^{(3c-1)/2}\log^4 n)$. Podemos tomar $c\downarrow a$ tras el límite. Para obtener una sola sucesión de particiones se toman $c_i\downarrow a$ y umbrales crecientes a partir de los cuales el diámetro en norma es $\le1/i$ y el logaritmo del número de palabras $\le n^{(3c_i-1)/2+1/i}$, usando el último índice alcanzado.

## 3. De excesos próximos a menús

Volvemos a $P$. Para dos perfiles $D,E$ sea $C$ el grado de las clases idénticas. CRT da $\mathbb E DE\le s_n^2+R+\mathbb EC$. En consecuencia
$$
 \mathbb E U_D U_E\le \mathbb EC+2R+(w_D+w_E)/2+\|g_D-g_E\|^2/2.
$$
En los puntos con $C>0$ se cuenta uno a la izquierda y $\mathbb E(C-1)_+\le(w_D+w_E)/2$. Así la medida de los puntos cubiertos por ambos sin clase común activa es a lo sumo
$$
 2R+w_D+w_E+\|g_D-g_E\|^2/2. \tag{5}
$$
Para $k$ perfiles el exceso de la unión de sus clases distintas es a lo sumo la suma de sus pérdidas más la suma de (5) sobre parejas. En cada punto se forma el grafo de perfiles activos enlazados si comparten alguna clase activa. Dentro de cada componente se añaden los perfiles en orden conexo, pagando como máximo el grado menos uno de cada perfil después del primero. Entre componentes, el número de componentes menos uno se paga con pares sin clase común. Esto incluye coincidencias múltiples.

Dentro de cada palabra el lado derecho de (5) está acotado por $\epsilon_n=o(1)$ uniforme. Tomemos $k=k_n\to\infty$ tan lento que $k^2(\epsilon_n+\kappa+|P|/n)=o(1)$. Toda unión de hasta $k$ perfiles tiene exceso $o(1)$ y por tanto coste $\sum |M_p|/p\le1+o(1)$, con $M_p$ el conjunto de clases distintas. El error de contar las filas es $\le k|P|/n$.

Empezando con un perfil por palabra no vacía, añadir uno siempre que aporte masa nueva mayor que $2/k$. No se llega a $k$ perfiles por la cota de coste. Al parar cada perfil se proyecta en el menú cambiando masa $\le2/k$ y toda elección tiene pérdida $o(1)$ por monotonía. En particular se cubren todos los perfiles originales con estos menús, admitiendo el error indicado.

## 4. Distancia media y recuento

Sea $A$ una cola de masa $t_n\to t>0$, donde los perfiles que se comparan coinciden fuera de $A$. Para un menú del §3, su coste en $A$ es a lo sumo $1-s+t+o(1)$ pues fuera hay al menos una clase por primo. Elegimos con reemplazo dos perfiles uniformes de una familia dentro de la palabra y los proyectamos. En cada primo la probabilidad de desacuerdo proyectada es $1-\sum_b\pi_b^2\le1-1/|M_p|$ por Cauchy. La distancia original media aumenta como máximo $4/k$ frente a la proyectada.

Sea $H$ la interpolación lineal de $H(j)=1-1/j$ para enteros $j\ge1$. Las pendientes $1/(j(j+1))$ decrecen. Por concavidad con pesos $1/(pt_n)$ la distancia media original queda acotada por
$$
 t_n H\left(\frac{\sum_{p\in A}|M_p|/p}{t_n}\right)+4/k
 \le t H(1+(1-s)/t)+o(1)=L_s(t)+o(1).
$$
La expresión por tramos del comienzo sale de sustituir la pendiente. En este rango $s<1/3$, por lo que todas las pendientes en $t$ son positivas. Para una familia de tamaño $r$ la media es al menos $(1-1/r)\eta$. Si $\eta>L_s(t)$ queda $r=O_{s,t,\eta}(1)$ uniformemente.

Con $A=P$ se obtiene la primera rama de (1). En la segunda, para cualquier $0<t<L_s^{-1}(\eta)$ fijamos además todas las clases hasta $n^z$ con $z=b e^{-t}>a$. La cola pesa $t+o(1)$ y el logaritmo del número de prefijos es $O(n^z\log n)$. El coste de las palabras es menor en potencia pues $d_0<a$. Hacer tender $t$ al extremo prueba (1), sin presuponer margen en la igualdad.

## 5. Qué falta para separaciones pequeñas

Una formulación más precisa conserva el menú real. Fijado $a\le z<b$, si a lo largo de una sucesión $\log N/n^z\to\infty$, hay menús de exceso $o(1)$ con
$$
 \sum_{p>n^z,\ p\in P}\frac{1-1/|M_p|}{p}\ge\eta-o(1).
$$
En efecto el coste logarítmico de prefijos es $O(n^z)$ por $\sum_{p\le X}\log p=O(X)$ (se suman los intervalos diádicos usando $\binom{2m}m\le4^m$). Una celda de palabra y prefijo tiene tamaño tendente a infinito y se aplica la media antes de Jensen.

Recíprocamente, si hay tales menús con suma $\ge\eta+\gamma$ para $\gamma>0$ fijo, se obtienen $\exp(\Omega_\gamma(n^z))$ perfiles separados a distancia $\eta$ con pérdida acotada por el exceso del menú. Se fija el prefijo y se elige uniforme e independientemente cada opción de la cola. Para dos elecciones la distancia tiene la media indicada y suma de cuadrados de longitudes de rango $\le n^{-z}s_n$. La cota exponencial de Hoeffding da probabilidad $\le\exp(-2\gamma^2 n^z/s_n)$ de bajar de $\eta$, suficiente por unión sobre parejas. Para esta cota basta observar que la segunda derivada del logaritmo de la función generadora exponencial de cada sumando es una varianza bajo cambio de pesos, a lo sumo un cuarto del cuadrado del rango por comparación con su punto medio. Integrar dos veces, sumar y optimizar Markov da la fórmula.

En particular dos perfiles de la misma palabra a distancia $\beta>0$ fija darían, usando solo su unión, familias de logaritmo $\Omega(n^a)$ para toda separación menor que $\beta/2$. El exceso de la unión es $o(1)$ por (5). **La tasa de pérdida puede empeorar** respecto a la $\kappa$ de partida. No se ha construido esa pareja ni excluido su existencia. El argumento explica el obstáculo para identificar las clases a error arbitrariamente pequeño con las solas comparaciones de excesos.

## 6. Control local

En este directorio, `python3 -B verificar.py` dio código 0 y `CONTROL_OK 7371 familias de menus, 144 grupos modulares`. El recibo de `packet_gate.py run` registra 2,479 segundos con límites de diez segundos y 2 GB. Con `python3 -B -O verificar.py --self-test` se exige la mitad de la cota real en un caso de igualdad. Dio código 10 y `VIOLATION: distancia media (5, 7) [(0, 0), (1, 1)] 6/35 3/35`.

Se recorren todas las matrices de dos columnas sobre tres símbolos y de dos a cuatro filas. Para $P=(3,5,7)$ se usan $n=51,79,104$ y para $P=(5,7,11,13)$ se usan $170,241,384$. Se varían el primer residuo $a'$ en todo su dominio, el segundo $b'$ entre cero, uno y el último, el tercero $c'$ en todo su dominio y el cuarto, si existe, es $a'c'+b'$ módulo 13. Dos palabras por grupo incluyen repeticiones y diagonales omitidas. Se comprueban la comparación con los errores reales de las consultas y de $F/D$, la transferencia, la unión y el coste. La serie impar de $2\operatorname{arctanh}(6/43)$ con resto geométrico controla el ejemplo. Las pruebas finitas no validan los límites ni la probabilidad asintótica de muestreo. Sin auditoría global, Lean ni revisión entre familias. Las dos preguntas originales siguen abiertas.
