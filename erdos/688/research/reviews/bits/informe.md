# B-179 · Información de las ofertas y lectura de respuestas

Revisión matemática independiente de Codex, trabajador «lectura_bits», 26 de diciembre de 2026. El objeto son los **§§4–8 de [B-172](../../packets/ofertas_prefijo/informe.md)**, de «ofertas_prefijo», líneas 177–444, con las definiciones de §1. Se reconstruyen también los pasos de §§1–2 usados en ellos y la implicación correspondiente de §10.

**Dictamen favorable en este alcance.** Se sostienen (9)–(20), incluida (10a), para la pérdida normalizada. Las necesidades se entienden en cada sucesión en que el mínimo libre tiende a cero. La hipótesis sigue abierta. El número de tuplas, los bits y las consultas miden recursos distintos. Los números de ecuación remiten a B-172.

| Objetivo | Resultado revisado bajo esa hipótesis |
|---|---|
| Imponer ganancia a lo sumo $\alpha/70+o_{\mathbb P}(1)$ frente a todos los jugadores | Se necesitan al menos $(2a_\alpha-o(1))\log_2 n$ bits, con $a_\alpha$ de (13). |
| Imponer ganancia a lo sumo $o_{\mathbb P}(1)$ frente a todos | $B/\log_2 n\to\infty$. El experimento de (15) por separado tiene coste de primer orden $Ku\log_2 n$. |
| Dos prioridades conocidas de §6.3, $\alpha=9/10$ | Tres lecturas adaptativas dejan ganancia mayor que $9/700$ con margen fijo y alta probabilidad. Cuatro permiten imponer la pérdida de Poisson a esa regla. |
| Una prioridad conocida de §7 | Se obtiene el coeficiente $\gamma-d_*$ de (16) con las restricciones de ese apartado. |
| Consultas deterministas con garantía en cada historia | Para el tope $g_0$ los exponentes necesarios y suficientes se acotan por $d_-$ y $d_+$ de (18). Coinciden en $v=0{,}495$ para $g_0=0$. |
| Consultas privadas con garantía en probabilidad | (19) da una probabilidad de superar el tope que puede decrecer con el número de consultas. Para un número acotado queda separada de cero. |

Las necesidades en información mutua de (14)–(16) se refieren a las monedas privadas de los experimentos indicados y la tupla completa de ofertas. Las ampliaciones de §7 de **este dictamen** son propuestas nuevas y necesitan otra revisión. Quedan fuera del dictamen §3 y §9 de B-172, el tope de ternas de B-171 y las promociones del estado.

## 1. Pregunta, hipótesis y fuentes

**Posible falsación.** ¿Puede un adversario con azar privado aprovechar la selección de una hoja, el retraso de las consultas o un cambio en el orden de los primos para eludir los costes anunciados? El primer ensayo fue distinguir la ley conjunta de una hoja y su jugador de la ley con monedas nuevas. Después contrasté la simulación de una fuente de respuestas y la independencia residual tras consultas repetidas. El criterio de parada era reconstruir las cotas y sus cuantificadores o aislar el primer fallo.

Se fija $u=37/100$, $v=99/200$, $P=\{p\text{ primo}:n^u<p\le n^v\}$, $I=\{1,\ldots,n\}$. El adversario fija lotes disjuntos y ordenados que particionan $P$. Cada lote muestra a la vez menús $M_p\subseteq\mathbb Z/p\mathbb Z$ de al menos $m_p=\lfloor\alpha p\rfloor$ clases con $0<\alpha<1$ **fija** y $n$ grande. El jugador devuelve una clase por primo de ese lote sin revocación. En el modelo de lectura solo se conocen respuestas consultadas de lotes cerrados. Quien decide qué leer usa sus propias monedas y las lecturas previas. En el de bits se admite una función arbitraria del pasado, incluida la identidad de las etiquetas transmitidas. Una vez fijado el azar del adversario, hay como máximo $2^B$ transcripciones y por tanto como máximo ese número de tuplas completas. Las monedas del jugador son inicialmente independientes de las del adversario.

Escribo $s_A=\sum_{p\in A}1/p$, $s_n=s_P$, $s=\log(v/u)$ y $G(t)=t-1+e^{-t}$. Para el grado $D$ de las clases jugadas, $U=1_{D>0}$ y $E$ la media en $I$, el exceso normalizado es $w=E(D-U)$. La ganancia es $G(s)-w$. Salvo para las suficiencias que se justifican sin esa premisa, trabajo en una sucesión con $w_*=\min_b w_b=o(1)$ en todo $P$. Fijo un óptimo libre $b$, incluso público. Todas las cotas probabilísticas asintóticas para los costes necesarios se leen a lo largo de esa sucesión. Un tope con $o_{\mathbb P}(1)$ significa que la parte positiva por encima del tope tiende a cero en probabilidad.

Base de reserva «7a9da0087e6b21037c46d4463cc2fbe914186dbe», cabeza de trabajo «22e2f646081efa8c16f734e6d6a275c2c2cbf0a4», versiones de estado, prioridades y catálogo **24/6/40**. Sin remoto configurado. Al inicio el árbol estaba limpio y la rama local «main» coincidía con la cabeza. De la base a la copia cambia solo el registro de reservas. La clave de B-179 es «0710fac1493b1dd35e66b9d1f095a72d72c58f58a08818ba7d27c8ecf960126a».

Huellas SHA-256 cotejadas con la ficha. Las rutas parten de la raíz del proyecto.

~~~text
892c6535fbe92447830f419cb9f72c9a8c961b0671f19d5b25de7d96512a845b  research/packets/ofertas_prefijo/informe.md
eacc11121c99ba58416cae2b46c5474af94a7a7e8da0b7a6395a19e9b7489053  research/packets/ofertas_prefijo/verificar.py
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
9ca0451c6e1e6da571f2d0347553134bad8fbd98d2bce87580b5cf8b756d663c  research/packets/poisson_minimo/informe.md
8e4aabadb90f8edcb53cbeeb9f70c602caf4f8bf73603f99918ea4e864f133ec  research/reviews/prioridades/informe.md
~~~

Leí los §§1–8 y 10–11 de B-172 y el programa de autor. La lectura de §9, del diario, intentos y relevos fue parcial. Los antecedentes consultados fueron [B-166](../../packets/poisson_minimo/informe.md) §§1, 3, 5.1, 6 y 7, [su revisión](../prioridades/informe.md) §§1, 3 y 6 y [B-171](../../packets/ofertas_fijas/informe.md) §§1–2 y 4–6. De ahí proceden la criba, el relleno, el producto de prioridades y el margen usado para el problema 688. Las ofertas por rondas de B-171 se fijaban antes de cada traslación. En B-172 una oferta posterior puede depender de respuestas producidas con las mismas traslaciones. Reconstruyo el cambio de ley en lugar de invocar la conclusión de B-171 sobre rondas.

## 2. Cuentas uniformes para una tupla fija

**Herramientas.** Las potencias $p^k\in(m,2m]$ aportan cada una al menos $\log p$ a $\log\binom{2m}m$ por las diferencias de suelos en la valoración. Sumando diádicamente resulta $\sum_{p^k\le y}\log p=O(y)$, luego $\pi(y)\ll y/\log y$ separando en $\sqrt y$. En $\log(\lfloor y\rfloor!)=y\log y+O(y)$, obtenido por integración, reemplazar los suelos por $y/p^k$ cuesta $O(y)$. Tras dividir por $y$, las potencias con $k\ge2$ cuestan $O(1)$ por convergencia de $\sum_{m\ge2}\log m/(m(m-1))$. Así $\sum_{p\le y}(\log p)/p=\log y+O(1)$ y la sumación parcial da masa $\log(d/a)+O_a(1/\log n)$ en $(n^a,n^d]$ para $0<a<d$ fijos.

Pongo $N=|P|$, $\rho=n^{2v-1}/\log n+n^{-u}$, $X_{p,z}=1_{x\equiv z\bmod p}$. Con una clase por primo de $S\subseteq P$ el redondeo por fila y el resto chino por pareja dan
$$
 ED=s_S+O(N/n),\qquad E\binom D2=s_S^2/2+O(\rho),\qquad
 pE(DX_{p,z})=s_S+O(\rho)\quad(p\in P\setminus S).
$$
Bastan $N\ll n^v/\log n$, $\sum p^{-2}\le n^{-u}s_n$ y el coste $pN/n$ en la última cuenta. Para dos conjuntos disjuntos el producto de sus grados tiene media $s_{S_1}s_{S_2}+O(N^2/n)$. Trasladar cualquier subperfil del óptimo por $0\le h<H=\lfloor n^\gamma\rfloor$, $0<\gamma<1$, cuesta a lo sumo $O((H+N)/n)$ adicional en exceso por las incidencias de los extremos. En particular su exceso sigue siendo $o(1)$ uniformemente, incluso si la subfamilia se eligió después de ver $h$.

Para $\Delta_{p,z}f=pE(fX_{p,z})-Ef$, $V_p(f)=p^{-1}\sum_z|\Delta_{p,z}f|^2$, se comprueban (2)–(3) como sigue. Las frecuencias $j/p$ no nulas con $p\le Q$ están separadas en el círculo por $1/L$, $L=Q^2$. Para un intervalo de $l$ enteros se usa la media de los $2L+1$ traslados por $[-L,L]$ de su ampliación en $L$ por ambos lados. Este mayorante tiene masa $l+2L$. En una diferencia de frecuencias no nula $y$ su transformada tiene módulo $\le 1/(4(2L+1)\|y\|^2)$ por las dos sumas geométricas. La $k$-ésima frecuencia en cada sentido hasta media vuelta dista al menos $k/L$. La suma por fila fuera de la diagonal es $\le L$ usando $\sum k^{-2}\le2$. Por $2|ab|\le |a|^2+|b|^2$, la norma cuadrada de la suma exponencial en el intervalo es $\le(l+3Q^2)$ veces la energía de coeficientes. Con $l=n$, la dualidad euclídea y Parseval en cada módulo dan $\sum_{p\le Q}V_p(f)\le(1+3Q^2/n)E|f|^2$.

**Una prioridad.** Fijados menús, prioridades previas, primos residuales $S\subseteq P\cap(n^a,n^d]$ con $u\le a<d\le v$ y $|f|\le1$, sea $h$ fresco, uniforme en una progresión de $l$ términos y de paso coprimo a cada $p\in S$. Sean $A_p=1_{b_p+h\bmod p\in M_p}$, $\theta_p=|M_p|/p$, $t=\sum A_p/p$, $\bar t=\sum\theta_p/p$ y $D_h$ el grado de esas filas aceptadas. El paso permuta las frecuencias no nulas de cada módulo. En un bloque $Q<p\le2Q$ la energía del polinomio de $t-\bar t$ es $\sum\theta_p(1-\theta_p)/p^2\ll1/(Q\log n)$. Por (3) la norma dos media es
$$
 \ll (\log n)^{-1/2}\big(Q^{-1/2}+Q^{1/2}l^{-1/2}\big).
$$
Sumar las dos series geométricas desde sus respectivos extremos y elevar al cuadrado da (9). El suelo en $m_p$ pierde a lo sumo $\sum_{p\in S}p^{-2}$ frente a $\alpha s_S$.

Para $C=E(fD_h)-tEf=\sum A_p\Delta_{p,b_p+h}f/p$, Cauchy y la probabilidad por residuo $\le 1/p+1/l$ dan
$$
 \mathbb E|C|^2\le s_S\sum_{p\in S}(1/p+1/l)V_p(f)\ll n^{-a}+1/l.
$$
Para (10a) se resta en cada módulo la media de su propio sumando en el período. La suma $c$ de esas medias tiene módulo a lo sumo $(\sum p^{-2}\sum V_p(f))^{1/2}$. La energía restante es $\le\sum V_p(f)/p^2$. Con $Q=\lceil n^v\rceil$ y $l=H\ge n^{2v}$, (3) da $\mathbb E|C-c|^2\ll n^{-2a}$. Al pasar a una tolerancia fija se absorbe $c=o(1)$ antes de usar Chebyshev.

**Ensayo contra una simplificación.** Si se quita $c$, la energía de las frecuencias no nulas puede ser insuficiente. Con $n=16384$, $H=n-1$, menús de los primeros $\lfloor p/2\rfloor$ residuos, $b_p=0$ y $f$ la media de los signos $2\,1_{x\bmod p\in M_p}-1$, el control da
$$
 (\mathbb E C)^2>4{,}19\sum_p V_p(f)/p^2,
 \qquad 1+3\cdot128^2/H<4{,}01 .
$$
Esto refuta el traslado directo del factor de (3) sin centrar. La fuente sí centra.

**Relleno.** Una vez fijadas todas las prioridades, sea $R$ el resto y $V_p(x)=1_{x\bmod p\in M_p}/|M_p|$ para $p\in R$. Los errores de $EV_p$ y $EV_pV_q$ frente a $1/p$ y $1/(pq)$ son $\le1/n$ para $p\ne q$. La diagonal cuesta $\sum EV_p^2\le\sum(1/p+1/n)/m_p=o(1)$. Luego $V=\sum V_p$ dista de $s_R$ en norma dos en $o(1)$. Las elecciones uniformes independientes dejan cada punto libre con probabilidad $\prod(1-V_p(x))=e^{-V(x)}+o(1)$ uniformemente, pues $\sum m_p^{-2}=o(1)$. Su distancia media a $e^{-s_R}$ tiende a cero. Esto permite multiplicar por cualquier indicador de huecos ya fijado.

Escribiendo $t$ para la masa total prioritaria y $w_T$ para su exceso, sus huecos son $1-t+w_T+O(N/n)$. El exceso final es la media de su grado menos uno más la proporción final de huecos. Por tanto
$$
 G(s)-w=e^{-s+t}(G(t)-w_T)+o_{\mathbb P}(1).
$$
El error respecto de la esperanza supera una tolerancia $h>0$ con probabilidad $\le2\exp(-h^2/(2\sum c_p^2))$ para $c_p=2(1/p+1/n)$. En efecto, cambiar una moneda solo toca dos filas, así los incrementos de la esperanza al revelar las monedas tienen media condicional cero y módulo $\le c_p$. Por convexidad en los extremos sus momentos exponenciales se acotan por $\cosh(\lambda c_p)\le e^{\lambda^2c_p^2/2}$. Iterar, aplicar Markov y optimizar en los dos signos da la cola. Como $\sum c_p^2=O(n^{-u})$ y el sesgo anterior es uniformemente $o(1)$, a tolerancia fija el error de (11) cuesta menos que cualquier potencia inversa.

## 3. De las ofertas fijas a la información

Las $K$ traslaciones comunes, independientes y uniformes en $\{0,\ldots,H-1\}$, junto con una moneda independiente de relleno por primo, componen $Y$. Cada propuesta es $b_p+h_i\bmod p$. Para toda la tupla de menús $M$, el jugador de §4 elige en cada primo de la subbanda designada la primera propuesta disponible. Si ninguna se ofrece o el primo está fuera de esa subbanda, usa su moneda. Esto determina su resultado por $(Y,M)$ sin necesitar la cronología de la oferta al evaluar esa función. Es lícito muestrear todas las monedas antes de jugar y usar un múltiplo común de los tamaños de menús como denominador para los rellenos.

Si un suceso $F$ tiene probabilidad $\le z$ con $Y$ nuevo para cada $M$ fijo, la unión sobre $T$ posibles tuplas da $\mathbb P_{\rm real}(F)\le Tz$, incluso fijado el azar inicial independiente del adversario. Para $\pi=\mathbb P_{\rm real}(F)$ y $q=(\mathbb P_{Y}\otimes\mathbb P_M)(F)\le z$, la convexidad de $x\log x$ al agrupar dentro y fuera de $F$ da
$$
 I(Y;M)\ge \pi\log_2(1/q)+(1-\pi)\log_2(1/(1-q))-H_2(\pi)
 \ge \pi\log_2(1/z)-1.
$$
Los casos nulos se leen por continuidad en la divergencia binaria. Si $A$ son las monedas iniciales del adversario, $I(Y;M)\le I(Y;A,M)=I(Y;M\mid A)\le H(M\mid A)\le B$. Para este último paso es esencial $I(Y;A)=0$. Si existe azar público previo se puede fijar y disponer todavía del $Y$ fresco requerido. Una traslación ya compartida con el adversario no sirve como ese $Y$.

**Contraejemplo finito a congelar la hoja.** En $n=221$, $P=\{11,13\}$, $\alpha=1/2$, el primer menú es completo y se responde $h$ uniforme en $\{0,\ldots,9\}$. Se comunica el bit $\lfloor h/5\rfloor$. En 13 se excluye el bloque de cinco residuos de ese bit. El suceso «se excluye $h$» tiene probabilidad uno en la partida, $1/2$ en cada hoja con $h$ nuevo. Se satura la unión con $T=2$. Si se compartiese de antemano ese bit seguiría habiendo un bit de información en la oferta aunque se transmitieran cero bits durante la partida. El ejemplo concierne al canal, sin hipótesis asintótica de pérdida libre.

## 4. Las dos necesidades generales de §5

**Tope $\alpha/70$.** Para $u\le a<a_\alpha$ se usan $(n^a,n^v]\cap P$, $2v<\gamma<1$ y $K$ fijo por elegir. Se fija una tupla y se revelan *prioridades*, en su orden, sobre esa misma tupla. Si $r_i$ es la masa todavía disponible y $t_i=r_i-r_{i+1}$ la aceptada, (9) da
$$
 \mathbb P(t_i<\alpha r_i-\delta\mid h_1,\ldots,h_{i-1})
 \ll_\delta n^{-a}/\log n .
$$
En efecto $n^v/H=o(n^{-a})$. Dos fallos cuestan $O_{K,\delta}(n^{-2a}/\log^2 n)$ por la torre de esperanzas sobre pares. El indicador de huecos previo es fijo bajo el mismo condicionamiento. Por (10a) el coste de algún error de choque mayor que $\delta$ es $O_{K,\delta}(n^{-2a})$. Cambiar cada grado por su indicador cuesta $o(1)$ por traslación y monotonía. Las proporciones de huecos se multiplican así por $1-t_i$ a error total $O_K(\delta)+o(1)$. El relleno añade el factor $e^{-s+\sum t_i}$ con la cola de §2.

En las aceptaciones ordinarias, para $c=\alpha/(2-\alpha)$,
$$
 t_i^2-c(r_i^2-r_{i+1}^2)=(1+c)t_i(t_i-\alpha r_i)\ge-O(\delta).
$$
Una excepción se paga minimizando la cuadrática de la derecha, con coste $\le c^2r_1^2/(1+c)$. Al telescopar quedan
$$
 \sum t_i^2\ge\alpha r_1^2/2-c r_{K+1}^2-O_K(\delta),
 \qquad r_{K+1}\le(1-\alpha)^{K-1}r_1+O_K(\delta).
$$
Para $R=\log(v/a)$, $r_1\to R$. Como $-\log(1-t)-t\ge t^2/2$, el margen límite para la ganancia viene dado inferiormente por $e^{-s}(1-e^{-\alpha R^2/4})$. Este valor supera $\alpha/70$ exactamente para $a<a_\alpha$ de (13). En $a=u$ se usan $s>50/173>2/7$ por derivación de la cota logarítmica y $e^s=99/74<11/8$. El margen es al menos $(8/11)\alpha/(49+\alpha)\ge4\alpha/275>\alpha/70$, luego $u<a_\alpha<v$.

Se elige $K$ con margen, después una tolerancia para el tope y $\delta$ suficientemente pequeñas y finalmente $n$ grande. El fracaso (14) cuesta $O(n^{-2a})$ por tupla. Con $o(n^{2a})$ tuplas su probabilidad real tiende a cero. Si se fuerza el tope con alta probabilidad, (12) exige al menos $(2a-o(1))\log_2 n$ bits de información para este experimento. Al exigirlo a todos los jugadores se puede hacer subir $a$ a $a_\alpha$. No se necesita una sola regla que alcance el extremo.

**Tope cero.** Fijado cualquier entero $K\ge1$, tomo $u<b\le v$ con $r=\log(b/u)<3/K$, subbanda $(n^u,n^b]$ y $H=\lfloor n^{2u}\rfloor$. Para $t=\sum t_i$ se tiene
$$
 w_T\le\sum_{i<j}t_it_j+o(1)\le(1-1/K)t^2/2+o(1).
$$
La primera desigualdad cuenta los excesos individuales, que son $o(1)$, y cada cruce de dos grupos, con primos disjuntos. La segunda es Cauchy. Por $G(t)\ge t^2/2-t^3/6$, $t\ge\eta>0$ da ganancia al menos $e^{-s}\eta^2(1/(2K)-r/6)-o(1)$ salvo el error del relleno.

Para $0<\delta<\min(u,b-u)$ fijo, la subbanda inicial hasta $n^{u+\delta}$ tiene masa límite $r_0=\log((u+\delta)/u)>0$. Se elige $0<\eta<\alpha r_0/4$. Mientras la suma parcial sea $<\eta$ queda en ella masa $\ge r_0/2$ eventualmente. Aceptar menos de $\eta$ en esa prioridad cuesta $O(n^{-u+\delta}/\log n)$ por (9) condicional. El suceso $t<\eta$ exige $K$ pasos así, con todas las sumas parciales pequeñas. El coste total es $O((n^{-u+\delta}/\log n)^K)$ también para no alcanzar la mitad del margen anterior, por la cola de (11). De (12) y luego $\delta\downarrow0$ resulta (15). Para $T\le n^{R'}$, $R'<Ku$, se toma $\delta$ con $K(u-\delta)>R'$ y se usa la unión. Tener un único presupuesto válido para todos los $K$ **fijos** obliga a $B/\log_2 n\to\infty$.

## 5. Experimentos con prioridades conocidas

**Filtraciones directas de §6.1.** Con $2v<\gamma<1$ se fija de antemano un módulo $l_i\in P$ por prioridad y se revelan sus residuos. Condicionando en todos ellos y el azar independiente del adversario, las traslaciones siguen independientes, cada una en una progresión de al menos $H/n^v-1$ términos. Quitar todos los $l_i$ cuesta $O(Kn^{-u})$ de masa y $O(K(n^{-u}+1/n))$ de incidencias normalizadas. En los demás módulos los pasos son invertibles y $n^v/l\ll n^{2v-\gamma}=o(1)$ para la longitud $l$. Bastan (9) y (10) para conservar el ahorro de §5.1 con alta probabilidad. El exponente de fallo de (14) no se deduce de estas cotas condicionales. En cambio dos módulos distintos por prioridad dejan a lo sumo $1+n^{\gamma-2u}=o(n^u)$ candidatos por traslación. Excluirlos todos para $K$ fijo respeta $m_p$ porque $\gamma<1<3u$ y $1-\alpha>0$. Con relleno puro resulta (11).

**Sondas de §6.2.** Para el experimento de (15), $2K$ primos distintos de exponente en $((u+b)/2,b]$ existen por la masa positiva. En cada pareja se excluyen las propuestas compatibles con los índices de intervalos ya recibidos. Con ancho $L_0=\lfloor(1-\alpha)n^u/(2K)\rfloor$ se retiran a lo sumo $K L_0\le(1-\alpha)p/2$ clases. El suceso inductivo correcto es que en cada prueba anterior hayan respondido realmente sus dos propuestas de la prioridad correspondiente. Se define sobre las traslaciones anteriores. Así $h_i$ sigue fresco y la probabilidad de exclusión en cada primo de la pareja es a lo sumo $K L_0(1/p+1/H)=o(1)$.

Cada fila elegida está íntegramente en $U$. Una alternativa en ese módulo tiene al menos $n/p-1$ posiciones y recibe de los otros primos probados a lo sumo $\sum_{q\ne p}(n/(pq)+1)<n/p-1$ eventualmente. Esto justifica el decodificador. El producto de la pareja supera $n^{2u}\ge H$, de modo que restando las clases conocidas $b_p$ se recupera $h_i$ en el suceso inductivo. Una lectura incompatible puede recibir un índice convencional. No hace falta reconocer todos los fallos. El índice cuesta $\lceil\log_2\lceil H/L_0\rceil\rceil=u\log_2 n+O_{K,\alpha}(1)$ bits por pareja. Con probabilidad $1-o(1)$ se acierta en todas, la masa de pruebas es $o(1)$ y en el último lote solo hay rellenos frescos. Junto con (15) da la igualdad de primer orden para esa regla.

**Tres consultas de §6.3.** Con $\alpha=9/10$, $K=2$, $A=P$, $2v<\gamma<1$, las prioridades producen conjuntos disjuntos de primos y $w_T\le t_1t_2+o(1)$ en todo resultado. Fijada la semilla del adversario, el árbol tiene a lo sumo $(1+\lceil n^v\rceil)^3$ transcripciones. El próximo primo, o la parada, queda determinado por las clases leídas. La cola del relleno resiste esta unión. Para $F(x)=-\log(1-x)-x$ se obtiene
$$
 G(s)-w\ge e^{-s}\big(1-e^{-F(t_1)-F(t_2)}\big)-o_{\mathbb P}(1).
$$
Basta que $t_1\ge\alpha s$ o $t_2\ge\alpha(s-t_1)$ salvo una tolerancia pequeña. En el segundo caso minimizar $t_1^2+\alpha^2(s-t_1)^2$ da $t_1^2+t_2^2\ge s^2\alpha^2/(1+\alpha^2)$ a esa precisión. El primer caso da más. El control comprueba directamente que $(2/7)^2\alpha^2/(2(1+\alpha^2))>-\log(1-e^s\alpha/70)$.

Para verificar la disyunción de masas, se atribuye cada consulta a la primera propuesta que acertó, o al relleno. Aunque se lea dos veces un primo, alguna prioridad aparece a lo sumo una vez. Para cada $i$ y cada una de las cuatro posibilidades de su aparición se fijan la semilla, $h_{3-i}$ y las monedas de relleno. Hasta la consulta designada se calcula omitiendo $i$, de modo que el módulo $p$ que se va a leer es fijo, si se llega a esa consulta. Entonces se introduce solo $h_i\bmod p$. Después se vuelve a omitir $i$. Una rama irrealizable se completa legalmente usando solo los mismos datos, conservando las respuestas ya leídas. La conjetura correcta reproduce la tupla por inducción en las consultas.

En cada simulación el cambio de ley se hace condicionando *solo* en el residuo necesario, si lo hubo. Se calcula $t_i$ sobre la tupla simulada con ambas prioridades verdaderas. Al estudiar $i=2$ los primos todavía disponibles están fijados porque $h_1$ se conoce. Al estudiar $i=1$ se toma todo $P$. Se retira a lo sumo el módulo leído y se aplica (9) en la progresión restante como antes. La unión sobre ocho simulaciones da la disyunción con probabilidad $1-o(1)$. Condicionar en que la conjetura fue correcta invalidaría esa aplicación directa.

Para cuatro lecturas, el primer par con menús completos determina la lista de candidatos de $h_1$. Excluirla en el segundo par no afecta a $h_2$ salvo probabilidad $O((1+n^{\gamma-2u})(n^{-u}+1/H))=o(1)$. El segundo par da entonces la lista de $h_2$. Ambas caben en el complemento de los menús finales. Las cuatro pruebas cuestan masa $o(1)$ y el relleno final es fresco en el suceso de éxito. Esto demuestra la suficiencia para esas dos prioridades.

**Umbral de §7.** Con una prioridad, $0\le\tau<\alpha s$, $d_*=u e^{\tau/\alpha}$ y $d_*<\gamma\le u+d_*$, la función $A_1(t)=e^{-s}(1-e^t(1-t))$ es estrictamente creciente en $t\ge0$. Aunque su derivada sea cero en cero, todo incremento fijo desde cero es positivo. Para $d_*<d<\min(v,\gamma)$, en $(n^u,n^d]$ el centro de (9) supera $\tau$ con margen fijo. Aceptar menos que $\tau$ más medio margen cuesta
$$
 O((n^{-u}+n^{d-\gamma})/\log n)=O(n^{d-\gamma}/\log n)
$$
por $\gamma\le u+d_*$. El exceso de la prioridad es $o(1)$. Aplicando (11), (12) y $d\downarrow d_*$ queda el coeficiente necesario $\gamma-d_*$.

Tres sondas completas permiten recuperar $h$ pues el producto excede $n$. El intervalo comunicado tiene ancho $\lfloor (1-\alpha)n^{d_*}/2\rfloor$ salvo el posible último, así el índice cuesta $(\gamma-d_*)\log_2 n+O(1)$ y excluye todas las propuestas en $p>n^{d_*}$ posteriores. Para $p\le n^{d_*}$ fuera de las sondas se sortean independientemente menús de tamaño $m_p$ solo para demostrar existencia. Para cada $h$ la masa media aceptada es $\le\tau+o(1)$ y la cola a distancia $1/\log n$ es $\le\exp(-\Omega(n^u/\log^2 n))$ por diferencias acotadas con $c_p=1/p$. La unión sobre $H<n$ permite fijarlos antes de jugar. Para $\tau=0$ esa subbanda es vacía. Condicionando en $h$ los rellenos siguen frescos y $w_T\ge0$ basta para la cota superior. El cálculo $A_1(\alpha s)\ge e^{-s}(\alpha s)^2/2>\alpha/70$ para $\alpha=9/10$ garantiza el valor intermedio reclamado.

## 6. Consultas de §8 y consecuencia aritmética

**Exponentes y suficiencia.** Con $\lambda_j=\alpha(1-\alpha)^j$ y $0\le r\le s<1$, el ahorro de (17) se escribe
$$
 A_\alpha(r)=e^{-s}\big(1-e^{-J_\alpha(r)}\big),\qquad
 J_\alpha(r)=\sum_{k\ge2}\frac{r^k\alpha^k}{k(1-(1-\alpha)^k)} .
$$
En $\alpha=1$ solo sobrevive la primera prioridad en el producto. La serie se mayoriza por $\sum_{k\ge2}s^k/k$. Es continua y estrictamente creciente en $r$ y $J_\alpha\le J_1$. El término cuadrático y el margen de §4 dan $A_\alpha(s)>\alpha/70$. Así para $0\le g_0<A_\alpha(s)$ existen las raíces $r_-\ge r_+$ de $A_\alpha(r_-)=A_1(r_+)=g_0$, con $u<d_-=v e^{-r_-}\le d_+=v e^{-r_+}\le v$. Ambas raíces coinciden en el límite $\alpha\uparrow1$ por convergencia uniforme y monotonía estricta. La densidad uno se usa solo para la función auxiliar. Para $\alpha=9/10$, $g_0=9/700$, el control da
$$
 0{,}407907<d_-<0{,}407908,\qquad
 0{,}415573<d_+<0{,}415574 .
$$

Reconstruyo la parte de (4) que se necesita para la cota suficiente. Para un lote con prefijo de unión $U$, elegir las $m_p$ clases de menor $|\Delta_{p,z}U|$ acota cada desviación por $\sqrt{V_p(U)/(1-\alpha)}$ contando las $p-m_p+1$ del último valor o superiores. Para sumar los errores, agrupo lotes consecutivos hasta alcanzar masa $\delta=1/\log n$, con resto final. Antes de cada lote ha pasado dentro del grupo masa $<\delta$. Si $U_0$ es la unión al iniciar el grupo, $|U-U_0|$ está dominada por el grado añadido. Por §2 se tiene $|\Delta_{p,z}(U-U_0)|\le2\delta+O(\rho)$ y lo mismo acota la diferencia de raíces de $V_p$. Cauchy y (2) dan
$$
 \sum_{\text{grupos}}\sum_{p\ \text{en el grupo}}\frac{\sqrt{V_p(U_0)}}p
 \ll \sqrt{s_n n^{-u}(1+s_n/\delta)}=o(1).
$$
También vale para indicadores de huecos y cualquier subfamilia ordenada.

En un lote de masa $t$ los huecos nuevos tienen proporción al menos $(1-t)$ veces la anterior, salvo las desviaciones sumadas y los redondeos por fila. En efecto la pérdida de huecos es a lo sumo la suma de impactos individuales en ellos. Hay igualdad a esa precisión en los lotes unitarios. Se consultan en orden los primos hasta $n^{d_+}$ en lotes unitarios y se añade la cola de masa $r_++o(1)$ como un solo lote sin consultas posteriores. Resultan al menos $e^{-s+r_+}(1-r_+)-o(1)$ huecos en proporción porque $\sum p^{-2}=o(1)$. Así la ganancia es $\le g_0+o(1)$ y se usan $O(n^{d_+}/\log n)$ lecturas. Para $d_+=v$ se obtiene la pérdida de Poisson por ambos lados sin hipótesis sobre el mínimo libre.

**Simulación auxiliar.** Tomo los primeros $m_p$ residuos de cada menú y monedas independientes $Z_p$ que eligen un índice uniforme. En la partida auxiliar se responde siempre así. Fijada la semilla del adversario, cada rama observada fija exactamente los índices de los primos consultados $Q$. Para comprobarlo basta cambiar cualquiera de los demás índices. Por inducción, la próxima consulta y la respuesta a ella se mantienen hasta la parada. En consecuencia, condicionalmente en esa rama, los índices restantes siguen teniendo la ley producto original.

Ordeno $Q$ por primera lectura, suprimiendo repeticiones. Sea $f$ el indicador de huecos justo antes de añadir la nueva clase leída de $p$, $z=Ef$. El nuevo valor es $(1-1/p)z-\Delta_{p,Z}f/p$ con $Z$ la clase correspondiente al índice. El menú está fijado antes de revelar el índice. La esperanza condicional del último término tiene módulo $\le p^{-1}\sqrt{pV_p(f)/m_p}$ por Cauchy. La suma de esos módulos es $o(1)$ en cada camino por la agrupación anterior y $m_p/p\ge\alpha/2$ eventualmente.

El producto acumulado de $1-1/p$ incluido el primo actual es previsible y $\ge1-s_n>1/2$. Al dividir la recurrencia por ese producto, los errores centrados forman diferencias de martingala de módulos $O(1/p+1/n)$. Se completa con ceros tras la parada hasta $N$ pasos. Por ortogonalidad la varianza final es $O(\sum_{p\in P}p^{-2})=o(1)$. Esto da (20), $z_Q=e^{-s_Q}+o_{\mathbb P}(1)$. El orden empleado es el de lectura, aunque haya respuestas jugadas mucho antes.

**Acoplamiento.** Si $m\le n^d$ con $u<d<d_-$ fijo, para $0<\xi<v-d$ los primos consultados mayores que $n^{d+\xi}$ cuestan masa a lo sumo $n^{-\xi}$. Los demás cuestan $\le\log((d+\xi)/u)+o(1)$. Haciendo bajar $\xi$ queda masa sin consultar al menos $\log(v/d)-o(1)>r_-$ con margen fijo. Se fija $\eta\in(0,1)$ con $(1-\eta)\log(v/d)>r_-$. El jugador marca cada primo independientemente con probabilidad $\eta$ y responde con $Z_p$ en los marcados. En los demás usa $K$ prioridades frescas de §4 de B-172 con $2v<\gamma<1$, comunes a los primos, y $Z_p$ de relleno.

Dada la simulación auxiliar observada, la probabilidad de marcar todo $Q$ es $\eta^{|Q|}\ge\eta^m$. En ese suceso el camino es el mismo por inducción en las consultas. Las demás marcas siguen independientes. Por varianza $\le\sum p^{-2}$ la masa $r$ de los no marcados es $(1-\eta)(s_n-s_Q)+o_{\mathbb P}(1)$ y supera $r_-$ con margen fijo salvo probabilidad $o(1)$ uniforme. Quedan frescas las traslaciones y monedas de los no consultados.

Por (20) se puede elegir $\beta_n\downarrow0$ de modo que $|z_Q-e^{-s_Q}|\le\beta_n$ con probabilidad $1-o(1)$. Fijada una simulación de ese suceso y fijadas las marcas con dicho margen, las ofertas reducidas a $m_p$ elementos dan por (9) masas $t_i=r\alpha(1-\alpha)^{i-1}+o_{\mathbb P}(1)$ para $i=1,\ldots,K$ fijo. Se parte de los huecos de $Q$. Por (10) y exceso individual $o(1)$, tras las prioridades quedan $z_Q\prod_i(1-t_i)+o_{\mathbb P}(1)$ huecos en proporción. El relleno añade $e^{-s+s_Q+\sum t_i}$ como factor. La ganancia es por tanto
$$
 e^{-s}\left(1-e^{\sum t_i}\prod_i(1-t_i)\right)+o_{\mathbb P}(1).
$$
Con los valores geométricos la cola de masas es $r(1-\alpha)^K$. La convergencia a $A_\alpha(r)$ es uniforme para $0\le r\le s$, y truncar $r$ en $s$ cuesta $o(1)$. Se elige $K$ con margen, después $\epsilon>0$ menor que ese margen.

Las simulaciones buenas tienen masa $1-o(1)$ **antes** del marcado. En cada una se paga al menos $\eta^m$ y la probabilidad condicional de superar $g_0+\epsilon$ es $1-o(1)$ uniformemente. Multiplicar y sumar da (19), sin descontar un error aditivo que podría superar $\eta^m$. Para consultas privadas crecientes esto puede ser una probabilidad muy pequeña. Para un árbol determinista basta una historia de probabilidad positiva para contradecir la garantía uniforme. Si $\liminf\log(1+m)/\log n<d_-$ se elige $d$ intermedio mayor que $u$ y se aplica en una subsucesión. Con $g_0=0$ resulta el exponente exacto $v$ en el sentido de §8.

**Aplicación al 688.** Cualquiera de los topes de §10 de B-172 para densidad fija y todos los tamaños grandes con el coste estrictamente insuficiente correspondiente excluiría una subsucesión $w_*\to0$. Se obtendría $\liminf w_*\ge w_0>0$. Se tiene $u>1/e$ porque $e>65/24>100/37$. Para $0<c<u$, una clase por cada primo $n^c<p\le n$ y $h$ huecos, la monotonía del exceso y el recuento elemental dan
$$
 1-h/n+w_*\le ED_{\rm total}\le-\log c+o(1).
$$
En particular todo $c$ fijo entre $e^{-1-w_0}$ y $u$ quedaría excluido para coberturas en cada tamaño grande, y también los mayores por monotonía. Así $\limsup\varepsilon_n\le e^{-1-w_0}<1/e$, sin exigir alcanzar el supremo finito. No se ha construido aquí tal adversario.

## 7. Aportaciones nuevas del revisor, pendientes de otra revisión

Las conclusiones revisadas arriba no dependen de estas propuestas de «lectura_bits». El reconocimiento de clases mediante la unión en §7.3 coincide con una observación independiente de «lectura_muestras», que se acredita en §8.

### 7.1. Umbral mejorado para densidad fija

Conservo el experimento de §5.1 de B-172 y uso $F(x)=-\log(1-x)-x$. Propongo sustituir $a_\alpha$ en la necesidad de primer orden por $a'_\alpha=v e^{-R'}$, donde $R'$ es la raíz positiva en $(0,s)$ de
$$
 \frac2\alpha F(\alpha R'/2)=-\log(1-e^s\alpha/70).
$$
En efecto $F(x)/x=\sum_{k\ge2}x^{k-1}/k$, prolongada por cero, es creciente y convexa en $[0,1)$. Aplicar Jensen con pesos $t_i/r_1$ en $t_i$ y el peso restante $r_{K+1}/r_1$ en cero da
$$
 \sum_i F(t_i)\ge r_1\frac{F(z)}z,\qquad z=\frac{\sum_i t_i^2}{r_1}.
$$
En el suceso bueno de §4, $z\ge\alpha r_1/2-c r_{K+1}^2/r_1-O_K(\delta)/r_1$. Con $r_1\to R=\log(v/a)>0$, el minorante de la suma se puede acercar tanto como se quiera a $(2/\alpha)F(\alpha R/2)$ eligiendo primero $K$ grande, luego $\delta$ pequeña y finalmente $n$ grande. El nuevo valor supera estrictamente $\alpha R^2/4$ para $R>0$ por el término cúbico. De ahí $a'_\alpha>a_\alpha$. El coste de los sucesos malos sigue siendo $O(n^{-2a})$. Para $\alpha=9/10$ el control da
$$
 0{,}374977<a_\alpha<0{,}374978,\qquad
 0{,}379293<a'_\alpha<0{,}379294 .
$$

### 7.2. Dos cortes distintos para dos prioridades

**Propuesta más fuerte para $\alpha=9/10$.** Tomo dos prioridades en todo $P$, $2v<\gamma<1$. Si en una sucesión $w_*=o(1)$ se impone el tope $9/700+o_{\mathbb P}(1)$ a esta regla, propongo
$$
 \liminf \frac{I(Y;M)}{\log_2 n}>0{,}80194 .
$$
En particular la misma necesidad se aplicaría a los bits para imponerlo a todos. Frente a $O(n^{0{,}80194})$ tuplas tras fijar la semilla, esta regla superaría el tope con margen fijo y alta probabilidad. El recurso aquí es el número de tuplas completas.

**Localización del fracaso.** Pongo $L=-\log(1-e^s\alpha/70)$ y $\delta=10^{-7}$. Para cada tupla fija, por la cuenta de dos prioridades de §5, si $F(t_1)+F(t_2)>L+\delta$ la ganancia supera $9/700$ al menos en $e^{-s-L}(1-e^{-\delta})$ salvo el error determinista $o(1)$ y el del relleno. Para una tolerancia menor que la mitad de ese margen basta acotar la probabilidad de
$$
 (t_1,t_2)\in C=\{(x,y)\in[0,1/3]^2:F(x)+F(y)\le L+\delta\}.
$$
Se tiene $t_i\le s_n<1/3$ eventualmente. Para $(x,y)\in C$ defino
$$
 a(x)=v e^{-x/\alpha},\qquad b(x,y)=v e^{-x-y/\alpha},\qquad B(x,y)=a(x)+b(x,y).
$$
Son cortes admisibles como límites por arriba. En efecto $x^2+y^2\le2(L+\delta)$ y
$$
 \max(x/\alpha,x+y/\alpha)^2\le 2(L+\delta)(1+\alpha^{-2})<(2/7)^2<s^2.
$$
Así ambos superan $u$. Demuestro abajo que $B>0{,}80194$ en $C$.

Para cada punto de $C$ se pueden pues elegir $u<a_1<a(x)$ y $u<a_2<b(x,y)$ con suma $>0{,}80194$. Se puede mantener en un entorno del punto, con $\zeta>0$ fijo en ese entorno,
$$
 x\le\alpha\log(v/a_1)-\zeta,\qquad
 y\le\alpha(\log(v/a_2)-x)-\zeta.
$$
Por compacidad basta una colección finita de esos entornos. Para una tupla fija, la primera condición en las masas reales obliga a una desviación de la prioridad 1 en la cola $(n^{a_1},n^v]$ de al menos $\zeta/2$ eventualmente. La probabilidad es $O(n^{-a_1}/\log n)$ por (9). Fijado $h_1$, en $(n^{a_2},n^v]$ queda masa al menos $\log(v/a_2)-t_1-o(1)$, pues se resta a lo sumo toda la aceptación anterior. La segunda condición obliga allí a otra desviación de al menos $\zeta/2$ con probabilidad condicional $O(n^{-a_2}/\log n)$. Se multiplican las cotas por condicionamiento y se suman los entornos. El mínimo de las sumas $a_1+a_2$ de la colección finita supera estrictamente $0{,}80194$. La cola del relleno es despreciable a esta escala. La unión y (12) dan las dos conclusiones, con ese mínimo fijo. En esta prueba no se paga un fallo de (10a), porque el producto de dos factores se obtiene directamente por el resto chino.

**Certificado.** Sea $\mu=23/5$ y
$$
 \Phi(x,y)=B(x,y)+\mu(F(x)+F(y)-L).
$$
Como $F''(t)=1/(1-t)^2\ge1$ para $0\le t<1$ y $B$ es suma de exponenciales de formas afines, la Hessiana de $\Phi$ domina $\mu$ veces la identidad. En $z=(31/200,17/200)$ el [control](control.py) verifica con racionales
$$
 \Phi(z)>0{,}801945,\qquad
 |\partial_1\Phi(z)|<0{,}005,\qquad |\partial_2\Phi(z)|<0{,}0013.
$$
Aquí $\partial_1\Phi=\mu x/(1-x)-a(x)/\alpha-b(x,y)$ y $\partial_2\Phi=\mu y/(1-y)-b(x,y)/\alpha$. Integrar la cota de la Hessiana en el segmento desde $z$ y completar cuadrados da en todos los puntos de $C$
$$
 B\ge\Phi-\mu\delta
 \ge\Phi(z)-\frac{\|\nabla\Phi(z)\|^2}{2\mu}-\mu\delta
 >0{,}801945-\frac{0{,}005^2+0{,}0013^2}{2\mu}-\mu\,10^{-7}>0{,}80194 .
$$
La prueba da una cota inferior, sin afirmar optimalidad.

**Corolario propuesto para tuplas próximas.** Por cada semilla inicial independiente, basta que haya $O(n^{0{,}80194})$ tuplas legales de referencia prefijadas y que cada tupla real $M$ tenga alguna referencia $M'$ con
$$
 \sum_{p:M_p\ne M'_p}1/p\le 10^{-8}.
$$
En efecto, $e^{-s-L}=74/99-9/700>7/10$ y $1-e^{-\delta}\ge\delta/(1+\delta)$. Por ello se puede fijar una tolerancia de $3\cdot10^{-8}$ en el fracaso anterior. Con alta probabilidad todas las referencias dan ganancia mayor que $9/700+3\cdot10^{-8}$ usando el mismo $Y$. Para esa regla las respuestas coinciden donde coinciden los menús, porque se usa una moneda propia por primo. Cambiar una respuesta puede subir el exceso a lo sumo en $1/p+1/n$ retirando la vieja y contando solo la clase añadida. El mismo coste vale en el otro sentido. Así $|w-w'|\le10^{-8}+N/n$, aunque la referencia más próxima se elija al final. Queda margen fijo para la partida real.

No basta en esa prueba medir $\sum_p |M_p\mathbin{\triangle}M'_p|/p^2$. Contra las dos prioridades conocidas se aplica la política de cuatro consultas de §6.3 de B-172 y se toma una sola referencia con menús completos. Se pueden ofrecer todas las clases salvo las de las dos listas, con lista vacía si una pareja fuera incompatible. Se excluyen a lo sumo $2(1+n^{\gamma-2u})=o(n^u)$ clases por primo en toda historia. Así la distancia por residuos es $o(1)$ uniformemente, pero esa política impone la pérdida de Poisson a la regla de prueba. Este ejemplo se limita a esa regla particular.

### 7.3. Ley empírica completa con lecturas deterministas

**Propuesta.** En lotes unitarios existe una política con $O(n^v/\log n)$ lecturas que, para todas las respuestas, hace converger la distribución empírica del grado a $\operatorname{Pois}(s)$ en norma uno. Se consigue sin hipótesis sobre $w_*$. Bajo $w_*=o(1)$ el exponente necesario para esta conclusión es por tanto también $v$, pues la convergencia del átomo cero ya implica $w=G(s)+o(1)$.

Para ver qué conoce la política, incluso la unión de las filas de un prefijo identifica todas las clases jugadas. Para cualquier $p\in P$ y clase distinta de la jugada, o si $p$ no se jugó, los otros primos cubren en esa clase una masa multiplicada por $p$ de a lo sumo $s_n+O(pN/n)<1-p/n$ eventualmente. Esto se sigue del recuento frente a un primo nuevo quitando $p$. La propia clase tiene masa multiplicada por $p$ al menos $1-p/n$. Las filas íntegramente contenidas en la unión son por tanto exactamente las jugadas. En el modelo de lecturas basta directamente leer cada respuesta al cerrar su lote.

Escribo $\mathbf f(x)=e_{D(x)}$ para el vector indicador del grado, con coordenadas en $\mathbb N_0$, $\nu=E\mathbf f$ y
$$
 W_p(\mathbf f)=p^{-1}\sum_z\|\Delta_{p,z}\mathbf f\|_2^2 .
$$
En cada paso ofrezco los $m_p$ residuos de menor norma de la desviación vectorial. Su máximo es $\le\sqrt{W_p(\mathbf f)/(1-\alpha)}$. Para un vector fijo, sumar (2) sobre sus coordenadas da $\sum_{p\in P}W_p(\mathbf f)\le1+3\lceil n^v\rceil^2/n$, pues $E\|\mathbf f\|_2^2=1$. Para la agrupación de §6 con $\delta=1/\log n$, si $D'$ es el grado añadido desde que comenzó el grupo y $\mathbf f_0$ el vector al comienzo, entonces $\|\mathbf f-\mathbf f_0\|_2\le\sqrt2 D'$ punto a punto. Por triangular,
$$
 \|\Delta_{p,z}(\mathbf f-\mathbf f_0)\|_2\le \sqrt2(2\delta+O(\rho)).
$$
La misma cota controla las diferencias de $\sqrt{W_p}$. La suma por grupos de §6 da, uniformemente en todas las historias,
$$
 \sum_{p\in P}p^{-1}\|\Delta_{p,z_p}\mathbf f_{\text{antes de }p}\|_2=o(1).
$$

Sea $S e_k=e_{k+1}$ el desplazamiento. Al jugar $z$ en $p$ se actualiza exactamente
$$
 \nu_{\rm nueva}=\big((1-1/p)\operatorname{Id}+S/p\big)\nu
                 +(S-\operatorname{Id})\Delta_{p,z}\mathbf f/p.
$$
El primer operador es contractivo en norma dos. La suma de normas de los errores es $o(1)$, así la distancia dos a la convolución de Bernoulli de parámetros $1/p$ es $o(1)$. Esta convolución converge en norma uno a $\operatorname{Pois}(s)$. En efecto la distancia uno entre $\operatorname{Bern}(t)$ y $\operatorname{Pois}(t)$ es $O(t^2)$ por los átomos cero, uno y la cola. Las convoluciones por probabilidades son contractivas en norma uno, $\sum p^{-2}=o(1)$ y la suma de Poisson independientes tiene parámetro $s_n\to s$. Para pasar la ley empírica de norma dos a uno basta truncar a grados $\le K$, pagar $\sqrt{K+1}$ en esas coordenadas y $O(1/K)$ en las colas por el primer momento uniforme. Se deja crecer $K$ tras el límite en $n$.

La misma ley completa vale para el relleno puro de tuplas fijas. En cada posición el producto de Bernoulli de parámetros $V_p(x)$ da una suma de distancia uno $O(\sum m_p^{-2})$ a $\operatorname{Pois}(V(x))$. La distancia uno entre leyes de Poisson de parámetros distintos es a lo sumo dos veces su diferencia absoluta, acoplando con una Poisson del incremento. Se usa $E|V-s_R|=o(1)$ y la concentración de §2 para cada átomo finito, con igual sensibilidad. El primer momento controla la cola. Por tanto las políticas de §§6.1–6.3 de B-172 que dejan solo relleno salvo sondas de masa $o(1)$ también imponen la ley completa a sus reglas específicas. En el suceso de éxito la tupla final está fijada sin usar las monedas de ese relleno.

### 7.4. Por qué hay que centrar en (10a)

Además del ensayo de §2, el análogo uniforme $\mathbb E|C|^2\ll n^{-2u}$ sin quitar $c$ puede fallar asintóticamente. Fijo $\alpha=1/2$, $S=P$, $H$ como en §5.1 de B-172, $B_p=\{0,\ldots,\lfloor p/2\rfloor-1\}$ y $g_p(x)=1_{x\bmod p\in B_p}-|B_p|/p$. Sean signos independientes equiprobables $\epsilon_p$ y $W(x)=\sum_p\epsilon_p g_p(x)/p$. En cada $x$,
$$
 \mathbb E_\epsilon W^2=\sum_p g_p(x)^2/p^2\ge\tfrac19\sum_p p^{-2},
 \qquad
 \mathbb E_\epsilon W^4\le3(\mathbb E_\epsilon W^2)^2.
$$
Por Hölder, $\mathbb E_\epsilon|W|\ge(\mathbb E_\epsilon W^2)^{3/2}/(\mathbb E_\epsilon W^4)^{1/2}$. La simetría da una elección de signos con $E[(W)_+]\gg(\sum p^{-2})^{1/2}$. Se fijan esos signos, $f=1_{W>0}$ y $M_p=B_p$ para signo positivo, su complemento para signo negativo. Antes de extraer $h$ ya están fijados los menús y la prueba. El centro modular de (10a) es exactamente $c=E(fW)$ por definición de $\Delta$. Así $c^2\gg n^{-v}s_n$, mientras que $\mathbb E|C-c|^2\ll n^{-2u}=o(n^{-v})$. La desigualdad triangular inversa en norma dos descarta la cota sin centrar. El ejemplo se refiere a pruebas fijas generales, sin exigir que $f$ proceda de los huecos de una prioridad anterior.

## 8. Evidencia, límites y relevo

**Verificación de versiones.** Al finalizar la lectura cotejé la referencia local «9b786712327b1abdf2ec26cbb0d686839fa55881», versiones 24/6/43. Se mantienen la reserva, la ficha y las cinco fuentes sin diferencias respecto de la cabeza asignada. Volví a cotejar las fuentes y la reserva en «f562907f9e782d611c3649ffcab1acec53816f9e», versiones 24/6/43, sin cambios. Leí selectivamente en esa referencia los dictámenes de «lectura_muestras» y «lectura_tuplas». En el primero, §6.1 obtiene de forma independiente la identificación de las clases y da incluso el criterio $pE(UX_{p,z})>1/2$, ya que $s<1/2$. La política para la ley completa en §7.3 no requiere esa mejora del criterio. Estas dos comparaciones no se usan como premisas.

~~~text
33867a9e3ce50bd1b97921da9b9fbea2e26293d56d3a6b5c287de1407c5a8a6d  research/reviews/muestras/informe.md
078e139f73d346e3bbb32a1d1242fc5fd4f1a86ddf782fb258d2432ccb69121a  research/reviews/tuplas/informe.md
07bda1ff35ee1b8f3e08d4b4036d70fc9a62f4e6e3fa7da62609140750c3c3d0  research/reviews/bits/control.py
~~~

El último SHA-256 corresponde al control propio en la copia asignada. Con Python 3.12.14 ejecuté desde la raíz los siguientes pares, también con «-O» después de «-B», con las mismas salidas. Se obtuvieron códigos 0 y 10 en cada par.

~~~sh
python3 -B research/packets/ofertas_prefijo/verificar.py
python3 -B research/packets/ofertas_prefijo/verificar.py --self-test
python3 -B research/reviews/bits/control.py
python3 -B research/reviews/bits/control.py --self-test
~~~

~~~text
CONTROL_OK historias=2160 palabras=243 criba=256 sondas=100489 fallos_previstos=12793 prioridades=243 simulaciones=3362 marcas=192 ternas=36 cota_1e18=25852823089327943
VIOLATION: menú común para los 77 prefijos 0 6
CONTROL_OK canal=10 progresiones=244 sin_centro=19 particiones=806 extremos=8 sondas=251 hojas=15 jugadores=14112 marcas=117600 ley=480 referencia=63001 aciertos=55920 propuesta>40097/50000
VIOLATION: congelar la hoja real 1 > 1/2
~~~

El programa propio solo usa la biblioteca estándar y operaciones enteras y racionales. Para $0\le x<1$ acota $-\log(1-x)$ con los primeros 22 términos y resto $\le x^{23}/(23(1-x))$. En $J_\alpha$ suma hasta $k=15$ con resto $\le r^{16}/(16(1-r))$. En §7.2 encierra $e^{-x}$ entre las sumas alternadas hasta grados 13 y 14. Las ocho comparaciones de extremos se hacen frente a $L$, usando la serie logarítmica de §6 en vez de truncar el producto de (17).

* En $n=512$ se recorren progresiones de paso uno o un primo de la banda con todos sus residuos, retirando ese módulo. Se comprueban las energías centradas y la cota sin segunda sustracción a la escala de (10). El caso con 19 primos de $n=16384$ comprueba la separación de §2. Se prueban también 806 particiones de masa unitaria con cuatro prioridades, un resto y a lo sumo una aceptación excepcional, en una malla de paso $1/12$.
* En $n=1000$ la terna inicial distingue 251 traslaciones con perfil no nulo a partir de la unión. Dos sondas solo dan 221 pares. El último intervalo de la partición tiene longitud uno. Para el árbol se eligen dos semillas, cinco monedas con $2,2,3,3,4$ opciones, dos prioridades con siete valores cada una y consultas adaptativas, tardías o repetidas. Se contrastan las ocho simulaciones en cada partida, las fibras de las monedas no leídas, los incrementos de (20), su ortogonalidad y el peso de las marcas con $\eta=1/3$. Las siete opciones de cada traslación se eligieron para una comprobación finita de la simulación.
* La política vectorial recorre los 120 órdenes de los cinco primos y las cuatro secuencias de respuestas legales en cada orden para $\alpha=1/10$. Se comprueban la identificación por $U$, el cuantil vectorial y la recurrencia de cada átomo. Para las cuatro sondas se ensayan además las $251^2$ parejas de traslaciones con la misma moneda de relleno fijada y la referencia de menús completos. En 55 920 se acepta la segunda traslación en las dos sondas de la segunda pareja. En todas se comprueban legalidad y cambio de pérdida. El valor $H=251$ se usa para contrastar la lógica finita, sin pretender la escala $2v<\gamma$ de la garantía asintótica de cuatro lecturas. La falsación deliberada del programa es el fallo de la ley producto de §3 en la hoja real.

Los ensayos finitos no demuestran las conclusiones asintóticas. Pasaron «git diff --check» y «python3 -B tools/check_public.py» en la copia asignada, con «1710 archivos, 330 módulos, 161 lemas y objetivos, 39 investigaciones y 6 reservas. Control local OK.». Se cotejaron además los dos ficheros nuevos mediante «git diff --no-index --check» contra el fichero vacío, sin diagnósticos de espacios y con código 1 por la existencia de diferencias. No se ejecutó Lean ni la verificación global.

**Límite y siguiente ensayo.** El coste suficiente conocido de B-172 para impedir $9/700$ frente a toda respuesta tiene una potencia de $n$ en los bits. Las necesidades de §§4 y 7.2 tienen una potencia de $n$ en las tuplas. Sigue faltando un adversario con un presupuesto que active la implicación aritmética. Como primer ensayo, tras una revisión independiente de §7.2, acotar el número de tuplas de referencia que se necesitan para aproximar las ofertas de §3 de B-172 cobrando toda etiqueta modificada. Contrastar primero el caso de prefijos que sean traslaciones de un único perfil y exigir masa modificada $\le10^{-8}$ sobre la partida completa. La cota por residuos cambiados falla ya con cuatro consultas contra la regla de prueba. Este ensayo a densidad fija es distinto del de ternas con omisiones de «lectura_tuplas». Ninguna de las dos preguntas del 688 queda resuelta.
