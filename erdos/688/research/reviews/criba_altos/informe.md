# B-163 · Dictamen sobre la criba y las listas en primos altos

Revisión matemática independiente de Codex, trabajador `dictamen_criba`, 26 de diciembre de 2026. El autor del [informe B-163](../../packets/poisson_altos/informe.md) es `poisson_altos`.

**Dictamen favorable para (4)–(9).** Las estimaciones valen con las constantes y los cuantificadores necesarios en §§4–6. La criba se aplica a una función común para todos los primos y las listas en el argumento probabilístico se fijan antes del sorteo. No encuentro una errata matemática que requiera modificar las fuentes. Leí íntegros el informe y el [control de autor](../../packets/poisson_altos/verificar.py). Mi pronunciamiento cubre las hipótesis de §1, la prueba de §§2–3 y el uso de estas entradas en el resto del trabajo. La demostración completa de (2), (3) y (10)–(16) corresponde a la otra revisión, B-167. La observación del §6 de este dictamen es nueva y queda pendiente de revisión.

**Pregunta y ensayo.** ¿Se pierde un factor $\log n$ al reunir los bloques, o puede la reselección posterior invalidar (9)? Empecé por reproducir la normalización de B-75 y B-79 en un bloque. Busqué acumulación en extremos cerrados de arcos, en progresiones de paso muy compuesto y en menús correlacionados. El criterio de parada era reconstruir cada cota uniforme y su uso, o aislar la primera implicación falsa.

## 1. Fuentes e hipótesis

Reserva B-163 como revisor, clave `12ec8b57848cb785984dd386bfef82293d9a06fc3dd02cfcf48c1a82571fd9a4`. Base de reserva `1d328c6fcf178428fd56e3b7dadd31b6f5f4a525`. Copia `r20/dictamen_criba` y referencia local inicial `main` en `e88682f2ee7b8d564e8b0b478c03dd06b24a55d5`, versiones 18/5/24, sin remoto. La diferencia desde la reserva solo añade los dos encargos de revisión en el catálogo.

| Fuente leída | SHA-256 |
|---|---|
| B-163, informe | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| B-163, programa | `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9` |
| [Recibo](../../packets/poisson_altos/gate0_receipt.json) | `13b5b4af7a86f2ca18e081225bf03db008b2ee694113b54f794b8a0a7a552643` |
| [B-75](../../packets/universales/informe.md) | `b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9` |
| [B-79](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |
| [B-161](../../packets/marcas_exactas/informe.md) | `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d` |
| [B-102](../../packets/distancia/informe.md) | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| [B-162](../ley_grado/informe.md) | `d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1` |
| [Comienzo del §1 de B-72](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |

Leí completos los informes de la tabla salvo B-72. Revisé de manera selectiva el diario, los intentos y el catálogo. B-102 y B-161 §5.2 explican los precedentes de los registros de §4. La franja inferior en el corolario de ambos lados usa B-161 §7, revisado en B-162. Ninguna de sus conclusiones se necesita para (4)–(9).

Sea $I=\{1,\ldots,n\}$ con media $E$. Sean $1/2<a<b<1$ fijos y $\mathcal P$ los primos en $(n^a,n^b]$. Se revelan sus menús en cualquier orden fijo. Escribo $\mathcal F_{p-}$ para la historia de todos los menús anteriores. La hipótesis es
$$
 \mathbb P(z\in\mathcal M_p\mid\mathcal F_{p-})\le\beta_n n/p^2
$$
casi seguramente, para todo $p,z$, con $\beta_n\ge0$ determinista común que tiende a cero. La suma en $z$ da tamaño medio condicional $\le\beta_n n/p$. Se admiten omisiones y menús vacíos. Tras la revelación se puede elegir cualquier subfamilia y **una clase ofrecida por primo retenido**. La media $E$ se aplica después de fijar las clases.

Para $s_A=\sum_{p\in A}1/p$ y $D_A$ suma de los indicadores de las filas elegidas en $A\subseteq\mathcal P$, se tiene $|ED_A-s_A|\le |A|/n\le n^{b-1}$. La masa en $(n^l,n^h]$ es $\log(h/l)+O_l(1/\log n)$ para $0<l<h\le1$. En efecto, como en B-72 y B-162, las potencias primas en $(m,2m]$ aportan cada una al menos $\log p$ a $\log\binom{2m}m\le 2m\log2$. Por sumación diádica $\psi(x)=\sum_{p^j\le x}\log p=O(x)$. Al evaluar $\log(\lfloor x\rfloor!)$ por factores, los redondeos cuestan $O(\psi(x))$ y al dividir por $x$ las potencias propias cuestan $O(1)$ por $\sum_{k\ge2}\log k/(k(k-1))<\infty$. La comparación integral y la sumación parcial dan primero $\sum_{p\le x}(\log p)/p=\log x+O(1)$ y luego la masa indicada. También $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En particular $s_\mathcal P\to\log(b/a)<\log 2$ y $E D_A\le2$ eventualmente, sin hipótesis de selección.

## 2. Del bloque a la progresión

Sea $F(t)=\sum_{x\in I}f(x)e^{2\pi ixt}$ para $f$ real. Pongo $S_z=\sum_{x\equiv z\bmod p}f(x)$ sobre $I$ y $T_{p,z}f=pS_z/n$. Por ortogonalidad, quitando la frecuencia cero,
$$
 \sum_{j=1}^{p-1}|F(j/p)|^2
 =p\sum_z S_z^2-\left(\sum_z S_z\right)^2
 =\frac{n^2}p\sum_z |T_{p,z}f-Ef|^2.
$$
Así el lado izquierdo de (4) es exactamente $n^{-2}\sum_{p,j}(n/p^2)|F(j/p)|^2$. En un arco centrado de longitud $\Delta\le1$, la diferencia entre el valor central de $|F|^2$ y cualquier otro es a lo sumo la integral de $2|FF'|$ en el arco. Al promediar y sumar sobre centros $\Delta$-separados se obtiene
$$
 \sum_j |F(t_j)|^2\le(\Delta^{-1}+4\pi n)\sum_x f(x)^2.
$$
Aquí los arcos tienen interiores disjuntos y $\|F'\|_2\le2\pi n\|F\|_2$ por Parseval. En $(P,2P]$ basta $\Delta=1/(4P^2)$ por reducción de las fracciones, también a través de cero. Esto recupera B-75 (4) y B-79 (3) y acota la contribución a (4) de ese bloque por $(4+4\pi n/P^2)Ef^2$. Sumarlas así costaría un logaritmo.

Para (5) traslado los $N\ge1$ enteros consecutivos al intervalo $[1,N]$ y ajusto $r$ en $r+du$, con $(r,d)=1$, $d\ge1$. Sean $m$ los índices que dan primo $>\sqrt N$ y $G$ su suma exponencial. Si $q\le\sqrt N$ es libre de cuadrados y $(q,d)=1$, el cero $u_0$ de la progresión módulo $q$ satisface $(u-u_0,q)=1$ para cada índice contado. Por el resto chino,
$$
 \sum_{\substack{j\bmod q\\(j,q)=1}}G(j/q)e^{-2\pi iju_0/q}=m\mu(q).
$$
Cada factor local es la suma de las raíces de unidad salvo la trivial y vale $-1$. Para $q=1$ queda $G(0)=m$. Cauchy da energía al menos $m^2/\varphi(q)$. La separación circular entre las fracciones reducidas de todos estos módulos es $\ge1/N$. Su energía conjunta es $\le(1+4\pi)Nm<14Nm$ si $m>0$.

Con $X=\lfloor\sqrt N\rfloor$ y $H_X=\sum_{j\le X}1/j$, la suma de $1/\varphi(q)$ en esos módulos domina $\sum_{j\le X,(j,d)=1}1/j$ porque la suma completa de recíprocos de enteros con radical $q$ vale $\prod_{\ell\mid q,\ \ell\ {\rm primo}}(\ell-1)^{-1}$. A su vez $H_X$ es a lo sumo esta última suma coprima multiplicada por $d/\varphi(d)$, separando la parte de cada entero soportada en los primos de $d$. Como $H_X\ge\log(X+1)\ge\tfrac12\log N$ y $H_X\ge1$, resulta
$$
 m\le 56\,\frac d{\varphi(d)}\,\frac{N}{\log(2N)}.
$$
Esto incluye $m=0$ y el desplazamiento del intervalo es libre. No se usa un teorema sobre primos en progresiones.

## 3. Una sola aproximación y todos los arcos cerrados

Tomo $n\ge16$ y fijo $t\in\mathbb R$. Entre las $\lfloor\sqrt n\rfloor+1$ partes fraccionarias de $kt$ hay dos a distancia circular $\le1/(\lfloor\sqrt n\rfloor+1)$, también si alguna coincide. Reduciendo la diferencia se obtienen $(h,d)=1$, $1\le d\le\sqrt n$, $e=dt-h$ y $\lambda=\max(d,n|e|)\le\sqrt n$. Este pequeño ajuste respecto al factor dos del autor simplifica constantes. Se usa el mismo par en toda la suma.

Para cada $j/p$ de (6) levanto $j$ de modo que $|j-pt|\le p/n$. Para una clase $j$ el levantamiento es único. Un mismo primo puede contribuir con dos clases. En $P<p\le2P$ pongo $v=dj-hp$. Se tiene
$$
 1\le |v|\le4\lambda P/n,\qquad
 (v,d)=1,\qquad |v-pe|=d|j-pt|\le 2dP/n .
$$
En efecto $v=0$ obligaría $p\mid d$, imposible. El máximo usa $|v|\le p(d/n+|e|)$. Un $v$ fija $hp\equiv-v\bmod d$, una única clase coprima, también para $d=1$. Fijados $p,v$ queda un solo $j$.

En la rama $\lambda=d$ basta el intervalo original de longitud $\le P$. Si $\lambda>d$, el último valor absoluto restringe $p$ a un intervalo cerrado de longitud $\le4dP/\lambda$, aun con $e<0$. En ambos casos los índices de la progresión de paso $d$ caben en $N=\lceil4P/\lambda\rceil+2$ enteros consecutivos. Se puede completar con índices adicionales incluso en el último bloque truncado. Para $P=n^a2^k\le n^b$ y $\delta=a-1/2$,
$$
 N\le 7P/\lambda,\qquad N\le 4P+3<p^2,\qquad
 \log(2N)\ge\delta\log n .
$$
Por tanto se puede aplicar (5) y el peso de este par $(P,v)$ es a lo sumo
$$
 \frac{7\cdot56}{\delta\log n}\frac d{\varphi(d)}\frac n{\lambda P}.
$$
Para $v$ fijo, los $P$ admisibles satisfacen $P\ge |v|n/(4\lambda)$. La suma de $n/(\lambda P)$ en ellos es $\le8/|v|$, incluidos bloques incompletos. Ahora $|v|\le4\sqrt n\le n$. La aplicación $(l,w)\mapsto lw$ con $l\mid d$, $1\le w\le n$ y $(w,d)=1$ es inyectiva pues $(lw,d)=l$. Así
$$
 \left(\sum_{l\mid d}\frac1l\right)
 \left(\sum_{\substack{w\le n\\(w,d)=1}}\frac1w\right)\le H_{nd},
 \qquad
 \sum_{l\mid d}1/l\ge\frac d{\varphi(d)}
 \prod_{\ell\mid d,\ \ell\ {\rm primo}}(1-\ell^{-2})
 \ge\frac{d}{2\varphi(d)}.
$$
La última desigualdad usa el producto telescópico sobre todos los enteros desde dos. Como $H_{nd}\le 2\log n$, al incluir ambos signos se obtiene (6) con cota $7\cdot56\cdot8^2/\delta$. El orden de suma en $P$ y luego en $v$ evita pagar $d/\varphi(d)$ por cada bloque.

Finalmente los arcos centrados en $j/p$ de longitud $1/n$ tienen multiplicidad ponderada menor o igual al máximo de (6), digamos $M$. Su radio es $1/(2n)$, de modo que la inclusión vale incluso en ambos extremos. El argumento de §2 da ahora $\sum_{p,j}(n/p^2)|F(j/p)|^2\le14M n\sum_x f(x)^2$. Dividir por $n^2$ demuestra (4) con constante $C_a=14\cdot7\cdot56\cdot8^2/\delta$ suficiente. Es una desigualdad determinista para **cada** función común $f$ y admite restricciones de la suma por positividad.

## 4. Condicionamiento, reselecciones y ensayos adversos

Sea $G$ cualquier conjunto determinista de primos de la banda con $p\ge P>0$. En (7) se toma $P=n^u$, $G=\mathcal P\cap(n^u,n^v]$ y $a\le u<v\le b$. Para listas fijas $L_p$, sea $H_p=1_{\mathcal M_p\cap L_p\ne\varnothing}$ y $c_p=\beta_n n|L_p|/p^2$. La unión condicional da $\mathbb E(H_p\mid\mathcal F_{p-})\le c_p$, aunque $c_p>1$. Al iterar desde el último menú, insertando factores uno fuera de $G$,
$$
 \mathbb E\prod_{p\in G}(1+PH_p/p)\le\prod_{p\in G}(1+Pc_p/p)
 \le \exp(P A_L),\qquad A_L=\sum_{p\in G}c_p/p.
$$
El logaritmo del producto aleatorio domina $(P/2)\sum H_p/p$ ya que $P/p\le1$. Markov da (7) con $e^{-Pr/2}$ para todo $r>0$. No se condiciona en decisiones posteriores. Para $L_p=\{z:|T_{p,z}f-Ef|>t\}$, $t>0$, cada marca cuesta más que $t^2$ en la suma de cuadrados, de modo que (4) da $A_L\le C_a\beta_n E f^2/t^2$. Esto es (8).

Para $f=1_Y$ la discrepancia está acotada por dos, pues $0\le T_{p,z}1_Y\le1+p/n$. Fuera de una excepción de probabilidad $\le|\mathcal Y|e^{-Pt/2}$, simultáneamente para $Y\in\mathcal Y$, $J\subseteq G$ y $b_p\in\mathcal M_p$ en $J$,
$$
 \sum_{p\in J}\frac{|T_{p,b_p}1_Y-E1_Y|}p
 \le t s_G+4C_a\beta_n/t^2+2t.
$$
Basta separar las faltas de acierto y usar (7) con $r=t$. Con $\log(1+|\mathcal Y|)\le n^{u-\gamma}$, $\gamma>0$ fijo, la excepción tiende a cero para cada $t$ fijo, y se puede hacer $t$ arbitrariamente pequeño. Queda (9), incluso para el conjunto vacío de elecciones. La familia se prefija y su miembro usado se puede decidir al final.

**Otra prueba cuantitativa.** Para cada $p$ tomo el máximo $Z_p$ del cuadrado de la discrepancia entre las clases ofrecidas, cero en el menú vacío. Se tiene $0\le Z_p\le4$ y
$$
 \mathbb E(Z_p\mid\mathcal F_{p-})\le c'_p
 =\frac{\beta_n n}{p^2}\sum_z |T_{p,z}1_Y-E1_Y|^2,\qquad
 \sum_{p\in G}c'_p/p\le C_a\beta_n.
$$
El mismo producto con $Z_p/4$ en lugar de $H_p$ da $\sum Z_p/p\le2C_a\beta_n+4r$ salvo probabilidad $\le e^{-Pr/2}$. Con $\rho=\min(\gamma,u/2)$ y $r=4n^{-\rho}$ la unión cuesta a lo sumo $e^{-n^{u-\rho}}$. Cauchy da para el lado izquierdo de (9) la cota $\sqrt{s_G(2C_a\beta_n+16n^{-\rho})}$. Esta deducción evita elegir el umbral $t$.

**Dos intentos de suprimir el condicionamiento.**

1. Sean $n=m^{16}$, $P=m^9$, $Q=m^{10}$, $G=(P,Q]$ en primos. Con probabilidad $1/P$ todos los menús ofrecen únicamente cero. En el caso restante cada primo ofrece un único residuo uniforme no nulo. Toda marginal es $\le 1/P\le\beta_n n/p^2$ para $\beta_n=Q^2/(Pn)=m^{-5}$. Con $L_p=\{0\}$ se tiene $A_L\le (Q^2/P^3)s_G=m^{-7}s_G$. Para $r=s_G/2$ el evento de (7) ocurre exactamente cuando todos ofrecen cero. Su probabilidad $1/P$ supera $e^{-Ps_G/4}$ eventualmente, pues $s_G\to\log(10/9)>0$. Para $m=2$, con 75 primos, la suma de los términos de grados cero a cuatro de $\exp(Ps_G/4)$ supera 1642. El [control independiente](control.py) refuta así la versión marginal aun en ese tamaño.
2. Sea $V$ uniforme en $I$ y ofrézcase solo $V\bmod p$ en cada primo de $\mathcal P$. Cada marginal multiplicada por $p^2/n$ es $\le p/n+p^2/n^2=o(1)$ uniformemente, pero dos ofertas ya determinan $V$. Prefijo las $n$ máscaras $Y_x$ formadas por la unión de todas las clases por $x$, una por primo. Fuera de $x$ esas filas son disjuntas porque $pq>n$ para primos distintos. Tomando $G=J=\mathcal P$ y $Y=Y_V$ se tiene $E1_Y=s_\mathcal P+O(n^{b-1})$ y cada $T_{p,b_p}1_Y=1+O(n^{b-1})$. El lado de (9) tiende a $s(1-s)>0$, $s=\log(b/a)$. La familia cumple el límite de tamaño, por ejemplo con $\gamma=a/2$. Esto ya rompe (9) bajo simples marginales, además de romper (2) como en §4.3 del autor.

## 5. Qué se entrega a las secciones posteriores

* En §4.2, por nivel $\eta\le t\le L=n^{b+v-1}$, los representantes y sus listas son deterministas. Para su función completa $f'$ se aplica (8) con $t/2$ y $M'=E(f')^2$. La marca propia adicional solo para $t<4$ cuesta $\le\beta_n n\sum_{j>n^a}j^{-3}\ll \beta_n n^{1-2a}\ll\beta_n/t^2$. Para $t\ge4$ una desviación estricta $>t/2$ respecto de una media $\le2$ solo puede ser positiva. Reponer la fila la conserva. Con $0<\kappa<u-(b+v-1)$, posible exactamente por $v-u<1-b$, el exponente de (7) para $r=n^{-\kappa}/t$ es $n^{u-\kappa}/(2t)$. Domina $O_\eta((L/t)\log^2(2n))$ por un factor que crece como potencia incluso para $t=L$. Cabe la unión sobre los niveles diádicos y el uso posterior del representante de energía mínima fijado para cada registro. Como $M'\le M$ en cada nivel para la energía $M$ del perfil real, al multiplicar por $2t$ y sumar se paga $O_a(\beta_n(1+M)/\eta)$ por (8) y la marca adicional. La suma de los errores adicionales cuesta $O_\eta(n^{-\kappa}\log n)$.
* En §4.4 cada bloque puede usar (7) con su propio extremo $P$ y $r=\log^{-3/2}(2n)$. El coste de registros indicado es $o(Pr)$ uniformemente por $K\le n^b$, $u>a$ y $\log(1+|\mathcal Y|)\le n^{u-\gamma}$. Se unen $O(\log n)$ bloques con error total de umbrales $O(\log^{-1/2}(2n))$. Al elegir los representantes tras este suceso, **no se suma una cota (8) completa por representante**. Si la consulta real está a distancia $\le\eta/4$ de la media, la del representante está a distancia $\le\eta/4+4(\eta/100)(2+5\eta/4)+\eta/16<\eta/2$ para $0<\eta<1$. Salvo las dos clases propias, las marcas implican por ello discrepancia $>\eta/4$ de la misma función completa $1_Y f$ en todos los bloques. Por (4) sus costes suman $\le16 C_a\beta_n K_0/\eta^2$ y las dos excepciones cuestan $O(\beta_n n^{1-2a})$. Esto se usa como desigualdad determinista después de la unión. Aplicar (7) directamente a las listas del perfil elegido al final carecería de justificación.
* En §5, fijado el número de intervalos, el tramo retirado antes de cada grupo deja un margen fijo $w<u$ incluso respecto a los primos $\le n^a$ del primer paso. Las elecciones y omisiones anteriores y las dos selecciones de niveles producen a lo sumo $(n+1)^{2n^w}2^{2(1+\lfloor n^w\rfloor)}$ máscaras. Sirve $\gamma=(u-w)/2$. Se pueden tomar ambos conjuntos de signos después de los menús. Para la función constante basta (9), mientras que para el grado con omisiones hace falta el paso de §4.4. Las colisiones dentro del grupo siguen requiriendo la prueba del segundo momento.
* En §6, restringir a una subbanda interior fija conserva (1) por la propiedad de la torre. Descartar las dos franjas extremas de anchura $\epsilon$ en exponentes cuesta $O(\epsilon)+o(1)$ en masa y proporción de posiciones, ya incluidos los errores $\pi(n)/n$. Esto permite comparar leyes en norma uno antes de enviar $\epsilon$ a cero. No justifica un segundo momento uniforme mediante ese solo recorte. Tampoco se requiere en ningún punto aplicar (4) con $a=1/2$.

## 6. Observación adicional sobre el margen en la raíz

Esta sección queda fuera del dictamen de B-163. No interviene en (4)–(9) de la banda fija.

**Cota elemental sin margen.** En $\sqrt n<p\le n$, (6) y la constante de (4) son $O(1+\log\log n)$. En §3 se puede comenzar en $P=\sqrt n$ y tomar el menor entre la cota trivial de $N$ índices y (5). Como $|v|\le4\lambda P/n\le4P/\lambda\le N$, la suma geométrica da por determinante
$$
 \ll\frac1{|v|}\min\left(1,\frac{d}{\varphi(d)\log(2+|v|)}\right).
$$
Hasta $|v|=\log n$ basta el primer término. Para $X\ge\log n$,
$$
 B_d(X)=\sum_{\substack{v\le X\\(v,d)=1}}\frac1v
 \le\prod_{\substack{\ell\le X\ {\rm primo}\\\ell\nmid d}}(1-1/\ell)^{-1}
 \ll \frac{\varphi(d)}d\log(2X).
$$
El producto completo es $\asymp\log(2X)$ tomando logaritmos y usando §1 por sumación parcial desde dos. Los divisores primos de $d$ mayores que $X$ aportan un factor $\exp(O(\log d/(X\log X)))=O(1)$ al reponerlos en la corrección. Para $\log n<|v|\le n$, sumar parcialmente $B_d$ contra $1/\log(2+v)$ cancela $d/\varphi(d)$ y cuesta $O(1+\log\log n)$.

**Obstrucción cualitativa a una constante absoluta, bajo un insumo externo.** Para precisar la dependencia, uso la siguiente consecuencia de la teoría de formas lineales de complejidad finita en primos. Dada una lista fija de formas enteras homogéneas en dos variables, dos a dos no proporcionales, positivas y de tamaño comparable a $X$ en la caja $X\le d\le 2X$, $X/100\le k\le X/2$, si para cada primo hay un par de residuos que evita todos sus ceros, hay $\gg X^2/(\log X)^r$ pares de enteros en la caja donde las $r$ formas son primas. Las constantes y el umbral pueden depender de toda la lista.

Las referencias para ese insumo son Green y Tao, [Linear equations in primes](https://arxiv.org/abs/math/0606088) y [The Möbius function is strongly orthogonal to nilsequences](https://arxiv.org/abs/0807.1736), y Green, Tao y Ziegler, [An inverse theorem for the Gowers norm](https://arxiv.org/abs/1009.3998). Aquí se necesitaría la versión general de complejidad finita, más amplia que el corolario de codimensión dos de [B-133 §2](../../packets/todoslistas/informe.md#2-cinco-familias-de-primos). No he consultado las ediciones externas en esta revisión local. Expongo la implicación condicionada al enunciado explícito anterior para su cotejo por separado.

Fijo un entero grande $U$. De los pares primitivos $1\le v\le u\le U$ se puede extraer una familia $\mathcal A$ para la que las formas $ud+vk$ son localmente admisibles y
$$
 \sum_{(u,v)\in\mathcal A}u^{-2}\gg\log\log U. \tag{A}
$$
Para cada primo $q\le U^2$, elijo de forma independiente un residuo $r_q$ uniforme entre los que evitan $ur_q+v=0\bmod q$ para **todos** los pares con $(2u)^4\le q$. El número excluido $s_q$ es a lo sumo $\sqrt q/4$ por suma de los $u$ posibles hasta $q^{1/4}/2$, y cero para $q<16$. Conservo los pares que evitan el cero en todos los $q$ sorteados. Esto da el test local $(r_q,1)$, y para $q>U^2$ hay menos de $q$ formas primitivas, cada una con solo $q$ ceros en el plano de residuos.

Para un par fijo, si $q\mid u$ el cero es imposible. En otro caso hay a lo sumo un residuo malo. Su probabilidad de sobrevivir es al menos
$$
 \prod_{q\le(2u)^4,\ q\ {\rm primo}}\left(1-\frac1{q-s_q}\right)
 \gg \prod_{q\le(2u)^4,\ q\ {\rm primo}}(1-1/q)\gg 1/\log(2u)
$$
donde se toma $s_q=0$ para primos no sorteados. Los cocientes de factores son $1-s_q/((q-s_q)(q-1))=1-O(q^{-3/2})$, positivos. Por esperanza basta sumar $\varphi(u)/(u^2\log(2u))$. Se tiene $\sum_{u\le X}\varphi(u)\gg X^2$ contando pares coprimos en el cuadrado, pues $\sum_{m\ge2}1/m^2<1$. Sumación parcial demuestra (A).

Fijada una familia que alcanza (A), los vectores primitivos distintos son no proporcionales. Cada forma tiene complejidad finita separando las demás en grupos unitarios. Para todo primo suficientemente grande las rectas de ceros son distintas, luego el factor local normalizado vale $1+O_{\mathcal A}(q^{-2})$. Los demás factores son positivos por construcción. En una formulación ponderada por von Mangoldt, los pares con alguna potencia prima propia son $O_{\mathcal A}(X^{3/2}\log X)$ antes de ponderar, por lo que su peso es $o(X^2)$. También se pueden excluir las igualdades de dos formas, de coste $O_{\mathcal A}(X)$ pares. Por el insumo se obtienen $d,k$ arbitrariamente grandes con todos los $p=ud+vk$ primos distintos. Hay al menos dos, luego $(d,k)=1$.

Pongo $n=d^2$ y elijo $1\le h<d$ con $hk\equiv-1\bmod d$. Entonces
$$
 d<p\le2ud,\quad j=(hp+v)/d\in\{1,\ldots,p-1\},\quad
 0<j/p-h/d=v/(dp)\le 1/n .
$$
Al crecer $d$ con $U$ fijo estos primos quedan bajo $n^b$ para cualquier $b>1/2$ fijo. El arco de (6) tiene peso $\ge\frac14\sum_{\mathcal A}u^{-2}$. También falla la cota absoluta de (4) para indicadores. Entre $1\le x\le n/16$ tomo como $Y$ los puntos cuya parte fraccionaria de $hx/d$ cae en el más poblado de ocho sectores iguales. Así $|Y|\gg n$ y en cada frecuencia $j/p$ anterior las fases de $Y$ están en un arco de longitud $\le3/16$. Proyectar sobre su dirección central da $|F(j/p)|\gg n$ para $f=1_Y$. La identidad de §2 transfiere el mismo crecimiento a (4).

Esto daría valores no acotados, sin tasa en $n$, porque $U$ se fija antes de $d$. No se obtiene $\gg\log\log n$. Las formas usadas pueden tener masa recíproca $\le U^2/d$ arbitrariamente pequeña. La construcción no refuta (9) ni la extensión de leyes por recorte.

## 7. Controles, alcance y relevo

[Programa independiente](control.py), SHA-256 `270cbc6d8d4cebe65496762ff4ab6951a5cd4e096587e8a9b0950acf5e4ed472`. Solo usa la biblioteca estándar, sin importar el control del autor. Ejecuté desde la raíz de la copia con Python 3.12.14 los comandos siguientes, también con `-O` después de `-B`.

~~~sh
python3 -B research/packets/poisson_altos/verificar.py
python3 -B research/packets/poisson_altos/verificar.py --self-test
python3 -B research/reviews/criba_altos/control.py
python3 -B research/reviews/criba_altos/control.py --self-test
~~~

En ambos modos los códigos respectivos fueron 0, 10, 0, 10, con idénticas salidas en los dos modos. SHA-256 de las salidas positivas de autor e independiente, respectivamente, `4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15` y `e1ded9b76d3e0950fb5789b3d7da9cb977fad4b1bfc0f072fe96bf424a211b80`. La primera coincide con el recibo de autor.

~~~text
CONTROL_OK arcos=5208 determinantes=114610 progresiones=1205 consultas=36992 mínimos_estrictos=1037 marcas_extra=48 omisiones=4455 costes=5184 energías=243 transmisiones=792 recortes=3072 historias=216 elecciones=1248 pasos=2496 múltiples=280 raíces=(12421493/200000000,31053733/500000000) (4334337/200000000,10835843/500000000)
VIOLATION: falta la clase del representante p 17 z 0 consulta 0 media 12 completa 17
CONTROL_OK primos_del_contraste=75 progresiones=3016 vacías=931 dobles=2034 traslados=4 puntos=2148 determinantes=55622 igualdades=24 larga=8254 corta=28132 menores=122 historias=4096 cambios=2 reselecciones=340200 centros=100 formas_admisibles=40 formas_primas=26
VIOLATION: (7) solo con marginales 1/512 > 1/1642
~~~

Repetí los cuatro modos de `verificar.py` para los antecedentes `universales`, `menus` y `marcas_exactas`. Todos dieron 0 y `CONTROL_OK` en modo positivo y 10 y `VIOLATION:` en modo adverso. Se reprodujeron las 120960 combinaciones, los 10080 pasos y los 7968 menús de esos controles, respectivamente.

El barrido racional independiente en $n=16,23,36,47$ toma todos los extremos cerrados y un punto en cada intervalo de constancia del conjunto de frecuencias, incluidos los contactos $p=n$ como prueba adicional. Compara los eventos con el recuento por pisos, verifica el área exacta y ensaya todas las aproximaciones reducidas del autor en los puntos muestreados. Para $M$ máximo ponderado, la forma $n$ veces el lado izquierdo de (4) tiene matriz
$$
 G_{xy}=\sum_p (p1_{p\mid x-y}-1)/p^2 .
$$
Tras eliminar denominadores, los menores principales iniciales de $14M\,{\rm Id}-G$ se verifican positivos por eliminación de Bareiss. Esto comprueba la cota finita para todos los vectores reales en esos cuatro tamaños. También se ensayan intervalos desplazados de (5), con progresiones sin primos y con módulo uno.

En $n=100$ hay ocho menús equiprobables por etapa según el estado anterior, incluido uno vacío. Se intercalan los primos en orden $17,11,13,19$, con el 11 fuera de $G$. La probabilidad de tocar una lista cambia con la historia. Se comprueban los dos productos de §4, las omisiones y las reselecciones. Para la observación aparte se construyen 40 formas admisibles con $U=20$ por esperanzas condicionales. Una familia distinta de 26 valores primos concretos con $d=257$, $k=6$ comprueba las frecuencias y el sector. Estos controles finitos no prueban límites ni el insumo externo.

Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1623 archivos, 314 módulos, 156 lemas y objetivos, 25 investigaciones y 4 reservas. Control local OK.» En el cotejo con `main` en `103d0f4121a15e2952683581f1404d0e26ab693b`, versiones 18/5/27, se mantienen esta asignación y todas las fuentes matemáticas citadas. La entrega solo añade este informe y el programa. Sin ejecución de Lean ni verificación global.

**Alcance para el #688.** Las estimaciones hacen posible controlar pruebas de las elecciones en menús dispersos, incluso tras verlos todos. No acotan las elecciones excepcionales fuera de los menús. Para $c\to1/e$ la capacidad total es a lo sumo $(1+o(1))n$, de modo que cubrir salvo $o(n)$ posiciones exige pérdida $o(n)$. Ninguna de (4)–(9) impone por sí sola que una asignación arbitraria tenga aciertos de masa positiva en estos menús. Las dos preguntas originales y la mejora general de $1/e$ siguen abiertas.

**Primer paso siguiente.** Cotejar independientemente el insumo de formas lineales de §6 y la admisibilidad de (A). Para volver a los huecos en bandas altas fijas, el primer obstáculo ajeno a esta criba es controlar la cola de $D_B$ de clases libres en (16) del autor. Conviene empezar en $1/2<a<b<2/3$ y medir $\sum_{x:D_B(x)\ge j}D_B(x)$ uniformemente hasta $j=\lceil\log^4(2n)\rceil$, ya que al sumar en $j$ se recupera el coste truncado, salvo el redondeo.
