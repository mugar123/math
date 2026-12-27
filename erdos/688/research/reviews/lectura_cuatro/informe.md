# B-265 · Revisión independiente de las sumas de cuatro colores

Codex, revisión `lectura_cuatro`, 27 de diciembre de 2026 UTC. Lote 126, base `9f15974e18838c88498883824ae5c07110c9897a`, copia `25b88875efbe5334fbc7a66cb3bd5bddb4555f57`, versiones 89/13/162.

**Ensayo y criterio de cierre.** Para la banda fija del §1 de la [nota de autor](../../packets/cuatro_colores/informe.md) intento anular un entero central escogiendo los borrados después de conocer el objetivo. Para ello busco una terna con una frecuencia dual corta, una multiplicidad excesiva tras fijar un índice o una pérdida acumulada en las palabras de una sola fila. Reviso si sigue siendo válida la implicación para el #688 al exigir color único en toda la familia. Cierro al justificar cada paso y el alcance exacto, o al identificar un primer fallo demostrable y la parte recuperable.

## 1. Dictamen y versión

**Favorable como prueba escrita para coeficientes enteros.** Las fórmulas (1)–(13) tienen la justificación indicada abajo. Conviene escribir $m\in\mathbb Z$, $1\le m\le F$, en (1) y en el suceso de (13), como se hace para los coeficientes del §4. La lectura con pesos reales es falsa. Las conclusiones son locales en una raíz y la medida que permite descartar excepciones cuenta parejas por posición. Para mejorar $1/e$ por (13) falta una cota inferior positiva y uniforme de la probabilidad de fallo. Ninguna de las dos partes del #688 queda decidida.

Examiné íntegramente el [informe del orquestador, lote 124](../../packets/cuatro_colores/informe.md) y su [programa](../../packets/cuatro_colores/verificar.py), con el relevo de productor 88/13/159. Los SHA-256 respectivos son

```text
dd93f5c1f5cee0c7d497b3a0410fcfd06638abd7090d8111f4fc585e922f33df
8e1039036c17b46d0304052fca4bcd037f8ecc2ed59913ec2dd6091ddf87b3bc
```

La copia solo añade la reserva frente a la base. No hay remoto. Coinciden las huellas de las nueve entradas de `sources` de B-265, que incluyen el resumen del obstáculo y los ocho antecedentes. Revisé en particular las pruebas de [B-260 §2](../../packets/segmentos_crt/informe.md), [B-257 §1.1](../../packets/giros_comunes/informe.md), [B-261 §§1–2 y comienzo del §3](../../packets/proceso_colores/informe.md) y [B-152 §3.1](../../packets/estructura_filas/informe.md). Para las masas y la máscara cotejé también [B-211 §1](../../packets/ecos_traslados/informe.md), [B-72 §1](../../packets/adversaria/informe.md), [ronda 7 §1](../../../concentracion/ronda7/saltos.md) y su [revisión](../../../concentracion/ronda7/revisiones/revision_saltos.md). La lectura de los otros paquetes es contextual y parcial. Este dictamen no valida sus resultados ajenos a B-265. B-260 trabaja con productos de primos y una unión sobre raíces. B-152 selecciona una tupla en un bloque para representar residuos. Aquí se necesita disponibilidad de cada objetivo con cuatro etiquetas dadas en una raíz. Rehago los pasos usados sin suponer los resultados aún pendientes de las otras fichas.

## 2. Cuantificadores y extremos

Tomo $I=\{1,\ldots,n\}$, una clase por primo de $\mathcal P=(n^u,n^v]\cap\mathbb P$, $1/e<u<v\le3/8$ fijos. Escribo $S_x$ para los aciertos de $\mathcal P$, $D(x)=|S_x|$, $Z=\sum_x\binom{D(x)}2$ y $w=\mathbb E(D^+-1)_+$, donde $D^+$ cuenta la familia en que se exige unicidad. Puede ser $D$ o incluir clases adicionales. Se conserva siempre la banda original en $S_x,D,Z$ y al contar compañeros. Cada letra $j$ es un entero con $1\le |j|\le n^u$ elegido por primo tras ver todas las clases, antes de retirar incidencias. No se permite que varíe con $x$ en la misma fila. Se fija una envolvente $F\ge1$, $F=n^{o(1)}$. Las estimaciones son uniformes en esas elecciones para exponentes y envolvente fijos, con la dependencia en $J,w$ indicada en §3.

Si $w\to0$ y se exigen hasta $J\ge1$ letras por fila con $Jw\to0$, se pueden quitar $o(n)$ incidencias $(x,\{p,q\})$ después de fijar las listas. Para dos parejas conservadas disjuntas en una raíz $x$, y cualquier orden de sus primos, la conclusión revisada es
$$
 \#\{(t_1,t_2,t_3,t_4):p_1t_1+p_2t_2+mp_3t_3+mp_4t_4=d\}
 \asymp\frac{R^3}{m p_1p_2p_3p_4}
 \qquad(d\in\mathbb Z,\ |d|\le mR/2).
$$
Cada $t_i$ recorre los enteros con $0<|p_it_i|\le R$ cuyos sitios $x+jp_it_i$ están en $I$ y tienen solo el color $p_i$ para todas sus letras. Se permite borrar además $o(R/p_i)$ índices por fila. Sin suponer $w\to0$ vale la cuenta sobre las filas completas con borrados de fracción $\le10^{-6}$ por fila y sin exigir colores, tras la sola retirada de §2 del autor.

El informe usa $R=n^a$, $a=3v-1/2$. Verifiqué también el intervalo de la ficha. La misma prueba funciona para
$$
 3v-1/2\le a\le1-v.
$$
En efecto $3u>1$, $v<a$, $a+u\le1-v+u<1$, $a<2u$, $2v-a\le1/2-v<u$ y
$$
 4v-1-a\le v-1/2\le1-3v.
$$
La última desigualdad admite igualdad en $v=3/8$. El intervalo ampliado en $a$ es una observación de esta revisión. La afirmación de autor solo requiere su extremo izquierdo.

**Por qué precisar el dominio de $m$.** Para $F=2$, $m=\sqrt2$ y $d=0$ las dos sumas enteras, la de los índices 1 y 2 y la de 3 y 4, deben anularse separadamente. Como $R<p_i p_j$ eso exige los cuatro índices cero. Se puede quitar el cero de cada fila a coste relativo $o(1)$. Esta objeción afecta incluso a la versión incondicional del §1.2. Con clases uniformes independientes, en cada sitio la probabilidad de grado cuatro es
$$
 \prod_{p\in\mathcal P}(1-1/p)
 \sum_{\substack{A\subseteq\mathcal P\\|A|=4}}\prod_{p\in A}(p-1)^{-1}
 \longrightarrow e^{-s_0}s_0^4/24>0,\qquad s_0=\log(v/u),
$$
por la masa recíproca y la diagonal $\sum p^{-2}=o(1)$. Hay asignaciones con $\gg n$ sitios así, y retirar $o(n)$ incidencias deja sitios de grado cuatro intactos. El máximo común divisor del §4 y la congruencia del §4.1 requieren integralidad. La lectura entera de §4 resuelve esta ambigüedad.

## 3. Masa, excepcionalidad y palabras

**Recuento.** La valoración del binomio central da $\sum_{k\le X}\Lambda(k)\ll X$ por suma diádica, donde $\Lambda(p^j)=\log p$ y vale cero en los demás enteros. En $\log(\lfloor X\rfloor!)=\sum_{k\le X}\Lambda(k)\lfloor X/k\rfloor$ quitar los redondeos cuesta $O(X)$. Por comparación integral y convergencia de $\sum_{k\ge2}(\log k)/(k(k-1))$, las potencias superiores dejan $\sum_{p\le X}(\log p)/p=\log X+O(1)$. Por partes se obtiene masa $\log(\beta/\alpha)+O(1/\log n)$ en $(n^\alpha,n^\beta]$ uniformemente para exponentes separados de cero y acotados superiormente por uno. Se tiene también $\pi(n)\ll n/\log n$ separando en $\sqrt n$.

Sea $s=\sum_{p\in\mathcal P}1/p$. En cualquier intervalo de $L$ sitios, cada pareja distinta aporta $L/(pq)+O(1)$ por el resto chino. Al descontar la diagonal y contar sin orden resulta $Ls^2/2+O(n^{2v}+n^{1-u})$. En particular $Z\asymp n$. Cada terna acierta a lo sumo en un sitio porque su producto excede $n$. Así $\mathbb E D(D-1)(D-2)\le n^{3v-1}$. Para $g=(D-1)_+$, Cauchy da directamente
$$
 (2Z/n)^2=(\mathbb E Dg)^2
 \le w\mathbb E D^2 g=w\big(\mathbb E D(D-1)(D-2)+4Z/n\big).
$$
Queda (2) incluso para la familia mayor. En particular $Jw=o(1)$ implica $J=o(n^{3v-1})=o(n^u)$. La lista simétrica $1\le |j|\le J$ usa presupuesto $2J$, que sigue siendo admisible. Añadir el 1 cuesta como máximo una letra. Si inicialmente no se pedía, se prueba la cota inferior con esta restricción extra y se mantiene la superior usando todos los índices.

**Relaciones.** Con $B=\max(F,\log n)$, $H=10 B^4 n^{1/2-v}=o(n^u)$, la cola $p>n^v/B^{10}$ tiene masa $o(1)$ por la fórmula uniforme anterior. Retirar parejas que la toquen cuesta $o(n)$ contando también el redondeo $O(n^{2v})$. En (3) no puede faltar un coeficiente, por coprimalidad y $H<n^u$. Para cada pareja restante y cada par de coeficientes no nulos, $0<|\ell_1p+\ell_2q|\le 2Hn^v=n^{1/2+o(1)}<n^{2u}$. Hay a lo sumo **un** tercer primo de la banda que lo divide, incluso en la cola ya retirada a las parejas. La terna determina a lo sumo una raíz. Resultan $O(n^{2v}B^{-20}H^2)=O(n/B^{12})$ incidencias adicionales. Esto prueba (4) en el extremo, sin sumar de nuevo sobre terceros primos, objetivos o pesos.

**Color único.** Retirar los dos bordes de ancho $n^uR+O(1)$ cuesta $o(n)$ incidencias por el cálculo en intervalos. Pongo $N_p=n/p$, $T_p=R/p$, $M_p=2\lfloor T_p\rfloor+1$. En los índices consecutivos $z$ de la clase $b_p+pz$, sea $B_p(z)$ el indicador de $D^+\ge2$, extendido por cero, y $\theta_p=N_p^{-1}\sum B_p$. Entonces
$$
 \sum_p\theta_p/p=\mathbb E D1_{D^+\ge2}\le2w.
$$
El número de compañeros de banda $d_p(z)$ se prolonga por congruencias en toda la recta. Para la letra $j$ el promedio $d_{p,j}(z)=M_p^{-1}\sum_t d_p(z-jt)$ usa $|t|\le T_p$. Como $q>n^u\ge|j|>0$ y $M_p<q$ eventualmente, los $jt$ son distintos módulo cada $q\ne p$ de la banda. La energía de las frecuencias no constantes de denominador $q$ vale exactamente $1/(qM_p)-1/q^2$ por ortogonalidad. Los arcos de longitud $n^{-2v}$ centrados en esas fracciones reducidas tienen interiores disjuntos, incluida la separación al pasar por cero. Para el polinomio de $K$ coeficientes consecutivos trasladados al origen, la suma de los cuadrados de sus módulos en esas frecuencias cuesta a lo sumo $n^{2v}+4\pi K$ por unidad de energía. Se suma en esos arcos la media de $|P|^2$ más la integral de $2|P P'|$ y se aplica Parseval. Por dualidad con $K=N_p+O(1)$ resulta
$$
 N_p^{-1}\sum_{z\in I_p}|d_{p,j}(z)-(s-1/p)|^2
 \ll (1+n^{2v}/N_p)/M_p\ll n^{4v-1-a}\ll w.
$$
El paso a $w$ en (5) solo requiere una cota por constante, también en $v=3/8$.

En (6) la suma orientada para $p$ y $j$ contiene $d_p(z)B_p(z+jt)$ en cada origen interior. Cambiar a $y=z+jt$ y omitir la restricción del origen la mayora por $\sum_{y\in I_p}B_p(y)d_{p,j}(y)$ tras promediar en $t$. Dividir por $n$ da $O((\theta_p+\sqrt{w\theta_p})/p)$ por Cauchy. Otra aplicación con pesos $1/p$ da $O(w)$ en total. Este razonamiento conserva la elección de una letra por fila. Al unir $J+1$ máscaras, la suma de las fracciones malas cuesta $O(n(J+1)w)$ sin normalizar. El cero falla en cada raíz. Con $w\to0$, Markov al nivel $\sqrt{(J+1)w}$ deja $(2-o(1))T_p$ índices simultáneamente buenos en las dos filas de cada incidencia conservada. El error de contar enteros es uniforme porque $T_p\ge n^{a-v}\to\infty$.

Para $T\to\infty$ con $Tw\to0$, los sitios con $D<T$ cuestan a lo sumo $Tnw/2$ parejas. Si se retiró una proporción $\eta=o(1)$, la masa de los sitios que perdieron más de $\sqrt\eta$ es a lo sumo $\sqrt\eta$ en la medida $\binom{D(x)}2/Z$. En los restantes cada pareja de una cuaterna uniforme tiene marginal uniforme. Una unión cuesta $2\sqrt\eta$, aunque las parejas sean dependientes. Fijada una pareja conservada, toca a lo sumo $2D-3$ parejas en el sitio. Por tanto quedan muchas disjuntas y se puede usar esa primera pareja con todas ellas.

## 4. Peso de la red y separación

Una terna que contenga una pareja conservada en §2 del autor carece de relación (3), con cualquier orden de los primos. Pongo $P_i=c_i p_i$ con $c_i$ enteros positivos, $c_i\le F$, $\gcd(c_1,c_2,c_3)=1$, reordenados con $c_3=m=\max c_i$. Escribo $T_i^*=R/p_i$. Los $p_i$ distintos exceden $F$, así que $\gcd(P_1,P_2,P_3)=1$. No hace falta coprimalidad por parejas.

Reconstruyo (7) por el covolumen. El homomorfismo $(a,b)\mapsto P_1a+P_2b\bmod P_3$ es sobreyectivo por Bézout. Su núcleo $L$ tiene índice $P_3$. Las soluciones de la congruencia para $d$ son un trasladado $z_d+L$ y el tercer índice queda fijado. Tras escalar por $S=\operatorname{diag}(1/T_1^*,1/T_2^*)$, el covolumen es $P_3/(T_1^*T_2^*)$. La tercera función se evalúa en
$$
 d/(mR)-(c_1/m)y-(c_2/m)z.
$$
Así queda exactamente $G_d$ de (7), con soporte en un rectángulo fijo y derivadas de cualquier orden acotadas uniformemente al ser $c_i/m\le1$.

La suma de los trasladados de $G_d$ por $SL$ tiene, en cada frecuencia $\xi$ del dual, coeficiente $\widehat G_d(\xi)$ dividido por el covolumen. Se obtiene integrando sobre un paralelogramo fundamental y reuniendo sus trasladados. La convergencia absoluta para cada red se deduce por integración por partes. Evaluar en $Sz_d$ y dividir por $\prod_{i=1}^3 T_i^*$ da el factor
$$
 \frac{T_1^*T_2^*}{P_3\prod_{i=1}^3 T_i^*}
 =\frac1{P_3T_3^*}=\frac1{mR}.
$$
El dual consta de
$$
 \xi_i=T_i^*(k_i-hP_i/P_3),\quad i=1,2,\quad 0\le h<P_3,\quad k_i\in\mathbb Z.
$$
En efecto, antes de escalar, las frecuencias módulo $\mathbb Z^2$ son los caracteres del cociente cíclico de orden $P_3$, todos distintos. La fase es $e(-hd/P_3)$ con transformada de signo negativo. Esto recupera (8) sin repetir el peso $P_3$. Si $g=\gcd(P_1,P_2,P_3)>1$, la imagen solo contiene múltiplos de $g$ y la lista de frecuencias repite $g$ veces el origen. Es justamente el fallo que evita la hipótesis.

Para acotar todos los términos no centrales de una vez escribo $z_i=k_i P_3-hP_i$, $i=1,2$. Equivalentemente, los pares enteros $z_1,z_2$ de esta forma se caracterizan por
$$
 P_1 z_2-P_2 z_1\equiv0\pmod{P_3}.
$$
La inclusión es directa. Módulo $P_3$ la ecuación tiene $P_3$ soluciones por la misma sobreyectividad, tantas como valores distintos del par al variar $h$. Este criterio permite comprobar la separación sin recorrer todos los $h$.

Si $\|\xi\|_\infty\le B$, entonces $|z_i|\le BP_3p_i/R$. Por tanto $z_3=(P_1 z_2-P_2 z_1)/P_3$ es entero y
$$
 |z_3|\le B(P_1p_2+P_2p_1)/R\le 2B^2 n^{2v-a}.
$$
La relación entre los primos tiene coeficientes $(c_1 z_2,-c_2 z_1,-c_3 z_3)$ de altura $\le2B^3 n^{2v-a}<H$. Por (3) se anulan todos. Como se trata de un grupo aditivo, dos puntos distintos distan más de $B$. En la corona entre $jB$ y $(j+1)B$, $j\ge1$, caben $O((j+2)^2)$ cuadrados disjuntos de lado $B$ centrados en esos puntos. Al integrar por partes $k>A+3$ veces en la coordenada mayor se obtiene
$$
 \sum_{\xi\ne0}|\widehat G_d(\xi)|
 \ll_{\psi,k}\sum_{j\ge1}(j+2)^2(jB)^{-k}\ll_{\psi,A}B^{-A}.
$$
La cota ya suma sobre todas las frecuencias, sin factor adicional de $P_3$. El término central es la integral de (7).

Para (9), una mayorante suave de la caja unitaria, acotada por uno y apoyada en la caja de radio dos, da integral $\le16$. Una minorante suave que valga uno hasta radio $3/4$ da al menos $1/64$ de integral cuando $|d|\le5mR/8$. Basta el cuadrado $|y|,|z|\le1/16$, pues $5/8+2/16=3/4$. Con el error ya probado valen $17$ y $1/128$ para $n$ grande, también cuando el máximo cambia de índice.

## 5. Borrados tras el objetivo

En dos parejas disjuntas, toda terna contiene una pareja entera. Para $(1,1,m,m)$ cada terna conserva el máximo $m$ y un coeficiente uno. Así la cota superior de (9) vale en **cada fibra al fijar cualquiera de los cuatro índices** y para el objetivo residual arbitrario $d-P_it_i$. Para $|d|\le mR/2$, las elecciones $|t_4|\le T_4^*/8$ dejan un residual de módulo $\le5mR/8$. Hay al menos $T_4^*/8$ elecciones y como máximo $3T_4^*$ en toda la fila. Si $Q=\prod_{i=1}^4 T_i^*/(mR)$, resultan los extremos $Q/1024$ y $51Q$ de (10).

Para cualquier elección de subconjuntos borrados $E_i$ con $|E_i|\le\epsilon(2\lfloor T_i^*\rfloor+1)$, la unión de las fibras cuesta a lo sumo
$$
 17Q\sum_i |E_i|/T_i^*\le204\epsilon Q.
$$
Con $\epsilon_0=10^{-6}$ queda más de $Q/2048$. Se cobra el coste conjunto de las palabras y de los demás borrados. Como la cota vale para todo $d$ y cada fibra por separado, los índices borrados pueden elegirse conociendo $d$, los pesos, el orden y las dos parejas. El argumento no requiere una unión sobre los objetivos. El cambio de signos equivale a reflejar los conjuntos de índices. En particular $Q\ge n^{5v-3/2}/F$ en la escala de autor. Cuando $m=1$ una letra común $j$ produce suma $4x+jd$ y las cuatro posiciones son distintas, pues la igualdad entre dos desplazamientos no nulos exigiría un múltiplo común de módulo $\le R<p_i p_k$.

La prueba funciona para coeficientes positivos enteros hasta $F$ si cada terna es primitiva y el máximo se repite. Comprobé los siguientes intentos de extenderla.

* Para $(1,m,m,m)$ y $d=0$ se requiere $m\mid t_1$. Si $m\to\infty$ subpolinómico basta borrar $O(1/m+1/T_1^*)$ de la primera fila, aun con máximo común divisor global uno.
* Como contraste adicional de esta revisión, $(1,1,1,m)$ conserva el máximo común divisor uno en toda terna. Para $d=0$ exige $|t_4|\le3T_4^*/m$, de nuevo borrable a coste relativo $o(1)$ si $m\to\infty$. No se puede dejar sin control el segundo mayor coeficiente.
* Con tres términos, el número de índices de la primera fila que intervienen en un objetivo es a lo sumo $17T_1^* R/(mp_2p_3)$ por (9). La fracción es $O(n^{a-2u})=o(1)$, incluso sumable sobre $o(n^{2u-a})$ objetivos prefijados. La minorante central antes de borrar crece al menos como $n^{3v-1}/(128F)$. Esto prueba (12) para borrados arbitrarios. Queda abierta la posibilidad de que los borrados inducidos exclusivamente por la falta de color único sean menos eficaces.
* En la progresión de tres primos del §5.2, con pesos uno, el residuo depende de $t_1-t_2$ y tiene $O(1+Rn^{-u})=o(p_3)$ valores. Para el ejemplo sin tal hipótesis, si cada bloque de $L=\lceil(\log n)^2\rceil$ enteros tuviese como máximo tres primos de la banda, sumar inversos en los bloques daría $O(n^{-u}+\log(n)/L)=o(1)$. Así se pueden elegir cuatro primos en uno y hacer coincidir sus clases en el mismo sitio. Módulo uno de ellos solo aparecen residuos con representante de módulo $\le3LRn^{-u}=o(n^u)$. El intervalo central contiene todas las clases residuales por $R/n^v\to\infty$. Las diferencias cíclicas dan en cada terna una relación de altura $\le L<H$, como exige la retirada de §2.

## 6. Probabilidad de fallo y primer paso pendiente

Para (13) no supongo $w\to0$. Se fija una lista por primo y se marca al nivel $\epsilon_0/2$ en (6). Se pierden $O(n(J+1)w)$ incidencias, más el $o(n)$ del borde y de las relaciones. Los sitios con $D\le3$ cuestan $O(nw)$. Con la probabilidad $\binom{D(x)}2/Z$ y una cuaterna uniforme cuando $D\ge4$, la probabilidad de ver una incidencia concreta en la primera pareja sin orden es $1/Z$ si el grado lo permite y cero en otro caso. Igual para la segunda. Si ambas pasan, exigir las palabras y permitir otros $\epsilon_0/2$ de los índices completos cuesta como máximo $\epsilon_0$ por fila. La unión de las excepciones prueba (13), incluso para el suceso existencial sobre objetivos, pesos y borrados. Si se usan clases adicionales en el destino, se mantiene $w$ de la familia ampliada en el lado derecho.

Una cota inferior fija a esa probabilidad, para cada asignación de banda y algún sistema de listas de longitud acotada, exigiría $w\ge c_0>0$ en la banda. Con $e^{-1-c_0}<t<1/e$ se puede restringir cualquier asignación del corte $t$ a la banda y el exceso completo no disminuye. Por la suma de las longitudes de clase y $\pi(n)=o(n)$, la proporción de huecos sería al menos $1+c_0-\log(1/t)+o(1)>0$. De ahí $\limsup\varepsilon_n\le t$ por monotonía, sin necesitar que se alcance el supremo. Para la vía de la familia ampliada basta excluir toda sucesión de casi coberturas en cortes tendentes a $1/e$. Si el límite superior fuera $1/e$, podrían elegirse coberturas con cortes tendentes a él, y la identidad entre capacidad, huecos y exceso daría $w\to0$ para toda la familia. Falta la obstrucción que excluya esas sucesiones.

**Límite del siguiente ensayo del autor.** Se puede intersectar el conjunto de índices buenos de dos raíces que conservan la misma pareja, perdiendo todavía $o(1)$ en proporción en cada fila común. El paso que falta es imponer dos objetivos con esos dos índices iguales. Añado una comprobación de escala para este ensayo. Con pesos uno, los seis índices de dos raíces generan a lo sumo $O(\prod_{i=1}^6 T_i^*)$ representaciones en total y hay $\asymp R^2$ pares de objetivos centrales. Para algún par, eliminar de la primera fila todos sus testigos cuesta en proporción a lo sumo
$$
 O\left(\frac{\prod_{i=2}^6 T_i^*}{R^2}\right)=O(n^{3a-5u}).
$$
En el ejemplo de autor $u=0{,}368$, $v=0{,}370$, $a=0{,}610$ el exponente vale $-0{,}010$. La resistencia a borrados arbitrarios ya falla allí para ese ensayo. No se deduce un fallo con solo las palabras. El primer paso útil es probar el control de las seis proyecciones en cinco variables a una escala mayor con $3a>5v$, por ejemplo $a=1-v$ si $v<3/8$, distinguiendo las relaciones entre primos de raíces distintas. Queda fuera del dictamen de una raíz.

## 7. Comprobaciones finitas

Usé Python 3.12.14, con límite de 8 segundos por ejecución y 2.000.000.000 bytes de espacio de direcciones. En los ocho procesos el máximo observado fue 2,028 segundos y 70.088 KiB de memoria residente. Las salidas estándar coincidieron byte por byte con y sin optimización en cada caso. Todas las salidas de error estaban vacías.

```sh
for programa in research/packets/cuatro_colores/verificar.py research/reviews/lectura_cuatro/control.py
do
    python3 "$programa"
    python3 -O "$programa"
    python3 "$programa" --self-test
    python3 -O "$programa" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/cuatro_colores --allow-no-receipt --strict-warnings
python3 tools/verification/packet_gate.py check --packet-dir research/reviews/lectura_cuatro --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
```

| Programa | Modo | Código | SHA-256 de la salida estándar |
|---|---|---:|---|
| Autor | normal | 0 | `5be8e786281e7e59719fc9b2ab070b768aa90d52465d72ae947e2d5438c7fee6` |
| Autor | `--self-test` | 10 | `2b2399464089f653ce6d0f5a5359c63b768345b8ec91cb7cab0e9d68422d4632` |
| Revisión | normal | 0 | `340078ee74b34030456a250b5e5e757910806668179530268963054e5587abe0` |
| Revisión | `--self-test` | 10 | `838f4df2a8591a488b6111458ff3312d1e567fa96505fc11d9c063def7771618` |

En el programa de autor la recurrencia resta la fila que sale de la ventana al avanzar un paso. Los índices desplazados a cero se recentran en la mitad del histograma. Reproduje las 162 comparaciones con fuerza bruta, las bajas $9,17,5,11$, el resultado $(36,36,218,36)$ y el rechazo del máximo común divisor global mediante 37. El [recibo](../../packets/cuatro_colores/gate0_receipt.json) concuerda con programa y salida normal.

El [control independiente](control.py), SHA-256 `b0d4003fff21775667ae260219968f087749d06244658d0adee25627b524adbe`, contrasta (6) con cinco primos de origen y siete de llegada. Hay 35 marcas adicionales y la extensión sin restricción de origen da desigualdad estricta en las 160 pruebas de letras. En el ensayo dual con pasos $(102,190,345)$ la órbita y el núcleo de la ecuación del determinante tienen 345 puntos. Con $(102,190,322)$ los tamaños son 161 y 644. Para las ocho ternas del ejemplo grande compruebo directamente que la caja dual de radio uno no contiene otro punto. En los dos grupos de primos de las raíces $x,x+1$, las alturas de ensayo 7, 15 y 16 marcan 58, 67 y 71 parejas. Las cuatro etiquetas de $x$ sobreviven juntas hasta 15.

Resuelvo las palabras por congruencias en el índice. Para contar, cada pareja de índices determina un intervalo en una clase residual del tercer paso. Sumo por extremos y calculo prefijos en los residuos del cuarto paso. Las cuatro formas de elegir la fila fijada coinciden en cada objetivo central.

| $m$ | Objetivos | Mínimo completo | Máximo completo | Cota de bajas por las palabras | Mínimo garantizado |
|---:|---:|---:|---:|---:|---:|
| 1 | 100.001 | 6.388 | 6.969 | 1.634 | 4.754 |
| 2 | 200.001 | 3.800 | 4.360 | 1.036 | 2.764 |

La mutación sustituye el máximo de fibra de (11) por la media redondeada al alza. Para $m=1$, $d=-50\,000$ y la fila de $883$, retirar $t=-100$ de los índices completos cuesta 36 soluciones frente a las 29 presupuestadas. El mensaje es `VIOLATION: baja adaptativa 1 0 -50000 -100 coste 36 presupuesto 29`. Es un fallo real de esa sustitución finita. No se supone que $n=10^8$ cumpla la retirada asintótica de §2 ni el margen de borde para todas las letras hasta $n^u$. Las cuatro letras del ejemplo sí caben.

El análisis estático de ambos programas pasó sin advertencias. Pasaron `git diff --check`, el cotejo de blancos en los dos nuevos archivos y `python3 tools/check_public.py` en la copia de revisión, con 2.507 archivos, 482 módulos, 261 lemas y objetivos, 125 investigaciones y 4 reservas. Al cotejar `main` en `a5809bcf0019927fe53bcae1cbfb79dbc21b004d` se había añadido B-268, versiones 89/13/163, sin cambios de B-265 o sus fuentes. No ejecuté Lean ni modifiqué el estado matemático.
