# B-169 · La constante de la criba en la raíz

Revisión matemática independiente de Codex, trabajador `dictamen_frontera`, 26 de diciembre de 2026. Autor de la observación examinada, `dictamen_criba`. Autor de B-163, `poisson_altos`.

**Dictamen favorable sobre [§6 de la primera revisión](../criba_altos/informe.md).** En $\sqrt n<p\le n$ las constantes de [B-163 (4) y (6)](../../packets/poisson_altos/informe.md) son $O(1+\log\log n)$ por argumentos elementales. No pueden sustituirse por constantes absolutas, ni siquiera en (4) limitada a indicadores o con extremo superior $n^b$ para $1/2<b<1$ fijo. La entrada externa necesaria para la obstrucción queda cubierta por el teorema 1.6 de Tao y Teräväinen. No encuentro una errata de fondo.

**Aportaciones del revisor, pendientes de otra revisión.** En §§6–7 de este informe demuestro la divergencia para **todo** $n$ suficientemente grande en el sentido de límites, sin tasa prescrita, y comparo las constantes incluso para una subfamilia arbitraria. Obtengo también el orden en ventanas $L\sqrt n<p\le H\sqrt n$ para $1\le L<H$ fijos antes de enviar $n$ a infinito. El umbral para la cota inferior puede depender de ambos extremos. Estas ampliaciones no se presuponen al dictaminar sobre el texto del autor.

## 1. Pregunta, procedencia y normalización

Encargo `B-169:reviewer`, clave `9217cf7dd7abefa045605a6e972a73dae830a53688a79dab5547c5ea3399f1e3`. Reserva `07a4a2ed254f2a726314e54029237d89d8158cef`. Copia y referencia local inicial `main` en `8f6c652773b4512d6e80e8ec29862980a5a2583f`, versiones 19/5/28, sin remoto. La diferencia desde la reserva solo afecta al catálogo.

| Fuente leída íntegra | SHA-256 |
|---|---|
| [Observación y premisas locales](../criba_altos/informe.md) | `dd6f38a31a9653478284b6f108799ff3031c447db6216d6feab2dc66d9bd9dec` |
| [Control de esa revisión](../criba_altos/control.py) | `270cbc6d8d4cebe65496762ff4ab6951a5cd4e096587e8a9b0950acf5e4ed472` |
| [B-163](../../packets/poisson_altos/informe.md) | `64ca29e0b7791f6f7235b0c9855a1445427f892a34943caa4929231247cbb5b0` |
| [Control de B-163](../../packets/poisson_altos/verificar.py) | `af6abbe044b7ec15a804b6f4e3812f50fa6c9fef22553a0a721bdee79cbc61b9` |
| [B-75](../../packets/universales/informe.md) | `b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9` |
| [B-79](../../packets/menus/informe.md) | `74aaed4a3720994891678a88c74c7f2460a8fcd12f1d5a0f9b24098db7e1e812` |

Leí el [alcance vigente de B-163](../../packets/poisson_altos/alcance.md), el estado, el obstáculo y el procedimiento. Lectura selectiva del catálogo, el diario, los intentos y la referencia externa de §5. El primer ensayo fue reconstruir la estimación por determinantes desde el recuento en una progresión. Busqué fallos en los arcos cerrados, factores locales con rectas coincidentes, potencias propias y uniformidad sobre el número de formas. El criterio de parada era localizar la primera implicación falsa o verificar ambos extremos y determinar si se podía retirar la restricción a una sucesión de cuadrados.

Sean $n\ge2$ entero, $I=\{1,\ldots,n\}$, $E$ la media en $I$ y $\mathcal P$ un subconjunto de los primos $\sqrt n<p\le n$. Para $f:I\to\mathbb R$ pongo
$$
 T_{p,z}f=\frac pn\sum_{x\equiv z\bmod p}f(x),\qquad
 Q(f)=\sum_{p\in\mathcal P}\frac n{p^2}\frac1p
                    \sum_{z\bmod p}|T_{p,z}f-Ef|^2.
$$
Denoto por $C$ el supremo de $Q(f)/E(f^2)$ para $f\ne0$, por $C_{\rm ind}$ el mismo supremo para indicadores no nulos, y por $M$ el máximo sobre $t\in\mathbb R/\mathbb Z$ de
$$
 M(t)=\sum_{p\in\mathcal P}\frac n{p^2}
       \#\{1\le j<p:\|j/p-t\|\le1/n\}.
$$
Hay un máximo por finitud de los valores. Todos los logaritmos son naturales. Las tres cantidades son deterministas. En el #688, fijado $c>0$, se elige una clase por cada primo $n^c<p\le n$ para intentar cubrir todo $I$. La suma sobre **todas** las clases en $Q$ sirve para estimar la fracción de clases excepcionales de una misma prueba $f$.

## 2. Reconstrucción de las entradas

Para $F(t)=\sum_{x\in I}f(x)\exp(2\pi ixt)$ y $S_z=\sum_{x\equiv z\bmod p}f(x)$, la suma de $|F(j/p)|^2$ en las frecuencias no nulas es
$p\sum_zS_z^2-(\sum_z S_z)^2=(n^2/p)\sum_z |T_{p,z}f-Ef|^2$. Luego
$$
 Q(f)=n^{-2}\sum_{p\in\mathcal P}\frac n{p^2}\sum_{j=1}^{p-1}|F(j/p)|^2.       \tag{1}
$$
El valor central de $|F|^2$ en un arco de longitud $\Delta$ está acotado por su media más la integral allí de $2|FF'|$. Para puntos $\Delta$-separados se suman arcos de interiores disjuntos y Parseval con Cauchy da $(\Delta^{-1}+4\pi n)\sum_x f(x)^2$. Esto recupera B-75 (4) y B-79 (3) en un bloque $P<p\le2P$, pues las fracciones reducidas se separan por $1/(4P^2)$ incluso alrededor de cero. Para todos los primos uso $\Delta=1/n$ y los pesos de (1). El radio es $1/(2n)$, luego la multiplicidad ponderada es $\le M$ en cada punto. Resulta $C\le(1+4\pi)M<14M$ si $M>0$. Si $M=0$, $C=0$.

**Progresión.** Escribo $B_d(y)=\sum_{1\le w\le y,\ (w,d)=1}1/w$ y $\mathcal H(y)=B_1(y)$. En $N$ índices enteros consecutivos, $N\ge1$, sea $m$ el número de valores de $r+du$ que son primos $>\sqrt N$, con $d\ge1$ entero y $(r,d)=1$. Tras trasladar el intervalo y ajustar $r$, sea $G$ la suma exponencial de sus índices seleccionados en $[1,N]$. Para cada $q\le\sqrt N$ libre de cuadrados y coprimo con $d$, hay un cero $u_0$ de la progresión módulo $q$. Cada índice elegido satisface $(u-u_0,q)=1$. En la suma de $G(j/q)\exp(-2\pi iju_0/q)$ sobre $j$ invertibles el aporte de cada índice vale $\mu(q)$, por el resto chino y la suma $-1$ en cada primo. Para $q=1$ aporta uno. Cauchy da energía $\ge m^2/\varphi(q)$. La separación circular entre todos los puntos reducidos es $\ge1/N$, luego la energía total es $\le14Nm$.

La suma de $1/\varphi(q)$ sobre esos $q$ domina $B_d(\sqrt N)$, agrupando $w$ por su radical $q$ y extendiendo las series de sus potencias. Al separar en cada $w\le y$ la parte soportada en los primos de $d$ **hasta $y$**, se obtiene
$$
 \mathcal H(y)\le B_d(y)\prod_{\substack{\ell\le y\\ \ell\mid d}}(1-1/\ell)^{-1}
 \le B_d(y)d/\varphi(d),                                           \tag{2}
$$
donde $\ell$ recorre primos. Así, también para $m=0$,
$$
 m\le\frac{14N}{B_d(\sqrt N)}
 \le56\,\frac d{\varphi(d)}\frac N{\log(2N)}.                        \tag{3}
$$
En la última desigualdad basta $\mathcal H(\sqrt N)\ge\max(1,\frac12\log N)$. Conservaré la primera de (3) en mi ampliación.

**Productos.** Usaré $\Pi(y)=\prod_{\ell\le y}(1-1/\ell)^{-1}\asymp\log(2y)$ para $y\ge1$, con constantes absolutas. Para recordar la prueba elemental de la fuente, cada potencia $\ell^a\in(m,2m]$ aporta al menos $\log\ell$ a $\log\binom{2m}m$. La suma diádica da $\sum_{\ell^a\le y}\log\ell=O(y)$. Al escribir $\log(\lfloor y\rfloor!)$ por factores, el coste de sustituir cada piso por su valor real es por ello $O(y)$. Las potencias con $a\ge2$ cuestan $O(y)$ por convergencia de $\sum_{j\ge2}\log j/(j(j-1))$. La comparación integral da $\sum_{\ell\le y}(\log\ell)/\ell=\log y+O(1)$ para $y\ge2$. Sumación parcial da $\sum_{\ell\le y}1/\ell=\log\log y+c_0+O(1/\log y)$, y en $\log \Pi$ los términos restantes suman $O(1)$.

## 3. Cota superior del autor

Supongo $n\ge16$, suficiente para la afirmación asintótica. Para un solo $t$, la menor separación circular entre $\lfloor\sqrt n\rfloor+1$ múltiplos consecutivos, contando coincidencias, es $\le1/(\lfloor\sqrt n\rfloor+1)$. Tomando la diferencia y reduciendo se obtienen $(h,d)=1$, $1\le d\le\sqrt n$,
$$
 e=dt-h,\qquad \lambda=\max(d,n|e|)\le\sqrt n.
$$
Esta última constante es la del §3 de la primera revisión. Con solo el $2\sqrt n$ del informe inicial habría que ajustar la comparación $|v|\le N$.

Para cada clase de frecuencia incluida levanto $j$ con $|j-pt|\le p/n$. Es único por clase pues $2p/n<p$. Puede entrar más de una clase del mismo primo. En un bloque $P<p\le2P$, truncado arriba si procede, el entero $v=dj-hp$ cumple
$$
 (v,d)=1,\qquad 1\le|v|\le 4\lambda P/n,\qquad |v-pe|\le2dP/n.
$$
En efecto $p>d$, $p\nmid j$ y $(h,d)=1$. El cero exigiría $p\mid d$. Fijado $v$, los $p$ están en una sola clase coprima módulo $d$ y cada $p$ determina a $j$. Para $\lambda=d$ basta el bloque entero. Para $\lambda>d$ la última desigualdad recorta un intervalo de longitud $\le4dP/\lambda$, también con $e<0$. En ambos casos los índices de paso $d$ caben en $N=\lceil4P/\lambda\rceil+2$ enteros consecutivos. Con $P\ge\sqrt n$,
$$
 |v|\le 4P/\lambda\le N\le7P/\lambda,\qquad
 N\le4P+3<p^2.
$$
La última desigualdad usa $p>P$ y $p\ge5$. Es lícito completar el intervalo de índices para usar (3).

Tomo $P=\sqrt n\,2^i$, $i\ge0$, hasta $n$. El menor entre $N$ y la segunda cota de (3), multiplicado por $n/P^2$, da un coste por $(P,v)$ a lo sumo
$$
 \ll\frac n{\lambda P}
 \min\left(1,\frac{d}{\varphi(d)\log(2+|v|)}\right).
$$
Aquí $\log(2N)\gg\log(2+|v|)$. Al sumar primero sobre $P\ge |v|n/(4\lambda)$, la suma geométrica de $n/(\lambda P)$ es $\le8/|v|$. Vale $|v|\le4\sqrt n\le n$. Para $1\le |v|\le\log n$ se usa el uno del mínimo, con coste $O(1+\log\log n)$. Para $y\ge\log n$,
$$
 B_d(y)\le \Pi(y)\frac{\varphi(d)}d
 \prod_{\substack{\ell\mid d\\\ell>y}}(1-1/\ell)^{-1}
 \ll (\varphi(d)/d)\log(2y).
$$
Hay a lo sumo $\log d/\log y$ primos en la corrección, cuyo logaritmo es $O(\log d/(y\log y))=O(1)$. En la cola, por sumación parcial contra $1/\log(2+y)$, el término en $n$ es $O(\varphi(d)/d)$ y la integral es
$$
 \ll\frac{\varphi(d)}d \int_{\log n}^n \frac{dy}{(2+y)\log(2+y)} .
$$
Se cancela $d/\varphi(d)$. Incluir ambos signos solo duplica el coste. Esto prueba la cota superior para $M$ y por (1) para $C$. El argumento mantiene una sola aproximación de $t$ a través de todos los bloques.

## 4. Construcción local de las formas

Fijo $U$ entero grande. Los candidatos son $(u,v)$ primitivos con $1\le v\le u\le U$, de peso $u^{-2}$. Para cada primo $q\le U^2$, descarto de los residuos $r\bmod q$ aquellos que anulan $ur+v$ para algún candidato con $(2u)^4\le q$. En esos pares $u<q$ y hay un único residuo prohibido por par. Con $J=\lfloor q^{1/4}/2\rfloor$, el número de residuos excluidos satisface
$$
 s_q\le J(J+1)/2\le J^2\le\sqrt q/4
$$
y es cero si $q<16$. Elijo $r_q$ independientemente y uniformemente entre los demás residuos. Retengo los pares con $ur_q+v\ne0\bmod q$ en todos los primos sorteados.

Un par fijo sobrevive con certeza si $q\mid u$ o si $q\ge(2u)^4$. En los restantes primos tiene a lo sumo un residuo malo entre $q-s_q$. La probabilidad de sobrevivir es por tanto
$$
 \ge\prod_{q\le(2u)^4}\left(1-\frac1{q-s_q}\right)
 \gg \Pi((2u)^4)^{-1}\gg\frac1{\log(2u)} .
$$
Extender el producto a primos no sorteados, con $s_q=0$, solo rebaja esta cota. El cociente de cada factor por $1-1/q$ vale $1-s_q/((q-s_q)(q-1))$, positivo y $1-O(q^{-3/2})$. La constante implícita es absoluta.

El número de candidatos con primera coordenada $u$ es $\varphi(u)$, contando $\varphi(1)=1$. Para $S(y)=\sum_{u\le y}\varphi(u)$ se tiene $S(y)\gg y^2$ para $y\ge1$. En el cuadrado de lado $\lfloor y\rfloor$ la proporción de pares no primitivos es $\le\sum_{j\ge2}j^{-2}\le3/4$, y al menos la mitad de los primitivos cae en el triángulo. La sumación parcial de $S$ contra $g(y)=1/(y^2\log(2y))$, con $-g'(y)\ge2/(y^3\log(2y))$, da por esperanza alguna familia $\mathcal A$ con
$$
 \sum_{(u,v)\in\mathcal A}u^{-2}
 \gg\sum_{u\le U}\frac{\varphi(u)}{u^2\log(2u)}\gg\log\log U .       \tag{4}
$$
Para $q\le U^2$ el par $(r_q,1)$ atestigua admisibilidad. Para $q>U^2$ hay $r=|\mathcal A|\le U^2<q$ formas. Cada una tiene solo $q$ ceros en el plano por ser primitiva. La unión no lo cubre. La prueba no requiere independencia entre sucesos de supervivencia de pares diferentes.

## 5. Entrada externa y conclusión del autor

Usé como teorema externo aceptado el [teorema 1.6, p. 5, de Tao y Teräväinen, versión 4](https://arxiv.org/abs/2107.02158v4), *Quantitative bounds for Gowers uniformity of the Möbius and von Mangoldt functions*, 9 de noviembre de 2023. Cotejé el enunciado, su contexto y §9 en el texto extraído facilitado, SHA-256 `66078a398d313d689ce0565ea4fed0494ebc240ed03f7d37c6c2a77968f4d44d`. La huella comunicada del PDF es `dc916d4f5e6488f8fc57900db468e7e4ae6cc8317cd1ce55207d8c90563f2bbc`. No cotejé directamente el binario ni reconstruí la demostración externa o sus referencias. Los autores señalan tras su teorema 1.4 la dependencia de [33], de Manners. Solo se usa que el error es de orden inferior para sistemas fijos.

En dimensión dos, con $N,r,B$ enteros positivos, la hipótesis es una lista de $r$ formas afines enteras $\psi_i$ con vectores lineales de norma $\le B$, independientes **dos a dos**, y constantes de módulo $\le BN$. Para un cuerpo convexo $\Omega\subset[-N,N]^2$ el resultado es
$$
 \sum_{(d,k)\in\Omega\cap\mathbb Z^2}\prod_i\Lambda(\psi_i(d,k))
 =\operatorname{vol}\big(\Omega\cap\{\psi_i>0\ \forall i\}\big)
  \prod_q\beta_q+O_{r,B}\big(N^2(\log\log N)^{-c}\big),
 \qquad c=c_{r,B}>0,
$$
con $\Lambda$ extendida por cero a los enteros no positivos y
$$
 \beta_q=(1-1/q)^{-r}\,
 q^{-2}\#\{(d,k)\bmod q:\psi_i(d,k)\ne0\bmod q\ \forall i\}.
$$
Aquí $B$ designa el parámetro llamado $L$ en el teorema. Para $\psi_i=ud+vk$ en (4) tomo $B=2U$, término constante cero, $N=2X$ para $X$ entero, y
$$
 X\le d\le2X,\qquad X/100\le k\le X/2.                             \tag{5}
$$
La caja es convexa de área $49X^2/100$. Todas las formas están entre $X$ y $(5/2)UX$. Los vectores primitivos distintos del primer cuadrante son dos a dos independientes sobre $\mathbb Q$. En un primo $q$ donde hay $s$ rectas distintas de ceros, su unión tiene $1+s(q-1)$ elementos, pues todas contienen el origen y ninguna pareja distinta comparte otro punto. El factor es positivo por §4 incluso si dos rectas coinciden. Para $q>U^2$ los determinantes no nulos tienen módulo menor que $q$, luego $s=r$ y
$$
 \beta_q=(1-1/q)^{-r}\big(1-r/q+(r-1)/q^2\big)=1+O_r(q^{-2}).
$$
Así el producto es convergente y estrictamente positivo. El factor local pide unidades módulo $q$, no basta excluir los múltiplos de $q^2$.

Para una forma hay $O_U(\sqrt X\log X)$ potencias primas propias posibles, sumando sobre exponentes desde $2$ hasta $\log_2((5/2)UX)$. Cada nivel tiene $O(X)$ puntos enteros en la caja por fijación de una coordenada. Cada igualdad de dos formas también cuesta $O(X)$ puntos por no ser idénticas. Tras unir y ponderar por $O_U((\log X)^r)$ el coste es $o_U(X^2)$ para el sistema fijo. El término principal positivo deja $\gg_{\mathcal A} X^2/(\log X)^r$ pares con todas las formas primas distintas para **cada** $X$ suficientemente grande en función del sistema. Esto justifica el insumo del autor. La observación 9.3 del artículo no da aquí una estimación uniforme en $U$ creciente.

Para tales $d,k$ se tiene $(d,k)=1$, pues el máximo común divisor divide a un primo $p=ud+vk>d$ y es $\le d$. Incluso basta una forma. Elijo $1\le h<d$ con $hk\equiv-1\bmod d$. Entonces
$$
 d<p\le 2ud,\quad j=(hp+v)/d\in\{1,\ldots,p-1\},\quad
 j/p-h/d=v/(dp)\in(0,1/d^2].
$$
La integridad se sigue de $hp+v\equiv v(hk+1)\equiv0\bmod d$. Además $hp+v\le(d-1)p+v<dp$ y $vd\le ud<p$. Con $n=d^2$ y $U$ fijo estos $p$ cumplen $\sqrt n<p\le n^b$ para $b>1/2$ fijo y $d$ grande. El peso de ese arco es $\ge\frac14\sum_{\mathcal A}u^{-2}$.

Para verificar también el indicador del autor divido en ocho sectores semiabiertos las fases $hx/d\bmod1$ para $1\le x\le\lfloor n/16\rfloor$. El sector más poblado define $Y$ de tamaño $\ge\lfloor n/16\rfloor/8$. Al pasar a $jx/p$ el desplazamiento es positivo de tamaño $\le1/16$, luego todas las fases de $Y$ para esa frecuencia caben en un arco de longitud $3/16$, incluso si atraviesa cero. Proyectar sobre la dirección central da $|F(j/p)|\ge|Y|\cos(3\pi/16)$ para $f=1_Y$. Por (1), $Q(1_Y)/E1_Y\gg\sum_{\mathcal A}u^{-2}$. Tomar primero $U$ grande y después $X$ demuestra la falta de cota absoluta que afirmó el autor. Hasta aquí llega mi dictamen sobre su prueba.

## 6. Ampliación del revisor a todos los tamaños

**Equivalencia determinista.** Para cualquier $\mathcal P$ de §1 se tiene
$$
 \frac{M}{128}\ \le\ C_{\rm ind}\ \le\ C\ \le\ 14M .               \tag{6}
$$
La primera desigualdad vale incluso al exigir al indicador tamaño exactamente $\lceil n/64\rceil$. Tomo un $t$ que maximiza $M(t)$. Entre $x=1,\ldots,\lceil n/8\rceil$ escojo $\lceil n/64\rceil$ con parte fraccionaria de $tx$ en un mismo octante. Para cada frecuencia $\theta$ del arco elijo el levantamiento con $|\theta-t|\le1/n$. Las fases $\theta x$ admiten los representantes reales
$$
 \{tx\}+x(\theta-t),\qquad x\in Y.
$$
El primer sumando oscila a lo sumo $1/8$ y el segundo a lo sumo $(\lceil n/8\rceil-1)/n\le1/8$. El centro del intervalo de fases puede depender de la frecuencia. La proyección sobre ese centro da $|F(\theta)|^2\ge |Y|^2/2$. Por (1) se obtiene $Q(1_Y)/E1_Y\ge M|Y|/(2n)$, como se quería.

**Todo $n$ grande.** Fijados $U$ y su familia, para cada entero $n$ tomo $X=\lceil\sqrt n\rceil$ en (5). Para todo $n$ suficientemente grande en función del sistema se pueden hallar $d,k$ en esa caja. Ahora
$$
 \sqrt n\le X\le d<p\le(5/2)uX\le5u\sqrt n,\qquad
 0<j/p-h/d\le1/d^2\le1/n,\qquad n/p^2\ge1/(25u^2).
$$
Para todo $b>1/2$ fijo, eventualmente $5U\sqrt n\le\min(n,n^b)$. Por (4) y (6), dado cualquier umbral primero se fija $U$ que lo supera con las constantes indicadas, y después se toma $n$ arbitrario a partir de un umbral que depende de $U,b$. Esto prueba $M,C_{\rm ind},C\to\infty$ para la familia de todos los primos $\sqrt n<p\le\min(n,n^b)$. Para cada umbral el testigo usa solo primos de masa recíproca $\le U^2/\sqrt n$.

## 7. Ampliación del revisor a ventanas de anchura variable

Para reales $1\le L<H$ tomo **todos** los primos $L\sqrt n<p\le\min(n,H\sqrt n)$. Pongo
$$
 R(L,H)=1+\log\frac{\log(2H)}{\log(2L)}.
$$
Hay constantes absolutas $c_1,c_2>0$ tales que
$$
 M\le c_2 R(L,H)\quad(n\ge2),\qquad
 M\ge c_1 R(L,H)\quad(n\ge n_0(L,H)).                              \tag{7}
$$
La primera es uniforme incluso con extremos variables. La segunda se afirma para cada par fijo de extremos. Por (6) ambas se transfieren a $C$ y $C_{\rm ind}$ cambiando constantes. El umbral de la segunda puede crecer con $L$ y con $H$, incluso al hacer $H-L$ pequeño.

### 7.1. Conservar la suma coprima hasta el final

Sea $\Pi_d(y)=\prod_{\ell\le y,\,\ell\nmid d}(1-1/\ell)^{-1}$. Por (2), para todo $d\ge1$, $y\ge1$,
$$
 \Pi_d(y)\ge B_d(y)\ge \frac{\mathcal H(y)}{\Pi(y)}\Pi_d(y)\gg \Pi_d(y).
$$
Aquí $\mathcal H(y)\asymp\log(2y)$ por comparación integral. Para $1\le x\le y$,
$$
 \frac{B_d(y)}{B_d(x)}
 \ll \frac{\Pi_d(y)}{\Pi_d(x)}
 \le \frac{\Pi(y)}{\Pi(x)}
 \ll \frac{\log(2y)}{\log(2x)} .                                    \tag{8}
$$
En particular $B_d(y)\ll B_d(\sqrt y)$, sin condición como $y\ge\log n$.

Para $n\ge16$ repito §3 con $P=L\sqrt n\,2^i$, sin bloques si la familia es vacía. En los bloques con aportes se tiene $P<H\sqrt n$, $|v|\le4H$ y $N\ge4P/\lambda\ge4L$, además de $N\ge|v|$. Uso la primera cota de (3). Por (8),
$$
 B_d(\sqrt N)\gg B_d(N)\ge B_d(\max(L,|v|)).
$$
Tras multiplicar por $n/P^2$, usar $N\le7P/\lambda$ y sumar la misma serie geométrica en $P$, el coste de cada determinante es
$$
 \ll \frac{1}{|v| B_d(\max(L,|v|))}.
$$
Para un signo, los $1\le |v|\le L$ coprimos con $d$ aportan en esta mayoración a lo sumo $B_d(L)/B_d(L)=1$. Para la cola, escribo $w=|v|$ y reincorporo los no coprimos con incremento nulo. Resulta
$$
 \sum_{L<w\le4H}\frac{B_d(w)-B_d(w-1)}{B_d(w)}
 \le \log\frac{B_d(4H)}{B_d(L)}
 \le O(1)+\log\frac{\log(2H)}{\log(2L)}.
$$
La primera comparación integra $1/x$ entre dos sumas sucesivas y la última usa (8) y $\log(8H)\le3\log(2H)$. El otro signo cuesta lo mismo. Los $n<16$ tienen una cota trivial absoluta. Esto prueba la primera mitad de (7). Para $L=1,H=\sqrt n$ recupera la cota del autor. Si $L=n^{a-1/2}$ y $H=n^{b-1/2}$ con $1/2<a<b\le1$, da en particular una cota absoluta por un múltiplo de $1+\log((b-1/2)/(a-1/2))$.

### 7.2. Término creciente con extremos fijos

En §4 restrinjo los candidatos a $D=\lceil L\rceil\le u\le U=\lfloor H/5\rfloor$. La protección en cada primo solo puede requerir menos exclusiones. Para $U\ge D$, la sumación parcial del mismo §4 da
$$
 \sum_{D\le u\le U}\varphi(u)g(u)
 = S(U)g(U)-S(D-1)g(D)+\int_D^U S(y)(-g'(y))\,dy
 \ge c_3\log\frac{\log(2U)}{\log(2D)}-O(1).
$$
En efecto $S(D-1)\le D^2$. Las constantes en esta estimación de la suma son absolutas. Para $H\ge100$, $\log(2U)\ge\frac12\log(2H)$, y siempre $\log(2D)\le2\log(2L)$. Si $U<D$ o $H<100$, $R(L,H)$ está acotada absolutamente. Para $R(L,H)$ suficientemente grande se obtiene así una familia no vacía de peso $\gg R(L,H)$. En la caja de §6 los primos cumplen
$$
 L\sqrt n\le uX<ud+vk\le5U\sqrt n\le H\sqrt n .
$$
Al crecer $n$ con los extremos fijos quedan también bajo $n$. El mismo arco, con peso $\ge\frac1{25}\sum u^{-2}$, da la cota inferior requerida cuando $R(L,H)$ supera una constante absoluta.

### 7.3. El término constante incluso en una ventana estrecha

Fijo $A=\lceil L^2\rceil$ y $\delta=\min(H-L,L)/4>0$. Uso las $A$ formas $p_i=k+id$, $1\le i\le A$, en la caja
$$
 (L+\delta)\sqrt n\le k\le(L+2\delta)\sqrt n,\qquad
 \frac{\delta\sqrt n}{2A}\le d\le\frac{\delta\sqrt n}{A}.           \tag{9}
$$
Es convexa, de área $\delta^2n/(2A)$. En el teorema externo tomo $N=\lceil2L\sqrt n\rceil$, $B=A+1$. La caja cae en $[-N,N]^2$, tiene área comparable a $N^2$ para $L,H$ fijos y las formas son positivas de orden $N$. Sus vectores $(i,1)$ son primitivos y dos a dos independientes, y $(d,k)=(0,1)$ módulo cada primo evita todos los ceros. Para $q>A$ las rectas son distintas. Se aplica el razonamiento de §5, incluida la eliminación de potencias propias, y existen tales $d,k$ con todos los $p_i$ primos distintos para todo $n$ suficientemente grande según $L,H$.

Se tiene $d>1$ eventualmente y
$$
 L\sqrt n<p_i\le(L+3\delta)\sqrt n<\min(H,2L)\sqrt n.
$$
Como antes $(d,k)=1$, tomo $hk\equiv-1\bmod d$ con $1\le h<d$, $j_i=(hp_i+1)/d\in[1,p_i-1]$. El centro $h/d$ puede estar demasiado lejos. Elijo $t=j_1/p_1$. Como $j_i/p_i=h/d+1/(dp_i)$, la extensión total de las frecuencias es
$$
 \frac{j_1}{p_1}-\frac{j_A}{p_A}
 =\frac{p_A-p_1}{d p_1 p_A}
 =\frac{A-1}{p_1p_A}<\frac1n .
$$
La última desigualdad usa $A-1<L^2$ y vale también para $A=1$. Todas entran en el arco y su peso es $\ge A/(4L^2)\ge1/4$. Junto con §7.2 queda la segunda mitad de (7).

**Orden de límites.** Para $L\ge1$ fijo y $H(n)>L$, las tres constantes divergen si y solo si $H(n)\to\infty$. Si esto ocurre, dado un umbral se elige un $H_0$ fijo que lo supere en (7), se exige $n\ge n_0(L,H_0)$ y se usa inclusión de la ventana fija cuando $H(n)\ge H_0$. Una subsucesión con $H(n)$ acotada impide la divergencia por la cota superior. Por el mismo argumento las constantes son acotadas si y solo si $H(n)$ queda acotada. Por ejemplo, para $L=1$ y $H(n)=\log n$, la suma de recíprocos de toda la ventana tiende a cero por §2 y las tres constantes divergen. Ningún argumento aquí da una cota inferior de orden $\log\log n$ para la banda completa.

## 8. Evidencia y relevo

[Control independiente](control.py), SHA-256 `5e54ac29b0da2e76c07dbac5addb9c1ae4893c5f51f6b059cdc2c9c400633715`. Usa solo Python estándar con enteros y fracciones, sin importar otros controles. Desde la raíz de la copia, Python 3.12.14, para cada `F` de la tabla ejecuté los cuatro comandos siguientes.

~~~sh
python3 -B "$F"
python3 -B "$F" --self-test
python3 -B -O "$F"
python3 -B -O "$F" --self-test
~~~

| F | SHA-256 de la salida positiva |
|---|---|
| `research/reviews/frontera_altos/control.py` | `cd187b25b529892b6467ecb4ff38069b89d3b4924480ce73ae748bc0adca0c64` |
| `research/reviews/criba_altos/control.py` | `e1ded9b76d3e0950fb5789b3d7da9cb977fad4b1bfc0f072fe96bf424a211b80` |
| `research/packets/poisson_altos/verificar.py` | `4daff635718e683a0b9bf4856d0401c7851cbd01546b1936a483d99c9c95df15` |

Códigos 0, 10, 0, 10 en los tres casos, sin salida de error y con salidas idénticas con y sin `-O`. Los dos últimos coinciden con las huellas citadas en la revisión y el [recibo de B-163](../../packets/poisson_altos/gate0_receipt.json). El control de `dictamen_criba` reproduce 40 formas admisibles y, en un ensayo distinto, 26 primas. Su falsación afecta a las marginales de (7) de B-163. La del control original de B-163 omite la clase del representante. Ninguna de esas dos falsaciones ensaya los factores locales del teorema externo. Para ello añadí esta tercera.

~~~text
CONTROL_OK anchas=369 arcos=1992 bordes_dobles=102 coincidencias=52 corta=5130 dobles=1805 empates=9 envueltos=2 estrechas=3 fases=2622 formas=45 incrementos=6392 indicadores=384 larga=12073 negativos=15608 obstrucciones=1 planos=64 positivos=13720 potencias=24 productos=1440 protegidos=48 separaciones=53
VIOLATION: unidades módulo 4 obtenidas 9 esperadas 4
~~~

* El barrido para $n=17,25,26,49,67,81$ considera la banda completa y $2\sqrt n<p\le3\sqrt n$. Deslizar un arco hasta que su borde izquierdo toque la primera frecuencia conserva las ya incluidas. Basta ese conjunto de arcos para hallar el máximo. Se contrasta el barrido circular con la inclusión por enteros, se conserva $\sqrt n$ exacta mediante cuadrados y se ensayan ambas ramas de $\lambda$, los signos y los techos. Para cada arco de peso máximo escogido se contrasta el indicador construido en §6.
* Los productos y las sumas se ensayan también con un módulo divisible por todos los primos menores de 140. Se cuentan localmente los ceros de cada recta y se contrasta su unión con las direcciones por determinantes. Para $q\le47$ se enumera además el plano. Las formas $(1,1),(2,1),(3,2)$ cubren por sus ceros todo el plano módulo dos, aunque sean primitivas y distintas. Las formas $d+k,2d+k$ son simultáneamente unidades solo en $(d,k)=(0,1)$ módulo dos y en sus cuatro levantamientos módulo cuatro. La mutación admite también el residuo dos y arroja nueve pares, pues la matriz tiene determinante $-1$. El control exige las unidades.
* Por esperanzas condicionales se seleccionan familias en cuatro triángulos. Para tres de ellas se buscan y encuentran testigos primos en (5) para $X=18,48,120$, y se recorre cada entero de $(X-1)^2<n\le X^2$ en las tres cajas. En la prueba de (9) tomo $L=2,H=5/2$, $n=265^2-1,265^2,265^2+1$ y $d=6,k=595$. Los primos $601,607,613,619$ quedan todos fuera del arco centrado en $h/d$ y todos dentro al centrarlo en $j_1/p_1$. Se cotejan la proyección por la anchura de las fases y el cociente $Q(1_Y)/E1_Y$ de B-163 (4) por recuento en residuos. Los ensayos finitos no certifican el teorema externo ni la divergencia.

La ruta inicial coincidía con el informe histórico de B-88. Tras detectar que el borrador lo había sustituido en la copia de trabajo, restauré exactamente el original de la base y acordé con el orquestador la carpeta nueva `frontera_altos`. La huella del informe histórico en disco y en la base coincide, `672256f059394581da62aceb2dc115b8a58ff25bebdeb9b3cfdb5862a5b835a3`. `git diff --exit-code -- research/reviews/frontera` no mostró diferencias. `git status --short` solo indicó la carpeta nueva. Pasaron `git diff --check` y `python3 -B tools/check_public.py` con 1642 archivos, 322 módulos, 157 lemas y objetivos, 28 investigaciones y 5 reservas. Cotejada la referencia local `c61dc0d98a6a49634b8290fa09ce8ef635b4b799`, versiones 19/5/29, sin cambios en las fuentes de la tabla de §1 ni en la reserva de B-169. No ejecuté Lean ni la verificación global.

**Alcance para el #688.** El ejemplo impide prolongar hasta la raíz una estimación cuadrática uniforme con constante absoluta. Su masa recíproca puede tender a cero. No refuta por sí solo las pruebas en norma uno de B-163, la ley conjunta tras recortar extremos ni una estimación para el segundo momento por otro método. Tampoco impone que una asignación de clases libres acierte ofertas de masa positiva. Las dos preguntas originales siguen abiertas y la cota general de primer orden permanece en $1/e$.

**Primer paso siguiente.** Revisar por separado (6) y (7), en especial el cambio de centro de §7.3 y el truncamiento de los factores de $d$ en §7.1. Para las aplicaciones, medir en cada banda $L\sqrt n<p\le H\sqrt n$ el menor coste entre la criba con factor $R(L,H)$ y el recuento trivial por su masa recíproca. Las ventanas estrechas de §7.3 permiten comprobar qué parte de un control de discrepancias necesita el peso cuadrático y qué parte admite el recorte por masa.
