# B-236 · Una separación de potencias comprobable con Lean

Orquestador, 26 de diciembre de 2026. Rama local r20/brecha_lean. Base c72af6a69b4f8d3c9a30f53010f1639e6832d00c y copia edff57505cb47d0b32c90f96e8ad4fa4a0e2be71, versiones 70/10/112. Se incorporaron por avance rápido las aportaciones de B-234 y B-235 y sus dos revisiones hasta feb7bd19077738a52e222725e7b8165690e4287a, versiones 70/10/115. Se mantienen los antecedentes de la ficha. Las fuentes y sus tipos se identifican en [lectura27b](../../statement_checks/lectura27b/extraer.py).

## 1. Resultado

En $[1,n]\cap\mathbb N$, por cada primo $n^c<p\le n$, se permite elegir una clase. Llamo $\varepsilon_n$ al supremo de los cortes positivos que permiten la cobertura. Si se permite en cambio distribuir una unidad de masa entre las clases de cada primo y se exige carga al menos uno en cada posición, el supremo se denota por $\varepsilon_n^*$. El convenio es cero para el supremo vacío en ambos modelos. Escribo $h(n,c,a)$ para el número de posiciones sin cubrir con la elección entera $a$.

Para **cada** $\rho>3/e-1$, para todo $n$ suficientemente grande en función de $\rho$, se cumplen
$$
 \varepsilon_n^*-\varepsilon_n>n^{-\rho},
 \qquad
 \forall c\ge \varepsilon_n^*-n^{-\rho}\quad\forall a,\qquad
 h(n,c,a)>n^{1-\rho}.
$$
En particular, en el corte $c=\varepsilon_n^*-n^{-\rho}>0$ hay cobertura fraccionaria. El segundo enunciado cuantifica todas las elecciones enteras, aun si todas cambian al cambiar $c$. Véanse [separation](../../../GapProof.lean) y [separation_positive, separated_cut, witness y numerical](../../../GapResult.lean). El ejemplo $\rho=0{,}10364$ da más de $n^{0{,}89636}$ huecos. No se da un umbral efectivo para $n$.

[GapRange](../../../GapRange.lean) también prueba $\varepsilon_n^*\to 1/e$. La cota inferior de la separación tiende a cero. La prueba no determina si la distancia entre los exponentes se anula, ni reduce la cota superior de primer orden $1/e$ para el exponente entero. Con $\rho$ cerca de $3/e-1$ la potencia mejora la de la alternativa de [B-228, §7.2](../brecha_entera/informe.md), que evita el teorema de los números primos. La [cota principal escrita de B-228](../brecha_entera/alcance.md) sigue siendo más fuerte que la de esta página. Aquí se usa el teorema de los números primos ya formalizado en Mathlib.

## 2. Cálculo finito

Fijo $n>1$, $d=\varepsilon_n^*$, $P=\{p\text{ primo}:n^d<p\le n\}$. Por [B-233](../dual_lean/informe.md) existe una distribución $w$ en las posiciones de $[1,n]$ tal que, sumando en $p\in P$ el peso máximo por clase, el resultado es estrictamente menor que uno. Eso se obtiene incluso si $d=0$. Cada punto pertenece a alguna clase de cada primo, de modo que $|P|w_i<1$. Si $b\ge0$ y $b|P|\ge1$, se puede usar $w_i\le b$.

Para $S\subset P$ escribo $D_S(i)$ para el número de primos de $S$ que tocan a $i$, $s=|S|$, $m=\sum_{p\in S}1/p$ y $\Delta=\sum_{p\in S}1/p^2$. Supóngase $n^{9/25}<p$ para cada $p\in S$. Sean $h\ge1$ entero y $\kappa>0$ con $s^2\le h(m^2-\Delta-\kappa)$.

* Por [B-235](../media_traslados/informe.md), existe **un solo** $j\in[1,h]$ tal que al usar $a(p)+j$ la masa de pares ordenados $\sum_i w_iD_S(i)(D_S(i)-1)$ es al menos $\kappa$. Los pesos permanecen en sus posiciones. Para cada posición se promedian las mismas traslaciones y se descuenta la diagonal. El error de contar un par de primos distintos es como máximo uno antes de dividir por $h$.
* Para la elección desplazada, la masa de exceso $Y=\sum_i w_i(D_S(i)-1)_+$ satisface
$\kappa^2\le Y(bs^3+2\kappa)$ por [B-234](../momento_ponderado/informe.md). Una terna de primos distintos puede aparecer como mucho una vez. Cauchy con los pesos del exceso da la desigualdad para la masa real de pares y se usa la monotonía con respecto a esa masa.
* La carga ponderada de las clases elegidas de $P$ sigue siendo menor que uno por el certificado. Al restar la masa de las posiciones tocadas se ve que $Y$ es estrictamente menor que la masa sin cubrir. Al desplazar se añaden a lo sumo $j$ huecos, pues si $i>j$ queda sin cubrir antes también lo estaba $i-j$. De ahí $Y<b(h+h(n,d,a))$.

Por tanto, si $b(h+H)(bs^3+2\kappa)\le\kappa^2$, se tiene $h(n,d,a)>H$ para toda elección. Las pruebas están en [GapPrices](../../../GapPrices.lean), [GapRepetitions](../../../GapRepetitions.lean), [GapHoles](../../../GapHoles.lean), [GapShift](../../../GapShift.lean) y [GapFinite](../../../GapFinite.lean).

Al bajar el corte de $d$ a $c\le d\le1$ se añaden a lo sumo $n^d-n^c+1$ primos, cada uno con capacidad a lo sumo $2n/n^c$. Se cobra el extremo derecho incluido. En particular [GapBudget](../../../GapBudget.lean) da
$$
 h(n,d,a)\le h(n,c,a)+2n\big(n^{d-c}-1+n^{-c}\big).
$$
Este argumento restringe **la propia** elección $a$ del corte nuevo a los primos antiguos.

## 3. Elección de las potencias

Para una franja fija $(n^u,n^v]$ de primos, $0<u<v\le1$, su masa recíproca tiende a $\log(v/u)$. La suma de los techos $\lceil n/p\rceil$ dividida por $n$ tiene el mismo límite por [BandLimit](../../../BandLimit.lean). Por debajo de $1/e$, para cualquier corte positivo fijo, la mezcla uniforme tiene carga mayor que uno para todo $n$ grande. Por encima, ya la suma de las capacidades es insuficiente. Así [GapUniform](../../../GapUniform.lean) y [GapRange](../../../GapRange.lean) dan el límite de $d$.

Elijo $3/e-1<\tau<\min(\rho,1/8)$, $1/e<u<v<(1+\tau)/3$ y $\eta=(\tau-(3v-1))/4$. Se tiene $0<\eta<\tau$, $2v<1-\tau$ y $3v-1+2\eta<\tau$. Para $n$ grande el conjunto $S$ de primos de $(n^u,n^v]$ está contenido en $P$. Fijo $\kappa=\log^2(v/u)/4$. Entonces $m^2-\Delta-\kappa\ge\kappa$ para todo $n$ grande por [GapBand](../../../GapBand.lean). Tomo
$$
 b=n^{\eta-1},\qquad H=n^{1-\tau},\qquad h=\lceil H\rceil.
$$
Esta longitud de búsqueda sustituye la inicial $\lfloor n^{4/5}\rfloor$ para usar la misma potencia que en el recuento de huecos. La banda superior de exponentes $(1-\eta/2,1]$ tiene masa recíproca con límite positivo y está incluida en $P$ para $n$ grande. Por tanto $b|P|\ge1$ eventualmente por [GapTail](../../../GapTail.lean).

Como $s\le n^v$, [GapWindow](../../../GapWindow.lean) da $s^2\le h\kappa$ eventualmente. Además $h\le 2H$. Por [GapPowers](../../../GapPowers.lean),
$$
 b(h+H)(bs^3+2\kappa)
 \le 3 n^{3v-1+2\eta-\tau}+6\kappa n^{\eta-\tau}\to0 .
$$
Se aplica la cota finita en [GapBound](../../../GapBound.lean). Para $c=d-n^{-\rho}$ se tiene $c\ge1/4$ eventualmente. Como $\log n=o(n^{\rho-\tau})$, [GapCost](../../../GapCost.lean) y [GapScales](../../../GapScales.lean) permiten pagar el cambio de corte y mantener más de $n^{1-\rho}$ huecos, también a todo corte mayor. Para conseguir la desigualdad estricta de exponentes se usa primero un exponente intermedio $\sigma$ con $3/e-1<\sigma<\rho$ y se compara con el supremo. El argumento no presupone que el supremo entero se alcance.

## 4. Controles y alcance

En los 17 módulos de B-236 y los dos de B-234 y B-235 se comprobaron por separado 56 declaraciones públicas en Lean 4.36.0 con avisos como errores. Solo se observaron los axiomas habituales de extensionalidad proposicional, elección y cocientes. [Tipos](../../statement_checks/lectura27b/tipos.txt) y [premisas del proyecto](../../statement_checks/lectura27b/premisas.txt). Se puede repetir la extracción y comparación con el manifiesto desde la raíz con el comando siguiente.

~~~sh
python3 research/statement_checks/lectura27b/extraer.py
~~~

El recuento pertenece a esta entrega, no incluye los 45 teoremas de B-233. Las [pruebas numéricas de los pesos](../../reviews/lectura_momento/control.py) y las [de las traslaciones](../../reviews/lectura_giro/control.py) distinguen por ejemplo una sustitución incorrecta por $\kappa$ y la omisión de la diagonal. No se usan como premisas de los teoremas. La compilación integrada y la revisión independiente se registran por separado.

**Siguiente ensayo.** Para acercar la potencia a la de B-228 conviene sustituir $s^3$ por un control de cuántas ternas pueden acumularse en sitios con muchos primos. El paso finito solo necesita esa cota después de trasladar. Para mejorar $1/e$ sería suficiente forzar un exceso de orden $n$ en alguna franja fija, objetivo que sigue abierto.
