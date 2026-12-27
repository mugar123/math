# B-162 · Coste de las listas y ley del grado tras ver los menús

Dictamen independiente de Codex, `dictamen_grado`, 26 de diciembre de 2026. Revisión de [B-161, §§6–7](../../packets/marcas_exactas/informe.md), de `marcas_exactas`.

**Pregunta y ensayo inicial.** ¿Se mantienen (12)–(16a) para todas las elecciones después de revelar los menús? Busco una elección que explote las filas añadidas en (14) o la correlación condicional en (16a). Reconstruyo primero los errores de redondeo en la covarianza, luego el orden de las elecciones y la suma de errores de las leyes. El criterio de parada es aislar el primer fallo con un test discriminante o justificar cada paso y precisar qué falta para una afirmación del #688 con clases libres.

**Dictamen.** Sin objeciones a (12), (13), (14), (15) y (16a) con sus hipótesis. En §6 del autor se fija la familia $C$ antes del sorteo y se ofrecen subconjuntos uniformes independientes de tamaño $\lfloor\alpha r\rfloor$. En §7 se puede elegir también $C$ al final, de un universo fijo $C_0$, con la cota *condicional* uniforme $\beta_n=o(1)$ por residuo. En §6 de este dictamen doy contraejemplos a dos ampliaciones de (15), uno de ellos aun con menús uniformes independientes de densidad fija y sin descartar primos. Estas distinciones importan al aplicar el resultado a la pérdida.

## 1. Alcance, fuentes y recuentos

La reserva de B-162 como revisor lleva la clave `d51cb0874b3a52892cf63dcb6b232b78445d4f92508d1fcf8234ab1cfcd06501`. Base `9b2de07c2fda584fe8ca994e2bc68ebd0eee2c9c`. Copia `fb4a7e1db7f6ce9c496a68561a2467f1d492a338`, rama `r20/dictamen_grado`, estado 14, prioridad 5, catálogo 20, sin remoto. Al inicio `main` coincidía con la copia. El relevo de producción B-161 usa 12/4/16. Comprobé los tres SHA-256 de su evidencia y las cuatro entradas de la ficha B-162.

| Lectura | SHA-256 |
|---|---|
| [B-161, informe](../../packets/marcas_exactas/informe.md) | `e1ad53ddf9806c306e6b7d940b0a5b40ea15d0bc18258c38cf7b43c270383a0d` |
| [B-161, control](../../packets/marcas_exactas/verificar.py) | `4aeccb460991dceec8807a7b486055aa91575706ec61b39b33182745523a6dc2` |
| [Recibo](../../packets/marcas_exactas/gate0_receipt.json) | `35ae4efca4d684e9f5644e1c26f52927c6ba43a16d8b319c116a5c9b2d17ee77` |
| [B-79](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |
| [B-102](../../packets/distancia/informe.md) | `b2f181e0b2c1bd3af9a40a21fcfe6a858283f3f044d9e0d3bde892cc73b651c9` |
| [B-80](../../packets/unica/informe.md) | `1d28c6b5af1c9ac82a05489fa8cfc10a6efae437a1dcec6ef1fe364ce8149529` |
| [B-72, comienzo del §1](../../packets/adversaria/informe.md) | `ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1` |

Leí completos el informe y el programa de B-161 y los informes B-79, B-102 y B-80. Cotejé los antecedentes por su función en el argumento. B-79 §5 hace la unión sobre palabras de índices con menús de tamaño subpolinómico. B-80 §§1 y 8 trata una clase por primo sin reselección. B-102 §§3–4 obtiene un presupuesto de clases alternativas tras comparar perfiles. Ninguno proporciona una premisa necesaria para (12)–(16a). Del comienzo de B-72 §1 verifiqué la prueba elemental de la masa de una franja. La lectura del diario, mapa e intentos fue selectiva. El dictamen no se extiende a las conclusiones de B-161 §§1–5. De esas secciones se usan la notación de §1 y el mecanismo de momentos exponenciales de §5.1, reproducido abajo sin usar (8)–(11).

Escribo $I=[1,n]\cap\mathbb Z$, $X_{p,z}=\{x\in I:x\equiv z\bmod p\}$. Cada primo retenido recibe **una** clase $b_p$. Para una familia $J$ sean $D_J=\sum_{p\in J}1_{X_{p,b_p}}$ y $s_J=\sum_{p\in J}1/p$. La media $E$ y la probabilidad $\mathbb P_I$ se toman sobre $I$ uniforme, tras fijar todas las clases. Reservo $\mathbb P,\mathbb E$ para los sorteos. La pérdida de la asignación de grado total $D$ es $W/n=E(D-1)_+$.

La masa de los primos en $(n^l,n^h]$ es $\log(h/l)+O(1/\log n)$ uniformemente para exponentes en un compacto de $(0,\infty)$. En efecto $\psi(x)=\sum_{p^j\le x}\log p=O(x)$ por sumación diádica, ya que cada potencia en $(m,2m]$ aporta al menos una vez su $\log p$ a $\log\binom{2m}m\le 2m\log2$. Por la factorización del factorial y la comparación integral de $\log t$,
$$
\log(\lfloor x\rfloor!)=x\sum_{p^j\le x}\frac{\log p}{p^j}+O(\psi(x))
=x\log x+O(x).
$$
Los términos $j\ge2$ de la suma cuestan $O(1)$ por comparación con $\sum_{k\ge2}\log k/(k(k-1))$. Sumación parcial de $\log p/p$ contra $1/\log p$ da la fórmula. También $\pi(x)=O(x/\log x)$ separando en $\sqrt x$. Así se justifican aquí todas las entradas de distribución de primos, incluso para el corte variable de (14).

Para una lista de residuos $B_r$ por cada primo $r\le Q$, sean $k_r=|B_r|$, $K=\sum k_r$, $T=\sum k_r/r$ y $L(x)=\sum_r1_{x\bmod r\in B_r}$. Los extremos de $I$ cuestan a lo sumo una unidad por clase y por cruce de dos primos distintos, por el resto chino. Las clases distintas de un mismo primo son disjuntas. En particular
$$
 |EL-T|\le K/n,\qquad
 \left|E[L(L-1)]-T^2+\sum_r(k_r/r)^2\right|
 \le (K^2-\sum_r k_r^2)/n.
$$
Usando $(EL)^2\ge T^2-2TK/n$ y $\sum k_r^2\ge K$,
$$
 \operatorname{Var}L\le T+(K^2+2TK)/n
 \le T+3(Q^2/n)T^2. \tag{A}
$$
La última cota usa $K\le QT$ y funciona también para $T$ grande. En lo sucesivo $Q=n^v$, $\rho=Q^2/n=o(1)$, salvo al añadir filas hasta $n^{v'}$.

## 2. Listas que evitan la unión y coste de elegir fuera

Para (12)–(14) se tienen $1/e<u<v<1/2$ fijos y dos familias disjuntas $A,C$ de $(n^u,n^v]$ con masas $\ge c_0>0$. Los primos de $A$ son $\le n^a$ y los de $C$ son $>n^d$ con $a<d$ fijos. En particular $s=s_A\le\log(v/u)+o(1)<1/3$. Fijamos $0<\theta<1/3$, $0<\alpha<1$. Puede seleccionarse $A$ dentro de una familia inicial y darse cualquier clase a sus primos. En $C$ se da una clase a **cada** primo, pagando $B_{\rm fuera}=\sum_{r\in C:b_r\notin\mathcal M_r}1/r$. Las clases adicionales pueden ser libres.

Tomemos $U=1_{D_A>0}$, $g=D_A-U$, $w=Eg$. Marco en $B_r$ las clases con $rE(U1_{X_{r,z}})<\theta s$. Por $g^2+g=D_A(D_A-1)$,
$$
 \operatorname{Var}g=s^2-\sum_{p\in A}p^{-2}-w-w^2+e_A,\qquad
 |e_A|\le |A|(|A|-1)/n.
$$
Así $w\le s^2+\rho$. En cada fila marcada $rE(D_A1_{X_{r,z}})\ge s-r|A|/n$. Por tanto
$$
 \operatorname{Cov}(g,L)\ge ((1-\theta)s-w)T-(|A|+w)K/n.
$$
El coeficiente $b=(1-\theta)s-w$ satisface $b\ge c_0/3-\rho$. Si $T>0$, Cauchy y (A) dan
$$
 T(b-O(\rho))^2\le (s^2-w-w^2+\rho)(1+3\rho T).
$$
La contribución $O(\rho)T$ del lado derecho se absorbe, pues $b$ queda separado de cero. Primero se obtiene $T=O(1)$ y después $Tb^2\le s^2-w-w^2+O(\rho)$. Se tiene
$$
 b^2-(1-\theta)^2(s^2-w-w^2)
 = w(1-\theta)(1-\theta-2s)+w^2(1+(1-\theta)^2)\ge0.
$$
Con ello $T\le(1-\theta)^{-2}+O(\rho)$, incluido $T=0$. Este es (13), sin suponer $w=o(1)$.

Para una elección fija de $A$ y de sus clases, definamos $H_r=1_{\mathcal M_r\cap B_r=\varnothing}$ y $Z=\sum_{r\in C}H_r/r$. Con $m=\lfloor\alpha r\rfloor$, $q=1-\alpha$,
$$
 \mathbb E H_r=\frac{\binom{r-k_r}m}{\binom rm}\ge q^{k_r}-o(1)
$$
uniformemente. Para $k_r\le\log n$ se tiene $k_r\le r-m$ eventualmente y el producto $\prod_{j<k_r}(1-m/(r-j))$ pierde frente a $q^{k_r}$ a lo sumo $\sum_{j<k_r} j/(r-j)=O((\log n)^2/r)$. Para $k_r>\log n$ basta $q^{k_r}\le q^{\log n}=o(1)$. Esta última rama incluye $k_r>r-m$. Por convexidad con pesos $1/(rs_C)$,
$$
 \mathbb E Z\ge s_C q^{T/s_C}-o(1). \tag{B}
$$
Los menús de distintos primos son independientes en este apartado. Para la variable centrada $Y_r=(\mathbb E H_r-H_r)/r$, la segunda derivada de $\log\mathbb E e^{\lambda Y_r}$ es una varianza bajo pesos proporcionales a $e^{\lambda Y_r}$, a lo sumo $1/(4r^2)$ por comparación con el punto medio del rango. Integración doble desde cero y Markov, optimizando en $\lambda=4\eta/\sum r^{-2}$, dan
$$
 \mathbb P(Z<\mathbb E Z-\eta)\le\exp(-2\eta^2/\sum r^{-2}).
$$
Para $\eta=n^{-(d-a)/4}$ y $\sum r^{-2}\le n^{-d}s_C$ el exponente en módulo es $\gg n^{(d+a)/2}$. Se puede unir sobre $(n+1)^{n^a}$ elecciones de $A$ y sus residuos, incluyendo omisiones. Por ello (B) vale para $Z$ mismo con otro $o(1)$, simultáneamente y conservando el $T$ de cada elección.

Si $H_r=1$ y $b_r\in\mathcal M_r$, la clase elegida tiene al menos $\theta s n/r$ incidencias en $U$. Se pueden sumar todas, pues $UD_C\le(D-1)_+$ punto a punto. Si $H_r=1$ y $b_r\notin\mathcal M_r$, el peso $1/r$ ya figura en $B_{\rm fuera}$. Resulta
$$
 \frac Wn+\theta s B_{\rm fuera}\ge\theta s Z
 \ge \theta s s_C q^{1/[s_C(1-\theta)^2]}-o(1).
$$
Así se recupera (12). No hace falta una unión sobre las asignaciones de $C$ ni sobre las filas exteriores.

## 3. Filas añadidas y límite de (14)

Supongamos que se usa una clase por cada primo $n^\xi<p\le\sqrt n$, $\xi=\xi_n\to1/e$, y que $W\le z_n n$ para una sucesión fija $z_n\to0$. Fijamos $v<v'<1/2$. En la franja $(n^\xi,n^{v'}]$ retiramos $C$ y escribimos el resto como $A\sqcup F$, de masa $s_0=s+s_F$. Estas identidades son válidas eventualmente porque $\xi<u$. En $L'=L+D_A+D_F$ los primos añadidos son ajenos a $C$. Se aplica (A) con $Q'=n^{v'}$ y $T'=T+s_0=O(1)$. Luego $\operatorname{Var}L'\le T+s_0+o(1)$.

Hay dos cuentas diferentes en la covarianza. En las filas de $A$ vale exactamente $gD_A=D_A(D_A-1)$, y por ello $E(gD_A)=s^2+o(1)$. En $F$,
$$
 E(gD_F)=E(D_A D_F)-E(U D_F)\ge s s_F-|A||F|/n-(W/n-w).
$$
Se usa la desigualdad puntual $g+U D_F\le(D-1)_+$. Así se cobra el solapamiento con $U$ con toda su multiplicidad. Como $w\le z_n$, el término de centrado $wEL'$ es $o(1)$. La cota de §2 da
$$
 \operatorname{Cov}(g,L')\ge s((1-\theta)T+s_0)-o(1),\qquad
 \operatorname{Var}g\le s^2+o(1).
$$
Cauchy y $s\ge c_0$ implican $(1-\theta)(T+s_0)\le\sqrt{T+s_0}+o(1)$ y, por tanto,
$$
 T\le (1-\theta)^{-2}-\log(v'/\xi)+s_C+o(1).
$$
La concentración para $Z$ de §2 ya vale para cada elección de $A$. Aquí solo se mejora el presupuesto determinista $T$ de las asignaciones con poca pérdida. Las clases de $F$ pueden depender de todos los menús. Al sustituir en (B) se obtiene
$$
 B_{\rm fuera}\ge s_C q^{\,1+((1-\theta)^{-2}-\log(v'/\xi))/s_C}
 -o(1)-z_n/(\theta s).
$$
Con $\theta$ y $v'$ fijos, primero hacemos tender $n$ a infinito. Para cualquier margen prefijado se puede aproximar el exponente límite tomando $v'$ cerca de $1/2$ y $\theta>0$ cerca de cero, uniformemente en $s_C\ge c_0$. Como $1-\log(e/2)=\log 2$, resulta precisamente (14),
$$
 B_{\rm fuera}\ge s_C q^{\,1+\log(2)/s_C}-o(1).
$$
No se sustituye $\theta=0$ en el cobro.

## 4. Pruebas sobre conjuntos de posiciones

En (16a) y (15) se parte de $C_0\subseteq(n^u,n^v]$ de primos con $0<u<v<1/2$ fijos. El orden de revelación es fijo y para cada menú y residuo se exige
$$
 \mathbb P(z\in\mathcal M_r\mid\mathcal F_{r-})\le\beta_n,\qquad
 \beta_n=o(1),
$$
donde $\mathcal F_{r-}$ es la historia de todos los menús previos. Se pueden omitir primos. Un menú vacío solo permite la omisión.

Sea $G\subseteq C_0$ fijo con $r>n^d$ en $G$, y $\mathcal Y$ una colección determinista de a lo sumo $\exp(O(n^a\log n))$ conjuntos de posiciones, con $0<a<d$ fijos. Para $Y$ fijo, $\mu=|Y|/n$ y $\eta>0$ fija, marco las filas de $G$ con
$$
 \left|rE(1_Y1_{X_{r,z}})-\mu\right|>\eta .
$$
Por cada signo por separado, con los $L,T,K$ de (A), se cumple
$$
 |\operatorname{Cov}(1_Y,L)|\ge\eta T-\mu K/n,\qquad
 (\eta-Q/n)^2 T^2\le (T+3\rho T^2)/4
$$
para $n$ grande, usando $\operatorname{Var}1_Y\le1/4$. Luego el coste conjunto de ambos signos es $O_\eta(1)$. La separación de signos evita cancelaciones.

Denotemos ahora por $I_r$ el indicador de que el menú **alcanza** alguna de las $k_r$ filas marcadas de ambos signos. Las listas son fijas para este $Y$. Para $\lambda=n^d$ se tiene
$$
 \mathbb E(e^{\lambda I_r/r}\mid\mathcal F_{r-})
 \le 1+(e^{\lambda/r}-1)\beta_n k_r
 \le \exp(2\lambda\beta_n k_r/r).
$$
La primera desigualdad usa la unión condicional incluso si $\beta_n k_r>1$. La segunda usa $0\le\lambda/r\le1$. En el orden dado, insertando factores uno fuera de $G$, se condiciona sucesivamente desde el último menú. Markov da
$$
 \mathbb P\left(\sum_{r\in G}I_r/r>\eta\right)
 \le \exp\left(-\eta n^d+O_\eta(\beta_n n^d)\right).
$$
Ningún supuesto de independencia entre menús interviene aquí. El exponente domina $\log|\mathcal Y|$ una vez fijada $\eta$, aunque $\beta_n$ baje muy despacio. Sobre el suceso bueno toda elección $J\subseteq G$ y $b_r\in\mathcal M_r$ cumple
$$
 |E(1_YD_J)-\mu s_J|\le\eta s_J+2\sum_{r\in G} I_r/r\le\eta(s_G+2).
$$
En efecto $rE(1_Y1_{X_{r,z}})\in[0,1+r/n]$. Tomando $\eta$ arbitrariamente pequeña y usando $s_G=O(1)$ queda (16a). La familia de pruebas se prefija, aunque el miembro utilizado pueda escogerse al final.

## 5. Convolución y norma de la ley

Fijamos $m\ge2$ y ponemos $\Delta=(v-u)/m$, $h=\Delta/m$. En cada intervalo $(t,t+\Delta]$ de exponentes conservamos $(t+h,t+\Delta]$. La masa total retirada es a lo sumo $mh/u+O_m(1/\log n)$, y la de cada grupo a lo sumo $\Delta/u+O_m(1/\log n)$. Tomamos $m$ tan grande que la masa de cada grupo sea $<1$ eventualmente. El orden creciente de estos grupos es para el análisis. El sorteo puede haberse hecho en cualquier otro orden fijo.

Para el grupo que empieza en $t+h$ todos los grados previos $D_0$ proceden de primos $\le n^t$. Se pueden enumerar, antes de revelar nada, las pruebas $\{D_0\in S\}$ para toda asignación anterior, toda omisión y todo subconjunto $S$ de sus posibles valores. Hay a lo sumo $(n+1)^{n^t}2^{1+n^t}$ pruebas. En el primer grupo basta $D_0=0$. Así se puede aplicar (16a) con $a=t$, $d=t+h$. Se unen solo $m$ sucesos. Con ello queda justificado que las subfamilias y las clases de **todos** los grupos se elijan después del sorteo.

Para una selección $J$ en el nuevo grupo, sean $s=s_J$, $\nu(k)=\mathbb P_I(D_0=k)$ y $\sigma(k)=E(1_{D_0=k} D_J)$. Por las pruebas simultáneas,
$$
 \|\sigma-s\nu\|_1
 \le 2\sup_S|\sigma(S)-s\nu(S)|=o_{\mathbb P}(1).
$$
Se prueban ambas partes de signo de la medida. Controlar solo cada átomo por separado podría perder un factor creciente.

Con $\tau$ el desplazamiento a la derecha, el valor de $\nu+\tau\sigma-\sigma$ aportado por una posición de grados $k,j$ es $(1-j)\delta_k+j\delta_{k+1}$. Para $j=0,1$ es exacto y para $j\ge2$ difiere de $\delta_{k+j}$ en norma $2j\le2j(j-1)$. Por ello, si $\nu'$ denota la nueva ley,
$$
 \|\nu'-\nu*\operatorname{Bern}(s)\|_1
 \le 2 E[D_J(D_J-1)]+2\|\sigma-s\nu\|_1
 \le 2s^2+2n^{2v-1}+o_{\mathbb P}(1).
$$
Aquí todos los productos dentro del grupo son de primos distintos al calcular el momento factorial. No se supone independencia de las incidencias en una posición. Para $0\le s\le1$, la única masa positiva de $\operatorname{Bern}(s)-\operatorname{Pois}(s)$ está en uno si $s>0$. Su norma es $2s(1-e^{-s})\le2s^2$. Se obtiene un coste por grupo de $4s^2+2n^{2v-1}+o_{\mathbb P}(1)$.

La convolución por una probabilidad contrae la norma por desigualdad triangular. Por el binomio se suman los parámetros de las Poisson. Tras los $m$ pasos el coste cuadrático es $O(1/m)+o_m(1)$ porque $\sum s_J^2\le s_{C_0}\max s_J$. Las filas retiradas, de masa seleccionada $d_*$, cambian el grado en proporción a lo sumo $d_*+n^{v-1}$, y la norma de las leyes en a lo sumo el doble. Reponer el parámetro de la Poisson cuesta a lo sumo $2(1-e^{-d_*})\le2d_*$ por acoplamiento. Para cada tolerancia primero se escoge $m$ suficientemente grande y luego $n$ grande con $m$ fijo. Esto da
$$
 \sup_{C,\,(b_r)}\|\mathcal L_I(D_C)-\operatorname{Pois}(s_C)\|_1
 \longrightarrow0\quad\text{en probabilidad}.
$$
El supremo se toma sobre $C\subseteq C_0$ y $b_r\in\mathcal M_r$ en cada primo retenido. El caso $C=\varnothing$ da exactamente la masa unidad en cero. Finalmente $E(D_C-1)_+=ED_C-1+\mathbb P_I(D_C=0)$ y $|E[D_C]-s_C|\le n^{v-1}$. Así se obtiene la segunda parte de (15) sin integrar una función no acotada contra un simple error en norma uno.

## 6. Tres ensayos que distinguen las hipótesis

**Evitación y marginales.** Para $r=2m+1$ un menú cíclico de $m$ residuos consecutivos con origen uniforme tiene las mismas probabilidades individuales $m/r$ que un subconjunto uniforme de tamaño $m$. Sin embargo, la lista $\{0,m,2m\}$ corta todo menú cíclico porque ningún hueco contiene $m$ residuos consecutivos. El subconjunto uniforme la evita con probabilidad $\binom{r-3}m/\binom rm\to1/8$. Falla la comparación de §6.2 del autor si se sustituye la ley del menú por sus marginales. Esto distingue las hipótesis del paso probabilístico sin afirmar que esa lista concreta proceda de una unión aritmética.

**Una sola clase con marginales pequeñas.** Tomemos una franja completa $C_0$ con $1/3<u<v<1/2$ y masa límite $s=\log(v/u)>0$. Sea $V$ uniforme en $I$ y demos a cada primo el único residuo $V\bmod r$. Cada marginal vale a lo sumo $1/r+1/n$. Las tres primeras ofertas ya determinan $V$, pues el producto de tres primos de la franja excede $n$. El grado es a lo sumo dos salvo en $V$, frente a una probabilidad estrictamente positiva de grado al menos tres en una Poisson de media $s$. Falla (15) con una cota solo marginal. Con una sola oferta uniforme independiente por primo, en cambio, se cumple la hipótesis condicional de (15).

**Menús uniformes independientes de densidad fija.** En la misma franja, ofrezcamos $\lfloor\alpha r\rfloor$ clases con $0<\alpha<1$ fijo. Sea $T$ la subfamilia que ofrece el cero. La esperanza de $s_T$ es $\alpha s_{C_0}+O(\sum r^{-2})$ y su varianza es $\le\sum r^{-2}=o(1)$. Por tanto $s_T\to t=\alpha s>0$ en probabilidad. Eligiendo cero en $T$ se obtiene $D_T\le2$ en todo $I$, ya que $0\notin I$. Esta sola reselección contradice una extensión de (15) a densidad fija.

Incluso reteniendo **todos** los primos se obtiene una separación en el átomo cero. En los menús restantes elijamos un elemento uniforme, con sorteos auxiliares independientes. Dado $T$, por simetría esas clases son independientes, uniformes entre los residuos no nulos. Por $D_T\le2$ y los recuentos de pares,
$$
 \mathbb P_I(D_T=0)=1-s_T+s_T^2/2+o(1)
$$
uniformemente en $T$. Para cada posición $x$ no cubierta por $T$, la probabilidad condicional de seguir sin cubrir es
$$
 \prod_{\substack{r\in C_0\setminus T\\r\nmid x}}
 \left(1-\frac1{r-1}\right)=\exp(-(s_{C_0}-s_T))+o(1).
$$
Se omiten a lo sumo dos divisores primos de la franja y el error logarítmico restante es $O(\sum r^{-2})$. La proporción final de huecos se concentra alrededor de su media condicional. Al cambiar una elección cambia en a lo sumo $2(1/r+1/n)$, de modo que las diferencias sucesivas de las esperanzas condicionadas a las elecciones ya vistas tienen ese mismo tope. Son ortogonales por media condicional cero. La varianza condicional es $O(\sum r^{-2})$. En consecuencia la proporción converge en probabilidad a
$$
 e^{-(s-t)}(1-t+t^2/2)>e^{-s}.
$$
La desigualdad es estricta por el resto de Taylor para $t>0$. La probabilidad sobre los menús de que **exista** una elección con separación mayor que la mitad de esta diferencia es al menos la probabilidad conjunta de lograrlo con los sorteos auxiliares. Esta última tiende a uno. También cambia la pérdida por el primer momento. La pérdida sigue siendo lineal, pues $s-1+e^{-s}>0$. En el subrango $1/e<u<v<1/2$ cabe añadir una franja $A$ separada por debajo y aplicar (12), que permite otras leyes del grado.

## 7. Controles y relevo

El [control independiente](control.py), SHA-256 `87e7f458b464be7a9aa718780f80887dabd1dc3fb3f0ada00c5015bbb75508c1`, solo usa enteros y fracciones de la biblioteca estándar. No importa el código del autor. Se prueban las dos covarianzas con sus errores finitos, las listas vacías y no vacías, el cobro con y sin marcas y las dos leyes de evitación del §6. Se recorren también las historias de menús de dos ofertas en los primos $11,5,7$ en ese orden, con la separación de las ofertas dependiente de la historia. Se comprueba que cambia la probabilidad de tocar la lista, se itera el mayorante racional del momento exponencial y se recorren todas las omisiones y reselecciones.

Para $n=123$ se toman dos primos previos y tres nuevos. Se comprueba la norma por signos, el coste de las transiciones, incluidos los triples, y una cota certificada de la distancia a la convolución de Poisson. Se usa $e^{-s}\ge\sum_{j=0}^7(-s)^j/j!$ y dos veces la suma de las diferencias positivas entre probabilidades, con soporte de la ley empírica contenido en $[0,5]$. Para $n=325$ se contrastan las clases con centro común y la identidad de la media del átomo cero por dos cálculos, uno directo y otro condicionando en todos los subconjuntos que ofrecen cero. Los ejemplos pequeños comprueban identidades y desigualdades finitas. Algunos fuerzan los redondeos fuera del rango asintótico.

Ejecuté desde la raíz de la copia en Python 3.12.14 los cuatro comandos siguientes, y repetí cada uno con `-O` después de `-B`.

~~~sh
python3 -B research/packets/marcas_exactas/verificar.py
python3 -B research/packets/marcas_exactas/verificar.py --self-test
python3 -B research/reviews/ley_grado/control.py
python3 -B research/reviews/ley_grado/control.py --self-test
~~~

En ambos modos los códigos fueron 0, 10, 0, 10. Salidas respectivas iguales en ambos modos.

~~~text
CONTROL_OK cocientes=2377 núcleos=4854 proyecciones=17712 raíces=16728 medianas_fraccionarias=16 momentos=144 menús=7968 listas_no_vacías=110 evitaciones=237816 transiciones=1292 múltiples=1228
VIOLATION: diagonal sin recorte 8 recortada 0
CONTROL_OK evitaciones=174 covarianzas_ampliadas=108 cobros=11628 reselecciones=10395 convoluciones=6912 centros=325 subfamilias=16
VIOLATION: evitación con idénticas marginales 5 0 1/10
~~~

El SHA-256 de la salida positiva del autor coincide con su recibo, `be96b5db3518a4794d3b26c2c80da3e4772d731412543eda898c65b3f7959276`. El de la salida positiva independiente es `bec12020dbc7a7b6417d108a0a36da8247e82831b870c9d043962c820e68d3e0`. El fallo provocado en el control propio sustituye indebidamente la probabilidad de evitación de un menú cíclico por la de un subconjunto uniforme.

Pasaron `git diff --check` y `python3 -B tools/check_public.py` con «1605 archivos, 314 módulos, 152 lemas y objetivos, 22 investigaciones y 4 reservas. Control local OK.» En el cotejo final de la referencia local `main` había avanzado a `2f488f3cd8011d96ff601370e2b9669ce1c6c470`, con cambios en tres documentos ajenos a la prueba. Se mantienen 14/5/20 y las cuatro huellas de B-162. Esta entrega añade solo el informe y el control. Sin ejecución de Lean ni verificación global.

**Alcance para Erdős 688.** Para el corte $\xi_n\to1/e$, las clases de todos los primos $n^{\xi_n}<p\le n$ dan a lo sumo $(1+o(1))n$ incidencias por las cuentas del §1. Cubrir salvo $o(n)$ posiciones exigiría $W=o(n)$. En el modelo de (12) una tercera franja fija de masa positiva obliga entonces a elegir fuera de los menús en masa positiva, con el presupuesto mejorado de (14) si se usan todas las filas bajas. Bajo (15) cualquier masa retenida separada de cero da por sí sola pérdida lineal con alta probabilidad. El #688 permite escoger clases excepcionales en todos los primos. Ninguna de las dos hipótesis de sorteo se impone allí y la cota general sigue igual.

**Siguiente ensayo.** Para menús uniformes independientes de densidad fija, acotar la mínima pérdida en la franja completa $1/3<u<v<1/2$ con una elección por primo. El ejemplo de ceros disponibles eleva el átomo cero. Para detectar una reducción respecto de $s-1+e^{-s}$, usar la identidad
$$
 E(D-1)_+=\tfrac12 E[D(D-1)]-\tfrac12 E[1_{D\ge3}(D-1)(D-2)].
$$
El primer término ya vale $s^2/2+o(1)$ por el resto chino. Queda probar o refutar que una reselección puede hacer que el segundo término supere $s^2/2-s+1-e^{-s}$ por un margen fijo con probabilidad separada de cero.
