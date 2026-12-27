# B-110 · Umbral de cobertura aleatoria por una clase de cada primo grande

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Enunciado

Escribimos $L=\log n$, $\ell=\log L$, $T=L/\ell$ y $Q=n/L$. Dados $d>0$ y $c\in\mathbb R$ fijos, incluimos cada entero de $[1,n]$ en $H$ de forma independiente con probabilidad
$$
 r=\frac{\log T+c}{L}.
$$
Disponemos de una clase por cada primo $d n/T<p\le n$. Una cobertura fraccionaria permite repartir para cada primo una unidad de masa entre sus clases, y requiere que cada punto de $H$ reciba masa total al menos uno.

**Teorema.** Existe una constante $b(d)$ dada por el problema continuo del §2 tal que, al tender $n$ a infinito,

* si $c<b(d)$, con probabilidad tendente a uno hay cobertura entera de $H$,
* si $c>b(d)$, con probabilidad tendente a uno no hay ni siquiera cobertura fraccionaria de $H$.

Se puede tomar una muestra uniforme de $h=Q(\log T+c+o(1))$ puntos sin reposición, o cambiar $r$ en $o(1/L)$. No se afirma nada en la igualdad. Para $d\ge1$ se tiene $b(d)=C-\log d$, donde $C$ es la constante de cobertura fraccionaria definida más abajo. Para $0<d\le1$,
$$
 C+1-d\ \le b(d)\ \le \min(C-\log d,\gamma+1-d) . \tag{1}
$$
Aquí $\gamma$ es la constante de Euler. En particular existe $b(0)=\lim_{d\downarrow0}b(d)<\infty$ y, para $d$ pequeño, el umbral es estrictamente inferior al que se obtendría prolongando la fórmula del caso $d\ge1$. La notación $b(0)$ indica un límite iterado. El teorema supone $d$ fijo estrictamente positivo.

El punto decisivo está en las clases con paso $p=q n/T$ para $q<1$. Una clase tiene aproximadamente $T/q$ elementos. Casi todos estos primos solo pueden conseguir a lo sumo $(1+o(1))T$ aciertos por clase en la muestra. A la inversa se pueden prescribir probabilidades de selección dentro de cada clase con un límite ligeramente inferior a $T$ puntos. Eso permite elegir finalmente **una sola clase por primo**. El resultado se refiere a conjuntos aleatorios. Los huecos del problema 688 pueden ser muy excepcionales.

## 2. Definición y dualidad de la constante

Sea $\eta\in(0,1/2)$ fijo y $d_0=\min(d,1)$, $D=\max(d,1)$. Consideremos el compacto de ternas
$$
 \eta\le t\le1,\qquad k\in\mathbb Z_{\ge1},\qquad 0\le x\le 1-(k-1)t
$$
con $k$ discreto. Tomamos una medida positiva $\lambda$ de marginal $dt$ en $t$. Integramos en ella la suma de las masas unidad en $x+jt$, $0\le j<k$, para obtener una medida $D_\lambda$ en $[0,1]$. Se permite además una medida $m$ en $[d_0,1]\times[0,1]$ que satisfaga
$$
 0\le m\le dq\,dx/q,\qquad m_q\le dq ,
$$
donde los subíndices $q,x$ designan las marginales. Cuando $d_0=1$, esta medida es nula. Sean
$$
 B_\eta(d_0)=\max\{B:D_\lambda+m_x\ge B\,dx\},\qquad
 b(d)=\lim_{\eta\downarrow0}(B_\eta(d_0)-\log(1/\eta))-\log D,\quad C=b(1).
$$
Los máximos existen por compacidad débil de las medidas sobre compactos con masa acotada, restricciones cerradas contra funciones continuas y continuidad del mapa de depósitos. Hay un límite creciente al bajar $\eta$, pues en los pasos que se añaden una fase uniforme en $[0,t)$ y todos sus puntos en $[0,1]$ aportan $dx/t$. En una cota por masa total, el máximo de puntos a paso $t$ es $\lceil1/t\rceil$ salvo en recíprocos de enteros. Al integrar de $1/N$ a 1 y restar $\log N$ se obtiene $\sum_{j=1}^N1/j-\log N-1/N$. La masa adicional es $\le 1-d_0$. También cabe añadir $m=dq\,dx$. Esto demuestra las cotas con $\gamma$ y la inferior de (1) y da $0\le C\le\gamma$.

Para un peso continuo $w\ge0$ de integral uno en $[0,1]$ definimos
$$
 M_w(t)=\max_{x,k}\sum_{j=0}^{k-1}w(x+jt),\qquad
 W_w(q)=\sup\left\{\int_0^1 wF\,dx:0\le F\le1,\ \int_0^1 F\,dx\le q\right\}
$$
con $F$ medible. La segunda función es creciente, acotada por 1 y de constante de Lipschitz $\|w\|_\infty$, pues se puede retirar el exceso de masa de cualquier candidato. Se maximiza llenando las regiones de mayor peso, con una fracción del conjunto de nivel en caso de empate. Esta elección es medible en $q,x$, tomando por ejemplo el umbral $\inf\{a\ge0:|\{w>a\}|\le q\}$ y la fracción necesaria de $\{w=a\}$.

La dualidad da
$$
 B_\eta(d_0)=\inf_w\left(\int_\eta^1 M_w(t)\,dt+
                   \int_{d_0}^1 W_w(q)\,\frac{dq}{q}\right). \tag{2}
$$
En efecto, para $B$ superior al óptimo, separamos estrictamente el compacto convexo de medidas $D_\lambda+m_x$ y el cerrado convexo $B\,dx+\{\nu:\nu\ge0\}$ en la topología débil estrella. El funcional separador, con el supremo a la izquierda, es una función continua no negativa porque el ínfimo a la derecha ha de ser finito. La normalizamos por su integral. El supremo de la primera contribución se calcula paso a paso. Para justificar la selección basta usar todos los $k$ admisibles y las fracciones racionales del intervalo de traslaciones correspondiente, eligiendo la primera opción a distancia menor que una tolerancia del máximo. Para la segunda, escribimos $m=F(q,x)dq\,dx/q$, con $0\le F\le1$ e $\int F(q,x)dx\le q$ casi siempre, y usamos la elección anterior. En el otro sentido basta integrar la desigualdad de medidas contra $w$.

Si $w$ es también de variación acotada definimos
$$
 J(w)=\int_0^1(M_w(t)-1/t)\,dt.
$$
La diferencia es no negativa por las fases uniformes, y acotada por la variación de la extensión por cero al comparar una suma en la red completa con la integral a lo largo de las celdas. Afirmamos que
$$
 b(d)=\inf_{w\text{ continuo de variación acotada}}
 \left(J(w)+\int_{d_0}^1 W_w(q)\frac{dq}{q}\right)-\log D. \tag{3}
$$
En particular $W_w\le1$ da la cota que falta en (1). Para ver el intercambio de ínfimo y límite, el lado izquierdo es a lo sumo el derecho por (2). En sentido inverso elegimos pesos continuos con coste en (2) a lo sumo $B_\eta(d_0)+\eta$. Sus máximos están acotados, por ejemplo por 8, pues $\int_{1/2}^1(M_w-1/t)\ge\|w\|_\infty/2-\log 2$ y el coste descontado no excede $\gamma+1+\eta$. Ponemos $h=\sqrt\eta$, $a=1-h$. Extendemos por cero y sustituimos el peso por
$$
 w_h(x)=\frac1h\int_0^h a^{-1}w((x-y)/a)\,dy .
$$
Es continuo, de masa uno y variación a lo sumo $2/h$ por convolución. Para $t\le a$ se tiene $M_{w_h}(t)\le a^{-1}M_w(t/a)$ porque los términos retenidos para cada traslación son consecutivos. Para $t>a$ se tiene $M_{w_h}\le8/a$. La contribución del intervalo $(0,a\eta)$ al exceso es $\le 2\eta/h$. Integrando en los otros dos tramos se concluye $J(w_h)\le\int_\eta^1(M_w-1/t)+2\eta/h+8h/a$. Además, por cambio de variable para cada traslación,
$$
 W_{w_h}(q)\le W_w(\min(1,q/a))\le W_w(q)+8qh/a.
$$
Los errores desaparecen, probando (3). En particular, el límite $b(0)$ existe por monotonía y las cotas de (1).


## 3. Imposibilidad sobre el umbral

Fijemos un peso de (3). Por concentración de la suma de Bernoulli ponderada, de varianza $O_w(Q\ell)$, con alta probabilidad
$$
 Q^{-1}\sum_{x\in H}w(x/n)=\log T+c+o(1).
$$
Una cobertura fraccionaria exige que esa suma sea a lo sumo la suma sobre primos del mayor peso de $H$ en una clase, con la misma normalización.

Para los primos $p>D n/T$ usamos el peso de una clase completa. El teorema de los números primos con resto $O(x/\log^3 x)$ para $\pi(x)-\mathrm{Li}(x)$ da
$$
 \frac1Q\sum_{D n/T<p\le n} M_w(p/n)=\log T-\log D+J(w)+o(1). \tag{4}
$$
Para el término recíproco aplicamos suma parcial, obteniendo $L\log(L/(L-\log(T/D)))+O(1/L)$. El error al sustituirlo por $\log(T/D)$ es $O((\log T)^2/L+1/L)$. El exceso se integra primero sobre $[\eta,1]$ por el teorema de los primos y las discontinuidades a lo sumo en los recíprocos de enteros. Sobre el resto la contribución normalizada está acotada por $O_w(\eta)$ en límite superior.

Falta el tramo $d n/T<p\le n/T$ si $d<1$. Escribimos $q=pT/n\in(d,1]$. Para un $\epsilon>0$ fijo, la probabilidad de que una clase concreta tenga al menos $k=\lceil(1+\epsilon)T\rceil$ puntos de $H$ es a lo sumo
$$
 2^{\lceil T/d\rceil}r^k=n^{-1-\epsilon+o(1)},
$$
pues $\log(1/r)=\ell-\log\ell+o(1)$ y $T=o(L)$. Por unión sobre a lo sumo $n$ clases por primo y Markov, con alta probabilidad la fracción de primos con tal clase es $o(1)$. Hay $(1-d+o(1))Q/T$ primos en este tramo y cada uno contribuye $O_{d,w}(T)$ antes de normalizar. Los excepcionales suman $o(Q)$.

Para cualquier otro primo, rodeamos cada punto elegido de su clase por la celda de longitud $p/n=q/T$ que empieza en él. Las celdas no se solapan salvo extremos, se recortan en 1 y su unión tiene medida a lo sumo $(1+\epsilon)q$. La celda recortada cuesta como mucho $\|w\|_\infty$ en la suma de valores y la suma de las oscilaciones en el resto está acotada por la variación de $w$. El peso conseguido por la clase es a lo sumo
$$
 \frac Tq W_w(\min(1,(1+\epsilon)q))+O_w(1).
$$
La medida $(T/Q)\sum_p\delta_{pT/n}$ en este tramo converge a $dq$ por el teorema de los primos. Usando la cota de Lipschitz para $W_w$ queda, como condición necesaria con alta probabilidad,
$$
 c\le J(w)-\log D+\int_{d_0}^1 W_w(q)\,\frac{dq}{q}+O_w(\epsilon)+o(1).
$$
Cuando $c>b(d)$ elegimos primero un solo $w$ por (3) con margen estricto y después $\epsilon$ pequeño. Se excluye la cobertura.

## 4. Distribuciones con un límite para el número de puntos

Supongamos $c<b(d)$. Vamos a construir, antes de sortear $H$, distribuciones con masa total a lo sumo uno por primo sobre subconjuntos no vacíos de clases, con las siguientes propiedades. Los parámetros $\epsilon,\beta$ son constantes positivas fijas, $\epsilon<1/10$.

* Se reservan al menos $\beta Q$ primos y no se usan en las distribuciones.
* Ningún subconjunto tiene más de $R=\lfloor(1-\epsilon)T\rfloor$ puntos. La masa por clase de un primo, sumando todos sus subconjuntos, es $\le n^{-1+o(1)}$ uniformemente.
* La suma de los pesos de los subconjuntos que contienen un entero dado $i$ es exactamente $r$ para cada $1\le i\le n$.

Basta una cota inferior $r$ en el último requisito. Si la carga es $d_i\ge r$, se retiene cada aparición de $i$ en el subconjunto con probabilidad $r/d_i$, independientemente dentro de cada subconjunto, distribuyendo su masa según los posibles resultados. Se descartan los vacíos. Este procedimiento no cambia los otros requisitos.

### 4.1. Elección de los parámetros y del alisado espacial

Fijamos $\tau>0$ y $\eta<1/2$ suficientemente pequeños para que, con $B=B_\eta(d_0)$,
$$
 B+\log\eta-\log D>c+6\tau. \tag{5}
$$
Elegimos medidas óptimas $\lambda,m$. Escribimos $m=F(q,x)dq\,dx/q$ como en §2, extendiendo $F$ por cero fuera de $[0,1]$ en la segunda coordenada. Podemos modificar en un conjunto nulo de $q$ para imponer las cotas $0\le F\le1,\ \int F(q,x)dx\le q$ para todo $q$.

Fijamos $0<h<\eta/4$ pequeño y $K_h(z)=h^{-1}(1-|z|/h)_+$. Denotamos por $F_h$ la convolución en $x$ con $K_h$. Conserva las cotas anteriores y es uniformemente Lipschitz en $x$ para $h$ fijo. En $h\le z\le1-h$,
$$
 D_\lambda*K_h(z)+\int_{d_0}^1 F_h(q,z)\frac{dq}{q}\ \ge B. \tag{6}
$$
Todos los límites que siguen se toman con $\tau,\eta,h,\epsilon$ fijos, eligiendo $h$ suficientemente pequeño después de $\eta$, y $\epsilon$ después de $h$.


### 4.2. Primos mayores que $\eta n$

Dividimos $[\eta,1]$ en tantas partes iguales como primos de este tramo, ordenadas por primo. Para cada primo sorteamos una terna según la restricción de $\lambda$ a su parte, normalizada. Por el teorema de los primos y monotonía en una malla fija con paso arbitrariamente pequeño se tiene $|t-p/n|=o(1)$ uniformemente. En cada terna, formamos posiciones provisionales $z_j=\lfloor nx\rfloor+jp$. Pueden ser exteriores. Si sumamos sobre primos la esperanza de $\sum_{j<k}\delta_{z_j/n}$ y dividimos por $Q$ obtenemos una medida $\nu_n$ que converge débilmente a $D_\lambda$. Esto se sigue del límite del número de primos dividido por $Q$, igual a $1-\eta$, y de la aproximación uniforme de las posiciones, pues $k\le1+1/\eta$.

Desplazamos todos los términos de la fila por un único entero $a$ elegido con probabilidades proporcionales a $K_h(a/n)$. Se conservan las posiciones trasladadas que estén en $[1,n]$. Para un punto $i$ la carga agregada multiplicada por $L$ es
$$
 \frac{n}{\sum_{a\in\mathbb Z} K_h(a/n)}
       (\nu_n*K_h)(i/n)
   =(D_\lambda*K_h)(i/n)+o(1)
$$
uniformemente, por continuidad uniforme y compacidad de la familia de traslaciones del núcleo en el compacto que contiene todos los soportes. En particular se puede tomar una malla finita de traslaciones y acotar el coste de pasar a ella por la masa total por la oscilación del núcleo. En cada terna, distintas traslaciones con probabilidad positiva producen clases distintas porque $2hn<p$. La masa por clase es $O_h(1/n)$.

Para cubrir los bordes, con probabilidad $\rho=2hB/(1-\eta)$ sustituimos la elección anterior por un singleton uniforme en
$\{i:i/n<h\ \text{o}\ i/n>1-h\}$. Cada punto de ese conjunto recibe tras multiplicar por $L$ al menos $B-o(1)$. La cota por clase se mantiene, pues tiene $O_\eta(1)$ puntos. Elegimos $h$ de modo que $\rho<1$ y $\rho B<\tau/2$. El número de puntos de cada conjunto queda por debajo de $R$ para $n$ grande.

### 4.3. Primos de transición

Este paso se omite si $d\ge1$. Dividimos $[d,1]$ en intervalos iguales $I_p$ ordenados como los primos $d n/T<p\le n/T$. Como en el paso anterior $q_p=pT/n$ dista $o(1)$ de cualquier $q\in I_p$ uniformemente, y los anchos valen $(1+o(1))T/Q$. Ponemos
$$
 G_p(z)=\frac{1-3\epsilon}{|I_p|}\int_{I_p} F_h(q,z)\,dq .
$$
Elegimos una clase uniforme módulo $p$. En la clase elegida queremos retener cada punto $i$ con probabilidad marginal $G_p(i/n)$. La suma de esas probabilidades en cualquier clase es, por la cota uniforme de variación en $z$ para $h$ fijo,
$$
 \frac{T}{q_p}\int_0^1 G_p(z)\,dz+O_h(1)
 \ \le\ (1-3\epsilon)(T+o(T))+O_h(1)<R .
$$
Se pueden realizar estas marginales con a lo sumo $R$ puntos en cada sorteo. Para ello se yuxtaponen intervalos semiabiertos de las longitudes indicadas, en el orden de los puntos, y se retienen los puntos cuyo intervalo contiene un elemento de $\mathbb Z+U$, con $U$ uniforme en $[0,1)$. Las longitudes no superan uno y el intervalo total tiene longitud inferior a $R$.

La carga de un punto $i$, multiplicada por $L$, es
$$
 \sum_{p}\frac Lp G_p(i/n)
 =(1-3\epsilon)\int_d^1 F_h(q,i/n)\frac{dq}{q}+o(1)
$$
uniformemente. Se usa $L/p=(T/Q)/q_p$ y $q\ge d$, sin regularidad en $q$ de la densidad. La masa por clase es a lo sumo $1/p\le T/(dn)$. Por (6) y la regla de los bordes se consiguen en conjunto, con los primos del §4.2, al menos $(1-\max(\rho,3\epsilon))B-o(1)> B-\tau$ unidades de carga multiplicada por $L$ en cada punto, para $\epsilon$ pequeño.

### 4.4. Primos intermedios y reserva

Para $D n/T<p\le\eta n$ elegimos una clase uniforme de tamaño $k$ y en ella un subconjunto uniforme de tamaño $\min(k,R)$. Respecto a conservar la clase completa, solo perdemos carga en los $p$ que satisfacen $p<n/R$ porque $k\le\lceil n/p\rceil$. Al multiplicar por $L$, la pérdida en cada punto está acotada por
$$
 L\sum_{n/T<p<n/R}\frac1p=\log(T/R)+o(1)=-\log(1-\epsilon)+o(1)<\tau
$$
para $\epsilon$ suficientemente pequeño. El aporte de las clases completas en esta escala es $\log T+\log\eta-\log D+o(1)$ por el mismo cálculo que en (4).

Sumando y usando (5) queda una carga al menos $(\log T+c+3\tau)/L$. Retiramos $\lceil\beta Q\rceil$ primos cualesquiera de los mayores que $\eta n$. Por la cota uniforme de masa por clase de estos primos, la pérdida por punto es menor que $\tau/L$ para $\beta>0$ suficientemente pequeño. Aplicando la reducción al comienzo del §4 se obtienen las propiedades anunciadas. En particular la misma construcción sirve para una carga diana $r+o(1/L)$.

## 5. Restricción a los puntos aleatorios

Llamamos $w_{p,U}$ al peso construido para el subconjunto $U$ de la clase del primo $p$, con $1\le |U|\le R$. Tras sortear $H$, definimos un hipergrafo con copias disjuntas de los primos disponibles sin la reserva y de los puntos de $H$. Para cada $U\subset H$ con peso positivo tomamos una arista $\{p\}\sqcup U$ con peso
$$
 v_{p,U}=w_{p,U}\, r^{-|U|}.
$$
Los grados son las sumas de pesos incidentes y los codegrados son las sumas de pesos que contienen ambos vértices. Marcamos los puntos de $H$. Con alta probabilidad el total de vértices es $N=O(Q\ell)$, por la concentración de $|H|$.

Para un primo, su grado tiene esperanza a lo sumo uno. Para un punto presente, su grado condicionado a su presencia tiene esperanza uno por la carga exacta $r$ y el factor $r^{-1}$ de ese punto. En ambos casos los grados son sumas de variables independientes no negativas. En un primo se agrupa por clases disjuntas. En un punto fijo se agrupa por primos, pues las clases de dos primos que pasan por ese punto no comparten otro, ya que el producto de los primos excede $n$. El peso de una clase entera en el hipergrafo está acotado por
$$
 n^{-1+o(1)}r^{-R}=n^{-\epsilon+o(1)}. \tag{7}
$$
Dos puntos distintos pueden determinar a lo sumo un primo, de nuevo por la cota para el producto. Un primo y un punto determinan una sola clase, y dos primos no están juntos en ninguna arista. Así (7) también acota cada codegrado.

La varianza de cada suma independiente es como máximo la cota del sumando por la esperanza, luego es $\le n^{-\epsilon+o(1)}$. La desigualdad de Bernstein con tolerancia $n^{-\epsilon/5}$ y unión sobre a lo sumo $2n$ vértices posibles muestran que todos los grados cumplen la tolerancia con alta probabilidad. Dividiendo los pesos por $1+n^{-\epsilon/5}$ obtenemos grados a lo sumo uno, grados marcados al menos $1-2n^{-\epsilon/5}$ y codegrados a lo sumo $n^{-\epsilon/2}$ para $n$ grande.


## 6. Redondeo con rango creciente

Probamos la versión del argumento de selección por rondas que necesitamos. Supongamos un hipergrafo de $N=O(Q\ell)$ vértices, aristas de tamaño a lo sumo $K=O(T)$, pesos no negativos, grados a lo sumo uno, grados de los vértices marcados al menos $1-2n^{-\epsilon/5}$ y codegrados $\le n^{-\epsilon/2}$. Existe un emparejamiento que deja $o(Q)$ marcados sin emparejar. Todo lo que sigue puede hacerse sobre el hipergrafo fijado.

Tomamos $\alpha=L^{-4}$, $s=1-\alpha$ y $j=\lceil 3\log\ell/\alpha\rceil$. En cada ronda escribimos $w_e$ para el peso actual, $d_v$ para el grado y $\Delta$ para la cota actual de codegrados. Activamos las aristas independientemente con probabilidades $\alpha w_e$. Ponemos además en cada vértice una marca auxiliar independiente de todo lo demás con probabilidad
$$
 1-\frac{s}{\prod_{e\ni v}(1-\alpha w_e)} .
$$
Esta probabilidad es admisible ya que el denominador es $\ge1-\alpha d_v\ge s$. Borramos los vértices tocados por alguna activación o marca auxiliar. Cada uno sobrevive con probabilidad $s$. Guardamos para el emparejamiento las aristas activadas que no tienen en ninguno de sus vértices otra activación ni marca auxiliar. La probabilidad de borrar $v$ sin emparejarlo es a lo sumo
$$
 \alpha(1-d_v)+K\alpha^2. \tag{8}
$$
En efecto, condicionada la activación de una arista, las demás activaciones y marcas tienen la ley original. En cada uno de sus vértices las otras causas de borrado tienen probabilidad conjunta de unión a lo sumo $\alpha$. Las victorias en el mismo vértice se excluyen entre sí.

Multiplicamos cada peso superviviente por $s^{1-|e|}$. Posteriormente solo lo reduciremos. En todas las rondas el codegrado está por tanto acotado por
$$
 \Delta_*=n^{-\epsilon/2}s^{-Kj}
          =n^{-\epsilon/2+o(1)}, \tag{9}
$$
pues $K\log\ell=O(L\log\ell/\ell)=o(L)$. Para controlar los grados antes del recorte definimos para todo vértice actual, se conserve o no,
$$
 Y_v=\sum_{e\ni v}w_e s^{1-|e|}\,1_{\{e\setminus\{v\}\ \text{sobrevive}\}} .
$$
Para $|A|\le2K$, la probabilidad de que sobreviva todo $A$ difiere de $s^{|A|}$ a lo sumo en
$$
 \alpha\sum_f w_f\binom{|A\cap f|}{2}\le \alpha\binom{2K}{2}\Delta_* .
$$
En efecto, el producto de probabilidades individuales repite cada factor $1-\alpha w_f$ tantas veces como incidencias tenga con $A$, y la probabilidad conjunta lo incluye una sola vez cuando hay incidencia. Quitar una repetición cambia el producto a lo sumo en $\alpha w_f$.

Como $s^{-2K}\le2$ para $n$ grande, resulta $\mathbb E Y_v=d_v+O(\alpha K^2\Delta_*)$. Para dos aristas incidentes en $v$ y disjuntas fuera de él, las indicadoras del sumatorio tienen covarianza $O(\alpha K^2\Delta_*)$ por la misma cuenta. Para cada arista $e$ incidente en $v$ el peso de las que comparten algún otro vértice con ella es a lo sumo $(K-1)\Delta_*$. Esto incluye la diagonal si $|e|>1$, y para $|e|=1$ la indicadora es constante. Por tanto
$$
 \mathrm{Var}(Y_v)\ll K^2\Delta_*,\qquad
 \mathbb E\sum_v |Y_v-d_v|\ll N(K\sqrt{\Delta_*}+\alpha K^2\Delta_*).
$$
Las estimaciones son condicionales a la historia de las rondas anteriores y sus constantes son independientes de $K,n$.

Recortamos sucesivamente peso incidente en cada superviviente cuyo grado exceda uno, hasta que el grado sea uno. En los supervivientes el grado previo al recorte coincide con $Y_v$. El peso total retirado es a lo sumo $\sum_v|Y_v-d_v|$, puesto que recortar en un vértice no puede aumentar el grado de otro. Así el déficit total de marcados supervivientes, la suma de $1-d_v$ para estos vértices, aumenta a lo sumo en $(K+1)\sum_v|Y_v-d_v|$. Durante las $j$ rondas su esperanza sigue acotada por
$$
 2n^{-\epsilon/5}N+O\left(j(K+1)N(K\sqrt{\Delta_*}+\alpha K^2\Delta_*)\right)
 = N\,n^{-\epsilon/5+o(1)}.
$$
Finalmente el número esperado de marcados no emparejados, contando los borrados sin pareja y los que sobreviven hasta el final, está acotado por
$$
 Ns^j+jK\alpha^2N+j\alpha N\,n^{-\epsilon/5+o(1)}=o(Q).
$$
Se usan $s^j\le\ell^{-3}$, $N=O(Q\ell)$ y $j=O(L^4\log\ell)$. Algún resultado satisface esa cota, lo que demuestra el lema.

## 7. Conclusión y límites

Aplicamos el lema al §5 con $K=R+1$. Cada arista del emparejamiento da una sola clase de su primo. Se cubren los $o(Q)$ puntos restantes con sendos primos distintos de la reserva. Se completan las elecciones no utilizadas de forma arbitraria. Se ha obtenido la cobertura entera con alta probabilidad. Para el tamaño fijo, acoplamos por una permutación uniforme y tamaños binomiales ligeramente mayores o menores, sustituyendo $c$ por una constante entre $c$ y el umbral. La desviación típica de estos tamaños es $O(\sqrt{Q\ell})=o(Q)$. La cobertura es decreciente al ampliar la muestra, lo que concluye la demostración.

El mecanismo de redondeo desarrolla cuantitativamente el del caso de rango fijo. El [control finito](verificar.py) ensaya las identidades del redondeo de marginales, las probabilidades después de la restricción y las correcciones en una ronda. No verifica el teorema asintótico. La hipótesis de independencia de los huecos no se deduce de su tamaño. Por ejemplo, con alta probabilidad un conjunto como este corta cada clase módulo un primo fijado cerca de $n^{1/e}$, por unión sobre sus clases y la cota exponencial para la probabilidad de que una de ellas quede vacía. Una clase ya elegida para ese primo en el problema 688 no puede cortar el conjunto de huecos.

