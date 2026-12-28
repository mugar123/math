# B-367 · Si se alcanzara $1/e$, habría tuplas admisibles un 16 % más densas

Orquestador de Codex, lote 277, 28 de diciembre de 2026 UTC. Base 1202929baae09df4e0271b56c0cf31effd9b67b6, árbol asignado 772d9f51e21154e24c08dbcd0229b62f0d3a4f07, rama r20/primos_cofactores, versiones 163/15/340. Prueba escrita de autor. Los controles numéricos usan aritmética racional. Se indican al final las fuentes y el alcance de la comprobación.

## 1. Qué implican los dos cortes

Un conjunto finito de enteros es **admisible** si deja libre al menos una clase de restos módulo cada primo. Escribamos $I_M=\{1,\ldots,M\}$,
$$
 B^*(M)=\max\{|S|:S\subseteq I_M,\ S\text{ admisible}\},
 \qquad C=\limsup_{M\to\infty}\frac{B^*(M)\log M}{M}.
$$
Sea $A(k)$ el diámetro mínimo de un conjunto admisible de $k$ enteros distintos. La pregunta sobre el diámetro del [problema 1204 de Erdős](https://www.erdosproblems.com/1204) es si $A(k)\sim k\log k$. Es equivalente a $C=1$.

Para el [problema 688](https://www.erdosproblems.com/688), denotemos por $E$ el límite superior de los exponentes $\varepsilon_n$ del [proyecto](../../../RealBridge.lean). La [cota general](../../../Baseline.lean) es $E\le 1/e$. Probaré las implicaciones
$$
\begin{aligned}
 E=1/e &\ \Longrightarrow\ C>1.16125
      \ \Longrightarrow\ \liminf_{k\to\infty}\frac{A(k)}{k\log k}<0.8612,\\
 C\le1.009 &\ \Longrightarrow\ E\le0.35998,\\
 C=1 &\ \Longrightarrow\ E\le0.35895.
\end{aligned}                                                    \tag{1}
$$
En particular, **o bien $E\le0.35998$, o bien $C>1.009$**. Si $E\ge0.36$, el diámetro normalizado tiene límite inferior estrictamente menor que $1000/1009$. Nada de esto establece cuál de las alternativas se cumple. Los §§6–7 dan consecuencias sobre el divisor fijo que no presuponen una cota sobre $C$.

Para comprobar la inversión, se tiene $B^*(M)\ge k$ si y solo si $A(k)\le M-1$, por traslación y paso a un subconjunto. Cualesquiera $k$ primos distintos mayores que $k$ son admisibles. El teorema de los números primos da $k-1\le A(k)\le(1+o(1))k\log k$ y $B^*(M)\ge(1-o(1))M/\log M$. En consecuencia $\log A(k)\sim\log k$ y $\log B^*(M)\sim\log M$. Sustituyendo $M=A(k)+1$ en una dirección y $k=B^*(M)$ en la otra, se obtiene
$$
 \liminf_{k\to\infty}\frac{A(k)}{k\log k}=\frac1C .                    \tag{2}
$$
Se puede leer $1/\infty=0$. No se necesita una cota superior previa de criba.

## 2. De una asignación arbitraria a un conjunto admisible

Para $1/2<a<1$, consideremos una clase por cada primo $M^a<p\le M$. Sea $R$ el conjunto de sitios de $I_M$ no tocados. En la notación de [B-356](../umbral_general_lean/alcance.md), el límite superior de la máxima proporción libre es $1-F_{a,1}$. Para todo $2\le H\le3$ fijo escribo
$$
 c=(1-a)/H,\qquad Y=M^c,\qquad
 D_H(a)=e^{-\gamma_{\rm E}}\int_0^H\frac{\rho(y)}{1-cy}\,dy ,
$$
donde $\gamma_{\rm E}$ es la constante de Euler y $\rho$ es la función de Dickman, cuya parte necesaria se calcula en el §3. La afirmación central es uniforme en $R$ y en las clases,
$$
 B^*(M)\ \ge\ (D_H(a)+o(1))\frac{|R|}{\log M},
 \qquad C\ \ge\ D_H(a)(1-F_{a,1}).                                \tag{3}
$$

El procedimiento usa la selección de enteros con un factor primo grande y cofactor liso del §3 de [Ke Yu](https://doi.org/10.5281/zenodo.25472547). Aquí las clases de los primos grandes ya vienen impuestas. Para conservar una parte de **cualquier** $R$, elegimos un mismo entero $h$ uniformemente en $\{M,\ldots,2M-1\}$. Tomamos los $x\in R$ con
$$
 x+h=dq,\qquad d\le Y^H=M^{1-a},\quad
 \text{todos los primos de }d\text{ son }\le Y,\qquad q\text{ primo}. \tag{4}
$$
Se admite $d=1$. Siempre $x+h>M$, por lo que $q>M^a>Y$ y la representación es única. Se admite $q>M$. Llamemos $R_h$ al conjunto seleccionado. Para cada $x$ fijo, la cantidad de traslaciones que lo seleccionan, si $x\in R$, es
$$
 \sum_{d}\left(\pi((x+2M-1)/d)-\pi((x+M-1)/d)\right)
  =(1+o(1))M\sum_d\frac1{d\log(M/d)}.                              \tag{5}
$$
Los $d$ son los de (4). La diferencia se toma en extremos entre $M/d$ y $3M/d$, separados por $M/d\ge M^a$. El teorema de los números primos en ambos extremos da el error relativo uniforme. Por el §3, el lado derecho es
$$
 \left(c\int_0^H\frac{\rho(y)}{1-cy}\,dy+o(1)\right)M.
$$
Basta ahora fijar un $h$ con $|R_h|$ al menos igual a su media. Los $x\in R_h$ ya omiten una clase por primo $p>M^a$ por la definición de $R$ y porque $p>M$ es automático. Para $Y<p\le M^a$ omiten $-h\bmod p$ por (4).

Por último, para cada primo $p\le Y$, quitamos una de sus $p$ clases elegida uniformemente, de modo independiente entre primos. Cada $x\in R_h$ sobrevive con probabilidad
$$
 \prod_{p\le Y}(1-1/p)=\frac{e^{-\gamma_{\rm E}}+o(1)}{c\log M}
$$
por el teorema del producto de Mertens. Los puntos supervivientes forman un conjunto admisible. Alguna realización alcanza la media y se obtiene (3). No se exige independencia entre los sucesos de supervivencia de distintos puntos.

## 3. La suma sobre los cofactores

Doy el cálculo para que la única información asintótica necesaria sobre los primos sea clásica. Para toda función continua $f$ en $[0,H]$,
$$
 \frac1{\log Y}\sum_{\substack{d\le Y^H\\ p\mid d\Rightarrow p\le Y}}
 \frac{f(\log d/\log Y)}d
 \ \longrightarrow\ \int_0^H f(y)\rho(y)\,dy .                       \tag{6}
$$
Aquí y en las sumas sobre divisores primos la letra $p$ siempre denota un primo. El peso armónico de los enteros $m$ con $\log m/\log Y\le v$, dividido por $\log Y$, tiende a $v$ en $[0,H]$. El peso $\sum_{Y<p\le Y^v}1/p$ tiende a $\log v$ para $1\le v\le H$, por Mertens. Para exigir (6) basta excluir la presencia de primos mayores que $Y$. Hay a lo sumo dos distintos en cualquier entero hasta $Y^H$.

Al restar los múltiplos de $p$ se escribe $d=pm$. Al reponer los de $pr$ se usa $d=prm$ y la mitad de la suma ordenada en primos distintos $p,r>Y$. El término diagonal añadido al permitir $p=r$ es $O_f(\sum_{p>Y}p^{-2})=o(1)$ tras normalizar. Las sumas se convierten en integrales respecto de $dv$, $ds/s$ y $dt/t$ con variables $v=\log m/\log Y$, $s=\log p/\log Y$, $t=\log r/\log Y$. Basta aproximar por cajas, pues las fronteras de las regiones $v+s\le H$, $v+s+t\le H$ tienen medida cero. Agrupando por $y=\log d/\log Y$ resulta la densidad
$$
 \rho(y)=1-\int_{1<s\le y}\frac{ds}s+
       \frac12\iint_{s,t>1,\ s+t\le y}\frac{ds\,dt}{st}.
$$
La última integral con su factor tiene derivada $\log(y-1)/y$ para $2<y<3$, al integrar $1/(2s(y-s))$ entre $1$ e $y-1$. De aquí
$$
 \rho(y)=
 \begin{cases}
 1 & 0\le y\le1,\\
 1-\log y & 1\le y\le2,\\
 1-\log y+\displaystyle\int_2^y\frac{\log(w-1)}w\,dw & 2\le y\le3 .
 \end{cases}
$$
Es no negativa por (6) para $f\ge0$ y satisface $y\rho'(y)=-\rho(y-1)$ entre $1$ y $3$, fuera de los extremos de los tramos. En (5) aplicamos (6) a $f(y)=(1-cy)^{-1}$, cuyo denominador es al menos $a$. El factor adicional $c$ es $\log Y/\log M$.

## 4. Certificados para $D_H$

Pongo $E_0=0.561459<e^{-\gamma_{\rm E}}$. Para $H=8/3$ o $3$ se usan intervalos racionales para los momentos $J_k=\int_0^H y^k\rho(y)\,dy$. Si $R_0=H-1$, la expresión para $\rho$ hasta 2 da
$$
 I_j=\int_0^{R_0} y^j\rho(y)\,dy
 =\frac{R_0^{j+1}(1-\log R_0)+(R_0^{j+1}-1)/(j+1)}{j+1}.
$$
Por partes, usando la derivada del §3,
$$
 J_k=\frac{H^{k+1}\rho(H)+\sum_{j=0}^k {k\choose j}I_j}{k+1}.
$$
Para $a=0.582>1/(e-1)$ y $H=8/3$, la serie geométrica truncada da
$$
 D_{8/3}(0.582) \ \ge\ E_0\sum_{k=0}^{11} c^k J_k
       \ >\ 1.16125 .                                                \tag{7}
$$
Si $E=1/e$, [B-356](../umbral_general_lean/informe.md) obliga a $F_{a,1}=0$ para cada $a>1/(e-1)$, $a<1$, pues cualquier minoración positiva daría mejora estricta. Así (3), (7) y (2) prueban la primera línea de (1).

Para las dos líneas restantes interesa todo un intervalo de valores de $a$. Tomo $H=3$, $w_v(y)=\sum_{k=0}^3(vy)^k$. Al aplicar Cauchy–Schwarz con la medida $\rho(y)\,dy$ a $1/\sqrt{1-cy}$ y $w_v(y)\sqrt{1-cy}$, resulta
$$
 \frac1{D_3(a)}
 \le
 \frac{\int_0^3(1-y/3+ay/3)w_v(y)^2\rho(y)\,dy}
 {E_0\left(\int_0^3 w_v(y)\rho(y)\,dy\right)^2}
 \le A+B a .                                                       \tag{8}
$$
Se certifican **por separado** el término independiente y la pendiente con los momentos $J_0,\ldots,J_7$. Para todos los $1/2<a<1$ valen las dos filas siguientes.

| $v$ | $A$ | $B$ |
|---|---|---|
| $1/8$ | $0.6458$ | $0.37645$ |
| $1/20$ | $0.6698$ | $0.34372$ |

Con $C\le C_0$, (3) da $F_{a,1}\ge1-C_0(A+B a)$ en cada una.

### Redondeos reproducibles

Los intervalos de [verificar.py](verificar.py) no dependen de operaciones de coma flotante. Para $1\le x\le4$ se desarrolla $\log x$ en $z=(x-1)/(x+1)$ hasta $2z^{71}/71$ y se acota el resto por $2z^{73}/(73(1-z^2))$. Para el término final de $\rho(H)$, el cambio de variable $z=(w-2)/w$ da el integrando $\log((1+z)/(1-z))/(1-z)$. Su integral hasta $Z=(H-2)/H$ es
$$
 2\sum_{k\ge2}\frac{Z^k}k\sum_{\substack{1\le j<k\\j\ {\rm impar}}}\frac1j .
$$
Se corta en $k=24$, con resto a lo sumo $2Z^{25}/(1-Z)$. Para verificar $E_0$ se usa $n=4096$ y
$$
 \sum_{j=1}^n\frac1j-\log n-\gamma_{\rm E}
 =\sum_{j=n}^{\infty}\left(\log(1+1/j)-\frac1{j+1}\right)
 >\sum_{j=n}^{\infty}\frac1{2(j+1)^2}>\frac1{2(n+1)}.
$$
La primera desigualdad sale integrando $1/x-1/(j+1)$ entre $j$ y $j+1$. Se sigue $\gamma_{\rm E}<0.5772157$, y el truncamiento de grado 11 de $\exp(-0.5772157)$ excede $E_0$. También se comprueba $0.582(e-1)>1$ con la suma hasta $1/9!$ y $1.16125\cdot0.8612>1$.

## 5. Integrar las distintas franjas sin duplicar la pérdida

Fijemos $1/3<\lambda<1/2$. En $[1,n]$ se elige una clase por cada primo $n^\lambda<p\le n$. Denotemos por $D(i)$ el número de aciertos en $i$, por $W=\sum_i(D(i)-1)_+$ la pérdida y por $H_n$ el número de huecos. Cada $i$ contribuye una unidad a $W$ por cada acierto salvo el del primo mayor, cuando los hay. Asimismo
$$
 \frac{H_n}n=1-\frac1n\sum_i D(i)+\frac Wn
            =1+\log\lambda+\frac Wn+o(1).                           \tag{9}
$$
El error del redondeo en la cuenta total es a lo sumo $\pi(n)/n$ y la suma recíproca se evalúa por Mertens. Los errores son uniformes en las clases.

Consideremos un intervalo fijo $(s,t]\subseteq(\lambda,1/2)$ de exponentes, donde se permite $s=\lambda$. Ponemos $a=t/(1-t)\in(1/2,1)$. Para un primo $n^s<p\le n^t$, la sucesión de sitios acertados por $p$ empieza en su representante $r_p\in[1,p]$ y tiene términos $r_p+(j-1)p$. Prolongando hasta $M=\lfloor n/p\rfloor+1$ índices se añade a lo sumo un término. Tenemos $M\le n$ para $n\ge2$ y
$$
 p\le n^t\le(n/p)^a\le M^a .
$$
Todos los primos $M^a<q\le M$ están en la familia real y son mayores que $p$. El acierto por $q$ en la sucesión equivale a
$$
 j\equiv 1+(r_q-r_p)p^{-1}\pmod q.
$$
Por tanto, si $F_{a,1}\ge f(a)$, al menos $(f(a)-o(1))M-1$ aciertos de $p$ van seguidos en el mismo sitio por un primo mayor. El $o(1)$ puede hacerse uniforme en la franja, pues $M\ge n^{1-t}$ y la definición de límite inferior exige la cota para **todos** los tamaños grandes. Sumar en $p$ da una contribución normalizada de al menos $f(a)\log(t/s)+o(1)$ a $W/n$. El conteo es por primo menor y sitio. Un sitio con varios primos mayores se cobra una vez por cada primo menor que se ha contado.

En cada intervalo de exponentes $(u,v]$ subdivido en un número finito de intervalos de esa forma. Puedo sumar los resultados porque los primos menores de las filas son distintos. Para la función continua $f(a)=1-C_0(A+B a)$, paso primero al límite inferior en $n$ y después afino las particiones. La suma que se puede cobrar en ese intervalo está minorada en el límite por
$$
 \int_u^v \left(1-C_0\left(A+B\frac{x}{1-x}\right)\right)\frac{dx}{x}
 =(1-C_0 A)\log(v/u)-C_0B\log((1-u)/(1-v)).                         \tag{10}
$$
No hace falta uniformidad simultánea en todos los exponentes reales. Usamos la primera fila de (8) para $(\lambda,0.423]$ y la segunda para $(0.423,r]$. La suma de (10) en ambos intervalos más $1+\log\lambda$ de (9) da los siguientes márgenes estrictos.

| $\lambda$ | $C_0$ | $r$ | Minoración de $\liminf H_n/n$ |
|---|---|---|---|
| $0.35998$ | $1.009$ | $0.483$ | $>43/10^6$ |
| $0.35895$ | $1$ | $0.489$ | $>79/10^6$ |
| $0.36$ | $1.009$ | $0.483$ | $>91/10^6$ |

El cálculo racional está en la función `margins` del programa. La cota es uniforme, así que para todo $n$ grande ni siquiera usando todos los primos del corte hay cobertura. Un corte mayor usaría un subconjunto. De aquí $E\le\lambda$ y se completan las dos últimas líneas de (1).

## 6. Consecuencia para el divisor fijo al escoger el centro

Mantengo la notación de [B-357](../denominadores_intervalos/alcance.md),
$$
 N(T)=\gcd_{z\in\mathbb Z}\ \prod_{x\in T}(z-x),\qquad
 \Gamma(t)=\liminf_{M\to\infty}
 \min_{\substack{T\subseteq I_M\\ |T|=\lfloor tM\rfloor}}
 \frac{\log N(T)}{M\log M}.
$$
Sea $u=1-F_{a,1}>0$. En una subsucesión de tamaños tomemos $R$ como en el §2 con $|R|/M\to u$. Para $0<t\le u(-\log a)$ afirmo que
$$
 \Gamma(t)\le u\,g(t/u),\qquad g(s)=s+e^{-s}-1.                       \tag{11}
$$
La selección con un solo traslado debe controlar tanto el número de puntos como los logaritmos. Doy una justificación elemental de ese paso.

### 6.1. Dos medias con la misma traslación

Sea $1/2<b<1$ fijo y $|\alpha_q|\le1$ para $M^b<q\le M$ primo. Definamos
$$
 Z(m)=1_{1\le m\le3M}
   \sum_{M^b<q\le M}\alpha_q(1_{q\mid m}-1/q),\qquad
 e(\theta)=\exp(2\pi i\theta).
$$
Afirmo que, uniformemente en esos pesos,
$$
 \sup_{\theta\in\mathbb R}
    \left|\sum_m Z(m)e(m\theta)\right|=o(M).                         \tag{12}
$$
Fijar $0<\eta<\min(1-b,1/4)$. Quitar $q>M^{1-\eta}$ cuesta a lo sumo $6M\sum_{M^{1-\eta}<q\le M}1/q=O(\eta M)+o(M)$ por Mertens. Para lo restante, usar la aproximación de Dirichlet $|\theta-k/r|\le1/(rQ)$, $(k,r)=1$ y $1\le r\le Q=\lceil2M^{1-\eta}\rceil$. La distancia al entero más próximo se denota por $\|\cdot\|$.

* Si $r=1$ y $\|\theta\|\le M^{-1+\eta/2}$, las sumas parciales de $1_{q\mid m}-1/q$ son de módulo a lo sumo 1. La sumación por partes cuesta $O(1+M\|\theta\|)$ por primo y $O(M^{1-\eta/2})$ en total. Si $r=1$ y $\|\theta\|>M^{-1+\eta/2}$, se tiene $q\|\theta\|\le1/2$. La serie geométrica de los múltiplos cuesta $O(1/(q\|\theta\|))$ y lo mismo la parte constante. La suma es $O_b(M^{1-\eta/2})$.
* Para $r\ge2$ se tiene $\|\theta\|\ge1/(2r)$, por lo que todas las partes constantes juntas cuestan $O_b(r)=o(M)$. Si $2\le r\le M^{\eta/2}$, cada primo $q$ retenido es mayor que $r$ y por ello $\|q\theta\|\ge1/(2r)$. Las progresiones cuestan $O(r M^{1-\eta})=o(M)$.
* Si $r>M^{\eta/2}$, en un bloque $P<q\le2P$ de la zona retenida acotamos la suma de módulos sobre los primos por la de todos los enteros del bloque que respeten el corte. Cuesta
$$
 \ll (1+P/r)(M/P+r\log(2r)).
$$
  En efecto, por cada $r$ enteros consecutivos, $kq\bmod r$ recorre los restos y la desviación $|q(\theta-k/r)|$ es a lo sumo $1/(2r)$. La clase cero cuesta $O(M/P)$ y los demás términos se suman armónicamente con el límite de la serie geométrica. Un bloque incompleto se acota igual. Al desarrollar el producto aparecen $M/P$, $M/r$, $r\log(2r)$ y $P\log(2r)$. Con $P\gg M^b$ y $P\le M^{1-\eta}$ todos son $o(M/\log M)$ para $\eta$ fijo.

Después de los $O(\log M)$ bloques se toma primero $M\to\infty$ y luego $\eta\downarrow0$. Esto prueba (12). Ahora Parseval, aplicado a la convolución de $1_{-R}$ y $Z$ en los enteros, da
$$
 \sum_{h\in\mathbb Z}\left|\sum_{x\in R}Z(x+h)\right|^2
     \le |R|\sup_\theta\left|\sum_m Z(m)e(m\theta)\right|^2=o(M^3).
$$
Por tanto entre $M\le h<2M$ existe un mismo $h$ con error $o(M)$ en cada una de dos listas de pesos, sumando antes los dos cuadrados. No se requiere que $R$ sea un intervalo. Esta prueba solo usa una cota para sumas exponenciales lineales. La uniformidad de orden superior de [B-140](../franjadiv/alcance.md) no se utiliza.

### 6.2. La evaluación en un sitio exterior

Pongo $s=t/u$ y $b=e^{-s}\in[a,1)$. Tomo los pesos $1$ y $1-\log q/\log M$. Para el mismo $h$ del apartado anterior, selecciono los $x\in R$ con un factor primo $M^b<q\le M$ de $x+h$. En $[1,3M]$ no puede haber dos de esos factores para $M$ grande. El cociente $d_x=(x+h)/q$ es un entero positivo. Si $T'$ es esta selección, por Mertens y la convergencia de las sumas ponderadas,
$$
 \frac{|T'|}{M}=u\int_b^1\frac{dv}v+o(1)=t+o(1),\qquad
 \sum_{x\in T'}\frac{\log d_x}{M\log M}
 \le u\int_b^1(1-v)\frac{dv}v+o(1)=u g(s)+o(1).
$$
Se usó $x+h<3M$ para la segunda cota. Como $t\le u\log 2<u$, se añaden o quitan $o(M)$ puntos dentro de $R$ hasta obtener $|T|=\lfloor tM\rfloor$. Ningún primo $q>M^a$ divide $N(T)$. En efecto, si $q\le M$, se evalúa en un resto libre de $R$ y, para $q>M$, se usa $|T|<q$. Al evaluar en $z=-h$ y cancelar los factores coprimos,
$$
 N(T)\mid
 \prod_{x\in T\cap T'} d_x\prod_{x\in T\setminus T'}(x+h).
$$
El coste añadido es $o(M\log M)$ y queda demostrado (11). Si $E=1/e$, para cualquier $0<t<\log(e-1)$ podemos elegir $a>1/(e-1)$ con $a<e^{-t}$. Como entonces $u=1$, resulta $\Gamma(t)\le t+e^{-t}-1$.

## 7. Una cota más fuerte para tamaños pequeños

Con los mismos $a,H,c$ de (3), $u=1-F_{a,1}>0$ y $D=D_H(a)$,
$$
 0<t\le u cD\qquad\Longrightarrow\qquad
       \boxed{\quad\Gamma(t)\le\frac{t^2}{2uD}.\quad}                \tag{13}
$$
La ventaja de (13) aparece ya en el coeficiente cuadrático. En (11) este coeficiente es $1/(2u)$.

### 7.1. El coste local y sus potencias

En los tamaños de la subsucesión del §6, por (5) existe $h$ con $|R_h|\ge(\beta+o(1))M$ donde $\beta=u c e^{\gamma_{\rm E}}D$. Elijo $S\subseteq R_h$ de cardinal $\min(|R_h|,\lfloor\beta M\rfloor)$, de modo que $|S|/M\to\beta$. Para todo $T\subseteq S$ y cada primo $p>Y$ hay una clase sin elementos de $T$ y por ello $v_pN(T)=0$. Para $p\le Y$ fijemos un resto $z_p$, y definamos
$$
 V_x=\sum_{\substack{p\le Y\\x\equiv z_p\bmod p}}\frac{\log p}{\log M}.
$$
Si $m_p$ es el número de puntos de $T$ en ese resto, entonces $v_pN(T)\le p m_p/(p-1)$. Para verlo, elijamos un exponente entero $K>v_pN(T)$ y un resto uniforme módulo $p^K$ que levante $z_p$. Sumemos, para cada raíz, su valuación truncada a $K$. La suma siempre es al menos $v_pN(T)$, incluso si hay una evaluación nula. Su esperanza es $m_p\sum_{j=0}^{K-1}p^{-j}$. Por tanto, uniformemente en todas las elecciones,
$$
 \log N(T)\le(\log M)\sum_{x\in T}V_x+
     \sum_{p\le Y}(M/p+1)\frac{\log p}{p-1}
 \le(\log M)\sum_{x\in T}V_x+O(M).                                  \tag{14}
$$

### 7.2. Distribución de los costes pequeños

Elegimos los $z_p$ uniformes e independientes. Para un $x$ fijo y $0\le \ell\le c$, multiplicando las probabilidades de los aciertos y los fallos,
$$
 \Pr(V_x\le\ell)
 =\prod_{p\le Y}(1-1/p)\sum_{d\le M^\ell}\frac{\mu^2(d)}{\varphi(d)}
 \ \longrightarrow\ e^{-\gamma_{\rm E}}\ell/c.                      \tag{15}
$$
Aquí $\mu$ es la función de Möbius y $\varphi$ la indicatriz de Euler. El producto de los primos que aciertan es libre de cuadrados, y todo primo de un $d\le M^\ell$ está en la lista. Para el equivalente de la suma, la función $\mu^2(d)/\varphi(d)$ es la convolución de $1/d$ con la función multiplicativa $g_0$ determinada por
$$
 g_0(p)=1/(p(p-1)),\quad g_0(p^2)=-1/(p(p-1)),\quad
 g_0(p^j)=0\quad(j\ge3).
$$
La serie de $|g_0|$ converge y $\sum g_0=1$, por los productos de Euler. Sumando la serie armónica en la convolución y aplicando convergencia dominada tras dividir por $\log X$, se obtiene $\sum_{d\le X}\mu^2(d)/\varphi(d)\sim\log X$. En $\ell=0$ basta el producto de Mertens.

La media empírica $M^{-1}\sum_{x\in S} f(V_x)$ de una función acotada y de Lipschitz se concentra alrededor de su esperanza. Cambiar solo $z_p$ modifica la media a lo sumo en
$$
 2\,{\rm Lip}(f)(1/p+1/M)\frac{\log p}{\log M}.
$$
Por independencia, la varianza está acotada por la suma de los cuadrados de esas cantidades. En efecto se pueden revelar los restos en orden y sumar las varianzas de las diferencias ortogonales de las esperanzas condicionales sucesivas. El resultado es $o(1)$ por la convergencia de $\sum_{p}(\log p)^2/p^2$ y $Y\le M$. Las indicatrices y los costes recortados en (15) se aproximan mediante rampas. En el extremo $\ell=c$ hay que controlar también la masa justo por encima. Para $0<\delta<1-c$, al ampliar la suma de (15) a **todos** los $d\le M^{c+\delta}$ se obtiene una cota superior para $\Pr(V_x\le c+\delta)$, con límite superior a lo sumo $e^{-\gamma_{\rm E}}(c+\delta)/c$. Por tanto no hay masa límite adicional pegada al extremo. En el otro extremo se usa que los costes son no negativos y que (15) tiende a cero en cero.

Fijamos $\ell=t/(uD)\le c$. Las dos medias para $1_{V_x\le\ell}$ y $V_x1_{V_x\le\ell}$ convergen en probabilidad a
$$
 \beta e^{-\gamma_{\rm E}}\ell/c=t,\qquad
 \beta e^{-\gamma_{\rm E}}\ell^2/(2c)=t^2/(2uD).
$$
Podemos elegir los mismos restos de modo que los dos errores sean $o(1)$, por ejemplo por una sucesión de tolerancias tendente a cero suficientemente despacio. Para ajustar el tamaño exacto de $T$ hay holgura, pues $t\le\beta e^{-\gamma_{\rm E}}<\beta$ y $\sum_{x\in S}V_x\ll M$ uniformemente, sumando $(M/p+1)\log p/\log M$ y usando Mertens. Quedan, si hacen falta, una proporción positiva de sitios de coste acotado para añadir $o(M)$ puntos. Quitar puntos solo reduce la suma. Ahora (14) da (13).

### 7.3. Qué bastaría demostrar en la dirección inversa

* Si $E=1/e$, (7) y (13) dan para **todo** $0<t\le0.18$
$$
 \Gamma(t)\le\frac{t^2}{2D_{8/3}(0.582)}
       <\frac{t^2}{2\cdot1.16125}<0.43058\,t^2 .
$$
  Aquí $u=1$ y $cD>0.182$. En consecuencia bastaría $\Gamma(t)\ge0.43058\,t^2$ para un solo $t$ de ese intervalo.
* Para cualquiera de las tres filas de la tabla del §5 basta sustituir la hipótesis $C\le C_0$ por la existencia de un solo $0<t\le0.014$ con $\Gamma(t)>t^2/(2C_0)$. En efecto, tomamos $H=3$ y cada $a=x/(1-x)$ necesario para (10). De $uD_3(a)>C_0$ se seguiría $u c D_3(a)>c C_0>0.014$ incluso en $x=r$. Esto contradice (13). Así $u\le C_0/D_3(a)$ y el resto de la prueba del §5 es idéntico. La hipótesis de coste no requiere que $C$ esté acotada por $C_0$.

Estos criterios **no prueban** las minoraciones de $\Gamma(t)$. La vía de los tamaños pequeños de conjunto se contrasta por separado con las asignaciones de bajo coste.

## 8. La desviación se extendería a intervalos enteros de tamaños

No se necesita una sucesión distinta para cada diámetro. Si $E=1/e$, para $a_0=0.582$ existe una sucesión $M_j\to\infty$ con $|I_{M_j}\setminus R_j|=o(M_j)$ en (3), pues $F_{a_0,1}=0$. Fijemos $a_0<a<1$ y $\theta=a_0/a$. En **cada** longitud entera $M_j^\theta\le L\le M_j$ se pueden elegir clases para los primos $L^a<p\le L$ con solo $o(L)$ sitios tocados, uniformemente en $L$. En efecto, $L^a\ge M_j^{a_0}$. De los $\lfloor M_j/L\rfloor$ bloques disjuntos completos de longitud $L$ uno tiene proporción tocada a lo sumo $2|I_{M_j}\setminus R_j|/M_j$. Se traslada ese bloque a $I_L$ y se trasladan los residuos correspondientes. Se pueden usar bloques distintos para distintas longitudes.

Por (3), $B^*(L)\log L/L\ge D_{8/3}(a)-o(1)$ en todo el intervalo, pues los errores del §2 tienden a cero con la longitud más corta. Para $0<r<1$ con $rD_{8/3}(a)>1$, sea
$$
 \mathcal K_r=\{k\ge2:A(k)<r k\log k\}.
$$
Fijado $\theta<\theta'<1$, todos los enteros $M_j^{\theta'}\le k\le M_j/\log M_j$ están en $\mathcal K_r$ para $j$ suficientemente grande. Basta usar $L=\lfloor r k\log k\rfloor$ y $B^*(L)\ge k$, pues $\log L/\log k\to1$ uniformemente y $A(k)\le L-1$. En particular,
$$
 \limsup_{X\to\infty}\frac{|\mathcal K_r\cap[1,X]|}X=1,\qquad
 \limsup_{X\to\infty}\frac1{\log X}\sum_{\substack{k\le X\\ k\in\mathcal K_r}}\frac1k
 \ \ge\ 1-\theta .                                                  \tag{16}
$$
Para la segunda afirmación se toma $X=M_j/\log M_j$ y luego $\theta'\downarrow\theta$. Son límites superiores. El argumento no da densidad inferior positiva.

| $a$ | Cota estricta inferior para $D_{8/3}(a)$ | $r$ | $1-\theta$ |
|---|---|---|---|
| $0.6$ | $1.1508$ | $0.869$ | $3/100$ |
| $0.65$ | $1.1235$ | $0.891$ | $34/325$ |
| $0.75$ | $1.0743$ | $0.931$ | $28/125$ |
| $0.9$ | $1.0113$ | $0.989$ | $53/150$ |

La verificación por momentos es la de (7) con $a$ cambiado. Una posible refutación de $E=1/e$ consistiría en descartar la frecuencia de **una** fila de (16). Esto permitiría tamaños excepcionales en los que el diámetro es menor de lo previsto.

## 9. Qué usa el argumento y qué falta

El resultado abierto que trataría primero es excluir los bloques de tamaños del §8 o acotar por abajo el coste del §7.3. En ambos casos haría falta una propiedad de los conjuntos de enteros. Maximizar el tamaño en ejemplos finitos, o producir satisfactoriamente una elección de clases, no establece una cota sobre todas las elecciones. Las condiciones de (1) son implicaciones. En particular, el mero hecho de que $A(k)<k\log k$ para todo $k$ grande es compatible con $C=1$.

* En [Ke Yu, *Admissible tuples of diameter less than k log k*](https://doi.org/10.5281/zenodo.25472547), 21 de diciembre de 2026, §§1–3, se eligen las clases grandes y se usa un primo grande con cofactor liso y residuos no nulos por debajo del corte. Su ganancia relativa tiende a cero. La franja del §2 de ese trabajo tiene extremo inferior $M^{1-o(1)}$, diferente de $M^{0.582}$. Aquí el traslado de (5) permite empezar con clases grandes **impuestas** y obtener una desigualdad en función de su proporción libre. Se usan todas las clases pequeñas equiprobables. El texto se consultó como antecedente. Ningún resultado de ese artículo es premisa de (1).
* En [Ke Yu, *Pairing terms of equal least common multiple in an interval sieve*](https://doi.org/10.5281/zenodo.25472569), pág. 1, se enuncia la cota $2M/(\log M+4.50)$ para $M$ grande. El coeficiente principal 2 queda lejos del supuesto $1.009$ de (1). [Yi Yu, *Erdős Problem 1204: Comparing the Minimum Diameter and Mean of Admissible Tuples*](https://doi.org/10.5281/zenodo.24701308), teorema 1, compara el diámetro con la media. En (2) solo usamos el diámetro. Se consultaron los enunciados, sin auditar los artículos ni sus formalizaciones.
* Se usa la implicación de [B-356](../umbral_general_lean/alcance.md) para el caso de igualdad en $1/e$. La integración de (10) se ha escrito aquí directamente. La traslación de [B-139](../centrodil/alcance.md) busca reparar una cobertura tras bajar el corte. En (3) se preserva el conjunto libre de una familia impuesta, y en (11) se eligen puntos en función de su coste con un único centro exterior. La dirección del mínimo es importante.
* [El control local](verificar.py) certifica los logaritmos, los momentos, los umbrales de (7), (8), (10), (13), (16) y los redondeos. En tamaños entre 11 y 729 prueba la unicidad, coteja 1.887 recuentos de traslaciones y 501 elecciones de clases pequeñas y comprueba la divisibilidad tras cancelar factores en 237 casos. En tamaños hasta 11 contrasta admisibilidad y divisor 1. Se alteran seis parámetros en el control negativo. Los ensayos no sustituyen los pasos de límite. Pasaron también los controles previos de B-357, B-356, B-139 y B-140.
* La prueba de autor de los §§1–8 se entrega para revisión independiente. El único enlace aquí utilizado con una formalización del proyecto es [la transferencia en Lean](../../../RowFraction.lean). La construcción, los límites y los certificados de este informe aún no se han formalizado.

Huellas SHA-256 de los documentos externos consultados, en el orden de las tres referencias.

~~~
04081ddbac9b14c5ca91804151a16e317c219f140015662ab7f8ba47442393b0  Ke Yu, Admissible tuples
2ab7c41a9640f6a02824cb82066c116d5ff5ae69a345d4cc5a27f1715b2291aa  Ke Yu, Pairing terms
317de30020a5c67394964bf57a7ff9b76841bce24e3ce41b2957af8f9fa7360b  Yi Yu, Erdős Problem 1204
~~~

Huellas de las fuentes locales de la ficha y del verificador.

~~~
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
e3fa75d267b3f9a342da2abfdfc9e673795562f1f22e77e8bf60e30270d9e91d  research/packets/denominadores_intervalos/alcance.md
c83717b55378949d32e950fcdc3dd10bb53f79add72902515574e20a52208d3c  research/packets/denominadores_intervalos/informe.md
3a316219cf59d7a26e742a7ac34d1e928737d6971fa40c40f72177685d161c02  research/packets/umbral_general_lean/alcance.md
b1c4d1a5b3f5a513b3428a7fafaa1efe5154c32e717b6b1a4260cf0732367e30  research/packets/umbral_general_lean/informe.md
cd5241dbdf949786748446d0f9f5890e1e2daefe23c92003c1b5b81f61d693a8  research/packets/centrodil/alcance.md
2721aa4b7516ef8c33f8363f4d943bca27c4d7e58a82d7aba884872adcd8c116  research/packets/centrodil/informe.md
b850b273c4ef4a5660e9fb3ec1c3a84aaa5e41f9ea84c30dd060e357681665a4  research/packets/franjadiv/alcance.md
5cca51f99643bf671ea6cdd9cc921e58b40226c54b337b5449adc3e2fd06bb11  research/packets/primos_cofactores/verificar.py
~~~
