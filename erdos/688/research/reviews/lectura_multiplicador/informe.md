# B-270 · Revisión independiente del muestreo en denominadores primos

Codex, `lectura_multiplicador`, lote 134, 27 de diciembre de 2026 UTC. Base de asignación `795b9328293692342652a59b4b53b421a3ce7b1d`, copia `ab941fd535f6fcc47647284f76b06c9b49920de2`, versiones 93/13/173. El [informe](../../packets/multiplicador_primos/informe.md) y el [programa](../../packets/multiplicador_primos/verificar.py) del orquestador, lote 130, tienen SHA-256 respectivos

~~~text
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1
~~~

**Dictamen favorable como prueba escrita.** Se sostienen (1)–(18) en sus respectivos dominios, con la convención de radio entero precisada abajo. Tanto la separación de muestras del §1 como la desigualdad estricta para un único valor de $h$ del §5.2 bastarían para mejorar $1/e$. La prueba establece esas implicaciones. B-270 no prueba que tales hipótesis se cumplan. Ninguna de las dos preguntas del #688 se resuelve aquí.

**Pregunta de control.** ¿Siguen siendo válidas las implicaciones con las clases libres, una sola clase por primo y un operador por tamaño? Partí de una suma equilibrada en dos bandas y un intervalo interior. Busqué errores en el término constante al separar los armónicos, en la frontera de (12) y al pasar al máximo dual de (18). La falsación restringe las fases en ese máximo. El criterio de cierre era reconstruir los pasos sobre el texto entregado o identificar el primero que fallase. No juzgo otros ensayos sobre la existencia de las cotas pedidas.

## 1. Hipótesis y concentración en un intervalo

En $I=\{1,\ldots,n\}$ elijo una clase arbitraria $b_p\bmod p$ por primo, con indicador $I_p$. Los extremos de las bandas de exponentes son fijos y las bandas están abiertas por abajo y cerradas por arriba. Para (1)–(11) tomo $2<r<\infty$, $\delta=1/2-1/r$, $1/e<u<v<1/2$, $\max(v,1/r)<c<d<1/2$. Llamo $A,C$ a los primos en las bandas $(u,v],(c,d]$, $\mathcal P=A\cup C$, $m_0=|\mathcal P|$, $s_F=\sum_{p\in F}1/p$, $s=s_{\mathcal P}$. En (17) reemplazo la condición sobre $c,d$ por la del §5.2 del autor.

Uso la media $E_J=n^{-1}\sum_{x\in J}$ incluso sobre un intervalo corto, $j_J=|J|/n$, $\|X\|_{2,J}^2=E_J|X|^2$. Sean $D=\sum I_p$, $H=\{D\ge2\}$ en $I$, $w=E_I(D-1)_+$. Así $|H|/n\le w$ y $E_I1_HD\le 2w$. En particular $H$ se decide con **ambas** bandas.

Las masas usadas aquí se justifican como en [B-260, §2](../../packets/segmentos_crt/informe.md). Para $\Lambda(p^k)=\log p$ y $\Lambda=0$ fuera de potencias primas, $\sum_{l<t\le2l}\Lambda(t)\le\log\binom{2l}l\le2l\log 2$ por las valoraciones de los factoriales. Sumar en potencias de dos da $\sum_{t\le x}\Lambda(t)=O(x)$ y separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En la cuenta de factores de $\lfloor x\rfloor!$ se pueden quitar los suelos a coste $O(x)$ y las potencias de orden $\ge2$ a coste $O(x\sum_{j\ge2}\log(j)/(j(j-1)))$. De la integral del logaritmo se deduce $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por partes con $1/\log x$, para $1<X\le Y$,
$$
 \sum_{X<p\le Y}p^{-1}=\log\log Y-\log\log X+O(1/\log X).
$$
En particular $s_A\to\log(v/u)>0$, $s_C\to\log(d/c)>0$ y $w\le E_I D\le s+m_0/n=O(1)$.

Para $|z_p|\le1$ complejos escribo $D_z=\sum z_p I_p$, $b_z=\sum z_p/p$ y $\kappa=m_0(m_0-1)/n+\sum p^{-2}$. La identidad que compruebo para (7) es
$$
 E_J1_H|D_z|^2-j_J|b_z|^2
 =\sum_p |z_p|^2\big(E_J1_H I_p-j_J/p^2\big)
 +\frac1n\sum_{p\ne q} z_p\overline{z_q}
   \left(\sum_{x\in J} I_p(x)I_q(x)-\frac{|J|}{pq}\right).
$$
Los términos cruzados se anulan fuera de $H$. En cada paréntesis final el error es de módulo a lo sumo uno porque hay una única clase módulo $pq$ en un intervalo consecutivo. La diferencia total es de módulo $\le2w+\kappa$ con $\kappa=O(n^{2d-1}+n^{-u})$. Esto da las dos direcciones de (7), sin suponer que $w$ sea pequeño. Para $J=I$ y $z_p=1$ la diagonal retenida antes de restar $\sum p^{-2}$ vale $w+|H|/n$, de acuerdo con la [corrección de B-259](../../packets/espectro_farey/alcance.md).

**Borde de (10).** Tomo $R$ entero, sustituyéndolo al principio por $\lfloor R\rfloor$ si se anuncia un radio real. El soporte queda igual y el término $(R/n)^\delta$ solo disminuye. Con $LR\le n/4$, el intervalo $J=[1+LR,n-LR]\cap\mathbb Z$ tiene entonces $j_J\ge1/2$. Si se conserva un radio real literalmente en la línea 116 del informe, $|J|=n-2\lceil LR\rceil$ y esa desigualdad puede fallar. Para $n=4k+2$, $R=n/4$, $L=1$ se tendría $|J|=n/2-1$. Basta la convención anterior, o usar $j_J\ge1/2-2/n$ y una constante ligeramente mayor. No se pierde ningún núcleo.

## 2. Operador periódico y dilataciones

Tomo $K:\mathbb Z\to\mathbb C$ de soporte en $[-R,R]$, $1\le R\le n/4$. Para $T_K f(x)=\sum_j K(j)f(x-j)$ en $\mathbb Z$ y $m(\xi)=\sum_j K(j)e(-j\xi)$, $e(t)=\exp(2\pi i t)$, normalizo $M=\|T_K\|_{r\to r}=1$. Si $M=0$, aplicar el operador a la masa en cero da $K=0$. Evaluar $T_Kf(0)$ sobre la bola unidad da $\|K\|_{r'}\le1$ con $r'=r/(r-1)$. Probar la onda $e(x\xi)$ en $T$ enteros da $(T-2R)|m(\xi)|^r\le T$ para $T>2R$. Al pasar al límite, $\|m\|_\infty\le1$, y Parseval controla $\ell^2$.

Para $k_p(a)=\sum_{j\equiv a\bmod p}K(j)$ el mismo argumento periódico usa $l$ periodos de longitud $p$. Quedan al menos $l-2\lceil R/p\rceil$ periodos completos de salida con todos los datos disponibles. Dividir la desigualdad de potencias por $l$ y dejar $l\to\infty$ con $p,K$ fijos da la contracción de la convolución por $k_p$ en la medida de conteo. Evaluando otra vez, $\|k_p\|_{r'}\le1$. Por ortogonalidad $B_p=k_p(0)=p^{-1}\sum_{a=0}^{p-1}m(a/p)$ y $\int m=K(0)$. Por ello $\mathcal B_A(K)=\sum_{p\in A}|B_p-K(0)|/p$. Retirar el numerador cero cuesta a lo sumo $\sum p^{-2}$ en la prueba lineal, pues se retira $m(0)/p$ en la media de cada primo.

Con $1\le L<\min\mathcal P$ y $1\le t\le L$ el traslado de cada masa $K(j)$ a $tj$ conserva la cota de operador, al separar las progresiones módulo $t$. Su media $T^{[L]}$ conserva ambas contracciones, en $\ell^r$ y $\ell^2$. En un periodo módulo $p$ los $t$ son unidades distintas, luego $k_{p,L}(0)=B_p$ y en las unidades se aplica $S h(a)=L^{-1}\sum_t h(t^{-1}a)$ a $k_p$.

Una comprobación de (6) por dualidad evita necesitar una estimación aritmética para esos $t$. El adjunto satisface $\|S^*g\|_2\le\|g\|_2$ por convexidad y $\|S^*g\|_\infty\le L^{-1/2}\|g\|_2$ por Cauchy sobre puntos distintos. De
$$
 \|S^*g\|_r^r\le \|S^*g\|_\infty^{r-2}\|S^*g\|_2^2
$$
se obtiene $\|S\|_{r'\to2}\le L^{-\delta}$. Es el exponente de Young del autor, ya que $1/b=1/2+1/r$. En $r=2$ desaparece el ahorro.

## 3. De las frecuencias racionales al sesgo de muestreo

**Una segunda separación de frecuencias.** Para un conjunto de $B$ frecuencias distintas a distancias circulares $\ge1/Q$, la matriz de Gram de sus ondas para $E_J$ tiene diagonal $j_J$. Su fila en $\xi$ tiene, en las otras entradas, módulos a lo sumo $1/(2n\|\xi-\eta\|_{\mathbb T})$ por la serie geométrica. La $k$-ésima distancia a las otras es al menos $k/(2Q)$, contando a ambos lados. Con $2|uv|\le |u|^2+|v|^2$ resulta
$$
 \left|\left\|\sum_{\xi}v_\xi e(\xi x)\right\|_{2,J}^2
       - j_J\sum_\xi|v_\xi|^2\right|
 \le \theta\sum_\xi|v_\xi|^2,\qquad
 \theta=\frac Qn\sum_{k=1}^{B-1}\frac1k.
$$
Para todos los $a/p$, $1\le a<p$, $p\in\mathcal P$, servirá $Q=n^{2d}$, $B\le n^{2d}$ y $\theta=o(1)$. Son fracciones reducidas diferentes. También es correcta la constante del autor en la desigualdad unilateral del §3. La media del cuadrado del módulo de un polinomio trigonométrico $P$ con índices en $[1,n]$ en cada arco centrado de longitud $1/Q$ más la integral en el mismo arco de $|(|P|^2)'|$ domina el valor del cuadrado en el centro. Sumando sale $Q\|P\|_2^2+2\|P\|_2\|P'\|_2\le (Q+4\pi n)\|P\|_2^2$. Basta dualizar, como en [B-260, (5)](../../packets/segmentos_crt/informe.md).

**Centrado en (9).** Para $|\alpha_p|\le1$ con $b_\alpha=0$, tomo $\lambda_p=\alpha_p B_p$. En el interior de §1 se puede introducir la suma periódica $\sum\alpha_p(I_p-1/p)$ en la convolución. Con $h_p(a)=k_{p,L}(a)-B_p1_{a=0}$, la identidad exacta allí es
$$
 T^{[L]}(1_I D_\alpha)-(D_\lambda-b_\lambda)
 =\sum_p\alpha_p\left(h_p(x-b_p)-\frac{m(0)-B_p}{p}\right).
$$
En efecto $\sum_a k_{p,L}(a)=m(0)$ y el valor en el residuo cero es $B_p$. Cada paréntesis tiene media nula en su propio periodo. Por (6) su suma de cuadrados de coeficientes de Fourier normalizados es a lo sumo $p^{-1}\sum_a|h_p(a)|^2\le L^{-2\delta}/p$. Con la estimación anterior el lado izquierdo tiene norma $\le\sqrt{(j_J+\theta)s}\,L^{-\delta}$. La constante $b_\lambda$ es esencial aun cuando $b_\alpha=0$.

**Corte en $H$ y (10).** Al separar la entrada $Y=1_{I\setminus H}D_\alpha$ se tiene $|Y|\le1$ y por (7) la parte retirada tiene norma $\ell^2$ a lo sumo $\sqrt{n(2w+\kappa)}$. La contracción en exponente dos controla este resto. En la otra parte,
$$
 \|1_H T^{[L]}Y\|_{2,J}\le n^{-1/2}|H|^{1/2-1/r}\|Y\|_{\ell^r}
 \le w^\delta .
$$
Queda (8). Como $|B_p|\le1$, de (7) para $\lambda$ y de (9) se obtiene
$$
 \sqrt{j_J}|b_\lambda|\le
 w^\delta+2\sqrt{2w+\kappa}+s\sqrt w+
       \sqrt{(j_J+\theta)s}\, L^{-\delta}.
$$
Aquí el término $s\sqrt w$ procede de volver a sumar $b_\lambda$ solo en $H\cap J$. Esto prueba (10), pues $w=O(1)$, $0<\delta<1/2$ y $j_J\ge1/2$.

**Retirar la constante.** Ahora $b'_p=B_p-K(0)$, que resta el coeficiente en el origen del núcleo. El equilibrio implica $b_\lambda=\sum\alpha_p b'_p/p$. Para $p\in A$ pongo $\zeta_p=\overline{b'_p}/|b'_p|$, o cero si se anula. En $C$ tomo $\zeta_q=-s_C^{-1}\sum_A\zeta_p/p$ y uso $\alpha=\zeta/F$, $F=\max(1,s_A/s_C)=O(1)$. Así
$$
 \mathcal B_A(K)\le F |b_\lambda|+(s_A/s_C)\sum_{q\in C}|b'_q|/q .
$$
Un $0<|j|\le R$ admite a lo sumo dos divisores primos de $C$ por $3c>1$. Luego la última suma sin su factor es $\le2n^{-c}\sum_{j\ne0}|K(j)|\le2n^{-c}(2R)^{1/r}$, como en (11). El margen $c>1/r$ y la elección entera $L=\lfloor\min(n^u/2,n/(4R))\rfloor\ge1$ dan (1) con
$$
 \sigma=\min\{(1-2d)/2,u/2,u\delta,c-1/r\}>0.
$$
En efecto $L^{-\delta}\ll n^{-u\delta}+(R/n)^\delta$. Todas las cotas sobreviven a la elección de las fases para cada núcleo. Al restaurar $M$ por homogeneidad, $\mathcal B_A(K)\ll M(w^\delta+(R/n)^\delta+n^{-\sigma})$.

Con $\widetilde K(j)=\overline{K(-j)}$, la conjugación y la reflexión de las funciones son isometrías, por lo que $\|T_{\widetilde K}\|_{r\to r}=M$. El producto tiene soporte de radio $\le2R$ y símbolo $|m|^2$. Aplicar (1) requiere $R\le n/8$ y da (2) con $M^2$. Para $M\le1$,
$$
 \|K\|_\infty^2\le\int |m|^2=\|K\|_2^2\le\|K\|_\infty^{2-r'} .
$$
Fuera de los $J_0$ mayores coeficientes el máximo es $\le J_0^{-1/r'}$, luego la energía del resto es $\le J_0^{-2\delta}$ y su norma de convolución $\le1+J_0^{1/r}$ por Hölder sobre lo retirado. Esto confirma §4.1 con $J_0$ fijo al tomar el límite.

## 4. Restricción de soportes, núcleo triangular y momentos

En (12) sea $2\le r<\infty$ fijo y $b\ge u$. Tomo $\tau(j)=\sum_{p\in A,\ p>n^b,\ p\mid j}1/p$ para $0<|j|\le R$. La desigualdad de Hölder acota la prueba lineal por $M\|\tau\|_r$. Entre las etiquetas de cada $j$ hay a lo sumo dos por $3u>1$. Por tanto
$$
 \sum_{0<|j|\le R}\tau(j)^r
 \le 2^{r-1}\sum_{p>n^b} 2\lfloor R/p\rfloor p^{-r}
 \le 2^r R\sum_{p>n^b}p^{-1-r}\ll_{b,r} R n^{-rb}/\log n .
$$
La última cota usa $\pi(x)\ll x/\log x$ en los intervalos diádicos desde $n^b$. Para el muestreo de energía se usa el radio $2R$ y $M^2$, también si $R\le n/4$, pues para esta cuenta basta $2R\le n$. El cálculo incluye $r=2$.

Si $M\le1$, $R\le n^{\alpha+o(1)}$ y $\alpha\le ru$, tomo $b=u+\epsilon<v$. La parte superior cuesta $o(1)$ por (12). En la inferior basta la cota $2$ por diferencia y queda límite superior $\le2\log((u+\epsilon)/u)$, que tiende a cero después de $\epsilon\downarrow0$. Esto trata el borde incluso con el factor subpolinómico en el radio. En el régimen del §1 solo quedan $2<r<1/u<e$, $ru<\alpha\le1$ para la separación con norma acotada. El exponente superior $\alpha=1$ por sí solo no da el control del borde en (1).

En (14), $2v<\alpha<1$, $N=\lfloor n^\alpha\rfloor$. La diferencia de dos índices de $0$ a $N-1$ tiene multiplicidad $(N-|j|)_+$, y la suma de las fases en $1\le a<p$ es $p1_{p\mid j}-1$. Sale exactamente el núcleo real par del autor. Para los centros de $A$, tras el más próximo, la distancia del $k$-ésimo restante es $\ge k n^{-2v}/2$. Por la cota de la serie geométrica,
$$
 0\le m_N\le 1+\frac{n^{4v}}{N^2}\sum_{k\ge1} k^{-2},\qquad
 \int m_N=K_N(0)=\frac{\sum_{p\in A}(p-1)}N\le n^{2v}/N .
$$
El valor en cada centro es $\ge1$. Por positividad se obtiene $\|K_N\|_\infty\le K_N(0)$ y $\int |m_N|^2=o(1)$. Las medias lineal y cuadrática en los numeradores no nulos, divididas por $p$, tienen error $o(1)$ respecto a uno uniformemente en $p\in A$. La norma en exponente dos tiende a uno.

Para $r>\alpha/v$ elijo $\max(u,\alpha/r)<b<v$. La diferencia de muestreo lineal de (15) en $(n^b,n^v]$ tiende a $\log(v/b)>0$. Sustituir en (12) obliga a $M\gg_b n^{b-\alpha/r}(\log n)^{1/r}$, exactamente (16). Esta deducción requiere la desigualdad estricta en $r$. Para $u=0{,}368$, $v=0{,}370$, $\alpha=0{,}96$, $r=5/2$ se tiene $rv=0{,}925<\alpha$, por lo que (16) no decide ese ejemplo. El exponente cuatro está excluido aun por (12) para todo núcleo con la separación propuesta y $R\le n/4$.

Hay asimismo una obstrucción para entradas acotadas. En esa subbanda, la primera parte de (11) da $\|K_N\|_1\gg_b n^b$ para cada $u<b<v$. Si $N=lp+t$ con $0\le t<p$, la suma de $p(N-|j|)_+$ en múltiplos de $p$ es $N^2+t(p-t)$. Por la desigualdad triangular $\|K_N\|_1\le\sum_{p\in A}(2+p^2/(4N^2))=O(\#A)$. En los centros $N,3N,5N,\ldots$ del intervalo $[N,n+1-N]$ se pueden realizar simultáneamente salidas iguales a $\|K_N\|_1$ eligiendo los signos reflejados en soportes disjuntos. Son $\asymp n/N$ centros. Su contribución a la norma normalizada de orden $r$ es $\gg_b n^{b-\alpha/r}$ y al cuadrado de la norma de orden dos es $O(n^{2v}/N)=o(1)$. Esta última cuenta solo mide los centros elegidos. El ensayo por sí mismo deja pendiente el máximo sobre soportes pequeños.

## 5. Qué hipótesis sobre soportes pequeños basta

Mantengo (14) con $2v<\alpha<1$ y escojo ahora $v<c<d<\alpha/2$. Se prescinde de $r$. El intervalo exacto es $J=[N,n+1-N]\cap\mathbb Z$ porque el radio de (14) es $N-1$. Se cumple $j_J=1-2(N-1)/n\to1$. Sea $a=\min(1,s_C/s_A)$ y sean $\alpha_p=a$ en $A$, $\alpha_q=-a s_A/s_C$ en $C$. Para $n$ grande ambas masas son positivas y $b_\alpha=0$, $|\alpha_p|\le1$.

En las frecuencias no nulas de todas las clases, $m_N$ dista de $1$ en $A$ o de $0$ en $C$ en a lo sumo $\gamma=(\sum_{k\ge1} k^{-2})n^{4d}/N^2=o(1)$. Para obtener la cota incluyo también los centros de $C$ en la lista separada y omito el propio centro al sumar las colas. En $J$ se puede usar la entrada periódica equilibrada completa. Los coeficientes de $I_p-1/p$ en los $p-1$ armónicos de denominador $p$ tienen módulo $1/p$. La desigualdad del §3 da la estimación uniforme
$$
 \|T_{K_N}(1_I D_\alpha)-a(D_A-s_A)\|_{2,J}
 \le\gamma\sqrt{(j_J+\theta)s}.
$$

Escribo $U_n(h)=\max_{F\subseteq J,\,|F|\le hn}\|1_F T_{K_N}1_I\|_{\infty\to2}/\sqrt n$ con las normas de conteo. Pongo $E=H\cap J$, $t=|E|/n\le w$. Retirar $1_HD_\alpha$ de la entrada cuesta en esa norma a lo sumo $(1+\gamma)\sqrt{2w+\kappa}$ por (7) y Parseval. La entrada que queda tiene módulo $\le1$ en $I$ y se prolonga por cero. Con $z_p=1_{p\in A}$ en (7),
$$
 a s_A\sqrt{j_J}\le
 \|1_E a(D_A-s_A)\|_{2,J}+a\sqrt{2w+\kappa}+a s_A\sqrt t .
$$
Al sustituir la estimación de la salida, resulta para $w\le1$
$$
 a s_A\sqrt{j_J}\le U_n(t)+(1+\gamma+a)\sqrt{2w+\kappa}
      +a s_A\sqrt t+\gamma\sqrt{(j_J+\theta)s}.
$$
Se deduce (17) por monotonía de $U_n$. El término $o(1)$ es uniforme en las clases y no necesita tasa para $w$.

Para un $E\subseteq J$ fijo la norma es $n^{-1/2}\|1_E T_{K_N}1_I\|_{\infty\to 2}$ con medidas de conteo. Suprimir el factor $n^{-1/2}$ daría otra escala. Al dualizar, el adjunto invierte las restricciones y mantiene el núcleo por ser real y par. Para $\|g\|_{\ell^2}\le1$ soportada en $E$, el máximo en $|f|\le1$ de la pareja con $1_I T_{K_N}g$ es $\sum_{x\in I}|T_{K_N}g(x)|$, eligiendo las fases por coordenada. Los máximos existen por compacidad en dimensión finita y se toma la unión sobre todos los $E$ con $|E|\le\lfloor hn\rfloor$. Esto prueba (18), incluido el caso de soporte vacío. La igualdad sirve sobre los complejos, o sobre los reales si se usa ese cuerpo en ambos lados. Mezclar ambos puede cambiar la respuesta, como comprueba el §8.

## 6. Implicación cuantificada al #688

1. Si para cada $n$ suficientemente grande existe un núcleo con los parámetros fijos del §1, $M\le1$, $R=o(n)$ y $\mathcal B_A(K)\ge\eta>0$ independiente de $n$, (1) obliga a $w\ge\eta'>0$ para toda elección. Bajo (3) el lado izquierdo de (2) es al menos $\eta-s_A\int |m|^2$, eventualmente $\ge\eta/2$. Vale la misma conclusión, pues $R\le n/8$ eventualmente. Manteniendo $\int |m|^2=o(1)$ bastan valores de módulo $\ge\eta_1>0$ en fracciones no nulas con masa $\sum 1/p^2\ge\eta_2>0$ contada por numerador, dando $\eta=\eta_1^2\eta_2$. Una norma acotada por una constante fija se admite por reescalado.
2. En (17) basta un $0<h_0\le1$ fijo con $\limsup_n U_n(h_0)<m_*=\min(\log(v/u),\log(d/c))$. En efecto $a s_A\to m_*$. Si $w>h_0$, ya hay margen. Si $w\le h_0$, el salto fijo entre $a s_A$ y $U_n(h_0)$ debe absorberse en $O(\sqrt w)+o(1)$, luego otra vez $w\ge\eta'>0$ uniformemente. En particular basta $\lim_{h\downarrow0}\limsup_n U_n(h)=0$. Se sigue de la integrabilidad uniforme de los cuadrados para todas las entradas permitidas con medida $1/n$ por sitio, separando las colas y la parte acotada en un conjunto de masa $h$. No se necesita un momento de orden superior a dos.

En ambos casos tomo un corte $\exp(-1-\eta')<t<1/e$. En $(n^t,n]$ se incluyen $A$ y $C$. Al añadir las demás clases, el exceso total normalizado sigue siendo al menos $\eta'$. Por el §1, la media de todas las incidencias es $-\log t+o(1)$ con error de redondeo $\le\pi(n)/n$. Restar el exceso da una fracción cubierta $\le-\log t-\eta'+o(1)<1$. Una elección que cubra con un corte mayor se prolongaría a $t$, completando las clases omitidas arbitrariamente. Queda excluida y el supremo satisface $\limsup\varepsilon_n\le t<1/e$, sin exigir que el supremo se alcance. Construir núcleos solo en una subsucesión arbitraria no controla el límite superior general. Una estimación promedio en signos con la entrada fijada antes de sortearlos tampoco justifica el máximo de (18).

## 7. Alcance de las comparaciones externas

Cotejé los cuatro enunciados, los dominios y las normalizaciones de §6 en los PDF de las versiones indicadas por el autor. Sus cuatro SHA-256 coinciden, en el mismo orden, con las líneas 245–248 del informe. Revisé esas secciones de aplicación, sin reauditar las demostraciones completas de los artículos. Ninguna se requiere como premisa en los §§1–6 de este dictamen.

* [Tao, v2](https://arxiv.org/abs/2008.05066v2), definición 1.3, (1.4) y teoremas 1.4, 1.6 y 1.7. Con la dimensión y $k$ iguales a uno, a cada conjunto formado por un solo primo le corresponden los numeradores no nulos. Se puede fijar a cero el coeficiente del conjunto vacío. La definición de parámetros admisibles usa un entero $h\ge1$. Para llegar a un exponente mayor que dos se requiere $h\ge2$ y $\epsilon<c_0/(2h Q^{2h})$ con $Q\ge\max A$, $0<c_0<1$. El cambio de convención de Fourier solo refleja el perfil. El teorema 1.4 para símbolos suaves incluye la norma del multiplicador en $L^{2h}(\mathbb R)$. Los otros dos conservan la condición sobre los parámetros.
* [Kosz, Mirek, Słomian y Zhang, v1](https://arxiv.org/abs/2606.12663v1), definición 1.6 y teorema 1.9. (1.10) exige $\epsilon\le1/(4hQ^{2h})$ y (1.11) incorpora $Q^{C(h)/\log\log Q}$, el coste del peso y la cota de exponente $2h$ en el continuo. El peso está sujeto a factorización y control de Fourier. No es una autorización para un peso arbitrario.
* [Słomian, v1](https://arxiv.org/abs/2609.16426v1), teorema 1.5. Para $1<p<\infty$, $p\ne2$, perfil de Schwartz fijo soportado en $[-1/2,1/2]$ con valor uno en cero y cualquier sucesión $0<\epsilon_Q\le Q^{-2}$, el crecimiento inferior $Q^{c_p/\log\log Q}$ ocurre para infinitos $Q$ con todas las fracciones canónicas. Esa cota inferior no pasa por monotonía a los denominadores primos solos.
* [Hong y Ricard, v1](https://arxiv.org/abs/2612.38713v1), definición 1.1, (3) y teorema 1.2. Se mantiene la condición de anchura al pasar a la forma completamente acotada.

Para la aplicación concreta de Tao, $Q\gg n^v$ por el postulado de Bertrand en el extremo superior, pues $n^u=o(n^v)$. Por tanto $\epsilon\ll n^{-4v}$. Con un perfil común acotado por uno en $[-\epsilon,\epsilon]$ cada coeficiente del perfil tiene módulo $\le2\epsilon$. El factor por desplazamientos de numerador es $\sum_{p\in A}\beta_p(p1_{p\mid j}-1)$, $|\beta_p|\le1$. Para $0<|j|\le n$ solo caben dos divisores primos y el módulo es $O(n^v)$. En cero vale $O(n^{2v})$. De aquí la masa absoluta $O(n^{-2v}+n^{1-3v})=o(1)$ tras el recorte con pesos acotados, y también $\mathcal B_A=o(1)$ por $s_A=O(1)$. Para recuperar el último límite sin Bertrand se puede fijar $\max(u,(1+v)/4)<b<v$. La masa del §1 da $Q>n^b$ eventualmente, con $4b>1+v>2v$. El argumento solo descarta el recorte descrito.

## 8. Falsación y ensayos independientes

El [control](control.py), SHA-256 `69ebb78122cc62b011a0940f3422eed8adc05b4cc17a2e6dd1137114c69f99e8`, trabaja con enteros, pares de enteros para las partes real e imaginaria y fracciones.

**¿Se pueden restringir las fases en un solo lado de (18)?** Tomo $n=60$, $u=3/8$, $v=2/5$, $\alpha=5/6$, $A=\{5\}$, $N=30$, $h=2/n$. Ahora $J=\{30,31\}$ y se puede tomar $E=J$. Esto comprueba la igualdad finita de operadores, independiente de $C$. A este tamaño no se usa (17).

Sea $V$ la matriz de esas dos filas de $N^2T_{K_N}1_I$ y sean $(a_j,b_j)$ sus columnas. La cantidad $nN^4U_n(h)^2$ es el cuadrado de $\|V\|_{\infty\to 2}$. La restricción del dual a vectores reales tiene cuadrado de máximo **2 341 448** con esa misma escala. La calculé de dos maneras.

* Las rectas perpendiculares a las columnas separan las direcciones reales en sectores de signos constantes. Basta evaluar los signos inmediatamente a ambos lados de cada recta, tomando una de las direcciones opuestas por simetría. Para esos signos $\sigma_j$ calculo $\|\sum_j\sigma_j(a_j,b_j)\|_2^2$. El máximo es exacto porque para cada dirección unitaria el soporte de la suma de segmentos se logra con sus signos, incluidos los límites al borde, y cada elección es admisible.
* El máximo sobre la caja real se logra en vértices por convexidad. Para las sumas con signos de los primeros $l$ vectores, guardo por cada abscisa alcanzable la mayor ordenada. Al agregar el siguiente, se actualizan ambas traslaciones. Basta la mayor ordenada por simetría central, pues la mínima tiene la opuesta en la abscisa de signo contrario.

En la caja compleja uso la fase de $z_j=965a_j+(124+957i)b_j$ con cada coordenada de $z_j/|z_j|$ redondeada hacia cero a múltiplos de $10^{-6}$. Las columnas son no nulas y el módulo resultante es $\le1$. La salida da como cota inferior exacta
$$
 \frac{2537287715251977043}{10^{12}}>2341448.
$$
Para acotar desde el dual tomo $t_j=\lfloor |z_j|\rfloor>0$. Como $124^2+957^2=965^2$, los $t_j$ se conservan al intercambiar $a_j,b_j$. Por reflexión, $d_0=\sum a_j^2/t_j=\sum b_j^2/t_j$. Para $|g_1|^2+|g_2|^2\le1$, Cauchy da
$$
 \left(\sum_j |a_jg_1+b_jg_2|\right)^2
 \le \left(\sum_jt_j\right)\left(d_0+\left|\sum_j a_j b_j/t_j\right|\right)
 <2537472 .
$$
El mutante sustituye esta cota superior por el máximo dual real y la comprobación falla. La prueba escrita usa la dualidad en el mismo cuerpo. Para la reducción de (17) se podría trabajar enteramente en reales porque la entrada recortada del autor ya es real.

**Otros contrastes.**

* En (6) con $r=5/2$, tomo valores $z|z|^2$ con $z$ entero gaussiano de módulo entero. Si $g$ suma las $L$ dilataciones sin dividir, en los residuos no nulos se verifica $(\sum|g|^2)^5\le L^9(\sum |z|^5)^6$ en 1 624 casos, con 14 igualdades. Al permitir $L=p$ se pierde el valor correcto en cero en 109 casos.
* En $n=529$, $R=22$, $L=6$, $A=\{11,13\}$, $C=\{17,19\}$ se agotan las 46 189 elecciones de clase. Hay 265 perfiles con una cuádruple en el interior. Se comparan la suma directa en $H$ y la identidad de (7), con fases $(1,i,-1,-i)$ multiplicadas por su primo y con la imagen obtenida al multiplicar además por $B_p$, retirando los factores comunes de normalización. El cuadrado de módulo de la segunda media sin normalizar es 29. Para el núcleo complejo asimétrico se contrasta la energía por plegado con la autocorrelación conjugada en los retardos divisibles. En cuatro perfiles y $L=1,2,3,6$, la suma de las convoluciones coincide en 6 352 puntos interiores con la expresión centrada de (9) y se comprueba la cota de Gram del §3. Quitar $b_\lambda$ altera los 6 352 valores.
* En (12) para $n=597$, $R=149$, $u=b=3/8$, $v=0{,}49$, el entero positivo $143$ aporta dos divisores primos de la banda. Con la suma de primos limitada a esta banda, para $r=2,4$ se verifica que $\sum_{j=1}^R\tau(j)^r/(R\sum_{p\in A}p^{-1-r})$ supera uno y es $\le2^{r-1}$. Para el ensayo de (16) con $n=2^{17}$, $N=2^{14}$ y $(u,v)=(3/8,0{,}41)$, ocho primos dan cuatro salidas simultáneas de valor $494562493/33554432$. Solo los cuatro centros aportan menos de $1/100$ al segundo momento y más de uno al cuarto, ambos divididos por $n$.
* Para (17), $n=597$, $N=228$, $\alpha=17/20$, $(u,v,c,d)=(3/8,0{,}39,0{,}40,0{,}41)$ dan $A=\{11\}$, $C=\{13\}$. Se usa $13D_\alpha=11I_{11}-13I_{13}$. El interior tiene $143=11\cdot13$ sitios. En las 143 elecciones se coteja la salida sobre todo $J$ con la referencia $11 I_{11}-1$ y los dos residuos periódicos centrados. Al multiplicar el error por $N^2$, la suma de sus cuadrados vale 1 063 749 544, igual a la suma de las energías de los dos residuos extendidos a un periodo conjunto. Tras retirar la entrada en $H$ y restaurar los factores, la salida en el único punto de $H\cap J$ vale $3633/4693$.

## 9. Reproducción, procedencia y relevo

Leí íntegros los dos ficheros de autor de B-270, el recibo, las ocho entradas de la [ficha de reserva](../../../docs/research/priority-state.json), los informes [B-196](../../packets/choque_entre_bandas/informe.md), [B-259](../../packets/espectro_farey/informe.md), [B-260](../../packets/segmentos_crt/informe.md) y [B-266](../../packets/operador_filas/informe.md) y sus alcances. El punto de partida es el equilibrio en los cruces de [B-196](../../packets/choque_entre_bandas/alcance.md) y B-266, §§1 y 5, junto con las réplicas de clase de B-259. El argumento del autor rehace las estimaciones que utiliza. No invoca la ley de sumas de B-266 con $v<3/8$ ni la cota de arcos de B-259. El §3 de esta revisión da otra prueba de la separación relevante.

Coinciden las huellas de la ficha y las de la evidencia de los relevos de B-152, B-196, B-227, B-253, B-257, B-259, B-260, B-266 y B-270. Del diario, los intentos, los dictámenes anteriores y los antecedentes indirectos consulté las partes pertinentes. No reaudité las otras vías del catálogo. La copia de reserva estaba limpia al empezar y no tenía remoto. Al cotejar la referencia local en `e023dae652706d39568d44dff72d2530c273f730`, versiones 93/13/174, la incorporación de B-273 dejó intactas la ficha de B-270, sus fuentes, controles y entrega. Se mantiene la copia registrada en el encabezado. La revisión de B-273 queda fuera de este encargo. Tras la reserva de B-274 en `deaa58a5c79078dc2c7eb1dbc0d65146b86bfee7`, versiones 93/13/175, también coinciden los registros de B-270, los ocho antecedentes y los programas de partida.

En Python 3.12.14 ejecuté las cuatro órdenes con $f$ igual a cada uno de los dos programas de B-270 y a los verificadores de autor de B-266, B-259, B-152, B-196 y B-260. Para B-270 repetí también desde cada carpeta con la ruta absoluta.

~~~sh
python3 -B "$f"
python3 -B "$f" --self-test
python3 -B -O "$f"
python3 -B -O "$f" --self-test
~~~

En todos los programas los códigos fueron 0, 10, 0, 10, con idéntica salida para cada modo entre los dos intérpretes. Se usaron límites por proceso de 8 segundos de reloj y CPU y 2 000 000 000 bytes de espacio de direcciones. En la batería de B-270 con `-B` observé un máximo de 0,979 segundos por proceso y un máximo de memoria residente de 26 792 KiB. Al repetir los cuatro modos de los dos ficheros sin `-B` observé un máximo de 1,036 segundos y las mismas salidas. Las salidas de autor, seguidas de las de revisión, fueron

~~~text
CONTROL_OK dilataciones 1176 6 muestras 2351 15 30895914492848201604/44623547391194706935 interior 2969 429 92 99
VIOLATION: Young sobre no nulos p 5 L 2 lhs 16 rhs 8
CONTROL_OK dual 2341448 2537287 2537472 dilataciones 1624 14 109 perfiles 46189 265 29 6352 divisores 1 444142053890932871617/313575292623273406500 centros 8 4 494562493/33554432 interior 143 1063749544 3633/4693
VIOLATION: (18) en J (30, 31) inferior 2537287715251977043/1000000000000 superior 2341448
~~~

SHA-256 de las cuatro salidas en ese orden, contando el salto final de línea. La primera coincide con el [recibo](../../packets/multiplicador_primos/gate0_receipt.json).

~~~text
f7d4c7aad92f15511b3169b4536d7eb42d327d1845e4c3a58802bddbf755afd5
e7cc8cd9de033cfb427a7b64aaed2d7662c5be47df6c32b2bb55c2b230550627
080e9646a6ca77cd7328e590eb2c0fd96f14bd3a4efbb57e0b2fc34074b0c607
7888cec945ed26fe0a0343224e0766dee121c3765a46d171174569236ef04ecd
~~~

El verificador del autor controla en (6) el exponente cuatro, con valores que son cubos y con la potencia cuarta de la desigualdad. El mutante repite el dilatador uno, de modo que no dispersa una masa puntual. El programa comprueba también los pliegues y los retardos del núcleo triangular y una identidad de (9) con el borde como contraste. Los 429 casos externos son discrepancias observadas. Las comprobaciones finitas de ambos programas distinguen las fórmulas y los dominios. Los límites asintóticos requieren la prueba escrita.

~~~sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/multiplicador_primos --allow-no-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier research/reviews/lectura_multiplicador/control.py --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Las dos revisiones estáticas dieron cero errores y cero avisos. El control local dio «2537 archivos, 482 módulos, 265 lemas y objetivos, 131 investigaciones y 4 reservas. Control local OK.». Sin incidencias de espacios en los cambios ni en los dos ficheros nuevos comparados con el vacío. No ejecuté Lean, no integré cambios y no modifiqué el estado.

**Relevo.** Recomiendo conservar las implicaciones de B-270 y la limitación de (12), con el radio entero en (10) y la misma elección de cuerpo en (18). La primera comprobación pendiente para aplicar este resultado es contrastar el supremo de (18) con $\min(\log(v/u),\log(d/c))$ para un solo $h_0>0$ fijo, permitiendo elegir los soportes después de conocer el operador. Los ensayos de existencia y las posibles obstrucciones en las fichas posteriores requieren su propio dictamen. Ninguna mejora de $1/e$ se deduce de esta revisión por sí sola.
