# Predicción por encima de la raíz mediante fracciones de Kloosterman

Intervalos, ronda 3. Prueba escrita. Usamos el teorema 1 de S. Bettin y V. Chandee, [*Trilinear forms with Kloosterman fractions*, arXiv:1502.00769v1, p. 2](https://arxiv.org/abs/1502.00769v1), y la criba multiplicativa de [treinta.md](treinta.md). La conclusión concierne al caso de saturación de la capacidad, sin exigir que todas las clases de los grandes procedan de una familia de centros.

## 1. Restricciones

Consideremos una sucesión de cortes $c_n\to1/e$ con asignaciones que cubren $n-o(n)$ posiciones. El exceso $W$ es $o(n)$. Sean $P$ los primos admisibles hasta $\sqrt n$ y
$$Q=\{q\text{ primo}:\sqrt n<q\le n^{0.515}\}.$$
Sea $S\subset P$ cualquier semilla de masa $s=\sum_{p\in S}1/p$ separada de cero. Usamos las puntuaciones de [listas.md](listas.md), con $g_S=(d_S-1)_+$,
$$G_q(b)=\frac qn\sum_{1\le m\le n,\ m\equiv b\ (q)}g_S(m).$$

Elegimos cualquier conjunto $Z\subset [0,n]\cap\mathbb Z$ de a lo sumo $n^{0.00002}$ centros, incluso a posteriori. Para los primos de $Q$ omitimos en $G_q$ las posiciones de $Z$, y en la redundancia $g_T$ de (2) usamos cero en $Z$ y $(d_T-1)_+$ fuera. Si la semilla está contenida en los primos hasta $n^{0.47}$ se permite calcular las puntuaciones completas incluso para $Q$. Para cada $q\in Q$ consideramos todas las clases que son residuos de elementos de $Z$, **sin repetir** una clase si hay varios representantes. Dada cualquier sucesión $\epsilon_n\to0$ positiva, denotemos por $L_q$ las de puntuación al menos $s-\epsilon_n$. Entonces

$$\boxed{\sum_{q\in Q}\frac{|L_q|}{q}\le \log(1/0.4999)+o(1)<0.69335.} \tag{1}$$

Si $|Z|=n^{o(1)}$, se puede reemplazar la constante por $\log 2$. En ambas versiones es posible sumar al lado izquierdo el coste simultáneo de candidatos adicionales entre los pequeños, como se precisa en §4. La lista ya no paga el factor $q^2/n$ de la gran criba general, que crece hasta $n^{0.03}$ en esta franja.

Si $T\subseteq Q$ es **cualquier** familia cuyas clases realmente elegidas se explican por $Z$, y $t=\sum_{q\in T}1/q$, obtenemos además
$$\boxed{\frac1n\sum_m (g_T(m)-t g_S(m)/s)^2=o(1).} \tag{2}$$
En particular, las clases de esos módulos cumplen la condición de puntuación de (1) salvo en una familia de masa $o(1)$ para una elección suficientemente lenta de $\epsilon_n\to0$. Si se usan todos los primos de $Q$, la masa de los que ocupan uno de los 50 primeros lugares entre las opciones de $Z$ supera $0.0159$ para $n$ grande, pues $\log(1.03)-0.69335/51>0.0159$. El orden es por puntuación decreciente y con desempate arbitrario. La predicción es relativa a la familia $Z$ y no afirma que las clases de $Q$ deban poder explicarse por un conjunto de centros tan pequeño.

## 2. Intersecciones de dos grupos de primos grandes

Para $i,j\in Z$ distintos y subfamilias $Q_i,Q_j\subseteq Q$, contamos los aciertos simultáneos de las clases de $i$ y $j$ correspondientes a primos $p\in Q_i$, $q\in Q_j$ con $p\ne q$. Si $\psi\in C_c^\infty(\mathbb R)$ es fija y se da a cada entero $m$ peso $\psi(m/n)$, el recuento es

$$n\widehat\psi(0)\sum_{p\in Q_i,q\in Q_j,p\ne q}\frac1{pq}
+O_\psi(n^{1-0.0001}). \tag{3}$$

Usamos $e(x)=\exp(2\pi i x)$ y la transformada con signo negativo. El resto chino da $m=i+p t$ con $t\equiv(j-i)\overline p\pmod q$, donde la barra denota inverso. Poisson en la progresión de paso $pq$ da, además del término principal,

$$\sum_{h\ne0}\frac n{pq}\widehat\psi(hn/(pq)) e(hi/(pq))e(h(j-i)\overline p/q).$$

En bloques diádicos $p\asymp M,q\asymp N$ escribimos $M=n^x,N=n^y$ para sus extremos superiores, de modo que $1/2\le x,y\le0.515+O(1/\log n)$. Podemos usar $|h|\le n^{0.00001}MN/n$ salvo error total despreciable, por decaimiento rápido tomando un orden fijo suficientemente grande. Separamos ambos signos y subdividimos $|h|\asymp H$ en intervalos diádicos, admitiendo truncarlos mediante el coeficiente de $h$.

Para usar el teorema 1 de Bettin y Chandee retiramos el factor liso del producto mediante inversión de Mellin, a coste $O_\psi(n/(MN))$ en la integral de los valores absolutos de los coeficientes. En detalle, para $u=|h|MN/(Hpq)$ consideramos
$$u\,\widehat\psi(\pm unH/(MN))e(\pm uiH/(MN))\chi(u),$$
donde $\chi$ es un corte liso compacto en $(0,\infty)$ igual a uno en $[1/2,4]$. Sus dos primeras derivadas y la función son uniformemente acotadas por $|i|\le n$ y el decaimiento de las derivadas de $\widehat\psi$. La inversión de Fourier en $\log u$ tiene integral de los módulos de los coeficientes acotada tras dos integraciones por partes. Solo queda el factor $(n/(MN))(H/|h|)$ y las potencias imaginarias separadas de $p,q,|h|$.

Así las tres normas cuadráticas cuestan en producto $O(\sqrt{MNH})$. Con $\vartheta=\pm(j-i)\ne0$ el teorema da, tras dividir por $n$, un coste por bloque a lo sumo
$$\ll_{\epsilon,\psi} n^\epsilon
\left(1+\frac{|j-i|H}{MN}\right)^{1/2}
\left(
\frac{H^{17/20}(M+N)^{1/4}}{(MN)^{3/20}}
+\frac{H(M+N)^{1/8}}{(MN)^{1/8}}
\right).$$
El parámetro $\epsilon$ se ajusta al sustituir las potencias del enunciado original. La coprimalidad del teorema equivale aquí a $p\ne q$. El primer paréntesis cuesta $O(n^{0.000005})$. Los exponentes de los otros dos términos antes de ese factor son, salvo $O(1/\log n)$,
$$0.70(x+y)+0.25\max(x,y)-0.85+0.85\cdot10^{-5},$$
$$0.875(x+y)+0.125\max(x,y)-1+10^{-5}.$$
El primero es a lo sumo $-0.0002415$ y el segundo inferior a $-0.034$. Esto permite la suma de los bloques y prueba (3). En general el primer límite simétrico es $17/33$, con margen estricto necesario para sumar sobre los centros.

## 3. Consecuencias cuadráticas

Tomemos cualquier colección de clases candidatas entre las explicadas por $Z$ en $Q$, sin duplicados por primo, con masa total $v=O(1)$ contando cada clase con peso $1/q$. Distribuimos cada clase a un único centro representante y escribimos $v_i$ para la masa de cada grupo. Sea $D$ la suma de sus indicadores. Ponemos $D=0$ en $Z$ para evitar grados puntuales grandes. Escribimos $\langle f,g\rangle=n^{-1}\sum_{m=1}^n f(m)g(m)$ y la norma asociada $\|\cdot\|_2$.

Fuera de su centro un grupo aporta a lo sumo uno, ya que el producto de dos de sus módulos es mayor que $n$. El número de clases es $O(n^{0.515})$ por la masa acotada. Los redondeos y la exclusión de $Z$ cuestan $o(n)$ en el primer momento. Dos clases diferentes de un mismo primo no se solapan. Para las demás coincidencias entre grupos distintos se usa (3) con una mayorante lisa de $1_{[0,1]}$ de integral $1+\delta$, para $\delta>0$ arbitrario fijo. El error sigue siendo $o(n)$ tras sumar los pares de centros. Pasando al límite y haciendo $\delta\downarrow0$, resulta

$$\langle D,1\rangle=v+o(1),\qquad
\|D-v\|_2^2\le v-\sum_i v_i^2+o(1). \tag{4}$$

Para (2) aplicamos esto a las clases elegidas de $T$. Hay que conservar el recorte de $Z$ en la redundancia $g_T=(D-1)_+$ porque el grado de un grupo en su centro podría superar $\sqrt n$. Para $g_S$ no hace falta recorte en (2) si se comprueba que su energía en $Z$ es $o(1)$, como hacemos a continuación.

Sea $S_0$ la franja de primos admisibles hasta $n^{0.47}$. Su masa $s_0$ está separada de cero. Por [listas.md, §6](listas.md) tenemos $\|g_S/s-g_{S_0}/s_0\|_2=o(1)$. Esta última función tiene energía en $Z$ a lo sumo $O(|Z|n^{0.94}/n)=o(1)$. Además $g_S$ y $g_{S_0}$ tienen medias $o(1)$ por $W=o(n)$. Por el resto chino todos los productos de $S_0$ con $Q$ son menores que $n$, con $O(n^{0.985})$ pares de clases. Luego $\langle d_{S_0},D\rangle=s_0t+o(1)$, incluso tras el recorte por el mismo recuento trivial de pares multiplicado por $|Z|$. Al sustituir $d_{S_0},D$ por sus redundancias, en cada posición la pérdida del producto es a lo sumo la redundancia global, ya que las dos familias de primos son disjuntas. Así
$$\langle g_{S_0},g_T\rangle=s_0t+o(1).$$
Por (4) e identidad $g_T^2=D(D-1)-g_T$, $\|g_T\|_2^2\le t^2-\sum_i v_i^2+o(1)$ para los grupos elegidos. El desarrollo del cuadrado prueba (2), con el recorte indicado, y da además $\sum_i v_i^2=o(1)$.

Para comprobar la puntuación de las clases de $T$ se puede usar directamente $S_0$. Para cada una se tiene $G_q^{S_0}(a_q)\le s_0+O(q|S_0|/n)=s_0+o(1)$ y la suma recíproca de las deficiencias es $o(1)$. Para pasar a $S$, por Cauchy con (4), la suma de las diferencias absolutas entre puntuaciones normalizadas fuera de $Z$, ponderadas por $1/q$, es $o(1)$. Incluso para $S$ arbitrario podemos recuperar las puntuaciones completas si solo buscamos una cota inferior, por positividad. La elección suficientemente lenta de $\epsilon_n$ sigue por Markov.

## 4. Coste conjunto de las alternativas

En (1) podemos añadir clases de primos en $P$ hasta $n^{0.4999}$ de puntuación $\ge s-\epsilon_n$, aparte de las clases elegidas de esos primos. Contamos a lo sumo $K$ clases adicionales por primo, con $K$ cualquier constante fija. Afirmamos que su masa recíproca se puede sumar al lado izquierdo de (1).

Basta probarlo para subcolecciones de masa sumada acotada por dos, pues si fuese mayor se podría tomar un prefijo de masa entre uno y dos. Sean $D$ y $v$ las candidatas grandes y su masa, y $D_0,u$ la suma de indicadores y la masa de las clases pequeñas **incluidas las elegidas** hasta $n^{0.4999}$. La varianza de $D_0$ está acotada por $u+o(1)$ por el resto chino, contando $O_K(n^{0.9998})$ pares y desechando las coincidencias imposibles entre clases distintas de un mismo primo. La media es $u+o(1)$.

Para el término mixto, las clases pequeñas que difieren de la del centro $i$ contribuyen a $\langle D_0,D\rangle$ a lo sumo $u v_i$ por grupo grande, salvo errores de suma $o(1)$. Es exactamente la criba multiplicativa de (2) de [treinta.md](treinta.md), separando las clases pequeñas en $K+1$ familias y omitiendo los puntos de los otros centros por positividad. Para las que coinciden con el centro $i$, de masa $u_i$, la contribución es a lo sumo $2u_i v_i$ después de normalizar. En efecto fuera de $i$ la diferencia es múltiplo no nulo del producto y se cuenta en ambos lados del centro. Además $u_i=o(1)$ uniformemente. Para las clases pequeñas elegidas en ese centro se sigue del recuento de sus pares y $W=o(n)$, ya que fuera de $i$ aciertan a lo sumo dos. Para las adicionales, la suma ponderada de puntuaciones es $o(1)$ porque fuera de $i$ aciertan a lo sumo dos y $\langle g_S,1\rangle=o(1)$, y en $i$ su número es $O(n^{0.4999})$ mientras que $g_S(i)\le\sqrt n$. Como su puntuación es $\ge s-\epsilon_n$, su masa tiende a cero. Esto da $\langle D_0,D\rangle\le uv+o(1)$.

Finalmente $f=g_S/s$ tiene norma cuadrática $1+o(1)$ y media $o(1)$. Las puntuaciones de las candidatas adicionales dan contribución a $\langle f,D_0+D\rangle$ al menos igual a su masa salvo $o(1)$. El recorte de $D$ en $Z$ cuesta a lo sumo $O(n^{0.515}\sqrt n|Z|/n)$ por conteo bruto, lo que no basta. Por eso se omite $Z$ en las puntuaciones de los grandes desde el enunciado. Si se usa una semilla contenida en $S_0$ el coste sí es $O(n^{0.985}|Z|/n)=o(1)$ y se pueden tomar las puntuaciones completas. Las clases pequeñas elegidas aportan su masa salvo $o(1)$ por [listas.md, §§2–3](listas.md), tanto dentro como fuera de $S$. En consecuencia
$$u+v\le\langle f,D_0+D-u-v\rangle+o(1)\le\sqrt{u+v}+o(1)$$
por (4) y la cota mixta. Restando la masa de los pequeños elegidos, que es $\log(0.4999e)+o(1)$, se obtiene (1). Con $|Z|=n^{o(1)}$ se puede tomar cualquier extremo pequeño fijo inferior a $1/2$ en vez de $0.4999$ y hacerlo tender a $1/2$. El exponente en la criba de (2) de treinta.md sigue siendo estrictamente menor que uno para cada extremo fijo inferior a la raíz.

## 5. Centros próximos y el teorema de Pascadi

Cuando el diámetro de $Z$ es a lo sumo $n^{0.40}$, el exponente $0.515$ en esta nota puede elevarse a **$0.532$**. Se mantiene la cota de $n^{0.00002}$ centros. Se cambia el exponente de la semilla auxiliar $S_0$ y el umbral para usar las puntuaciones completas de $0.47$ a $0.46$. Si las clases elegidas de todos los primos de $(\sqrt n,n^{0.532}]$ se explican por esos centros, la masa entre las cincuenta primeras opciones ahora supera $0.0484$, pues $\log(1.064)-0.69335/51>0.0484$.

Usamos [A. Pascadi, *Sums of Kloosterman fractions and applications*, arXiv:2611.34917v1, corolario 4.8](https://arxiv.org/abs/2611.34917v1), con parámetro espectral $t=7/64$. El preprint incluye en la cota la dependencia respecto del multiplicador entero $\vartheta=j-i$, que en este caso es no nulo y tiene módulo a lo sumo $n^d$ con $d=0.40$. Es importante no eliminarlo para centros lejanos.

En los bloques de §2 tomamos $z=0.532$ y usamos el límite común $\lceil n^z\rceil$ para las dos sucesiones de primos, extendiendo por cero. Para la variable de Fourier usamos límite $H=n^a$ redondeado, con $0\le a\le x+y-1+10^{-5}+O(1/\log n)$. Después de la misma inversión de Mellin, el prefactor de Pascadi tras dividir por $n$ es
$$\ll n^{o(1)}\frac{\sqrt{MNH}}{MN} n^z\sqrt H
= n^{z-(x+y)/2+a+o(1)}.$$
Los ocho términos de su paréntesis dan como máximo los exponentes
$$
\begin{aligned}
&(d+a)/2-z,\quad (d+a)/16-z(1-2t)/4,\quad -z/12-a/3,\\
&(d-4z-7a)/32,\qquad -z(1-2t)/(12-28t)-a(2-7t)/(6-14t),\\
&(d-4z(1-2t)-(7-56t)a)/(16(2-7t)),\quad -3z/28-a(2-7t)/(14-28t),\\
&(3d+a(56t-5)-12z(1-2t))/(16(5-14t)).
\end{aligned}
$$
Sumando el exponente del prefactor sin el $o(1)$, todos son menores que $-0.00017$ en los ocho vértices determinados por $x,y\in\{1/2,z\}$ y $a\in\{0,x+y-1+10^{-5}\}$. El [certificado racional](pascadi.py) verifica los ocho términos en cada vértice. Al ser afines basta la comprobación en esos vértices con el habitual error de redondeo $O(1/\log n)$. El peor exponente es $-4993/28600000$. Se preserva (3) con el error escrito. Los recuentos en §3 con el recorte de $Z$ ahora cuestan $O(n^{0.992}|Z|)=o(n)$. El resto de la prueba es idéntico.
