# Decimotercera ronda · Dos niveles de distribución y dos clases de solapamiento

**26 de diciembre de 2026.** La cota general verificada en el proyecto sigue siendo $\limsup\varepsilon_n\le1/e$. Permanecen abiertas las dos preguntas de [Erdős 688](https://www.erdosproblems.com/688), incluida la mejora intermedia a $0{,}36$. En esta ronda se ampliaron las opciones de la asignación en el [modelo con centro](CENTRO_CUARTO.md) y se comprobó una condición necesaria para que haya muy pocos solapamientos en las asignaciones libres.

## 1. Qué se puede mover en el caso con centro

Sean $L=\log n$, $t=\log L$, $\rho$ la función de Dickman, $\rho(u)=\kappa/L$, $D=\rho(u-1)/\rho(u)$ e $y=n^{1/u}$. Se elige una clase módulo cada primo entre $y$ y $n$, sin incluir el extremo inferior. Fijado un entero $0\le b\le n$, exigimos su clase **solo** para
$$
 n^{0{,}251}<p\le n/4.
$$
Para $\kappa=1$ quedan al menos $(0{,}16974726\ldots-o(1))nt/L^2$ posiciones sin cubrir. Si el número $h$ de huecos es $O(nt/L^2)$, los primos del tramo bajo que efectivamente cambien de clase respecto de $b$ han de tener masa recíproca $M=O(1/L)$. Para $\kappa>1$ fijo tampoco puede haber cobertura completa a partir de cierto tamaño. El exponente $0{,}251$ mejora a $1/4+3/(4u)$ de la ronda anterior cuando $u>750$. No damos un umbral efectivo en $n$.

La [prueba de C-20](research/packets/polimath/informe.md) viene con [dos precisiones de uniformidad](research/packets/polimath/alcance.md) y [lectura independiente](research/reviews/exponente/informe.md). Hay un nivel habitual para todos los módulos y otro algo mayor para ciertos módulos con divisores densos. La información adicional de los [teoremas 2.8(iv) y 2.9 de Polymath](https://arxiv.org/abs/1402.0811v3) se utiliza al restar las posiciones cuyo primer acierto ocurre en un primo entre $n^{1/6}$ y el nuevo corte. No se aplica a todos los módulos. El margen resultante es superior a $3/1000$. Intervienen también las estimaciones de [C-19](research/packets/nivel/alcance.md), el recuento de [C-17 corregido](research/packets/desplazados/alcance.md) y el coste de los extremos de [C-14](research/packets/frontera_centro/alcance.md).

## 2. Qué exige Lean

### C-21 · Soporte de la criba

* [DenseMargin](DenseMargin.lean) prueba las desigualdades estrictas con los logaritmos reales. Se utiliza una tangente en 2.
* [DenseDivisor](DenseDivisor.lean) y [DenseRange](DenseRange.lean) comprueban las reglas de densidad de divisores y la clausura hacia abajo de las familias admitidas.
* [DensePrime](DensePrime.lean) y [DenseResult](DenseResult.lean) demuestran que los módulos $q\operatorname{mcm}(d,e)$ de los productos que cumplen las condiciones de soporte permanecen bajo $n^H$ o bajo $n^{H+0{,}012}$ con divisores $n^{0{,}042}$-densos. También identifican $q$ cuando se imponen los requisitos de último factor. Las hipótesis de escala incluyen $0{,}499\le H\le0{,}5$ y $1/6<v\le0{,}251$ con $q=n^v$.

La distribución de convoluciones en esos módulos y la evaluación asintótica de la suma de pesos están en la prueba escrita.

### C-22 · Cuenta de los cambios

[ShiftChoice](ShiftChoice.lean) formaliza las asignaciones libres en los extremos y el significado de pasar por el centro. [ShiftProduct](ShiftProduct.lean) y [ShiftList](ShiftList.lean) construyen posiciones nuevas a distancia impar $dm$. Aquí $d>1$ tiene todos los factores en el conjunto de primos desplazados y $m$ es liso hasta $y$. Se incluyen potencias de un mismo primo. Cada posición corresponde a una única terna de signo, $d$ y $m$. Se descartan las posiciones ya cubiertas por un desplazado.

Sea $B$ la lista original de distancias impares lisas o primas mayores que $n/4$, sin incluir el centro. Sea $R_B$ la parte de esa lista que se recupera mediante desplazamientos y sea $F$ cualquier sublista admisible de las posiciones nuevas. [ShiftCapacity](ShiftCapacity.lean), bajo las condiciones indicadas en sus teoremas, prueba
$$
 \#B+\#F\le h+\#R_B+\pi(n)+\pi(n/2)-2\pi(n/4).
$$
También verifica la traducción a recuentos en los dos lados de $b$, con un posible error de una unidad por el extremo 0. Este resultado es finito.

Para la consecuencia asintótica de [ShiftMargin](ShiftMargin.lean) y [ShiftLimit](ShiftLimit.lean), escribimos $N=L/n$ y $\tau=D/L$. Los parámetros de Lean que se llaman `t` y `D` son $\tau$ y el **tope entero de los productos** respectivamente. Este último se puede tomar igual a $\lfloor n^{0{,}29}\rfloor$. La estructura `Regime` exige los límites de los parámetros y las siguientes estimaciones.

1. Los datos uniformes de [ParityMargin](ParityMargin.lean) para la lista original y las cuentas de primos con $\kappa=1$ y error $e=o(\tau)$.
2. En los planes con $Nh\le1$, se requieren cuatro cotas. Si $M_0$ es la masa de los desplazados hasta $y^2$, se pide $M_0\le 7/10$ y $R(M-M_0)\le6+Nh$, con $R\to\infty$. Además, se pide $N\#R_B\le CM+e$ con $C$ fijo. Por último, para $M\le3/4$, se exige $(1-M-e)UM\le 2N\#F+e$ sobre la lista nueva completa hasta el tope, con $U\to\infty$.

En la demostración escrita la primera cota de cambios procede de Mertens. Para la segunda se puede tomar $R$ igual a una constante positiva suficientemente pequeña por $t^2/u$, por (1) de C-20 y la capacidad $4\pi(n)$. El recuento de rescates es (6) de C-17. La cuarta cota se obtiene con $U=D/2$ por (4) de C-17 y $\Omega\ge DM$. El factor $1/2$ permite absorber el resto relativo, dado que $1-M\ge1/4$. Se puede aumentar la constante del error de orden $1/L$.

Con esas hipótesis Lean prueba, para todos los planes y centros a partir de cierto $n$,
$$
 Nh>\tau/20,\qquad
 Nh\le1\ \Longrightarrow\ Nh>\tau/20+UM/32.
$$
Así queda descartada la cobertura y se deduce $UM<32A\tau$ si $Nh\le A\tau$ con $A$ fijo. La prueba formal mantiene como hipótesis los datos analíticos descritos. La constante más fuerte de la sección 1 usa además un recuento geométrico.

## 3. Qué ocurre sin centro

En [B-99](research/packets/paseos/alcance.md), dos saltos a partir de un mismo punto conservan sendas parejas de primos que comparten una etiqueta. Para clases arbitrarias en la franja de exponentes $(0{,}369,0{,}370]$, si $W=o(n)$, casi todos los recorridos válidos tienen tres vértices de grado alto y un cuarto de grado uno. Al ponderar por el exceso en el cuarto vértice, casi toda la masa procede de recorridos con **cuatro** grados altos. Los cuantificadores y el muestreo están en las [fórmulas (1) y (2)](research/packets/paseos/informe.md). La [revisión entre familias](research/reviews/inverso/informe.md) y los [cuatro controles negativos](research/reviews/inverso/repeticion.log) permiten precisar el alcance. Una minoría de casos podría seguir sosteniendo toda la masa.

Una [exploración separada](research/pathways/control-0425.md) se centró en el exponente de $W$ en un bloque. [B-103](research/packets/simultaneos/informe.md) propone una familia con muchas extensiones de seis productos prescritos. [B-104](research/packets/recortefila/informe.md) propone una mejora si los compañeros se concentran en ciertos conjuntos pequeños y una limitación de contar solo seis términos. Son textos de autor con ensayos reproducidos. Ninguno cierra la mejora general.

[B-105](research/packets/intercaladas/alcance.md) sí da un contraste en la asignación real para cuatro primos distintos. Poniendo $P=n^{0{,}369}$, considérese una sola clase por primo en $(P,2P]$. Si $W\le n^{0{,}9475}$, la probabilidad de cuatro grados al menos $n^{0{,}048}$ en el experimento de las [parejas disjuntas](research/packets/intercaladas/informe.md) es a lo sumo $n^{-0{,}05458+o(1)}$. Un modelo abstracto con los mismos recuentos de parejas y marginales puede mantener esa probabilidad separada de cero, incluso pidiendo que el último vértice pierda las cuatro etiquetas. La [revisión independiente](research/reviews/disjuntas/informe.md) comprobó la diferencia. Sigue faltando un motivo que fuerce a las clases reales a conservar esas coincidencias.

## 4. Comprobaciones y límites

El [control serial](research/lean/264-serial.log) reprodujo uno por uno los 264 módulos y comprobó los axiomas de 108 declaraciones seleccionadas. La adaptación del comprobador utiliza un proceso de Lean por módulo para evitar el fallo de la ejecución por lotes en esta versión. No hay un puente formal que identifique estas declaraciones auxiliares con una demostración de las dos preguntas abiertas.


La [auditoría completa](AUDITORIA.md) terminó sin errores en los 1379 teoremas públicos. Respecto de la duodécima ronda se incorporaron 52 teoremas en once módulos. Se reprodujeron 70 comprobaciones finitas y 27 expedientes de revisión. Este cómputo incluye los controles ya disponibles de la siguiente ronda sobre centros exteriores. El [cuaderno](Erdos688.ipynb) se ejecutó completo, con 49 celdas de código entre sus 100 celdas. Las secciones 47 a 49 corresponden a esta ronda.

