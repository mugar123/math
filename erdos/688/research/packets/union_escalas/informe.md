# B-339 · La unión de las filas bajo un conjunto arbitrario de traslaciones

Orquestador de Codex, lote 230 del 27 de diciembre de 2026 UTC. Base de reserva 88ce32acbd852ea247cca50464d4af26a9974b19, copia 44b03c8172d06c70c504ada223ea699a385434dc de la rama r20/union_escalas. Versiones 137/15/288. Prueba escrita de autor.

## 1. Enunciado

Sean $1/2<a<1$, $M$ entero, $I=[1,M]\cap\mathbb Z$, y
$$
 P=M^a,\qquad K=M/P,\qquad D=P^2/M,\qquad c_a=\frac{2a}{2a-1}.
$$
Aquí $D$ es una escala de cardinalidad, no un grado. Elijo una clase $z_p\bmod p$ por primo $P<p\le M$. Denoto sus sitios de $I$ por $X_p$ y su unión por $U$. Las traslaciones son enteras.

**Teorema.** Sean $T$ no vacío, $L=M-\operatorname{diam}T>0$, $J=\bigcap_{t\in T}(I+t)$. Para toda elección de las clases y de $T$ con $L/M$ acotado inferiormente por una constante positiva,
$$
 \boxed{\quad \frac{|J\cap (U+T)|}{L}\ \ge\
        \frac{1}{1+c_aP^2/(L|T|)}-o(1).\quad}                            \tag{1}
$$
La estimación es uniforme. $T$ puede depender de todas las clases. Basta usar las filas para $P<p\le HP$ con $H>1$ fijo. Si $|T|/D\to\infty$ se ocupa $1-o(1)$ de $J$. Se puede exigir una franja fija arbitrariamente estrecha.

En particular, para $M=N^3$ y $N\to\infty$, con primos $N^2<p\le N^3$ resulta
$$
  |T|\ge N,\quad\operatorname{diam}T=o(N^3)
       \quad\Longrightarrow\quad |U+T|\ge(1/5-o(1))N^3 .                \tag{2}
$$
Con $\lceil 2N/3\rceil$ traslaciones y ese mismo diámetro se obtiene $1/7-o(1)$ de la longitud. El $1/7$ de [B-336, §1](../umbral_filas/informe.md) se pide **para $U$ sola**. Por tanto (2) no da todavía la conclusión de B-336. Aquí y abajo todas las uniones son ordinarias. En (1) no se reúnen los extremos del intervalo en un círculo.

### Por qué investigar esta cuestión

La fórmula (17) de B-336 permite trabajar solo en cubos. Intenté primero restringir cada fila completa a bloques cortos, para conservar el mismo exponente y conseguir una densidad local positiva. Si un bloque es más corto que $p$ ya no conserva dos sitios de esa fila. Si se conservan subprogresiones completas pero se comprime el tamaño a $M^\gamma$, el exponente pasa a $a/\gamma$, que cuesta más. Al mantener juntos muchos desplazamientos se obtiene (1). Como ensayo de refutación consideré intervalos desplazados fuera de $I$, conjuntos $T$ con mucha masa de Fourier en arcos racionales y filas concentradas en un centro. Las restricciones sobre $J$ y el tratamiento de los arcos excepcionales son esenciales en esta prueba.

La estimación para $T$ arbitrario se diferencia de [B-324, §6](../descuento_general/informe.md) y [B-330, §§2–3](../vecinos_fijos/informe.md). Ahí se mantienen como sumandos fracciones de una fila de partida y se flexibiliza la lista de otras filas y de sus sitios. Aquí se parte de muchas filas enteras, se permite cualquier forma de $T$ y se obtiene una constante en $|T|\asymp D$. En §7 se explica qué formas de estabilidad quedan excluidas y qué falta para una sola copia.

## 2. El argumento de traslación

Sea $H>1$ fijo y $\mathcal P=\{p\text{ primo}:P<p\le HP\}$. Se usa el teorema clásico de los números primos $\pi(x)\sim x/\log x$. Aplicado a los extremos y por sumación parcial da
$$
 B=\sum_{\mathcal P}1/p\sim\frac{\log H}{\log P},\qquad
 S=\sum_{\mathcal P}p\sim\frac{(H^2-1)P^2}{2\log P},\qquad
 \#\mathcal P\sim\frac{(H-1)P}{\log P}.                                  \tag{3}
$$
Defino en **todos** los enteros
$$
 R(x)=\sum_{p\in\mathcal P}\big(1_{x\equiv z_p\ (p)}-1/p\big),\qquad
      (R*v)(x)=\sum_t v(t)R(x-t).
$$
Para sucesiones de soporte finito uso normas de conteo. Probaré lo siguiente, que admite pesos y traslaciones de ambos signos.

**Lema de traslación.** Sean $A$ un intervalo de a lo sumo $M$ enteros y $v$ una sucesión compleja de soporte de diámetro a lo sumo $M$, con
$\|v\|_1^2\le C D\|v\|_2^2$ para $C$ fijo. Entonces
$$
             \|1_A(R*v)\|_2^2
             \le (c_a+o(1))\,S B\,\|v\|_2^2 .                           \tag{4}
$$
Por dualidad vale también como estimación de la forma bilineal contra funciones cualesquiera en $A$. El error uniforme admite que se elija una fase de módulo uno por primo al definir $R$. Esto incluye la suma de valores absolutos de las contribuciones de cada primo a la forma bilineal. No se altera $B,S$ al introducir estas fases.

**Deducción de (1).** Supongamos primero $|T|\le CD$. En $J$ considero
$$
               F(x)=\sum_{p\in\mathcal P}\sum_{t\in T}1_{x-t\in X_p}
                    =B|T|+(R*1_T)(x).
$$
El promedio $m_F$ en $J$ es $B|T|+O(|T|\,\#\mathcal P/L)=(1+o(1))B|T|$ por el error de una unidad por clase y desplazamiento. La varianza es a lo sumo el error cuadrático contra $B|T|$. Cauchy, aplicado en el soporte de $F$, da por (4)
$$
 \frac{|J\cap(U+T)|}{L}\ \ge\
 \frac{m_F^2}{m_F^2+L^{-1}\sum_{J}|F-m_F|^2}
 \ \ge\ \frac{1}{1+(c_a+o(1))\,S/(B L|T|)} .                          \tag{5}
$$
Por (3), $S/(BP^2)\to (H^2-1)/(2\log H)$, que tiende a uno al hacer $H\downarrow1$. Primero se fija $H$ y se hace tender $M$ a infinito. Pasar a $H$ más pequeño solo retira filas. Si $|T|>CD$, se usa un subconjunto de $\lfloor CD\rfloor$ elementos sobre **el mismo** $J$ y se toma $C$ arbitrariamente grande al final. Esto da el error aditivo uniforme de (1). La especialización (2) usa $c_{2/3}=4$, $D=N$.

### Esquema de (4)

Escribo $e(t)=\exp(2\pi i t)$, $\widehat v(\theta)=\sum_t v(t)e(-t\theta)$, con distancia en $\mathbb R/\mathbb Z$ denotada por $\|\cdot\|_{\mathbb T}$. Para $f$ soportada en $A$, la forma contra $\overline f$ tiene módulo a lo sumo
$$
 \sum_{p\in\mathcal P}\ \sum_{h=1}^{p-1}
       |\widehat f(h/p)|\,|\widehat v(h/p)|/p .                         \tag{6}
$$
Es la expansión exacta de cada clase restando el término constante. La fracción reducida identifica su primo. Por ortogonalidad y $pq>M$ para dos primos distintos de la franja,
$$
 \begin{split}
 \sum_{p,h\ne0}\frac{|\widehat v(h/p)|^2}{p^2}
  &\le\sum_p\frac1p\sum_{t\equiv t'\ (p)} |v(t)v(t')|\\
  &\le B\|v\|_2^2+P^{-1}\|v\|_1^2
   =(B+o(B))\|v\|_2^2 .                                                \tag{7}
 \end{split}
$$
En la última igualdad basta leer una cota superior. En efecto $D/P=1/K=o(B)$. El par de índices distintos solo contribuye a un primo.

La separación simple de las fracciones daría $O_H(P^2)\|f\|_2^2$ para el otro factor cuadrático de Cauchy. Eso pierde un logaritmo en (4). Lo recupero contando los primos dentro de cada arco de longitud comparable a $1/M$ en §3. La cuenta uniforme tiene excepciones que se cargan a $v$ en §4. La prueba de (4) se cierra en §5.

## 3. Cuántas frecuencias de denominador primo caben en un arco muy corto

Fijo una constante
$$
     0<\eta<\min(2a-1,1-a)/10
$$
y llamo excepcionales a los puntos $\beta$ del círculo para los que existen enteros $s,l$ con
$$
      1\le s\le KM^{2\eta},\qquad |s\beta-l|\le M^{2\eta}/P .             \tag{8}
$$
Se puede cambiar el representante de $\beta$ y se puede exigir $\gcd(l,s)=1$ reduciendo la fracción. Sea $\mathcal F$ la lista de fracciones de (6) y $\mathcal F_0$ la sublista de las que no satisfacen (8).

**Cuenta local.** Para $\omega>0$ fijo y cualquier arco de longitud $\omega/M$,
$$
 \#(\mathcal F_0\cap\text{arco})\le
 \left(\frac{2a}{2a-1-\eta}+o(1)\right)\frac{\omega S}{M}.              \tag{9}
$$

### 3.1. La red de los números enteros del arco

Para centro $\alpha$ del arco empleo la red
$$
 \Lambda=\{(m/P,K(m\alpha-h)):m,h\in\mathbb Z\}.
$$
Su covolumen es $K/P=1/D$. Se cuentan primeras coordenadas $m$ primas en la región convexa
$$
       \Omega=\{(u,v):1<u\le H,\ |v|\le\omega u/2\},\qquad
       |\Omega|=\omega(H^2-1)/2.
$$
Puedo contar los dos extremos del arco e incluir más puntos que los que se buscan. Si no hay frecuencias no excepcionales, (9) es inmediata. En el caso restante la longitud $\lambda$ del menor vector no nulo de $\Lambda$ satisface
$$
                               \lambda\ge M^\eta/D.                    \tag{10}
$$
En efecto, un vector más corto no puede tener $m=0$ y, cambiando de signo, tendría $0<m\le KM^\eta$ y $|m\alpha-h|\le M^\eta/P$. Para cada $\beta$ del arco se sumaría a esta última cota a lo sumo $\omega M^\eta/(2P)$, suficiente para (8) cuando $M$ es grande.

Sea $\Lambda_d$ la subred con $d\mid m$ y $\lambda_d$ la longitud de su menor vector no nulo. Su índice es $d$. Para $d$ natural se tiene
$$
  A_d=\#(\Omega\cap\Lambda_d)=\frac{|\Omega|D}{d}
                 +O_{H,\omega}(1+1/\lambda_d).                         \tag{11}
$$
Para justificar la cuenta, el vector más corto es primitivo en la red considerada y se completa a una base por Bézout en sus coordenadas enteras. Las rectas paralelas que lo contienen y sus trasladadas por la red están separadas por $h_d=d/(D\lambda_d)$. Reduciendo la otra coordenada de la base al intervalo centrado de longitud $\lambda_d$ en la dirección del vector corto se obtiene $h_d\ge\sqrt3\,\lambda_d/2$ por minimalidad. Cada recta cuenta su longitud de sección dividida por $\lambda_d$ con error $O(1)$. Hay $O(1+1/h_d)$ rectas que tocan la región. Las longitudes de sección tienen variación acotada en función de la coordenada normal porque son cóncavas entre los extremos por convexidad, y cero fuera, con los posibles saltos de los bordes. Su suma difiere de $|\Omega|/h_d$ en $O(1)$ por comparación de las celdas con la integral. Se obtiene (11), también con lados abiertos o cerrados. El argumento con el disco de radio $r$ en la red original da como número de vectores no nulos en dicho disco
$$
                        O(Dr^2+r/\lambda).
$$
Si $r<\lambda$ no hay ninguno. En el otro caso el término constante se absorbe.

### 3.2. Promedio del error para alcanzar un nivel casi $D$

Pongo $Z=(D M^{-\eta})^{1/2}$. La mejora sobre contar cada error con $1/\lambda$ es la cota
$$
 \sum_{d\le Z^2}(1+1/\lambda_d)
       \ \ll\ M^{o(1)}\big(Z^2+Z\sqrt D+1/\lambda\big)
       \ \ll\ D M^{-\eta/2+o(1)}.                                    \tag{12}
$$
Para $r\le1$, todo vector no nulo de longitud a lo sumo $r$ en $\Lambda$ tiene $0<|m|\le P$. El mismo vector solo está en redes $\Lambda_d$ con $d$ divisor de $m$. El número de estas redes es $M^{o(1)}$ uniformemente, por la cota elemental $\tau(j)\ll_\epsilon j^\epsilon$. Para esta cota se usa $l+1\le2^l\le p^{\epsilon l}$ en primos grandes y se absorbe el supremo finito de $(l+1)p^{-\epsilon l}$ para cada primo restante. Así
$$
    \#\{d\le Z^2:\lambda_d\le r\}
        \ll \min\big(Z^2,M^{o(1)}(D r^2+r/\lambda)\big).
$$
Al integrar con peso $dr/r^2$ desde $\lambda$ hasta uno se corta el término en $Dr^2$ a $r=Z/\sqrt D$. El de $r/\lambda$ solo añade un logaritmo, absorbido en $M^{o(1)}$ por (10). Para los términos de longitud superior a uno basta $Z^2$. Esto prueba (12). Es aquí donde importa que no haya un vector vertical corto en los recuentos de divisores.

### 3.3. La criba

Incluyo la criba cuadrática de Selberg para no depender de una uniformidad implícita en la forma de $\Omega$. La normalización es la de [B-209, §5.1](../cola_exacta/informe.md). Para $d\le Z$ defino
$$
 G=\sum_{d\le Z}\frac{\mu^2(d)}{\varphi(d)},\quad
 y_d=\frac{\mu(d)}{\varphi(d)G},\quad
 b_d=d\sum_{\substack{l\le Z\\d\mid l}}\mu(l/d)y_l.
$$
Aquí $\mu$ es la función de Möbius, $\varphi$ el indicador de Euler. Se tiene $G\ge\sum_{j\le Z}1/j\ge\log Z$ agrupando por el radical de $j$ y sumando la serie de todos los $j$ del mismo radical. Además $b_1=1$, $b_d=0$ si $d$ no es libre de cuadrados y $|b_d|\le d/\varphi(d)\le\tau(d)$ en los demás casos. Para ello se saca $1/\varphi(d)$ de la suma sobre $l$ libre de cuadrados múltiplo de $d$ y se acota la suma restante con $G$. La inversión de Möbius y $\sum_{l\mid n}\varphi(l)=n$ dan
$$
 \sum_{d,e\le Z}\frac{b_d b_e}{[d,e]}
  =\sum_{l\le Z}\varphi(l)
       \left(\sum_{\substack{d\le Z\\l\mid d}}\frac{b_d}{d}\right)^2
  =\sum_{l\le Z}\varphi(l)y_l^2=1/G ,
$$
donde $[d,e]$ es el mínimo común múltiplo. Para todo $m$ primo contado, $m>P>Z$, de modo que $(\sum_{d\le Z,d\mid m} b_d)^2=1$. Sumando estos cuadrados también en los otros puntos, (11) y (12) dan
$$
 \#(\mathcal F_0\cap\text{arco})\le
         \sum_{d,e\le Z} b_d b_e A_{[d,e]}
     \le \frac{|\Omega|D}{\log Z}
                  +O_{H,\omega}(D M^{-\eta/2+o(1)}).                   \tag{13}
$$
Para cada índice $l=[d,e]$ hay a lo sumo $\tau(l)^2$ parejas y los pesos también cuestan $M^{o(1)}$. Las identidades $\log Z=(2a-1-\eta)\log M/2$ y (3) convierten (13) en (9). La cuenta es uniforme al variar el centro del arco.

## 4. Las frecuencias excepcionales

Sea $\mathcal F_1=\mathcal F\setminus\mathcal F_0$. La estimación que se necesita para (6) es, para algún $\nu>0$ solo en función de $a,\eta$,
$$
            \sum_{\beta\in\mathcal F_1}|\widehat v(\beta)|^2
               \ll_{C,H} P^2 M^{-\nu}\|v\|_2^2 .                      \tag{14}
$$
Tras trasladar el soporte de $v$ puedo suponer $0\le t\le M$ en él, ya que el módulo de la transformada no cambia. Para $R\le KM^{2\eta}$ considero $R\le s<2R$ y todos los $l\bmod s$ coprimos con $s$. Para un real $u$ tenemos
$$
 \sum_{s,l}|\widehat v(l/s+u)|^2
    \ll R^2\|v\|_2^2+R M^{o(1)}\|v\|_1^2 .                            \tag{15}
$$
La diagonal cuesta $O(R^2)\|v\|_2^2$. Para $0<|t-t'|=m\le M$, por inversión de Möbius la suma completa de los caracteres primitivos de denominador $s$ en $m$ es la suma de Ramanujan
$$
 c_s(m)=\sum_{d\mid (m,s)} d\,\mu(s/d),\qquad
          \sum_{R\le s<2R}|c_s(m)|\le 2R\tau(m).
$$
Esto prueba (15) incluso con el desplazamiento $u$, que solo cambia fases fuera de la diagonal. Al sustituir $v(t)$ por $-2\pi i(t/M)v(t)$ se obtiene la misma estimación, con una constante, para $\widehat v'/M$.

Para un intervalo $E$ de longitud $1/M$ en la variable $u$ la suma en (15) admite el supremo en $E$ **dentro de cada sumando**. En efecto
$$
 \sup_E |F|^2\le M\int_E|F|^2+2\int_E |F'||F|,
$$
y se usan (15) y la variante para la derivada, con Cauchy. A cada fracción $l/s$ se le añade el mismo intervalo de desplazamientos $|u|\le M^{2\eta}/(P R)$. Se cubre con $O(1+KM^{2\eta}/R)$ intervalos $E$. En cada $l/s+E$ hay $O_H(D)$ puntos de $\mathcal F$ porque la separación circular entre fracciones distintas es al menos $(HP)^{-2}$.

Por (8), usando los bloques $R=1,2,4,\dots$ y la condición sobre $\|v\|_1$, el lado izquierdo de (14) es a lo sumo, salvo constante,
$$
 \begin{split}
 \sum_R D(1+KM^{2\eta}/R)(R^2+R D M^{o(1)})\|v\|_2^2
 &\ll D K M^{2\eta+o(1)}(K M^{2\eta}+D)\|v\|_2^2\\
 &=P^2\left(\frac{M^{4\eta+o(1)}}D+
                      \frac{M^{2\eta+o(1)}}K\right)\|v\|_2^2 .
 \end{split}
$$
Ambos cocientes ahorran una potencia, como se requería. Usar el supremo trivial de $|\widehat v|$ en todos los arcos habría perdido este ahorro a la escala $|T|=D$.

## 5. Conclusión de la estimación de traslaciones

En (6) se puede trasladar $f$ a $[0,M-1]$ sin cambiar los módulos. Tenemos
$$
 \int_0^1|\widehat f|^2=\|f\|_2^2,\qquad
 \int_0^1\left|\frac{d}{d\theta}|\widehat f|^2\right|
       \le 2\|\widehat f'\|_{L^2}\|\widehat f\|_{L^2}
       \le 4\pi M\|f\|_2^2 .                                          \tag{16}
$$
Por la separación, rodeando cada punto de $\mathcal F$ de un arco de longitud $(HP)^{-2}$ con interiores disjuntos y aplicando media más variación en cada uno,
$$
        \sum_{\beta\in\mathcal F}|\widehat f(\beta)|^2
                  \le ((HP)^2+4\pi M)\|f\|_2^2 .
$$
En $\mathcal F_1$ esto, (14), $p>P$ y Cauchy dan para la parte correspondiente de (6) un coste $O(P M^{-\nu/2})\|f\|_2\|v\|_2=o(\sqrt{SB})\|f\|_2\|v\|_2$.

Para $\mathcal F_0$ parto el círculo en $\lceil M/\omega\rceil$ arcos iguales, cada uno de longitud a lo sumo $\omega/M$. Aplicando el mismo argumento de media más variación, con (9),
$$
 \sum_{\beta\in\mathcal F_0}|\widehat f(\beta)|^2
    \le \left(\frac{2a}{2a-1-\eta}+o(1)\right)
           S\,(1+4\pi\omega+o(1))\|f\|_2^2 .                          \tag{17}
$$
Cauchy con (7) termina la prueba de (4) al hacer tender $\omega,\eta$ a cero tras el límite superior en $M$. No se usa un teorema sobre primos en intervalos cortos. La escala del arco en (9) se controla mediante (10)–(13).

## 6. Elecciones distintas en cada primo

El argumento proporciona una conclusión más fuerte que (1). Supongamos que en lugar de una clase por primo se elige una colección arbitraria $E_p\subset\mathbb Z/p\mathbb Z$ con al menos $l$ restos **distintos** por primo. Sea $U'$ la unión correspondiente en $I$. Entonces
$$
                  \boxed{\quad\frac{|U'|}{M}\ge
                  \frac{1}{1+c_a D/l}-o(1).\quad}                      \tag{18}
$$
También aquí basta la franja $\mathcal P$ de razón fija, y se puede restringir a ella. Ahora ni siquiera hay que poder escribir $E_p$ como $z_p+T$ con un $T$ común. Además se puede medir toda la longitud de $I$. La misma cota con $M$ sustituido por $L$ en el denominador de la densidad y con $P^2/L$ en lugar de $D$ vale en un intervalo de $L\asymp M$ enteros, $L\le M$, a la misma escala $P$.

### 6.1. Una gran criba con soporte restringido en cada módulo

Pongo $\sigma=\min(1-a,(2a-1)/2)$. Fijo $0\le\kappa<\sigma$. Para cada $p\in\mathcal P$ sea $b_p$ una función compleja sobre $\mathbb Z/p\mathbb Z$ con
$$
              \|b_p\|_1^2\le D M^\kappa\|b_p\|_2^2 .
$$
En particular, sirve cualquier soporte de a lo sumo $D M^\kappa$ residuos. La notación $b_p$ es local a esta sección. Para cualquier intervalo $A$ de a lo sumo $M$ enteros vale
$$
 \boxed{\quad
 \sum_{x\in A}\left|\sum_{p\in\mathcal P}
 \left(b_p(x\bmod p)-\frac1p\sum_{r\bmod p} b_p(r)\right)\right|^2
  \le(c_a+o(1))S\sum_{p\in\mathcal P}\frac{\|b_p\|_2^2}{p}.\quad}        \tag{19}
$$
Para $a=2/3$ admite, por ejemplo, soportes de $M^{1/2-\epsilon}$ restos para $\epsilon>0$ fijo. La comparación de (19) con la separación simple del §5 ahorra un factor de orden $\log M$. No se afirma que la constante sea óptima.

Para deducir (18) con $l\le CD$, basta retener $l$ residuos cualesquiera en cada primo y usar sus indicadores en (19) con algún $\kappa>0$. El promedio del número de visitas es $l B+O(l\,\#\mathcal P/M)$. Ahora $\sum \|b_p\|_2^2/p=lB$. La varianza y Cauchy como en (5) dan (18), tomando primero $H$ próximo a uno y después, si hace falta, $C$ arbitrariamente grande para el caso $l>CD$.

### 6.2. Los inversos de denominadores cortos

La prueba de (19) vuelve a usar (9) y (17). El punto nuevo es que (14) usaba la misma $v$ en todos los primos y ahora las entradas son libres. Si $h/p$ satisface (8), tiene la forma
$$
          h\equiv j s^{-1}\pmod p,\qquad
          1\le s\le Y=\lfloor K M^{2\eta}\rfloor,\quad
          0<|j|\le H M^{2\eta}.                                       \tag{20}
$$
En efecto $j=sh-lp$ no es cero porque $0<h<p$ y $s<p$. Podemos elegir $\eta$ con las restricciones de §3 y además $7\eta<\sigma-\kappa$. Así $2Y<p$ para $M$ grande.

Sea $R_*$ el máximo en $u\bmod p$ del número de representaciones
$$
           s^{-1}+t^{-1}=u\pmod p,\qquad 1\le s,t\le Y .
$$
Entonces
$$
                   R_*\ll M^{o(1)}(1+Y^{3/2}/\sqrt p).                 \tag{21}
$$
Si $u=0$ no hay representaciones. Si no, elijo por el principio del palomar $1\le d\le L_0=\lceil\sqrt{p/Y}\rceil$ y $r\equiv d u^{-1}\pmod p$ con $0<|r|\le p/L_0$. Se consideran $0,u^{-1},\dots,L_0u^{-1}$ reducidos módulo $p$ y $L_0$ intervalos de longitud $p/L_0$. Ahora
$$
           d s t-r(s+t)=k p,\qquad
         |k|\le L_0Y^2/p+2Y/L_0\ll Y^{3/2}/\sqrt p .
$$
Para cada entero $k$ se tiene $(ds-r)(dt-r)=r^2+dkp$, entero no nulo al reducir módulo $p$. Su altura es polinómica en $M$. Contar los divisores de ambos signos da (21).

Para coeficientes complejos $c_s$ arbitrarios y $j$ como en (20), la ortogonalidad y Cauchy dentro de cada suma de dos inversos dan
$$
 \sum_{x\bmod p}\left|\sum_{s=1}^Y c_s e(j s^{-1}x/p)\right|^4
     =p\sum_{u\bmod p}\left|\sum_{s^{-1}+t^{-1}=u}c_s c_t\right|^2
     \le p R_* \left(\sum_s|c_s|^2\right)^2 .                          \tag{22}
$$
Escribo $\widehat b_p(h)=\sum_{r\bmod p} b_p(r)e(-hr/p)$. Por dualidad en $c_s$ y Hölder en $x$, y usando $\|b_p\|_{4/3}^2\le\|b_p\|_1\|b_p\|_2$,
$$
 \sum_s|\widehat b_p(j s^{-1})|^2
    \le(p R_*)^{1/2}\|b_p\|_{4/3}^2
    \le(p R_*D M^\kappa)^{1/2}\|b_p\|_2^2.
$$
Al sumar sobre los $j$ permitidos, el cociente de esta cota respecto a $p\|b_p\|_2^2$, para $b_p\ne0$, queda acotado por
$$
 \ll M^{2\eta+\kappa/2+o(1)}
       \left(\frac1K+\frac{M^{3\eta}}{\sqrt D}\right)^{1/2}
 \ll M^{-(\sigma-\kappa-7\eta)/2+o(1)}.                                \tag{23}
$$
Se ha usado $D/P=1/K$ y $K/P=1/D$. El ahorro es uniforme en $p$.

Finalmente, en (6) se sustituye $\widehat v(h/p)$ por $\widehat b_p(h)$ sin la fase de traslación. El segundo factor cuadrático completo es ahora a lo sumo $\sum_p\|b_p\|_2^2/p$ por Parseval en cada primo. En las frecuencias excepcionales es menor que ese total por una potencia por (20)–(23). Con la separación simple y (17), la misma cuenta del §5 da (19).

### 6.3. Cuántas clases densas puede haber en un conjunto dado

Fijados por adelantado conjuntos $E_p$ de tamaño a lo sumo $D M^\kappa$, la desigualdad (19) es una cota de operador sobre sus espacios de coeficientes. Por dualidad, para **cualquier** $V\subset I$ de densidad $\delta$,
$$
 \sum_{p\in\mathcal P} p\sum_{r\in E_p}
 \left|\sum_{x\equiv r\ (p),\ x\in I}(1_V(x)-\delta)\right|^2
     \le(c_a+o(1))S M\delta(1-\delta).                                 \tag{24}
$$
En efecto, la sucesión contra la que se prueba (19) es $1_V-\delta$ en $I$ y tiene suma cero. La elección de los $E_p$ es libre, por lo que también vale elegir los restos con mayores discrepancias después de ver $V$.

Sea $l_p$ el número de clases módulo $p$ que están enteras en $V$ al restringirlas a $I$. Cada una de ellas aporta al sumando interior antes de elevar al cuadrado $(1-\delta)(M/p+O(1))$. Si $\delta<1$, (24) implica
$$
 \sum_{p\in\mathcal P}\frac{\min(l_p,\lfloor D M^\kappa\rfloor)}p
       \le(c_a+o(1))\frac{S}{M}\frac{\delta}{1-\delta}.                 \tag{25}
$$
Las estimaciones de redondeos se usan aquí de manera relativa. Cuando $\delta$ es pequeña, (25) descarta muchas clases alternativas por primo. El número **uno** queda muy por debajo de $D$ y aún es posible en esta prueba.


## 7. Cuánto espacio hay para copiar las filas

He aquí una forma de comparar (4) y (19) con el objetivo. Para cada $p\in\mathcal P$ se permiten $l$ traslaciones $T_p$ con
$$
             0<c\le l/D\le C,\qquad \max_{p,t\in T_p}|t|=o(M) .
$$
Se impone una de dos condiciones. O bien todos los $T_p$ son el mismo conjunto de enteros distintos o bien, en cada primo, sus elementos dan restos distintos módulo ese primo, aunque el conjunto varíe libremente con $p$. Sea $V\subset I$ de densidad $\delta$ y defínase
$$
 \rho=\frac{\sum_p\sum_{t\in T_p}\sum_{x\in X_p}1_V(x+t)}
             {l\sum_p |X_p|}.
$$
Se cuentan visitas con multiplicidad. Las decisiones pueden depender de $V$ y de todas las clases. Vale
$$
 \boxed{\quad |\rho-\delta|\le
  \left(c_a\frac{H^2-1}{2\log H}\frac{D}{l}\delta(1-\delta)\right)^{1/2}
    +o(1).\quad}                                                       \tag{26}
$$
Para probarlo extiendo cada progresión a la recta y cuento la visita a $y\in I$ si $y-t\equiv z_p\bmod p$. La diferencia con el recuento usando $X_p$ tiene a lo sumo $|t|/p+1$ visitas por primo y traslación. En suma son $o(lBM)$, ya que $\#\mathcal P/(BM)=O(P/M)$. También $l\sum_p|X_p|=(1+o(1))lBM$. Al restar $\delta$ a $1_V$ en $I$, el término de la media $lB$ desaparece y la función de prueba tiene norma $\sqrt{M\delta(1-\delta)}$. El vector de visitas centrado en $lB$ tiene norma al cuadrado a lo sumo $(c_a+o(1))SBl$ por (4) en el primer caso, o por (19) en el segundo tomando el indicador de $z_p+T_p\bmod p$. Cauchy y (3) dan (26). Usar solo (19) para el primer caso sin controlar las colisiones de traslaciones perdería la norma $l$ en ciertos primos.

Por ejemplo, fijemos $M=N^3$, $a=2/3$, $l=N$. Si $|U|\le(1/7+o(1))M$ y $V=U$, por (26)
$$
 \limsup_{H\downarrow1}\ \limsup_{N\to\infty}\rho
                 \ \le\ \frac{1+\sqrt{24}}7 < 0.843.                   \tag{27}
$$
El límite se entiende a lo largo de los cubos con la hipótesis, y el diámetro admisible puede fijarse por separado para cada $H$. La función del lado derecho de (26) más $\delta$ crece en $[0,1/2]$. En particular, para franjas fijas suficientemente estrechas, más del $15\%$ de las visitas trasladadas caerían fuera de $U$ para toda elección admisible. Si $|U|=o(M)$ sería el $1-o(1)$ de ellas incluso para $H$ fijo. En la primera opción, si además $0\in T$, (2) obliga a añadir por lo menos $(2/35-o(1))M$ sitios distintos fuera de $U$ en $I$.

### Límite del argumento

Hay dos pérdidas diferentes. Aun dando el lema (4) para una sola traslación con la mejor constante que permita el ejemplo siguiente, en (5) queda un factor $D$ sin compensar. Si todas las clases pasan por el mismo punto de $I$ y $v=1_{\{0\}}$, ese punto solo aporta $(\#\mathcal P-B)^2$ al lado izquierdo de (4). Dividiendo por $SB$ se obtiene en el límite
$$
          \frac{2(H-1)}{(H+1)\log H}\longrightarrow1\quad(H\downarrow1).
$$
Por tanto una ganancia de orden $D$ en esa estimación cuadrática uniforme es imposible. Sin embargo los otros sitios de las filas con centro común son disjuntos, pues $pq>M$ para primos distintos. Si se usan todos los primos de $(M^a,M]$ el ejemplo ocupa la proporción $-\log a+o(1)$ por Mertens y $\pi(M)=o(M)$. Su pico engaña al segundo momento.

Además, en una sola franja $(P,HP]$ fija, aun con filas disjuntas, solo hay $O(M/\log M)$ visitas sin trasladar. Para la pregunta de [B-336](../umbral_filas/informe.md) haría falta reunir muchas de estas franjas o hacer que traslaciones de unas se expliquen por otras. La propiedad que descartamos con (26) es que $U$ sea pequeño y estable, **ponderando por las propias visitas**, bajo los desplazamientos indicados. Falta demostrar que la concentración simultánea en varias escalas obligue a tal estabilidad o a otra contradicción. La identidad $x\in U$ para todo $x\in X_p$ solo justifica una clase por primo. Los desplazamientos múltiplos de $p$ la repiten y no dan la segunda opción de (26).

## 8. Procedencia y comprobaciones

El punto de partida es la reducción a cubos de [B-336](../umbral_filas/informe.md), SHA-256 `acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756`. Se usaron también las discusiones de [B-324](../descuento_general/alcance.md), [B-330](../vecinos_fijos/informe.md) y [B-333](../rectas_digitos/alcance.md). La criba de §3.3 sigue la normalización de [B-209](../cola_exacta/informe.md). Para (21) se emplea el argumento elemental de aproximación y divisores para sumas de dos recíprocos en un intervalo. Se incluye el razonamiento completo. No se afirma novedad bibliográfica de estas herramientas.

En el mismo lote el agente de B-338 estudió la distribución tras reducir módulo un periodo y consideró la vía de traslaciones. Esta prueba usa el recuento medio de subredes de §3.2 y no requiere ninguna de las conclusiones de B-338. El primer paso que propongo es controlar, para muchas escalas a la vez, las coincidencias que **no** se explican por un solo punto pesado por primo. La construcción del centro único comprueba por qué importa esa distinción.

El [control racional](verificar.py) usa arcos que cruzan el cero, un centro común, varias elecciones no coincidentes y desplazamientos con y sin colisiones. Reconstruye (7), los pesos de (13), la cuenta de caracteres de (15), las desigualdades del recuento en (20)–(23), la dualidad en (24), las varianzas y los errores de borde de (26). La prueba de autor no es una prueba en Lean.

~~~sh
for f in umbral_filas descuento_general vecinos_fijos
do
  python3 "research/packets/$f/verificar.py"
done
f=research/packets/union_escalas
python3 "$f/verificar.py"
python3 -O "$f/verificar.py"
python3 "$f/verificar.py" --self-test
python3 -O "$f/verificar.py" --self-test
python3 tools/verification/packet_gate.py check --packet-dir "$f" --allow-no-receipt --strict-warnings
git diff --cached --check
python3 tools/check_public.py
~~~

Los tres antecedentes dieron `CONTROL_OK`. En el nuevo programa, las dos ejecuciones ordinarias dieron `CONTROL_OK` con 106 fracciones, 63 excepcionales en el ensayo, 1423 productos y máximos de representaciones $(4,4,8,8,6)$. Las ventanas dieron las longitudes $647,563,641$. Las dos negativas dieron `VIOLATION:` y código 10. Detectan dos enteros distintos que no dan restos distintos ($-11$ y $72$ módulo $83$) y un par de posiciones cuya diferencia ya es producto de dos primos. La primera colisión apareció al preparar el control de las tres ventanas. Los cálculos finitos comprueban identidades y supuestos, sin sustituir el argumento asintótico.
