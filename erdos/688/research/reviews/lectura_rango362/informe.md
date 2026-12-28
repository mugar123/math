# B-362 · Lectura independiente de la determinación sin segmentos

Codex, `lectura_rango362`, lote 272 de Erdős 688. Revisión completa de los §§1–8 y (1)–(22) del [informe de `rango_sin_segmentos`](../../packets/rango_sin_segmentos/informe.md) y de su [programa](../../packets/rango_sin_segmentos/verificar.py), producción del orquestador de Codex en el lote 269. Los números sin otra atribución remiten a esa fuente.

**Dictamen favorable como prueba escrita en los tres dominios declarados.** En (3) se puede olvidar qué segmentos intervienen. Se conservan las etiquetas y las parejas seleccionadas que deben cruzarse, y se usa una selección con (11). Antes del arco vale la recuperación para cualquier grafo con las cotas inferior y superior de grado del resultado 2. En (4) se acota el rango de todas las columnas de (21) con la agrupación de incidencias por sitio fijada. No encontré un error que exija modificar la prueba.

**No se ha excluido (2).** La cota general sigue en $1/e$. Los anexos A y B son propuestas mías, separadas del dictamen. El anexo A construye grafos con clases reales y los grados ponderados del orden requerido en las etiquetas, para los que la recuperación exacta necesita un factor adicional $\gg\log M/\log\log M$ frente a (3). Es una obstrucción a prescindir de las demás propiedades de la selección. El anexo B muestra que todo generador de (21) no afín en una fila densa tiene allí grado de interpolación proporcional a su longitud. Localiza un caso en que se puede quitar el logaritmo de (4), reúne desviaciones de la afinidad en una columna de altura menor que el producto de dos primos y separa los grupos donde las rectas coinciden para todas las columnas.

## 1. Hipótesis y primera prueba adversa

Trabajé con $M$ entero tendiendo a infinito, $I=\{1,\ldots,M\}$, una clase **completa** $X_p$ por cada primo $M^a<p\le M^b$, $a=0.582$, $b=0.5821$ exactos. La sucesión de (2) requiere $|U|=o(M)$ para $U=\bigcup X_p$. Defino
\[
 R=M^{0.7905},\quad D=R^2/M,\quad H=M/R,\quad T_p=R/p,\quad
 K_p=M/p=HT_p,\quad E=M^{0.0001},\quad
 L=\lfloor\min(E,\sqrt{M/|U|})\rfloor.
\]
Tomo el representante $1\le c_p\le p$ de cada clase. En (1), $D=M^{0.581}$, $T_-=M^{0.2084}\le T_p<T_+=M^{0.2085}$ y $K_-=M^{0.4179}\le K_p<K=M^{0.418}$. En particular $pq>M$ para etiquetas distintas. Una pareja determina como máximo un sitio una vez dados ambos restos.

Intenté perder la simultaneidad de (11) por selección posterior de vecinos, acumular errores en los tramos del sexto momento y perder divisibilidad en (22) cuando el representante tiene denominador en la base divisible por el propio primo cobrado. El criterio de cierre fue localizar el primer paso inválido o reconstruir las tres implicaciones hasta sus cuantificadores sobre todas las realizaciones y el traslado al exponente. La búsqueda adicional del anexo A prueba qué se pierde al retener solo las cotas de tamaño y grado en las etiquetas.

Para (5), en un menor de $k$ filas de aristas se puede fijar cada primo $p$ presente y restar una de sus filas a las otras $d_p-1$ correspondientes. Las diferencias son múltiplos de $p$ en cada columna por la clase única del vértice en esa realización. Se vuelve al menor original para cada $p$. Al ser primos distintos se multiplican las potencias. Con $N'$ etiquetas presentes se paga al menos $M^{a(2k-N')}$ frente a $(M\sqrt k)^k$ por Hadamard. En $k\asymp M^{0.4}$ el exponente superior por fila es $1.2+o(1)>2a$. Esta comparación explica por qué conviene separar recuperación entera y rango.

## 2. Cambios posibles y energía, (6)–(8)

Si cambia el resto de $p$ en $\delta\ne0$ y el de $q$ permanece, resto las posiciones de los dos cruces en el orden de ese cambio. Obtengo $z=qm$, $0<|z|<M$, $z\equiv\delta\bmod p$. Para la lista $Q_p(\delta,j)$ se toma $|z|<M/j$. Hay a lo sumo $1+2K_p/j$ enteros de esa clase en tal intervalo. Cada uno admite a lo sumo un divisor primo en la franja. Esto prueba (6) sin conocer las posiciones.

Para $\delta,\delta'\ne0$ elijo $u,v$ de altura mínima $h=\max(|u|,|v|)$, con $v\delta'\equiv u\delta\bmod p$ y $p\nmid uv$. Si un vecino admite ambas diferencias, los testigos $qm,qm'$ dan como elección $v=m$, $u=m'$, luego $h\le K<p$. Una elección mínima es primitiva. Si $vm'-um=0$, entonces $(m,m')=t(v,u)$ y $qt\equiv\delta/v\bmod p$, con $0<|qt|h<M$. Es precisamente la lista corta que se resta en (7).

En otro caso $vm'-um$ es múltiplo no nulo de $p$, de módulo $\le2hK$. Hay $O(hK/p)$ valores, incluido el caso de ninguno. Para cada valor las parejas difieren en múltiplos de $(v,u)$, de modo que hay $O(1+K/h)$ en la caja. Cada $m$ fija una clase de $q\bmod p$, con a lo sumo $1+M^b/p$ representantes. El producto da $O(K^2 M^{b-a}/p)=O(M^{0.2541})$. Para $\delta$ fijo a lo sumo $4\lfloor B\rfloor^2$ elecciones de $\delta'$ admiten $h\le B$, contando pares con signos. Esta última cuenta también vale sin testigo común.

En (8) normalizo Fourier sobre $\mathbb Z/p\mathbb Z$ con la suma sin dividir en la transformada. Si $F(l)=\sum_{0<|m|\le K}\exp(2\pi i lm/p)$, Parseval para $g$ da
\[
 \sum_\delta g(\delta)^2=p^{-1}\sum_{l\bmod p}\left|\sum_{q\in A}F(lq)\right|^2 .
\]
En $l=0$ sale $O(d^2K^2/p)$ con $d=|A|$. Las dos sumas geométricas dan $|F(l)|\ll p/\min(l,p-l)$ en $0<l<p$. Para $S_l=\sum_{q\in A}|F(lq)|$, $l\ne0$, se tiene
\[
 \max S_l\ll M^{b-a}p\log(2p),\qquad \sum S_l\ll d p\log(2p).
\]
La primera usa la multiplicidad máxima de $q\bmod p$, la segunda que cada $q$ es una unidad. Multiplicar y dividir por $p$ da el otro sumando. Con $d\le2LK_p\le2M^{0.4181}$ los exponentes son $1.0902$ y $1.0003$ antes del logaritmo en el segundo. La holgura lo absorbe. Contar todos los testigos de la caja solo aumenta el mayorante de las listas.

## 3. La selección y la nueva retirada, (9)–(13)

### 3.1. Masa inicial y premisas de B-359

El producto de los primos de $(m,2m]$ divide a $\binom{2m}{m}\le4^m$. Sumando en potencias de dos da $\sum_{p\le x}\log p\ll x$, y separando en $\sqrt x$ da $\pi(x)\ll x/\log x$. En $\log(\lfloor x\rfloor!)$ eliminar las potencias superiores cuesta a lo sumo $x\sum_{j\ge2}\log(j)/(j(j-1))=O(x)$. Redondear las primeras cuesta $O(x)$ por la primera cota. La comparación con la integral de $\log t$ y la sumación parcial contra $1/\log t$ dan
\[
 \sum_{p\le x}\frac{\log p}{p}=\log x+O(1),\qquad
 \sum_{M^\alpha<p\le M^\beta}\frac1p
   =\log(\beta/\alpha)+O(1/(\alpha\log M))
\]
para $0<\alpha\le\beta$ con $M^\alpha\ge2$. Así $\sum |X_p|=(\log(b/a)+o(1))M$ uniformemente, contando el redondeo $O(\pi(M^b))$. Los sitios con menos de $2L$ clases cuestan a lo sumo $2L|U|\le 2\sqrt{M|U|}=o(M)$ en incidencias. En los demás, los $\lfloor L/2\rfloor$ siguientes en el orden cíclico dan grado $2\lfloor L/2\rfloor$ por etiqueta, sin duplicar la pareja en sentido inverso ni en otro sitio. Esto prueba (9), pues $L|X_p|\le 2LK_p$. El grafo $\mathcal B$ y **todas** sus vecindades $A_p$ se fijan en este punto.

Rehice el argumento de [B-359](../../packets/arcos_incidencias/informe.md) §§2–6 que permite conservar sus §§1.1–1.3 y 6.2. En los párrafos siguientes los números de este antecedente llevan su nombre.

* Para $T_p\le t<2T_p$ los pasos $s=pt$ están en $[R,2R)$. Dos fracciones reducidas distintas de esa etiqueta distan al menos $1/(ptt')>p/(4R^2)>2c/M$ con $c=1/100$. Dos etiquetas no comparten denominador, pues $pq>M>2R$ eventualmente. La separación general $1/(4R^2)$ permite a lo sumo $1+8cD$ etiquetas en un arco. En un segmento $x=x_0+js$, la oscilación de $\theta x-jh$ es $\le c$. Para $\rho$ uniforme independiente de $\theta$, el piso de $\theta x+\rho-jh$ es constante salvo medida $\le c$. Los dos segmentos por un encuentro sobreviven juntos con probabilidad $\ge1-2c$. Tienen entre $H/2-1$ y $H+1$ puntos y $w=hx-s\lfloor\theta x+\rho\rfloor$ constante, de módulo $\le(1+c)s$, congruente con $h c_p\bmod p$. Los residuos de $w\bmod s$ separan los segmentos de una etiqueta. En el ensayo descartado de paso primo se conserva la precisión del [dictamen anterior](../lectura_arcos359/informe.md) sobre $2c(p-1)/M$ para fracciones interiores.
* Para $s=pt,s'=qt'$ coprimos, $cD/4\le d\le cD/2$, $(d,ss')=1$, elijo $h\equiv d(s')^{-1}\bmod s$, $0<h<s$. Entonces $0<h'=(hs'-d)/s<s'$ por $d<s'$, y ambas fracciones son reducidas. El arco común mide $2c/M-d/(ss')\ge3c/(2M)$ y no toca los extremos pues $2R=o(M)$. Los arcos por terna $t,t',d$ de una pareja con signo fijado son disjuntos por la unicidad anterior. Sin la condición de primo grande se obtienen $\gg T_pT_q D$ ternas exigiendo coprimalidad dos a dos en $t,t',d$, pues $p,q>D$ y superan a $t,t'$. Así se verifica también la demostración mínima del final de §3.2 de B-362.
* Para conservar B-359 (6) pongo $d=\ell k$ con $D/E<\ell\le D/\sqrt E$ primo. Es único por $(D/E)^2>D$. Como $\ell>2T_+$ basta la coprimalidad dos a dos en $k,t,t'$. Para ambos recuentos, en cada uno de los tres intervalos el extremo superior es a lo sumo dos veces la longitud y la longitud mínima tiende a infinito. El resto chino para primos $l\le B$ da el producto de $1-3/l^2+2/l^3$ más $o_B(1)$. El producto infinito es positivo. Para $l>B$ la proporción prohibida en cada par es $O(l^{-2})$ contando múltiplos hasta el extremo superior. Se fija primero $B$ grande. Por $\sum 1/\ell\to\log((0.581-\eta/2)/(0.581-\eta))>0$ con $\eta=0.0001$, se mantiene la cota inferior de ternas. La medida por pareja es $\asymp T_pT_q D/M$ y para múltiplos fijos es $O(D/M)$ por los $O(D)$ valores de $d$. Tras el corte vertical y el peso $1/(T_pT_q)$ la esperanza total es $\asymp LD$.

### 3.2. Costes de las retiradas anteriores

**Base común.** Si la red $(u/\sqrt M,\sqrt M(v-\theta u))$, $(u,v)\in\mathbb Z^2$, tiene un vector no nulo de norma $<1/E$, se tiene $0<|u|\le\sqrt M/E$. En el arco de la pareja,
\[
 z=hu-sv,\quad z'=h'u-s'v,\quad |z|,|z'|\le3\sqrt D/E,\quad
 s'z-sz'=du\ne0 .
\]
Para $s,s'$ fijos hay $O(D/E^2)$ parejas $z,z'$. Cada entero no nulo de altura polinómica tiene $M^{o(1)}$ divisores uniformemente. Basta usar $j+1\le l^{\epsilon j}$ para primos $l$ suficientemente grandes y acotar el cociente en los demás. La medida perdida por pareja de múltiplos es $o(D/M)$. Fuera de la excepción, un vector mínimo de longitud $\lambda\ge1/E$ se completa a una base de covolumen uno con segundo vector de componentes paralela $\le\lambda/2$ en módulo y perpendicular de módulo $1/\lambda$. De la minimalidad $\lambda^2\le\lambda^2/4+1/\lambda^2$. La base y su inversa son $O(E)$ entrada por entrada. Aplicar sus coordenadas a los puntos y direcciones ya escalados, de normas $O(\sqrt M)$ y $O(\sqrt D)$, da las dos cajas mediante una misma transformación entera unimodular.

**Posiciones y separación.** Para la tercera etiqueta $l$ y $s''=lt''$ tomo $e=hs''-h''s$, $v=dt''$. Entonces $lv\equiv s'e\bmod s$, $|v|\le DT_l$, $|e|\le D$ y $v\ne0$. Fijo $t$ de $p$. La red escalada por $DT_l,D$ tiene covolumen $s/(D^2T_l)$ por $(l,s)=1$. Si su mínimo es $\lambda$, las paralelas al vector mínimo están separadas por el covolumen dividido por $\lambda$, con paso $\lambda$ en cada una. En la caja unidad hay $O(1+1/\lambda+D^2T_l/s)$ puntos, contando solo el origen si $\lambda>\sqrt2$. Con $B=M^{0.0004}$, para $\lambda\ge B/D$ son $O(D/B)$ por $DT_l/s\le D/l\le M^{-0.001}$. Cada $v\ne0$ permite $M^{o(1)}$ divisores $d$.

Si $\lambda<B/D$, hay $lv_0=qt'e_0+sj$ con $|v_0|\le BT_l$, $0<|e_0|\le B$ y $|j|\le3B$. En efecto $e_0=0$ implicaría $s\mid v_0$ y $BT_l<s$. Para cada $e_0,j$ queda determinado $t'\bmod l$ con una posibilidad a lo sumo. Las $O(B^2)$ excepciones cuestan $O(D/M)$ cada una. Así la medida con $t$ fijo es
\[
 \ll (T_qD/M)(M^{-0.0004+o(1)}+B^2/T_q)
 \ll (T_qD/M)M^{-0.0003}.
\]
En los sitios $x_{pq}+jpt$, $|j|\le E$, hay a lo sumo $(2\lfloor E\rfloor+1)L$ competidoras de la arista en $p$, excluida la propia. Están fijadas antes de recorrer $t'$. Sumando en $t$ y en ambos extremos, con el signo correspondiente de $d$, se pierde una fracción $O(ELM^{-0.0003})=o(1)$. Esto ya incluye el sitio repetido.

**Factores grandes.** Para no depender de una descarga externa reconstruí la alternativa del anexo A del lector de B-359 al uso de Burgess. En B-359 (13), $N\le2LM/p$, $J=\lfloor2T_+\rfloor$, $A_\chi=\sum_{q\in A_p}\chi(q)$, $B_\chi=\sum_{1\le j\le J}\chi(j)$. La ortogonalidad de caracteres de las unidades, la desigualdad triangular para las fases de los dos coeficientes no nulos, y Hölder dan, con media sobre todos los caracteres,
\[
 \#\text{soluciones}\le \mathbb E|A_\chi B_\chi|^2
 \le (\mathbb E|A_\chi|^2)^{2/3}
      (N^2\mathbb E|B_\chi|^6)^{1/3}.
\]
El primer momento entre paréntesis es $\le N(1+M^{b-a})$. En el sexto, fijada una terna hay $\le1+J^3/p$ valores para el otro producto y $M^{o(1)}$ ternas por producto por la cota de divisores. Como $J^3>p$, sale $\mathbb E|B_\chi|^6\ll J^6 M^{o(1)}/p$. Para $N>0$ el cociente sobre $NJ^2$ es $\ll M^{(-0.1639+0.0002)/3+o(1)}\ll M^{-0.054}$. Si $N=0$ la cuenta es vacía. Esto supera el ahorro $0.0079$ requerido. Para la vía del autor de B-359, la hipótesis sobre Treviño y los márgenes de $J^{2/3}p^{1/9}(\log p)^{1/3}$ son los de su [lectura §4](../lectura_arcos359/informe.md). No consulté de nuevo ese PDF.

En una repetición de $\ell$ se tiene $vqt_q-uq't_{q'}=jpt_p$ con $1\le |u|,|v|\le E$ por eliminación de los dos determinantes orientados y por la unidad $h_p$. Aquí $0<|j|\le4E$, pues $q$ no divide $u q't_{q'}$. Dados los vecinos, sus múltiplos y $u,v,j$, la igualdad fija $t_p$. Cobrando la medida de una arista a pasos fijos y el peso máximo, la pérdida integrada por $p$ es
\[
 \ll (D/M)N M^{-0.0079} E^3(T_+/T_-)^2=o((D/M)N)
\]
para $N>0$. Sumando en $p$ se pierde $o(LD)$. Cada contacto entero con $w=xh-ys$ da menores $\pm d,\pm xd,\pm yd$. Su contenido es $d$ y los dos pasos son invertibles módulo $d$. Por ello se mantienen las congruencias de B-359 (7).

### 3.3. Varianza sobre el círculo y retirada de B-362

Para $s=qt$ en el rango correspondiente, la presencia de la fracción reducida de denominador $s$ implica $\|s\theta\|\le 1/H$ por $s<2R$. No hay recorte de las fracciones interiores en los extremos. Se puede mayorar la activación por $B_q$ de §3.1 aunque cuente fracciones sin reducir. La indicadora $F_s$ tiene media $2/H$. Para $g=(s,s')$, condicionado a $s\theta\bmod1$, el otro argumento $s'\theta\bmod1$ es uniforme en una traslación de una malla de $s/g$ puntos, cada uno con multiplicidad $g$ en las $s$ preimágenes. El error en la probabilidad del arco es $\le2g/s$. Integrando solo con $F_s=1$ queda
\[
 |\mathrm{Cov}(F_s,F_{s'})|\le 4g/(H\max(s,s'))
\]
por simetría, incluso en la diagonal.

Con $q\ne q'$ el divisor es $(t,t')$ y en otro caso $q(t,t')$, pues $t,t'$ son menores que todos los primos de la franja. Por $\gcd(t,t')\le\sum_{j\mid t,\,j\mid t'}j$, la suma de esos máximos comunes divisores de multiplicadores es $\ll T_qT_{q'}\log M$. Se usan a lo sumo $2T_q/j$ múltiplos de $j$ en el primer intervalo y lo mismo en el segundo. Por tanto, para $J\subseteq A_p$ con $|J|\le3K_p$,
\[
 \mathbb E Z_J\ll |J|/K_p,\qquad
 \operatorname{Var} Z_J\ll
 \frac{(|J|^2+M^b |J|)\log M}{M T_p^2}\ll M^{-0.4155}.
\]
En (10) el mayor exponente antes del logaritmo es $0.5821+0.418-1-0.4168=-0.4167$.

Para que (11) pueda fallar hace falta $|A_p\cap Q_p(\delta)|\ge T_pT_- M^{-0.02}$. De lo contrario el lado izquierdo está acotado por $M^{-0.02}$ para **todo** $j$. Por (8) quedan $O(M^{1.0902-2(0.4168-0.02)})=O(M^{0.2966})$ residuos. Para cada uno uso las potencias de dos hasta $M$. Para un $j$ intermedio basta bajar a la potencia anterior, perdiendo a lo sumo un factor dos en $1/j$. Para $j>M$ no hay testigos. Los conjuntos $J=A_p\cap Q_p(\delta,j)$ satisfacen $|J|\le3K_p$ por (6). Tienen $\mathbb E Z_J\ll 1/j+1/K_p$ y $1/K_p\le M^{-0.4179}$. Chebyshev con umbral $M^{-0.02}$ sobre la media y unión de las excepciones cuestan por $p$
\[
 O(M^{0.2966-0.4155+0.04}\log M)=O(M^{-0.07}).
\]
No se condiciona a que $p$ esté activa.

Al retirar todas las aristas tocadas se puede olvidar incluso que debían activarse ambos extremos. La pérdida esperada es $\ll LM^{1-0.4168-0.07}=LD\,O(M^{-0.0678})$. Es (12). Todas las retiradas se pueden marcar en el experimento original y sumar sus costes. La esperanza restante sigue siendo $\gg LD$. Se fija una pareja $\theta,\rho$ con peso al menos $c_0 LD$. Retirar sucesivamente segmentos deficientes cuesta $\le c_1 L/T_p$ por segmento, con menos de $2T_p$ por etiqueta, y retirar etiquetas deficientes cuesta $\le c_1 L$ por etiqueta. El total $\le3c_1 L(1+8cD)$ deja al menos la mitad para $c_1$ pequeño. Se preservan las propiedades de B-359, (11) en las etiquetas retenidas y
\[
 n\ll D,\qquad N(p)\subseteq A_p,\qquad \sum_{q\in N(p)}1/T_q\gg L T_p.
\]
También se mantienen los grados ordinarios de B-359. Para $m'$ segmentos se tiene $m'\ll nT_+\ll M^{0.7895}$. Por las dos podas los grados son $\gg LT_-^2$ en las etiquetas y $\gg LT_-$ en los segmentos. Se usan $0.4168>0.581(0.717)$ y $0.2084>0.7895(0.263)$. En la versión mínima del final de §3.2 de B-362 basta la cuenta de ternas sin factor grande, el peso medio de (9), la retirada nueva y la poda de etiquetas. Esa versión prueba (11) y (13) sin las otras exigencias del arco.

## 4. Bloques que determinan un resto, (14)–(17)

En la selección anterior al arco se pueden eliminar etiquetas de grado $<cLK_p$ en cualquier orden porque cuestan en total $\le cL\sum_p K_p=O(cLM)$. Para $c>0$ fijo suficientemente pequeño quedan $\gg LM$ aristas. El razonamiento siguiente cubre además un grafo simple cualquiera con $cLK_p\le\deg(p)\le2LK_p$ en esta franja, con $L\to\infty$ y $L\le E$ aun sin (2).

En un $p$ fijo uso los pesos $\nu(q)=1/(T_pT_q)$ después del arco y $\nu(q)=1/K_p$ antes. Ambos están acotados por $1/(T_pT_-)\le M^{-0.4168}$. Pongo $m=\sum\nu(q)$ y $f(\delta)$, $f(\delta,\delta')$ para la masa de una lista y de una intersección, restringidas a los vecinos. En adelante $\delta,\delta'$ son no nulos. Por los grados, $m\gg L$. El límite superior usa la dependencia exacta
\[
 K_p/(T_pT_-)=H/T_-=M^{0.0011},\qquad m\le 2L M^{0.0011}\le2M^{0.0012}.
\]
Por (11) con $j=1$ o directamente por (6) antes del arco, $\max f\ll1$. Según (8) se tiene $\sum f^2\ll M^{1.0902-0.8336}=M^{0.2566}$. Estas son las tres partes de (14).

En (15) la parte transversal cobra $O(M^{0.2541-0.4168})=O(M^{-0.1627})$. La lista corta aporta $O(1/h+M^{-0.02})$ por (11) y antes del arco cuesta $\le1/K_p+2/h$. Para la segunda línea uso (6) en ambos casos, que da $\le M^{-0.4168}+2M^{0.0011}/h$. Las dos estimaciones se extienden a las intersecciones vacías.

Para $\mathcal D_t=\{\delta:f(\delta)\ge t\}$ de tamaño $J>0$ sea $d_q$ el número de esas listas que contienen a $q$. Cauchy con pesos $\nu$ da
\[
 t^2J^2\le\Big(\sum\nu(q)d_q\Big)^2
 \le m\sum\nu(q)d_q^2=m\sum_{\delta,\delta'\in\mathcal D_t} f(\delta,\delta').
\]
Con $\delta$ fijo la $i$-ésima altura en orden creciente es $\ge\sqrt i/2$ por §2. Por tanto $\sum_{\delta,\delta'}h^{-1}\ll J^{3/2}$ incluyendo la diagonal. Para $t\ge M^{-0.006}$, $mM^{-0.02}\ll M^{-0.0188}=o(t^2)$, y para $t\ge M^{-0.066}$, $mM^{-0.1627}\ll M^{-0.1615}=o(t^2)$. Tras absorber en cada caso el término en $J^2$, se obtiene (16), con cotas $O(m^2 t^{-4})$ y $O(m^2 M^{0.0022}t^{-4})$ respectivamente. El caso $J=0$ es inmediato.

Al sumar $f^6$ en $[t,2t)$ la contribución es a lo sumo $(2t)^6 J$. En el tramo alto se suman $O(m^2 t^2)$ hasta un extremo acotado. En el intermedio la suma geométrica da $O(m^2M^{0.0022-0.012})$. Por debajo de $M^{-0.066}$, $\sum f^6\le M^{-0.264}\sum f^2\ll M^{-0.0074}$. Así $\sum f^6\ll m^2$ sin un factor de número de tramos. En seis extracciones independientes con reposición de ley $\nu/m$, la probabilidad de que exista un cambio no nulo admitido por las seis está acotada por $\sum (f/m)^6\ll m^{-4}=o(1)$ por $L\to\infty$.

Un bloque fuera del suceso de (17) se comprueba solo con los primos y $M$. Para **cualesquiera** restos revelados en el bloque hay a lo sumo un resto compatible en $p$, pues dos producirían precisamente una diferencia común. Si se parte de una realización, existe tal resto. Las repeticiones se pueden suprimir al hacer las consultas.

## 5. Una sola muestra sin recargo logarítmico

Doy a cada etiqueta su propio proceso de Poisson, independiente de los demás, con intensidad $w_q=1/T_q$ o $1$ respectivamente. Casi seguramente no hay empates entre primeras llegadas. En el proceso restringido a $p$ y sus vecinos, de intensidad total $W_p+w_p$, las letras son independientes de ley proporcional a las intensidades. Se obtiene integrando la densidad $w_i\exp(-(W_p+w_p)t)$ del primer suceso de $i$ y reiniciando los relojes por falta de memoria. El orden de primeras llegadas es común a todo el grafo.

Sea $r=W_p/(W_p+w_p)$ y $\beta_p$ la probabilidad condicional de fallo del bloque completo de seis, con ley de vecino $w_q/W_p=\nu(q)/m$. El suceso de que $p$ vaya a la muestra tiene probabilidad exacta
\[
 P_p=(1-r^6)+r^6\beta_p P_p
     =\frac{1-r^6}{1-r^6\beta_p}.
\]
En efecto, una primera aparición de $p$ dentro de las seis letras obliga a pagarla. Se reinicia solo al terminar un bloque de vecinos que falla. Por (17), $\beta_p\le1/2$ para $M$ suficientemente grande en la sucesión, uniformemente en $p$. Luego $P_p\le 12w_p/W_p$. La suma de esas probabilidades es $O(n/(LT_-^2))$ después del arco y $O(N/(LK_-))$ antes. Basta una realización del orden de coste no superior a la media, sin independencia de las decisiones en etiquetas diferentes.

Cada bloque válido retenido sucede antes de la primera llegada de $p$, por lo que todas sus etiquetas preceden a $p$. Se dan primero los restos de la muestra y se sigue el orden en las demás. Una búsqueda exhaustiva finita del orden y los bloques válidos usa solo el grafo, los primos y $M$. Así el orden, la muestra y las consultas sirven a la vez para **toda** asignación que realice las parejas prescritas. Pueden existir cruces adicionales y cambiar los contactos o el reparto en segmentos.

## 6. Agrupación por sitios, propagación y determinantes

### 6.1. El paso combinatorio, (18)–(20)

Se vuelve a las incidencias originales de (2), en una selección aparte. El retiro de filas de grado $<c_2K_p$ y de sitios de grado $<L$ cuesta a lo sumo $c_2\sum K_p+L|U|$, dejando $\gg M$ incidencias por §3.1 con $c_2$ suficientemente pequeño. Los sitios son ahora conjuntos de etiquetas, dos cualesquiera con a lo sumo un vértice común por $pq>M$. Para $M$ grande se tiene $k=\lfloor c_2K_-\rfloor\ge2$ y $L\ge3$. Se obtiene (18), con $N\ll M^b/\log M$ por la cuenta de primos.

En este hipergrafo cierro bajo la regla de dos vértices antes de cada elección. Un sitio con desconocidos tiene cero o un conocido. En los sitios con uno conocido conecto todos sus desconocidos. Una componente se conoce entera si alguno de sus vértices se incorpora al cierre. Si ninguno se incorpora, todos sus enlaces sobreviven. De aquí la monotonía de cada tamaño truncado $b_v$ de §6.2 y del potencial $\Phi=\sum\log b_v$ con $B=kL$. Cada elección en una componente de tamaño $\ge B/2$ conoce $\ge B/2$ vértices nuevos y hay a lo sumo $2N/B$ de esas elecciones.

Si todas las componentes tienen tamaño $<B/2$, cuento pares ordenados $(p,q)$ de desconocidos distintos donde elegir $q$ al menos duplica $b_p$. En un sitio de tamaño $l$ hay los casos siguientes.

* Con un conocido, cada $p$ desconocido dispone de $l-2\ge L/3$ elecciones de $q$. El cierre conoce todo el sitio.
* Sin conocidos, si una componente ocupa $h\ge l/2$ vértices, los $h(h-1)\ge l^2/8$ pares en ella sirven, también para $l=3$.
* En otro caso más de $l^2/4$ pares no ordenados están en componentes diferentes. Oriento cada par desde la menor hacia la mayor por **tamaño total de la componente**, desempatando arbitrariamente. Hay al menos $l/4$ primeros vértices distintos $p$. Para cada uno fijo un segundo vértice $r$ y tomo cualquiera de los $l-2$ restantes como $q$. Si $p$ sigue desconocido, $r$ también, pues ya se conoce $q$. Sus dos componentes se han unido. El truncamiento en $B$ permite duplicar $b_p$.

Así por cada sitio se obtienen al menos $L/12$ veces su número de incidencias desconocidas en pares. Ningún par pertenece a dos sitios. Para un mismo $q$ se suman incrementos de sumandos distintos del potencial. Si quedan $s'$ desconocidos resulta $\sum_q\Delta_q\ge(\log 2)s'kL/12$, que prueba (20). En cada uno de estos pasos se puede ganar $(\log2)B/12$. Como $\Phi\le N\log B$, al añadir las elecciones de componentes grandes se obtiene (19). Dar todas las semillas al principio conserva la propagación, pues el cierre es monótono por inclusión de las semillas.

### 6.2. Una base ordenada aun con representantes dependientes, (21)–(22)

Fijo los sitios abstractos y formo la matriz de **todas** las columnas enteras de altura $\le M^{1.08}$ que coinciden módulo $p$ dentro de las filas de sitios incidentes en $p$. La matriz es finita. Se admite que dos sitios tengan igual valor. De $s$ semillas tomo un representante por semilla y guardo una base de esas filas, de tamaño $r_0\le s$. Cuando dos etiquetas ya conocidas permiten incorporar otras en un sitio, registro la fila de ese sitio como representante de las nuevas, ampliando la base solo si procede. Recorro después los demás sitios.

El invariante es que el representante de toda etiqueta conocida pertenece al espacio generado por la base actual. Incluso si el sitio que se está leyendo ya era un representante, su fila entonces no aumenta el rango. Por ello **cada** fila que sí lo aumenta después del bloque inicial tiene dos etiquetas distintas representadas en el espacio de las estrictamente anteriores.

Fijo un prefijo de $j\ge r_0$ filas de la base ordenada y cualesquiera $j$ columnas de menor $\Delta\ne0$. Fijo también, para cada fila posterior a las iniciales, dos etiquetas como arriba. Para un primo $p$ trato en orden inverso todas las filas que lo han elegido, restándoles el representante correspondiente en las mismas columnas. La restricción a esas columnas conserva la pertenencia al espacio racional anterior. La multilinealidad hace invariante el determinante. **Se resta la propia fila entera.** No se reducen módulo $p$ los coeficientes racionales de su expresión, ni se presupone que sus denominadores sean unidades. Las filas tratadas son ahora múltiplos de $p$ por (21). Si $p$ se cobró $m_p$ veces, $p^{m_p}\mid\Delta$. Se repite a partir del mismo menor original para cada primo. Como $\sum m_p=2(j-r_0)$,
\[
 M^{2a(j-s)}\le M^{2a(j-r_0)}\le|\Delta|
       \le(M^{1.08}\sqrt j)^j
\]
para $j\ge s$, por Hadamard. El menor puede cambiar al cambiar el prefijo.

Por (18)–(19), $s\ll N\log M/(LK_-)\ll M^{2b-1}/L$. Es positivo porque hay incidencias y el cierre exige dos vértices. Si el rango fuera al menos $1000s$, tomaría $j=1000s\le M^{0.1644}$ eventualmente. Entonces $2a(999/1000)=1.162836>1.08+0.1644/2=1.1622$, imposible. El prefijo evita pagar la raíz del rango total desconocido. Una base de filas da las coordenadas de recuperación lineal de (4) para **todas** las columnas de (21) simultáneamente.

## 7. Distinciones y efecto en Erdős 688

En $[1,100]$ las clases de $1$ en $11,13,17$ dan el mismo sitio. Cambiar a $7$ en $11$ conserva las tres aristas y lleva los dos cruces de $11$ a $40,18$. Cambiar a $6$ en $11$ exige $x=1+13j$ con $j\equiv8\bmod11$, cuyo primer valor positivo es $105$. El grafo de parejas y la agrupación de esas parejas distinguen conjuntos de realizaciones. El ejemplo ilustra información local, sin la premisa asintótica (2).

* En [B-359 §7.3](../../packets/arcos_incidencias/informe.md) se fijan pasos, numeradores y encuentros por pares de segmentos. Al pasar de sus términos $w_v$ a un solo incremento por etiqueta en su (23), se fijan también las diferencias internas. B-362 (3) alcanza el orden de esa última muestra para recuperar restos enteros a partir de las parejas de **etiquetas**. No afirma esa cota de dimensión para los vectores de posiciones de cruce sin agrupar.
* El [anexo C de su dictamen](../lectura_arcos359/informe.md) fija pasos, numeradores y el reparto en segmentos, y usa $O(n/(LT_-))$ etiquetas. Su anexo D usa solo el grado ponderado inferior en etiquetas y consigue progresiones de opciones de longitud $1+O(M^{0.0011}/L)$ con $O(n\log M/N_*)$ etiquetas, donde $N_*$ es el grado mínimo. Comparte con §2 la resta de posiciones. B-362 aprovecha la retirada (12) en una selección que satisface (11). La palabra «indispensable» de §8 se circunscribe a la prueba dada. Nada impide buscar otra demostración en una familia más estructurada.
* En [B-345](../../packets/semilla_global/alcance.md) se muestrean clases de un perfil previo del problema original bajo la raíz, sin entregar el grafo. Con pérdida decreciente se reproduce una pérdida decreciente en probabilidad. El recorte de la lista conjunta es otra garantía. B-362 no obtiene el grafo ni reproduce esa conclusión sin las parejas. [B-353](../../packets/anclas_rigidas/alcance.md) trata funciones afines de los índices originales, compatibles en marcas de una selección de grupos distinta. La condición (21) es congruencial, sin exigir afinidad, inyectividad ni las hipótesis de la segunda selección de B-337. No se trasladan las dimensiones entre esos dos espacios.

Si no hubiera una sucesión de (2), el mínimo finito por tamaño daría $|U|\ge\delta M$ para cada elección y todo $M$ grande, con $\delta>0$ fijo. Sirven $u=0.367880$, $v=0.367882$, pues $u\sum_{j=0}^9 1/j!>1$ y $a(1-v)>v$. Para corte fijo $0<z<1/e$ en $[1,N_0]$ dejo al final los primos $N_0^u<l\le N_0^v$. La fila de $l$ de primer término $x_l$ tiene $M_l=1+\lfloor(N_0-x_l)/l\rfloor=N_0/l+O(1)$ términos. Para $M_l^a<p\le M_l^b$ se tiene $p>N_0^v$ uniformemente. La clase previa de $p$ visita precisamente los índices $i\equiv1+(c_p-x_l)l^{-1}\bmod p$ entre $1$ y $M_l$.

En cada fila se pierden al menos $\delta M_l$ aciertos por la unión de esas visitas. Un sitio ya cubierto origina una pérdida por cada nueva incidencia, de modo que no se duplica un mismo descuento. Por la suma de recíprocos de §3.1,
\[
 W/N_0\ge\delta\log(v/u)-o(1),\qquad
 \limsup_{N_0\to\infty}\varepsilon_{N_0}\le
 \exp(-1-\delta\log(v/u))<1/e
\]
bajo la premisa indicada. En efecto la capacidad es $(-\log z+o(1))N_0$ y se excluye todo corte fijo entre el último umbral y $1/e$. Toda cobertura a un corte superior se extendería a ese $z$ con el extremo inferior estricto. A la inversa, con cortes tendiendo a $1/e$ y $o(N_0)$ huecos se tendría $W=o(N_0)$ y el mismo recuento exigiría uniones de densidad decreciente en alguna sucesión de filas. Las tres conclusiones revisadas permiten todavía una asignación que escoja precisamente su propio grafo. Sigue abierta la premisa de densidad positiva.

## Anexo A · Una obstrucción con los grados de las etiquetas

**Propuesta de esta lectura.** Intenté deducir (3) directamente del tamaño y los grados ponderados que maneja el anexo D del dictamen de B-359. La siguiente construcción muestra el fallo incluso imponiendo cotas superiores de los mismos órdenes. Para todo $M$ suficientemente grande tomo los parámetros de (1) y, en este anexo, $L=\lfloor\log\log M\rfloor$. Hay grafos simples de etiquetas de la franja tales que
\[
 n\asymp D,\qquad
 \sum_{q\sim p}1/T_q\asymp L T_p\quad(\text{todo }p),\qquad
 \sum_{pq\ \text{arista}}\frac1{T_pT_q}\asymp LD,\qquad
 \deg(p)\le2LK_p.
 \tag{A1}
\]
Sus aristas se pueden realizar con una clase por etiqueta en $I$. Toda muestra que determine los restos en **todas** las realizaciones de las aristas prescritas necesita al menos
\[
 \gg \frac{n}{LT_-^2}\frac{\log M}{\log\log M}
 \tag{A2}
\]
etiquetas. Se permiten cruces adicionales. No se supone (2), ni se pide un arco común. La construcción dejará muchas aristas en un único sitio en una parte del grafo. En particular queda fuera de B-359 §§1.2–1.3 y fallará (11).

### A.1. Elección aleatoria de centros

Pongo $X=M^b$, $t_0=X^2/M=M^{0.1642}$, de modo que $D/t_0=T_-^2$. Elijo dos conjuntos disjuntos $P,Q$ de primos de $(X/C,X]$, cada uno de tamaño $\asymp X/\log M$ con $C$ fijo suficientemente grande. Es posible por la diferencia de las sumas de $\log p/p$ de §3.1, tomando $\log C$ mayor que dos veces el tope del resto más uno, y por la cota de $\pi$. Como $b>a$, el intervalo queda dentro de la franja eventualmente. Todas sus etiquetas tienen $T_p\asymp T_-$ y $K_p\asymp K_-$.

Tomo
\[
 t=\left\lfloor t_0\log M/L^2\right\rfloor,\quad
 l=\lfloor\log M/L\rfloor,\quad
 J=[K_-/4,K_-/3]\cap\mathbb Z,\quad m=|Q|.
\]
Elijo independientemente $t$ pares $(p_i,d_i)$, con $p_i$ uniforme en $P$ y $d_i$ uniforme entre los restos no nulos módulo $p_i$. Los $p_i$ son distintos con probabilidad $1-o(1)$ por $t^2/|P|\ll M^{3b-2}\log^3 M=o(1)$. No condiciono los cálculos a ese suceso.

Un centro $i$ acepta a $q\in Q$ si $qj\equiv d_i\bmod p_i$ para algún $j\in J$. En tal caso su marca $j$ es única y condicionalmente uniforme en $J$, pues $0<j<p_i$. La probabilidad común es
\[
 \rho=\mathbb E_{p\in P}\frac{|J|}{p-1}\asymp 1/t_0.
\]
Para $q\ne q'$ la probabilidad $\beta$ de aceptar a ambos en un ensayo cumple
\[
 \beta\ll |J|^2/(|P|X)\ll(\log M)/t_0^2 .
 \tag{A3}
\]
En efecto, para cada $j,j'\in J$ el entero $qj-q'j'$ tiene módulo $<M$ y no es cero porque $j,j'<\min(q,q')$. Tiene a lo sumo un divisor primo en $P$. Fijado este, $d_i$ está determinado.

También se necesitan muchos $q$ para un único centro típico. Fijado $p\in P$, sea $G(d)$ el número de $q\in Q$ que acepta $(p,d)$. Repitiendo (8) para $j\in J$, una sola progresión geométrica, y quitando la frecuencia cero, resulta
\[
 \sum_{d\bmod p}(G(d)-m|J|/p)^2\ll_C m p\log^2(2p).
\]
Cada residuo de $q$ tiene $O_C(1)$ representantes y cada marca es única. El cociente entre esta cota y $p(m|J|/p)^2$ es $O(M^{3b-2}\log^3 M)=o(1)$. Excluir $d=0$ no altera la conclusión por Chebyshev. Con probabilidad $1-o(1)$, $G(d_i)\asymp m\rho$ para un centro dado, uniformemente en su primo.

### A.2. Una misma reserva de vecinos

Escribo $\pi_{n,k}=\binom nk\rho^k(1-\rho)^{n-k}$ y $\pi=\pi_{t,l}$. Se tiene $\pi=M^{-o(1)}$. En efecto $\binom tl\ge(t/l)^l$, $t\rho/l\asymp1/L$ y $\log(1/\pi)\ll l\log L+t\rho=o(\log M)$.

Para $q\ne q'$ y $n=t-1$, $k=l-1$ la probabilidad de que cada uno reciba exactamente $k$ aceptaciones entre $n$ centros es
\[
 \le (1+o(1))\pi_{n,k}^2
 \tag{A4}
\]
uniformemente. Para verlo fijo dos subconjuntos de $k$ índices y llamo $h$ al tamaño de su intersección. La probabilidad de que sean precisamente los dos conjuntos de aceptaciones es
\[
 \beta^h(\rho-\beta)^{2(k-h)}(1-2\rho+\beta)^{n-2k+h}.
\]
Dividida por $\rho^{2k}(1-\rho)^{2(n-k)}$ se acota por
\[
 (1-\rho)^{-2k}
 \left(1+\frac{\beta}{(1-\rho)^2}\right)^n Z^h,\qquad
 Z=\max(1,\beta/\rho^2)\ll\log M.
\]
Las dos primeras potencias dan $1+o(1)$ por $k\rho+n\beta=o(1)$. Al promediar en dos subconjuntos independientes uniformes, $\mathbb E Z^h\le(1+(Z-1)k/n)^k$. Basta expandir $Z^h$ en potencias de $Z-1$, pues cada subconjunto dado de $j$ índices del primero tiene probabilidad $\le(k/n)^j$ de estar en el segundo. La última cota es $1+o(1)$ por $k^2\log M=o(n)$. Esto prueba (A4) sin independencia de las dos consultas en un centro.

Marco ahora $q$ si lo aceptan exactamente $l$ centros y todas sus marcas son distintas. De los marcados conservo cada uno independientemente con probabilidad
\[
 \theta_0=\frac{n_0}{2m\pi},\qquad n_0=\lfloor D/100\rfloor .
\]
Es $o(1)$ porque $b>0.581$. El número esperado de conservados es $\le n_0/2$, y con probabilidad $\ge1/2$ no supera $n_0$.

Fijo los datos de un centro $i$ con $G=G(d_i)\asymp m\rho$. Sea $Y_i$ el número de conservados aceptados por él. En cada uno de sus $G$ candidatos se precisan $l-1$ aceptaciones más. Condicionadas estas para ese $q$, las marcas de los demás aceptantes son independientes uniformes en $J$. El coste de exigir que todas sean distintas entre sí y de la marca inicial es $O(l^2/|J|)=o(1)$ en probabilidad condicional. Por tanto
\[
 \begin{split}
 \mathbb E[Y_i\mid p_i,d_i]&=(1+o(1))G\theta_0\pi_{t-1,l-1}
       \asymp n_0l/t\asymp L T_-^2,\\
 \mathbb E[Y_i(Y_i-1)\mid p_i,d_i]
       &\le (1+o(1))G(G-1)\theta_0^2\pi_{t-1,l-1}^2 .
 \end{split}
\]
La primera usa $\pi_{t-1,l-1}/\pi=l/(t\rho)$. Para la segunda se olvidan las distinciones de marcas y se aplica (A4) a las otras $t-1$ elecciones. La varianza dividida por el cuadrado de la media tiende a cero. Así, con probabilidad $1-o(1)$ para un centro individual, $Y_i\ge c L T_-^2$ para cierta constante $c>0$. Por Markov en la cantidad de fallos, al menos $t/2$ centros cumplen esto con probabilidad $1-o(1)$. Hay una elección que lo logra a la vez que la cota de $n_0$ conservados y la distinción de los primos de los centros.

### A.3. Grafo y realizaciones independientes

Conservo los centros que pasaron el umbral. Completo los vecinos conservados hasta $n_0$ etiquetas con otros primos de $Q$. Para cada centro elijo $\lfloor c L T_-^2\rfloor$ de sus aristas aceptadas y conservadas. En las $n_0$ etiquetas del otro lado añado el grafo cíclico que une cada una a las $\lfloor c L T_-^2/2\rfloor$ siguientes. Cabe porque $L T_-^2=o(D)$. Una etiqueta de este lado recibe además a lo sumo $l$ aristas de centros. Como $t=o(D)$ y $l=o(L T_-^2)$, todos los grados son $\asymp L T_-^2$, eventualmente menores que $2L K_p$. Al ponderar se obtiene (A1).

En las $n_0$ etiquetas uso el resto $1$. En cada centro $i$ elijo **independientemente** el resto $1+f_i d_i\bmod p_i$, $f_i\in\{1,2\}$. Cada arista de centro con marca $j$ se realiza en $1+f_i qj\in I$ por $qj\le M/3$. En el centro las posiciones son distintas por la unicidad del divisor primo de la franja en $qj$. En $q$ las de los distintos centros también lo son, ya que las marcas son distintas y $J\cap 2J=\varnothing$. Las aristas del grafo cíclico están todas en $1$. Cambiar solo $f_i$ da dos realizaciones que difieren únicamente en el resto de $p_i$. Toda muestra determinante debe contener cada centro. Como $t/2\asymp (n/(L T_-^2))(\log M/\log\log M)$, se sigue (A2).

En cada centro todos los vecinos pertenecen a $Q_{p_i}(d_i)$ y su masa con pesos $1/(T_{p_i}T_q)$ es $\asymp L$, lo que contradice la cota de (11) a $j=1$ para los vecinos retenidos. La retirada de B-362 descarta precisamente ese tipo de concentración. La construcción prueba que (A1) sola es insuficiente. No afirma que hagan falta las cuatro retiradas para cualquier posible demostración.

## Anexo B · Qué columnas podrían aumentar el rango

**Propuesta de esta lectura sobre el ensayo siguiente de §8.** En la selección de §6.1 tomo $c_2=3/4$, admisible porque el coste por etiquetas es $\le(3/4)\sum K_p$, el de sitios es $o(M)$ y se empezó con $\sum K_p+o(M)$ incidencias. Fijo para este análisis las posiciones de la realización inicial. Para cada $p$ numero sus sitios por los índices enteros originales $t=(x-c_p)/p$, con $1\le c_p\le p$. Esos índices se usan para estudiar el espacio de (21), que sigue permitiendo todas sus columnas.

### B.1. Un vacío en los grados de interpolación

En una etiqueta con $s\ge3K_p/4$ marcas, el polinomio interpolante de grado $<s$ en esos índices de una columna de (21) es afín o tiene grado **mayor que $M^{0.2}$**. Esto vale para cada generador entero de altura acotada. No se atribuye la misma cota de altura a las combinaciones racionales.

Supongo que el grado es $2\le d\le M^{0.2}$ y escribo $A_d$ para su coeficiente principal. Ordeno los índices $t_1<\cdots<t_s$. Existe un bloque de $d+1$ que abarca $\le2d$ enteros de diferencia entre extremos. En efecto
\[
 \sum_{i=1}^{s-d}(t_{i+d}-t_i)\le d(t_s-t_1)<dK_p,\qquad s-d\ge K_p/2 .
\]
En esos nodos, resto a todos los valores el resto común módulo $p$. Por Lagrange, $(2d)!\, A_d\in p\mathbb Z$. Para cada nodo, el producto de las distancias a izquierda y derecha divide al producto de los factoriales de las distancias a los dos extremos. Este último divide al factorial de la longitud total. La resta de la constante no cambia $A_d$.

Para acotar el mismo coeficiente tomo los nodos $t_{1+jh}$, $0\le j\le d$, $h=\lfloor(s-1)/d\rfloor\gg K_p/d$. El denominador de Lagrange en el nodo $j$ tiene módulo al menos $h^d j!(d-j)!$. Por tanto
\[
 1\le \frac{(2d)!|A_d|}{p}
 \le\frac{M^{1.08}}p\,\frac{(2d)!}{d!}\left(\frac2h\right)^d
 \le M^{0.498}\left(\frac{C d^2}{M^{0.4179}}\right)^d.
 \tag{B1}
\]
Para $2\le d<30$ el exponente máximo, con constante fija, es $0.498-2(0.4179)<0$. Para $d\ge30$ el paréntesis es $\le C M^{-0.0179}<1$ eventualmente y $0.498-30(0.0179)<0$. Contradicción en ambos casos.

### B.2. El grado debe ser proporcional a la longitud

Se puede mejorar la cota anterior a $d\ge c_3 K_p$ con $c_3>0$ absoluto. La cuestión es cobrar el denominador de Lagrange en conjuntos densos con precisión suficiente.

Pongo $\kappa=K_p$ y $S=\{t_1,\ldots,t_s\}$. Si $d>\kappa/100$ ya se tiene la afirmación con $c_3\le1/100$. Para $2\le d\le\kappa/100$ sea $B$ el denominador reducido de $A_d/p$. La fracción $A_d/p$ es el coeficiente principal del polinomio tras restar el resto común y dividir por $p$, que toma valores enteros en $S$. Para cada primo $l$ **se puede elegir un subconjunto distinto** $T\subseteq S$ de $d+1$ nodos. Por Lagrange
\[
 v_l(B)\le\max_{t\in T}\sum_{h\ge1}
       \big(\#\{u\in T:u\equiv t\bmod l^h\}-1\big).
 \tag{B2}
\]
Para $l>\kappa$ el coste es cero. Para $4d<l\le\kappa$ hay al menos $s/(2\kappa/l)\ge3l/8>d$ clases presentes módulo $l$. Eligiendo nodos de distintas clases el coste es también cero.

Para $l\le4d$ sean $n_j$ los tamaños de las clases de $S$ módulo $l$, incluyendo las vacías. Sea $r_l$ la cantidad de clases con $n_j\ge s/(2l)$. Acumulan al menos $s/2$ índices y cada una tiene $n_j\le 2\kappa/l$. Por tanto $r_l\ge3l/16$. El coste agregado de omitir las clases menores se estima con
\[
 w_l=\sum_{j\bmod l}(n_j/s-1/l)^2
    \ge (l-r_l)/(4l^2),\qquad 0\le 1/r_l-1/l\le(64/3)w_l .
\]
En efecto, calculando $w_l$ para todos los primos $l\le\kappa$,
\[
 \sum_{l\le\kappa}w_l\log l
 \le \frac1{s^2}\sum_{u\ne t\in S}\log|u-t|
      +\frac1s\sum_{l\le\kappa}\log l
      -\sum_{l\le\kappa}\frac{\log l}{l}\ll1 .
\]
Se cuentan pares ordenados. Los divisores primos distintos de una diferencia cuestan juntos a lo sumo su logaritmo en valor absoluto. El primer término es $\le\log\kappa$, el segundo es acotado y el tercero cancela el primero hasta una constante por §3.1.

Para construir $T$, reparto los $d+1$ nodos lo más uniformemente posible entre las $r_l$ clases grandes. Cada cuota $a_j$ es $\le\lceil(d+1)/r_l\rceil\le12d/l\le n_j$. Para repartirla sin concentración en las potencias, pongo $H_l=\lfloor\log\kappa/\log l\rfloor$. En esa clase ordeno por las cifras en base $l$ de menos a más significativas, hasta $H_l$ cifras, desempatando como se quiera. Las clases módulo $l^h$, $h\le H_l$, quedan en intervalos consecutivos. Si $a_j>0$, elijo las posiciones numeradas desde cero $\lfloor i n_j/a_j\rfloor$ con $0\le i<a_j$. Un intervalo de $v$ posiciones contiene a lo sumo $v a_j/n_j+1$ elegidas.

En (B2) el nivel $h=1$ aporta a lo sumo $(d+1)/r_l$. Para $2\le h\le H_l$ hay $v\le\kappa/l^h+1$ nodos iniciales de la subclase correspondiente y $a_j/n_j\le32d/\kappa$. Para niveles superiores no hay ninguna contribución. Luego
\[
 v_l(B)\le\frac{d+1}{r_l}
     +32d\left(\frac1{l(l-1)}+\frac{H_l}{\kappa}\right).
\]
Multiplico por $\log l$ y sumo. Bastan $\sum_{l\le4d} H_l\log l\le\pi(\kappa)\log\kappa\ll\kappa$ y la convergencia de $\sum_{l\ge2}\log l/(l(l-1))$ para el segundo término. Para el primero aplico la cota agregada en $w_l$. Sale
\[
 \log B\le(d+1)(\log(4d)+O(1))+O(d)\le d\log d+O(d) .
\]
Al volver a los nodos separados de B.1 y usar $d!\ge(d/e)^d$ resulta
\[
 1\le B |A_d|/p\le M^{0.498}\left(\frac{C d}{K_p}\right)^d.
 \tag{B3}
\]
Es imposible para $M^{0.2}<d\le c_3K_p$ con $C c_3\le1/2$. Los grados menores ya se trataron en B.1. La constante es uniforme en los índices retenidos de todas las etiquetas.

### B.3. Cuándo puede sobrar el logaritmo de (4)

Llamo excepcional a una etiqueta si alguna de las columnas enteras de (21) deja de ser afín en los índices de sus sitios. Si hay menos de $kL/4$ excepcionales, $k=\lfloor3K_-/4\rfloor$, entonces
\[
             \operatorname{rk}_{\mathbb Q}\ll N/(LK_-).
 \tag{B4}
\]
En efecto, en cada etiqueta ordinaria hay al menos $k/2$ sitios con $\lfloor L/2\rfloor$ o más compañeras ordinarias. Cada sitio que falle requiere al menos $L/2$ excepcionales diferentes de las de cualquier otro fallo en esa etiqueta. En cada uno de los sitios que pasan selecciono $\ell=\lfloor L/2\rfloor$ compañeras ordinarias. Si son $s'$ sitios, las $g=s'\ell$ compañeras son todas distintas.

En una permutación uniforme de las etiquetas ordinarias pago una etiqueta si sus compañeras anteriores solo ocupan cero o un sitio de los seleccionados. Su probabilidad de pago es
\[
 \frac1{g+1}+\frac{g}{g+1}\frac1{g-\ell+1}\le\frac3g .
\]
O bien es la primera entre esas $g+1$ etiquetas, o bien, tras salir la primera compañera, ha de preceder a todas las de los demás sitios. Se obtiene un orden con $O(N/(kL))$ pagos. Dos filas de sitios por etiqueta pagada bastan para generar las de todos los sitios que tocan alguna ordinaria. En cada etiqueta se interpola la función afín entre dos índices distintos, usando para las no pagadas los dos sitios de compañeras anteriores. Es una relación racional común a todas las columnas.

Cada excepcional tiene un sitio con alguna ordinaria. En caso contrario necesitaría al menos $k(L-1)$ otras excepcionales distintas. Tomo una base de rango $r_0$ para las filas ya generadas y la completo con las restantes hasta el rango $r$. Cada fila añadida tiene al menos $L$ etiquetas representadas en el primer espacio. Con el mismo argumento de (22) se obtiene
\[
                M^{aL(r-r_0)}\le(M^{1.08}\sqrt r)^r\le M^{1.58r}.
\]
Luego $r\le2r_0$ eventualmente y se obtiene (B4).

### B.4. Un testigo simultáneo de altura menor que el producto de dos primos

Si el rango excede $C N/(LK_-)$ para cierta constante $C$ suficientemente grande, hay al menos $kL/4$ etiquetas excepcionales. Más generalmente, si el conjunto de excepcionales es no vacío, **una sola** columna entera en el espacio de (21), de altura $\le M^{1.163}$ y con las congruencias de (21), tiene grado $\ge c_3 K_p$ en una proporción $1-o(1)$ de ellas.

Tomo una base de $r$ columnas entre las de (21). En cada etiqueta excepcional algún vector de esta base es no afín por linealidad de la interpolación. Por B.2 hay en él algún coeficiente no nulo de grado $\ge c_3 K_p$. Fijo uno para cada etiqueta y combino las $r$ columnas con multiplicadores independientes uniformes entre $-J$ y $J$, $J=\lfloor M^{0.0004}\rfloor$. Condicionando en los demás multiplicadores se ve que la probabilidad de anular ese coeficiente es $\le1/(2J+1)$. Por Markov la proporción de anulaciones es $\le J^{-1/2}$ salvo probabilidad $o(1)$. También se puede exigir simultáneamente esa cota ponderando las excepcionales por su grado, pues al sumar las probabilidades con esos pesos sigue valiendo el mismo límite para la proporción esperada.

Cada sumando en una coordenada es simétrico y de módulo $\le JM^{1.08}$. Por las series, $\cosh(v)\le\exp(v^2/2)$. Markov aplicado a las exponenciales con los dos signos, con parámetro $u/(rJ^2 M^{2.16})$, da probabilidad $\le 2\exp(-u^2/(2rJ^2M^{2.16}))$ de módulo mayor que $u$. Tomo $u=M^{1.163}$. Por (4), $r\ll M^{0.1642}/L$ y $2(1.163)-0.1642-0.0008-2.16=0.001$. La unión sobre los $\le M$ sitios cuesta $o(1)$. Existe la columna anunciada.

En esta escala $2M^{1.163}<pq$ para etiquetas distintas. En cada sitio dos restos dan a lo sumo un valor posible. Dos columnas distintas de esta altura que satisfagan las congruencias difieren en los residuos de **al menos** $1+k(L-2)$ etiquetas. En un sitio donde los valores difieren hay como mucho una etiqueta con restos iguales. Fijo una etiqueta $p$ que difiera. El mismo argumento en cada sitio de $p$ exige al menos $L-2$ compañeras diferentes en residuos, sin repeticiones entre sitios. Esto se aplica también frente a cualquier función afín entera de la posición original que respete la altura.

El anexo delimita el ensayo de producir columnas independientes por polinomios. Los generadores cuya interpolación es de grado $o(K_p)$ se reducen a la alternativa afín. La identidad y las constantes ya realizan esa alternativa. El argumento no fuerza la existencia de ninguna etiqueta excepcional ni la incompatibilidad de la alternativa afín con (2).

### B.5. Separación de las rectas de todas las columnas

En una etiqueta ordinaria de B.3 cada generador es afín en $x$. Agrupo dos ordinarias si tienen **la misma recta para cada uno de los generadores**. Para cada ordinaria $p$, el número de sitios que comparte con alguna ordinaria de otro grupo es
\[
 \ll M^{0.163}\frac{N}{kL}\ll \frac{M^{0.3272}}{L\log M}=o(k).
 \tag{B5}
\]
Así la coincidencia en casi todos sus sitios se puede exigir simultáneamente en toda la matriz de (21).

Primero tomo cualquier columna entera en el espacio de (21), con las congruencias y de altura $\le M^{1.163}$. En cada ordinaria tiene forma $a_p x+b_p$. Entre sus $\ge3K_p/4$ índices hay dos consecutivos por $t_s-t_1<K_p$. Por la congruencia, la diferencia de los valores en esos dos índices es múltiplo de $p$. Así $a_p$ y $b_p$ son enteros. Al usar los dos índices extremos la diferencia de posiciones es $\ge M/2$ eventualmente, luego $|a_p|\le 4M^{0.163}$ y $|b_p|\le5M^{1.163}$.

Para una pendiente fija tomo una etiqueta por cada término independiente distinto. En cada etiqueta elijo $d=k(L-1)$ vecinas distintas, permitiendo excepcionales. Dos etiquetas elegidas tienen a lo sumo una vecina común. En efecto, por la congruencia en una vecina común $q$, los dos términos independientes coinciden módulo $q$, pues la pendiente es la misma y ambas posiciones son congruentes módulo $q$. Dos vecinas comunes exigirían un producto $>M^{1.164}$ dividiendo una diferencia no nula de módulo $\le10 M^{1.163}$. Si hay $m$ etiquetas elegidas, Cauchy sobre las multiplicidades de las vecinas da
\[
                 (md)^2\le N(md+m(m-1)).
\]
Por $d^2\ge2N$ eventualmente se tiene $m\le 2N/d$. Sumando en las pendientes hay $O(M^{0.163}N/(kL))$ rectas distintas. Para $p$ fijo el número de sitios con una recta de ordinaria diferente se acota por esa misma cantidad, pues con la de $p$ cada recta distinta se corta en a lo sumo una abscisa.

Para pasar a todas las columnas, fijo $p$ y en cada uno de los sitios que cuenta (B5) elijo una compañera ordinaria de otro grupo. En la base de B.4 al menos una coordenada de las rectas, pendiente o término independiente, queda distinguida en alguna columna para cada par elegido. Al combinar la base con la ley de B.4 esa distinción se pierde con probabilidad $\le1/(2J+1)$. Fuera del suceso de altura excesiva se conservan en esperanza al menos $1-o(1)$ veces el número de sitios inicial, contando cero en dicho suceso. El tope para una columna prueba (B5), sin tener que acertar simultáneamente en todos los pares al elegir los multiplicadores.

Una consecuencia es que, si las excepcionales aportan $o(M)$ incidencias, se pueden conservar $\gg M$ incidencias en $O(N/(kL))$ grupos de ordinarias, sin sitios compartidos entre grupos y con al menos $L/2$ ordinarias por sitio conservado. En efecto los sitios que tocan dos grupos cuestan en total $o(Nk)=o(M)$ incidencias ordinarias por (B5) y $Nk\le\sum_p\deg(p)=O(M)$. Los sitios con menos de $L/2$ ordinarias cuestan en incidencias ordinarias a lo sumo las de excepcionales. Tras quitar ambos tipos de sitios, cada etiqueta de un grupo de tamaño $<kL/4$ tiene a lo sumo $(kL/4)/(L/2-1)\le 2k/3$ sitios restantes para $L$ grande, por la no repetición de compañeras. Perdió al menos un tercio de su grado, así que todos esos grupos cuestan juntos $o(M)$. Los demás grupos originales son a lo sumo $4N/(kL)$.

Se obtiene una alternativa a lo largo de subsucesiones. Si las incidencias excepcionales son $\gg M$, B.4 da una columna de altura $\le M^{1.163}$ con grado $\ge c_3 K_p$ en etiquetas que reúnen $\gg M$ incidencias. Si son $o(M)$, se pueden aislar las rectas con el coste anterior. En particular se admite que todo pertenezca a un único grupo. Tampoco se sabe que toda selección admita descartar las excepcionales con esa pérdida.

### B.6. Se pueden contar desviaciones individuales

Una sola modificación puede dar grado alto en una etiqueta. Para medir también la extensión de las desviaciones, sea $Z_x$ el vector de las $r$ columnas de la base en el sitio de posición inicial $x$. Defino
\[
 e_p=\min_{A,B\in\mathbb Q^r}
       \#\{x\text{ incidente en }p: Z_x\ne Ax+B\},\qquad
 F=\sum_p e_p .
\]
Por la elección de la base, $e_p$ es el menor número de incidencias que hay que quitar en $p$ para que **todas** las columnas sean afines allí. Para un escalar $z_x$ defino $e_p(z)$ por la misma fórmula en dimensión uno.

* Cuando $F=o(M)$, la conclusión de aislamiento en B.5 se mantiene aun con muchas etiquetas excepcionales. Elimino por entero las etiquetas con $e_p>K_p/10$. Cuestan $O(F)$ pues $\deg(p)\le K_p+1$. En cada otra quito solo sus $e_p$ desacuerdos con una recta vectorial óptima. Le quedan $\ge0.65 K_p$ sitios. Al demostrar (B5) en los sitios de acuerdo aún hay dos índices consecutivos y el intervalo entre extremos mide $\ge M/2$. Basta tomar $d=\lfloor k/2\rfloor(L-1)$ vecinas en los sitios de acuerdo, **incluyendo** las etiquetas de incidencias retiradas, pues la congruencia en ellas sigue siendo cierta en la matriz original. Al proyectar la recta vectorial se obtiene la recta escalar en todos los sitios de acuerdo. La misma prueba de separación deja el coste $o(M)$ para las incidencias en sitios mixtos. Los sitios con menos de $L/2$ acuerdos restantes cuestan en acuerdos a lo sumo las incidencias ya perdidas allí. En los grupos de tamaño $<kL/4$ permanecen a lo sumo $kL/(4(L/2-1))$ sitios por etiqueta, menos de $2k/3$ eventualmente. Así se vuelven a perder $o(M)$ incidencias al retirar esos grupos. Quedan $\gg M$ incidencias en $O(N/(kL))$ grupos sin sitios compartidos, de al menos $L/2$ etiquetas por sitio, con una sola recta por grupo para cada columna.
* Cuando $F\gg M$, existe una columna $z$ como en B.4 con $\sum_p e_p(z)\gg M$. En una etiqueta de $s$ sitios, el número de ternas no ordenadas que no se interpolan por una recta en $Z$ es al menos $s(s-1)e_p/6$. Cada par fija una recta, hay al menos $e_p$ terceros fuera de ella y se cuentan seis órdenes. Para el escalar $z$ el mismo número es a lo sumo $\binom{s-1}{2}e_p(z)$, ya que cada terna no afín toca un desacuerdo. Cada terna no afín vectorial conserva esa propiedad al proyectar como en B.4 salvo probabilidad $\le 1/(2J+1)$, por una ecuación lineal no nula en los multiplicadores. Excluyo también el suceso de altura excesiva, de probabilidad $o(1)$. Así la esperanza de $\sum_p e_p(z)$, contando cero en dicho suceso, es al menos $(1-o(1))F/3$. La cota de altura sigue siendo $M^{1.163}$ y siguen valiendo las congruencias en todos los sitios.

En la segunda alternativa se puede aplicar también la estimación (B3) al testigo, sustituyendo $0.498$ por $1.163-a=0.581$. En $2\le d\le c_3 K_p$ el logaritmo de $(C d/K_p)^d$ es convexo en $d$, de modo que basta comprobar los extremos. Para $d=2$ vale $0.581-2(0.4179)<0$ y en el otro extremo se usa $C c_3\le1/2$. Por tanto la columna tiene grado proporcional a la longitud en etiquetas con $\gg M$ incidencias. La suma de desacuerdos además obliga a que una proporción fija de las incidencias esté en etiquetas donde incluso la mejor recta falla en una proporción fija de sitios, pues $\sum\deg(p)=O(M)$.

Estos dos casos cubren subsucesiones. Ninguno prueba aún una contradicción. El espacio de (21) podría incluso consistir solo en las combinaciones de las columnas constante y de posiciones.

## 8. Primer ensayo siguiente y límites del relevo

Para B.6 ensayaría primero una cuenta de secantes en la alternativa de muchos desacuerdos. Fijada la columna $z$ de altura $M^{1.163}$, sea $\gamma_p$ su resto común en $p$. Escribo en la etiqueta $p$
\[
 t_i=(x_i-c_p)/p,\qquad v_i=(z_{x_i}-\gamma_p)/p .
\]
Para tres de sus sitios distintos, el área orientada doble en estas coordenadas es
\[
 A=(t_2-t_1)(v_3-v_1)-(v_2-v_1)(t_3-t_1),\qquad
 |A|\le4M^{1-a+1.163-a}=4M^{0.999}.
\]
Si es no nula admite a lo sumo un divisor primo en la franja. Esto da una prueba de incidencia para una secante por los dos primeros sitios. Pongo $h=t_2-t_1$, $u=v_2-v_1$, $w=h z_{x_1}-u x_1$ y tomo las etiquetas $q$ con
\[
                    h\gamma_q-u c_q\equiv w\bmod q .
\]
La lista contiene las etiquetas de los dos sitios. En el tercero contiene a $p$ y, si $A\ne0$, a lo sumo una compañera más, porque $h z_{x_3}-u x_3-w=pA$. En general la lista está cerrada bajo la regla de **tres** etiquetas en un sitio. Tres factores dividen un entero de módulo $O(M^{1.581})$, frente al producto $>M^{3a}$. El entero se anula y todas las etiquetas de ese sitio se incorporan.

El primer cálculo sería formar para cada par de sitios de una etiqueta el cierre desde las dos listas completas de etiquetas por esta regla de tres. Se puede hacer sobre la agrupación antes de conocer $z$. Si el cierre llega a tres etiquetas de un tercer sitio, toda columna de esa altura que cumpla las congruencias es afín en la terna. Sea $s_p$ el número de sitios de $p$ y $C_p$ el número de ternas no ordenadas en esa etiqueta que no se alcanzan desde ninguno de sus tres pares. Por la cuenta de B.6, $\sum_p C_p/s_p^2=o(M)$ excluiría la alternativa de muchos desacuerdos. Deben usarse las posiciones iniciales y los pasos reales para justificar semejante crecimiento. Por ejemplo, en el plano de Fano dos sitios distintos abarcan cinco etiquetas y la regla de tres en ternas nunca añade una sexta. El ejemplo solo refuta la propagación automática en un hipergrafo lineal.

Falta también tratar el caso de grupos afines, incluso de una sola recta por columna en toda la selección. Los anexos requieren revisión matemática separada. No modifican el dictamen de §§1–7 ni prueban una pérdida fija en el problema general.

## 9. Versión, cobertura de lectura y comprobaciones

Relevo del 28 de diciembre de 2026 UTC. Base `c950ec73eeb31328b65da00ac9ab0775cff8f31b`, copia `aabde939727e4ee8b9aa61ab6ad9115573a269f4` de `r20/lectura_rango362`. Versiones 160/15/334. Entre base y copia solo cambia la reserva en el catálogo. La clave de B-362 es `7968832a825400f17dfd6300dddcc4b3fd958af9bec345e455f7b396d73e49b5`. La producción declara base `f077fc182d26686845facc5930cc191d1173c414`, copia `4828eb5efd0c87637f61d2609a7c20a7e8062bec` y versiones 159/15/332.

Comparé por contenido el informe y el programa de B-362 con `782ca5d4054be52a47785d6a08092c058dbeb3d7`, la producción de B-359 con `9fb0d646423e3cd8f28db6222194a3b255590574` y su lectura con `4381dc66af139ff93935ca4bc8034f336b6e2110`. Coinciden. También comprobé las huellas de la ficha, de la tabla del §8.1 y de los relevos correspondientes. Sin remoto configurado. Al cotejar la referencia local `main` hasta `e99fd0834673d38fc701e61c9adde5b017b0ea73`, versiones 162/15/339, las incorporaciones de B-358 y B-360 al estado y los cambios de otras fichas conservaban la ficha B-362 y las fuentes de esta revisión.

La lectura de B-362 es completa. Reconstruí las premisas usadas de B-359 y la vía elemental de su dictamen. Para las comparaciones de alcance me remití a B-345 y B-353. En B-333 y B-348 consulté los alcances y las entradas pertinentes, sin revisar aquí todas sus conclusiones. No se usa un teorema externo sobre caracteres como premisa pendiente. La parte de caracteres de §3.2 usa la ortogonalidad finita y la cota elemental de divisores. No hay formalización ni cambios en Lean.

### 9.1. Ejecución reproducible

Linux x86_64, Python 3.12.14, Git 2.56.1. Para cada uno de los doce programas de la lista de huellas ejecuté desde la raíz de la copia las cuatro formas siguientes, sustituyendo `$programa` por la ruta. Fijé `PYTHONDONTWRITEBYTECODE=1`, espacio de direcciones de 2 000 000 000 bytes, siete segundos de CPU y siete segundos de tiempo de espera por ejecución.

~~~sh
python3 "$programa"
python3 -O "$programa"
python3 "$programa" --self-test
python3 -O "$programa" --self-test
~~~

Las 48 ejecuciones dieron el código y prefijo pedidos, cero y `CONTROL_OK` en las positivas, diez y `VIOLATION:` en las negativas. No hubo salida de error. Por programa y caso, la salida ordinaria y la optimizada coinciden byte por byte. En estas repeticiones cada programa anterior tardó menos de 2.4 segundos por ejecución y el nuevo menos de un segundo. Las salidas de B-362 son las siguientes.

~~~text
research/packets/rango_sin_segmentos/verificar.py
CONTROL_OK (20, '789/10000', '159/250000') (40, 18) ((168, 44), 6667353, 13766534, 85766121) (15, '11/34') (4, 11, 35, 116)
VIOLATION: altura, cola, arco, ternas, riesgo, covarianza, sitio

research/reviews/lectura_rango362/control.py
CONTROL_OK (29, '89/10000', '339/5000', '37/5000', '159/250000') ((1008, 632), 2930, 568101062888833, 1180997375896784, '3931203270108261/15054173487798677', 22536, 53484) (26, '1850070707/128595600000', '1932/14575') (929, 19, 88) (58, 46) (6, '77022400/32478601') (16, 8) ('49600/53067', 25) (1391, 36, 5, 620) (6, 78, '118/25')
VIOLATION: retirada, sexta, altura, cociente, reinicio, malla, independencia, fusión, potencia, correlación, alternativa, recta, módulo, reparto, proyección
~~~

El control del autor cubre sus 20 márgenes, las dos ramas de (7), riesgo de bloque, reconstrucción, malla y menores del ejemplo de ternas. El [control de esta lectura](control.py) usa aritmética entera y racional. Aparte de 29 comparaciones de exponentes y márgenes, contrasta estos puntos.

* En $M=190$, $p=29$ y 13 vecinos de pesos $q$ se calcula la energía por dos recuentos, salen 1008 testigos proporcionales y 632 transversales. El riesgo exacto y el mayorante de unión tienen denominador común $569^6$. La recurrencia de §5 incluye el reinicio. Para bloques determinantes de dos nombres repetidos se comprueban 53 484 asignaciones, con solución única en 22 536 y ninguna en las demás.
* En $R=180$, $H=7$, $p=37$ se barren todos los extremos de intervalos de 26 pasos con una misma $\theta$. Para seis vecinos que admiten la diferencia uno se contrasta la varianza con una cuenta independiente por diferencias de centros. La pérdida de peso de aristas activas en ambos extremos al superar la media del mayorante en $1/10$ es la fracción $1932/14575$ del peso inicial. Fingir independencia falla.
* En el plano de Fano y una rejilla de tres por cuatro se recorren los estados cerrados y 929 elecciones, con los dos tamaños de componente y la cuenta por sitio de §6.1. En Fano se distinguen además los cierres de dos y tres. En la matriz de siete sitios, el representante de la etiqueta de primo cinco es $(4y+z)/5$ para dos filas iniciales $y,z$. La base omite ese representante y dos filas posteriores cobran ese primo. Se comprueban 58 menores no nulos por prefijos, 46 con ese doble cobro. Se detecta perder una potencia.
* En el anexo A se comparan dos cálculos de la probabilidad conjunta para seis pares y se recorren 16 realizaciones de ocho aristas de centros con $M=1200$. Se añade una comprobación de términos independientes de rectas paralelas. En B se ensayan los denominadores y la separación de nodos en 800 índices, 25 probabilidades del orden aleatorio y el reparto de B.2 en 1391 índices con dos clases suprimidas para primos distintos. Para B.6 se cuentan las 78 ternas no afines de un vector en nueve sitios y las 125 proyecciones con tres coeficientes entre $-2$ y $2$.

Los parámetros de esas pruebas son finitos y no sustituyen las demostraciones ni producen una sucesión de (2). Pasaron `git diff --check`, la comprobación de espacios de los dos ficheros nuevos frente a `/dev/null` y `python3 tools/check_public.py`. Este último informó de 3175 archivos, 531 módulos, 332 lemas y objetivos, 220 investigaciones y 4 reservas.

### 9.2. Huellas SHA-256

Se indican la fuente directa, los antecedentes de la ficha y los demás textos usados para las premisas, seguidos de los doce programas.

~~~text
533910a3a20dac2f15be1c577f38afd5025a629eb32008d99d65ebd6e0a876c3  research/packets/rango_sin_segmentos/informe.md
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
9f9d13f9b5b21eea4dd42da558d72de15afa34a5b217c54f0a641da728d82661  research/packets/arcos_incidencias/informe.md
57da175473a4836da81c2b8e852c6131c5188363a77c0abae393374008e4071c  research/packets/anclas_rigidas/alcance.md
811480831e07b2a49520298ee5fc415e6cf97eef7f8f3be3b31941e7b650f429  research/packets/anclas_rigidas/informe.md
82c8a3e062574b107c7984039f26b81e519fb13e005bb925f1f0b720bb2a9a93  research/packets/semilla_global/alcance.md
38e0da39773461a4211e630dbd5eca7643c7b69d8d22198a8076680c8f072d02  research/packets/semilla_global/informe.md
054fa4f83205e03abad8b33c840a9dd1244e34b433e8c77f9bb2ac4b238ed57d  research/packets/rectas_digitos/alcance.md
ca07649b501e9ed2cb50e08291b0ecfc15a7e185af62baf880a7fb630848414b  research/packets/variacion_filas/alcance.md
185a8a83d6d7ec806df5d82aff7d6b6bd12777f7c5054e6f4067773e6abd8196  research/packets/arcos_incidencias/alcance.md
d54cbd560f6cf041edd68bfa4aa7c2ec73024a0cc6815809f308dd664e768f22  research/reviews/lectura_arcos359/informe.md
f8bdcf914cd10e5d1a5920fe86bc694f877cfd4ca13c4f1314c2e696f7c43067  research/packets/rectas_digitos/informe.md
f4fb3bece1bc3449cab4d7edd16dfe15ac269ec590b54ab0f202569e121cc7ff  research/packets/variacion_filas/informe.md
5ae17858078f3b4e34ce5af89112b155f033f0ce19b9a87cc5d58068500477a7  research/packets/arcos_incidencias/verificar.py
08139c536fa6cb3610c954fff737bf29d40bd2b8b34aa610705f877e7ff9edf6  research/packets/anclas_rigidas/verificar.py
c3da34bf5cd25568d76f33c07ba622de6e6d8c1dabc8c04bdbdaff632478713b  research/packets/semilla_global/verificar.py
210d9a4587c57ae2e50565227659a5d959cd6ac4603208fb738e7c85fee2ec6f  research/packets/rectas_digitos/verificar.py
ef4ed53859e0cea1f2a1d3d4ce77598c6d99a25d7ab0be74c7961bdf4a532936  research/packets/variacion_filas/verificar.py
8cb7580c0d49869e6f879335a0db9f62a1ee7790cdc1c0ca7b1763242e75af13  research/packets/rango_sin_segmentos/verificar.py
2460373b67ab4644d525718fcd3d25a697095fec1731a4752b29951a432a4e56  research/reviews/lectura_arcos359/control.py
3aae80689370c6847b514616e2230d3f4efc8da3fd7695ee56e778e1c5f5545b  research/reviews/lectura_anclas353/control.py
bbb7b08d352342cfbe805fe9b58c21a2fecb847ec8e68a2c7789da15a79a3aaf  research/reviews/lectura_muestra345/control.py
e5f8328346b01b12a1b98d70bb8c0bea008b77c5aacb7170ed5aa10ecd63b847  research/reviews/lectura_rectas333/control.py
325098ea571e39ebc950a5e125c5c8a93392cc903913a311cd16ece9322a7192  research/reviews/lectura_variacion348/control.py
7bfd1660afddb8e703ce4508855d7a9a14d1d6ac1fa85deb230443e2462f0362  research/reviews/lectura_rango362/control.py
~~~
