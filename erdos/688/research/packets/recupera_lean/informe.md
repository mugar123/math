# B-194 · Recuperación finita y criterio por déficit de clase

Orquestador, 26 de diciembre de 2026. Base `00697bbdd348558f2691ec9766be717efb8fba91`, copia `b57b56748cc3768b674e6c7c6f282a5b78af1ad7`, versiones 34/6/58. Formalizo el núcleo finito de [B-190](../recuperacion/informe.md) y extiendo el paso a toda la banda. En la última parte uso la idea de retirar una etiqueta antes del resto chino que comunicó el revisor de B-190. La polarización por vértice, la constante $7/2$ y el criterio de §4 son aportaciones de esta investigación.

## 1. Qué se entrega al teorema

El intervalo es $I=\{1,\ldots,n\}$. Aquí usamos **sumas**. Se pasa a las medias de B-190 dividiendo por $n$ cuando es positivo. Sea $A\subseteq P$ un conjunto de primos, $s_S=\sum_{p\in S}1/p$, $d_S=\sum_{p\in S}1/p^2$. Para una elección de clases $a$ sean $D_S$ su grado, $g_S=(D_S-1)_+$, $L_S=\sum_I g_S$, $C_S=\sum_I D_S(D_S-1)$. Si se omite $S$ el conjunto es $P$. Se permiten representantes naturales arbitrarios. Los máximos se toman en el rango canónico.

La [mezcla](../../../RecoverMix.lean) $B$ tiene pesos no negativos $\lambda_i$ de suma uno sobre un conjunto finito de índices. Cada vértice $b_i$ da una clase por primo. En las fórmulas $g_i$ y $L_i$ son su exceso y su pérdida **en $A$**. Sea $G=\sum_i\lambda_i g_i$, $E_B=\sum_i\lambda_i L_i$. Las parejas de anclas se indexan por $j$, sus pesos en cada $x$ son $F_{jx}$ y $A_j$ se obtiene de $A$ borrando las dos etiquetas de la pareja. Sea $f_{jx}=\sum_i\lambda_i D_{A_j}^{b_i}(x)$. Con $e\ge0$ y $s_A\le1$ las condiciones son las siguientes.

* [Sampled](../../../RecoverStop.lean) exige $F_{jx}\ge0$, $D_A(x)>0$ donde $F_{jx}>0$, $\sum F_{jx}\ge C_A-e$ y $\sum F_{jx}/D_A(x)\le L_A+e$.
* [RowsBound](../../../RecoverRows.lean) exige, simultáneamente para cada $p\in A$ y cada clase $z$ con indicador $X_{p,z}$, que $\sum_{j,x:p\in A_j} F_{jx} X_{p,z}(x)/D_A(x)\le\sum_x g_A(x) X_{p,z}(x)+2e/p$.
* [Stationary](../../../RecoverStop.lean) exige para **toda** elección $y$ que $\sum F_{jx}(D_{A_j}^y(x)-f_{jx})/(2+f_{jx})\le e$. Esta es la condición de parada. Se puede fijar la mezcla antes de cuantificar el perfil oculto $a$.

Los cocientes en posiciones de peso cero no aportan nada. El error $e$ corresponde a $n\delta$ de B-190. No se requiere que ambas anclas sean aciertos del perfil oculto. La prueba usa $D_A\le2+D_{A_j}$, válido aunque alguna etiqueta se repita o esté fuera de $A$.

## 2. Cotas en el conjunto de entrada y extensión

[RecoverScore](../../../RecoverScore.lean) centra en $c_S=n(s_S^2-d_S)$, con $|C_S-c_S|\le |S|^2$. La puntuación de una función no negativa $H$ sobre un perfil $a$ es
$$
 V(H,a)=c_P+|P|^2+\|H\|^2+2\sum_x H(x)-2\langle H,D\rangle .
$$
En sumas, la identidad exacta es $V-L=c_P+|P|^2-C+\|H-g\|^2+2\sum_{D=0}H$. La puntuación de (10) de B-190 multiplicada por $n$ supera a esta en $2n d_P$. Esto no cambia los máximos de clase. [RecoverChoice](../../../RecoverChoice.lean) los maximiza por separado.

[RecoverBound](../../../RecoverBound.lean) y [RecoverField](../../../RecoverField.lean) prueban
$$
 E_B+\|g_A-G\|^2+\sum_i\lambda_i\|G-g_i\|^2
 \le 5L_A+2|A|^2+12e .
$$
El vértice de menor pérdida se elige sin conocer $a$. La condición de parada y las tres desigualdades anteriores vienen de (4) y del algoritmo de la prueba escrita. Lean usa estas hipótesis sin presuponer la desigualdad objetivo. El primer ensayo sobre las anclas fue evitar una igualdad que fallaría sin dos aciertos. La desigualdad puntual [two_anchors](../../../RecoverStop.lean) da el sentido necesario incluso en grado uno.

Sea $rs_A=s_P$ con $r\ge1$. Definimos
$$
 H=rG,\qquad
 X=(2r-1)L+(|P|+r|A|)^2+\frac{r^2}5(2|A|^2+12e),
 \qquad M=X+n(d_P+r^2d_A).
$$
[RecoverTransfer](../../../RecoverTransfer.lean) da $\|g-rg_A\|^2+r^2 L_A\le(2r-1)L+(|P|+r|A|)^2$. El coste diagonal es favorable por positividad de su forma cuadrática. Usando $(x+y)^2\le6x^2+6y^2/5$, resulta $\|H-g\|^2+(6/5)r^2E_B\le6X$. [RecoverExtend](../../../RecoverExtend.lean) deduce $V(H,a)\le L+2|P|^2+6mX$ cuando $m\ge1$ y $3mr\ge5$. Así el coeficiente $12r-5$ en la pérdida sirve ya para $r\ge5/3$. Las declaraciones separan la selección de una salida $b$ de todos los perfiles $a$ para los cuales vale la garantía.

## 3. Déficit de cada clase

En [RecoverCeiling](../../../RecoverCeiling.lean) se usa que $g_i$ es a lo sumo el grado que queda al eliminar el primo consultado, incluso si su propia clase coincide con la consulta. Así, por el resto chino, para todo $p\in P$ y toda clase $z$,
$$
 \gamma_p(z)=\frac{ns_P}p+r|A|-\langle H,X_{p,z}\rangle\ge0.
$$
Esta parte no exige ni las condiciones de muestreo ni la parada. Para una elección $a$ pongo $\Gamma(a)=\sum_{p\in P}\gamma_p(a_p)$.

[RecoverDeficit](../../../RecoverDeficit.lean) combina la cota anterior con la dispersión de la mezcla. Aplicando la desigualdad de las dos diferencias a **cada** vértice, sumando y conservando los $L_i$, se obtiene
$$
 \sum_i\lambda_i\big(\|r g_i-g\|^2+r^2L_i\big)\le6X.
$$
Antes de promediar se polariza
$$
 2\langle r g_i,D\rangle\ge C-L+r^2 C_A(b_i)-\big(\|r g_i-g\|^2+r^2 L_i\big).
$$
Usar los dos errores inferiores de redondeo y la identidad de la masa da
$$
 2\Gamma(a)\le 6X+L+(|P|+r|A|)^2+n(d_P+r^2d_A)\le7M.
$$
La no negatividad por clase permite restringir la suma a cualquier $S\subseteq P$ después de conocer las clases. Por ejemplo, $\langle H,D_S\rangle\ge n s_P s_S-7M/2$. Como $M$ no excede $n$ veces el $X$ de B-190, el factor $16$ de (13)–(14) se reduce a $7/2$. En (14) se aplica el límite al conjunto de fallos. Si cada fallo pierde más de $\theta n s_P/p$ y $\theta s_P>0$, su masa total es a lo sumo $7M/(2\theta n s_P)$. Solo el paso a la última expresión se da aquí en prosa.

## 4. Criterio sin evaluar la norma

[RecoverCriterion](../../../RecoverCriterion.lean) demuestra, sin muestreo ni condición de parada y aun si $A$ y $P$ son disjuntos, para $rs_A=s_P$ y $r\ge2$,
$$
 L+\|H-g\|^2+r(r-2)E_B
 \le 2\Gamma(a)+(|P|-r|A|)^2.
$$
En efecto, $\|G\|^2+E_B\le c_A+|A|^2$ por la identidad de la norma en cada vértice y la varianza no negativa. Sustituir en la puntuación cancela las masas principales y deja la corrección por redondeo indicada. La declaración *deficit_reverse* retiene además la varianza y ambas diagonales. El término $r(r-2)$ indica por qué no se descarta el coste sin verificar la escala.

Con $A\subseteq P$, las condiciones de §1 y $r\ge2$, la declaración *deficit_criterion* construye una sola elección $b$, minimizante en cada primo, para la que
$$
 L(b)\le2\Gamma(b)+(|P|-r|A|)^2,\qquad
 \Gamma(b)\le\Gamma(a)\le7M(a)/2
$$
para todos los perfiles servidos. La comparación intermedia se deduce sumando los mínimos individuales. No se identifica $a$ con $b$.

**Aplicación escrita.** En B-190 §7.1 fijar el prefijo de modo que el límite de $r$ sea estrictamente mayor que dos y finito. Para cada palabra usar la mezcla devuelta por el algoritmo y tomar $\gamma_n=\min_{\text{palabra}} \sum_p\min_z\gamma_p(z)/n$. Sea $w_*$ la pérdida mínima normalizada. Las dos direcciones, ahora por combinación con la existencia de palabras de B-190, dan
$$
 w_*\le 2\gamma_n+o(1),\qquad \gamma_n\le \tfrac72(2r-1)w_*+o(1).
$$
Basta que $|P|^2/n$, $d_P$ y $e/n$ tiendan a cero, lo que ocurre en esa banda. Por tanto se puede estudiar la suma de déficits sin filtrar palabras por la norma ni por el coste. La dificultad es demostrar una separación positiva para el mínimo sobre **todas** las palabras.

## 5. Alcance y controles

Se comprobó por módulos con Lean 4.36.0 y avisos como errores, incluidas las declaraciones de las últimas desigualdades. La integración coteja aparte las firmas, los axiomas y la compilación del proyecto. La revisión de [B-190](../recuperacion/informe.md) proporciona el contraste con casos pequeños. La prueba finita no formaliza la existencia de muestras simultáneas, la tasa de convergencia del algoritmo, el coste en bits, las estimaciones asintóticas ni una cota positiva sobre los déficits.

El siguiente ensayo es restringir $\Gamma$ al complemento de $A$. Al ajustar la razón a $s_{P\setminus A}/s_A>2$, el déficit de cada vértice sobre ese complemento mide, salvo redondeo, cuántas veces una clase nueva entra en la unión de las filas de entrada. Queda abierta la minoración uniforme que mejoraría $1/e$.
