# D · Qué se puede predecir de la segunda etiqueta en una visita

**B-380. Codex, 28 de diciembre de 2026.** Base local c1621ccf0ad643e8bd4fd43069f14e6a1e86197a, estado 179, prioridades 16, catálogo previo 370. Prueba escrita de autor. En la notación de la sesión anterior estudiamos [(L)](../../contactos_consecutivos/d/informe.md). Se obtiene una restricción aritmética para toda hipotética excepción, incluso si la multiplicidad crece muy despacio. Sigue sin demostrarse (L).

## 1. Resultado

Elegimos uniformemente una terna $(p,r,x)$ con $p\in P$, $r\in S$, $1\le x\le n$ en sus dos clases. Si hay otro primo de $P$ que acierta en $x$, elegimos uno de ellos $p'$ uniformemente, sin contar $p$. Una predicción recibe $p$ y una información parcial sobre $x$. Devuelve una lista de candidatos a $p'$. Puede diseñarse después de ver **todas** las clases. Si no hay otro primo, se considera que la lista falla.

**Si (L) fuera falsa**, se podrían elegir potencias de cinco crecientes $n_i$, enteros $K_i\to\infty$ y clases tales que la pérdida de $P\cup T$ fuese $o(n_i)$ y los cruces de $P,S$ con $D_T\le K_i$ fuesen $o(n_i/\log n_i)$. Basta usar la negación de (L) con $K_i=i+2$, $\tau=c_0=1/i$, aumentando las longitudes mínimas. A lo largo de **cualquiera** de estas sucesiones se cumplirían simultáneamente las siguientes restricciones.

* Con probabilidad tendente a uno hay un segundo primo. Sin embargo, toda predicción del tipo siguiente acierta con probabilidad tendente a cero, uniformemente en el diseño de las listas.
* Para cada $p$ se permite dividir su clase en hasta $\lfloor n^{.262}\log n\rfloor$ progresiones aritméticas disjuntas, no necesariamente consecutivas dentro de la fila. Al conocer cuál de estas piezas contiene $x$, se entrega una lista propia de primos de $P$ distintos de $p$, cuya suma de recíprocos es a lo sumo $C/\log n$. La constante $C$ es arbitraria pero fija. Los pasos de las piezas pueden variar.
* En particular, el cociente $\max(p,p')/\min(p,p')$ excede cualquier constante fija con probabilidad tendente a uno. Incluso si en lugar de la escala de $p$ se adivina cualquier escala para $p'$ en función de $p$ y de la pieza, una ventana de razón fija falla casi siempre.

El segundo punto permite conocer de antemano, por ejemplo, el residuo del índice en la progresión de $p$ módulo un entero de hasta $n^{.262}$ elegido para ese $p$. El último se sigue del anterior por el teorema de los números primos, que acota $\sum_{u<p'\le Cu,\ p'\in P}1/p'=O_C(1/\log n)$ uniformemente en $u>0$ con intersección no vacía, para $C>1$ fijo. Se pueden usar extremos cerrados. No se afirma que la ley de $p'$ sea uniforme condicionada a la pieza.

## 2. Transferencia finita a la pérdida local

Escribo $d=D_P(x)$, $t=D_T(x)$, $s=D_S(x)$ para los grados en un punto. Sean $K\ge2$ entero y
$$
 V=\sum_x ds,\quad F=\sum_{x:t\le K} ds,\quad
 Z=\sum_x s(s-1),\qquad Y=\sum_x ts,\quad J=\sum_{x:d>0}s .
$$

Sea $e_x$ el número de parejas **ordenadas** de primos distintos $p,p'$ de $P$ que pasan por $x$ y en las que la predicción de $p$ contiene a $p'$. No cuenta la tercera etiqueta $r$. Escribo
$$
 B=\sum_x e_x,\qquad
 A=\sum_{x:d\ge2}\frac{s e_x}{d-1}.
$$
Con $V>0$ la probabilidad exacta de acierto es $A/V$. La probabilidad de que no haya otro primo es a lo sumo $J/V$ y
$$
 J\le F+Y/(K+1). \tag{D1}
$$
En efecto, si $d>0$ y $t\le K$ se carga $s$ a $ds$. Si $t>K$ se carga a $ts/(K+1)$.

La transferencia que necesitamos es
$$
 \boxed{A^2\le 2 B\left(Z+F+Y/(K+1)\right).} \tag{D2}
$$
Basta que $0\le e_x\le d(d-1)$, incluso para pesos fraccionarios. Para $d\ge2$,
$$
 (e_x/(d-1))^2\le e_x d/(d-1)\le 2e_x .
$$
Por Cauchy, $A^2\le 2B\sum_{d\ge2}s^2\le2B(Z+J)$. Así se obtiene (D2). Los cuatro enunciados del [control en Lean](lean.md) reproducen (D2) usando directamente la carga puntual que da (D1).

El orden de elección importa. La lista se puede construir después de conocer las clases de $S$. En (D2), al fijar $p,p',x$ se usa **una sola decisión** común para todos los $r$ que pasan por $x$. Elegir la lista conociendo después el $r$ distinguido de la terna requeriría justificar otro presupuesto.

## 3. Por qué las progresiones dan el presupuesto correcto

Sea $P=(n^{.368},n^{.369}]$ en primos. Fijada la partición de la fila de $p$, indexamos una pieza como $u+j p h$, $0\le j<\ell$, $h\ge1$. Para piezas de un elemento tomamos $h=1$. Si $p'\nmid h$, la congruencia del segundo primo se satisface en a lo sumo $\ell/p'+1$ índices. Esto se debe a que $p'\ne p$ y $ph$ es invertible módulo $p'$.

Si $p'\mid h$ y $\ell\ge2$, entonces $h\le n/p$ y solo puede haber **un** primo excepcional en cada pieza. En efecto $p p'p''>n$ para tres primos de la franja. Apartar esos aciertos del total $A$ cuesta a lo sumo $2J$, porque en cada sitio con $d\ge2$ se excluyen a lo sumo $d$ parejas y $d/(d-1)\le2$. No es lícito aplicar $\ell/p'+1$ a las columnas cuyo paso coincide con el primo.

Escribimos $A_0,B_0$ para las cuentas después de retirar las excepciones. En particular $A\le A_0+2J$. Para listas $L_{p,C}$ en piezas $C$ de las filas y $s_L=\sum_{v\in L}1/v$, obtenemos
$$
 B_0\le\sum_{p,C}\left(|C|s_{L_{p,C}}+|L_{p,C}|\right).
 \tag{D3}
$$
La suma de las longitudes de las piezas está acotada por $n s_P+\#P=O(n)$. El primer sumando de (D3) se controla por la masa de cada lista. El segundo es a lo sumo
$$
 n^{.262}\log n\,(\#P)^2\ll n^{.262+.738}/\log n=n/\log n
$$
por el teorema de los números primos. Así $B_0=O_C(n/\log n)$, incluso para el mejor diseño posible. La suma de (D3) basta por sí misma si se permiten números de piezas y tamaños de listas desiguales.

Pongamos $T=(n^{.490},n^{.493}]$, $S=(n^{.4975},2n^{.4975}]$ en primos. Con $a=\log(369/368)$, $b=\log(493/490)$ y $c=\log 2/.4975$ se tiene por Mertens y el teorema de los números primos, al sumar $1/r$ por partes en el bloque,
$$
 s_P\to a,\qquad s_T\to b,\qquad s_S\sim c/\log n.
$$
Cada pareja de etiquetas distintas tiene entre $n/(u v)-1$ y $n/(u v)+1$ aciertos por el resto chino. Sumando con los errores de redondeo $O(n^{.8665})$, $O(n^{.9905})$ y $O(n^{.995})$ respectivamente resulta
$$
 V\sim ac\,n/\log n,\quad Y\sim bc\,n/\log n,\quad
 Z\le n s_S^2+O(n^{.995})=o(V).
$$
Por (D1) y (D2),
$$
 \frac A V\le 2z+\sqrt{2(B_0/V)(Z/V+z)},\qquad
 z=\frac F V+\frac{Y/V}{K+1}.
 \tag{D4}
$$
La probabilidad de no disponer de otra etiqueta está acotada por $z$. Esto demuestra lo afirmado en §1, sin usar una tasa para la pérdida ni descartar sitios por su grado.

## 4. Consecuencia de información y criterio suficiente

Además de $p$, supongamos que se nos dice la pieza de la fila que contiene $x$. Llamemos $U$ a estos dos datos. Cuando no hay segundo primo, asignemos a $p'$ un símbolo especial. Sea $\pi_U(q)$ su probabilidad condicional de tomar el valor $q$ y $\pi_0(q)=1/(q s_P)$ para $q\in P$. Para cada $U$ elegimos los $q$ con $\pi_U(q)>(\log n)\pi_0(q)$. Su masa recíproca es a lo sumo $s_P/\log n$. Por §1, la probabilidad total de que el segundo primo caiga en esa lista es $o(1)$ en una sucesión de fallo. Es válido elegir las listas usando la propia distribución condicional. Esto implica, con entropías en logaritmo natural,
$$
 H(p'\mid U)\ge\mathbb E[1_{p'\in P}\log p']-o(\log n).
$$
En efecto, fuera del símbolo especial y de las listas, $-\log\pi_U(p')\ge\log p'+\log s_P-\log\log n$. La parte perdida de la esperanza es $o(\log n)$ al ser $\log p'\le .369\log n$.

Por simetría de la pareja ordenada en cada sitio con $d\ge2$, la esperanza indicada es $\mathbb E\log p+o(\log n)$. Por la cuenta del resto chino para cada $p,r$, dividida por $V$, la ley de $p$ dista $o(1)$ en variación total de $\pi_0$. Por sumación parcial de $\log p/p$,
$$
 H(p'\mid U)\ge \big(.001/a-o(1)\big)\log n .
$$

Para la cota superior, comparar la ley de $p'$ con la que da probabilidad $1/2$ al símbolo especial y distribuye el resto según $\pi_0$. La no negatividad de la entropía relativa da $H(p')\le\mathbb E[1_{p'\in P}\log p']+O(1)$. Así la información mutua entre el segundo primo y $U$ es $o(\log n)$, aunque la pieza pueda variar con el primer primo. Esto no implica independencia ni error pequeño en variación total.

**Qué bastaría para probar (L).** Si para algún $\tau>0$ en todas las asignaciones con $W_{P\cup T}\le\tau n$ y $n=5^j$ grande se garantizase que hay una predicción de §1 con probabilidad de acierto **más** probabilidad de no tener segundo primo al menos $\delta>0$ fija, (D4) daría (L). En efecto, ese total es a lo sumo $3z+\sqrt{2(B_0/V)(Z/V+z)}$. Primero se elige $K$ fijo grande y luego $c_0>0$ pequeño de forma que $F<c_0 n/\log n$ obligue a que el límite superior de esa expresión sea menor que $\delta$. Se usa una cota fija común para $B_0/V$.

**Límite del ensayo.** No he obtenido tal predicción. Si se permite conocer exactamente $x$ en cada pieza unitaria, se pueden señalar las etiquetas presentes y acertar siempre que exista otra. Esto puede gastar todo el segundo momento factorial de $P$, de orden $n$, por encima del presupuesto de (D3). Queda por ver si las trayectorias reales de $S$ permiten seleccionar listas con probabilidad positiva dentro del presupuesto. La desigualdad es válida incluso sin controlar $W_{P\cup T}$. Quien intente el paso inverso dispone además de ese dato.
