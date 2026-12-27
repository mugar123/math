# B-297 · Recortar la señal con signo y probar una sola dirección

Codex, producción `crestas_filas`, lote 171, 27 de diciembre de 2026 UTC. Base de reserva `476d555c87fd9468ca1c7d15d6d27c7baf208e73`, copia `4a21f4514d2209288a086a8b9296609b5f960b6a`, versiones 108/13/221. Prueba escrita de autor, pendiente de revisión independiente.

**Pregunta y ensayo inicial.** Para la señal determinada en [B-290 §8](../corte_singular/informe.md), ensayé acotar por una constante el valor propio de índice $\lfloor m_2/2000\rfloor$ de (46) o, tras descartar los tramos más cargados, la media de (48). La pregunta permite escoger las partes después de ver las clases. El primer término peligroso es el producto de dos etiquetas distintas. Al separar el signo encontré que se puede exigir la cota superior solo donde las dos amplitudes son comparables y el signo es positivo. Para refutar una extensión examiné qué direcciones puede destruir la sola retirada de sitios. La regla de parada es obtener la pérdida fija, eliminar una hipótesis crucial o aislar el fallo con una prueba discriminante.

**Resultado principal para (46).** Dentro de sus $m_2$ columnas se puede fijar, con la tabla de $R$ sola, **un mismo subespacio de dimensión proporcional a $m_2$** en el que toda dirección unitaria cuesta $\gg 1/w$ si $w\to0$, para todas las partes y los recortes $Z,B_0$ de (2), (7) elegidos después. Basta obtener una dirección de coste acotado en él. También se puede elegir una sublista de orden $\sqrt{m_2}$ de las propias columnas en la que funciona el mínimo. Se puede incluso limitar las opciones antes de conocer ninguna clase a una familia de tamaño acotado en función de la masa mínima. Véanse los §§3.1–3.4.

**Mínimo en dimensión completa.** En dimensión $m_2$ puedo eliminar por completo la exigencia de acotar una fracción positiva del espectro si cambio las modulaciones. Para cada tabla auténtica de $R$ se puede fijar una lista de frecuencias, sin conocer las clases de $A,C$. Si $w\to0$, el **menor** valor propio con esa lista es $\gg 1/w$, simultáneamente para todas las elecciones posteriores de las partes, las fases de (39) que estas determinan y los sitios retirables. Basta pues obtener una sola dirección de coste acotado en la lista elegida. Incluso basta dar una cota fija pequeña en una medida de masa acotada, restringida a una banda positiva de amplitudes. Los §§4–6 demuestran esto para todo $m=o(n^{0{,}2616}\log n)$.

**Para las frecuencias originales.** Demuestro una retirada conjunta de tramos y de espectro en el §3. Con $E=A$ se puede retirar por ejemplo un treintavo del espectro. El §7 prueba que pasar directamente al mínimo con la lista de (46) falla por localización. Para cualquier tabla, aun sin suponer $w\to0$, un solo $Z$ admisible deja un subespacio de dimensión del orden de $m_2/M$ en que toda dirección unitaria cuesta menos que cualquier potencia inversa prefijada. Este ejemplo no alcanza el índice pedido.

**Estado.** No he obtenido la cota superior del ensayo inicial ni la nueva de una dirección. Queda abierta la mejora de $1/e$. El §8 precisa la implicación condicional y el primer obstáculo.

## 1. Clases, presupuesto y normalización de la señal

Tomo los primos en
$$
 A:(n^a,n^{a'}],\quad R:(n^{r_0},n^{r_1}],\quad C:(n^c,n^d],\qquad
 (a,a',r_0,r_1,c,d)=(0{,}3682,0{,}3692,0{,}374,0{,}377,0{,}38,0{,}39).
$$
Escribo $I=[1,n]\cap\mathbb Z$, $\mathbb E=n^{-1}\sum_{x\in I}$ y $\|f\|_j=(\mathbb E|f|^j)^{1/j}$. Cada primo tiene una sola clase arbitraria $X_p=1_{x\equiv z_p\bmod p}$. Sean
$$
 D_F=\sum_{p\in F}X_p,\quad s_F=\sum_{p\in F}1/p,\quad
 D=D_{A\cup R\cup C},\quad H=\{D\ge2\},\quad w=\mathbb E(D-1)_+ .
$$
Se puede omitir $C$ de todas las pruebas. $w$ es el exceso de incidencias dividido por $n$. El número de huecos es $n(1-\mathbb E D+w)$ y los cruces ordenados cuentan con peso $D(D-1)$. Siempre $w>0$ para $n$ grande, pues cada pareja concurre.

La masa de una franja fija $(n^u,n^v]$ tiende a $\log(v/u)$. Recuerdo el cálculo de B-290 §1. El producto de los primos en $(l,2l]$ divide $\binom{2l}l\le4^l$ para $l$ entero. Por suma diádica, $\sum_{p\le x}\log p\ll x$ y separando en $\sqrt x$ se obtiene $\pi(x)\ll x/\log x$. Las potencias con exponente $\ge2$ añaden $O(\sqrt x\log x)$ a la suma de logaritmos. Contar los factores de $\lfloor x\rfloor!$ y redondear cada cociente da $\sum_{p^j\le x}p^{-j}\log p=\log x+O(1)$ por integración del logaritmo. La contribución $j\ge2$ es acotada por convergencia. La sumación parcial con $1/\log x$ da la afirmación con error $O(1/\log n)$. La masa total de las tres franjas es $<1/10$ para $n$ grande.

Fijo $h>0$ y tomo $P,Q\subseteq R$ disjuntos, $S\subseteq R$, $E\subseteq A$, todos de masa al menos $h$. Es lícito exigir $S$ disjunto de $P,Q$ cuando las masas lo permiten. No uso esta exigencia. Con $e(t)=\exp(2\pi\mathrm i t)$ pongo
$$
 g=\sqrt{D_P D_Q/(s_Ps_Q)},\quad
 u_{p,i}=\mathbb E g(x)e(-ix/p),\quad
 \Psi(x)=\sum_{p\in E}\psi_p(x),\qquad
 \psi_p(x)=\frac1p\sum_{1\le i<p}\eta_{p,i}e(ix/p).
 \tag{1}
$$
Para $1\le i<p/2$ elijo el primer elemento de $(1,\mathrm i,-1,-\mathrm i)$ que maximiza $\Re(\bar\eta u_{p,i})$ y completo por conjugación. Es (39) de B-290, real para los primos impares que intervienen. No se usa $z_p$ de $A$ para calcularla.

La retirada ordinaria tiene los parámetros de B-290 (8) y §8,
$$
 N=\lfloor n^{0{,}998}\rfloor,\quad J=[N,n+1-N]\cap I,\quad
 M=L^2 n^{0{,}110}/(\log n)^5,\quad 1\le L\le\log n,\quad
 Z\subseteq J,\qquad M\sum_Z D_S\le C_0 n
 \tag{2}
$$
con $C_0$ fijo. Defino el peso previo $W=D_S|\Psi|^2$. Para el peso retirado se multiplicará por $1_{I\setminus Z}$. El término con la misma etiqueta cuesta
$$
 \mathbb E D_S\sum_{p\in E}|\psi_p|^2
 \le \frac1n\sum_{p\in E,r\in S}\left(\frac n{pr}+1\right)
                    \frac{p-1}{p}=O(1).
$$
En cada residuo de $p$ se cuentan a lo sumo $n/(pr)+1$ aciertos de $r$, y la suma de cuadrados sobre un período de $p$ es $(p-1)/p$. En la traza normalizada vale la misma cota para cualquier lista de modulaciones. Para los productos $p\ne q$ el tercer denominador $r$ sí puede dar $pqr/n$ de tamaño $n^{0{,}1154+o(1)}$. En el promedio triangular de B-290 (40)–(45), de escala entera $m_1\ge n$, el factor de frecuencia $k/(pqr)$ solo sobrevive para $|k|<pqr/m_1$ tomando el representante centrado. En efecto la convolución de dos indicadores de $[-1/(2m_1),1/(2m_1)]$ en el círculo multiplicada por $m_1$ da el triángulo $(1-m_1\|t\|_{\mathbb T})_+$. Sus coeficientes son $m_1^{-1}(\sin(\pi x/m_1)/(\pi x/m_1))^2$ por integración, con el cociente igual a uno en cero. Trasladar el índice al centro del intervalo solo añade una fase. Los términos de denominador $\le n$ quedan reducidos a la frecuencia constante, y para el resto la congruencia de (40) determina unívocamente los tres índices no nulos, reduciendo módulo cada uno de $p,q,r$. No supongo cancelación entre esos términos. Tampoco supongo que (37) de su §7 controle la parte ortogonal al espacio allí comprimido.

En adelante las afirmaciones condicionadas por $w\to0$ valen sobre toda sucesión de tablas con ese límite y uniformemente en todas las partes admitidas. Para cualesquiera $F,F'$ de las tres franjas, el teorema chino de los restos da
$$
 \mathbb E1_H D_F D_{F'}=s_F s_{F'}+O(w+n^{-a}+n^{2d-1}).
 \tag{3}
$$
Cada pareja distinta se cuenta en $H$ con un redondeo, la diagonal sobre $H$ cuesta a lo sumo $\mathbb E1_H D\le2w$ y en las masas cuesta $O(n^{-a})$. Desarrollando el cuadrado de la diferencia se ve que todos los $1_HD_F/s_F$ con $s_F\ge h$ se aproximan entre sí en $L^2$. La media geométrica queda entre sus argumentos, así que
$$
 \|g-1_HD_F/s_F\|_2=o(1),\qquad
 \mathbb E g^2=1+o(1),\qquad \mathbb E g\le 2w/h .
 \tag{4}
$$
La segunda igualdad para $g$ también vale incondicionalmente por disjunción. El mismo cálculo por parejas da $\mathbb E1_{I\setminus J}g^2=O_h(N/n+n^{2r_1-1})$.

Las frecuencias $i/p$ en (1) están separadas en el círculo por $n^{-2a'}$. Por la serie geométrica, la suma de módulos fuera de la diagonal en cada fila de su matriz de Gram normalizada es $\ll n^{2a'-1}\log n$, ordenando las distancias. Por tanto
$$
 \mathbb E\Psi^2=s_E+o(1),\qquad
 \mathbb E g\Psi
 \ge\frac1{\sqrt2}\sum_{p\in E}\frac1p\sum_{1\le i<p}|u_{p,i}|
 \ge\frac1{\sqrt2}\mathbb E g(D_E-s_E)=s_E/\sqrt2+o(1).
 \tag{5}
$$
Aquí la primera igualdad usa $\sum(p-1)/p^2=s_E+o(1)$. En la última se aplica (4) y (3), pues $g$ vive en $H$. La segunda desigualdad desarrolla las clases **genuinas** de $E$ con coeficientes de módulo $1/p$. Esta es la entrada aritmética que no se obtiene del control de un operador para cada fila por separado.

## 2. Qué parte de las amplitudes basta probar

Tomo $h$ suficientemente pequeño para que se puedan elegir dos partes disjuntas de $R$ de masas al menos $h$, por ejemplo cortando en el exponente $\sqrt{r_0r_1}$. Entre todas esas parejas elijo $R_1,R_2$ que minimicen la media de la señal en (1), desempatando en orden lexicográfico. Hago esta elección con la tabla de $R$ sola, antes de las partes de ensayo. Escribo
$$
 G_0=\sqrt{D_{R_1}D_{R_2}/(s_{R_1}s_{R_2})},\qquad
 T=n^{0{,}1},\qquad G=G_0 1_{\{G_0\le T\}},\qquad \mu=G^2 .
$$
La escala que usaré se calcula en la misma tabla,
$$
 0<\rho_R=(h/2)\mathbb E G_0\le \mathbb E(D_R-1)_+\le w .
$$
La positividad para $n$ grande resulta de las concurrencias. La desigualdad es (4) en su última cota, con $R$ solo, o directamente $G_0\le 1_{\{D_R\ge2\}}D_R/(2h)$. Basta cualquier pareja de referencia para la prueba. El mínimo da la escala más pequeña entre estas opciones.

El §4 probará incondicionalmente que $\|G-G_0\|_2=o(1)$. Así (4) se aplica a $G$ y $\|G-g\|_2=o(1)$ si $w\to0$. En particular,
$$
 \mathbb E1_Z\mu
 \le \mathbb E1_Z G D_S/s_S+o(1)
 \le C_0 T/(hM)+o(1)=o(1).
 \tag{6}
$$
He usado que $G$ se anula fuera de $H$. También $\mathbb E1_{I\setminus J}\mu=o(1)$.

Sea $0<\gamma<1$ fijo. Uso la notación $\mu(B)=\mathbb E1_B\mu$ y las constantes
$$
 \epsilon=(\gamma/4096)^4,\qquad \delta=h\epsilon/2,\qquad
 \ell=\gamma/256,\qquad K=8/\gamma .
$$
Además de $Z$, permito retirar cualquier $B_0\subseteq I$ con $\mathbb E1_{B_0}g^2\le\epsilon$. Defino el conjunto, calculable a partir de $R$ y las elecciones,
$$
 Y=(J\setminus(Z\cup B_0))\cap
 \{\max(1,\delta/(2\rho_R))\le g\le2T,\quad g/4\le D_S/s_S\le4g,\quad
                       \ell g/2\le\Psi\le 2K g\}.
 \tag{7}
$$
La condición de signo es unilateral. Ni $w$ ni las clases de $A,C$ son parámetros de este ensayo.

**Lema de recorte.** Se puede usar aquí también cualquier referencia menor $0\le G_\sharp\le G$ tal que $\|G-G_\sharp\|_2=o(1)$, sustituyendo $G,\mu$ por $G_\sharp,G_\sharp^2$ en las hipótesis y la prueba. En efecto (4), (6) y la cota superior por $T$ se conservan. Sea $b\ge0$ una función, posiblemente no acotada al variar $n$, tal que
$$
 \begin{split}
 \mathbb E bG\Psi&\ge\gamma,\qquad \mathbb E b\Psi^2\le1,\\
 \mathbb E b\mu&\le32,\qquad
       \sup_{\mu(U)\le3\epsilon}\mathbb E1_U b\mu\le\gamma^2/64 .
 \end{split}
 \tag{8}
$$
Para la segunda línea basta $\mathbb E b^2\mu\le128$ por Cauchy, ya que $\mathbb E\mu\le2$ y $\sqrt{384\epsilon}<\gamma^2/64$.
Si $w\to0$, entonces para $n$ suficientemente grande
$$
 \mathbb E b1_Y g^2\ge\gamma^2/16,\qquad
 \mathbb E b1_Y W\ge \frac{h\ell^2\delta\gamma^2}{8\rho_R}.
 \tag{9}
$$

**Prueba.** La masa $\mu$ de los sitios donde $g$ o $1_HD_S/s_S$ están fuera de $[G/2,2G]$ es $o(1)$, por la norma cuadrática de sus diferencias con $G$. La de $B_0$ es $\le\epsilon+o(1)$ por Cauchy aplicado a $G^2-g^2$. La de $\{G<\delta/\rho_R\}$ es a lo sumo $\delta\,\mathbb E G/\rho_R\le\epsilon$. Juntando estos descartes, el borde y $Z$ se obtiene un conjunto $U$ con $\mu(U)\le3\epsilon$ eventualmente. Su contribución al producto en módulo es
$$
 \mathbb E1_U bG|\Psi|
 \le(\mathbb E b\Psi^2)^{1/2}
       (\mathbb E1_U b\mu)^{1/2}\le\gamma/8 .
$$
Fuera de $U$ descarto $\Psi<\ell G$, que resta a lo sumo $\ell\mathbb E b\mu\le32\ell=\gamma/8$ por (8). Donde $\Psi>K G$ se resta a lo sumo $\mathbb E b\Psi^2/K\le\gamma/8$. El conjunto restante $Y'$ está en $Y$, pues $\delta/(2\rho_R)\ge1$ eventualmente. Además $G/2\le g\le2G$ y $G/2\le D_S/s_S\le2G$ sobre él, por lo que las razones en (7) son válidas. Tenemos
$$
 \mathbb E1_{Y'} bG\Psi\ge\gamma/2,\qquad
 \mathbb E1_{Y'} bG^2\ge\gamma^2/4
$$
por Cauchy. Allí $g^2\ge G^2/4$ y $W\ge(h/2)G\,\ell^2 G^2$ con $G\ge\delta/\rho_R$. Esto prueba (9).

## 3. Tramos y espectro retirados juntos, incluso para (46)

Sea $\Lambda=(\lambda_1,\ldots,\lambda_m)$ cualquier lista de residuos distintos módulo $n$. Para un peso $f\ge0$ escribo
$$
 V_{xj}=n^{-1/2}e(\lambda_jx/n),\qquad
 \mathcal D_\Lambda(f)=V^*\operatorname{diag}(f)V,\qquad
 P_z(x)=\sum_{j=1}^m z_j e(\lambda_j x/n).
$$
Los valores propios $\lambda_i(\mathcal D)$ se ordenan de mayor a menor, sin confundirlos con las frecuencias. Para $\sum_j|z_j|^2=1$ se tiene $\mathbb E|P_z|^2=1$ y $z^*\mathcal D_\Lambda(f)z=\mathbb E f|P_z|^2$. La matriz (46) de B-290 es el caso $f=1_{I\setminus Z}W$, $\Lambda=(0,\dots,m_2-1)$,
$$
 m_2=\lfloor n^{1-2a'}/(\log n)^2\rfloor .
$$

Escribo $\widehat f(t)=\mathbb E f(x)e(-tx)$ para $t$ real y $\mathcal A(f)=\sum_{k\bmod n}|\widehat f(k/n)|$. Sea $\Delta=n^{2a'-1}\log n$. Para
$$
 \nu=D_A(D_A-1)/s_A^2
$$
se cumple, uniformemente en todas las clases y en los coeficientes de (1),
$$
 \max_{k\not\equiv0\bmod n}\big(|\widehat\nu(k/n)|+
            |\widehat{\Psi^2}(k/n)|\big)\ll\Delta .
 \tag{10}
$$
En efecto, la expansión de $\nu$ suma clases de módulo $pq$ para $p\ne q$. En denominador reducido $pq$ cada coeficiente cuesta $O(1/(pq))$ por la unicidad de la pareja salvo orden. En denominador $p$ se suman los otros $q$ con peso $O(1/(pq))$, dando $O(1/p)$. En $\Psi^2$ las parejas distintas dan de nuevo $O(1/(pq))$ por el teorema chino y los términos iguales dan $O(1/p)$ por las $p$ posibilidades a lo sumo para cada suma modular. El término constante desaparece para $k\ne0$. En denominadores reducidos $(U,2U]$ la separación es $\ge1/(4U^2)$. Por la serie geométrica, la frecuencia más cercana cuesta $O(1/U)$ y todas las restantes $O(U\log n/n)$ juntas. Sumando geométricamente desde escala $n^a$ hasta $n^{2a'}$ se obtiene (10) ya que $n^{-a}\le\Delta$.

Por (3)–(4) y el coste de la diagonal sobre $H$ se tiene $\|\mu-\nu\|_1=o(1)$ si $w\to0$. En particular, para cualquier $0\le b'\le1$ con $\mathcal A(b')\Delta=o(1)$, la inversión de Fourier y (10) dan
$$
 \mathbb E b'\mu=\mathbb E b'+o(1),\qquad
 \mathbb E b'\Psi^2=s_E\mathbb E b'+o(1).
 \tag{11}
$$
La comparación en $L^1$ se hace antes de usar Fourier y por ello su error va multiplicado solo por $\|b'\|_\infty$.

Tomo un conjunto de tramos $B$ con $\mathcal A(1_B)\Delta=o(1)$ y una proyección ortogonal $\Pi$ de rango $k<m$ tal que $\sqrt{k}\Delta=o(1)$. La diagonal
$$
 b_\Pi(x)=\frac n m(V\Pi V^*)_{xx}
$$
satisface $0\le b_\Pi\le1$, $\mathbb E b_\Pi=k/m$ y
$\mathcal A(b_\Pi)\le m^{-1}\sum_{ij}|\Pi_{ij}|\le\sqrt k$ por Cauchy y $\operatorname{tr}(\Pi^*\Pi)=k$. Supongo que se guarda un margen fijo
$$
 \frac{s_E}{\sqrt2}-\sqrt{s_E}\left(\frac{|B|}{n}+\frac km\right)
                    \ \ge\ 2\gamma .
 \tag{12}
$$
Para $b=(1-1_B)(1-b_\Pi)$ se cumplen (8). En efecto, por (11) y Cauchy el valor absoluto de la parte perdida en $\mathbb E G\Psi$ cuesta como mucho $\sqrt{s_E}(|B|/n+k/m)+o(1)$, aplicando la cota por separado a $1_B,b_\Pi$ porque $1-b\le1_B+b_\Pi$. Basta (5) y $\|G-g\|_2=o(1)$. Las dos cotas cuadráticas son inmediatas pues $b\le1$.

Para $f=1_{Y\setminus B}W$, la identidad
$$
 \frac1m\operatorname{tr}((1-\Pi)\mathcal D_\Lambda(f))
       =\mathbb E b1_Y W
$$
y (9), con $\Pi$ sobre los $k$ primeros vectores propios, dan
$$
 \lambda_{k+1}(\mathcal D_\Lambda(1_{Y\setminus B}W))\gg_{h,\gamma} 1/\rho_R \ge 1/w .
 \tag{13}
$$
Se obtiene igualmente $\lambda_{k+1}(\mathcal D_\Lambda(1_{Y\setminus B}g^2))\ge\gamma^2/16$, eligiendo ahora la proyección de esta matriz. Por monotonía de las formas cuadráticas se pueden devolver todos los sitios salvo $Z$. En particular se permiten las frecuencias originales con $k=\lfloor m_2/30\rfloor$, $E=A$, $B=\varnothing$, pues $s_{A,0}=\log(a'/a)>(a'-a)/a'>2/30^2$. En general basta $m=o(n^{0{,}5232}/\log^2 n)$ para el requisito sobre $k$. El índice bajo (12) mejora la fracción $s_E/4$ de (47). La comparación con la medida de parejas en (11) evita pagar el término de sitios simples.

**Número de tramos.** Se admite cualquier unión de $r$ intervalos en un mismo orden $x\mapsto tx\bmod n$ para una unidad $t$ también elegible al final, si $\sqrt r\log n\,\Delta=o(1)$. En efecto $\mathcal A$ no cambia al permutar así los residuos. En orden usual tomo $U\le|k|<2U$, $|k|\le n/2$, con $U$ diádico, y $s=\max(1,\lfloor n/(4U)\rfloor)$. Se cumple $1/8\le |k|s/n\le1/2$. La diferencia de $1_B$ por traslación de $s$ tiene media cuadrática $\le2rs/n$. Por Parseval y $|1-e(ks/n)|\gg1$ la suma de los cuadrados de los coeficientes en el bloque es $O(r/U)$. Cauchy por bloque da $\mathcal A(1_B)\ll1+\sqrt r\log n$. Se permiten en particular $r=m_2$ y los tramos más cargados, simultáneamente con una retirada espectral en (12). El caso $k=0$ da directamente la versión de (48).

En particular, en el ensayo inicial de B-290 §9, tomo $E=A$, tres subfranjas disjuntas de $R$ de anchura fija y $Z=J\cap\{D_S>M\}$. Se cumple (2) incluso para $C_0=1$ eventualmente por $\mathbb E D_S^2=s_S+s_S^2+o(1)<1$, contando simples y parejas. Parto $I$ en $m_2$ tramos de longitudes casi iguales y elijo los $\lfloor m_2/60\rfloor$ con mayor suma de $1_{I\setminus Z}W$. Su longitud total dividida por $n$ es $\le1/60+m_2/n$. Se puede retirar además el primer $\lfloor m_2/60\rfloor$ de valores propios de la matriz restante, pues (12) aún deja un margen fijo. Por (13) los que siguen deben empezar con un valor $\gg1/w$ si $w\to0$, incluso restringiendo el peso a (7). No obtuve una cota superior en ese resto.

### 3.1. Un espacio común dentro de la Toeplitz original

Ahora $m=m_2$ y las frecuencias son exactamente $0,\ldots,m-1$. En §§3.1–3.4 numero las coordenadas de $z$ con las propias frecuencias, empezando en cero. Probaré que, para cada tabla de $R$, hay un subespacio $L_R\subseteq\mathbb C^m$ de dimensión $\ge c_h m$ con $c_h>0$ fijo, elegible sin las clases de $A,C$, con esta propiedad. Si $w\to0$, entonces para $\gamma=h/4$, en todas las direcciones unitarias de $L_R$ y simultáneamente para todas las elecciones admisibles posteriores de $P,Q,S,E,L,Z,B_0$ se cumple
$$
 \boxed{\quad \mathbb E 1_Y |P_z|^2 W\ge
          \frac{h\ell^2\delta\gamma^2}{8\rho_R},\qquad
          \mathbb E 1_Y |P_z|^2 g^2\ge\gamma^2/16 .\quad}
 \tag{13a}
$$
La diferencia de cuantificadores con (13) importa. Una cota por elección sobre la dimensión del espacio de coste bajo permite que este espacio gire al cambiar la elección. Aquí se fija $L_R$ antes de ella.

Para preparar la prueba, divido el círculo en arcos $[j/m,(j+1)/m)$ y llamo $C_j$ a las filas con $x/n\bmod 1$ en el arco $j$. Por la cuenta de parejas en uno o dos intervalos y un redondeo por pareja en cada uno,
$$
 \mathbb E1_{C_j}\nu\le1/m+O_h(1/n+n^{2a'-1})\le2/m
$$
para $n$ grande. Sobre $C_j$ multiplico $G$ por $\min(1,\sqrt{2/(m\mu(C_j))})$, con factor uno si la masa es cero. Llamo $G_\sharp$ a esta referencia y $\mu_\sharp=G_\sharp^2$. Se elige únicamente con $R$. Cuando $w\to0$,
$$
 \|G-G_\sharp\|_2^2\le\sum_j(\mu(C_j)-2/m)_+\le\|\mu-\nu\|_1=o(1).
$$
De hecho $\|G-G_\sharp\|_2=o(1)$ **para toda tabla de $R$**, sin pérdida pequeña ni extensión a $A$. La prueba de (10) aplicada a $G_0^2$ da $O_h(n^{2r_1-1}\log n)$ en cada frecuencia no nula, por disjunción de $R_1,R_2$. Sea $B$ la unión de los $C_j$ con $\mu(C_j)>2/m$. Su indicador tiene $\mathcal A(1_B)\ll\sqrt m\log n$ por la cuenta de tramos anterior. Por inversión, $\mathbb E1_B G_0^2=|B|/n+o(1)$, pues
$$
 \sqrt m\,n^{2r_1-1}\log^2 n=n^{-0{,}1152+o(1)}=o(1)
$$
y $\mathbb E G_0^2=1+o(1)$. Si se eligieron $j_*$ arcos, $|B|/n\le j_*/m+O(m/n)$, así que $\sum_j(\mu(C_j)-2/m)_+\le \mathbb E1_B G_0^2-2j_*/m=o(1)$ como cota superior. Este segundo argumento será útil para delimitar el alcance en el §8.

Para todo polinomio trigonométrico $p$ de frecuencias en $[0,D_*]$,
$$
 \mathbb E\mu_\sharp(x)|p(x/n)|^2
 \le 2\left(1+\frac{4\pi D_*}{m}\right)\int_0^1|p(t)|^2\,dt .
 \tag{13b}
$$
En cada arco el supremo del cuadrado es a lo sumo su promedio más la integral del valor absoluto de su derivada. Se multiplica por $2/m$, se suma y se usa $\int|(|p|^2)'|\le2\|p\|_2\|p'\|_2\le4\pi D_*\|p\|_2^2$ en el círculo. Para $b=|P_z|^2$, $\|z\|=1$, esto da $\mathbb E b\mu_\sharp\le32$.

Escribo $\mathcal F=\{i/p:p\in A,\ 1\le i<p\}$ y
$$
 R^\sharp_j=\big(\widehat{G_\sharp}(j/n-u)\big)_{u\in\mathcal F}.
$$
La Gram normalizada de $u+j/n$, $u\in\mathcal F$, $|j|<m$, tiene norma $\le1+o(1)$. Dentro de cada base $u$ hay ortogonalidad. Entre bases distintas los desplazamientos de tamaño $\le2m/n=o(n^{-2a'})$ dejan al menos la mitad de la distancia de las bases. La suma de módulos fuera de cada bloque por fila es $O(m n^{2a'-1}\log n)=o(1)$ por la serie geométrica. Lo mismo vale cambiando el signo de las bases. Por dualidad y por aplicación directa respectivamente,
$$
 \sum_{|j|<m}\|R^\sharp_j\|^2\le4,\qquad
 \mathbb E |P_z|^2\left|\sum_{u\in\mathcal F} c_u e(ux)\right|^2
                   \le 2\|z\|^2\sum_u|c_u|^2 .
 \tag{13c}
$$
Para la primera cota uso $\mathbb E\mu_\sharp\le2$. La segunda implica $\mathbb E b\Psi^2\le2s_E<1$.

Sobre la esfera unitaria de $\mathbb C^m$ defino las funciones reales
$$
 \begin{split}
 F(z)&=\left\|\big(\mathbb E G_\sharp e(ux)(|P_z|^2-1)\big)_{u\in\mathcal F}\right\|
   =\left\|\sum_{a\ne b} z_a\bar z_b R^\sharp_{b-a}\right\|,\\
 B(z)&=\sup_{\mu_\sharp(U)\le3\epsilon}\mathbb E1_U\mu_\sharp |P_z|^2 .
 \end{split}
$$
Si $F(z)\le\gamma$ y $B(z)\le\gamma^2/64$, se sigue (13a). En efecto, por (5) y Cauchy con los coeficientes de $\Psi$,
$$
 \mathbb E |P_z|^2 G_\sharp\Psi\ge s_E/\sqrt2-\sqrt{s_E}\,\gamma+o(1)\ge\gamma
$$
eventualmente, y acabamos de comprobar todas las demás condiciones de (8).

### 3.2. Una fracción fija simultánea por concentración

Las dos funciones son Lipschitz con constante a lo sumo 64 para la distancia euclídea. Para $F$ se prueba contra un vector $c$ unitario y se escribe la diferencia de cuadrados como
$P_{z-z'}\bar P_z+P_{z'}\overline{P_{z-z'}}$. Cauchy con (13b) y (13c) acota el coste por $2\sqrt{32\cdot2}\|z-z'\|$. Para $B$ se usa la misma diferencia y (13b) en ambos factores, uniformemente en $U$.

Sea $z$ uniforme en la esfera compleja. Para las coordenadas se tiene
$$
 \mathbf E z_a\bar z_b\bar z_c z_d=
       \frac{1_{a=b}1_{c=d}+1_{a=c}1_{b=d}}{m(m+1)}.
$$
Las fases independientes anulan las demás posibilidades. Por invariancia al cambiar $z_1$ por $(z_1+z_2)/\sqrt2$ se obtiene $\mathbf E|z_1|^4=2\mathbf E|z_1z_2|^2$, y se desarrolla $(\sum|z_j|^2)^2=1$. Luego
$$
 \mathbf E F(z)^2=\frac1{m(m+1)}\sum_{a\ne b}\|R^\sharp_{b-a}\|^2
               \le\frac4{m+1},\qquad
 \mathbf E B(z)\le\sqrt{3\epsilon\,\mathbf E\mathbb E\mu_\sharp |P_z|^4}
               \le\sqrt{12\epsilon}.
 \tag{13d}
$$
La última desigualdad usa $\mathbf E|P_z(x)|^4=2m/(m+1)$ en cada fila. El supremo sobre todas las retiradas se hizo **antes** del promedio.

Doy la justificación de concentración usada aquí. Para una función real $f$ de constante de Lipschitz $\le64$ sobre la esfera de dimensión real ambiente $2m$ y cualquier $\eta>0$ fijo,
$$
 \Pr(f(z)>\mathbf E f(z)+\eta)\le\exp(-c_\eta m)
 \tag{13e}
$$
para $m$ grande, con $c_\eta>0$ independiente de $f$. En el exterior de la bola de radio $\sqrt m$ la función $x\mapsto f(x/\|x\|)$ tiene constante $\le128/\sqrt m$. Se extiende al interior con la misma constante por el ínfimo de los valores exteriores más la constante por la distancia al punto exterior, recortando al rango entre mínimo y máximo de $f$. Para una gaussiana estándar real $X$ de $2m$ coordenadas, la probabilidad de la bola interior es a lo sumo $e^{m/2}2^{-m}$ por Markov aplicado a $e^{-\|X\|^2/2}$. La dirección de $X$ es uniforme e independiente del radio por la densidad radial. Así la media de la extensión difiere de la esférica en a lo sumo $128 e^{m/2}2^{-m}$.

Para una función Lipschitz acotada $q$ en el espacio, de constante $D_*$, y una copia independiente $X'$ de $X$, Jensen da para $\lambda>0$
$$
 \mathbf E e^{\lambda(q(X)-\mathbf E q(X))}
 \le\mathbf E e^{\lambda(q(X)-q(X'))}
 \le e^{\lambda^2\pi^2D_*^2/8}.
$$
Para la segunda desigualdad se puede alisar $q$ por convolución con una probabilidad suave en una bola de radio tendente a cero, conservando la constante y pasando por convergencia uniforme. Para $q$ suave se integra la derivada a lo largo de $X_\theta=X'\cos\theta+X\sin\theta$ para $0\le\theta\le\pi/2$ y se aplica Jensen con la medida uniforme del intervalo. El par $(X_\theta,\partial_\theta X_\theta)$ está formado por gaussianas estándar independientes por rotación ortogonal. El producto de la derivada con el gradiente de $q$ en $X_\theta$, condicionado por este punto, es gaussiano centrado de varianza $\le D_*^2$. Su exponencial con parámetro $\lambda\pi/2$ da la cota. Optimizando Markov se obtiene una cola $\le\exp(-2u^2/(\pi^2D_*^2))$ sobre la media más $u$. Tomo $u=\eta/2$, $D_*=128/\sqrt m$ y la extensión anterior. En el exterior la función coincide con la de la dirección y el exterior tiene probabilidad al menos $1/2$. Esto prueba (13e).

Tomo $\eta=\gamma^2/512$. Elijo una isometría compleja aleatoria de $\mathbb C^d$ en $\mathbb C^m$ tomando las primeras $d$ columnas de $U=X(X^*X)^{-1/2}$ para una matriz $X$ cuadrada de orden $m$ con entradas gaussianas complejas independientes de partes reales e imaginarias estándar independientes. Es invertible casi seguramente por la densidad. La ley de $X$ es invariante por multiplicación a izquierda y derecha por matrices unitarias porque su densidad solo depende de la norma de Frobenius. Por la fórmula, $U$ es unitaria y hereda ambas invariancias. Para cada vector unitario fijo $v$ la ley de $Uv$ es la misma por la invariancia a derecha. Si se toma $v$ uniforme independiente, $Uv$ es uniforme al condicionar por $U$, así que esa ley común es la uniforme. Esto se aplica a cualquier vector de partida completado por ceros. En la esfera de partida hay una red de radio $\eta/64$ y cardinal $\le(1+128/\eta)^{2d}$, por empaquetamiento de bolas de radio mitad centradas en una familia maximal separada. Por (13e) y la unión de sucesos, si $d=\lceil c_h m\rceil$ con $c_h$ suficientemente pequeña, con probabilidad $1-\exp(-c'_h m)$ o mayor las dos funciones quedan en la red a lo sumo en su media más $\eta$. En toda la imagen quedan a lo sumo en su media más $2\eta$. Por (13d) esto da $F<\gamma$, $B<\gamma^2/64$ para $n$ grande. La imagen sirve como $L_R$. En caso de querer una elección determinada se pueden enumerar subespacios engendrados por vectores de coordenadas racionales complejas y tomar el primero con las dos cotas estrictas uniformes. La densidad y la continuidad en la esfera compacta justifican la existencia. Solo se usan datos de $R$.

### 3.3. Columnas sin comprimir

Una segunda opción utiliza una sublista de orden $\sqrt m$ de las frecuencias originales. Primero elijo sin conocer las tablas un conjunto $D_0\subseteq\{0,\ldots,m-1\}$ de ese orden de Sidon, con todas sus sumas de dos elementos distintas salvo orden, admitiendo sumandos iguales. Para construirlo tomo un primo impar $p\asymp\sqrt m$ con $2p^2\le m$ y
$$
 D_0=\{2p j+(j^2\bmod p):0\le j<p\},
$$
usando restos en $[0,p-1]$. Para la existencia del primo basta $\pi(x)\gg x/\log x$ junto a la cota superior del §1, aplicadas a $x=\sqrt{m/2}$ y a un múltiplo fijo pequeño de $x$. La inferior se sigue de $4^l/(2l+1)\le\binom{2l}l\le(2l)^{\pi(2l)}$, pues cada potencia de primo en los factoriales contribuye a la valoración de la combinación con cero o uno. Una igualdad de sumas en $D_0$ da la misma suma de índices, pues los dos restos suman menos de $2p$, y la misma suma de cuadrados módulo $p$. Restando esta del cuadrado de la suma y dividiendo por dos se recupera el producto, luego los índices son las raíces del mismo polinomio cuadrático en el cuerpo primo, con multiplicidades. No hay vuelta modular en $n$ pues $2m<n$. En particular las diferencias no nulas de parejas ordenadas son distintas.

Para $z$ unitario soportado en $D_0$, al elevar al cuadrado el polinomio las parejas distintas llevan coeficientes $2z_a z_b$ y las iguales $z_a^2$. La integral de la cuarta potencia del módulo en el círculo es a lo sumo 2 por ortogonalidad. Por (13b) aplicada al cuadrado, $\mathbb E\mu_\sharp |P_z|^4\le4(1+8\pi)<128$, así que se cumple la segunda línea de (8). Por distinción de diferencias y (13c),
$$
 \sum_{a,b\in D_0,\ a\ne b}\|R^\sharp_{b-a}\|^2\le4.
$$
Tomo una sublista uniforme de $d=\lfloor\gamma |D_0|/3\rfloor$ elementos. Cada pareja distinta se conserva con probabilidad $d(d-1)/(|D_0|(|D_0|-1))\le(d/|D_0|)^2$. La esperanza de la suma restringida a ella es $\le4(d/|D_0|)^2<\gamma^2$. Elijo con $R$ solo una sublista que lo cumpla. Cauchy y $\sum_{a,b}|z_a z_b|^2=1$ dan $F(z)\le\gamma$ simultáneamente en todos sus vectores unitarios. Se obtiene (13a) en todo el espacio de estas columnas.

También en $D_0$ completo basta excluir con $R$ solo un subespacio de dimensión $\le4/\gamma^2$. En efecto la aplicación lineal
$$
 y\longmapsto\left(\sum_{b\in D_0\setminus\{a\}}y_bR^\sharp_{b-a}\right)_{a\in D_0}
$$
tiene suma de cuadrados de valores singulares $\le4$. Pido que $\bar z$ sea ortogonal a los vectores singulares derechos de valor $>\gamma$. Por Cauchy en $a$ se sigue $F(z)\le\gamma$ y vale de nuevo (13a).

### 3.4. Un número acotado de opciones antes de conocer ninguna clase

La dependencia respecto a $R$ de los §§3.2–3.3 se puede limitar de manera uniforme. Fijado $h>0$, para todo $n$ suficientemente grande existe una familia de $K_h$ subespacios de dimensión $\ge c_h m$, escogidos **antes de conocer ninguna clase**, donde $K_h$ y $c_h>0$ solo dependen de $h$. Para cada tabla de $R$, en más de tres cuartos de los subespacios se cumplen las condiciones sobre $F,B$ del §3.1 en toda dirección unitaria. Por tanto bajo $w\to0$, para cada tabla de la sucesión vale (13a) simultáneamente en todos esos espacios, con todas las elecciones posteriores. También hay una familia con la misma propiedad formada por espacios de coordenadas de dimensión $\gg_h\sqrt m$.

Para los espacios de coordenadas basta partir $D_0$ en $K_h>16/\gamma^2$ bloques de tamaños casi iguales. Por distinción de diferencias y (13c), la suma de las energías internas de los bloques del §3.3 es $\le4$. Hay a lo sumo $4/\gamma^2$ bloques cuya energía supera $\gamma^2$. Se aplica la prueba del §3.3 en cada uno de los demás.

Para la dimensión proporcional a $m$, conviene preparar un control de amplitud que no dependa de la tabla. Pongo
$$
 T_* = 4096/\gamma,\qquad
 Q_*(z)=\mathbb E (|P_z|-T_*)_+^2 .
$$
En la esfera esta función tiene constante de Lipschitz $\le2$ por la contracción de la parte positiva y $\mathbb E|P_z|^2=1$. Su media es $\le2/T_*^2$ por el cuarto momento esférico. Por (13d)–(13e) y el argumento de red del §3.2, para cada tabla fija, en un subespacio aleatorio de dimensión $\lceil c_h m\rceil$ se cumple simultáneamente en todos sus unitarios
$$
 F(z)\le\gamma/2,\qquad Q_*(z)\le\gamma^2/2^{18}
 \tag{13f}
$$
con probabilidad de fallo $\le\exp(-c'_h m)$, disminuyendo las constantes si hace falta. Por ejemplo se puede tomar $\eta=\gamma^2/2^{21}$ para la red y la desviación.

Recorto $P_z$ radialmente en módulo $T_*$ y aplico al resultado el multiplicador de la Vallée Poussin en el ciclo de tamaño $n$, por convolución con promedio, de núcleo
$$
 2F_{2m}-F_m,\qquad F_j(x)=j^{-1}\left|\sum_{l=0}^{j-1}e(lx/n)\right|^2.
$$
Llamo $p'$ al resultado. Los dos núcleos $F_j$ tienen media uno y coeficientes $(1-|k|/j)_+$ para $|k|\le n/2$, contando parejas y usando $8m<n$ para $n$ grande, lo que evita también solapamientos en las frecuencias que siguen. El multiplicador está en $[0,1]$, vale uno en $|k|\le m$ y se anula desde $2m$. Así $p'$ depende de $z,n$ solos, tiene frecuencias de módulo $<2m$ y
$$
 \|p'\|_\infty\le3T_*,\qquad \|p'\|_2\le1,\qquad
 \|P_z-p'\|_2^2\le Q_*(z).
$$
En estas cotas se ha usado que el multiplicador deja intacto $P_z$, es contractivo en $L^2$ y su núcleo tiene norma $L^1$ a lo sumo tres. Para polinomios con esas frecuencias (13b) da la constante $2(1+16\pi)<104$ tras modular a $[0,4m]$. La prueba de (13c) se aplica sin cambio de sus constantes a $|j|<4m$, pues multiplicar el número de desplazamientos por cuatro mantiene $m\Delta=o(1)$. Si se cumple el límite sobre $Q_*$ de (13f), en cualquier tabla
$$
 B(z)\le54 T_*^2\epsilon+208 Q_*(z)<\gamma^2/64
$$
por $|P_z|^2\le 2|p'|^2+2|P_z-p'|^2$. En $F(z)$ cambiar $|P_z|^2$ por $|p'|^2$ cuesta a lo sumo $2\sqrt{104\cdot2}\sqrt{Q_*(z)}<\gamma/16$, por la misma prueba de Lipschitz del §3.2.

Escribo $\beta(z)$ para los coeficientes de $|p'|^2-1$ en la base $e(-jx/n)$, $|j|<4m$. Por Parseval tienen norma $\le3T_*+1\le4T_*$. Sea $U_R$ la matriz de columnas $R^\sharp_j$ para esos $j$ y $A_R=(U_R^*U_R)^{1/2}$. La cantidad que aproxima $F(z)$ es
$$
       \|U_R\beta(z)\|=\|A_R\beta(z)\|.
$$
Las matrices $A_R$ son positivas de orden $<8m$ y norma de Frobenius $\le2$ por (13c). En norma de operador admiten una red de radio $\rho=\gamma/(128 T_*)$ de cardinal $\le\exp(C_h m)$, cuyos representantes se pueden tomar de las tablas. Para verlo se descartan valores propios de tamaño $\le\rho/4$, quedando a lo sumo $D_1=\lceil64/\rho^2\rceil$ términos de rango uno. Cada valor propio restante está en $[0,2]$. Lo aproximo y aproximo su vector unitario con precisión $\rho/(20D_1)$ en valor absoluto y norma euclídea, respectivamente, por mallas finitas y el empaquetamiento del §3.2. Para vectores unitarios $v,v'$ se tiene $\|vv^*-v'v'^*\|\le2\|v-v'\|$, de modo que el error total es $\le\rho/2$. El número de elecciones para cada vector está acotado por $(1+40D_1/\rho)^{16m}$ y $D_1$ es fijo. Tomando por cada aproximación utilizada una tabla que la alcance se obtiene la red afirmada. Si dos tablas distan a lo sumo $\rho$ en esta representación, para un $z$ con el control de $Q_*$ sus valores de $F$ difieren a lo sumo en
$$
        2\gamma/16+4T_*\rho<\gamma/2 .
$$

Finalmente elijo $K_h$ subespacios independientes como en (13f), con $K_h$ múltiplo de cuatro. La probabilidad de que en algún representante de la red fallen las condiciones de (13f) en al menos $K_h/4$ de los espacios es
$$
 \le \exp(C_hm)\,2^{K_h}\exp(-c'_h m K_h/4)<1
$$
para $K_h>4(C_h+1)/c'_h$ fijo y $n$ grande, por independencia y unión de sucesos. Elijo una realización sin ese fallo. Las cotas de comparación anteriores prueban la afirmación para todas las tablas. No se ha intercambiado una media sobre las clases con una elección anterior a ellas. Es una familia finita de pruebas simultáneas y no se afirma que uno solo de sus miembros sirva para todas las tablas.

## 4. La referencia de $R$ y su cuarto momento contra una lista aleatoria

Pruebo primero, para **cada** tabla de $R$, sin hipótesis de pérdida, que
$$
 \|G-G_0\|_2^2\ll n^{-0{,}034},\qquad
 \max_{k\not\equiv0\bmod n}|\widehat\mu(k/n)|\ll n^{-0{,}034}.
 \tag{14}
$$
Uso [B-253, (1)](../copias_filas/informe.md), con [lectura independiente](../../reviews/lectura_copias/informe.md). Para un bloque de $s$ primos en $(U,2U]$, $n<U^3$, una clase por primo, grado $d_U$ y $K_U=\lceil n/U^2\rceil$, el resultado finito da
$$
 \mathbb E d_U(d_U-1)\min((d_U-2)_+,2K_U)
       \le 24s^2\sqrt{s K_U}/n .
 \tag{15}
$$
En una franja de $R$ o $A$ con extremo superior $n^v$, parto desde ese extremo en $O(\log n)$ bloques de este tipo, truncando el último. Se cumple $n<U^3$ para $n$ grande, $s\ll U$ y $K_U\asymp n/U^2$. Así la derecha de (15) es $\ll n^{(3v-1)/2}$. Si el grado total $d_*$ de la franja excede $c_1n^\sigma$, con $c_1>0$ fijo y $0<\sigma<1-2v$, su bloque de grado máximo tiene $d_U\gg d_*/\log n$ y $2K_U\gg n^\sigma$. Pagando $O(\log^2 n)$ por el cuadrado de la comparación, $O(n^{-\sigma}\log n)$ por invertir el mínimo y sumando los bloques, resulta
$$
 \mathbb E d_*^2 1_{\{d_*>c_1n^\sigma\}}\ll
          n^{(3v-1)/2-\sigma}\log^4 n.
 \tag{16}
$$
Como $G_0\ll_h D_R$, basta $v=r_1$, $\sigma=0{,}1$ para la primera parte de (14), por $(3r_1-1)/2=0{,}0655$. Para $G_0^2$ se repite (10) con $r_0,r_1$ en lugar de $a,a'$, pues sus dos partes son disjuntas. La diferencia en $L^1$ entre $\mu$ y $G_0^2$ está dada por la primera cota de (14). Esto prueba la segunda.

En lo sucesivo fijo $1\le m=o(n^{1-2a'}\log n)$ y elijo $2m$ residuos $\lambda_j$ independientes uniformes módulo $n$. Denoto por $\mathbf E_\lambda$ la esperanza sobre la lista. Demostraré que con probabilidad $1-o(1)$ son distintos y
$$
 \sup_{\sum_{j\le2m}|z_j|^2=1}\mathbb E\mu|P_z|^4\le 8 .
 \tag{17}
$$
La distinción cuesta $O(m^2/n)$. Además con probabilidad $1-o(1)$ cada suma $\lambda_i+\lambda_j$ tiene a lo sumo dos representaciones por parejas no ordenadas, admitiendo repeticiones de índice. En efecto sobre el suceso de distinción, dos representaciones distintas no pueden compartir un índice. Para tres parejas con soportes disjuntos, aun permitiendo lazos, las sumas son independientes y cada átomo pesa a lo sumo $2/n$. La unión cuesta $O(m^6/n^2)=o(1)$ sin condicionar el cálculo de las probabilidades.

Para una pareja $P=\{i,j\}$ pongo $v_P=e_i+e_j$ con vectores coordenados, y $U_P=v_P\cdot\lambda$. Sea $\mu'=\mu-\mathbb E\mu$. Estudio la matriz hermítica sobre todas las parejas
$$
 B_{PQ}=\widehat{\mu'}((U_P-U_Q)/n).
$$
Afirmo que $\mathbf E_\lambda\operatorname{tr} B^{12}=o(1)$. En la traza considero ciclos $P_1,\ldots,P_{12},P_{13}=P_1$. Las parejas adyacentes iguales anulan el producto. Sea $r$ el rango racional de los vectores $v_{P_j}-v_{P_{j+1}}$. Es la dimensión afín de los $v_{P_j}$ y está entre 1 y 11. En el ciclo hay a lo sumo $2(r+1)$ etiquetas distintas, pues $r+1$ vectores afínmente generadores ya contienen todos los índices del soporte. Por ello hay $O(m^{2(r+1)})$ ciclos de rango $r$, con constante absoluta.

Para $r\ge2$ desarrollo los doce coeficientes y uso la independencia de los residuos. La esperanza del producto es
$$
 \frac1{n^{12}}\sum_{\substack{x_1,\ldots,x_{12}\in I\\
        \sum_j x_j(v_{P_j}-v_{P_{j+1}})=0\bmod n}}
        \prod_{j=1}^{12}\mu'(x_j).
$$
Elijo un menor de orden $r$ con determinante entero no nulo acotado en función de 12. Para cada elección de las variables libres hay $O(1)$ posibilidades para las otras $r$, incluso si $n$ es compuesto. Multiplicando por la adjunta se obtiene para cada coordenada una congruencia escalar con ese determinante como coeficiente, que da a lo sumo su módulo de soluciones. Uso $\|\mu'\|_\infty\ll T^2$ en las coordenadas determinadas y $\mathbb E|\mu'|\ll1$ en las libres. La cota es $O((T^2/n)^r)$ por ciclo. El exponente total es
$$
 2(r+1)\cdot0{,}2616-0{,}8 r+o(1)
                  \le -0{,}0304+o(1)\qquad(r\ge2).
$$

Para $r=1$ acoto diez factores por (14), que también sirve para frecuencia cero al centrar. Cada diferencia de parejas distintas tiene alguna coordenada de módulo 1 o 2, así que cada átomo de la diferencia aleatoria pesa $\le2/n$. El segundo momento de cada uno de los otros dos factores es por Parseval
$$
 \le (2/n)\mathbb E|\mu'|^2\ll T^2/n.
$$
Cauchy y la cuenta de etiquetas dan en total $O(m^4 n^{-0{,}34} T^2/n)=o(1)$. Queda probada la afirmación. Por hermiticidad $\|B\|^{12}\le\operatorname{tr} B^{12}$, por lo que $\|B\|=o(1)$ con probabilidad $1-o(1)$.

Al desarrollar $P_z^2$ las parejas llevan coeficientes $z_i^2$ o $2z_iz_j$, con suma de cuadrados de módulos $\le2$. Por la multiplicidad a lo sumo dos de las frecuencias suma y Parseval, $\mathbb E|P_z|^4\le4$. La parte con $\mu'$ de la media en (17) es una forma cuadrática de $B$ y cuesta $\le2\|B\|$. Como $\mathbb E\mu=1+o(1)$, se sigue (17).

## 5. Una lista elegida antes de las fases

Escribo $\mathcal F=\{i/p:p\in A,\,1\le i<p\}$, $N_F=|\mathcal F|\ll n^{2a'}/\log n$. Para $k\bmod n$ tomo el vector
$$
 \mathbf r_k=(\widehat G(k/n-u))_{u\in\mathcal F}.
$$
Con $\mathbf E_k$ para el residuo uniforme y $\Sigma=\mathbf E_k \mathbf r_k \mathbf r_k^*$ se cumple
$$
 \operatorname{tr}\Sigma\ll N_F/n,\qquad
 \|\Sigma\|\ll T^2/n .
 \tag{18}
$$
Cada coordenada tiene segundo momento $\mathbb E G^2/n$ por Parseval. Para un vector unitario $v$,
$$
 v^*\Sigma v=n^{-1}\mathbb E G(x)^2
     \left|\sum_{u\in\mathcal F}\bar v_u e(ux)\right|^2\ll T^2/n
$$
por la separación usada en (5).

En la misma lista aleatoria del §4 pongo $r_{ab}=\mathbf r_{\lambda_b-\lambda_a}$ si $a\ne b$, $r_{aa}=0$, y defino la matriz positiva
$$
 \mathcal H_{bc}=\sum_{a=1}^{2m} r_{ab}^*r_{ac}.
$$
Aquí los subíndices $a,b,c$ son índices de columna. Por (18)
$$
 \mathbf E_\lambda\operatorname{tr}\mathcal H\ll m^2 N_F/n=o(m).
 \tag{19}
$$
Para $b\ne c$ y $a\notin\{b,c\}$, condicionando por $\lambda_a$, los vectores $r_{ab},r_{ac}$ son independientes y tienen segundo momento matricial $\Sigma$. Por ello $\mathbf E_\lambda |r_{ab}^*r_{ac}|^2=\operatorname{tr}\Sigma^2\ll N_F T^2/n^2$. Aplico Cauchy a la suma en $a$ sin suponer independencia entre sus sumandos,
$$
 \mathbf E_\lambda \sum_{b\ne c}|\mathcal H_{bc}|^2
       \ll m^4 N_F T^2/n^2=o(1).
 \tag{20}
$$
El exponente es $4\cdot0{,}2616+0{,}7384+0{,}2-2=-0{,}0152$ antes de logaritmos. Justamente (19) permite reservar columnas sin pagar una cota de la traza entera por $o(1)$.

Falta controlar el cuadrado de $\Psi$ contra cada dirección, antes de elegir $\Psi$. El siguiente cálculo evita una pérdida logarítmica en $m$. Sea $x_c=\lfloor(n+1)/2\rfloor$ y
$$
 \omega(x)=2(1-|x-x_c|/n)_+\quad(x\in\mathbb Z),\qquad
 F(t)=n^{-2}\left|\sum_{j=0}^{n-1}e(jt)\right|^2 .
$$
Se tiene $\omega\ge1$ en $I$ y $n^{-1}\sum_{x\in\mathbb Z}\omega(x)e(tx)=2e(x_ct)F(t)$ por convolución. Para $u=i/p$ pongo $c_u=1/p$ y
$$
 J_k=2\sum_{u,v\in\mathcal F} c_uc_v F(u-v+k/n).
$$
Este número mayoriza en módulo el coeficiente $n^{-1}\sum_{\mathbb Z}\omega|\Psi|^2 e(kx/n)$ para cualquier elección, extendiendo (1) por la misma fórmula. Vale $J_k=J_{-k}$. Por la separación $n^{-2a'}$, $F(t)\le\min(1,(2n\|t\|_{\mathbb T})^{-2})$ y $2c_uc_v\le c_u^2+c_v^2$, se tiene $J_0\le 2s_A+o(1)$. En efecto la suma por fila excluida la diagonal es $O(n^{4a'-2})$ antes de los pesos. Como $\sum_{k\bmod n}F(t+k/n)=1$, resulta
$$
 \mathbf E_\lambda\sum_{b\ne c} J_{\lambda_b-\lambda_c}
 \le \frac{8m^2}{n}\left(\sum_uc_u\right)^2
 \ll \frac{m^2 n^{2a'}}{n\log^2 n}=o(m).
 \tag{21}
$$

Por Markov puedo realizar (17), (19), (20) y (21) con residuos distintos, la traza y la suma en (21) de orden $o(m)$ y la norma fuera de diagonal en (20) de orden $o(1)$. Para precisar la elección se pueden pedir las cotas dadas por las raíces cuadradas de las esperanzas de las cantidades no negativas normalizadas que tienden a cero, tomando la cota cero si la esperanza es cero. Elijo $m$ índices $b$ de menor
$$
 \mathcal H_{bb}+\sum_{c\ne b}J_{\lambda_b-\lambda_c}.
$$
Cada uno tiene esta cantidad $o(1)$ ya que el total es $o(m)$ entre $2m$ índices. En $\mathcal H$ se dejan **todas** las filas de la suma en $a$. Todos los datos de selección, incluido el suceso del §4, se calculan con la tabla de $R$ y las frecuencias posibles de $A$, sin clases de $A$. Si se quiere una regla determinista se toma la primera realización válida en orden lexicográfico y se desempatan índices en orden creciente. Denoto la lista retenida por $\Lambda$.

Prolongo por cero un vector unitario $z$ en esa lista. Por la cota de las filas de $(J_{\lambda_b-\lambda_c})_{b,c}$ y $2|z_bz_c|\le|z_b|^2+|z_c|^2$,
$$
 \mathbb E|P_z|^2|\Psi|^2
 \le n^{-1}\sum_{\mathbb Z}\omega |P_z|^2|\Psi|^2
 \le 2s_A+o(1)<1 .
 \tag{22}
$$
Para el producto con signo, Cauchy da
$$
 \left\|\sum_{a,b}z_a\bar z_b r_{ab}\right\|^2
 \le\sum_a\left\|\sum_b\bar z_b r_{ab}\right\|^2
 =(\bar z)^*\mathcal H\bar z=o(1).
$$
La última cota usa (20) en norma de Frobenius y el máximo diagonal retenido. La suma es exactamente el vector de $\mathbb E G e(ux)(|P_z|^2-1)$ para $u\in\mathcal F$. El vector de coeficientes de $\Psi$ tiene norma $\le\sqrt{s_E}$. Por tanto
$$
 \sup_{z,\Psi}\left|\mathbb E |P_z|^2G\Psi-\mathbb E G\Psi\right|=o(1).
 \tag{23}
$$
La simultaneidad de (22)–(23) vale incluso para coeficientes arbitrarios de módulos $\le c_u$. Para (23) se ha estimado la norma del vector antes de elegir las fases.

## 6. El mínimo y dos variantes con paso aritmético

**Teorema.** Para cada tabla auténtica de $R$, elijo $\Lambda$ como en el §5. Si existe una sucesión de extensiones a las tres franjas con $w\to0$, entonces para $\gamma=h/4$, en esa sucesión y para todas las elecciones admisibles posteriores de $P,Q,S,E,L,Z,B_0$ se cumple
$$
 \boxed{\quad
 \lambda_m(\mathcal D_\Lambda(1_Y W))\ge
          \frac{h\ell^2\delta\gamma^2}{8\rho_R},\qquad
 \lambda_m(\mathcal D_\Lambda(1_Y g^2))\ge \gamma^2/16 .
 \quad}
 \tag{24}
$$
También se permite elegir el vector unitario después de todos esos datos.

En efecto para $b=|P_z|^2$ se tiene (8) por (5), (17), (22), (23) y $\|G-g\|_2=o(1)$ en el producto **sin** $b$. Ahora se aplica (9) y se minimiza. La comparación con el signo y el recorte de $G$ evitan necesitar una tasa de decrecimiento de $w$. El cuarto momento ponderado es esencial en esta prueba para permitir retiradas posteriores a la lista. Una cota de traza de las retiradas por $o(m)$ dejaría sin controlar la dirección elegida al final.

### 6.1. Listas de progresión elegidas antes de las fases

Para $m=m_2$ y $\Lambda_t=(0,t,\ldots,(m-1)t)$, casi todos los pasos invertibles módulo $n$ sirven para dejar cualquier **fracción fija** de direcciones al final, simultáneamente en las partes y las retiradas. Aquí «casi todos» se refiere a cada tabla de $R$ fija y significa proporción $1-o(1)$, con error uniforme en la tabla. La matriz conserva las diagonales constantes.

Para probarlo, tomo primero $t$ uniforme entre todos los residuos. Para $1\le j<m$ pongo $d_j=(j,n)$. Por ortogonalidad,
$$
 \mathbf E_t\|\mathbf r_{jt}\|^2=
 \frac1{n^2}\sum_{\substack{x,y\in I\\x\equiv y\bmod n/d_j}}
  G(x)G(y)\sum_{p\in A}(p1_{p\mid x-y}-1)
 \ll \frac{N_F+m n^{a'}}{n}.
 \tag{25}
$$
La diagonal cuesta $N_F\mathbb E G^2/n$. Para $x\ne y$ hay a lo sumo dos primos de $A$ que dividen la diferencia por $3a>1$. Se usa $2G(x)G(y)\le G(x)^2+G(y)^2$ y hay a lo sumo $d_j\le m$ posibilidades de $y$ para cada $x$. El mismo cálculo vale para $-j$. Condicionar a las unidades cuesta $n/\varphi(n)\ll\log n$, pues $\sum_{p\le n}1/p=\log\log n+O(1)$ por la misma sumación parcial del §1 y $\sum_p1/p^2<\infty$. Así, para casi todos los pasos invertibles
$$
 \sum_{1\le |j|<m}\|\mathbf r_{jt}\|^2=o(1)
$$
por Markov, usando $m N_F\log n/n=o(1)$ y $m^2 n^{a'-1}\log n=o(1)$. Por Cauchy en los coeficientes de $\Psi$,
$$
 \left\|V^*\operatorname{diag}(G\Psi)V-
       (\mathbb E G\Psi)\operatorname{Id}\right\|_F=o(\sqrt m).
$$
Cada diferencia $jt$ aparece en no más de $m$ entradas. Para cualquier proyección $\Pi$ de rango $\le(1-\zeta)m$ con $0<\zeta<1$ fijo, la traza contra $1-\Pi$ dividida por $m$ da por (5) y Cauchy de matrices
$\mathbb E(1-b_\Pi)G\Psi\ge\zeta s_E/\sqrt2+o(1)$. Se aplica (8) con $b=1-b_\Pi$, $\gamma=\zeta h/4$, y se concluye como en (13), hasta $k=\lfloor(1-\zeta)m\rfloor$. La elección de los pasos buenos se hizo con $R$ solo. No se garantiza que $t=1$ sea bueno en (25).

### 6.2. Listas mucho mayores si las fases se eligen primero

Hay otra escala cuando $P,Q,E$ se fijan antes del paso $t$. Para cualquier $\xi>0$ fijo y $1\le m\le n^{0{,}8924-\xi}$, casi todos los pasos invertibles dan, bajo $w\to0$, al menos $(1-o(1))m$ valores propios $\gg_h1/\rho_R$ de $\mathcal D_{\Lambda_t}(1_{I\setminus Z}W)$, uniformemente en $S,Z,L$ elegidos después. Aquí se descarta solo $Z$ y se toma $B_0=\varnothing$.

En efecto, por la prueba del §2 con $b=1$, sin retirar sitios y usando solo las comparaciones de $g$ y $G$, el conjunto
$$
 F_*=\{ g\ge\delta/(2\rho_R),\ \ell g/2\le\Psi\le 2K g\}
$$
tiene $\mathbb E1_{F_*}g^2\gg_h1$ para $\gamma=h/4$. Puedo suponer $0<\xi<1/10$ disminuyéndolo si hace falta. Por (16) con $v=a'$, $\sigma=0{,}0538+\xi/4$ y (4), se cumple $\mathbb E g^2 1_{\{g>n^\sigma\}}=o(1)$. En detalle, donde $D_A/s_A<g/2$ sobre $H$ se paga el cuadrado de la diferencia y en el resto se usa (16). Pongo $f=g^2 1_{F_*\cap\{g\le n^\sigma\}}$, de media $\gg_h1$ y $\mathbb E f^2\ll n^{2\sigma}$.

Para $t$ uniforme entre todos los residuos, el átomo máximo de $jt$ pesa $(j,n)/n$. Parseval y $\sum_{1\le j<m}(j,n)\le m\tau(n)$, con $\tau$ el número de divisores, dan para las unidades
$$
 \mathbf E_{t\ {\rm unidad}}\sum_{1\le |j|<m}
          |\widehat f(jt/n)|^2
       \ll (\log n)\frac{m\tau(n)}n\,\mathbb E f^2=o(1).
$$
La suma de los máximos comunes divisores se acota sumando $d$ por cada divisor común $d$. Para ver $\tau(n)=n^{o(1)}$, dado $\rho>0$ se usa $e+1\le p^{\rho e}$ para $p\ge2^{1/\rho}$ y para cada primo restante se absorbe un factor constante dependiente de $p,\rho$. El exponente en la cota es a lo sumo $-\xi/2+o(1)$. Por Markov la matriz de $f$ difiere de su media por la identidad en $o(\sqrt m)$ de Frobenius para casi todos los pasos. Salvo $o(m)$ valores propios, todos son entonces al menos $\mathbb E f/2$.

Para cualquier $S,Z$ la parte de $f$ en $Z$ o en $\{D_S<s_Sg/4\}$ tiene media $o(1)$ por (4), (6). Su matriz positiva tiene traza $o(m)$, así que en un subespacio de codimensión $o(m)$ su forma es a lo sumo $\mathbb E f/4$ en vectores unitarios. Intersecto ese espacio con el anterior. Fuera de la parte retirada se tiene $W\gg_h f/\rho_R$ en el soporte de $f$, lo que concluye por el principio variacional. La elección de los pasos usa $R,P,Q,E$ y $\rho_R$, sin requerir las clases de $A,C$ ni el valor de $w$.

## 7. Por qué el mínimo de la lista consecutiva da un falso ensayo

Vuelvo a $\Lambda=(0,\dots,m_2-1)$ y escribo $m=m_2$. Sin hipótesis sobre $w$, para cualquier tabla auténtica y $L$ admitido, existe un solo $Z$ con (2) para $C_0=1$, independiente de las elecciones de las partes, tal que para todo $A_*>0$ fijo y $n$ suficientemente grande
$$
 \lambda_{m-k+1}(\mathcal D_\Lambda(1_{I\setminus Z}W))\le n^{-A_*},
 \qquad k\asymp m/M .
 \tag{26}
$$
La misma desigualdad vale para cualquier retirada adicional. La construcción funciona también si se fija otro $C_0>0$, aumentando una constante.

Pongo $b_0=\lceil20M\rceil$, $k=\lfloor m/(2b_0)\rfloor$ y
$$
 Z=\{x\in I: |x-x_c|\le3n/b_0\}.
$$
Se tiene $M\to\infty$, $m/M\to\infty$ y $Z\subseteq J$ eventualmente. Cada clase de $S$ en el intervalo cuesta a lo sumo su longitud dividida por el primo más uno. Por tanto
$$
 \frac M n\sum_Z D_S
 \le M(6/b_0+1/n)s_S+M|S|/n<1
$$
eventualmente, incluso para $S=R$. Para otro $C_0$ fijo positivo se sustituye 20 por una constante suficientemente grande.

Escribo $d_0=\lfloor n^{0{,}2}\rfloor$ y tomo un entero fijo $u\ge1$. En el ciclo de tamaño $n$ defino el núcleo
$$
 K_u(y)=\left|\frac1{d_0}\sum_{l=0}^{d_0-1}e(ly/n)\right|^{2u}
$$
y lo divido por su suma para tener una probabilidad $\pi_u$. Para distancia circular $|y|_n\le n/(6d_0)$ cada sumando tiene parte real al menos $1/2$. Así la suma es $\gg_u n/d_0$. La serie geométrica da $K_u(y)\le(n/(2d_0|y|_n))^{2u}$ fuera de cero. Sumando la cola de la potencia resulta
$$
 \sum_{|y|_n\ge n/b_0}\pi_u(y)\le C_u(b_0/d_0)^{2u-1}
$$
entendiendo $C_u$ como una constante de cota. Sea $q$ la convolución por suma de $\pi_u$ y el indicador del arco de radio $2n/b_0$ centrado en $x_c$. Tiene frecuencias de módulo $\le u(d_0-1)$. En el arco de radio $n/b_0$ vale $1-o(1)$ y fuera de $Z$ tiene módulo $\ll_u(b_0/d_0)^{2u-1}$.

Para cualquier $\sum_{j=0}^{k-1}|c_j|^2=1$ considero
$$
 P(x)=e(ud_0x/n) q(x)
          \sum_{j=0}^{k-1} c_j e(jb_0(x-x_c)/n).
$$
Todas sus frecuencias están en $\Lambda$, pues $2ud_0+kb_0<m$ eventualmente. Además $\mathbb E|P|^2\gg1/b_0$ uniformemente. Para verlo tomo $x_c\le x\le x_c+n/b_0$ y uso la suma de Riemann de $|\sum_{j<k} c_j e(jt)|^2$ en $[0,1]$ con paso $b_0/n$. La integral es 1, el supremo es $\le k$ y la derivada está acotada por $4\pi k^2$ por Cauchy. El error, incluido el último trozo, es $O(k^2b_0/n)=o(1)$. Esto prueba también la inyectividad de la aplicación de los $c_j$ en los polinomios de la lista.

Fuera de $Z$ se tiene $|P|^2\ll_u k(b_0/d_0)^{4u-2}$. La media del peso satisface $\mathbb E W\ll n^{r_1}$ por $D_S\le |R|$ y (5) en su primera igualdad, incondicional. Por lo tanto en este espacio de dimensión $k$ el cociente de Rayleigh es
$$
 \frac{\mathbb E1_{I\setminus Z}W|P|^2}{\mathbb E|P|^2}
       \ll_u m n^{r_1}(b_0/d_0)^{4u-2}.
$$
Como $b_0/d_0=n^{-0{,}09+o(1)}$, se elige $u$ fijo en función de $A_*$ y se obtiene (26). La elección del intervalo $Z$ no depende de $u$. Así un ensayo que pidiera solo hallar una dirección de coste acotado en toda la lista de (46) ya se satisface para cada tabla, antes de examinar sus clases. Deducir de ese ensayo la mejora de $1/e$ requeriría resolver la cuestión de la pérdida. (26) no proporciona una tabla con $w\to0$ y por ello tampoco refuta por sí misma una implicación que parta de tal hipótesis. El número de direcciones aquí destruidas es $o(m)$.

## 8. Deducción sobre el corte, alcance y siguiente ensayo

Para cada tabla auténtica de $R$, en el subespacio del §3.2, en la sublista del §3.3 o en la lista del §5 con $m=m_2$, bastaría encontrar **una** elección admisible de $P,Q,S,E,L,Z,B_0$ y **un** vector unitario $z$ con
$$
 \mathbb E1_Y |P_z|^2 W=O(1)
 \quad\text{o incluso}\quad
 \mathbb E1_Y |P_z|^2 g^2\le\gamma^2/32,\qquad \gamma=h/4 .
 \tag{27}
$$
Los $h>0,C_0$ y la cota implícita han de ser fijos. También basta en la primera alternativa $\rho_R\mathbb E1_Y |P_z|^2 W\le h\ell^2\delta\gamma^2/16$. La segunda alternativa usa solo una restricción por signo y por razones de amplitudes de la medida de parejas. En las listas completas de frecuencias distintas, la forma sin $1_Y$ para $g^2$ tiene traza normalizada $1+o(1)$ en toda tabla por (4). Se permite escoger $E=A$ y tres partes fijas disjuntas de $R$ si se consigue el control con ellas. La hipótesis de (27) se necesita solo en tablas con $\mathbb E(D_R-1)_+$ suficientemente pequeño. Con las familias fijas del §3.4 basta hallar un testigo de (27) en al menos un cuarto de los espacios para cada tabla. Se permite una elección de las partes y recortes distinta en cada testigo. El número de testigos pedido queda acotado independientemente de $n$. Análogamente basta una cota superior uniforme en (13), incluso en la lista original. En particular una cota en el índice $\lfloor m_2/2000\rfloor$ para $E=A$ en (46) daría tal control en el índice $\lfloor m_2/30\rfloor+1$ por monotonía, aun antes de restringir a $Y$. Los §§3.2–3.3 usan las columnas de (46) y permiten la elección final de una sola dirección en el espacio señalado. El paso a (24) cambia la lista para usar la dimensión completa.

Cualquiera de las cotas superiores indicadas excluiría una sucesión con $w\to0$ por (9), (13), (13a) o (24). El mínimo del exceso normalizado de las tres franjas tendría entonces límite inferior $c_*>0$. Elijo $0<\delta_*<c_*$. Con corte $\exp(-1-\delta_*)$ todas las franjas quedan disponibles porque $a>1/e$. La masa de los primos disponibles hasta $n$ es $1+\delta_*+o(1)$ y el redondeo de una clase por primo añade a lo sumo $\pi(n)=o(n)$ incidencias. Si se omiten clases se puede completar la tabla antes de acotar la unión. El exceso no disminuye al añadir clases. Hay pues al menos $(c_*-\delta_*+o(1))n$ huecos, y aumentar el corte solo reduce las opciones. Esto daría $\limsup\varepsilon_n\le \exp(-1-\delta_*)<1/e$. **No se ha probado la premisa.**

**Primer obstáculo y alcance sin extensión.** Hay una implicación adicional para distinguir la información nueva de la que ya aporta el producto de B-290. Considero solo tablas de $R$ tales que $\mathbb E(D_R-1)_+\to0$, sin elegir ninguna clase en $A,C$. En todas las elecciones posteriores que satisfacen
$$
                     \mathbb E g\Psi\ge 2\gamma,\qquad \gamma=h/4 ,
 \tag{28}
$$
valen tanto (13a) como (24) en sus respectivos espacios y listas. En efecto (3)–(4) con $D_R$ solo dan las comparaciones de $g,G,1_{\{D_R\ge2\}}D_S/s_S$ necesarias para (6) y (9), y $\rho_R\to0$. La segunda prueba de §3.1 da la comparación con $G_\sharp$ sin hipótesis adicional. Los §§3.2–3.4 y 4–5 se basan en cotas incondicionales para seleccionar los espacios. En §3.1 basta ahora la cota $2\gamma-\sqrt{s_E}\,\gamma+o(1)>\gamma$ y en §6 basta $2\gamma+o(1)>\gamma$. Esto prueba la afirmación. Por tanto, en ese régimen (27) obligaría a fallar (28) en las propias partes elegidas. Lo nuevo es el control simultáneo en cada dirección de un espacio fijado antes de las partes y las retiradas. No se ha probado que refutarlo resulte más fácil que atacar directamente el escalar de (5). El argumento no da cancelación de los productos de etiquetas distintas identificados en el §1.

**Prueba de centros.** En tablas de centro único en $I$, fuera del centro hay a lo sumo dos aciertos de $R$ por $3r_0>1$. Si el centro pertenece a $J$ se retira con coste $M|R|=o(n)$ y si no pertenece ya queda fuera de (7). Tomar la dirección de una sola frecuencia en las listas de §§3.3 o 5 y usar (5) para $\Psi^2$ da el coste acotado de (27). En la compresión del §3.2 también basta cualquier dirección, por (13c). Lo mismo vale para un número acotado de centros. Si todos salvo un conjunto de masa $o(1)$ de los primos de $R$ se reparten entre esos centros se pueden elegir $P,Q,S$ evitando el conjunto excepcional. Para un número creciente de centros esta cota se degrada con su número.

**Primer ensayo de continuación.** En la lista original, tomo $E=A$ y tres partes de $R$ de masas fijas. Para cada elección formo $Y$ de (7) con $L=1$, $Z=J\cap\{D_S>M\}$ y $B_0=\varnothing$, pues $M\sum_ZD_S\le\sum_I D_S^2=O(n)$ por parejas. En una partición en $m_2$ intervalos de longitudes casi iguales retiro los $\lfloor m_2/60\rfloor$ de mayor masa $1_Yg^2$ y permito además proyectar fuera $\lfloor m_2/60\rfloor$ direcciones. La longitud total retirada dividida por $n$ es $\le1/60+m_2/n$. Se cumple (12) para algún $\gamma>0$ fijo por $1/30<\sqrt{s_{A,0}/2}$, usando en (7) precisamente ese $\gamma$. El objetivo concreto es acotar la traza dividida por $m_2$ restante para el peso $1_Yg^2$ por $\gamma^2/32$, para una elección de las partes por tabla. Por (9) con $b=(1-1_B)(1-b_\Pi)$ eso ya bastaría. Se trata de detectar dónde la señal de fases no alcanza una proporción positiva de $g$ en la medida **acotada** de parejas. Una simple estimación del máximo de $D_S|\Psi|^2$, la cancelación en una sola etiqueta o la localización en $o(m_2)$ direcciones de (26) no deciden este ensayo.

## 9. Fuentes, controles y relevo

**Procedencia.** La ficha B-297 y el relevo de B-290 fijan la pregunta sobre (46)–(48). Coinciden las ocho huellas de fuente de la ficha en la copia de reserva. He leído los informes de B-290, B-286 y B-283, y los alcances de B-279, B-275, B-282 y B-277. En B-290, pendiente de revisión independiente en esta copia, uso la señal de los §§1–2 y las fases del §8. La distinción del §7 entre clases reales y señales artificiales importa en (5). Aquí reconstruyo las cuentas necesarias y no uso como premisa ningún contraejemplo de filas modificadas. El ingrediente de cola es el resultado finito B-253 (1), leído en el informe y su alcance, con los §§1–3 de su lectura independiente. No uso el anexo de esta. Las consultas adicionales de los informes de B-273, B-275 y B-266 fueron parciales, de contexto. No se requieren sus resultados como premisas. En `main` local `620def3547c4e104c3d7c8c4bffdf6a8f6eb99fe`, versiones 110/13/224, comprobé que la ficha, la asignación y las fuentes de la ficha conservaban el contenido usado aquí. No se ha cambiado la base de trabajo.

**Comprobación de autor.** En Linux x86-64, Python 3.12.14, ejecuté para cada ruta Python de la lista inferior las cuatro órdenes, con límite de 8 segundos por invocación y `RLIMIT_AS` de 2 000 000 000 bytes. En todas, salida normal iniciada por `CONTROL_OK` y código 0, control negativo iniciado por `VIOLATION:` y código 10. En cada pareja de modos la salida fue idéntica con y sin optimización y la salida de error estuvo vacía.

```sh
python3 "$ruta"
python3 "$ruta" --self-test
python3 -O "$ruta"
python3 -O "$ruta" --self-test
```

El verificador propio usa enteros, fracciones y el anillo de las raíces sextas. En la ejecución de los cuatro modos sobre los bytes indicados tardó respectivamente 0,361, 0,074, 0,393 y 0,156 segundos. El máximo de memoria residente de esos hijos fue 23 232 KiB. No usa números de coma flotante para ninguna decisión.

* Se comprueban los márgenes de los exponentes, el umbral de retirada, las constantes de (8), (13b), (13f) y la cota $a>1/e$ mediante una suma parcial de la exponencial. Se prueban las cuatro fases y el empate en clases de 5 y 7 examinadas módulo 3. En los 2485 intervalos de la segunda serie se obtienen respectivamente 828, 607, 420 y 630 elecciones en el orden de (1).
* En el ciclo de tamaño 6 se contrastan por enumeración la traza cuarta centrada sobre tres etiquetas y su sistema dual de congruencias. Con Fourier sin normalizar la suma de trazas es 1 827 360, con 66 ciclos de rango uno y 564 de rango dos. Se comprueba aparte el soporte afín en grupos de dos a cuatro parejas sobre seis etiquetas, con 45 y 15 casos de igualdad para rangos uno y dos. La potencia doce y las estimaciones asintóticas se justifican en la prueba escrita.
* Se comprueban (13d), la identidad de segundo momento antes de (20), 216 comparaciones del signo y los bloques de (23), 102 642 diferencias ordenadas de las sublistas de Sidon y la media al elegir partes en los casos pequeños. Para (13d) se reproducen los momentos complejos de orden cuatro con una mezcla de fases sextas planas y vectores coordenados. Se contrastan asimismo la transformada del triángulo de (21) y las multiplicidades de diferencias del multiplicador de §3.4.
* En el control negativo se sustituye el límite $2/n$ por $1/n$ para los átomos en el paso de rango uno del §4. La diferencia de dos lazos en módulo par distingue las afirmaciones. La salida exacta es `VIOLATION: segundo momento, parejas (0, 0) (1, 1) módulo 6 suma 1296 cota 864`. Las huellas de la salida positiva y la negativa, incluido el salto de línea, son `ce869ccc685504045507300a9b3e6ccceea83e4dd70be5cabd426345a5706b3d` y `a326411522c0cf92d875b6237793b57f3e07d6cc61543918da3343cbd5217599`.

Controles de entrega desde la raíz de la copia, todos con código 0.

```sh
git diff --check
python3 tools/check_public.py
python3 tools/verification/packet_gate.py check --packet-dir research/packets/crestas_filas --allow-no-receipt --strict-warnings
```

El primero no indicó incidencias. Comprobé también los dos ficheros nuevos contra espacios finales y líneas vacías al final. El control local dio `Control local OK` y la compuerta `RESULT: PASS (0 error(s), 0 warning(s))` en la inspección estática del verificador, sin recibo ni manifiesto de constantes. Son comprobaciones finitas de autor. La prueba escrita, la elección aleatoria de espacios y la deducción condicional sobre el corte requieren lectura independiente. No hay cambios en Lean ni ejecución de Lean en este paquete.

**SHA-256 de las fuentes y verificadores.** Las rutas se toman desde la raíz de la copia.

```text
2dd257c92498826989efdf4559c9668b670f3278cb078ab74de8011dd2a8c8ae  AGENTS.md
eac88c06f9ac4b227fab1d6b950d2f2dfb14af619fd30d8c8e989ff337be67ed  autoresearch.md
dfefc8f5daad1c91e8c29ed78535d1032e1dc96ebe6024f30eb7f3a84c119d2c  docs/research/agent-procedure.md
947814f98ff658dafb08779cdb8d1df09a12c284e26f0bd2a583c8fe6b4b2d19  docs/STATE.md
293d15c91a3b22d8ea18ce5a62ed7fde0cc1c1636cd78cd4dff37d36676199c0  docs/research/priority-state.json
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
433a7763065af60c88809b8160f45ee3129e9d64d083038ced29530cf7a8861b  research/packets/corte_singular/informe.md
fa7d324835c5c89586995b8dbdcc66cc2d918e0123e03bb34acbb3f493a2aa17  research/packets/traza_filas/informe.md
81055550e0a2081b684af57fb623d491d8c6c6220515a67141aedb24eb804b92  research/packets/filas_recortadas/informe.md
3f0942e52353f1958ea71a02968033673fa831ffcc8e2f9bb7714a10956b0f2c  research/packets/operador_suave/alcance.md
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
39eb1f47ed4c9af715860373cc9e851c885d5aa3fb303eea83329647c262b1a9  research/packets/producto_analitico/alcance.md
9233ee33e5a86c7e9ec285f13f38442cc5487428afb3c1914266641936985fb1  research/packets/cuadrado_uniforme/alcance.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f  research/packets/copias_filas/alcance.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
cca08c0fc65dd11fc288619f20ce4701558764f8eae26e974c5322ed51259553  research/packets/ondas_exactas/informe.md
f1154041c9fb0fe99ef83c8008ada28a1f07c9f5c26b39122228544ef7a89121  research/packets/operador_filas/informe.md
265949704596abd876b60af4a6d949b20966084c272f519d66bf15ef5c54ee69  research/packets/corte_singular/verificar.py
0c567c3e80070df02914a3e2e3f82418900d8d7c2546db8e143113370a9afe2b  research/packets/traza_filas/verificar.py
188e5046b7ef7f5e8675ea380ae43dba00a1cf56c3de7cab85601ccb994ae9e0  research/packets/filas_recortadas/verificar.py
eb172ecd24f4f71fb24eca11b03a08e01d578729b0a9ecd40e510f4d7ae451a7  research/packets/operador_suave/verificar.py
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
309ece940730ab5c7bb6665d6fd00b347c08a9679ec9cd8d2d8cafccd3157b0d  research/packets/producto_analitico/verificar.py
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4  research/packets/copias_filas/verificar.py
a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48  research/reviews/lectura_copias/control.py
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
1ad56da9018b9b67d90b7c08ca5fd7be23b8a0eb5d75df7720d209396e3bfda1  research/packets/operador_filas/verificar.py
6fa49c5046b7da7156412ec384b1ebbe760a1522b3d16c628625e65ede91e907  research/packets/crestas_filas/verificar.py
```
