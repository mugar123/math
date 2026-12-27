# B-155 · Sustitución de parejas con un tercer impacto primo o doble de primo

Codex, productor `mascaras_mixtas`, 26 de diciembre de 2026. Relevo para revisión. La pregunta de la [ficha B-155](../../../docs/research/priority-state.json) es si una parte de las parejas de [B-151, §§2–3](../dosintrusos/informe.md) puede tocar además $c\ell$ sin variar, a primer orden en norma $\ell^1$, sus grados en los dos lisos y el primo de la clase. El ensayo consiste en fijar los residuos de los dos primos potenciales y contrastar **cada** proyección con [C-13, §§1–5](../aristasmixtas/informe.md). Una discrepancia de masa positiva al fijar $x\bmod 4$ o una clase módulo tres refutaría la regla. El objetivo es obtener las cuatro marginales antes de elegir las clases.

**Resultado escrito.** Bajo las entradas analíticas de C-13 con [sus precisiones](../aristasmixtas/alcance.md), se puede sustituir una fracción asintótica $1/(3c)$ de la masa de cada región admisible de integral positiva. El nuevo multiplicador es $\Lambda'(\ell)/3$ por el producto local de C-13. El coeficiente geométrico del grado de $\ell$ es un tercio de la integral en el paso de la clase, para ambos valores de $c$.

## 1. Regla y enunciado cuantificado

Fijar $\kappa>0$, $c\in\{1,2\}$, $L=\log n$, $Q=n/L$, $U=\rho^{-1}(\kappa/L)$ en la rama decreciente de Dickman, $Y=n^{1/U}$ y $w=L^{512}$. Para todo entero $j$ poner
$$
 S(j)=\frac L\kappa 1_{\{j\ne0,\ |j|\text{ es }Y\text{-liso}\}},
 \qquad \Lambda'(j)=1_{\{j\text{ primo positivo}\}}\log j ,
$$
con valor cero de $\Lambda'$ fuera de los primos positivos. Usamos el intervalo centrado de B-151, $J=[1-\lfloor n/2\rfloor,n-\lfloor n/2\rfloor]\cap\mathbb Z$. Sean $(X,Z)$ coordenadas continuas, $d=Z-X$ y $t=(2Z-X)/c$. Sea $W\ge0$ una función de Borel acotada, integrable en el sentido de Riemann, de soporte compacto en
$$
 -1/2<X<Z<1/2,\qquad XZ\ne0,\qquad 1/4<d<1/2,\qquad 1/6<t<1/4.       \tag{1}
$$
Todos estos datos son fijos antes de $n\to\infty$. Se permiten escalones rectangulares, recortes poligonales y núcleos continuos. Las secciones se integran en el sentido de Lebesgue.

Para $x,z\in J$ escribir $p=z-x$, $y=2z-x=z+p$. La clase de $x$ módulo $p$ toca a los tres puntos cuando $p$ es primo y los pesos siguientes son positivos. En efecto (1) garantiza $y\in J$ para $n$ grande, incluso para $c=2$. Definir
$$
 a(x,z)=W(x/n,z/n) S(x)S(z)\Lambda'(p)/L,\qquad
 M_c=1_{\{c\mid y,\ (y/c,6)=1\}}.
$$
En el soporte de $a$, $p>3$ para todo $n$ grande. En ambos casos se pide $3\nmid y$. Para $c=1$ se pide además $x$ impar, y para $c=2$ se pide $4\mid x$, pues $y=x+2p$. Es una condición fija módulo 12. Definir, con $r$ primo en el producto,
$$
 \mathcal C(x,z)=
 \prod_{5\le r\le w}
 \frac{(r-1)(r-2)}{r(r-3)}
 \left(1-\frac{1_{r\mid x}}{r-2}\right)
 \left(1-\frac{1_{r\mid z}}{r-2}\right).
$$
Las dos partes que se comparan son
$$
 a_0=M_c a,\qquad a_1=M_c a\,\frac{\Lambda'(\ell)}3\,\mathcal C(x,z),
 \qquad \ell=y/c.                                                       \tag{2}
$$
Se pone $a_1=0$ si $M_c=0$ sin evaluar $\ell$. El nuevo peso total es $a-a_0+a_1$. Si $W$ está dominado por otro núcleo $W_*$, basta restar $a_0$ y sumar $a_1$ en el peso de $W_*$. Las constantes ordinarias del producto son $1+2/(r(r-3))$ y cada penalización está en $[0,1]$. El multiplicador de la parte cambiada es $O(L)$ y $a_1=O_{\kappa,W}(L^3)$.

Para cada papel $v$ sea $D_v^i(j)$ la suma de $a_i$ en las parejas con $v=j$. Con $\tau=\iint W$ poner
$$
 A_x(X)=\int W(X,Z)\,dZ,\qquad A_z(Z)=\int W(X,Z)\,dX,
$$
$$
 P(d)=\int W(X,X+d)\,dX,\qquad
 H_c(t)=\int W(ct-2d,ct-d)\,dd .
$$
Escribir $k(j)=1+1_{3\mid j}$, $e_1(j)=1_{j\text{ impar}}$, $e_2(j)=1_{4\mid j}$ y $g_c(j)=1_{j\equiv c+1\bmod 2}$. Los términos principales son
$$
\begin{aligned}
 T_x(j)&=\frac{n S(j)}L\,\frac{e_c(j) k(j)}2\, A_x(j/n),\\
 T_z(j)&=\frac{n S(j)}L\,\frac{g_c(j) k(j)}{2c}\, A_z(j/n),\\
 T_p(j)&=\frac{n\Lambda'(j)}L\,\frac{P(j/n)}{3c},\\
 T_\ell(j)&=\frac{n\Lambda'(j)}L\,\frac{H_c(j/n)}3 .
\end{aligned}                                                          \tag{3}
$$
Se tiene
$$
 \sum_{i=0}^1\sum_{v\in\{x,z,p\}}\sum_j |D_v^i(j)-T_v(j)|
 +\sum_j|D_\ell^1(j)-T_\ell(j)|=o(nQ),
 \qquad \sum_{x,z}a_i(x,z)=\left(\frac{\tau}{3c}+o(1)\right)nQ
 \quad(i=0,1).                                                         \tag{4}
$$
La masa de $a$ es $(\tau+o(1))nQ$ por B-151. Por la desigualdad triangular, (4) conserva las tres marginales al hacer el cambio, también si se suman los dos papeles de posición. Reflejar mediante $(x,z)\mapsto(-z,-x)$ intercambia esos papeles y toca $-c\ell$ con el mismo paso positivo. Las posibles asimetrías de $J$ en sus extremos quedan fuera del soporte por (1).

## 2. La parte ordinaria con residuos fijos

Descomponer $M_c$ sobre el soporte de $a$ según $(p,\ell)\equiv(\alpha,\beta)\pmod 6$, con $\alpha,\beta\in\{1,5\}$. Se trata de cuatro pares, aun cuando $\ell$ sea compuesto. Cada par equivale exactamente a
$$
 x\equiv c\beta-2\alpha\pmod{6c},\qquad z\equiv c\beta-\alpha\pmod6.       \tag{5}
$$
En la vuelta se usa $6c\mid12$ al calcular $2z-x$. En particular, para $c=2$ fijar $x$ módulo seis perdería la condición $4\mid x$.

Para un par fijo, se omite en la siguiente tabla el factor $n B_v(j)/L$, con $B_v=S$ en posiciones y $B_v=\Lambda'$ en primos. Cada fila lleva el indicador de la clase de $j$ dada por (5) o por $\alpha,\beta$.

| Papel | Sección y coeficiente de $a_0$ | Sección y coeficiente de $a_1$ |
|---|---|---|
| $x$ | $A_x/2$ | $A_x/2$ |
| $z$ | $A_z/(2c)$ | $A_z/(2c)$ |
| $p$ | $P/(6c)$ | $P/(6c)$ |
| $\ell$ | sin condición de primalidad | $H_c/6$ |

Cada afirmación de grado se prueba contra una función arbitraria $f:\mathbb Z\to[-1,1]$ en **un** papel, con error $o(nQ)$ uniforme en ella. Se puede tomar al final el signo de cada diferencia para obtener (4).

Para la columna ordinaria, empezar por un rectángulo en $(X,Z)$. El [§3 de B-151](../dosintrusos/informe.md) y su [revisión, §3](../../reviews/dosintrusos/informe.md) dan
$\|\widehat{(S-1)1_I}\|_4\ll n^{3/4}L^{-1+o(1)}$ en intervalos fijos escalados por $n$ y separados de cero, en ambos signos. En los otros dos factores acotados por $S,1,\Lambda'$ las normas dos y cuatro son $O((nL)^{1/2})$ y $O(n^{3/4}L^{1/4})$, aun con la máscara. Expandir las condiciones (5) en fases lineales fijas solo traslada frecuencias. Por ortogonalidad en $x+p=z$ y Hölder con exponentes $4,2,4$, sustituir un liso sin máscara por uno cuesta $O(n^2 L^{-1/4+o(1)})$ antes del divisor $L$. Estas sustituciones se estiman en la suma contra la máscara sobre todas las parejas. Solo para evaluar el término ya sustituido se cuenta por separado en cada fibra.

* Fijado $x$, sustituir $S(z)$ y sumar $\Lambda'(p)$ en una clase reducida módulo 6. El teorema de los números primos en esa clase da $nA_x/2+o(n)$ para el rectángulo de peso uno.
* Fijado $z$, sustituir $S(x)$. Ahora la clase de $p$ es reducida módulo $6c$, por lo que aparece $1/\varphi(6c)=1/(2c)$. En particular el módulo es 12 para $c=2$. En ambas sumas los errores son uniformes en el intervalo trasladado por diferencia de prefijos y se suman contra una masa $O(n)$.
* Fijado $p\equiv\alpha\bmod6$, sustituir ambos lisos. La sección en $x$ queda en una sola clase módulo $6c$ y la condición en $z$ se cumple automáticamente. El número de enteros es $nP(p/n)/(6c)+O(1)$.

## 3. La parte mixta y el índice dos

En las nuevas coordenadas primas $(b,q)$ definir $h=q-b$, $u=2b-q$. Se tiene
$$
\begin{array}{c|c|c|c}
 c & (b,q) & (x,z) & |\det \partial(x,z)/\partial(b,q)|\\ \hline
 1 & (p,\ell) & (-u,h) & 1\\
 2 & (\ell,p) & (-2h,u) & 2 .
\end{array}                                                            \tag{6}
$$
El cambio es biyectivo sobre la subred $c\mid y$ con $p=z-x$. En $c=2$ se usa $S(-2h)=S(h)$ exactamente desde $Y\ge2$ y el indicador del residuo de $h$ módulo seis se convierte en el de $x$ módulo doce. Cada par de unidades de $b,q$ da $h$ par y $u$ impar. Se puede usar $h$ con signo, o reemplazarlo por $|h|$ y usar el signo de C-13. Para $c=1$ se tiene $h<0$, $u>0$ en (1). Para $c=2$ se tiene $h>0$ y, cerca de $t=1/5$ en el segmento de B-151, $u>0$. Si $u<0$ se refleja su intervalo en las estimaciones de lisos, como se detalla abajo.

Para $r\ge5$ la divisibilidad por $r$ de las formas lisas coincide en (6) con la de $h,u$ en algún orden. En unidades de $b,q$ las razones $q/b=1,2$ anulan, respectivamente, $h,u$ módulo $r$. Cada una tiene multiplicador $(r-1)/r$ y recibe masa $1/r$ bajo el modelo primo, con peso $r/(r-1)$ por unidad en cada primo. Las otras $r-3$ razones reciben en total $(r-2)/r$. La homotecia simultánea distribuye los valores no nulos uniformemente. Así al fijar un papel y omitir su propio peso primo si lo tiene, la media de los factores locales restantes, **incluida** la corrección del liso fijado, es uno. La factorización de (2) vale en todos los enteros, incluso durante la sustitución de los pesos primos.

Sea $V(b/n,q/n)=W(x/n,z/n)$ por (6). Para $\nu\in\{h,u,b,q\}$ escribir $V_\nu$ para la sección en una coordenada complementaria unimodular y $d_\nu=1$ para un liso, $3$ para un primo. El [§5 de C-13](../aristasmixtas/informe.md) se aplica a **cada par fijo** de residuos. Allí se multiplica el producto $S(h)S(u)\Lambda'(b)\Lambda'(q)\mathcal C$ por $36/3^2=4$ y se obtiene coeficiente $6/d_\nu$. En (2) el factor es $1/(3L)$. Por tanto la suma de $a_1 f(\nu)$ para el par fijado es
$$
 \frac{n}{2d_\nu L}\sum_{j\equiv \nu_0\bmod6}
 B_\nu(j)f(j)V_\nu(j/n)+o(nQ),                                         \tag{7}
$$
donde $\nu_0$ está determinado por el par. En $x=-2h$ se aplica (7) a $f(-2h)$, que sigue siendo una máscara arbitraria acotada.

La transformación de las secciones explica los cuatro coeficientes de la columna de $a_1$. Para $x$ fijo, la otra coordenada lisa recorre $z$ con paso de módulo uno en ambos casos. Para $z$ fijo recorre $x$ con paso de módulo $c$, de modo que aparece $A_z/c$. Para $p$ fijo, $X=ct-2d$ da $dX=c\,dt$ y la sección es $P/c$. Para $\ell$ fijo se integra en $d=p/n$ y la sección es $H_c$. No se añade otro factor de índice dos a (7).

Al sumar los cuatro pares, para $x$ permitido por $e_c$ o $z$ por $g_c$, la ecuación módulo tres tiene dos soluciones en unidades si la posición se anula y una en caso contrario. En efecto, al fijar $\alpha$ se determina $\beta$, y si la posición es no nula exactamente una de las dos elecciones da $\beta=0\bmod3$. Las condiciones de paridad de (5) ya están incorporadas en $e_c,g_c$. Para una unidad prima fijada hay dos elecciones de la otra unidad. Resulta (3). Sumando la marginal de $p$ con el teorema de los números primos e integrando $P$ se obtiene la masa en (4).

## 4. Aplicación de las estimaciones y de las correcciones de C-13

Se necesita (7) en una banda prima distinta de la construcción inicial de C-13, con coordenadas lisas de signo fijo por pieza. Reconstruyo la deducción para precisar qué cambia. No se usa la selección de primos de aquella construcción. En (1) las cuatro formas en valor absoluto están entre $\delta n$ y $n$ con $\delta>0$ fijo y los dos primos son positivos y distintos. En $(b,h)$ las formas son $b,q=b+h,h,u=b-h$, con determinantes por pares de módulo uno o dos. Empezar por rectángulos en $(b,h)$ de cierre admisible. En todos los encajes de este apartado se usa $0\le f\le1$ y se resta después por partes positivas y negativas.

**Primos.** Se conserva el factor de $\nu$. Para cada otro primo se usa el modelo
$$
 B_w(m)=\prod_{r\le w,\ r\ {\rm primo}}\left[(1-1/r)^{-1}1_{r\nmid m}\right].
$$
En [Teräväinen, arXiv 2610.03707v2](https://arxiv.org/abs/2610.03707v2), pp. 1–2, teorema 1.1, (1.3)–(1.5), tomar $k=3$, $\epsilon=1/10$ y dividir los intervalos positivos de primos en piezas fijas $(X_0,X_0+H]$ de $H\asymp X_0\asymp n$, $H\le X_0$. Se admite $X_0^{5/8+\epsilon}\le H$, $2\le w\le\exp((\log X_0)^{1/10})$ para $n$ grande. El error en $U^3$ normalizada vale $O(w^{-1/32}+\exp(-(\log X_0)^\eta))=O(L^{-16})$ para algún $\eta>0$. Para el posible cero excepcional con conductor $q_0\le w$, Siegel con exponente $1/1024$ da $1-\beta_0\gg L^{-1/2}$. La diferencia de modelos es $O(\log w\exp(-c_0\sqrt L))$ en la pieza por Mertens. Esta entrada es inefectiva.

Las seis fases de la restricción de residuo se cancelan en los cubos de enteros. Al pasar al grupo de orden primo $10n<N<20n$, las diferencias paralelas en el intervalo del primo se levantan sin ambigüedad y $\|1_I\|_{U^3(\mathbb Z)}^8\le |I|^4$. Las coordenadas $b,h$ tienen representantes determinados por sus intervalos, incluso con $h$ negativo, y las otras formas no dan vueltas modulares. Como en [ternas, §3](../../../concentracion/ronda3/ternas.md), tres aplicaciones de Cauchy–Schwarz por los núcleos de las otras formas dan error $O(n^2L^{-16}L^3)$ antes del divisor $L$, pues cada traslación induce un incremento uniforme en la forma distinguida. Las correcciones variables pertenecen a los lisos y el producto de constantes es acotado. Quitar potencias propias de $\Lambda$ cuesta $O(n^{3/2}L^5)$ por sus $O(\sqrt n L)$ valores y $O(n)$ parejas por valor. Así se hace el reemplazo **antes** de expandir la criba. Pasar luego a rectángulos en $(\nu,v)$ con $v=b$ si $\nu=h,u$ y $v=h$ si $\nu=b,q$. Los cambios son unimodulares.

**Lisos.** Para módulo $m\le L^D$ con $D$ fijo, $N_0=n/m$ y una clase $a\bmod m$, [C-13, §2](../aristasmixtas/informe.md) da para intervalos en el compacto positivo las dos cotas
$$
 \left|\sum_{j\in I,\ j\equiv a\bmod m}(S(j)-1)\right|
 \ll N_0L^{-1+o(1)},\qquad
 \left\|\sum_{a+mk\in I}(S(a+mk)-1)e(k\theta)\right\|_3
 \ll (N_0)^{2/3}L^{-1+o(1)} ,                                        \tag{8}
$$
con $e(v)=\exp(2\pi i v)$. La primera vale uniformemente para extremos trasladados en el compacto. En la segunda basta un intervalo fijo a escala $n$. La reflexión $j\mapsto-j$ permuta las clases y cambia el signo de la frecuencia, salvo una fase. Las mismas cotas sirven en el compacto negativo.

Para verificar el rango de (8), [Harper, arXiv 1408.1662v1](https://arxiv.org/abs/1408.1662v1), p. 12, (2.1) e Hildebrand, dan $U\sim\log L/\log\log L$, $1-\alpha=L^{-1+o(1)}$ y $L\Psi(x,Y)/(\kappa x)=1+O(L^{-1+o(1)})$ para $\delta n\le x\le n$. En el último paso $\log x/\log Y=U+O(U/L)$ y $|\rho'|\le \rho(U-2)=L^{-1+o(1)}$ en ese tramo por la ecuación de Dickman, como en la revisión de B-151. Se cumple $\exp((\log\log x)^{5/3+1/10})\le Y\le x^{1/100}$ para $n$ grande.

Tomar $B>D+10$, $R=L^{10(B+1)}$ y $A>B+10(B+1)+5$. Los dos resultados de arcos mayores de Harper, pp. 15–16, admiten $r,|x\theta'|\le R$ para la frecuencia reducida $a'/r+\theta'$. En efecto $r\le Y^{\min(c_2,1/4)}$ y $|x\theta'|\le\min(Y^{c_2},\exp(c_2(\log x)^{1/4}))$ con la constante positiva correspondiente. El primer resultado se aplica también con $Y=x$ para la suma completa. Su factor exponencial en el error es $\le1$. El segundo, usando que $2^{\omega(r)}$ y $r/\varphi(r)$ son $L^{o(1)}$ en ese rango, da para la discrepancia del prefijo la cota
$$
 \left|\sum_{1\le j\le x}(S(j)-1)e(j(a'/r+\theta'))\right|
 \ll \frac{nL^{-1+o(1)}}{r(1+|x\theta'|)}+nL^{-B}.
$$
Aquí el error de $L\Psi(x,Y)/(\kappa x)$ se multiplica por la suma geométrica, de tamaño $O(r)$ si $r>1$ y $O(x/(1+|x\theta'|))$ si $r=1$. Fuera de esos arcos se usa **la prueba** de la proposición 5, pp. 32–33. Con la aproximación de Dirichlet $r\le x^{0.55}$ y $|x\theta'|\ll x^{0.45}/r$, Fouvry–Tenenbaum, p. 5 de Harper, ahorra una potencia de $x$ para $r\ge x^{0.48}$. En otro caso $r^2Y^3(1+|x\theta'|)^2\ll x^{0.96+o(1)}\le x/4$. El teorema 1, p. 7, da el ahorro $R^{-0.45}L^{7/2}$ respecto de $\Psi(x,Y)$ por $r(1+|x\theta'|)>R$ y $-1/2+(3/2)(1-\alpha)\le-0.45$. La suma completa cuesta $O(n/R)$. Queda $O(nL^{-B})$.

Al promediar en las $m$ preimágenes de $\theta$ por multiplicación por $m$, hay a lo sumo $g$ centros de denominador $q'g$ sobre uno de denominador $q'$, para cada $g\mid m$ con $(m/g,q')=1$. El numerador se fija módulo $q'$. Los centros proyectados distintos distan al menos $R^{-2}>2mR/x$. A distancia $|\eta'|$ del centro proyectado las preimágenes de arco satisfacen $|\theta'|=|\eta'|/m$. Tras dividir por $m$ y sumar las cotas, la contribución principal queda
$$
 \ll \frac{N_0L^{-1+o(1)}}{q'(1+N_0|\eta'|)}
$$
en los arcos proyectados y cero fuera, absorbiendo el número de divisores de $m$ en $L^{o(1)}$. En frecuencia cero se obtiene la primera cota de (8). Esto justifica Parseval con norma cuadrática al cuadrado $O(N_0L)$ y permite integrar el cubo del resto con coste $O(nL^{-B}N_0L)$. El cubo del primer término cuesta $O((N_0)^2 L^{-3+o(1)})$ por la convergencia de $\sum_{q'}\varphi(q')/(q')^3$. Restar prefijos prueba (8). Es esencial tener **cualquier** $D$ fijo, pues [margen, (9)](../../../concentracion/ronda3/margen.md) en su formulación inicial solo llega a $4096$.

**Criba.** En el par de residuos se extrae $3^{2-1_{\nu\ {\rm primo}}}$ por los primos sustituidos en dos y tres. Para $5\le r\le w$ el resto es $C_r(\nu)(1-R_r(\nu,v))$, con $C_r$ formado por las normalizaciones de los primos sustituidos, la constante ordinaria y la penalización de $\nu$ si es liso. El factor $1-R_r$ es el producto de las exclusiones y penalizaciones de las otras formas. Si se fija una forma prima, su soporte solo contiene unidades módulo $r$ para $n$ grande. Por el cálculo local de §3 y los determinantes,
$$
 0\le R_r\le1,\qquad G_r(\nu)=\mathbb E_{v\bmod r} R_r=1-C_r(\nu)^{-1}
 \le3/r,\qquad \prod C_r(\nu)\ll(\log w)^2.
$$
Hay a lo sumo tres raíces posibles, aunque alguna coincida. Se conserva $\prod C_r$ en el factor de $\nu$ con coste $L^{o(1)}$.

En un monomio de módulo cuadrado libre $D_0$ de estos primos se fija $m=6D_0$. Por el teorema chino del resto hay a lo sumo $3^{\omega(D_0)}$ clases activas de $v$ para cada $\nu$, y el término principal en un intervalo $v/n\in I_v$ es
$(n|I_v|/6)\prod_{r\mid D_0}G_r(\nu)$.
Si $\nu=h,u$, el otro liso tiene pendiente de módulo uno en $b$ y se usa (8) en los intervalos trasladados, con error agregado $O(n^2D_0^{-1}L^{-1+o(1)})$ por la masa $O(nL^{o(1)})$ del factor conservado. Si $\nu=b,q$, las tres formas restantes para el promedio son $\nu,h,u$ con $u=\nu-h$ o $u=\nu-2h$. Para cada par de clases de $\nu,h$ queda fijada la clase de $u$, y se restringe $u$ a un intervalo fijo a escala $n$ que contenga su imagen en el rectángulo. Se sustituye primero $S(u)$ y luego $S(h)$ mediante (8), reteniendo la máscara de $\nu$. Para los otros factores la norma cúbica es $\ll(N_0)^{2/3}L^{1/3+o(1)}$ por Parseval, (8) y Brun–Titchmarsh. Hölder da coste $(N_0)^2 L^{-1/3+o(1)}$ por par. El coeficiente dos actúa por multiplicación sobre la frecuencia del círculo y preserva la medida de Haar. En ningún paso se invierte dos módulo $6D_0$. Sumando $O(D_0 3^{\omega(D_0)})$ pares de clases el error es $O(n^2 D_0^{-1}L^{-1/3+o(1)})$.

En los bloques $w^{2^{-j-1}}<r\le w^{2^{-j}}$ de [octavo, §4](../../../concentracion/ronda3/octavo.md), usar la truncación superior de Bonferroni de orden $k_j=2(K+j)$, restando como cota de pérdida el término de orden $k_j+1$ por las otras truncaciones superiores. El encaje vale para factores fraccionarios interpretando los $R_r$ como probabilidades de sucesos independientes auxiliares. Cada monomio cumple $D_0\le w^{4K+6}$. Fijar primero $K$ y después $D=512(4K+6)+1$ en (8). La suma de errores dividida por $n^2$ es
$$
 \ll L^{-1/3+o(1)} (1+\log\log w)\prod_{5\le r\le w}(1+1/r)=o(1).
$$
En los principales con $G_r$ la suma en cada bloque está acotada por una constante $C$ por Mertens, y el producto de $1-G_r$ en el bloque es $\ge c_*=\exp(-5C/2)$ pues $G_r\le3/5$. Al dividir por estos productos, equivalente a multiplicar por $\prod C_r$, el ancho del encaje queda $\le\exp(\sum a_j)\sum a_j$ con $a_j=c_*^{-1}C^{k_j+1}/(k_j+1)!$. Tiende a cero al crecer $K$, después de tomar el límite superior en $n$. El coeficiente final antes de $1/L$ es $3^{2-1_{\nu\ {\rm primo}}}/(3\cdot6)=1/(2d_\nu)$, como en (7).

**Encajes y erratas.** Cada transformación lineal invertible fija conserva la integrabilidad de Riemann. En cada plano de trabajo se encierra el núcleo entre sumas inferiores y superiores sobre rectángulos semiabiertos de malla fija con diferencia de integrales arbitrariamente pequeña. Sus soportes quedan dentro de los márgenes de (1) al tomar una malla suficientemente fina. Para la sustitución de primos se empieza en $(b,h)$, para la criba se encajan los paralelogramos en $(\nu,v)$ y para la parte ordinaria se trabaja en $(X,Z)$. El coste en los principales frente a $0\le f\le1$ queda dominado por la diferencia con $f=1$. Las secciones de los escalones son integrables en el sentido de Riemann y la suma normalizada converge a la integral correspondiente por (8) o el teorema de los números primos en clases fijas. El jacobiano es constante en cada cambio. Así los costes tienden a cero con el área ponderada de diferencia, también para las secciones de $W$ definidas en las fronteras. Se refina al final de los límites anteriores. El argumento cubre asimismo la extensión del cálculo de masa de B-151 a este $W$.

La identidad de media local uno de la línea 55 de [innovación](../../../concentracion/ronda3/innovacion.md) se usa solo desde cinco. La omisión original de su línea 103, corregida en el [alcance de C-13](../aristasmixtas/alcance.md), también importa aquí. Fijado el paso primo ordinario quedan **dos** lisos, que se sustituyeron en §2. El [dictamen sobre C-13](../../reviews/densidades/informe.md) exige además los márgenes fijos, el control de progresiones para cada potencia fija y los encajes positivos, incorporados arriba.

## 5. Densidad en la cuarta marginal y prueba de frontera

El jacobiano de $(t,d)\mapsto(ct-2d,ct-d)$ tiene módulo $c$. La proyección de $W\,dX\,dZ$ en $t$ tiene densidad $cH_c(t)$, y la de la parte cambiada, por (3), tiene densidad $H_c(t)/3$. En particular $\int H_c/3=\tau/(3c)$. Si se sustituye $\log \ell/L$ por uno en el grado de cada primo del soporte, el coste agregado es $O(n^2/L^2)$ por (1).

En el primer segmento de B-151, $X=s-1/2$, $Z=2s-1/4$, se tiene $ct=3s$ y $d=1/4+s$. Una medida $a_*(s)\,ds$ daría, tras multiplicarla por $1/(3c)$, densidad $a_*(ct/3)/9$ en $t$. Para realizar este cálculo en una región de área positiva, tomar por ejemplo
$$
 T=[99/500,101/500),\qquad
 W(ct-2d,ct-d)=\frac{1_T(t)a_*(ct/3)}3\,
 K(d-1/4-ct/3),                                                        \tag{9}
$$
con $a_*,K$ no negativos, acotados, de Borel e integrables en el sentido de Riemann, $\int K=1$ y $K$ soportado en $[-1/1000,1/1000]$. Resulta exactamente $H_c(t)/3=1_T(t)a_*(ct/3)/9$. En efecto, escribiendo $v=d-1/4-ct/3$ se obtiene
$$
 X=ct/3-1/2-2v,\quad Z=2ct/3-1/4-v,\quad X-d=-3/4-3v,\quad
 ct+d=1/4+4ct/3+v.
$$
Los extremos de $T$ y de $v$ dan (1) con margen, $Z<0$ para $c=1$, $Z>0$ para $c=2$, $X-d<-1/2$ y $ct+d>1/2$. En estas piezas la clase toca exactamente los tres puntos de $J$ para todo $n$ grande. Una meseta común de $a_*$ iguala los cuatro perfiles incluyendo los reflejados. La aplicación discreta usa el núcleo fijo, sin pasar a una medida singular en la estimación de (4).

**Obstrucciones si $\tau>0$.** Para $c=2$, si se exige solo $2\mid x$ y $3\nmid y$, la subclase $x\equiv2\bmod4$ cumple $\ell=p+x/2$ par. Su masa mixta es cero para $n$ grande. Para cada $p$ se admite una clase de $x$ módulo cuatro y dos módulo tres, luego la pérdida en esa sola máscara de $x$ es $(\tau/6+o(1))nQ$ por el §2.

En ambos casos, mantener el corte en dos y omitir el de tres también impide conservar los tres grados, incluso con otros pesos sobre las parejas mixtas. Para $3\nmid p$ se cumple
$$
 1_{3\mid x}+1_{3\mid z}-1=-1_{3\mid y}.
$$
En efecto $x,z,y$ recorren tres clases distintas. El miembro izquierdo es una combinación de las tres marginales al asignar la constante $-1$ a la de $p$. Es cero en toda pareja mixta porque $3\nmid c\ell$. En las ordinarias con solo el corte en dos, la subclase $3\mid y$ tiene masa $(\tau/(6c)+o(1))nQ$ por el recuento en $x$ del §2. Así la suma de las tres discrepancias absolutas tendría al menos esa magnitud.

## 6. Fuentes, controles y siguiente paso

Base de la reserva `660675a7a81509813710835e91a873b49b395630`, copia `6cb51f57cb2bacf08232d0f2966d36659b35b5f0`, estado, prioridad y catálogo `5/3/9`. Solo cambió el catálogo entre ambas. Cotejé también `main` en `1697c7ee01ce9d52a116fe3596e414b355a670b4`, versiones `5/3/10`, y en `9fd97321912178780c7f739442f467b7422a1d61`, versiones `6/3/10`. Contrasté la ficha y reserva B-155 y las fuentes utilizadas, sin diferencias. No hay remoto configurado. Leí íntegramente los dos informes, sus precisiones y ambos dictámenes, con las siguientes huellas SHA-256 bajo `research/`.

| Fichero | SHA-256 |
|---|---|
| `packets/dosintrusos/informe.md` | `dedbca273dd7cd474b4eed42ec112a8f9d12883a83ec4818964d628085fe92de` |
| `packets/dosintrusos/alcance.md` | `e45d4a0b9664414021d66858cc6ae8275719d8252ac58977067eed6e8f0e1ff2` |
| `reviews/dosintrusos/informe.md` | `416408861e68c516f6f0af4cc17814deb20e30ef0a626c234eef773e58cc19a0` |
| `packets/aristasmixtas/informe.md` | `7473d973851e587c9aa8a74990989d114f9b8643773db30a76a907b5e6e0aaf1` |
| `packets/aristasmixtas/alcance.md` | `41a8a9c7ac44ca1937b760b6fc733a54c147b20450f4112a736fd4cf0919fccb` |
| `reviews/densidades/informe.md` | `c3e1f4e3df5cc18bf244c45a349fa7f801d8d2fe1beb39d533c7a4fc0ae8a67c` |

Cotejé los pasajes citados de las notas de la ronda 3 en esa revisión de Git y los enunciados indicados de los dos artículos en `/workspace/scratch/round3/review/`. Para `harper` y `tera`, `pdftotext -layout nombre.pdf - | cmp - nombre.txt` dio igualdad byte a byte. En el segundo PDF el extractor avisó de una discrepancia de tipo de fuente. Las huellas de los textos fueron `5ba6e80a4497a0ae9ce038096c140e19c873bcb0aa696bc956fbe356f0bdbd6d` y `8b771a714e4273c1de08f1092af80eaca4f04bf2a93ff94134f8b481cf0428f7`, respectivamente. La lectura de los artículos fue parcial. Se asumen los teoremas externos en las versiones citadas y los clásicos indicados. No se verificaron sus demostraciones.

Con Python 3.12.14 ejecuté desde la raíz de la copia
```sh
python3 -O -B research/packets/mascaras_mixtas/verificar.py
python3 -O -B research/packets/mascaras_mixtas/verificar.py --self-test
git diff --check
python3 tools/check_public.py
```

El [verificador](verificar.py), SHA-256 `c3b8dbe2b439201610542351a874f9f20f1d2e0bc21f7df16e1c323a7acd9928`, devolvió respectivamente códigos 0 y 10.
```text
CONTROL_OK fibras 19350 locales 13720 primos 29 masas 7200 14400 partes 2400 2400 secciones positivas 32
VIOLATION: c 2 mod 12 x 2 par None ordinaria 6 mixta 0 prevista 0
```
El cálculo racional contrasta las cuatro proyecciones tanto por par de unidades como sumadas en módulos 12, 24, 60 y 420. También mide el déficit al omitir el corte en tres. En los 29 primos de 5 a 127 contrasta la corrección por razón y las cuatro fibras. Para $n=30000$, en la franja de (9) con $W=1$ en su interior y convenio semiabierto, usa el modelo de unidades módulo 60 en vez de primos y sustituye los lisos por densidad uno. Cuenta todas las parejas, comprueba los saltos exteriores y obtiene exactamente las mismas 32 secciones positivas en las dos ramas. El control adversario omite la imparidad de $\ell$ cuando $c=2$. Estos ensayos verifican identidades finitas y no miden el error asintótico.

También ejecuté en los mismos dos modos los controles de [C-13](../aristasmixtas/verificar.py), [B-151](../dosintrusos/verificar.py) y [R151](../../reviews/dosintrusos/control_revisor.py). Los tres dieron 0 y 10. Se reprodujeron las 4431 fibras y 17280 proyecciones, los seis grafos y los dos óptimos enteros 26602 y 26601, respectivamente. Los negativos detectaron $9/10$ en la primera razón errónea, el tercer salto $+61$ y el signo $-179437$. El control de diferencias no encontró errores y el control público informó de 1530 archivos, 306 módulos, 144 lemas y objetivos, 15 investigaciones y 5 reservas, con control local satisfactorio.

**Alcance.** La deducción aporta un lema analítico previo a la selección. Los errores son agregados para cada núcleo fijo, sin estimación del máximo ni uniformidad en una selección adversaria de primos. Sí se puede quitar cualquier conjunto de $o(Q)$ vértices a coste $o(nQ)$ por (3)–(4) y la acotación de los términos principales por $O(n)$. El siguiente ensayo es acoplar las cuatro familias para un mismo $\ell$, recortando las discrepancias con el mínimo de sus grados y comprobando repeticiones y codegrados antes del emparejamiento. Esa simultaneidad corresponde a B-156. El presente relevo no concluye la extensión de B-151 ni altera la cota general del #688. Quedan la lectura independiente y la integración del orquestador. No se ejecutó Lean.
