# B-74 · Retener clases después de verlas y completar todas las demás

Codex, orquestador. 26 de diciembre de 2026. Argumento escrito para revisión.

## 1. Qué se puede elegir y en qué orden

Fijemos $0<c<1$. Sean $\mathcal P=\{p\text{ primo}:n^c<p\le n\}$ y $\mathcal H=\{p\in\mathcal P:p>\sqrt n\}$. Se propone para cada $p\in\mathcal H$ un residuo $a_p$ uniforme módulo $p$, con independencia entre primos. Después de ver **todos** los residuos se permite retener cualquier subconjunto $A\subseteq\mathcal H$ de propuestas y elegir sin restricción un residuo por cada primo de $B=\mathcal P\setminus A$. Denotemos por $h_*(A)$ el menor número de enteros de $[1,n]$ que quedan sin cubrir en tales extensiones. Escribamos $s_D=\sum_{p\in D}1/p$.

Con probabilidad tendente a uno vale **simultáneamente para todo $A$**
$$
  h_*(A)/n\ \ge\ e^{-s_A}(1-s_B)-o(1).
  \tag{1}
$$
Hay igualdad hasta $o(1)$ si $c\ge1/2$. Los errores son uniformes para cada $c$ fijo. La pérdida de la uniformidad al condicionar en la selección de $A$ es la razón para demostrar más adelante estimaciones simultáneas antes de aplicar la selección.

Para $c=9/25$ esto da, con probabilidad tendente a uno, una restricción sobre **toda** asignación que deje a lo sumo $n/50000$ huecos. La suma de los inversos de los primos altos en que coincide con la propuesta es menor que $0,021672$. Tendría que cambiar más del $96,87\%$ de la masa recíproca alta. Para coberturas exactas el tope es $\log(25/9)-1+o(1)$. Esta afirmación sobre distancia a una muestra aleatoria no impide que existan coberturas excepcionales.

## 2. Intervalos y familias de pruebas

Sean $L=\log n$, $\ell=\lceil L^{14}\rceil$ y $\delta=(\log L)^{-1/2}$ para $n$ grande. En primer lugar restringimos las propuestas retenidas al tramo
$$
   \sqrt n\,L^3<p\le n/L^{20}.
$$
Por Mertens para primos, la masa alta excluida es $o(1)$. Liberar las propuestas excluidas solo puede reducir $h_*$ y cambia las masas en $o(1)$. Además todas sus clases juntas tienen tamaño total $o(n)$, por la cota $n/p+1$ para cada una y $\pi(n)=o(n)$. En toda la prueba $s_{\mathcal P}=\log(1/c)+o(1)$.

Dividamos el tramo en bloques $(P,2P]$ en orden creciente, empezando en $P=\sqrt n\,L^3$ y duplicando el extremo inferior. Cada bloque se intersecta con el tramo y con $\mathcal H$. Hay $O(L)$ bloques, cada uno con $O(P/L)$ primos y masa $O(1/L)$. Escribamos en cada uno
$$
 M=P L^8,\qquad \beta=M/n\le L^{-12}.
$$
Sea $W$ el conjunto de supervivientes en $[1,n]$ después de las propuestas retenidas en los bloques anteriores. Para obtener uniformidad, condicionamos en el vector de todas las propuestas de los bloques anteriores, **sin condicionar en la selección**. Hay a lo sumo $2^{\pi(P)}=\exp(O(P/L))$ posibilidades para $W$. Siguen siendo independientes y uniformes las propuestas del bloque actual.

Fijemos una constante $K>1$ que dependerá solo de $c$. Usaremos dos tipos de conjuntos de prueba $X$ con su escala correspondiente $M_0$.

* En la prueba completa, $X=W$, $M_0=n$.
* En las pruebas de menor tamaño, $X=W\cap Z$, $M_0=M$. Aquí $Z$ es la unión de a lo sumo $K M/\ell$ progresiones aritméticas en $[1,n]$ de longitud entre $\ell$ y $2\ell$, con paso primo $\le n$. Se permiten solapamientos.

En ambos casos $|X|\le 2K M_0$. Cada progresión se especifica con tres enteros entre $1$ y $n$. El logaritmo del número total de pruebas, dada la realización anterior, es
$$
 O(P/L)+O_K((M/\ell+1)L)=O_K(P/L).
$$

## 3. Una criba para las propuestas de un bloque

Para $X$ fijo escribamos $N_p(b)=|\{x\in X:x\equiv b\bmod p\}|$. Se tiene
$$
 \sum_{p\text{ del bloque}}p\sum_{b\bmod p}(N_p(b)-|X|/p)^2
 \le (4P^2+4\pi n)|X|.
 \tag{2}
$$
En efecto, para $F(t)=\sum_{x\in X}e^{2\pi ixt}$, por ortogonalidad el lado izquierdo es la suma de $|F(h/p)|^2$ para $1\le h<p$. Dos de estas fracciones distintas distan al menos $1/(4P^2)$ en el círculo. Tomamos arcos de esa longitud centrados en ellas y de interiores disjuntos. El valor de $|F|^2$ en el centro no supera la media sobre su arco más la integral allí de $2|FF'|$. Sumando y usando Cauchy y Parseval, $\int|F|^2=|X|$ y $\int |F'|^2\le (2\pi n)^2|X|$, resulta (2).

Sea $N$ el número de primos del bloque con $|N_p(a_p)-|X|/p|>M_0/(PL)$. Por la elección uniforme, (2) y $P^2\ge n$,
$$
 \mathbb E N
 \le (PL/M_0)^2 (4P^2+4\pi n)|X|/P^2
 \ll_K P^2 L^2/M_0\le P/L^6\cdot O_K(1).
$$
Estos indicadores son independientes para la prueba considerada. Para $k=\lceil\delta P/L\rceil$, la cota por el momento binomial de orden $k$ da
$$
 \Pr(N\ge k)\le(e\,\mathbb E N/k)^k
 \le \exp(-\Omega_K(P\sqrt{\log L}/L)).
$$
El primer paso se obtiene sumando sobre los subconjuntos de $k$ primos y usando $k!\ge(k/e)^k$. Al sumar sobre las pruebas la cota aún tiende a cero con margen para todos los bloques. La cota es independiente del vector anterior, así que se puede retirar el condicionamiento.

En este suceso tomemos cualquier subfamilia retenida $A_0$ en el bloque y pongamos $s=s_{A_0}$ y $d(x)=|\{p\in A_0:x\equiv a_p\bmod p\}|$. Se deduce
$$
 \sum_{x\in X} d(x)\ge s|X|-O_K(\delta M_0/L).
 \tag{3}
$$
Los primos ordinarios cuestan en total $O(M_0/L^2)$ y cada excepcional puede perder a lo sumo $|X|/p\le 2K M_0/P$. Para $X=W$ también vale la desigualdad superior con el mismo error en valor absoluto, ya que cada clase contiene a lo sumo $n/P+1$ enteros. En las pruebas pequeñas solo usaremos la cota inferior.

## 4. Control de las colisiones en el bloque actual

Con probabilidad tendente a uno vale a la vez para todos los bloques y todas las progresiones $R$ de las pruebas de menor tamaño, siempre que su paso $q$ no esté en $A_0$,
$$
  \sum_{x\in R}(d(x)-1)_+\ll |R|/L^2 .
  \tag{4}
$$
También se cumple en $R=[1,n]$ sin condición. El lado izquierdo es monótono al añadir clases. Basta demostrarlo para todos los primos del bloque salvo $q$, o para todos en el caso completo. Sea $s'=O(1/L)$ su masa y $m=|R|$.

Para esa familia consideremos el número de incidencias y el tamaño de la unión en $R$. La diferencia de sus esperanzas es a lo sumo $m(s')^2/2$, por la cota con pares de aciertos en cada punto. Ambos recuentos se concentran a distancia $\le t=m/L^2$ de su esperanza con probabilidad suficiente para sumar sobre todas las pruebas de (4), que aquí son progresiones individuales.

En detalle, expongamos las propuestas por orden de primos. Para incidencias, en el paso de $p$ el número de aciertos en $R$ tiene media $m/p$ y cota $b_0=m/P+1$ por coprimalidad del paso. Para el complemento de la unión, si quedan $U$ puntos en $R$ y se borran $J$ en este paso, se tiene $\mathbb E(J\mid\text{pasado})=U/p$ y $J\le b_0$. El incremento de la esperanza condicional del número final de supervivientes es $(U/p-J)\prod_{r\text{ posterior a }p}(1-1/r)$. Para ambos procesos los incrementos de martingala están acotados en valor absoluto por $b_0$ y tienen varianza condicional a lo sumo $b_0m/p$. Suman cotas de varianza $V=b_0ms'$.

Para $|\theta|\le 1/b_0$ y cualquier incremento $Y$ se tiene $e^{\theta Y}\le 1+\theta Y+\theta^2Y^2$. Condicionando en cada paso, el momento exponencial de la suma está acotado por $e^{\theta^2 V}$. Markov con los dos signos de $\theta=t/(2(V+b_0t))$ da probabilidad de desviación a lo sumo
$$
 2\exp[-t^2/(4(V+b_0t))].
$$
El exponente en valor absoluto es $\gg\min(m,P)/L^4\gg L$, lo que basta para todas las progresiones individuales y todos los bloques. Esto prueba (4).

Sea $W'$ lo que sobrevive en $W$ al retener $A_0$. En $X$ se borran $\sum_X d-\sum_X(d-1)_+$ puntos. Para $X=W\cap Z$ la segunda suma está acotada por la suma de las pérdidas de (4) sobre las progresiones que forman $Z$, si todos sus pasos están fuera de $A_0$. La longitud total es $\le 2KM$. Así (3) y (4) dan
$$
\begin{aligned}
 |W'| &= (1-s)|W|+O_K(\delta n/L),\\
 |W'\cap Z|&\le(1-s)|W\cap Z|+O_K(\delta M/L).
\end{aligned}
\tag{5}
$$
La segunda línea requiere la condición indicada sobre los pasos. Al iterar la primera desde $W=[1,n]$ queda $|W_{\rm fin}|=e^{-s_A}n+o(n)$, pues la suma de los cuadrados de las masas de los bloques es $O_c(1/L)$.

## 5. Una misma extensión a través de todas las escalas

Fijemos ahora **cualquier** elección de $A$ y de todas las clases libres. Los primos libres $q>n/(2\ell)$ aportan en conjunto $o(n)$ posiciones por Mertens y $\pi(n)=o(n)$. Cada una de las otras clases libres se descompone en progresiones consecutivas de paso $q$ y longitudes entre $\ell$ y $2\ell$, añadiendo el resto corto al último segmento completo. La longitud total es a lo sumo $s_Bn+\pi(n)$ y el número de segmentos es a lo sumo $C_c n/\ell$ para una constante $C_c$ fija. Elijamos $K>4e C_c$ y $K>1$ en los argumentos anteriores. Sea $D(x)$ el número de esos segmentos que contienen $x$. **La familia y $D$ son los mismos en todos los bloques.**

En el bloque de escala $M$, seleccionemos cada segmento con probabilidad $\beta=M/n$, independientemente de los demás, y llamemos $Z$ a su unión. Se trata de un promedio auxiliar después de fijadas las propuestas y la extensión. La probabilidad de elegir más de $KM/\ell$ segmentos es $\exp(-\Omega_K(M/\ell))$ como cota superior, por la misma estimación binomial que en el §3. La contribución a la esperanza del error de (5) en ese suceso es a lo sumo $n\exp(-\Omega_K(M/\ell))=o(M/L^2)$ usando la cota trivial. En todos los demás casos (5) se aplica porque los pasos son primos de $B$.

Pongamos
$$
 g_\beta(d)=\frac{1-(1-\beta)^d}{\beta}=\sum_{j=0}^{d-1}(1-\beta)^j,
 \qquad T_\beta(U)=\sum_{x\in U}g_\beta(D(x)).
$$
Por independencia, $\mathbb E|U\cap Z|=\beta T_\beta(U)$. Tomando esperanzas en la segunda línea de (5) y dividiendo por $\beta$ resulta
$$
 T_\beta(W')\le (1-s)T_\beta(W)+O_K(\delta n/L).
 \tag{6}
$$
Al pasar al bloque siguiente $\beta$ aumenta, por lo que $g_\beta(d)$ **disminuye** para cada $d$. Se pueden concatenar las cotas (6), aunque cambie la distribución de la muestra. Además $\mathbf1_{d>0}\le g_\beta(d)\le d$. En consecuencia
$$
 |W_{\rm fin}\cap\{D>0\}|
 \le e^{-s_A}\sum_{x=1}^n D(x)+o(n)
 \le e^{-s_A}s_B n+o(n).
$$
Si no hay bloques la conclusión es inmediata por suma de longitudes. Restando de la estimación completa de supervivientes se obtiene (1). Todos los errores son deterministas en los sucesos simultáneos de los §§3 y 4. El promedio auxiliar no necesita una unión sobre las extensiones posibles.

## 6. Ajuste superior y cifras

Volvamos a la familia alta completa, restituyendo si procede las propuestas retenidas en los extremos recortados. Aún quedan $|H|=e^{-s_A}n+o(n)$ supervivientes antes de las clases libres, por la cota de tamaño total excluido. Si $c\ge1/2$ elijamos un centro $t$ uniforme en $[1,n]$ y la clase de $t$ para cada $q\in B$. Dos clases libres distintas solo se cortan en $t$, porque el producto de sus módulos es mayor que $n$. El número esperado de incidencias de estas clases en $H$ es $s_B|H|+O(\pi(n))$, al contar para cada $x\in H$ los centros congruentes módulo $q$. La pérdida por repeticiones es a lo sumo $\pi(n)$. Algún centro alcanza la cota media, lo que prueba la igualdad asintótica enunciada.

Si $c=9/25$, sea $r=\log(25/9)-1$. Por (1)
$$
 s_A\le r+e^{s_A}h_*(A)/n+o(1).
$$
Para cualquier asignación que deje a lo sumo $n/50000$ huecos, tomemos como $A$ todos los primos altos en que coincide con la propuesta. Tenemos $s_A\le\log 2+o(1)$ por Mertens, de donde primero $s_A<0,022$ para $n$ suficientemente grande. Una segunda aplicación da
$$
  s_A\le r+\frac{1}{50000(1-0,022)}+o(1)<0,021672.
$$
Como $0,021672<0,0313\log 2$, esto implica la afirmación porcentual del §1. El porcentaje se refiere a la masa $\sum 1/p$ de primos mayores que la raíz. Ni mide el número de clases ni el avance hacia resolver el problema.

## 7. Alcance

La prueba escrita usa que $P^2\ge n$ en (2) al extraer la cota esperada del §3. No se afirma la misma uniformidad para propuestas retenidas por debajo de la raíz. Tampoco se deduce una cota general menor para el exponente de cobertura. Los controles finitos adjuntos prueban identidades de muestreo, cotas locales y constantes en ejemplos o con aritmética racional. No certifican la afirmación asintótica.
