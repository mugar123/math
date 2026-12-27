# B-294 · Alternativas simultáneas con un solo paso primo

Codex, producción `paso_primo`, lote 165, 27 de diciembre de 2026 UTC. Base de reserva `222ce469de6bc1cd2ec0af33f7c96ecd336bea17`, copia `17b00d3f10d71eb85ff5887d013e864d4598a11a`, rama `r20/paso_primo`, versiones 106/13/213. Prueba escrita de autor.

**Resultado.** En la cuenta (22) de [B-292](../entropia_p/informe.md) demuestro $J_L\gg w$ para **cada** $L\ge5$ fijo, sin restar una constante. Incluso fijando la fila, casi todo primo de consulta recupera la proporción de sitios múltiples de esa fila. El recuento con pesos en ambos extremos es de orden uno para esos mismos primos. La concentración que queda por excluir ocurre dentro de la consulta.

He obtenido una minoración por **constante positiva** con un cambio en el orden de elección. Se sortea el sitio de cruce $x$ y un solo primo $r$, común a todas las filas. Entonces, con probabilidad separada de cero, hay un primo $p$ que acierta en $x$ y otro sitio múltiple $x\pm pr$ de grado a lo sumo el de $x$. Si $w\to0$, se puede exigir grado creciente en los dos extremos. Admitiendo $0<|k|\le B$ y el destino $x+kpr$, con $B$ suficientemente grande pero fijo se pueden exigir **tantos primos $p$ distintos como se quiera**, en el mismo sitio con el mismo $r$. Pueden proceder de cualquier subfamilia de masa fija, elegida incluso después de ver $r$ y antes de sortear $x$.

No he transferido esta constante a (22), donde la fila se fija antes de conocer $r$. El §6 separa ambos órdenes incluso en un modelo con una misma lista de primos de consulta, pasos aditivos por fila, las dos cotas cuadráticas del ensayo y la unicidad de las ternas. **No se mejora aquí $1/e$.**

**Pregunta, ensayo y parada.** El encargo pide una pérdida uniforme en una franja fija por encima de $1/e$. Partí de la sugerencia del orquestador de conservar el mismo $r$ en varias filas y de distinguir la existencia de una alternativa del peso de sus etiquetas. La posible falsación era que las sumas queden sobre muy pocos $r$, o, aun sin eso, que haya muy pocos $p$ que sirvan antes de ver la consulta. Busqué primero la constante y, en su defecto, aislar el primer fallo con una construcción que discrimine entre las dos pruebas. B-292 es un manuscrito de autor pendiente de revisión en la copia. Rehago los pasos necesarios.

## 1. Sorteos y enunciados

Fijo $1/e<u<v<3/8$, $\mathcal P=(n^u,n^v]\cap\mathbb P$, $I=[1,n]\cap\mathbb Z$ y una clase $a_p\bmod p$ por primo de $\mathcal P$. Uso
$$
 S_x=\{p\in\mathcal P:x\equiv a_p\pmod p\},\quad D(x)=|S_x|,\quad
 d(x)=(D(x)-1)_+,\quad H=\{D\ge2\},\quad w=n^{-1}\sum_I d .
$$
Se prolongan por cero los grados y los indicadores de sitios fuera de $I$. Para $p\in\mathcal P$ sean $I_p=\{x\in I:p\in S_x\}$, $M_p=n/p$, $m_p=|I_p|=M_p+O(1)$,
$$
 s=\sum_{p\in\mathcal P}1/p,\qquad s_p=s-1/p,\qquad
 \alpha_p=|H\cap I_p|/M_p,\qquad K_p=\sum_{x\in I_p}d(x).
$$
Por Mertens, $s\to s_0=\log(v/u)>0$. Por el resto chino, cada pareja distinta da $n/(pq)+O(1)$ sitios. Por tanto
$$
 \begin{aligned}
 K_p/M_p&=s_p+O(n^v/M_p),\\
 Z=n^{-1}\sum_I Dd&=s^2+O(n^{-u}+n^{2v-1}),\\
 w\le\sum_p\alpha_p/p&=n^{-1}\sum_H D\le2w .
 \end{aligned}                                                          \tag{1}
$$
La terna ordenada $(p,q,x)$ uniforme entre los cruces $p\ne q$ da las leyes
$$
 \mu(x)=\frac{D(x)d(x)}{nZ},\qquad
 \pi_p=\frac{K_p}{nZ},\qquad
 \Pr(x\mid p)=1_{I_p}(x)d(x)/K_p,\qquad
 \Pr(p\mid x)=1_{S_x}(p)/D(x)                                         \tag{2}
$$
en sus soportes. En particular $E_\mu(1/D)=w/Z$.

### 1.1. Fila fijada, intervalo original de primos

Dado $p$, elijo $r$ uniforme entre los primos de $(M_p/L,2M_p/L]$ independientemente del sitio, donde $L\ge5$ es fijo. Sea $J_{p,r}$ la probabilidad condicional, con la ley de $x\mid p$ en (2), de que $x+kpr\in H$ para algún entero no nulo $k$. Sea $J_L=\sum_p\pi_p E_{r\mid p} J_{p,r}$. Entonces
$$
 \begin{aligned}
 (1/2-o(1))\alpha_p\le J_{p,r}&\le(2L+o(1))\alpha_p
   &&\text{salvo una fracción }o(1)\text{ de los }r\text{ en cada fila},\\
 J_L&\asymp_L w,\\
 \frac1{K_p}\sum_{x\in I_p}d(x)d(x+pr)
   &=s_p(1-r/M_p)+o(1)
   &&\text{en los mismos }r.
 \end{aligned}                                                          \tag{3}
$$
En la comparación global las constantes pueden depender también de $u,v$. El límite inferior relativo de la primera línea se mantiene al promediar en $r$. La estimación no afirma que la fracción de marcas de llegada sea positiva uniformemente. La masa ponderada de la última línea sí está separada de cero.

### 1.2. Un solo primo de consulta para todas las filas

Fijo un entero $B\ge1$ y, antes de sortear, un entero $b_p$ por fila con $1\le b_p\le n^v/p$. Tomo
$$
 R=\frac{n^{1-v}}{16B},\qquad r\text{ uniforme primo en }(R,2R],
 \qquad \mathcal K=\{k\in\mathbb Z:1\le|k|\le B\},\quad
 y_{p,k}=x+k b_p p r .                                                 \tag{4}
$$
El sitio tiene ley $\mu$ independiente de $r$. Se admite $b_p=1$ para todos los primos. También $b_p=\lfloor n^v/p\rfloor$, con $M_p/(32B)\le b_pr\le M_p/(8B)$. En esta variante el multiplicador $b_pr$ puede ser compuesto. El sorteo (4) no tiene los intervalos por fila de §1.1.

Para $T\ge1$ y $A\subseteq\mathcal P$, pongo
$$
 N_A(x,r;T)=\#\{p\in A\cap S_x:\exists k\in\mathcal K,\ T\le d(y_{p,k})\le d(x)\}.
$$
Fijo $0<a<s_0$ y $0<\epsilon<1$. Siempre se permite $T=1$. Se admite además $T=T_n\ge1$ con $Tw\le a s_0/32$, incluso de orden $1/w$ cuando $w\to0$. El siguiente enunciado cuantifica la elección posterior.

* Salvo una fracción a lo sumo $\epsilon$ de los $r$, **para todo** $A$ con $\sum_{p\in A}1/p\ge a$ se tiene
$$
            \Pr_\mu\{N_A(x,r;T)\ge1\}\ge c(a,u,v,\epsilon)>0.             \tag{5}
$$
* Si $w\to0$, para los mismos cuantificadores se obtiene
$$
       \Pr_\mu\{N_A(x,r;T)\ge \max(1,c B)\}\ge c                       \tag{6}
$$
con $c=c(a,u,v,\epsilon)>0$ independiente del entero fijo $B$. El umbral en $n$ puede depender de $B$ y de la sucesión. No se sortea un $x$ que deba funcionar para todos los $A$ simultáneamente.

En cada éxito solo se conserva $p$ de las etiquetas iniciales. En efecto $r>n^v$ y $0<|k|b_p<n^u$ eventualmente. Tampoco coinciden dos llegadas de primos distintos, ya que $k b_p p=l b_q q$ con $p\ne q$ requeriría $p\mid l b_q$. Para (5) basta en particular $B=1$ y $b_p=1$. La primera estimación con $T=1$ no tiene hipótesis de pérdida.

### 1.3. Enlace con el corte crítico

Si en §1.1 se consiguiese $J_L\ge\eta>0$ uniformemente para algún $L$ fijo, (3) daría $w\ge\delta>0$ para toda elección y todo $n$ grande. En el corte $c=\exp(-1-\delta/2)<1/e$ están disponibles las clases de la franja. El exceso no disminuye al añadir clases. Por Mertens y el error de redondeo $\le\pi(n)=o(n)$, el número total de incidencias es a lo sumo $(1+\delta/2+o(1))n$. Tras descontar el exceso quedan huecos. Por monotonía, $\limsup\varepsilon_n\le c$. El mismo argumento serviría al excluir una sucesión con $w\to0$. (5) y (6) dejan libre la elección de $p$ después de ver $r$, paso que impide ahora esa deducción.

## 2. Qué queda determinado antes de promediar en el primo de consulta

Uso los índices consecutivos $i=0,\ldots,m_p-1$ de la fila. En estos índices $d_p(i)=d(x)$ es una suma de una clase por cada $q\ne p$ de la franja. Prolongo por cero y denoto por $U_p$ la indicadora del intervalo de índices. Con $e(t)=\exp(2\pi it)$ y $\widehat f(\theta)=\sum_i f(i)e(-i\theta)$ se tiene
$$
 \frac{\|\widehat{d_p-s_p U_p}\|_\infty}{M_p}
       \ll \frac{n^v\log(2n)}{M_p}=:\Delta_p,\qquad
 M_p^{-1}\sum d_p^2\ll \frac{n^{2v}}{M_p}=:G_p,\qquad
 \alpha_p\gg 1/G_p.                                                     \tag{7}
$$
La notación $\ll$ en las dos primeras desigualdades permite constantes, y $\Delta_p,G_p$ designan las expresiones sin ellas. Para la primera rehago [B-266, (8)](../operador_filas/informe.md). En $Q<q\le2Q$ se expande cada clase menos su media en los caracteres de frecuencias $j/q$, $1\le j<q$, de coeficiente de módulo $1/q$. Los puntos son distintos y a distancia mutua $\ge1/(4Q^2)$ en el círculo. Tras sumar las progresiones geométricas, el más próximo a $\theta$ cuesta $O(M_p/Q)$ y los restantes en total $O(Q\log(2Q))$. Al sumar las escalas se usa $M_p n^{-u}\le n^v$. La diagonal del cuadrado cuesta $K_p$. Dos compañeros distintos concurren a lo sumo una vez porque $3u>1$. Como $G_p\gg1$, se obtiene la segunda cota, y Cauchy con (1) da la tercera.

Sea $F_p$ una función sobre la fila extendida por cero, fijada antes de $r$. Para cualquier entero $j\ne0$ pongo
$$
 C_{p,j}(r;F_p)=M_p^{-1}\sum_i(d_p(i)-s_p U_p(i))F_p(i+jr).
$$
No se requiere que $F_p$ sea común a las filas. Por inyectividad de $r\mapsto jr$ y Parseval para la convolución sobre los enteros,
$$
 \sum_{r\in\mathbb Z}|C_{p,j}(r;F_p)|^2
       \ll \Delta_p^2\sum_i|F_p(i)|^2 .                                 \tag{8}
$$
Para $r$ primo en $(R',2R']$, $R'=M_p/L$ o $R'=R$ de (4), el teorema de los números primos permite dividir por $\gg R'/\log n$. Para $|F_p|\le d_p$ el segundo momento de $C$ queda acotado por
$$
            O\big( (M_p/R')\,\Delta_p^2 G_p\log n\big).                  \tag{9}
$$
Para $F_p=1_{d_p>0}$ vale (9) **para $C/\alpha_p$** por (7). En (4) la suma sobre $p$ de (9) es
$$
 \ll_B n^{5v-3}\log^3(2n)\sum_{p\le n^v}p^2
 \ll_B n^{8v-3}\log^3(2n)=o(1).
$$
Así, para un número fijo de pruebas por fila e índices $j$ fijados por fila, casi todos los mismos $r$ dan errores $o(1)$ en todas las filas. En el experimento original basta cada fila por separado. Los errores medios absolutos también tienden a cero uniformemente.

Con $F_p=d_p$ el término restante $s_p M_p^{-1}\sum_i U_p(i)d_p(i+jr)$ es $s_p^2(m_p-|j|r)_+/M_p+O(n^v/M_p)$ por recuento directo en un intervalo. Con $F_p=1_{d_p>0}$ el correspondiente término es $s_p/M_p$ veces el número de sitios de esa marca a los que se llega desde la fila. Si $L\ge5$, cada sitio admite al menos uno de los dos orígenes $i\pm r$ porque $2r\le4M_p/5<m_p-1$ eventualmente. Sumo ambos signos, divido por dos para acotar la unión por abajo y uso $K_p/M_p=s_p+o(1)$. Para la cota superior sumo $1\le|j|\le L$. Esto prueba la primera y la última línea de (3). El control en media absoluta, junto con (1) y (2), da la segunda. Así se elimina el coste $2s/(LZ)$ de la minoración de [B-292, (21)](../entropia_p/informe.md) para el suceso de ambigüedad, sin afirmar lo mismo para el error mínimo.

## 3. Dos filas con el mismo $r$

Para $p\ne q$ y $k,l\in\mathcal K$ demostraré, en el sorteo común (4),
$$
 \boxed{\quad
 E_r\sum_{x\in I_p\cap I_q}d(x+k b_p p r)d(x+l b_q q r)
          \le C (s^2+o_B(1))\frac n{pq}.\quad}                           \tag{10}
$$
Aquí y en el §4, $C$ puede variar y es independiente de $B$. Las clases, los primos, los multiplicadores y los signos son arbitrarios dentro de los rangos dados. No se impone el recorte de grados en (10).

### 3.1. Instrumentos de suma

Para $H_0\to\infty$ uso una función no negativa $W_{H_0}$ sobre los enteros que mayoriza a uno en $[-2H_0,2H_0]$ y satisface, para $1\le a\le H_0$,
$$
 \left|\sum_j W_{H_0}(aj)e(j\theta)\right|
 \ll (H_0/a)\big(1+(H_0/a)\|\theta\|\big)^{-200}.                     \tag{11}
$$
Aquí $\|\cdot\|$ es distancia al entero más cercano. Basta la convolución de 200 copias de $1_{[-h,h]}$ con $h=\lceil4H_0\rceil$, dividida por $(2h+1)^{199}$ y multiplicada por una constante absoluta grande. Para la cota inferior basta elegir las primeras 199 entradas de módulo $\le h/400$ y fijar la última por la suma. Para $a=1$ vale (11) por la progresión geométrica. Para $a>1$ se promedian las 200-ésimas potencias normalizadas en $(\theta+j)/a$, $0\le j<a$, por ortogonalidad. Después de la frecuencia más cercana, la suma restante se acota usando la convergencia de $\sum_{j\ge1}j^{-200}$ y $H_0/a\ge1$. En particular $\int_0^1|\widehat W_{H_0}|\ll1$.

Uso una mayorante elemental de los primos. Sean $z=\lfloor n^{1/1000}\rfloor$, $\mathcal D$ los enteros libres de cuadrados hasta $z$, $G=\sum_{d\in\mathcal D}1/\varphi(d)$ y $\mathfrak m$ la función de Möbius. Defino $\lambda_d$ por
$$
  \sum_{d\in\mathcal D,\ a\mid d}\lambda_d/d
       =\mathfrak m(a)/(G\varphi(a))\quad(a\in\mathcal D),\qquad
  V(r)=\left(\sum_{d\in\mathcal D,\ d\mid r}\lambda_d\right)^2 .
$$
Por inversión, $\lambda_1=1$, $|\lambda_d|\le d$ y $V(r)=1$ para primos $r>z$. Se tiene $G\gg\log n$ porque $\sum_{j\ge2}j^{-2}<1$ y por ello la suma de $1/d$ sobre los enteros no libres de cuadrados hasta $z$ es a lo sumo esa fracción de la suma total. Para $[d,e]$ mínimo común múltiplo,
$$
   \sum_{d,e\in\mathcal D}\frac{\lambda_d\lambda_e}{[d,e]}
   =\sum_{a\in\mathcal D}\varphi(a)
          \left(\sum_{a\mid d}\lambda_d/d\right)^2=1/G.
$$
Es la identidad de divisores para el máximo común divisor. Por (11) o por inversión aditiva del indicador de divisibilidad,
$$
 \sum_r W_R(r)V(r)\ll R/\log n,\qquad
 \int_0^1|\widehat{W_R V}|\ll z^4 .                                    \tag{12}
$$
En efecto, para cada $a=[d,e]$ la masa de los múltiplos de $a$ es $\widehat W_R(0)/a+O(R(a/R)^{200})$. En la norma integral cada promedio de traslaciones de $\widehat W_R$ cuesta $O(1)$. El error total usa $\sum|\lambda_d\lambda_e|\le z^4$.

También uso que en $(R,2R]$ cada clase de un primo $t\in\mathcal P$ aporta $O(R/(t\log n))$ primos. En efecto, en los $R/t+O(1)$ índices de la progresión de paso $t$, la condición $[d,e]\mid r$ ocupa $R/(t[d,e])+O(1)$ índices porque $t>z$. La suma de $V$ da la cota con error $O(z^4)$, absorbido por $R/t\gg_B n^{1-2v}$. Este es el argumento de [B-292, §2](../entropia_p/informe.md).

### 3.2. Separar las etiquetas coincidentes

Abrevio $K=n/(pq)$, $m=k b_p$, $h=l b_q$. Escribo $x=c+pqj$ con $1\le c\le pq$ el representante simultáneo. Los índices admitidos satisfacen $0\le j<K$. En una llegada válida de la rama de $p$, $d$ cuenta etiquetas $t$ distintas de $p,q$. En la otra cuenta etiquetas $t'$ distintas de $p,q$. Si $t=t'$, se requiere
$$
                         t\mid(mp-hq)r .
$$
Como $r>n^v$, $mp-hq\ne0$ y $|mp-hq|\le2B n^v<n^{2u}$, hay a lo sumo un $t$. Para cada $j$ la primera llegada requiere una clase de $r$ módulo $t$ porque $0<|m|<t$. Por §3.1 el coste esperado es $O(n^{-u})$ por índice.

### 3.3. Las dos congruencias restantes

Para $t\ne t'$ las condiciones en $j,r$ son
$$
       qj+mr\equiv c_t\pmod t,\qquad
       pj+hr\equiv c'_{t'}\pmod {t'},                                   \tag{13}
$$
con $c_t=(a_t-c)/p\bmod t$ y la definición análoga para el segundo primo. Se puede omitir el corte de las llegadas al mayorar. Extiendo $j,r$ a todos los enteros con peso $W_K(j)W_R(r)V(r)$. Es una mayoración **antes** de abrir el cuadrado de criba.

Fijo $a=[d,e]\le n^{0{,}002}$ del cuadrado e impongo $a\mid r$. Expando (13) por ortogonalidad en las frecuencias $f\bmod t$, $g\bmod t'$. La frecuencia cero conjunta da
$$
     \widehat W_K(0)\sum_j W_R(aj)
           \sum_{t\ne t'}1/(tt') ,
$$
restringiendo la suma a los compañeros permitidos. Al recomponer la criba, (12) acota su contribución por $O(KR s^2/\log n)$. Probaré que la suma de los módulos de **todas** las frecuencias restantes, incluyendo la suma sobre $t,t'$, es
$$
                        O_B\big((KR/a)n^{-0{,}06}\big).                  \tag{14}
$$

Defino $H_1$ por el representante centrado de $a(m f t'+h g t)\bmod tt'$. Da una biyección en las frecuencias porque $am,ah$ son unidades en sus módulos respectivos. Ya se retiró $H_1=0$. Pongo $\theta=q f/t+p g/t'$. Tras dividir por $KR/a$, la contribución por frecuencia es por (11) a lo sumo una constante por
$$
 \frac1{tt'}\,(1+K\|\theta\|)^{-200}
           \left(1+\frac{R |H_1|}{a tt'}\right)^{-200}.                 \tag{15}
$$
Si $|H_1|>n^{3v-1+0{,}01}$, el último paréntesis supera $n^{0{,}008}/(16B)$. Si $K\|\theta\|>n^{0{,}01}$ se usa el otro. Tras sumar las $tt'$ frecuencias por pareja y a lo sumo $n^{2v}$ parejas, esos descartes cuestan $O_B(n^{2v-1{,}6})$.

En lo restante se tiene la identidad en el círculo
$$
 a m h\theta\equiv
      (h q-m p)\frac{H_1\overline{t'}}t
                   + m p\frac{H_1}{tt'}\pmod1,                          \tag{16}
$$
donde $\overline{t'}$ es inverso módulo $t$. Para comprobarla, $a m f\equiv H_1\overline{t'}\bmod t$, y la suma $a(m f/t+h g/t')$ es $H_1/(tt')$ módulo uno. En particular
$$
 \left\|(h q-m p)H_1\overline{t'}/t\right\|
      \le \Delta=n^{2v-1+2(v-u)+0{,}02}
$$
para $n$ grande. Se usaron $|mh|\le B^2n^{2(v-u)}$, $1/K\le n^{2v-1}$, $|mp|\le Bn^v$ y $tt'>n^{2u}$. Fijados $H_1,t$, salvo el único posible $t\mid hq-mp$, el coeficiente $(h q-m p)H_1$ es unidad módulo $t$ pues $0<|H_1|<n^u$. Por inversión hay a lo sumo $2t\Delta+2$ residuos de $t'$ posibles. Como $t\Delta\gg1$, se obtienen $O(n^v\Delta)$ enteros $t'\le n^v$. Incluyendo el primo excepcional, hay $O(n^{2v}\Delta)$ parejas por $H_1$. Al sumar (15) con $1/(tt')\le n^{-2u}$ sale
$$
           O(n^{9v-4u-2+0{,}03})=O(n^{-0{,}06})
$$
por $u>1/e>0{,}367$ y $v<3/8$. Esto demuestra (14). El coste $z^4$ al abrir los pesos se absorbe, y hay $\gg R/\log n$ primos por el teorema de los números primos. Queda probado (10).

## 4. Dos letras de una misma fila y una restricción del origen

Para $k\ne l$ de $\mathcal K$ y $E_p\subseteq I_p$ arbitrario elegido antes de $r$, se cumple
$$
 E_r\sum_{x\in E_p}d(y_{p,k})d(y_{p,l})
      \le C s^2 |E_p| + o_B(M_p).                                     \tag{17}
$$
La constante principal no crece con $B$. Importa el término $|E_p|$ cuando $E_p=H\cap I_p$.

En índices de la fila, para funciones de soporte finito $F,G,J$ y $m=k b_p$, $h=l b_p$, vale
$$
 \sup_\beta\left|\sum_{i,r} F(i)G(i+mr)J(i+hr)e(\beta r)\right|
    \ll_B \|\widehat G\|_\infty \|F\|_2\|J\|_2 .                       \tag{18}
$$
Las normas cuadráticas usan sumas sin dividir. Escribo $z'=i+hr$ y expando la condición $z'\equiv i\bmod |h|$ por ortogonalidad. Al invertir $G$ en $i+(m/h)(z'-i)$, para cada carácter el integrando se mayoriza por $\|\widehat G\|_\infty$ veces el producto de los módulos de las transformadas de $F,J$ en argumentos afines de pendientes $-(1-m/h),-m/h$. Las fases de $\beta$ y el carácter solo trasladan esos argumentos. Los cocientes $m/h=k/l$ y $1-m/h$ son no nulos, de módulo entre $1/B$ y $1+B$. Al integrar en $[0,1]$ se aplican Cauchy, periodicidad y Parseval. El promedio sobre los $|h|$ caracteres conserva la cota. Se puede intercambiar $G,J$.

Mayoro la suma de las consultas primas por la de todos los $r$ con peso $W_R V$ de §3.1. Tomo $F$ la indicadora de los índices de $E_p$. Sustituyo $G=J=d_p$ por $s_pU_p$ una función cada vez. Al aplicar (18) al factor de diferencia, por (7), (12) e inversión del peso, el error dividido por el número de primos y por $M_p$ es
$$
 \ll_B z^4 \log n\,(M_p/R)\,\Delta_p G_p^{1/2}=o(1).
$$
En efecto $M_p/R\ll_B n^{v-u}$, $\Delta_p\le n^{2v-1}\log(2n)$ y $G_p\le n^{3v-1}$. Para el principal basta (12) y el valor $s_p^2$ en las posiciones admitidas. Se obtiene (17). Esta cuenta requiere que las dos letras tengan el mismo $b_p$.

## 5. Recorte por el grado de origen y número de primos que sirven

En (4), para $x\in H$ y $p\in S_x$ defino
$$
 c_{p,k}=\frac{d(y_{p,k})}{D(x)}
                1_{T\le d(y_{p,k})\le d(x)},\qquad
 C_p=\sum_{k\in\mathcal K} c_{p,k},\qquad C_A=\sum_{p\in A} C_p .
$$
En los restantes casos los sumandos son cero. El número de $C_p>0$ en $A$ es $N_A$. El recorte superior hace $0\le c_{p,k}\le1$ incluso si un sitio de llegada concentra una gran parte del peso de una consulta.

### 5.1. Masa conservada

Sea $a_A=\sum_{p\in A}1/p$. Para casi todos los mismos $r$ y para todo $A$ con $a_A\ge a$,
$$
      (3/4-o_B(1))B a_A
      \le E_\mu C_A\le (2+o(1))B a_A .                                  \tag{19}
$$
Antes del recorte, al multiplicar por $\mu(x)$, la suma a normalizar por $nZ$ es
$$
               \sum_{p\in A}\sum_{k\in\mathcal K}\sum_{x\in I_p}
                      d(x)d(y_{p,k}).
$$
Por §2 para $j=k b_p$, cada suma interior es $s_p^2(m_p-|k|b_pr)+o(M_p)$ en los mismos $r$ de todas las filas. El largo conservado es al menos $7M_p/8+O(1)$. Si $T=1$ no hay pérdida por el recorte inferior en los pesos no nulos. En el otro caso suprimo todas las parejas con alguno de los dos $d$ menor que $T$. Para la supresión por la llegada uso §2 con $F_p=d_p1_{d_p<T}$. En total por signo e índice se paga, antes de dividir por $nZ$, a lo sumo
$$
       s\sum_{p}\sum_{x\in I_p}d(x)1_{d(x)<T}+o(n)
             \le 2s T n w+o(n).
$$
La suma de los costes por el origen es la misma al invertir signos. Para el recorte superior queda al menos la mitad por la involución $(x,k)\mapsto(y_{p,k},-k)$ en las parejas válidas de cada fila, que preserva el producto. Si $Tw\le a s_0/32$, al sumar las $2B$ letras y los dos extremos, tras dividir por $nZ$ y por dos, el coste es a lo sumo
$$
          4BsTw/Z + o_B(1)\le Ba/8+o_B(1).
$$
Para $T=1$ ese coste es cero. Así se demuestra (19). Usar el grado en la llegada sin esta comparación no daría el control de la diagonal que sigue.

### 5.2. Segundo momento

Escribo $E_rE_\mu$ para la media conjunta. Se tiene
$$
 \begin{aligned}
 E_rE_\mu\sum_p C_p^2
       &\le (2+o(1))B s + C B^2 w+o_B(1),\\
 E_rE_\mu\sum_{p\ne q}C_p C_q
       &\le C B^2 s^2+o_B(1).
 \end{aligned}                                                          \tag{20}
$$
Para la primera línea la diagonal $c_{p,k}^2\le c_{p,k}$ se trata con la mayoración sin recorte de (19), en media absoluta según (9). Para dos letras distintas de la misma fila, $\mu(x)/D(x)^2\le1/(nZ)$ sobre $H$. Uso (17) con $E_p=H\cap I_p$ y sumo usando $\sum |E_p|\le2nw$ y $Z\sim s^2$. Para primos distintos se usa (10) con el mismo factor $1/(nZ)$. Los $o_B(1)$ pueden depender de $u,v$. Las cotas son para todas las elecciones, sin exigir $w\to0$.

Por Markov, salvo a lo sumo una fracción $\epsilon$ de los $r$, valen (19) y las dos líneas de (20) sin $E_r$ multiplicando sus lados derechos por $4/\epsilon$, para $n$ suficientemente grande. Esas dos líneas se toman sobre todos los primos, de modo que sirven para todo $A$ en la misma consulta. Fijado uno de estos $r$, si $a_A\ge a$ se tiene
$$
          E_\mu C_A\ge Ba/2,\qquad E_\mu C_A^2\le C_0 B^2
$$
con $C_0$ dependiente de $u,v,\epsilon$, pues $B\ge1$ y $w\le Z/2$. Al descartar $C_A<Ba/4$, Cauchy da probabilidad al menos $a^2/(16 C_0)$ de $C_A\ge Ba/4$. Esto prueba (5). Si $w\to0$, para cada $B$ fijo también $E_\mu\sum_p C_p^2\le C_1 B$ con $C_1$ independiente de $B$. Salvo en un conjunto de probabilidad a lo sumo $a^2/(32 C_0)$, se tiene $\sum_p C_p^2\le32 C_0 C_1 B/a^2$. En la intersección se aplica
$$
                  C_A^2\le N_A\sum_p C_p^2 .
$$
Esto prueba (6), incluyendo la exigencia de etiquetas distintas. No se cuenta una fila muchas veces por visitar varios destinos.

La segunda línea de (20) se obtuvo sin usar el recorte en las llegadas. En particular, si $N'$ cuenta los primos con alguna llegada $d(y_{p,k})\ge\eta D(x)$ para $\eta>0$, entonces
$$
        E_r E_\mu N'(N'-1)\le \eta^{-2}(C B^2 s^2+o_B(1)).               \tag{21}
$$
Este control se refiere a grados comparables o mayores. No da el mismo tope para llegadas de grado arbitrariamente pequeño respecto del inicial.

### 5.3. El orden de elección que aún falta

Si se impone $d(y)\le T_0$ con $T_0$ fijo en la suma ponderada **antes** del recorte superior, su masa es $O_B(T_0w)+o_B(1)$ para casi todos los mismos $r$, por la supresión en §5.1. Así no se ha localizado la constante en llegadas de grado acotado.

Dados un sitio $x$, un primo $p\in S_x$ y una letra $k$ **antes** de conocer $r$, cada posible compañero de $p$ exige una clase concreta de $r$ en su módulo. La cota de §3.1 da $E_r d(y_{p,k})\ll s$. Para cualquier lista de a lo sumo $h$ primos elegidos según $x$ y todas las clases, antes de sortear $r$, resulta
$$
 \Pr_{r\mid x}\{\text{alguna de sus llegadas tiene } d\ge T\}
                            \ll B h s/T.                                 \tag{22}
$$
Con $w\to0$ elijo $T=a s_0/(32 w)$, eventualmente mayor que uno. Para $B$ fijo las llegadas de (6) se perderían con cualquier lista previa de longitud $o(1/w)$. Esta comparación no presupone una escala de grados que reúna la mayoría de los cruces.

Se puede medir el coste en información. Si $P_*$ es una elección, posiblemente aleatoria, de una etiqueta del sitio en función de $x,r$ y su probabilidad de alcanzar $d(y)\ge T$ con alguna letra es $\gamma$, entonces
$$
            I(P_*;r\mid X)\ge \gamma\log(1/w)-O_{a,u,v,B}(1).           \tag{22a}
$$
En efecto, frente a la ley conjunta, tomo como referencia la ley de $X$ y el producto de las dos marginales condicionales dadas por $X$. La divergencia relativa respecto de esa referencia es la información mutua condicional de la izquierda, con logaritmo natural. La probabilidad $q_0$ del éxito en la referencia es $O_{a,u,v,B}(w)$ por (22) con $h=1$. Al agrupar el éxito y su complemento, Jensen para $t\log t$ da una divergencia al menos $\gamma\log(1/q_0)-\log2$ por la cota de entropía binaria. Si $q_0=0$ también $\gamma=0$ y basta la no negatividad. La regla de elegir el primer $p$ que sirve en (5), con un desempate fijo y una etiqueta cualquiera en caso de fallo, da $\gamma$ separado de cero. En el régimen hipotético se necesitaría, pues, información de orden al menos $\log(1/w)$ para una probabilidad fija de estas llegadas altas.

Si se escoge $p$ uniformemente en $S_x$, como en (2), para recuperar una probabilidad fija por (5) haría falta una minoración de $E_{r,\mu}(N_{\mathcal P}/D(x))$ por una constante. En esa fórmula la esperanza de $N_{\mathcal P}$ sin dividir, aun arbitrariamente grande al crecer $B$, sería insuficiente. Para la variante común (4) una minoración de la esperanza dividida también bastaría para mejorar $1/e$. En efecto (8)–(9) con $F_p=1_{d_p>0}$ y la suma sobre $k$ dan la mayoración $O_B(w)$ por (1)–(2). El paso pendiente es pasar de muchos primos que sirven a una fracción fija de las etiquetas del sitio.

## 6. Una prueba discriminante con la misma consulta prima en todas las filas

Adapto el [modelo afín de ternas, §§1–2](../../../concentracion/ronda8/campoTernas.md), aquí **sin** reparar las parejas del mismo grupo. La adición se lleva a cabo en un espacio vectorial. Las direcciones que siguen son nuevas en esta prueba.

Sea $Q$ primo impar que tiende a infinito. Tomo $E=\mathbb F_Q^6$, su base $e_1,\ldots,e_6$ y la matriz $A_0$ de tres bloques diagonales $\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Los $n=Q^{19}$ sitios son $(U,V,W,Y,Z')\in E^3\times\mathbb F_Q^2$ con $U_6=0$. Fijo $S\subseteq\mathbb F_Q^*$ de cardinal $m$, $m/Q\to c$ con $0<c<1$, por ejemplo $c=s_0$. Para cada $t\in S$ y $u_0\in E$ la fila de etiqueta $(t,u_0)$ es
$$
             U+tV+t^2W=u_0,\qquad Y+tZ'=u_0\cdot A_0 W .
$$
Tiene $Q^{12}$ sitios porque se eligen $V_1,\ldots,V_5,W,Z'$ libremente y $V_6=(u_0)_6/t-tW_6$. Etiquetas distintas de un mismo $t$ no se encuentran. Para $t\ne t'$ las dos primeras ecuaciones determinan $U,V$ en función de $W$, con coeficiente $tt'$ de $W$ en $U$. Así se fija $W_6$ y quedan $Q^5$ elecciones, pues $Y,Z'$ se determinan. Tres etiquetas concurrentes tienen distintos parámetros y por interpolación cuadrática fijan $U,V,W$, de modo que concurren a lo sumo una vez.

Por alternancia, al sustituir $u_0$ la condición restante es
$$
             (Y-U\cdot A_0 W)+t(Z'-V\cdot A_0 W)=0 .
$$
En $H=\{Y=U\cdot A_0W,\ Z'=V\cdot A_0W\}$ hay grado $m$ y fuera de $H$ a lo sumo uno. El soporte $H$ tiene proporción $1/Q^2$ en el espacio y $1/Q$ en cada fila. La ley de sitio de los cruces es uniforme sobre $H$. Se tienen $w=(m-1)/Q^2\to0$ y segundo factorial $m(m-1)/Q^2\to c^2$.

### 6.1. Los pasos

Con $B$ fijo tomo un mismo primo ordinario $r$ uniforme entre $Q^{12}/(16B)$ y $2Q^{12}/(16B)$ con extremo inferior abierto y superior cerrado. Uso dos cifras
$$
       b=r\bmod Q\ne0,\qquad z=\lfloor r/Q\rfloor\bmod Q .
$$
En la fila $(t,u_0)$ empleo para todas las letras el mismo vector
$$
 \delta V=e_1,\quad \delta W=b e_2,\quad \delta Z'=t+z,\quad
 \delta U=-t e_1-t^2 b e_2,\quad
 \delta Y=u_0\cdot A_0\delta W-t\delta Z'.
$$
Respeta las dos ecuaciones de la fila y la sexta coordenada de $U$. Desde un sitio $x$ de $H$ tomo la llegada $x+k\delta$ para $k\in\mathcal K$. Las letras dan sitios distintos, pues $Q>2B$ eventualmente y el incremento de $V_1$ es $k$. Se conserva únicamente la etiqueta de salida entre las antiguas, ya que el cambio de la primera ecuación para $t'\ne t$ es
$$
                k(t'-t)(e_1+(t+t')b e_2)\ne0 .
$$
Para comprobar si la llegada pertenece a $H$ basta $Z'_{\rm nuevo}=V_{\rm nuevo}\cdot A_0 W_{\rm nuevo}$ porque la llegada está en la fila. Al expandir y dividir por $k$ se obtiene exactamente
$$
               \boxed{\quad t=b(V_1+k)+W_2-z.\quad}                     \tag{23}
$$
En particular hay a lo sumo **una** etiqueta ganadora por letra y las ganadoras de letras distintas son distintas. Tampoco dos ramas de parámetros diferentes pueden tener una etiqueta nueva común. Para el parámetro de esta etiqueta, digamos $a$, la igualdad de los incrementos de la primera ecuación exigiría
$$
              k(a-t)=l(a-t'),\qquad
              k(a-t)(a+t)=l(a-t')(a+t').
$$
El primer valor común no puede ser cero y entonces $t=t'$.

### 6.2. Recuentos en la consulta

En cada fila y con $r$ fijo, entre los orígenes en $H$ el valor de $V_1$ es libre aun fijando $W$. Así, para cada letra, la fracción de éxitos es exactamente $1/Q$, y el recuento con pesos $d(x)d(x+k\delta)$ dividido por $Q^{12}$ es $(m-1)^2/Q^2$. La probabilidad de una alternativa fijando la fila antes del sitio es $2B/Q$ por (23).

En cambio, si se elige la etiqueta después de $x,r$, el número de ganadoras tiene media $2Bm/Q$ para **cada** $r$, por uniformidad de $W_2$ en $H$ y distinción de los parámetros. Una sola letra da probabilidad $m/Q$. Para $A$ cualquier subfamilia de filas, la media de ganadoras en $A$ es $2B |A|/Q^7$. En efecto, cada fila contiene la fracción $Q^{-6}$ de $H$ global y la cuota en su intersección es $1/Q$ por letra. Como el número de ganadoras es a lo sumo $2B$, esto da también multiplicidad de orden $B$ con probabilidad positiva para toda subfamilia de masa fija. Se puede exigir $d(y)=d(x)=m-1$.

Incluso fijando $x$ y una de sus etiquetas, el éxito de una letra cuesta $O(1/Q)$ en media sobre primos $r$. Para cada $b\ne0$ la ecuación (23) determina $z$, es decir, una clase módulo $Q^2$. En cada clase la fracción de primos de la consulta es $O(1/Q^2)$ por la prueba de §3.1 con $n=Q^{19}$ y módulo $Q^2$, pues $z$ de la criba es menor que $Q$ y la longitud en índices es de orden $Q^{10}$ para $B$ fijo. Dos etiquetas distintas del sitio y dos letras fijadas cuestan $O(1/Q^2)$ a la vez. Si $k=l$ es imposible. Si $k\ne l$, la diferencia $t-t'=b(k-l)$ fija también $b$. Por tanto se cumple el análogo de (10), incluso en cada pareja de etiquetas con cruce. En (17) para dos letras de la misma fila y un origen múltiple el producto es cero. Para un origen cualquiera de esa fila el recuento de (17) también vale. En efecto la condición de llegada a $H$ para la letra $k$ es ahora
$$
 z=t_0+k b-(Z'-V\cdot A_0W)/k,\qquad t_0=bV_1+W_2-t .
$$
Las dos condiciones para $k,l$ distintos fijan $b,z$ y cuestan $O(1/Q^2)$, lo que compensa el producto de los grados. En particular, el coste de (22a) tiene en el modelo el orden correcto, pues la información dada la raíz es a lo sumo $\log m=\log(1/w)+O_c(1)$ por el número de etiquetas. Para $c=s_0$ y $a<c$, el umbral $T=a s_0/(32w)$ es menor que $m-1$ eventualmente. El modelo distingue así los órdenes incluso manteniendo las mayoraciones de dos letras y dos filas, además de la masa ponderada por fila y por primo de consulta.

**Límite.** Las filas son subespacios afines trasladados y el incremento utiliza dos cifras del mismo primo. No se realizan las identidades de diferencias enteras $y-x=k b_p p r$ ni las progresiones de paso producto en cada cruce. Los parámetros $Q^7$ de las etiquetas tampoco son primos distintos. No hay un contraejemplo a (22) de B-292 en su dominio. Sí falla pasar de las cotas demostradas de momentos y de la multiplicidad posterior a una proporción positiva de etiquetas que sirvan antes de ver $r$.

### 6.3. Una diferencia aritmética que señala la siguiente prueba

El modelo tiene una limitación concreta. Para $k=l=1$ dos etiquetas distintas en una raíz nunca dan simultáneamente una llegada múltiple por (23). Esto sigue valiendo si se extiende la receta a los $r$ enteros, incluso los de $b=0$.

En cambio, para las clases de enteros del §1 con $b_p=1$ y $r$ ahora **entero uniforme** en $(R,2R]$, para cada $p\ne q$ y $K=n/(pq)$ se tiene
$$
 E_{r\text{ entero}}\sum_{x\in I_p\cap I_q}d(x+pr)d(x+qr)
                             \gg s^2 K.                               \tag{24}
$$
Se pueden contar solo los pares de compañeros $t\ne t'$ ajenos a $p,q$. Para ver esto aplico (13)–(16) con $a=1$, $m=h=1$, sin $V$, con pesos suaves de soporte en $K/4\le j\le K/2$ y $R<r\le2R$. Por ejemplo se trasladan las convoluciones de (11) a los enteros más cercanos a $3K/8$ y $3R/2$, sustituyendo sus escalas por $K/10000$ y $R/10000$ y quitando el multiplicador constante. Están acotadas por uno por la normalización, tienen masas $\asymp K,\asymp R$ y satisfacen la cota de Fourier de (11) con $a=1$ y otras constantes absolutas. Tanto $x=c+pqj$ como las dos llegadas están en $I$ para $n$ grande, pues $c\le pq=o(n)$ y los saltos son $\le n/8$. El término cero es $\gg s^2 K R$ al retirar los dos primos y la diagonal de compañeros. El error absoluto es $o(K R)$ por (14). Esto da (24).

Esta última cuenta no minoriza la media sobre primos. Para la **cota superior** del ensayo de una alternativa fijando $p$ sí puede usarse el sorteo entero como variante, pues (8) se aplica directamente y (9) incluso ahorra el logaritmo. La unión sobre un número acotado de $k$ sigue costando $O_B(w)$ en la ley (2). Conservar dos alternativas de peso grande en (24) por sí solo tampoco prueba la minoración de esa unión.

## 7. Fuentes, controles y relevo

### 7.1. Versión y comparación

La [ficha de reserva](../../../docs/research/priority-state.json) de B-294 tiene clave `bd9013b9d882ca0236eb665c7053aaa4906fbd9238429cf45e89d465dd6167a4`. Entre la base y la copia del encabezado solo cambia la coordinación. El SHA-256 de ese registro en la copia es `27c70cc3a17919b799491911570fb7126cedb5d1158bd262968b0f791bc695c8`. En el cotejo para entrega, la referencia local `main` era `7b94421edba4d378ae3673d38c1438de0be49f7d`, versiones 107/13/216, sin remoto. Se mantenían la ficha, la reserva, las fuentes y los controles anteriores. La producción y las pruebas se hicieron en la copia del encabezado.

La consulta del diario, mapa e historial fue parcial, centrada en los antecedentes de la ficha y los relevos pertinentes. En [B-259](../espectro_farey/alcance.md) se promedian réplicas de armónicos. En [B-253](../copias_filas/alcance.md) se controla un tercer momento truncado. En [B-260](../segmentos_crt/alcance.md) se usan cruces de paso producto y la conclusión se refiere a la unión de sumas al variar el origen. Aquí mantengo el mismo primo de consulta y pruebo una afirmación de multiplicidad en un solo origen. En [B-281](../tercero_recortado/informe.md) importa distinguir las ternas transportadas de las nuevas y la selección posterior de la previa. En (4) se conserva una sola etiqueta, y en (5) no se transmite el resultado a una selección previa. Para las cuentas que sí empleo he reproducido la cota de [B-266](../operador_filas/informe.md) en §2, el argumento elemental de criba de [B-292](../entropia_p/informe.md) en §3.1 y la construcción de [campoTernas](../../../concentracion/ronda8/campoTernas.md) en §6. No dependo de la validez de los demás resultados de esos informes.

El contraensayo de [B-292, §7.2](../entropia_p/informe.md) ya falla en (7). En sus índices múltiplos de un primorial $P=n^{o(1)}$ que crece, se concentra una fracción $1-o(1)$ de la masa $K_p$. La parte constante $s_pU_p$ les asigna $o(M_p)$. La discrepancia allí es de orden $M_p$. Por ortogonalidad es a lo sumo la norma suprema de la transformada de la diferencia, al promediar en las frecuencias $j/P$. La cota (7) la excluye también cuando se hayan respetado todos los recuentos en bloques cortos de esa construcción. El modelo del §6 prueba una dificultad distinta, pues conserva la cuenta ponderada para cada consulta y los dos controles de segundo momento.

Las huellas SHA-256 corresponden en orden a las siete fuentes de la ficha, los dos informes adicionales y los siete controles ejecutados.

```text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
8a3de62451d732e9f9636c3c28465ca8aada29d8627c0117e0cccfc7a738dd2b  research/packets/operador_filas/alcance.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
4bb189e5ffb3b6ef13b3f9c35a0852c2c0d1b18eb7cd2f9c3c74f77c8b76733a  research/packets/tercero_recortado/informe.md
9590e3736106cd76ecf2616d6c5640597cdcedac007e10cb2eb310eeee759130  research/packets/segmentos_crt/alcance.md
5326ab7d1f1fd95d1f71668b4a07bd35d09b170bbc11eb6fdbd2d53f1e9a2504  concentracion/ronda8/campoTernas.md
bb12bf634b0bbd592351d5f340e7a928edf2c5b0a84b61e1884edf5a7b802b78  research/packets/entropia_p/informe.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
d65da565e98ef4ea1b78cdb7bcdec9200ab8708cd27e3678e15cf391e1217e35  research/packets/tercero_recortado/verificar.py
facdc97f16f8eb5849a3eadbddc7b11dc561c880fa872d6659cfb04d23a79c47  research/packets/segmentos_crt/verificar.py
c56bd96953314556d0cefb8b714ebcbb29d8b6f0ab35b14de4ee885c51c621d0  research/packets/entropia_p/verificar.py
70d48b57ba1c40c8ad03b30bd70a93b0de467d7f02507870614f5e47cca81e34  research/packets/paso_primo/verificar.py
```

### 7.2. Evidencia finita

Usé Python 3.12.14 y la biblioteca estándar. Ejecuté desde la raíz de la copia estas cuatro variantes del [verificador](verificar.py) y las mismas variantes de los otros seis programas cambiando la ruta. Fijé ocho segundos por proceso mediante `subprocess.run` y 2 000 000 000 bytes con `RLIMIT_AS`. En cada programa el caso positivo dio código 0 y `CONTROL_OK`, el negativo código 10 y `VIOLATION:`, ambos por salida estándar. Las salidas coincidieron entre los dos modos y el canal de error estaba vacío.

```sh
python3 -B research/packets/paso_primo/verificar.py
python3 -B -O research/packets/paso_primo/verificar.py
python3 -B research/packets/paso_primo/verificar.py --self-test
python3 -B -O research/packets/paso_primo/verificar.py --self-test
```

```text
CONTROL_OK enteros ([192, 13150, 12941, 11462, 6796, 6627, 487, 12, 163, 37], [258, 74]) armónicos 28476 correlación 2075563179685 criba (35549, 7920) afín (24696, 3528, 3528)
VIOLATION: dos ramas 131 113 211 2 1 directo 4 por congruencias [3, 0]
```

* En $n=1\,000\,003$ se usan ocho primos de 109 a 151 y cuatro asignaciones, incluidas todas las clases cero y todas las clases uno. Para $L=5,7$ se comparan las letras con la agrupación por residuos, en la primera, central y última consulta prima de cada intervalo. Las 192 pruebas tienen en total 11 462 ambigüedades ponderadas. Las asignaciones suman 13 150 cruces ordenados y 12 941 incidencias en sitios múltiples.
* En las consultas comunes con $B=2$ y extremo inferior $n/(32\cdot151)$, los productos $d(x)d(y)$ suman 6796 antes del recorte superior y 6627 después. En 487 combinaciones de sitio, consulta y asignación sirven al menos dos primos. En las doce ejecuciones hay productos positivos de letras distintas de la misma fila. Se comparan el cuadrado completo y sus tres partes en (20). Para las letras $(2,1),(-1,2),(1,1)$ se cuentan directamente los productos de dos llegadas y se reconstruyen los orígenes por congruencias. Hay 163 pares de compañeros distintos y 37 coincidencias. El mutante borra las coincidencias. En el caso plantado $x=333331$, $r=211$, $p=131$, $q=113$, el primo $149=2p-q$ es compañero común. La cuenta mutada queda por debajo de la directa.
* En los índices centrales de (24) con la elección plantada, el control separa 258 pares de compañeros distintos para consultas compuestas y 74 para primas. También contrasta 28 476 frecuencias de (16), la biyección usada allí, una identidad de autocorrelación asociada a (8) y la identidad racional de la criba con $z=25$, $G=35549/7920$.
* Sobre $\mathbb F_7$ con $S=\{1,3,4\}$ y $B=2$ se prueban los 49 pares de coordenadas $V_1,W_2$ con otras coordenadas fijadas y las 42 parejas de cifras $b\ne0,z$. Se comparan 24 696 llegadas por las ecuaciones de las filas y por (23). Hay 3528 éxitos y 3528 parejas ordenadas de éxitos distintos. Se verifica la cuenta por cada raíz y por cada par de cifras. No se asigna a esas cifras la ley de los primos.
* Son controles de identidades y casos que fuerzan las distinciones de la prueba. Los tamaños finitos y los multiplicadores del control no imponen todas las condiciones asintóticas. Los ejemplos no verifican uniformidad ni límites.

Ejecuté además las comprobaciones siguientes.

```sh
git diff --check
git diff --no-index --check /dev/null research/packets/paso_primo/informe.md
git diff --no-index --check /dev/null research/packets/paso_primo/verificar.py
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/paso_primo --allow-no-receipt --strict-warnings
```

El control de espacios no dio diagnósticos. Los cotejos frente a `/dev/null` devuelven 1 por diferencia de contenido. El control público dio `Control local OK` y la compuerta estática pasó sin errores ni avisos, sin recibo ni manifiesto de constantes. Es prueba escrita de autor con controles finitos, pendiente de lectura independiente y sin verificación en Lean.

### 7.3. Relevo

Queda eliminada en (3) la posible concentración de la masa ponderada en pocos primos de consulta. La existencia de muchas etiquetas útiles **después** de una consulta común se consigue en (6). El primer paso que falla es convertirlo en una proporción de las etiquetas del mismo sitio. La tabla (23) discrimina esa inferencia. Al revisar conviene cotejar la suma simultánea en (9), la separación de $t=t'$ antes de (13), la cuenta de residuos de (16), el signo reversible de (19) y la independencia respecto de $B$ de las constantes principales de (20).

**Siguiente ensayo.** En (24) medir la parte del producto que sobrevive a $1\le d(x+pr),d(x+qr)\le d(x)$, empezando con $r$ entero. La inversión de signos conserva la mitad en (19) porque hay un solo destino. Para dos destinos la inversión en una rama cambia la raíz de la otra y puede perder su congruencia. Conviene primero separar la porción en que ambos grados son comparables al de la raíz y controlar su multiplicidad por (21). La tabla (23) pierde toda la masa ya antes del recorte con $k=l=1$. Si se conserva una porción fija, estudiar el mismo recorte en la media prima, manteniendo la contribución $t=t'$ aparte. Aun una minoración para dos éxitos con una letra dejaría por demostrar que una proporción fija de las etiquetas sirve al fijar la fila primero. El margen uniforme del §1.3 y el problema #688 siguen abiertos.
