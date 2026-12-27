# B-172 · Dictamen independiente sobre las ternas y la información del prefijo

Codex, «lectura_tuplas», 26 de diciembre de 2026. Revisión matemática de [B-172](../../packets/ofertas_prefijo/informe.md), §§9.1–9.2, 9.4 y su aplicación en §10. El productor es «ofertas_prefijo». El antecedente de listas fijas [B-171](../../packets/ofertas_fijas/informe.md) es del orquestador.

**Dictamen favorable con precisiones.** Reconstruí (22)–(28) y los cinco márgenes de §9.4. Se requiere $d_0>0$ fijo. En la variante de información mutua conviene aplicar (12) a un suceso que incluya el exceso de masa antes del recorte. Si el orden de lotes se mantiene privado, el éxito de la jugada recortada podría depender de ese orden. El §3 detalla la justificación sin añadir información al canal. La transferencia es uniforme en los datos fijados antes de promediar en $h$. Quedan abiertas la existencia de las políticas de la tabla y las dos preguntas del #688. El §7 de este dictamen es una propuesta de autor pendiente de revisión independiente.

**Pregunta y prueba adversa.** ¿Puede una política identificar las raras traslaciones desfavorables o cambiar los menús al observar que faltan respuestas? Ensayé primero la independencia de dos aceptaciones al restringir las traslaciones, después las repeticiones de la pareja inicial en posiciones distintas y, por último, consultas tardías con orden privado. El criterio de parada era reconstruir cada implicación en su escala y orden de decisión o exhibir la primera que fallase.

## 1. Hipótesis y entradas comprobadas

Sean $u=37/100$, $v=99/200$, $P=\{p\text{ primo}:n^u<p\le n^v\}$, $I=\{1,\ldots,n\}$, $\alpha=n^{-1/300}$ y $m_p=\lfloor\alpha p\rfloor$. El adversario fija al principio una partición en lotes ordenados. Muestra simultáneamente los menús del lote, cada uno de tamaño al menos $m_p$, antes de conocer sus respuestas. Las semillas iniciales de ambos lados son independientes. Fijo para toda la prueba el recorte local a los $m_p$ primeros residuos de cada menú en orden creciente. En cada primo el jugador elige irrevocablemente una clase ofrecida o lo omite. La masa de los retenidos $A$ debe cumplir $s_A=\sum_{p\in A}1/p\le 3\alpha/10$.

Para un perfil sobre $R\subseteq P$ escribo $D_R(x)$ para su grado, $E$ para la media en $I$, $w_R=E(D_R-1)_+$, $B(k)=\binom{k}{2}-(k-1)_+$ y $J_R=E B(D_R)$. El mínimo libre $w_*$ se toma en todo $P$. La garantía (21) es $d_0 J_A\le\alpha^3$, pues $n\alpha^3=n^{99/100}$. Las implicaciones globales suponen una política por **cada** tamaño suficientemente grande. No requieren $w_*=o(1)$.

* Cada potencia prima en $(m,2m]$ aporta al menos el logaritmo de su primo a $\log\binom{2m}{m}$. La suma diádica da $\sum_{p^k\le y}\log p=O(y)$ y, separando en $\sqrt y$, $\pi(y)\ll y/\log y$. En $\log(\lfloor y\rfloor !)$ sustituir $\lfloor y/p^k\rfloor$ por $y/p^k$ cuesta $O(y)$. Tras dividir por $y$ las potencias de orden $\ge2$ cuestan $O(1)$ por comparación con $\sum_{j\ge2}\log j/(j(j-1))$. Así $\sum_{p\le y}(\log p)/p=\log y+O(1)$. Por sumación parcial contra $1/\log y$, la masa en $(n^a,n^b]$ es $\log(b/a)+O_a(1/\log n)$ con $0<a<b\le1$ fijos.
* Pongo $s_n=s_P$, $s=\log(v/u)$ y $N=|P|\ll n^v/\log n$. Para un tramo de $r$ enteros la cuenta de parejas distintas es $\le r s_R^2/2+\binom{N}{2}$ por el resto chino. En $I$, $E D_R=s_R+O(N/n)$ y $E\binom{D_R}2=s_R^2/2+O(N^2/n+n^{-u})$ porque la diagonal cuesta $\sum_{p\in P}p^{-2}\le n^{-u}s_n$. Por tanto $E D_R^2=O(1)$ y $J_R=s_R^2/2-w_R+o(\alpha^3)$. La estimación $N^2/n\ll n^{-1/100}/\log^2 n$ conserva el factor logarítmico necesario. Reemplazar $s_n$ por $s$ solo dará $o(1)$ dentro del coeficiente que después se multiplica por $\alpha^3$.

Para $H=\lfloor n^{199/200}\rfloor$, $h$ uniforme en $\{0,\ldots,H-1\}$, un perfil $b$ en $R$ y menús recortados fijos, pongo $F_p(h)=1_{\{b_p+h\bmod p\in M_p\}}$, $\theta_p=m_p/p$ y $g_p=F_p-\theta_p$. Es la media de período la que centra $g_p$. Para $Q=\lceil n^v\rceil$ y $K=1+3Q^2/H$ se obtiene
$$
 \mathbb E_h\Big|\sum c_p g_p\Big|^2
 \le K\sum |c_p|^2\theta_p(1-\theta_p),\qquad
 \sum|\mathbb E_h V g_p|^2\le K\alpha\,\mathbb E_h|V|^2.
$$
En efecto las frecuencias no nulas $j/p$ están separadas en el círculo por $1/Q^2$. Con $T=Q^2$ se amplía el intervalo en $T$ enteros a cada lado y se promedian sus traslados por $[-T,T]$. El mayorante tiene masa $H+2T$ y módulo de Fourier fuera del cero $\le1/(4(2T+1)\|y\|^2)$ por las dos sumas geométricas. En cada sentido la distancia al vecino $k$ hasta media vuelta es $\ge k/T$. La suma por fila fuera de la diagonal es $\le T$ por $\sum k^{-2}\le2$. Desarrollar el cuadrado, usar $2|ab|\le |a|^2+|b|^2$ y aplicar Parseval da la primera cota. Dualidad y $\theta_p\le\alpha$ dan la segunda. Así se recupera (23) con $K=1+o(1)$.

Para $A_h=\{p\in R:F_p(h)=1\}$ la media $\mathbb E_h|s_{A_h}-\sum\theta_p/p|^2$ es $O(\alpha n^{-u})$. El centro es $\le\alpha s_n$. Como $s<0{,}3$, la probabilidad de masa superior al límite es $O(n^{-u}/\alpha)=o(n^{-\lambda}/\log n)$ para todo $0\le\lambda<2(v-u)=1/4$. Se puede sustituir $0{,}3$ por cualquier constante estrictamente mayor que $s$.

## 2. Reconstrucción de (24)–(26) en un conjunto raro

Se fijan $R$, el origen $b$ y la tupla recortada **antes** de promediar en $h$. Pueden depender de $n$ y entre sí. Para $0\le\lambda<1/4$ fijo sean $d=v-\lambda/2$, $R_0=R\cap(0,n^d]$, $D_0=D_{R_0}$, $M=\lceil C n^d/\log n\rceil\ge |R_0|$ y $L=\lceil10\log(2n)\rceil$.

En cada posición con $k\ge3$ aciertos de $R$, marco el mínimo $p$ **en esa posición**. Cada pareja $q<l$ del resto da una terna $(p,q,l)$. Son $B(k)=\binom{k-1}{2}$. La terna determina el origen porque $pql>n$ por $3u>1$. La pareja inicial puede repetirse en muchos puntos.

1. Al exigir $x\le n-H$ se sacrifican $\le Hs_n^2/2+\binom{N}{2}=o(n)$ ternas. Este descarte se hace en el perfil original, antes del factor $\alpha^3$.
2. Si $q>n^d$, también $l>n^d$. Para cada pareja y posición el primer primo es único. Se descartan a lo sumo $n\log^2(v/d)/2+o(n)$ ternas por la cuenta de parejas altas, cero cuando $d=v$.
3. En las que quedan, $p,q$ son bajos. Si $D_R>L D_0$, como máximo hay $D_0D_R<D_R^2/L$ posibilidades en ese punto. El tercer coste es $O(n/L)=o(n)$.

Queda un conjunto $\mathcal E$ de tamaño $\ge n(J_R-\log^2(v/d)/2-o(1))$ y $O(n)$. Para $a_{pq}=\#\{l:(p,q,l)\in\mathcal E\}$, se suma $LD_0$ **sobre todas** las posiciones de intersección de $p,q$. Ambas etiquetas se cobran en cada posición. Cada otra etiqueta baja aparece a lo sumo una vez en la intersección, de nuevo por $3u>1$. Luego
$$
 a_{pq}\le L\big[2(n/(pq)+1)+M\big]\ll LM
$$
porque $1-2u<d$. Al sumar sobre los posibles segundos primos bajos, $a_p=\sum_q a_{pq}\ll LM^2$. Como $\sum a_{pq}=\sum a_p=|\mathcal E|$, resulta $\sum a_{pq}^2\ll LMn$ y $\sum a_p^2\ll LM^2n$. Esto comprueba (24) también en el caso $R\ne P$.

Sea $Y$ cualquier indicador en $h$, $\pi=\mathbb E_h Y\ge n^{-\lambda}/\log n$ y $S=\sum_{p\in R_0}F_p$. Descomponiendo $S=\sum\theta_p+\sum g_p$ y acotando $Y\le1$ en el término de varianza,
$$
 \mathbb E_h Y S^2\ll\pi\alpha^2 M^2+\alpha M\ll\pi\alpha^2M^2,
 \qquad \mathbb E_h Y S\ll\pi\alpha M.
$$
En efecto $\pi\alpha M\to\infty$ por $d-\lambda>1/300$, y la segunda cota es Cauchy. Esta absorción admite $R_0$ vacío, pues $M$ es una cota exterior.

Escribo $\langle f,g\rangle=\mathbb E_h(fg)$, $u_{pq}=\sum_{l:(p,q,l)\in\mathcal E}\theta_l$ y $v_p=\sum_q\theta_q u_{pq}$. En la sustitución $l,q,p$ las tres diferencias totales son, respectivamente,
$$
 \sum_{\mathcal E}\langle YF_pF_q,g_l\rangle,\qquad
 \sum_{p,q}u_{pq}\langle YF_p,g_q\rangle,\qquad
 \sum_p v_p\langle Y,g_p\rangle .
$$
Por Cauchy y la criba dual sus cuadrados se acotan así.

| Etiqueta | Coste cuadrático de los pesos | Suma de cuadrados de productos escalares | Cota del cuadrado total |
|---|---:|---:|---:|
| $l$ | $\lvert\mathcal E\rvert\ll n$ | $\ll\alpha\mathbb E_h[Y\binom S2]$ | $\ll n\pi\alpha^3M^2$ |
| $q$ | $\sum u_{pq}^2\ll\alpha^2 LMn$ | $\ll\alpha\mathbb E_h[YS]$ | $\ll n\pi\alpha^4 LM^2$ |
| $p$ | $\sum v_p^2\ll\alpha^4 LM^2n$ | $\ll\pi\alpha$ | $\ll n\pi\alpha^5 LM^2$ |

En la primera línea se aplica la criba para cada par $p,q$ fijo, pues cada $l$ puede aparecer a lo sumo una vez para ese par aunque haya muchos $l$ distintos. En la segunda se agrupan todos los $l$ antes de cribar en $q$. En la tercera se agrupan ambos índices. En las tres se usa $Y^2=Y$. Aplicar el resto chino como si $h$ siguiera uniforme al condicionar en $Y$ sería inválido.

Al dividir por $(\pi n\alpha^3)^2$ la primera cota es $O(1/\log n)$ porque $2d+\lambda=99/100$. Las dos siguientes añaden los factores $L\alpha$ y $L\alpha^2$, respectivamente. Cada $\theta_p=\alpha(1+O(n^{-u}/\alpha))$. Para $T(h)=\sum_{\mathcal E}F_pF_qF_l$ esto da uniformemente
$$
 \mathbb E_h[YT]=\pi\alpha^3|\mathcal E|+o(\pi n\alpha^3).
$$

Bajo una misma traslación, los orígenes conservados siguen en $I$ y permanecen distintos. Cuando el primer primo se pierde, ese origen no cobra. Cuando se conserva, solo se cobran parejas de otros aciertos retenidos, dentro de $B$ del nuevo grado. Así $T(h)\le n J_{A_h}$. Tomando $Y$ como el indicador de
$$
 T(h)<n\alpha^3\big(J_R-\log^2(v/d)/2-\epsilon\big)
$$
con $\epsilon>0$ fijo, la estimación anterior sería incompatible con $\pi\ge n^{-\lambda}/\log n$ eventualmente. Esto da (26) y también la cota más directa sobre $T$ requerida después en (28). Una cota solo para el promedio sin $Y$ no daría esta conclusión.

## 3. De las tuplas fijas al juego causal

Tomo $R=P$ y un minimizante libre fijo $b$. Entonces $J_P=s^2/2-w_*+o(1)$. Un solo $h$ privado basta para toda la partida. El jugador acepta $b_p+h$ módulo $p$ si aparece en el recorte local y la nueva masa está permitida. En otro caso omite. Dentro del lote usa un orden fijo. Esta regla usa únicamente el historial y la oferta presente.

Si (22) falla por una cantidad fija en una subsucesión, para $\epsilon$ menor que ese margen, (26) implica en cada tupla fija, salvo una excepción de probabilidad $O(n^{-\lambda}/\log n)$, las dos propiedades siguientes. La masa de todos los aciertos está dentro del límite y $J_{A_h}>\alpha^3/d_0$. Con esa masa nunca se recorta una aceptación, por positividad de los sumandos. Una unión sobre las $O(n^\lambda)$ tuplas completas posibles, tras fijar toda la semilla del adversario, tiene error $o(1)$ uniforme. Se puede entonces promediar en esa semilla. La regla viola (21) con probabilidad tendente a uno, lo que excluye tanto una garantía universal como una de probabilidad $1-o(1)$ contra cada sucesión de jugadores causales. Así
$$
 \liminf_n w_*\ \ge\ s^2/2-\log^2(v/(v-\lambda/2))/2-1/d_0 .
$$
El coste se refiere a tuplas completas de la partida. Para $n^{o(1)}$ tuplas vale el resultado con cada $\lambda>0$ fijo suficientemente pequeño y se pasa luego a cero. La demostración no toma $R$ ni $b$ como funciones del $h$ que se promedia.

**Información mutua.** Supóngase en cambio $\limsup \mathcal I(h\,;\mathcal M)/\log_2 n\le\lambda$ en la partida real con esta regla. Bajo el mismo fallo estricto se puede aumentar $\lambda$ a $\lambda'<1/4$ conservando un margen por continuidad. Para la tupla $\mathcal M$ de menús indexados por primo defino el suceso
$$
 C=\{s_{A_h}>3\alpha/10\}\ \cup\ \{d_0 J_{A_h}\le\alpha^3\},
$$
usando **todos** los aciertos antes del recorte de masa. El cumplimiento real de (21) implica $C$ para cualquier orden. En la ley producto de las marginales de $h$ y $\mathcal M$, por la cota uniforme para cada tupla, $C$ tiene probabilidad $\le z=O(n^{-\lambda'}/\log n)$. Si su probabilidad real es $r$, agrupar $C$ y su complemento en la divergencia entre la ley conjunta y esa ley producto da $\mathcal I\ge r\log_2(1/z)-1$ por convexidad y entropía binaria $\le1$. Una garantía real $1-o(1)$ contradice la hipótesis. No se condiciona en la hoja observada para aplicar la criba.

La envolvente $C$ evita una ambigüedad. Para $n=625$, $P=(11,13,17,19,23)$ en orden creciente, el perfil $b=(0,2,0,0,4)$ alcanza $nw_*=17$ por enumeración de los 1 062 347 perfiles. Con menús de todos los residuos no nulos y $h=1$ se ofrecen los cinco aciertos $(1,3,1,1,5)$ y su masa conjunta supera el límite. Con lotes unitarios el orden creciente omite el 23 y da $nJ=3$ en los puntos $1,419,562$. El decreciente omite el 11 y da $nJ=2$ en $120,419$. Con $d_0=222$ incluso el cumplimiento de (21) difiere. Si solo se conocen $(h,\mathcal M)$ y el orden es privado, el éxito tras el recorte no queda necesariamente determinado. El ejemplo concierne al uso literal del suceso en (12) y deja intacta la conclusión mediante $C$.

## 4. Consultas de respuestas con omisiones

La única información sobre respuestas anteriores son las consultas a etiquetas de lotes ya cerrados. Una consulta observa la clase o la omisión. Su instante, la etiqueta y los menús posteriores pueden depender de lo ya consultado y de las monedas privadas. Se cuenta un máximo de $m\le n^a$ consultas en toda la partida, $u\le a<v$ fijo. No hay un codificador que escoja la próxima etiqueta tras leer otras respuestas.

**Política determinista.** Simulo la omisión universal, una historia legal. Sean $Q$ las etiquetas leídas al menos una vez y $R=P\setminus Q$. Esta simulación fija la tupla. Si en $Q$ se mantiene la omisión, toda modificación legal en $R$ reproduce el camino por inducción en las consultas, incluidas las repetidas y tardías. Las respuestas en $R$ pueden prepararse antes de jugar, pues la política es conocida y determinista. Esta construcción no autoriza a cambiar respuestas ya dadas en la partida real.

Para $0<\eta<v-a$ fijo,
$$
 s_Q\le\log((a+\eta)/u)+o(1)+m n^{-a-\eta}.
$$
Se toma primero $n\to\infty$ y luego $\eta\downarrow0$, lo que incluye $a=u$. Así $s_R\ge\log(v/a)-o(1)$ uniformemente. Restringir a $R$ el minimizante de $P$ da pérdida $\le w_*$. El mínimo marcado en cada posición se vuelve a calcular **en $R$**. Se obtiene
$$
 J_R\ge\tfrac12\log^2(v/a)-w_*-o(1).
$$
Por §2 con $\lambda=0$ hay $h$ de masa legal en $R$ con $J_{A_h}\ge\alpha^3(J_R-\epsilon)$. La garantía para todas las respuestas exige (27) al hacer $\epsilon\downarrow0$.

**Consultas privadas.** Fijo una semilla del adversario solo para el análisis. La misma simulación determina entonces $Q,R$ y todos los menús sin usar $h$. Si falla (27) por un margen fijo en una subsucesión, por §§1–2 con $\lambda=0$ se dan conjuntamente, con probabilidad $1-o(1)$ uniforme en la semilla, masa legal de los aciertos en **todo $P$** y $T_R(h)>(1+c_1)n\alpha^3/d_0$ para cierto $c_1>0$. El jugador usa el perfil completo fijo. El conjunto $R$ solo interviene en la prueba.

Cada primo consultado tiene probabilidad de acierto bruto $\le\theta_p+p/H\le2\alpha$ eventualmente. El número $K_Q$ de etiquetas acertadas entre las consultadas tiene esperanza $\le2m\alpha$. Por Markov, junto con las dos propiedades anteriores se tiene $K_Q\le8m\alpha$ con probabilidad al menos $1/2$ para $n$ grande, incluyendo $m=0$ directamente. El jugador marca cada primo de forma independiente, con probabilidad fija $\delta\in(0,1)$, y omite los marcados. En los demás usa la regla causal de §3.

Condicionado en uno de esos $h$, marcar todos los $K_Q$ aciertos de $Q$ cuesta probabilidad $\delta^{K_Q}\ge\delta^{8m\alpha}$. Se reproduce la simulación por inducción. La masa bruta legal asegura que los aciertos no marcados de $R$ se retienen. Sus marcas siguen independientes. Cada terna cobrada en $R$ se pierde con probabilidad $\le3\delta$ por unión, aunque distintas ternas compartan etiquetas. Por Markov la probabilidad de perder al menos la fracción $c_1/(1+c_1)$ es $\le3\delta(1+c_1)/c_1$. Se escoge $\delta<c_1/(6(1+c_1))$. Con probabilidad al menos $1/2$ sobre estas marcas se viola estrictamente (21). Tras promediar en la semilla adversaria queda
$$
 \mathbb P(\text{violación})\ge\tfrac14\exp\{-8\log(1/\delta)\,m\alpha\}.
$$
La regla no necesita conocer $Q$. Esto prueba (28). Si $m=O(1/\alpha)$ el lado derecho permanece separado de cero y se recupera (27) con $a=u$ frente a una garantía $1-o(1)$. Para $m\alpha\to\infty$ esta prueba no permite concluir lo mismo.

## 5. Márgenes y aplicación al #688

Con $y=1-1/x$ para $x\ge1$ usé la serie $\sum_{j=1}^{96}y^j/j$ y resto entre cero y $y^{97}/(97(1-y))$. Este control racional es independiente del desarrollo del autor. Cada valor mostrado en la tercera columna es un extremo inferior estricto. Sumándole $10^{-12}$ se obtiene un extremo superior estricto.

| Recurso | $d_0$ | Derecha de (22) o (27) truncada | Minorante de §9.4 | Conclusión condicional |
|---|---:|---:|---:|---:|
| Tuplas, $\lambda=0{,}03$ | 24 | 0,000216321610 | 0,00021 | $<1/e$ |
| Tuplas, $\lambda=0{,}02$ | 49 | 0,021740011479 | 0,02173 | $<0{,}36$ |
| Tuplas, $\lambda=0{,}005$ | 49 | 0,021935453987 | 0,021935 | $<0{,}3599$ |
| Consultas deterministas, $a=0{,}3708$ | 24 | 0,000063473298 | 0,00006 | $<1/e$ |
| Consultas deterministas, $a=0{,}3703$ | 49 | 0,021712706217 | 0,02171 | $<0{,}36$ |

Del mismo modo $s$ truncado vale $0{,}291054756930$. Los valores de $-1-\log c$ truncados son $0{,}021651247531$ para $c=0{,}36$ y $0{,}021929063897$ para $c=0{,}3599$. En el problema original, sea $g$ el número de huecos de una selección de una clase por cada primo $n^c<p\le n$. Si $0<c<u$, entonces por monotonía del exceso y el recuento de filas
$$
 1-g/n+w_*\le E D_{\rm total}\le -\log c+O(1/\log n).
$$
Como $e>65/24>100/37$, se cumple $u>1/e$. Si $\liminf w_*\ge w_0>0$, cada $c\in(e^{-1-w_0},u)$ queda excluido para coberturas en todo tamaño suficientemente grande. Una cobertura a corte mayor permitiría cubrir al menor añadiendo clases. Dejando bajar $c$ se obtiene $\limsup\varepsilon_n\le e^{-1-w_0}$ incluso si no se alcanza el supremo finito. Las cinco filas se refieren a este límite superior. Ninguna construcción de §9.3 queda certificada por esta lectura.

## 6. Fuentes y evidencia del dictamen

Copia «r20/lectura_tuplas», cabeza `cb21b7e7c376b91747a3e1b0ce8aa4b2ab4c054c`, 23/6/38. Al inicio coincidía con «main», sin remoto. Respecto a la reserva `d183f65b309df51c7337af301906d65e998a4eba` solo cambió el registro en el catálogo. Cotejé los ficheros de B-171 con `d618f0bfb31dc5bd25f9acdeb508db9bac785503` y la evidencia del productor con el relevo de B-172. Leí el informe y programa de B-172 completos, el informe, programa y alcance de B-171 y su [dictamen](../listas_fijas/dictamen.md). La revisión de consecuencias se restringe a las secciones asignadas. De B-172 se usan §1, la desigualdad (12) de §4.2, la cota de masa de §8.2 y la última implicación aritmética de §10.

Los antecedentes de recuento se cotejaron en B-166 §§1 y 6.1, en «prioridades» §§1 y 6, en «ley_grado» §1 y en el comienzo de B-72 §1. La lectura de esos antecedentes, del diario y de los intentos es parcial. El [alcance de B-162](../../packets/marcas_exactas/ley.md) delimita la diferencia de escala. No se usa su ley de Poisson ni la ley auxiliar pendiente de B-171 §6. La revisión de los demás resultados de B-172 corresponde a B-178 y B-179.

~~~text
892c6535fbe92447830f419cb9f72c9a8c961b0671f19d5b25de7d96512a845b  research/packets/ofertas_prefijo/informe.md
eacc11121c99ba58416cae2b46c5474af94a7a7e8da0b7a6395a19e9b7489053  research/packets/ofertas_prefijo/verificar.py
94f99c09a11a12d9cc0b0b14a2dd0708cc63a96e4a6d281323010ab1765f0248  research/packets/ofertas_prefijo/gate0_receipt.json
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
9e67a38d6174b417e81538eebd4380cdbadd273e1b126caf05b144369be58203  research/packets/ofertas_fijas/verificar.py
dc963807d497517b4554f7a0cfa4cae27245a48ae755608268836ce682d7efd0  research/packets/ofertas_fijas/alcance.md
0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3  research/reviews/listas_fijas/dictamen.md
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
8e4aabadb90f8edcb53cbeeb9f70c602caf4f8bf73603f99918ea4e864f133ec  research/reviews/prioridades/informe.md
93a8a4da7c1987ad51e3f64f160e8926fde1e4829fd73d5e02d1bf54915abcc6  research/packets/marcas_exactas/ley.md
d0dcbe32decdc536386834a63f7f60c7b88d40d74b1175cdb192f12181aec2a1  research/reviews/ley_grado/informe.md
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
43a98074a13cbd6e0686a4089e8bedd70a0395a711503e7c0cc800f727170485  research/reviews/tuplas/control.py
~~~

Con Python 3.12.14 ejecuté desde la raíz de la copia estas órdenes y cada una añadiendo `-O` después de `-B`.

~~~sh
python3 -B research/packets/ofertas_fijas/verificar.py
python3 -B research/packets/ofertas_fijas/verificar.py --self-test
python3 -B research/packets/ofertas_prefijo/verificar.py
python3 -B research/packets/ofertas_prefijo/verificar.py --self-test
python3 -B research/reviews/tuplas/control.py
python3 -B research/reviews/tuplas/control.py --self-test
~~~

Cada par salió con códigos 0 y 10 y salida estándar idéntica en ambos modos. Los dos positivos de autor coinciden con sus recibos, SHA-256 `b305802bf05e1738d05b97a8499f474f210d45d2fc163e0c29968b4e45ef2247` y `bc49aade3eb205a1da24dafb825edd3dd667a51e14f3d04d9beb8ca34b6abc4e`. Los fallos de autor rechazan, respectivamente, independencia triple y un menú común para 77 prefijos. El [control independiente](control.py) imprime lo siguiente.

~~~text
CONTROL_OK orden=3,2 codegrados=13,5 cribas=108 partidas=209536 traslaciones_útiles=3097 cotas_1e12=216321610,21740011479,21935453987,63473298,21712706217 variante=8194,14
VIOLATION: CRT sin coste tras condicionar 120/143 > 24/121
~~~

* En $n=625$ se verifican el ejemplo de §3 y el fallo deliberado. Tomando $Y$ como las 55 traslaciones entre 605 donde falla el 11, la pareja $11,13$ nunca acierta en $Y$. Su discrepancia condicionada es $120/143$, mayor que el redondeo incondicional $120/605=24/121$.
* Para todos los subconjuntos de al menos tres etiquetas de esa banda, el perfil concentrado en 1 y tres cortes, se prueban los tres errores cuando quedan ternas. Para cada diferencia puntual $r(h)$ y su peso $W(h)$, respectivamente $\binom S2,S,1$, se calcula $\sum_{W>0} r^2/W$ y se exige $r=0$ si $W=0$. Por Cauchy esto cubre simultáneamente toda restricción $Y$ con su coste $\sum_Y W$. Se usa la varianza periódica máxima y los pesos de las dos últimas sustituciones sin mayorarlos por los codegrados.
* En $n=100000$, $R$ propio, $d=2/5$, $H=94406$, la pareja $71,73$ tiene orígenes $1$ y $5184$ con terceras etiquetas distintas. Aporta 13 ternas con $L=123$ y cinco al reducir artificialmente $L$ a 2 para activar el descarte de grado. Se comprueban los tres costes y la suma sobre toda la intersección.
* En $n=1700$, seis primos, cuatro lotes, dos semillas privadas, 1637 traslaciones y 64 máscaras de omisión se simula la lectura repetida y tardía de respuestas. Con $\delta=1/16$ se verifican el peso exacto $\delta^{K_Q}$, la coincidencia del camino y la proporción esperada $(1-\delta)^3$ conservada cuando hay cobros. Se cuentan 3097 pares de semilla y traslación con cobros. Estas comprobaciones son finitas. La prueba asintótica es la de §§1–5.

Pasaron `git diff --check`, el cotejo de espacios de los dos ficheros nuevos frente a `/dev/null` y `python3 -B tools/check_public.py` en la copia, con «1688 archivos, 325 módulos, 161 lemas y objetivos, 37 investigaciones y 5 reservas. Control local OK.». Se cotejó «main» en `391672c5b5ba42ab19077ff4f0ac24279292ad39`, 24/6/39. La integración de B-170 no cambió las fuentes revisadas. Sin Lean, sin modificación del estado o del catálogo y sin certificación global.

**Siguiente ensayo sobre el dictamen.** Para $\lambda=0{,}02$, $d_0=49$, buscar una política que imponga (21) con un repertorio de $O(n^{0{,}02})$ tuplas completas. Una prueba de descarte consiste en generar prefijos trasladados con una misma semilla y medir cuántas renovaciones distintas son imprescindibles para evitar una continuación con masa legal y $49nJ_A>n^{99/100}$. Una cota por lote sin control del número total de tuplas no basta.

## 7. Aportación aparte del revisor · Tuplas que difieren en pocas etiquetas

**Propuesta de autor, fuera del dictamen y pendiente de revisión independiente.** Se relaja el número de tuplas exactas a costa de la cota. Para dos tuplas de menús ya recortados defino
$$
 \Delta(M,M')=\sum_{p:M_p\ne M'_p}1/p .
$$
Se cobra todo el primo si las listas discrepan siquiera en un residuo. Para cada semilla inicial del adversario supongo que hay $O(n^\lambda)$ tuplas de referencia de tamaños $m_p$, fijadas antes de elegir $h$, tales que toda tupla realizable tras el recorte local tiene $\Delta$ a alguna de ellas $\le(\gamma+o(1))\alpha$. Las constantes y el error son uniformes. La referencia más próxima y las etiquetas alteradas pueden identificarse después de la partida. Con $0\le\lambda<v-u$, $\gamma\ge0$ y $s+\gamma<3/10$, propongo que la garantía de (21) del §3 implica
$$
 \liminf_n w_*
 \ \ge\ \frac{s^2}{2}-\frac12\log^2\!\frac{v}{v-\lambda}
             -2s\gamma-\frac1{d_0}.                                      \tag{A}
$$
La escala $\alpha$ de las discrepancias es importante. Si se exigiese la distancia menor $(\gamma+o(1))\alpha^2$, se podría mantener el rango y la cola de (22) perdiendo solo $s\gamma$. En efecto las parejas tocadas por eliminar de la selección de referencia masa $z$ cuestan $\le z s_{A_h}+N^2/n$ en media. Al eliminar etiquetas la caída de $J$ no supera la de las parejas por monotonía de $w$. El §1 da $s_{A_h}\le(s+\epsilon)\alpha$ fuera de excepciones sumables sobre las tuplas y se deja $\epsilon\downarrow0$. Para (A) se necesita otro argumento.

### 7.1. Reparto del primer primo en cada origen

Tomo $d=v-\lambda$, $P_0=P\cap(0,n^d]$ y $M_0=\lceil C n^d/\log n\rceil$ como cota para $|P_0|$. Fijo el perfil óptimo y una tupla de referencia. Conservo solo orígenes $x\le n-H$. Si en $x$ hay $D$ aciertos y $r$ de ellos pertenecen a $P_0$, promedio uniformemente la elección de uno de esos $r$ como primer primo. Para cada elección descarto las parejas restantes con ambos miembros altos. Si $r=0$ descarto todo. Equivalentemente, una terna $e$ con al menos dos bajos recibe peso $\omega_e=|e\cap P_0|/r\le1$ y las demás tienen peso cero. Cuando $r>0$ el coste exacto del descarte es $\binom{D-r}{2}$, y cuando $r=0$ esta cantidad lo mayora. En todo subconjunto retenido el cobro sigue acotado por $B$ del grado, por promedio del argumento de §2. Por unicidad de la posición, $\omega_e$ es un peso sobre ternas sin multiplicidades y
$$
 W=\sum_e\omega_e\ge n\big(J_P-\log^2(v/d)/2-o(1)\big),\qquad W=O(n).
$$

Para cada etiqueta $i$ incidente en $x$ con $D\ge3$, si es primera y baja, las parejas restantes con algún bajo son a lo sumo $(r-1)(D-2)$. Dividir por $r$ da coste $\le D-2$. Si otro primo es primero, las parejas que usan $i$ son a lo sumo $D-2$ por elección. El promedio total incidente en $i$ es $\le2(D-1)$. Así
$$
 a_i=\sum_{e\ni i}\omega_e
 \le 2\sum_{x\equiv b_i\bmod i,\ x\in I}(D_P(x)-1)
 \le 2(n s_n/i+N)\le (2s+o(1))n/i.
$$
El último error es uniforme porque $iN/n=o(1)$. Esta estimación lineal en el grado local es la razón para variar el primer primo.

### 7.2. Control simultáneo de las filas incidentes

Para cada $i$ enumero las ternas incidentes como $(i,j,k)$, con $j<k$ las otras dos etiquetas. Siempre $j$ es bajo. Si $i$ es alto, $k$ también es bajo. Sean
$$
 V_i(h)=\sum_{j,k}\omega_{\{i,j,k\}}F_jF_k,\qquad
 \mu_i=\sum_{j,k}\omega_{\{i,j,k\}}\theta_j\theta_k\le\alpha^2 a_i,\qquad
 Z(h)=\sum_i F_i|V_i(h)-\mu_i|.
$$
Demuestro $\mathbb E_h[YZ]=o(\pi n\alpha^3)$ para los indicadores $Y$ de §2. Escribo $\sigma_i(h)$ para el signo de $V_i-\mu_i$ y separo $i$ bajos de altos en grupos $G$. Denoto $S_G=\sum_{i\in G}F_i$ y $S_0=\sum_{i\in P_0}F_i$. Por el argumento del §2, $\mathbb E_h[YS_0^2]\ll\pi\alpha^2 M_0^2$ y $\mathbb E_h[Y(\sum_{P}F_i)^2]\ll\pi\alpha^2 N_1^2$ con $N_1=\lceil Cn^v/\log n\rceil$. En efecto $d-\lambda=v-2\lambda>1/300$. Se usa $N_1$ como cota exterior aunque haya pocos primos en $G$.

* En la sustitución de $F_k$, Cauchy con pesos $\omega_e\le1$ y la criba en $k$ contra $Y\sigma_i F_iF_j$ dan
$$
 \left|\sum_{i\in G,j,k}\omega_{\{i,j,k\}}\langle Y\sigma_iF_iF_j,g_k\rangle\right|^2
 \ll n\alpha\,\mathbb E_h[Y S_G S_0]
 \ll n\pi\alpha^3 M_0N_1.
$$
Cada etiqueta $i$ induce una única ordenación $j<k$ por terna. El peso total empleado es $\le3W$.
* Para $F_j$ pongo $b_{ij}=\sum_k\omega_{\{i,j,k\}}\theta_k$ en esa ordenación. Se tiene $\sum_{i\in G,j}b_{ij}\ll\alpha n$ y $b_{ij}\le\alpha B_G$, con $B_G=N_1$ si $i$ es bajo y $B_G=M_0$ si $i$ es alto. Cauchy y la criba en $j$ contra $Y\sigma_i F_i$ dan
$$
 \left|\sum_{i\in G,j}b_{ij}\langle Y\sigma_iF_i,g_j\rangle\right|^2
 \ll \alpha^2 nB_G\cdot\alpha\,\mathbb E_h[Y S_G]
 \ll n\pi\alpha^4 M_0 N_1 .
$$
En la última cota se usa $\mathbb E_h[Y S_G]\ll\pi\alpha M_0$ para el grupo bajo y $\ll\pi\alpha N_1$ para el alto. La criba admite estos signos porque para cada $i$ se mantiene la misma prueba al recorrer $j$.

Ambos cuadrados son $o((\pi n\alpha^3)^2)$, pues $M_0N_1/(\pi n\alpha^3)\ll1/\log n$ por $d+v+\lambda=99/100$. Esto da la estimación de $Z$. Para $T=\sum_e\omega_e\prod_{p\in e}F_p$,
$$
 |3T-\sum_i F_i\mu_i|\le Z,\qquad
 \left|\mathbb E_h\left[Y\sum_i g_i\mu_i\right]\right|^2
 \ll\pi\alpha\sum_i\mu_i^2
 \ll\pi\alpha^5 n^2 n^{-u}.
$$
Se usó $\sum_i a_i=3W$ y $\max a_i\ll n^{1-u}$. Dividida por $(\pi n\alpha^3)^2$ la última cota tiende a cero porque $n^{-u}/(\pi\alpha)=o(1)$. Como $\sum_i\theta_i\mu_i=3\alpha^3(W+o(n))$, se obtiene $\mathbb E_h[YT]=\pi\alpha^3 W+o(\pi n\alpha^3)$.

### 7.3. Alteraciones después de la partida

Por el argumento del suceso de fallo del §2, fuera de probabilidad $O(n^{-\lambda}/\log n)$ se cumplen simultáneamente $T\ge\alpha^3(W-\epsilon n)$, $Z\le\epsilon n\alpha^3$ y masa de referencia $\le(s+\epsilon)\alpha$. Se hace la unión sobre todas las referencias antes de escoger la más próxima. En la tupla real la masa bruta es a lo sumo $(s+\epsilon+\gamma+o(1))\alpha$, legal para $\epsilon$ pequeño. El jugador usa la regla causal de §3 y desconoce las referencias.

Sea $C$ el conjunto de etiquetas de menús distintos respecto de la referencia elegida. Al retirar todos sus aciertos de la referencia, la pérdida en el cobro $T$ es a lo sumo
$$
 \sum_{i\in C} F_i V_i
 \le Z+\alpha^2\sum_{i\in C}a_i
 \le (\epsilon+2s\gamma+o(1))n\alpha^3 .
$$
El conjunto $C$ puede depender de $h$. Los aciertos restantes sobreviven en la partida real, por lo que su cobro cabe en $nJ_A$. Esto prueba (A) al aplicar (21) y dejar $\epsilon\downarrow0$.

Por ejemplo, con $\lambda=0{,}01$, $\gamma=10^{-4}$ y $d_0=49$ el lado derecho de (A) excede $0{,}021681>-1-\log(0{,}36)+1/50000$. El control de §6 verifica ese margen, 8194 casos de reparto y retención hasta grado nueve y 14 desigualdades de las sustituciones con signos por fila en $n=625$. No he demostrado la existencia de una política con estas propiedades. El primer paso sería revisar (A) por separado y ensayar si las renovaciones que requieren cambiar las listas de una referencia se concentran en primos de masa $\le10^{-4}\alpha$ a lo largo de toda una partida.
