# B-342 · Revisión de las predicciones por grupos en filas de distinta longitud

**Dictamen favorable como prueba escrita a los §§1–7 completos**, con los dominios de (1)–(29) y las distinciones indicadas abajo. No encontré un paso inválido en las dos cotas ni en la construcción. La cota incondicional para el mejor acierto por cruce vale para listas subpolinómicas y da el orden en $\lambda$ en (20). La conclusión para $M^{.010}$ grupos y pérdida sublineal usa el sorteo uniforme de la etiqueta, o la decisión común de (15a) con sus hipótesis. No se deduce una mejora de $1/e$.

## Encargo, fuentes y criterio de refutación

Codex, revisión matemática independiente del lote 243, 28 de diciembre de 2026 UTC. La plaza reservada es `lectura_filas342`. La lectura anterior se interrumpió por un reinicio técnico sin dejar dictamen. El relevo `cotejo_filas342` hizo esta lectura desde las fuentes, sin intervenir en la producción de `filas_desiguales` y `cierre_filas342`.

* Rama `r20/lectura_filas342`, reserva `4684204fea0ca11989671146cba12869878c4c3b`, copia `40e21bee33a6453cee5306a6e8448115c6f4b87c`. La diferencia es la asignación del catálogo. Versiones 143/15/305. Clave de B-342 `c68a7622cf8671e8dd421b5ad3052eb9ccbfcafbdfd14455d988a9c9e4e8a3d7`.
* Edición revisada `0b3a1f6abcb55faddb19fb64f512eb053097b6e9` del [informe](../../packets/filas_desiguales/informe.md), SHA-256 `c7dd1c713f0f8d1df3308ee5283a77c9daa33a00d8ead0dff81294edb6cc0db8`, y su [programa](../../packets/filas_desiguales/verificar.py), SHA-256 `72c17537d2d20e592c0ef9b82315aa29836a2e9e55cb7606b60afe998ee04b78`. Coinciden con los dos ficheros de la copia.

Estudié si alguna asignación de una clase completa por primo podía invalidar (4), (6), (15)–(21) o el ejemplo (27)–(29). Primero separé lo que se sortea en cada cruce de lo que se selecciona una sola vez en el sitio. Busqué pérdidas de uniformidad al pasar de la trayectoria a la fila y de la fila a las tres franjas. Para los centros probé a contar una arista por cada testigo de un mismo par $(a,t)$ y a reconstruir caminos con el mismo extremo y productos distintos. El criterio de cierre es localizar el primer paso inválido o reconstruir los dos límites y la transferencia al #688, manteniendo explícita toda hipótesis pendiente. La numeración remite al informe.

## 1. Excesos, pesos y elección de la fila

Las entradas aritméticas se obtienen directamente. El binomio central de orden $2h$ es divisible por el producto de los primos en $(h,2h]$ y vale a lo sumo $4^h$. Sumar con $h$ potencia de dos hasta la primera potencia que cubra $x$ da $\vartheta(x)=O(x)$. Al separar los primos $\le\sqrt x$ queda $\pi(x)=O(x/\log x)$. El recuento de factores en $\lfloor x\rfloor!$ difiere de $x\sum_{r\le x}(\log r)/r$ en valor absoluto a lo sumo en
$$
 \vartheta(x)+x\sum_{j\ge2}\frac{\log j}{j(j-1)}=O(x).
$$
Comparar con la integral de $\log t$ da $A(x)=\sum_{r\le x}(\log r)/r=\log x+O(1)$. Al sumar por partes contra $1/\log x$ el resto acotado contribuye una constante y una cola $O(1/\log x)$. Por diferencia, la masa en $(n^\alpha,n^\beta]$ es $\log(\beta/\alpha)+O_{\alpha_0}(1/\log n)$ incluso si varían $\alpha_0\le\alpha\le\beta\le1$ con $\alpha_0>0$ fijo. Esto cubre tanto el corte móvil como los extremos elegidos por $p,a$ en §6. El redondeo de todas las clases cuesta a lo sumo $\pi(n)$. Si quedan $h$ huecos, restar $n-h$ de la suma de longitudes da la pérdida real. Con $c_n\to1/e$ y $o(n)$ huecos resulta $W=o(n)$, y por inclusión eventual se tiene $w\le W/n$ en $Q$.

En la notación de §1, para dos conjuntos disjuntos $A,B$ de masas positivas hay incluso la versión finita
$$
 E\left(\frac{g_A}{s_A}-\frac{g_B}{s_B}\right)^2
 \le \frac{2w}{s_A s_B}+
 \frac1n\left(\frac{|A|}{s_A}+\frac{|B|}{s_B}\right)^2 .
$$
En los términos cuadrados, $g_C^2=D_C(D_C-1)-g_C$ y tanto $-g_C$ como la diagonal retirada $-\sum_{r\in C}1/r^2$ ayudan. En el cruzado, el coste de sustituir $D_A D_B$ por $g_Ag_B$ es $(D_A+D_B-1)1_{D_A D_B>0}\le g_Q$. Cada pareja ordenada de primos distintos tiene un solo resto módulo el producto y error absoluto de cuenta $\le1$. Los términos principales suman $1+1-2=0$. Así se obtiene (1), con margen para disminuir $s_A$.

Por Cauchy, el primer miembro de (2) se acota por el producto de $\sqrt{E D_P^2}$ y la raíz de la cota anterior, más $w(1/s_A+1/s_B)$. Aquí $E D_P^2=s_P+s_P^2+O(\rho)$ y $w=O(1)$. Para recuperar los indicadores basta $D_P1_{D_A+D_B>0}\le g_Q$. Se usa disjunción de primos, sin restricción de multiplicidad en un sitio.

Para $r_p\in[1,p]$ y $M_p=1+\lfloor(n-r_p)/p\rfloor$, resolver $r_p+(i-1)p\equiv z_q\bmod q$ da exactamente (3), incluido $r_p=p$. Cada clase aporta $M_p/q$ con error $\le1$, de modo que el coste en norma uno de reemplazar $d_{C,p}/(M_p s_C)$ por su probabilidad es $\left|N_{C,p}/(M_p s_C)-1\right|\le |C|/(M_p s_C)$. La suma de los numeradores de las discrepancias sin normalizar es $\sum_xD_P|D_A/s_A-D_B/s_B|$, y la de los tamaños de soporte es $\sum_xD_P1_{D_A+D_B>0}$. Como $pM_p=n+O(p)$ y $s_P\ge c_0$, dividir con los pesos de (4) da esa cota. Una unión finita de excepciones de Markov permite las mismas filas buenas si la elección global de particiones precede a la de la fila. El resultado estima distribuciones de sitios. Por sí solo no controla una multiplicidad creciente ni la etiqueta de procedencia de un sitio.

## 2. Pruebas indexadas y centros racionales

Dentro de $[1,M]$ tomo las franjas exactas (5), un conjunto $S$ de $m\le M^{.036}$ etiquetas largas y las progresiones completas. Si $m=0$ o no hay cortas ricas, (6) es inmediata. En otro caso una corta rica tiene al menos $T=\lceil M^{.0185}\rceil$ sitios distintos en $V_S$. En dos de sus sitios distintos no cabe la misma larga, pues $ab>M$. Los índices posibles son $0,\ldots,\lceil M^{.030}\rceil-1$.

En una terna de contactos con índices distintos fijados, reducir la columna de ordenadas módulo $a_i$ la convierte en $z_{a_i}$ menos $j_i$ veces la columna de abscisas. El determinante se anula módulo el producto de los tres $a_i$. Su módulo es $\le 2M^2<M^{3\cdot .729}$ eventualmente. Para dos puntos distintos la recta ya está determinada porque las abscisas son primos diferentes. Si la diferencia ordenada es $g(v,u)$ con dirección primitiva, cada $a_i$ divide $g(u+j_i v)$. Dos $a_i$ no pueden dividir $g\le M$. Si lo dividiera uno, los otros dos dividirían sendos $u+j_kv$ de módulo $< M/g < a_k$. Serían ambos cero, imposible al restar las dos igualdades. Esto prueba (8) y la coprimalidad con $v$ incluso con solo dos puntos.

La ordenada al origen es $d/v$ con $d=v z_b-u b$. La identidad $gd=b'z_b-b z_{b'}$ y la positividad de ambos productos dan $|d|\le M^{1.942}$. Cada $b$ de la recta que procede de la prueba es coprimo con $v$, pues $v$ divide la diferencia con otro primo de la prueba. Por tanto $(d,v)=(u b,v)=1$. Sustituir $x=z_b+j_i b$ en $vx-d$ da $b(u+j_i v)$ y prueba las congruencias de (9).

Con $J=\lceil M^{.030}\rceil$ se pierden a lo sumo $(mJ)^3$ cortas por pruebas solitarias. Dos ternas que comparten dos contactos se especifican con cuatro pares $(a,j)$ y un número acotado de órdenes. Rectas distintas dan a lo sumo una abscisa común. El coste de ambos descartes, contando a lo sumo $m$ contactos por corta, es $O(m(mJ)^4)$. Basta descartar una vez, sin volver a formar las rectas. Para cada corta rica restante, las ternas son conexas por sustitución de un sitio cada vez y después de una etiqueta en el mismo sitio. La restricción de sitios distintos asegura la de etiquetas distintas. Todos los contactos entran en alguna terna, luego tienen una misma recta.

Agrupar por la fracción reducida permite reunir pendientes distintas. Si $vx=d$ en un contacto, todas las largas de ese centro pasarían por $x$ y ninguna podría cortar a esa corta en otro sitio. Esto contradice $T\ge3$. El entero no nulo $vx-d$ tiene módulo $\le2M^{1.971}$. Una segunda pareja en el mismo centro y sitio exigiría tres primos distintos, de producto $>M^{2.187}$. Se obtiene (10) y la inyectividad por centro.

Para dos centros distintos, compartir cinco largas forzaría que su producto dividiera $dv'-d'v\ne0$, de módulo $\le4M^3<M^{3.645}$ eventualmente. Si $r_a$ cuenta centros por larga, $\sum_a\binom{r_a}2\le4\binom l2$ y $F=\sum_a r_a\ge lT$. Cauchy da (11) por $4m/T^2=O(M^{-.001})$. Se conserva cada larga en un solo centro y se cobra el exceso de etiquetas a lo sumo $4\binom l2$ veces la longitud máxima. Para cada sitio repetido tras este paso se puede cobrar cada repetición a una pareja distinta de largas, pues entre dos largas hay a lo sumo un sitio común. En relación con $mM^{.2708}$ los tres costes respectivos son
$$
 O(M^{.264-.2708}),\quad
 O(M^{.036-.037+.271-.2708}),\quad
 O(M^{.036-.2708}).
$$
El peor es $O(M^{-.0008})$. Esto prueba la afirmación reforzada de (6) con una tasa uniforme, necesaria en (15a).

## 3. Qué predicción se paga y con qué pérdida

En lo que sigue $P,A,B$ son las **franjas completas** de (12), con extremo inferior estricto. Para la pérdida se toma $Q=P\cup A\cup B$. Sus masas tienen límites positivos. La suma de $1/j!$ hasta $j=6$ es $1957/720$ y $.36817\cdot1957>720$. Para toda fila se tiene $n^{.50499}-1\le M_p\le n^{.505}+1$. Las holguras de los dos extremos sucesivos de $A$ y después de $B$ respecto a (5) son
$$
 .000025,\quad .000028708,\quad .00005,\quad .00014529 .
$$
Absorben el redondeo de $M_p$. Las longitudes extremas relevantes son $M_p/a+O(1)\ge n^{.13678}-O(1)$ y $M_p/b+O(1)\le n^{.0151}+O(1)$. Esta elección cambia el ancla respecto del primer ensayo de la ficha. Para el ancla de §6.1 cercana a $.368$ subsiste (4), pero no alcanza el ahorro de §2.2.

Cada cruce lleva peso uno antes de dividir por $n$, incluso con muchos $p,b$ en un mismo sitio. El denominador de una **probabilidad por cruce** tras esa división es $E D_P D_B=s_Ps_B+O(\rho)$. Distingo cuatro observables.

| Regla | Contribución en el cruce | Alcance |
|---|---|---|
| $R$ de (14) | Fracción de las etiquetas presentes contenidas en la unión de la lista, cero si faltan | Sorteo uniforme una vez fijada la lista |
| $R^+$ | Igual a $R$ salvo que se gana si faltan etiquetas | Corrección para (18) |
| (15a) | Alguna etiqueta de una colección común $F_{p,x}$ está en la lista | Misma colección para todos los $b$ de ese $p,x$ |
| $\widetilde R$ | La lista contiene al menos una etiqueta presente | Se puede escoger la más favorable en cada cruce |

Los grupos de cada fila pueden solaparse con cargo por cada aparición según (13). La lista de un par $p,b$ es la misma **en toda la trayectoria**, incluso si se elige tras observar las clases. Esta condición se conserva en todos los recuentos.

### 3.1. Listas de hasta $\lfloor M_p^{.010}\rfloor$ grupos

En una fila de longitud $M$, las selecciones con $b\notin R_S$ pagan por unión a lo sumo $KT|B|=O(M^{.9995})$ éxitos. En los demás grupos, (6) y (13) dan a lo sumo $(1+o(1))CM$ contactos, uniforme aunque los grupos dependan de las clases. Así se obtiene (17) para la regla de alguna etiqueta. Para $R$, en $D_A\ge k$ cada contacto vale como máximo $1/k$. En $D_A<k$ se paga a lo sumo
$$
 s_B E D_P |D_A/s_A-D_B/s_B|
       + (s_B/s_A) k E D_P 1_{D_A>0}.
$$
Aquí se incluyen también los cruces sin etiqueta. El primer término es $O(\sqrt{w+\rho})$, el segundo $O(kw)$, por (2). El coste por fila se agrega con $\sum_p M_p/n=s_P+O(|P|/n)$ y $M_p^{-.0005}\ll n^{-.000252495}$. Con $k=\max(1,(w+\rho)^{-1/2})$ se obtiene (15). Para $w\to0$, la ausencia de etiqueta tiene peso $o(1)$ por el primer término solo.

En (15a) se aplican además los tres descartes de §2 por grupo. Después, a $p,x$ fijos, cada grupo puede cobrar a lo sumo un $b$. La colección común afecta a lo sumo $hL_0$ grupos. Sumar $D_P1_{D_A>0}$ da el término $hL_0w$, con error de descartes independiente de ambos parámetros. Una etiqueta uniforme por $p,x$ reproduce por esperanza los sumandos marginales de (14). El caso $h=L_0=1$ incluye las particiones. La misma prueba no acota el número de grupos cobrados cuando la etiqueta se adapta a $b$.

### 3.2. Adelgazamiento y coste común

Si $w\to0$, $\delta\to0$, $w+\sqrt\rho=o(\delta)$, para toda subfamilia común $A'$ de masa entre $\delta$ y $2\delta$ el error cuadrático es $O(w/\delta+\rho/\delta^2)=o(1)$. Reponer los indicadores cuesta $O(w/\delta)$ y el redondeo relativo de la fila $O(\rho/\delta)$. Por tanto persisten (2) y (4) con error $o(1)$. La subfamilia existe por suma sucesiva porque $\max 1/a=o(\delta)$. El umbral $h_n$ de (16) diverge y $h_nw/\delta\le\sqrt{w/\delta}\to0$. La misma estimación de grado bajo del apartado anterior deja $o(n)$ cruces por debajo de él. Por separado (17) cobra $o(n)$ éxitos si el coste es uniformemente $o(M_p)$, incluido el de una partición de $A'$ por el redondeo $O(n^{.36821})$. Restar ambas excepciones prueba (16). Como $\min n/(pb)\ge n^{.01479}$, la transferencia a parejas ponderadas por $1/(pb)$ tiene error relativo uniforme. La uniformidad de la cota permite tomar el supremo del número de excepciones. El conjunto excepcional puede cambiar con la elección.

### 3.3. Implicación cuantitativa

En una subsucesión con $w\to w_0$ uso $D_B=g_B+1_{D_B>0}$. Si $D_A<k$ con $k>0$ fijo, la indicadora cuesta a lo sumo $w$, y reemplazar $g_B$ por $(s_B/s_A)g_A$ cuesta a lo sumo $s_B\sqrt{E D_P^2}\sqrt{E(g_A/s_A-g_B/s_B)^2}$. La parte repuesta cuesta $\le(s_B/s_A)kw$. Si $D_A\ge k$, la ausencia es imposible y el término de contactos tiene límite superior $Cs_P^*/k$, también para $k<1$. Minimizar la suma de los términos en $k,1/k$ da exactamente (18). Para $w_0=0$ se hace tender $k$ a infinito **después** del límite superior. Si todos los restos son cero, $pab>n$ impide cualquier acierto de $A$ en un cruce y se distingue $R=0$ de $R^+=s_Ps_B+o(1)$.

La hipótesis de (19) debe dar $\eta>0$ y $C$ fijos para toda asignación y todo tamaño grande. Solo la elección del reparto puede adaptarse. Aplicar (18) sobre mínimos de $w$ y resolver la cuadrática en $\sqrt{w_0}$ da $\liminf\min w\ge\omega$. Para cada corte fijo $\exp(-1-\omega)<c<1/e$ están incluidas las tres franjas. Por monotonía del exceso y la capacidad del §1 se obtendría $h/n\ge 1+\log c+\omega-o(1)>0$ para el número $h$ de huecos. Una cobertura en un corte superior se extendería hacia abajo. Pasando al ínfimo de estos $c$ se obtiene la cota condicional para el supremo estricto, sin suponer que se alcance.

## 4. Dos ensayos con selección favorable

En §4.1 se supone la misma sucesión hipotética de pérdida decreciente. Con $k_n$ truncado, el recuento de grado bajo sigue dando $o(n)$ excepciones. Sin el presupuesto compartido, unir hasta $k_n$ etiquetas por sitio en una trayectoria requiere $\le n^{.001}(M_p^{.030}+1)$ plazas, admisibles por $.001<.006\cdot.50499$. Esta recuperación es de etiquetas presentes y no implica probabilidad uniforme alta ante grados mucho mayores que $k_n$.

El ejemplo incondicional de §4.2 respeta las clases completas. Por la masa de cada franja, el número de primos es $\gg n^u$ con $u$ su extremo inferior. El resto cero en $P\cup B$ da trayectorias de longitud $\lfloor n/(pb)\rfloor$, disjuntas entre parejas por el producto de tres primos. En $Y$ hay a lo sumo $n^{.3551}$ sitios. Para un sitio $x$, a lo sumo $2(|Y|-1)$ etiquetas de $A$ dividen alguna diferencia no nula $x-y$, pues $3\cdot .36817>1$. Se excluyen además las ya asignadas. Bastan $O(n^{.3561})=o(n^{.36817})$ exclusiones y cada primo sobrante tiene un resto fuera de $Y$. Así hay exactamente $k$ etiquetas en cada sitio marcado. Agruparlas por pareja requiere $\le n^{.0161}$ plazas por grupo, menor que $M_p^{.036}$, y al completar la partición el coste es $N_{A,p}<M_p$ eventualmente. El éxito condicional es uno, con peso total $\le n^{.3551}/n$ en (14). Ya $P\cup B$ tiene grado a lo sumo dos y pérdida al menos la masa de cruces. Esta construcción no pertenece al régimen de (16).

## 5. La cota uniforme sin hipótesis de pérdida

Esta es la parte en que más importa el orden de las sumas. Fijo primero $\epsilon\in(0,.005]$, $\lambda=\epsilon/10$, un grupo $S$ de (5) y **cualquier** $B'\subseteq B$. Para (21) deben separarse un error sobre la masa de $S$ y otro pagado solo por las cortas de $B'$.

### 5.1. El cociente y la criba

Para $b\in B'$ fuera de $R_S$ basta $T/|X_b|=O(M^{-.0105})=o(M^{-\lambda})$. Las pruebas solitarias y los cruces de rectas se pagan con el primer error. Los centros y soportes de §2 se fijan en todo $R_S$. La suma de longitudes largas en los soportes, con repeticiones, es $\le(1+O(M^{-.0008}))\sum_{a\in S}|X_a|$. Restringir después a $B'$ no aumenta este cargo.

Por (9)–(10) cada contacto restante da $v x-d=ab t\ne0$. El entero de la izquierda es coprimo con $v$, luego cada uno de $a,b,t$ lo es. Además $a|t|\le2M^{1.971-.970}=2M^{1.001}$. Para $a,t$ fijos se obtiene un solo resto de $b$ módulo $v$ y el intervalo de los parámetros enteros de esa progresión tiene longitud $\le Y=M/(a|t|)$. Cada candidato fija $x$. El argumento incluye $v=1$, donde no se restringe el resto.

Para $1\le |t|\le 2M^\epsilon$ se tiene $Y\ge M^{.2658}/2$. Rehago la criba de (23). En el conjunto de libres de cuadrados $\le z=M^{.02}$ coprimos con $v$, cerrado por divisores, escribo $G=\sum_j1/\varphi(j)$. La transformación $y_l=\sum_{l\mid i}\beta_i/i$ tiene inversa $\beta_i=i\sum_{i\mid j}\mu(j/i)y_j$ por cancelación de Möbius. Exigir $\beta_1=1$ equivale a $\sum_j\mu(j)y_j=1$. Usando $\sum_{l\mid(i,j)}\varphi(l)=(i,j)$, la forma cuadrática con entradas $1/[i,j]$ es $\sum_l\varphi(l)y_l^2$. Cauchy da mínimo $1/G$ y lo alcanza $y_l=\mu(l)/(\varphi(l)G)$. Así $|\beta_i|\le i$. Un primo admisible supera $z$ y aporta uno al cuadrado de la suma de los $\beta_i$ por sus divisores. Al ampliar a todos los términos de la progresión, cada mínimo común múltiplo es coprimo con $v$, por lo que su cuenta tiene error $\le1$ respecto de la longitud efectiva dividida por ese módulo. Se usa la longitud efectiva antes de reemplazarla por $Y$, ya que hay términos de ambos signos. El error total es $\le(\sum_i|\beta_i|)^2\le z^4$.

Agrupar por radical los enteros coprimos con $v$ hasta $z$ da una suma de recíprocos $\le G$ porque para cada radical $j$ la serie completa vale $1/\varphi(j)$. A su vez, descomponer cada entero en una parte coprima con $v$ y otra soportada en sus primos da $G\ge(\varphi(v)/v)\sum_{j\le z}1/j\ge(\varphi(v)/v)\log z$. Con $.08<.2658$ se absorbe el error de redondeo y resulta (23).

Para $Y_0=2M^\epsilon$ la suma de $1/t$ positiva y coprima con $v$ hasta $Y_0$ está dominada por el producto de Euler sobre los primos $\le Y_0$ que no dividen $v$. Por §1, el producto sin restricción es $O(\log Y_0)$. Al extraer $\varphi(v)/v$ el factor de corrección tiene logaritmo $O((\log v)/Y_0)=o_\epsilon(1)$ por $v\le M^{.971}$. El cargo de ambos signos es pues $\le(C_4\epsilon+o_\epsilon(1))M/a$ con $C_4$ absoluto. La restricción $(t,v)=1$ elimina precisamente el factor que podría crecer al elegir $v$.

### 5.2. Aristas y caminos para los demás cocientes

Tomo las tres escalas diádicas y un signo como en §5.3. Para cada $b$, los valores $at$ avanzan en la progresión de paso $v$ dada por $(vx-d)/b$ sobre $X_b$. El primer componente de (24) es constante y el intervalo de los valores tiene longitud menor que $2Jv$, lo que incluso da a lo sumo tres cocientes enteros al dividir por $Jv$ y tomar el suelo. Bastan los cinco del informe. A $a$ fijo, la misma clave exigiría $t-t'\equiv0\bmod v$ y $|t-t'|<Jv/a<v$. Hay una sola arista por $(a,t)$ aunque sirva a varios $b$. Para un $b$ dado cada arista recupera un solo sitio. Borrar los vértices derechos de grado inferior a $L$ cuesta $\le5L$ por $b$ en ese bloque. Solo hay $O(\log^2 M)$ bloques posibles para ese $b$ dentro de $S$, por centro y $J$ únicos. El coste es $O(M^{-\lambda}|X_b|/\log^2 M)$.

Si quedan $E_0>0$ aristas, hay a lo sumo $E_0/L$ vértices derechos activos. La poda sucesiva a grados mínimos $E_0/(4m_0)$ y $L/2$ elimina a lo sumo $3E_0/4$ aristas. La cuenta desde un vértice izquierdo del subgrafo da al menos $(E_0L/(8m_0))^k$ caminos de $k$ idas y vueltas, incluidas las vueltas por la misma arista. Esta cuenta limita el $E_0$ **anterior** a la poda sucesiva, de modo que no hace falta cobrar los contactos de las aristas de esta segunda poda como excepciones.

Para cada paso, $a_{i-1}t_i-a_i t_i'$ es múltiplo de $v$ de módulo $<Jv$. La suma ponderada por $\prod_{j<i}t'_j\prod_{j>i}t_j$ cancela todos los términos interiores y da (25). Si se fijan $a_0,a_k$ y el vector de vuelta, dos productos de ida posibles diferirían en un múltiplo de $v$ de módulo
$$
 \le 2kJv(2H)^{k-1}/a_0<v .
$$
Por tanto el producto es único. Para $k$ acotado en función de $\epsilon$ y altura $M^{O_\epsilon(1)}$ tiene $M^{o_\epsilon(1)}$ descomposiciones ordenadas con el signo fijado. En efecto, por primo de exponente $j$ las opciones son $\binom{j+k-1}{k-1}\le k^j$. Para cualquier $\xi>0$ los primos $r\ge k^{1/\xi}$ pagan $\le r^{\xi j}$, y en los menores se absorbe el polinomio en $j$ por una constante por primo y $r^{\xi j}$. Hacer $\xi$ arbitrariamente pequeño da lo pedido.

Dados los dos vectores, la arista de ida fija el vértice derecho. Como $(t_i',v)=1$, para $a_i$ queda una sola clase módulo $v$ en un intervalo de longitud $Jv/|t_i'|$, también con signo negativo. Hay $\le1+J/H$ opciones y el último $a_k$ ya está fijado. Con $m_0$ finales y $H^k$ vectores de vuelta se recupera (26), sin contar varias veces la elección de un $b$ por arista.

Para $h=\log_M H>\epsilon$, $k=1+\lceil .020/h\rceil$ cumple $k\le2+.020/\epsilon$ y $(k-1)h\in[.020,.292+o(1)]$. La condición de unicidad tiene holgura al menos $.729-.030-.292-o(1)$. Al dividir el coste de todas las aristas por $m_0M/A_0$ se obtiene a lo sumo
$$
 \frac{E_0}{m_0 H}\left(1+\frac{A_0 H}M\right).
$$
* Para $H\le J$, (26) da exponente $\le\lambda+(.036-.029-.020)/k+o_\epsilon(1)$ en el primer factor. Se ahorra más de $.3\epsilon$ antes del término que tiende a cero, pues $.013/(.020+2\epsilon)>.4$. En el segundo, $A_0H\ll M^{.7592}$.
* Para $H>J$, $h\ge .029-o(1)$ y $k=2$. El primer exponente es $\le \lambda+.036/2-.029+o_\epsilon(1)$. El segundo cuesta a lo sumo $.001+o(1)$ por (22), dejando un ahorro de al menos $.0095-o_\epsilon(1)$.

Los dos signos y las $O(\log^2 M)$ escalas de $H,J$ se absorben para cada $\epsilon$ fijo. Cada $a$ pertenece a una escala de largas y $M/A_0\ll |X_a|$ en ella. Esto concluye (21), con el segundo error relativo a $\sum_{b\in B'}|X_b|$.

### 5.3. Retorno a los máximos

Aplicar (21) con $B'$ exactamente igual al conjunto de cortas que consultan ese grupo. La suma de las masas largas es $\le CM_p$ y la de las cortas es $\le M_p^\lambda N_{B,p}=O(M_p^{1+\lambda})$, por lo que el segundo error cuesta $o_\epsilon(M_p)$. La suma de aciertos por grupos mayora los aciertos de su unión. Agregar las filas da la última desigualdad de (20) con $c_3(C)=10 C_4 C s_P^*$, tomando $\epsilon=10\lambda$. Para la desigualdad central basta $R\le\widetilde R$ con las mismas decisiones. Si el tope de lista es subpolinómico uniformemente, queda por debajo de $M_p^\lambda$ para cada $\lambda>0$ fijo y $n$ suficientemente grande en función de éste. Se pasa primero al límite superior y después se hace $\lambda\downarrow0$. No se obtiene de aquí una tasa uniforme en $\lambda_n\to0$.

## 6. Realización simultánea en los enteros

Fijo $0<\lambda\le .0001$, $\theta=\lambda/4$, $\sigma=1.35322$ y el menor $V$ potencia de dos $\ge n^{\sigma-1}$. Para $n$ grande, $V$ es par y todos los primos de (12) son impares. Cada numerador impar $1\le d\le nV$ define una clase por primo por (27). Como $0<|Vx-d|<nV<2n^\sigma<n^{4\cdot .36817}$ eventualmente, ningún sitio admite cuatro aciertos distintos. En un cruce triple hay exactamente una etiqueta de cada franja, de modo que en esos sitios acertar alguna larga da también probabilidad uno.

En el reparto por $a\bmod V$ hay a lo sumo $1+n^{.01499}$ etiquetas por grupo, menor que $M_p^{.036}$ por $.01499<.036\cdot .50499$. La partición cuesta $N_{A,p}=(s_A+o(1))M_p<M_p$. La lista (28) tiene a lo sumo $4n^\theta$ restos y cabe en $\lfloor M_p^\lambda\rfloor$ por $\theta<.50499\lambda$. La ventana (29) da $0<|t|<2n^\theta$ y $t$ impar. Reduciendo $pabt=Vx-d$ módulo $V$ resulta $a\equiv-d(pbt)^{-1}$, con los dos signos de $t$ posibles. La lista se fija por pareja, sin usar el índice ni escoger $d$ de nuevo en otra fila.

Para $q=pab$ impar y $x$ fijo los numeradores favorables forman una sola clase impar módulo $2q$. Entre los $nV/2$ impares hay $nV/(2q)+O(1)$ favorables. En la ventana, el error relativo es $O(q/(nV))=O(n^{-\theta/2})$. Por unicidad de la terna cabe sumar sus contribuciones antes de elegir un solo $d$. Para cada $p,a$ el intervalo de exponentes de $b$ de (29) tiene anchura $\theta/2$ y está dentro de la franja, pues $.49000-\theta>.4899$ y $.49005-\theta/2<.4902$. La entrada uniforme del §1 y $1/u\ge1$ allí aseguran masa $\ge\theta/2-O(1/\log n)$. Después de sumar en $x$ y dividir por $n$ resulta
$$
 \max R\ge \mathbf E_d R\ge s_P^*s_A^*\lambda/8-o_\lambda(1).
$$
Esto prueba la primera desigualdad de (20) incluso para $C=1$. El grado total $\le3$ da $D_PD_B\le g_Q$, luego $w\ge s_P^* s_B^*-o(1)$. Se pueden completar los demás primos disponibles arbitrariamente. Es un ejemplo de pérdida positiva, sin conclusión de cobertura.

En el ensayo de §6.1 la función $r\mapsto u_p b^{-1}r^{-1}$ permuta las unidades. La ventana propuesta consume a lo sumo $2\lfloor M_p^{.009}\rfloor+1\le\lfloor M_p^{.010}\rfloor$ grupos eventualmente. En el ejemplo de centro, $u_p=-dp^{-1}$ reduce la expresión a $t$ módulo $V$. La búsqueda de una unidad con masa grande en las dos mitades para clases libres queda como pregunta. El cálculo con el centro no proporciona esa unidad en el régimen $w\to0$.

## 7. Procedencia, intentos de refutación y reproducción

Cotejé los ocho SHA-256 de la tabla de §7 en la copia. Leí [B-61](../../packets/colineales/informe.md), en particular §§2–3 y 5–6, [B-330 §§1 y 3](../../packets/vecinos_fijos/informe.md), [B-334 §§1–2](../../packets/traslado_unico/informe.md), [B-324 §1](../../packets/descuento_general/informe.md), el [alcance de B-336](../../packets/umbral_filas/alcance.md) y su [§1.1](../../packets/umbral_filas/informe.md). Para el contraste de métodos cotejé [B-339 §§6–7](../../packets/union_escalas/informe.md) y los enunciados y pasajes pertinentes de [B-333 §§2–6](../../packets/rectas_digitos/informe.md). El equilibrio, la intersección de soportes, la criba y el promedio de numeradores quedan reconstruidos arriba. No se precisa suponer los resultados de esas otras investigaciones. La lectura del diario, intentos y antecedentes ajenos a la prueba fue selectiva.

Comprobé en Git el cambio de la reserva de producción a su copia, las versiones 138/15/295 y el cotejo de la ficha en `526134c`. En la copia de revisión solo ha cambiado el estado de la ficha frente a la del productor. En el contraste de entrega con `main` local `29ad833d8e29a8e956c14ac31b9b4f1f1831349d`, versiones 145/15/307, seguían sin cambios el paquete, los ocho antecedentes y las instrucciones. Las decisiones incorporadas de B-343 y B-345 no aportan la minoración de (19). Sin remoto configurado. No he cotejado los borradores previos al reinicio ni los tiempos históricos de ejecución. La revisión corresponde a las dos huellas de cabecera y a ejecuciones nuevas.

### 7.1. Control independiente

El [programa nuevo](control.py), SHA-256 `ac37700b0ff8f793880547719389533866022e80c93896b89e6df8e71d280c3c`, usa enteros y fracciones de la biblioteca estándar. Comprueba los márgenes de los exponentes por separado. Los siguientes ensayos finitos usan primos y clases completas en intervalos enteros con escalas de prueba propias. No pretenden reproducir todas las potencias de (5), (12) ni el límite.

* En $[1,563]$, con filas de $23$ de primer término $1$ o $23$, se agotan los residuos de $11,13,17,19$. En los 92 378 casos se contrastan excesos, Cauchy, soporte, cambio de masa y decisiones. El $17$ consulta el grupo $\{11\}$ y el $19$ consulta $\{13\}$. En 49 casos la etiqueta adaptada a cada corta da más aciertos que la mejor elección común. En 1666 el promedio uniforme es menor que el máximo común. Con todos los primeros términos iguales a uno, las visitas en $x=1$ dan dos aciertos adaptados, pero como máximo uno común. La mutación `--self-test` cuenta los dos como comunes y falla al contrastarlos con la optimización directa de la elección única.
* Construí dos rectas con $(v,u,b_0,J)=(101,786952,5509177,8)$ y $(101,14687890,102815257,16)$, en intervalos $M=Jb_0$, con $d=v-ub_0$ y $b=b_0,b_0+2v,b_0+6v$. Probé también las reflexiones $x\mapsto M+1-x$. En cada caso las cuatro aristas del grafo de (24) tienen tres testigos primos cada una, recuperados desde las progresiones. En el segundo se cumple incluso $|t|>2M^{.005}$ para todas las aristas. En el primero se prueba la identidad del grafo también para $|t|=2$, fuera del régimen de cocientes grandes. En total se cuentan 43 776 caminos, 32 832 con diferencia no nula en (25). Para $k=2$ contar por separado los tres testigos en cada uso de arista multiplicaría la cuenta por $3^4$ y excedería la cota finita con el número exacto máximo de descomposiciones del producto en la escala. Esto discrimina la convención necesaria en (24).
* Para la criba resolví directamente $Qy=e_1$ con $Q_{ij}=1/[i,j]$ por eliminación racional. Al normalizar por $y_1=G$ se obtienen los pesos óptimos. Los 88 recuentos incluyen intervalos de extremos racionales deducidos de esos contactos y pruebas con módulos compuestos y $v=1$.
* Para $V=32$ contrasté **todos** los numeradores impares por dos recuentos, uno por $x,p,a,b$ y otro por listas fijas en cada trayectoria $p,b$. La ventana finita fue $nV/4<pab\le nV/2$, con $t=\pm1,\pm3$. Con $n=2609$ hubo 33 626 éxitos de ventana entre los 41 744 numeradores y con $n=4093$ hubo 44 180 entre 65 488. El segundo ensayo incluye dos etiquetas en un mismo grupo. En 10 342 y 19 340 numeradores, respectivamente, hubo éxitos de ventana y todos tenían signo negativo. Prescindir de ese signo perdería esos casos.

### 7.2. Ejecuciones

Linux x86_64, Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia ejecuté en serie las cuatro formas siguientes para `R=research/reviews/lectura_filas342/control.py` y cada `R=research/packets/NOMBRE/verificar.py` de la tabla.

~~~sh
python3 -B "$R"
python3 -B -O "$R"
python3 -B "$R" --self-test
python3 -B -O "$R" --self-test
~~~

Comparé bytes, códigos y salida de error con `subprocess.run`, plazo de 7 s y límites `RLIMIT_CPU` de 7 s y `RLIMIT_AS` de 2 000 000 000 bytes. Se obtuvo `CONTROL_OK` y código 0 en los ordinarios, `VIOLATION:` y código 10 en los adversos, sin salida de error y con salidas idénticas al optimizar. En la versión final del programa independiente los tiempos ordinarios fueron 1,215 y 1,310 s, los adversos 0,038 y 0,141 s, con máximo residente de 15 160 KiB. Los prefijos de 16 dígitos de SHA-256 de las salidas fueron los siguientes.

| Programa | Ordinario | Adverso |
|---|---|---|
| lectura_filas342 | 253dae89b6879512 | 5ee03701f0ab836c |
| filas_desiguales | 741b59da1d7a0e44 | 7ccfef3df95917db |
| traslado_unico | e7f40e0aa14e0645 | ce08c8bdd0abddcc |
| union_escalas | 6ac669925184ec61 | ac050ef74f4cd77a |
| vecinos_fijos | 3441b72c94807a1e | 1ab22e14e88b034a |
| colineales | 56d26ad677f1456f | d75d087f9a12ebdf |

Coinciden las cinco huellas de programas y sus diez salidas declaradas en §7 del informe. También se recuperan los 63 subconjuntos, el ejemplo de 144 sitios señalados, los 5004 caminos del control de autor y la cuenta de sus cinco numeradores. La mutación independiente da exactamente

~~~text
VIOLATION: decisión común fila 1 largas (1, 1) cortas (1, 1) obtenido 2 máximo 1
~~~

Comprobaciones de los ficheros entregados desde la misma raíz

~~~sh
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_filas342/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_filas342/control.py
python3 -B tools/check_public.py
python3 -B -O tools/check_public.py
~~~

Sin diagnósticos de espacios. El primer cotejo devolvió cero y los dos contra el fichero vacío, uno por diferencia. Ambos controles públicos dieron «3055 archivos, 522 módulos, 315 lemas y objetivos, 204 investigaciones y 4 reservas. Control local OK.» No se ejecutó Lean. La prueba escrita, los cálculos finitos y la decisión de integración tienen alcances separados.

## Alcance final y primer paso pendiente

En (20), con $C\ge1$ fijo y $0<\lambda\le .0001$ fijo, la cota inferior vale incluso para $R$ con particiones y la superior incluso para $\widetilde R$ con solapamientos pagados. El máximo abarca las asignaciones. La construcción simultánea certifica la cuenta agregada y tiene pérdida positiva. En (15) se permite el exponente mayor $.010$ para $R$, que tiende a cero **si** $w\to0$. En (16) se gana libertad de elección al exigir coste relativo decreciente. Ninguno de estos pasos excluye por sí mismo la pérdida sublineal, prueba la hipótesis de (19) o modifica las respuestas del #688.

El paso siguiente es cotejar la masa de $\nu_{p,b}$ propuesta en §6.1 con la de una sola lista por pareja que funcione en ambas mitades. La unidad de la ventana debe ser la misma para todos los $b$ de la fila. El test decisivo sería una minoración uniforme de la suma de las masas recuperadas, o un ejemplo que las disperse aun bajo las restricciones de (1)–(4) en clases enteras. Medir solo el soporte común de las dos distribuciones deja fuera qué etiquetas pueden reutilizarse con el presupuesto de (13).
