# B-166 · Prioridades, pérdida y masa en grados altos

Revisión matemática independiente de Codex, `dictamen_azar`, 26 de diciembre de 2026. Fuente de `poisson_minimo` en [el informe de B-166](../../packets/poisson_minimo/informe.md). Encargo de §§1–4, 5.5 y 7. La auditoría de §§5.1–5.4 y 6 corresponde a B-168.

**Ensayo de refutación.** En una banda fija $1/e<u<v<1/2$ y para menús uniformes independientes de densidad fija $0<\alpha<1$, ¿puede una lista óptima prefijada hacer falsa (15) aprovechando coincidencias modulares, dependencia entre filas o picos que cambian de altura con $n$ y $\alpha$? Contrasto primero la ley sin reposición con la geométrica y pruebo qué ocurre si la lista conoce los sorteos. Exijo recuperar los dos sentidos de (10), el límite iterado de (15), la pendiente de (21b) y las dos implicaciones para el corte del #688, o identificar la primera inferencia inválida y el alcance que subsista.

**Dictamen favorable con precisiones.** Acepto (1), (2), (4)–(16), (21a)–(21b) y las dos implicaciones condicionales de §7 en su ámbito escrito. Para la aplicación de (21b) a una misma palabra se usa (20), identificado abajo. En §4 basta tomar el truncamiento entero. En §3 el ahorro que domina al de una prioridad es el valor exacto de (14). Su minorante exponencial puede quedar por debajo. Ninguna de las dos precisiones afecta a los umbrales.

En la banda $u=37/100$, $v=99/200$ deduzco de los ensayos de §7 las siguientes cotas explícitas, con $n$ recorriendo **todos** los enteros grandes y para **una** densidad fija $0<\alpha<1$.

| Hipótesis sobre el mínimo después del sorteo | Consecuencia determinista |
|---|---|
| $G(s)-m_\alpha\le\alpha/70+o_{\mathbb P}(1)$ | $\liminf_n w_*\ge\alpha/3850$ y $\limsup_n\varepsilon_n\le \exp(-1-\alpha/3850)<1/e$ |
| $G(s)-m_\alpha\le\alpha^3/100+o_{\mathbb P}(1)$ | $\liminf_n w_*\ge19081/823200$ y $\limsup_n\varepsilon_n\le \exp(-1-19081/823200)<0{,}36$ |

No se ha probado ninguna de las dos hipótesis. Las cotas inferiores para reglas restringidas no son cotas inferiores para $m_\alpha$. Las dos preguntas originales siguen abiertas.

## 1. Magnitudes, recuento y orden de decisión

Fijo $P=\{p\text{ primo}:n^u<p\le n^v\}$, $I=\{1,\ldots,n\}$, $N=|P|$, $s_J=\sum_{p\in J}1/p$, $s_n=s_P$, $s=\log(v/u)$. Para $J\subseteq P$ y una clase $b_p$ por cada $p\in J$ pongo $X_{p,z}(x)=1_{x\equiv z\bmod p}$, $D_b=\sum_{p\in J}X_{p,b_p}$, $w_b=E(D_b-1)_+$. Las congruencias siguen definidas fuera de $I$. $E$ promedia posiciones de $I$ y $\mathbb E$ promedia sorteos. $w_*$ minimiza $w_b$ en $P$ libremente y $m_\alpha$ lo minimiza en $P$ tras ver todos los menús $M_p$. Estos son independientes entre primos, cada uno uniforme entre los subconjuntos de $m_p=\lfloor\alpha p\rfloor$ residuos, no vacíos eventualmente. Escribo $q=1-\alpha$ y $G(t)=t-1+e^{-t}$.

Para comprobar la masa sigo la cuenta de B-162 y B-72. Cada potencia $p^k\in(m,2m]$ aporta al menos $\log p$ a $\log\binom{2m}m$, pues los términos de la valoración son diferencias de suelos no negativas y la de $p^k$ es uno. La suma diádica hasta la potencia de dos siguiente da $\sum_{p^k\le y}\log p=O(y)$, luego $\pi(y)=O(y/\log y)$ separando en $\sqrt y$. En $\log(\lfloor y\rfloor!)=y\log y+O(y)$, por integración de $\log t$, el error de sustituir cada suelo por $y/p^k$ cuesta $O(y)$. Tras dividir por $y$ las potencias con $k\ge2$ cuestan $O(1)$ por la convergencia de $\sum_{m\ge2}\log m/(m(m-1))$. Así $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Sumación parcial con $1/\log y$ da masa $\log(b/a)+O_a(1/\log n)$ en $(n^a,n^b]$ para $0<a<b$ fijos. En particular $s_n\to s<1-\log 2<1/3$ y $\sum_{p\in P}p^{-2}\le n^{-u}s_n$.

En cualquier intervalo de $l$ enteros consecutivos, con media $E_l$, los redondeos por fila y por pareja ordenada de primos distintos dan
$$
 |E_lD_b-s_J|\le N/l,\qquad
 |E_l[D_b(D_b-1)]-s_J^2|\le N(N-1)/l+\sum_{p\in P}p^{-2}.
$$
Cada pareja ocupa una clase módulo el producto por el resto chino. Esto cubre las omisiones y todos los residuos, incluso los elegidos a posteriori. Para $l=n$ el segundo error es $O(\rho)$, $\rho=n^{2v-1}+n^{-u}=o(1)$. Además $w_b=ED_b-1+E1_{D_b=0}$ exactamente.

Al cambiar una clase de $p$ se tocan a lo sumo $2(n/p+1)$ posiciones. La pérdida varía en cada una a lo sumo en uno, igual que el indicador de un grado dado. Para comparar los mínimos tras cambiar **todo** $M_p$ basta conservar el óptimo anterior fuera de $p$ y usar cualquier clase del nuevo menú, y luego invertir los papeles. Se obtiene la misma sensibilidad $c_p=2(1/p+1/n)$. Al revelar variables independientes por primo, cada incremento de la esperanza condicionada tiene módulo $\le c_p$, pues se pueden usar los mismos sorteos futuros con ambos valores de esa variable. Tiene media condicional cero, de modo que los incrementos son ortogonales. Por ello $\operatorname{Var}m_\alpha\le\sum c_p^2=O(n^{-u})$.

El argumento para los átomos de una regla se aplica cuando, fijados los datos comunes, cada primo se decide con su propio menú y monedas independientes. Una selección arbitraria podría cambiar todas sus clases al cambiar un solo menú. La comparación de óptimos solo controla el valor mínimo. Elegir un elemento uniforme independiente de cada menú da clases independientes uniformes sin condicionar, luego la proporción esperada de ceros es $\prod_p(1-1/p)=e^{-s}+o(1)$. La concentración y la factibilidad dan (5). Como $w_b\le ED_b=O(1)$ uniformemente, los errores de pérdida acotados que tienden a cero en probabilidad también lo hacen en media.

## 2. Conservación, signo y una extensión falsa

Antes de sortear se fija $b$ en todo $P$. Al conservar $b_p$ si se ofrece y elegir en otro caso un elemento del menú con una moneda uniforme independiente, la clase $b_p$ se elige con probabilidad $m_p/p$ y cada otra con $(p-m_p)/(p(p-1))$. Así la ley es la mezcla de la masa en $b_p$ con la uniforme, de peso $(m_p-1)/(p-1)$ para la primera. El carácter sin reposición importa para las consultas sucesivas de §3.

En una posición $x$ sustituyo el acierto de $p$ por $X_{p,b_p}(x)B_p+C_p$ con ensayos independientes de parámetros $\alpha,q/p$. Si la posición es activa, se paga la diferencia de $m_p/p$ respecto de $\alpha$ y la posibilidad adicional $q/p$. Si es inactiva, la diferencia es $O(1/p^2)$. El coste total de desacoplamiento promediado en $x$ es
$$
 O\left(\sum_p p^{-2}+\sum_p EX_{p,b_p}/p\right)=o(1).
$$
Cambiar una Bernoulli de parámetro $t$ por una Poisson del mismo parámetro cuesta en norma uno $2t(1-e^{-t})\le2t^2$, pues la única diferencia positiva de masas está en uno. Convolucionar por probabilidades contrae esa norma. Las Poisson se suman por el binomio y variar su parámetro cuesta a lo sumo dos veces la variación por acoplamiento con el incremento. Se obtiene en media la ley de
$$
 \operatorname{Bin}(d,\alpha)+\operatorname{Pois}(qs),
 \qquad d\sim\mathcal L_I(D_b),
$$
con sumandos condicionalmente independientes. Para un número fijo de átomos la varianza de §1 da concentración y la cola de ambas leyes por encima de $B$ es $O(1/B)$ por la media. Queda (6) en probabilidad. El átomo cero y el recuento del primer momento dan
$$
 w_{\rm final}=s-1+e^{-qs} E q^{D_b}+o_{\mathbb P}(1).
 \tag{A}
$$

Para $d$ aciertos y retención independiente de parámetro $t$, la pérdida esperada es $R_t(d)=(1-t)^d-1+td$. Contar los retenidos con al menos un antecesor retenido da $t\sum_{j=1}^{d-1}(1-(1-t)^j)$, entre $t^2(d-1)_+$ y $t(d-1)_+$. Las parejas de retenidos se separan entre las que contienen al primer retenido y las demás. El número de las primeras es la pérdida. Por tanto
$$
 \Delta_t(d)=t^2\binom d2-R_t(d)
 = t^2\sum_{i=1}^{d-1}(d-i)(1-(1-t)^{i-1})
 \ge t^3\left(\binom d2-(d-1)_+\right).
$$
Las sumas son vacías en grados cero y uno. Hay igualdad hasta grado tres. También $\Delta_t(d)\le\binom d3t^3$ al contar todos los antecesores posibles. Para obtener de esta última cota un error medio uniforme de orden $t^3$ haría falta controlar los terceros momentos.

Promediar la cota inferior de $\Delta_\alpha$ en (A) y usar (4) en un óptimo libre da
$$
 G(s)-m_\alpha\ge e^{-qs}\alpha^3[Z_\alpha(s)-w_*]-o_{\mathbb P}(1),\qquad
 Z_\alpha(s)=\frac{s^2}2-\frac{s^3}2\int_0^1(1-x)^2e^{-\alpha sx}\,dx .
$$
El resto integral de Taylor identifica esta fórmula con (1). $Z_\alpha$ crece estrictamente de $Z_0=s^2/2-s^3/6$ a $Z_1=G(s)$ y $0<G(s)-Z_0<s^4/24$ por el resto siguiente. Así un margen libre de $s^4/24$ basta para una mejora estricta en cada densidad fija. Más generalmente, al tomar esperanzas, si $D_n=G(s)-w_*$ entonces
$$
 e^{-qs}\alpha^3\big[D_n-(G(s)-Z_\alpha)\big]-o_n(1)
 \le G(s)-\mathbb E m_\alpha\le D_n .
$$
Para cada $\alpha$ se puede tomar $\limsup_n$ o $\liminf_n$ en ambos lados. Después se toma el supremo en $\alpha$, usando $\alpha\uparrow1$ en el lado inferior. Se recuperan las dos identidades al final del §2 del autor.

### Ensayos adversos

* Para las clases cero se tiene grado $\le2$ en $I$, pues $3u>1$ y $0\notin I$. Por tanto $E q^{D_b}\to1-\alpha s+(\alpha s)^2/2>e^{-\alpha s}$. La pérdida aumenta respecto de Poisson.
* Si $w_b\to0$, entonces $E[D_b1_{D_b\ge2}]\le2w_b$ y la ley inicial converge a $\operatorname{Bern}(s)$. El átomo cero final tiende a $(1-\alpha s)e^{-qs}<e^{-s}$. La ganancia en el límite es $e^{-s}(\alpha^2s^2/2+O_s(\alpha^3))$. La ley final de (6) tiene segundo momento factorial $s^2(1-\alpha^2)$, frente a $s^2+o(1)$ en los perfiles. Las masas $s^2/(k(k-1)),s-s^2/(k-1),1-s+s^2/k$ en $k,1,0$ tienen momentos factoriales primero a tercero $s,s^2,(k-2)s^2$ y pérdida $s^2/k$.
* Para $Z_\alpha<w<G(s)$, $r=s^2/2-w$ satisface $0<r<s^3/6$. La ley en $0,1,2,3$ de masas $1-s+w,s-s^2+3r,s^2/2-3r,r$ es positiva, suma uno y tiene los dos primeros momentos factoriales $s,s^2$. Su pérdida es $w$ y $\Delta_\alpha$ alcanza la cota inferior en todo el soporte. El signo de la ganancia en (A) es el de $Z_\alpha-w$, negativo. Este ejemplo y el pico son modelos de momentos. No se presupone su realización por clases.

**Contraejemplo a uniformizar (A) después de ver los menús.** Sea $b(M)$ el resultado de priorizar el cero y usar monedas independientes cuando falta. Si se intenta conservar $b(M)$ con los mismos menús, cada clase ya está ofrecida y nada cambia. La proporción final de ceros converge a
$$
 F(\alpha),\qquad F(t)=e^{-(1-t)s}(1-ts+t^2s^2/2).
$$
Aplicar indebidamente (A) a ese perfil daría $e^{-qs}E q^{D_{b(M)}}\to F(\alpha^2)$. En efecto (6), aplicada una sola vez al perfil prefijado de ceros, da el factor $e^{-q s\alpha}$ de la Poisson y el factor $1-\alpha^2s+\alpha^4s^2/2$ del grado inicial por el binomio. Pero $F'(t)=e^{-(1-t)s}s^3 t^2/2>0$ para $t>0$. La diferencia persiste en el límite. El error uniforme de (6) se refiere a la probabilidad de fracaso para cada perfil previo, como en la fuente.

## 3. Una sucesión de prioridades comunes

Fijo $2v<\gamma<1$, $H=\lfloor n^\gamma\rfloor$, $K=\lceil\log n\rceil$, $a_j=\alpha q^j$. La lista $b^{(j)}$ de $K$ perfiles completos puede optimizarse con pleno conocimiento de $n,\alpha$ y la estrategia. Se fija **antes** de observar los menús y las traslaciones $h_j$, uniformes independientes en $\{0,\ldots,H-1\}$ e independientes de los menús. En cada primo se elige la primera propuesta $b_p^{(j)}+h_j$ que se ofrece y en su defecto un miembro uniforme del menú. $\Gamma_n$ es el mínimo de la pérdida esperada sobre las listas previas. Una lista aleatoria independiente de los sorteos no mejora ese mínimo, por condicionamiento.

### 3.1. Justificación de (11)

Condiciono primero en las traslaciones. En un primo sin propuestas repetidas, tras $i$ fracasos la siguiente tiene probabilidad $m_p/(p-i)$ de estar ofrecida por uniformidad del subconjunto restante. Eventualmente $K<p-m_p$ para toda la banda. Con los mismos uniformes para la primera aceptación real y para ensayos independientes de parámetro $\alpha$, la probabilidad de desacuerdo antes del relleno es a lo sumo
$$
 \sum_{i<K}\left|m_p/(p-i)-\alpha\right|=O(K^2/p).
$$
Si la geométrica no elige nada antes de $K$ se paga además $q^K$. Al promediar en posiciones, dos clases distintas cuestan a lo sumo $2(1/p+1/n)$. El error agregado es $O(K^2\sum p^{-2}+s_n q^K)=o(1)$.

Para cada pareja de propuestas de un primo, tras condicionar en una traslación, la otra cae en un residuo determinado con probabilidad $\le1/p+1/H$. Si hay coincidencias, se quita el primo y se paga tanto su clase real como todas sus propuestas al reponer el modelo. El coste medio es
$$
 O\left(K^3\sum_p(1/p+1/n)(1/p+1/H)\right)
 =O\left(K^3\left(\sum_p p^{-2}+s_n/H\right)\right)=o(1).
$$
Se estima la masa ponderada y no la probabilidad de que exista algún primo con repetición. Es esencial restituir los factores omitidos antes de promediar en $h$, ya que la lista de primos sin repeticiones depende de toda la tupla.

En los primos sin repetición cada $x$ activa como máximo una propuesta por primo. Por eso el factor $1-\sum_{j<K}a_j X_{p,b_p^{(j)}}(x-h_j)$ coincide con el producto de $1-a_j X_{p,b_p^{(j)}}(x-h_j)$. Los menús son independientes dados los $h$. Repongo los factores anteriores por el coste ya indicado y ahora las traslaciones son independientes entre prioridades. La proporción esperada de ceros es
$$
 E_x\prod_{j<K}\mathbb E_{h_j}(1-a_j)^{D_{b^{(j)}}(x-h_j)}+o(1).
 \tag{B}
$$
Todos los errores son uniformes en listas previas. Si se admitieran perfiles elegidos conociendo los $h_j$, se podría imponer $b_p^{(j)}=-h_j\bmod p$ y se repetiría el cero en cada primo. La probabilidad de repetición sería uno.

### 3.2. Ambos lados de la comparación

Escribo $c_j=1-s_na_j$, $y_j(x)=\mathbb E_{h_j} R_{a_j}(D_{b^{(j)}}(x-h_j))$. Al recorrer el intervalo de longitud $H$ se obtiene para el factor de (B) la expresión $c_j+y_j+O(a_j N/H)$ y
$$
 0\le y_j(x)\le \tfrac12 a_j^2(s_n^2+N^2/H),\qquad
 E_x y_j=E R_{a_j}(D_{b^{(j)}})+O(a_j(H+N)/n).
$$
La primera cota usa $R_t(d)\le t^2\binom d2$. En la segunda, cada extremo de longitud $\le H$ aporta a lo sumo $a_j(Hs_n+N)$ antes de normalizar, pues $R_t(d)\le td$. Como $N^2/H=o(1)$ y $0<s<1$, eventualmente $0<c_j\le c_j+y_j\le1$. Se pueden quitar los errores a coste conjunto $O(N/H)$, usando $\sum a_j=1$.

Sea $P_n=\prod_{j<K}c_j$ y $P_\alpha=\prod_{j\ge0}(1-sa_j)>0$, por convergencia de la suma de logaritmos. La diferencia es $O(|s_n-s|+q^K)$. Por desarrollo con términos positivos y, en el otro sentido, por telescopado dejando los factores posteriores acotados por uno,
$$
 P_n\sum_{j<K}\frac{y_j}{c_j}
 \le\prod_{j<K}(c_j+y_j)-P_n
 \le\sum_{j<K} y_j\prod_{i<j}c_i .
$$
En la cota inferior $E R_{a_j}\ge a_j^2 w_*$ para cada perfil. En la superior repito un óptimo libre y $E R_{a_j}\le a_j w_*$. El coeficiente superior finito es $\sum a_j\prod_{i<j}c_i=(1-P_n)/s_n$, con la suma hasta $K-1$. El inferior converge por la cola de $\sum a_j^2$ y porque $c_j$ queda separado de cero. Los errores de extremos suman $o(1)$. Por el primer momento uniforme queda (10) con
$$
 L_\alpha=s-1+P_\alpha,\quad
 C_-=P_\alpha\sum_{j\ge0}\frac{a_j^2}{1-sa_j}>0,\quad
 C_+=(1-P_\alpha)/s.
$$
Se obtiene $L_\alpha+C_- w_*-o(1)\le\Gamma_n\le L_\alpha+C_+w_*+o(1)$. Así $\Gamma_n-L_\alpha\to0$ equivale a $w_*\to0$ en cualquier sucesión para $\alpha$ fija. Por factibilidad $\mathbb E m_\alpha\le\Gamma_n$, y la concentración de $m_\alpha$ da (2) solo desde el lado superior de (10).

### 3.3. Ley observada y segundo momento

Repito un mismo $b$ de pérdida $o(1)$ y pongo $D_h(x)=D_b(x-h)$, $U_h=1_{D_h>0}$. Uniformemente para $0\le h<H$ se tiene $E|D_h-U_h|\le w_b+O((H+N)/n)$. El recuento de parejas da
$$
 E[(D_h-s_n)(D_l-s_n)]
 =\sum_{p\mid h-l,\ p\in P}\frac1p-\sum_{p\in P}\frac1{p^2}
   +O((N^2+N)/n).
$$
Cuando $h=l$ se cuentan todos los primos en la primera suma. Cuando $h\ne l$, como $0<|h-l|<n$ y $3u>1$, se cuentan a lo sumo dos. La diagonal queda acotada y los demás productos son $O(\rho)$. Para toda prueba real $|f|\le1$ escojo signos según $E[f(D_h-s_n)]$. Cauchy y la expansión del cuadrado de la media con esos signos dan
$$
 \frac1H\sum_{h<H}|E[f(U_h-s)]|
 \le O\big((H^{-1}+\rho)^{1/2}\big)
  +w_b+O((H+N)/n)+|s_n-s|=o(1).
$$
Para $k$ fijo, la frecuencia de cualquier patrón de $k$ indicadores $U_{h_j}$ se compara con su probabilidad bajo $k$ Bernoulli independientes de parámetro $s$. Se reemplazan los factores uno a uno. Condicionalmente en las otras traslaciones, los demás factores o constantes forman una prueba $f$ fija acotada por uno. Se obtiene error medio absoluto $o(1)$ en los sorteos de las traslaciones, suficiente para concentración de las frecuencias.

Trunco la regla conservando solo los aciertos elegidos en los primeros $k$ intentos. En proporción media $o(1)$ de posiciones hay algún $D_{h_j}\ge2$ o una fila activa en un primo con repetición, por las dos estimaciones anteriores. En el resto, cada prioridad activa corresponde a un único primo y son primos distintos. Condicionados los desplazamientos, el adelgazamiento de cada acierto activo tiene probabilidad $a_j+O_k(1/p)$ por la ley sin reposición y es independiente entre esos primos. La ley media condicional truncada se aproxima así en probabilidad a la suma de Bernoulli independientes de parámetros $s a_j$ para $j<k$. Para pasar a la ley observada se usan las sensibilidades de §1 para los $k+1$ átomos, todavía condicionando en las traslaciones. El coste esperado de las elecciones posteriores, incluido el relleno, es a lo sumo $s_nq^k+o(1)$ en proporción de posiciones, por el cálculo de las primeras $k$ consultas. La cola de parámetros de la ley propuesta suma $s q^k$. Por Markov, primero $n\to\infty$ con $k$ fijo y después $k\to\infty$, se obtiene (13) en probabilidad en norma uno. El suceso de que exista una elección en los menús que alcance una tolerancia contiene la proyección del éxito conjunto.

El segundo momento factorial de la ley límite en (13) vale $s^2(1-\sum_j a_j^2)$ por independencia. Por tanto **se pierde al pasar a la ley límite** una masa $s^2\alpha/(2-\alpha)$ de ese momento. Para cada $B$ fijo se resta de (4) la suma sobre $d\le B$, que converge en probabilidad por (13). Después se hace $B\to\infty$. Así se precisa el sentido de la masa restante, sin transferir automáticamente un momento no acotado por convergencia en norma uno.

### 3.4. Qué ahorro se compara en (14)

Se tiene $1-s<P_\alpha<e^{-s}$ para $0<\alpha<1$. La primera desigualdad es la cota de unión estricta para los ensayos de (13), pues pueden acertar dos. La segunda se deduce de los logaritmos. La cota $\log(1-z)\le-z-z^2/2$ da
$$
 G(s)-L_\alpha=e^{-s}-P_\alpha
 \ge e^{-s}\big(1-e^{-s^2\alpha/[2(2-\alpha)]}\big).
$$
El **ahorro exacto** supera al de una prioridad porque $\prod_{j\ge1}(1-sa_j)<e^{-qs}$. Esta es la lectura válida de la línea 207. Si se atribuyera la comparación al minorante exponencial sería falsa. Para $\alpha=9/10$ en la banda de §7 tenemos $s>2/7$ y
$$
 -\log(1-\alpha s)-\alpha s
 \ge (\alpha s)^2/2+(\alpha s)^3/3
 >s^2\alpha/[2(2-\alpha)] .
$$
Al exponenciar se ve que el minorante da **menos** que el ahorro de una prioridad. El uso del minorante para el corte de Erdős permanece válido.

## 4. Optimización y orden de los límites en (15)

Sea $S_r=\sum_{j\ge0}a_j^r=\alpha^r/(1-q^r)$. En particular $S_2=\alpha/(2-\alpha)$ y $S_3=O(\alpha^2)$. En (B), después de sustituir cada factor por $c_j+y_j$, el resto tras el término lineal es no negativo y a lo sumo $\sum_{i<j}y_i y_j$. En efecto, se aplica Taylor en $\lambda$ al producto $\prod(c_j+\lambda y_j)$ entre cero y uno. Todos los factores no diferenciados son $\le1$. Por §3.2 el resto es $O_s(\alpha^2)$ para $n$ grande, uniformemente en la lista.

Para $\alpha$ pequeña, desarrollar el logaritmo con resto $O_s(S_3)$ y después exponenciar da
$$
 P_\alpha=e^{-s}(1-s^2S_2/2+O_s(\alpha^2)).
$$
Uniformemente en $j<K$, $P_n/c_j=e^{-s}+O_s(\alpha)+o_n(1)$. La suma de los $E y_j$ es $O_s(\alpha)$. Al restar el producto de $e^{-s}$, el término $s^2 S_2/2$ se combina con $-\sum_j E R_{a_j}$ usando (4). Las colas de $S_2$ y los errores de (B) se absorben con $\alpha$ fija. Queda
$$
 G(s)-\mathbb E w_{\rm final}
 = e^{-s}\sum_{j<K}E\Delta_{a_j}(D_{b^{(j)}})
   +O_s(\alpha^2)+o_n(1) .
 \tag{C}
$$
La lista que maximiza el lado izquierdo puede depender de $n,\alpha$. La uniformidad permite sustituir la suma de la derecha por su máximo sobre listas a costa del mismo error.

Para $B\ge2$ defino
$$
 A_{n,B}=\max_b E[D_b(D_b-1)1_{D_b>B}],\quad A_B=\limsup_n A_{n,B},\quad
 A=\lim_{B\to\infty} A_B,\quad
 F_\Gamma(\alpha)=\limsup_n(G(s)-\Gamma_n(\alpha)).
$$
$A_B$ decrece y $0\le A\le s^2$ por (4). En $d\le B$ uso $\Delta_t(d)\le\binom d3t^3$ y en $d>B$ uso $\Delta_t(d)\le\binom d2t^2$. Esto da para toda lista la cota superior de la suma de (C). Para la inferior repito un mismo perfil que maximice $A_{n,B}$. En $d>B$,
$$
 \sum_{j<K}R_{a_j}(d)\le d-1\le d(d-1)/B .
$$
Con ello se evita un detalle de la línea 239 del autor. Para $B$ entero la implicación $d>B\Rightarrow d\le d(d-1)/B$ vale en grados enteros. Con $B$ real falla por ejemplo en $B=7/2,d=4$. Basta tomar $B$ entero cofinal, o usar la cota anterior para $B$ real.

En resumen, para $\alpha>0$ fija suficientemente pequeña y $B$ con $S_2/2>1/B$ en el lado inferior,
$$
 e^{-s}(S_2/2-1/B)A_B-O_s(\alpha^2)
 \le F_\Gamma(\alpha)
 \le e^{-s}(S_2 A_B/2+O_s(BS_3))+O_s(\alpha^2).
$$
La condición de signo en la inferior permite tomar el $\limsup_n$ sobre los perfiles de cola máxima. En la superior divido por $\alpha$, tomo $\limsup_{\alpha\downarrow0}$ con $B$ fijo y después $B\to\infty$. En la inferior tomo primero $B\to\infty$ con $\alpha$ fija, divido por $\alpha$ y tomo $\liminf_{\alpha\downarrow0}$. Como $S_2/\alpha\to1/2$, queda $\lim_{\alpha\downarrow0}F_\Gamma(\alpha)/\alpha=e^{-s}A/4$. Además $\mathbb E m_\alpha\le\Gamma_n$ solo da **una cota inferior** para la pendiente de la ganancia con selección libre.

Si $\liminf_n w_*=0$, paso a una subsucesión de óptimos con pérdida tendente a cero. La parte de su momento en $d\le B$ es $\le B w_*$ y por tanto $A_B=s^2$ para todo $B$. En sentido opuesto tomo para cada $n,B$ un maximizador de la cola y acoto su pérdida en $d\le B$ por la mitad del segundo momento factorial allí y en $d>B$ por dicho momento dividido por $B$. Se sigue
$$
 \liminf_n w_*\le (s^2-A_B)/2+s^2/B .
$$
Si $A=s^2$ la derecha tiende a cero. No hace falta un perfil que maximice simultáneamente todas las colas. El argumento se conserva dentro de cualquier sucesión. Tomar $\alpha\downarrow0$ a grado fijo perdería el fenómeno, pues entonces $\sum_j\Delta_{a_j}(d)=O_d(\alpha^2)$.

## 5. Listas de preferencias de §5.5

Antes del sorteo cada primo recibe $1\le k_p\le k_0$ clases distintas con $k_0$ fijo. Supongo que el grado $D=\sum_{r=1}^{k_0}D_r$ de la **unión de todas las filas**, contando cada una una vez y agrupando por $k_p=r$, satisface $E(D-1)_+=o(1)$. Esta hipótesis exige $\sum_r r s_r\le1$ si $s_r=\lim_n\sum_{p:k_p=r}1/p$, tras extraer subsucesión. En cambio $\sum_r s_r=s$, pues al final se utilizará exactamente una clase por primo.

Para $J$ fijo traslado las listas completas por los $h_j$ comunes, $0\le j<J$. En cada primo elijo uniformemente entre las clases ofrecidas del primer grupo alcanzado, con monedas independientes entre primos. Si faltan todos, la regla completa puede continuar hasta $K$ y rellenar. Condicionadas las traslaciones, cuando los grupos de un primo de tamaño $r$ son disjuntos, la probabilidad de elegir un miembro dado del grupo $j$ es
$$
 \frac{\binom{p-jr}{m_p}-\binom{p-(j+1)r}{m_p}}{r\binom p{m_p}}
 =\lambda_{r,j}+O_{J,k_0}(1/p),\qquad
 \lambda_{r,j}=\frac{(1-q^r)q^{rj}}r .
$$
Se resta la probabilidad de evitar un grupo adicional y se usa simetría. El error sale del producto de probabilidades condicionales de §3.1 para $O(Jk_0)$ consultas. Las colisiones entre grupos cuestan en probabilidad por primo $O_{J,k_0}(1/p+1/H)$, por unión sobre parejas de etiquetas. Como se ponderan por las longitudes de $O(Jk_0)$ filas, el coste agregado es $o(1)$. Omitir las elecciones posteriores a $J$ toca en media una proporción $\le s_n q^J+o(1)$ por $q^{rJ}\le q^J$.

La misma factorización de (B) da para el factor de $j$ la media en $h$ de $\prod_r(1-\lambda_{r,j})^{D_r(x-h)}$. Su diferencia con $1-\sum_r\lambda_{r,j}D_r(x-h)$ está en $[0,(D(x-h)-1)_+]$. En efecto es la pérdida esperada de ensayos independientes de parámetros $\lambda_{r,j}$ repetidos $D_r(x-h)$ veces. Este uso de ensayos solo evalúa el producto. La media del error es $o(1)$ por la hipótesis y los extremos de coste $O_{k_0}((H+N)/n)$. La media en $h$ de $D_r(x-h)$ es $r s_r+o(1)$ uniformemente, por redondeo de a lo sumo $k_0 N$ filas. Así, con $A_j=\sum_r s_r(1-q^r)q^{rj}$, el factor tiende a $1-A_j$ en norma uno sobre $I$.

Se multiplican $J$ factores acotados, se hace primero $n\to\infty$ y luego $J\to\infty$ con $\alpha$ fija. El coste de la cola del producto es $\le s q^J$. Por factibilidad, (4) y concentración del mínimo se obtiene (21a), $m_\alpha\le s-1+\prod_{j\ge0}(1-A_j)+o_{\mathbb P}(1)$. Para la pendiente en (21b),
$$
 \sum_j A_j=s,\quad \max_j A_j\le k_0 s\alpha,\quad
 \sum_j A_j^2=\sum_{r,l}s_r s_l\frac{(1-q^r)(1-q^l)}{1-q^{r+l}} .
$$
La suma de cubos es $O_{k_0}(\alpha^2)$. El desarrollo del logaritmo da
$$
 \frac{e^{-s}-\prod_j(1-A_j)}{\alpha}
 \longrightarrow \frac{e^{-s}}2\sum_{r,l}s_r s_l\,\frac{rl}{r+l}.
$$
Para listas de tamaño común $k$ se obtiene $k e^{-s}s^2/4$, siempre bajo la hipótesis de pérdida de la unión. Es la pendiente del ahorro garantizado. No se identifica el óptimo posterior al sorteo.

**Uso concreto de (20).** Para dos perfiles completos $D,E'$ de la misma palabra de (19), cada uno de pérdida $o(1)$, sea $C_0$ el grado de las filas compartidas con mismo primo y misma clase. Pongo $g=(D-1)_+$, $g'=(E'-1)_+$. Si ambos grados son positivos, $DE'-gg'=D+E'-1\ge1$ y es también $\ge C_0$. Si alguno es cero, todo se anula. Así
$$
 E(D+E'-C_0-1)_+
 =w_D+w_{E'}+E[1_{D>0}1_{E'>0}-C_0]
 \le w_D+w_{E'}+E[DE'-gg'-C_0]=o(1)
$$
por (20). El término entre corchetes de la igualdad puede ser negativo si se comparten varias filas en la posición. Se usa solo la cota superior. La aplicación requiere la comparación (20) para esas palabras. La prueba general de (19)–(20) corresponde a la otra revisión.

Si la distancia de los perfiles en masa recíproca tiende a $\eta>0$, entonces $s_2=\eta$, $s_1=s-\eta$, y el coeficiente resulta $e^{-s}(s^2/4+s\eta/6+\eta^2/12)$. Tal pareja obligaría a una pendiente estrictamente mayor que $e^{-s}s^2/4$ para el límite superior en $n$ de la ganancia con selección libre, tomando después el límite inferior del cociente en $\alpha$. Un tope de $e^{-s}s^2/4$ para ese cociente límite excluiría esta separación. El tope para $\Gamma_n$ no bastaría.

## 6. Consecuencias de §7 para el #688

Fijo $u=37/100$, $v=99/200$. Se tiene $e>65/24>100/37$ por la serie positiva de la exponencial y $v<1/2$. Con $y=99/74$,
$$
 e^s=y<11/8,\qquad
 s=\log y>2(y-1)/(y+1)=50/173>2/7 .
$$
La desigualdad logarítmica se deduce de la derivada $(y-1)^2/(y(y+1)^2)$ de la diferencia y su valor cero en uno.

**Primer ensayo.** Por (2) y (14),
$$
 G(s)-m_\alpha\ge
 e^{-s}(1-e^{-s^2\alpha/[2(2-\alpha)]})-C_+ w_*-o_{\mathbb P}(1).
$$
El exponente en módulo excede $\alpha/49$. Como $1-e^{-x}\ge x/(1+x)$, la primera cantidad de la derecha supera $(8/11)\alpha/(49+\alpha)\ge4\alpha/275$. Si $w_*\to0$ en una sucesión, la ganancia supera $\alpha/70$ con probabilidad tendente a uno sobre esa sucesión. También se obtiene una versión cuantitativa. Bajo el tope $\alpha/70+o_{\mathbb P}(1)$ para todos los tamaños grandes,
$$
 \liminf_n w_*
 \ge\frac{e^{-s}-P_\alpha-\alpha/70}{C_+}
 \ge\frac{\alpha}{3850 C_+}\ge\frac{\alpha}{3850}.
$$
Aquí $4/275-1/70=1/3850$ y $0<C_+<1$.

**Segundo ensayo.** Bajo (25), al combinar con (1) y dividir por $e^{-qs}\alpha^3$ fijo y positivo,
$$
 \liminf_n w_*\ge Z_\alpha(s)-e^{qs}/100
 \ge \frac{38}{1029}-\frac{11}{800}
 =\frac{19081}{823200}>\frac{11}{500}>-1-\log(9/25).
$$
Se ha usado que $Z_0(s)$ es creciente en el rango y $Z_0(2/7)=38/1029$. La última desigualdad se certifica con $\sum_{j=0}^6(511/500)^j/j!>25/9$. En ambos ensayos basta fijar una tolerancia, cruzar los sucesos de probabilidad tendente a uno y usar que $w_*$ es determinista. Incluso se podría pedir que el tope con esa tolerancia ocurriera con probabilidad separada de cero para todo $n$ grande, para cada tolerancia fija. Un tope solo sobre una subsucesión no controla el $\limsup$ global del corte.

**Del exceso de una banda al supremo.** Para $0<c<u$ fijo y una clase por cada primo $n^c<p\le n$, llamo $D_{\rm tot}$ al grado y $h$ al número de huecos. La banda $P$ está incluida. La monotonía del exceso y los redondeos dan para toda asignación
$$
 1-h/n+w_*\le 1-h/n+E(D_{\rm tot}-1)_+
 =E D_{\rm tot}\le-\log c+o(1).
$$
El error del extremo alto es $O(\pi(n)/n)=o(1)$. Si $\liminf_n w_*\ge w_0>0$, cada $c\in(e^{-1-w_0},u)$ fuerza una proporción de huecos con límite inferior al menos $1+w_0+\log c>0$. Una cobertura a corte mayor permitiría cubrir al menor añadiendo clases. Por tanto $\limsup_n\varepsilon_n\le e^{-1-w_0}$ dejando bajar $c$ al extremo, aunque el supremo finito no se alcance. Esto prueba las dos consecuencias de la tabla.

**Límites.** (22) por sí sola no prueba ninguno de los dos topes. Para $L=0$ su primer término es $s^2/2>2/49$, y para $L\ge1$ el segundo ya excede $(2/7)^{3/2}\sqrt\alpha/2>\alpha/70$. Asimismo, B-161 §6 obliga a pérdida lineal para menús uniformes de densidad fija en dos franjas separadas de masa positiva, compatibles con la banda actual. Esto concuerda con $L_\alpha>0$. El problema de Erdős admite una clase arbitraria por primo, sin esos menús. Una ganancia estricta en el mínimo posterior solo implica por (5) una mejora libre al menos igual. Ninguna construcción de cobertura se sigue de $w_*\to0$ en una banda.

## 7. Un criterio de probabilidad más débil y siguiente ensayo

Añado una consecuencia de la concentración, independiente de los argumentos sobre palabras y de (22). Para cada tope $\tau=\alpha/70$ o $\tau=\alpha^3/100$, **basta** demostrar para cada $\epsilon>0$ fijo y todo $n$ grande
$$
 \mathbb P\{G(s)-m_\alpha\le\tau+\epsilon\}
 \ge \exp(-o_\epsilon(n^u\log n)).
 \tag{D}
$$
La probabilidad puede tender a cero. La cota de $\pi(x)$ de §1, sumada en intervalos diádicos desde $n^u$, da
$$
 \sum_{p\in P} c_p^2\ll\sum_{p>n^u}p^{-2}
 \ll_u n^{-u}/\log n .
$$
Cada incremento centrado de la martingala de §1 está condicionalmente en $[-c_p,c_p]$. Por convexidad entre los extremos su momento exponencial condicional en $\lambda$ es $\le\cosh(\lambda c_p)\le e^{\lambda^2 c_p^2/2}$, por las series. Iterar, aplicar Markov y optimizar en $\lambda$ da
$$
 \mathbb P\{m_\alpha-\mathbb E m_\alpha\ge\epsilon\}
 \le\exp\left(-\epsilon^2/(2\sum c_p^2)\right)
 \le\exp(-\Omega_{u,\epsilon}(n^u\log n)).
$$
Si $\mathbb E m_\alpha<G(s)-\tau-2\epsilon$ infinitas veces, la cota superior contradice (D) en esa subsucesión. Así $\liminf_n\mathbb E m_\alpha\ge G(s)-\tau$ y (5) con la concentración de §1 recupera el tope en probabilidad. No he establecido (D).

**Primer ensayo siguiente.** Fijar $\alpha=1/2$, $\tau=1/140$. Para cada $n$ y $\epsilon$ prefijar la familia de perfiles con $w_b<G(s)-1/140-\epsilon$. El suceso de (D) consiste exactamente en que ningún perfil de esta familia esté contenido en el producto de los menús. Intentar primero reducirlo a evitar perfiles en un prefijo $(n^u,n^a]$ de masa suficiente. Si en ese prefijo el mínimo ya supera la meta, la monotonía del exceso sirve. Como prueba de descarte, el prefijo debe satisfacer $G(\log(a/u))\ge G(s)-1/140-\epsilon$, pues de lo contrario la concentración y la selección uniforme descartan (D) allí. La cota exponencial muestra cuánto se puede pagar por condicionar los menús. No basta exhibir un solo producto de menús sin perfiles prohibidos.

## 8. Fuentes, crédito y controles

Encargo B-166, revisor independiente «dictamen_azar», clave «688a0c2276054338728bfae1bca082e674716e10abaac47dbea3fa3048719ce6». Reserva en «a579f3cc04d75000ffef5a5e7c74e21d6ef64732». Copia «ca9e83feefd7b1a4464d3e02694650fbf87e37f8» en «r20/dictamen_azar», estado 18, prioridad 5, catálogo 26. Solo cambió el registro de reserva entre ambas revisiones. Sin remoto. Al inicio la referencia local «main» coincidía con la copia. Al cotejarla en «8f6c652773b4512d6e80e8ec29862980a5a2583f» con versiones 19/5/28 se conservaban el encargo y todas las fuentes cotejadas. La decisión nueva sobre B-163 y B-167 trata otra banda.

Leí íntegramente el informe y el programa de B-166, su recibo, las cinco entradas de la ficha, el control de B-162 y el informe de B-102. En B-72 leí el planteamiento y el comienzo de §1 sobre la masa. Lectura selectiva de diario, intentos, mapa, fichas y relevos. B-162 aporta el ensayo de ceros y los recuentos, y B-161 delimita la comparación con la pérdida lineal. B-73 y B-79 son antecedentes de los órdenes de elección, B-102 de las palabras. Las prioridades, los dos umbrales y las pendientes examinados se deben al autor de B-166. Son aportaciones de esta revisión el contraejemplo posterior a (A), la contabilidad de la masa perdida en (13), la precisión sobre (14), la cuantificación del primer umbral y el criterio (D).

Huellas SHA-256 cotejadas desde la raíz de la copia.

~~~text
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
07a4dd814cc9152aae02a7637a0ccf583e78b3cb8facdee4f63f70fc4e17112b  research/packets/poisson_minimo/verificar.py
105a862be29f04a9548e138d3baca125a56581e58dc6b01ad00024d9c18686c6  research/packets/poisson_minimo/gate0_receipt.json
93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6  research/packets/marcas_exactas/ley.md
e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d  research/packets/marcas_exactas/informe.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
87e7f458b464be7a9aa718780f80887dabd1dc3fb3f0ada00c5015bbb75508c1  research/reviews/ley_grado/control.py
74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812  research/packets/menus/informe.md
ef6ef531045768bb2ede68c7ce419a9ccbdea89203d5ff13370ce6dd761de3df  research/packets/extension/informe.md
b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9  research/packets/distancia/informe.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
b47e6eba98a1ba761174301ba2ab2b902366e4f829913c417b7350e30d380e99  research/reviews/prioridades/control.py
~~~

El [control independiente](control.py) usa aritmética entera y racional de la biblioteca estándar. En $n=185$ la banda exacta de §7 tiene los primos $7,11,13$. Con $\alpha=1/5$ se enumeran 30 030 realizaciones de menús. Se reconstruye el mínimo sobre todas las elecciones y su martingala revelando los primos en orden $13,7,11$. Se verifica la suma de energías de los incrementos y la sensibilidad en cada fibra. Aplicando por separado los tres núcleos de §2 se obtiene el mínimo esperado entre todas las reglas de conservación de un perfil previo. Es estrictamente mayor que la media del mínimo posterior. El control adverso exige igualdad entre esos valores.

También se prueban los productos escalares centrados para $H=\lfloor185^{199/200}\rfloor$, los signos ante dos pruebas, los empates de grupos de hasta cuatro residuos y la sustitución por la ley geométrica para tres perfiles con ocho desplazamientos posibles por perfil. En 351 de las 512 ternas hay repeticiones en algún primo. Se calcula la probabilidad real del átomo cero por enumeración de cada menú con $\alpha=1/3$, incluido el relleno, y se comprueba la cota del error y la factorización del modelo. Los ensayos de grados incluyen todas las retenciones hasta grado nueve. Las leyes de soporte $0,1,2,k$ se prueban hasta $k=200$, con masa distinta en la cola y suma infinita de $\Delta$ por el desarrollo binomial y las series geométricas. Se calculan los coeficientes iniciales de productos de dos y tres factores de (21b), el cambio de signo y los márgenes de los dos umbrales. Estas comprobaciones finitas no certifican los límites.

Comandos ejecutados con Python 3.12.14, repetidos con la opción de optimización «-O» después de «-B».

~~~sh
python3 -B research/packets/poisson_minimo/verificar.py
python3 -B research/packets/poisson_minimo/verificar.py --self-test
python3 -B research/reviews/ley_grado/control.py
python3 -B research/reviews/ley_grado/control.py --self-test
python3 -B research/reviews/prioridades/control.py
python3 -B research/reviews/prioridades/control.py --self-test
~~~

Códigos 0, 10, 0, 10, 0, 10 en ambos modos. Salidas iguales con y sin optimización.

~~~text
CONTROL_OK grados=205 menús=17325 grupos=54 rellenos=64 traslaciones=216 colisiones=120 palabras=243 redondeos=1239 mitades=243
VIOLATION: igualdad cúbica en grado 4 7/16 3/8
CONTROL_OK evitaciones=174 covarianzas_ampliadas=108 cobros=11628 reselecciones=10395 convoluciones=6912 centros=325 subfamilias=16
VIOLATION: evitación con idénticas marginales 5 0 1/10
CONTROL_OK menús=30030 grupos=60 gram=16290 traslaciones=512 colisiones=351 retenciones=3069 colas=45 pendientes=150
VIOLATION: intercambio de mínimo y conservación 48809/1851850 110543/3703700
~~~

Los SHA-256 de las salidas positivas fueron «7fdbf6f0e478f83b0ba02d538ab501bc0c2f40f2e2128de91e385ab18a7d01c6» para B-166, coincidente con el recibo, «bec12020dbc7a7b6417d108a0a36da8247e82831b870c9d043962c820e68d3e0» para B-162 y «6e8eed61ff6c912a225e9718069102d2854d33087bdc0d63c37bfaa25a9f52e3» para este dictamen.

Pasaron «git diff --check» y «python3 -B tools/check_public.py» con «1634 archivos, 322 módulos, 156 lemas y objetivos, 26 investigaciones y 4 reservas. Control local OK.» Se comprobaron también los espacios de ambos ficheros nuevos contra el fichero vacío. Esta entrega contiene solo el dictamen y su control. Se revisó la prueba escrita. No se ejecutó Lean ni la verificación global, ni se cambió el estado del proyecto.
