# El umbral del modelo con centro hasta n/4

**Qué pregunta responde esta línea.** Se elige una clase módulo cada primo $p$ entre $y$ y $n$, sin incluir el extremo inferior. ¿Se pueden cubrir todos los enteros de $[1,n]$ si una franja intermedia de esos primos debe elegir la clase que pasa por un mismo entero $b$? En la formulación original de [Erdős 688](https://www.erdosproblems.com/688) se puede elegir cada clase libremente.

Escribimos $L=\log n$, $t=\log L$, $\rho$ para la función de Dickman, $\rho(u)=\kappa/L$, $D=\rho(u-1)/\rho(u)$, $y=n^{1/u}$. Con $\kappa$ positivo en un intervalo compacto de $(0,\infty)$ se tiene $D\sim t$ y $u\sim t/\log t$. Un entero positivo es **liso hasta $y$** si todos sus factores primos son a lo sumo $y$. Cambiar $\kappa$ cambia el tamaño de la lista de distancias lisas.

## Lo que impide una cobertura

Sea $h$ el número de huecos. Las siguientes son cotas asintóticas escritas que han pasado una lectura matemática independiente, con las precisiones enlazadas. Usan resultados analíticos externos.

| Centro y franja en la que es obligatorio | Huecos en $\kappa=1$ | Referencias |
|---|---|---|
| $0\le b\le n$, $y<p\le n/4$ | Al menos $(0{,}16974726\ldots-o(1))nt/L^2$ | [C-14](research/packets/frontera_centro/informe.md) y [alcance](research/packets/frontera_centro/alcance.md) |
| $0\le b\le n$, $n^{1/4}y^{3/4}<p\le n/4$ | La misma cota, con una penalización adicional por los cambios de clase | [C-17](research/packets/desplazados/informe.md), [corrección necesaria](research/packets/desplazados/alcance.md) y [criba C-19](research/packets/nivel/alcance.md) |
| $0\le b\le n$, $n^{0{,}251}<p\le n/4$ | La misma cota y penalización para un exponente inferior fijo mayor que $1/4$ | [C-20](research/packets/polimath/informe.md) y [precisiones sobre la distribución](research/packets/polimath/alcance.md) |
| $b\notin[0,n]$, $\lvert b\rvert\le n^A$ con $A<40/21$ fijo, $y<p\le n/4$ | Al menos $(1/3-o(1))n/L$ | [C-18](research/packets/exterior/informe.md) y [fuentes de la estimación de primos](research/packets/exterior/alcance.md) |

La última fila también da $h\ge n/(6L)$ si se deja libertad hasta $y^K$ para cierta constante $K>1$. En el caso exterior, si las distancias son los enteros de $(a,a+n]$ y $0\le a\le nL^B$ para algún $B\ge0$ fijo, [C-24](research/packets/extproximo/alcance.md) sí permite dar libertad hasta $n^{0{,}251}$ sin rebajar la cota $(1/3-o_B(1))n/L$. Para distancias mayores la [ronda 14](RONDA_14.md) obtiene otros umbrales de libertad y, para $a\ge n^{1+\eta}$ en las franjas de altura indicadas y $\eta>0$ fijo, el orden $n/u$ para el número de huecos. Para los centros interiores, el corte de la tercera fila deja más clases libres que el de la segunda a partir de $u>750$. Esta comparación de exponentes no fija un umbral efectivo para los resultados. Permitir un centro de tamaño totalmente arbitrario recuperaría cualquier colección de clases por el teorema chino de los restos. Por eso la limitación en la altura de $b$ es esencial aquí.

### La cuenta básica

Si $y<p\le n/4$ pasa por $b$, nunca cubre un entero cuya distancia a $b$ sea lisa o prima mayor que $n/4$. Al quedarnos solo con las distancias impares, todas esas posiciones tienen la misma paridad. Cada primo de $(n/4,n/2]$ cubre como máximo dos posiciones de esa paridad y cada uno mayor que $n/2$ cubre como máximo una. La capacidad total es
$$
 C_0=\pi(n)+\pi(n/2)-2\pi(n/4).
$$
En el punto crítico los términos principales pueden empatar. Para ver un déficit utilizamos el siguiente término de la cuenta de lisos. Si casi todas las plazas se usan, los primos de la primera banda deben emparejar posiciones separadas exactamente por $2p$. El coste agregado de sus extremos fuerza
$$
 \min(b/n,1-b/n)\ge a_*-o(1),\qquad a_*=(5-\sqrt 2)/12
$$
cuando $h=o(n/L)$ y $\kappa=1$. Es lo que mejora la constante. Escribiendo $H(a)=-a\log a-(1-a)\log(1-a)$, la constante es $(1-\gamma+H(a_*)-\log2)/2$, donde $\gamma$ es la constante de Euler. No sabemos si es óptima.

### Si los primos pequeños cambian de clase

Sea $S$ el conjunto de primos del tramo libre inferior que abandonan la clase del centro y $M=\sum_{p\in S}1/p$. Hay que contar dos efectos distintos. Un cambio puede cubrir parte de la lista original. También deja nuevas obligaciones a distancias $dm$, donde la parte de $d m$ formada por factores primos mayores que $y$ es exactamente $d>1$, con todos sus factores en $S$. La criba fuerza primero $M<1$ con margen fijo si $w=Lh/n$ es acotado. Sumando después sobre los productos, incluidas las repeticiones, se obtiene
$$
 2w\ge\kappa\exp(DM)-1-o(1).
$$
En particular, si $h=o(n/L)$ es necesario $DM\le-\log\kappa+o(1)$. Así se excluye cualquier $\kappa>1$ fijo en el modelo interior de las tres primeras filas. Para $\kappa=1$ la [versión de segundo orden](research/packets/desplazados/informe.md) implica $M=O(1/L)$ cuando $h=O(nt/L^2)$. Esta última afirmación mide masa recíproca. No impone un número fijo de cambios.

## Qué se ha formalizado

* [Clases y huecos](ParitySide.lean), [distancias](ParityPopulation.lean) y [capacidad](ParityCapacity.lean) comprueban la traducción al modelo sin desplazamientos y la desigualdad finita de paridad.
* [Entropía](ParityEntropy.lean), [margen](ParityMargin.lean) y [paso al límite](ParityLimit.lean) demuestran que, con $N=L/n$, $\tau=D/L$ y las hipótesis uniformes de la estructura `Estimates` con resto $o(\tau)$ y los límites indicados, se tiene $Nh>\tau/20$ para todo $b\in[0,n]$ y $n$ suficientemente grande en la primera fila. El parámetro $\tau$ se llama `t` en estos módulos.
* [ShiftCapacity](ShiftCapacity.lean) comprueba el coste finito de cambiar clases en el tramo inferior. [ShiftLimit](ShiftLimit.lean) extiende la garantía $Nh>\tau/20$ a ese modelo bajo las hipótesis de la estructura `Regime`. Si $Nh\le1$ también suma $UM/32$ a la cota, con $U$ un parámetro creciente del recuento adicional. La [decimotercera ronda](RONDA_13.md) detalla las estimaciones que hacen falta.
* [DenseMargin](DenseMargin.lean) y [DenseResult](DenseResult.lean) verifican los márgenes de los dos logaritmos, el soporte de la criba en dos niveles y la identificación del último primo en C-20.
* [SieveTransfer](SieveTransfer.lean) y [OutsideBalance](OutsideBalance.lean) formalizan la desigualdad de criba y el recuento por cofactores de las distancias a un centro exterior, bajo condiciones explícitas por cofactor.
* Quedan fuera de la formalización las estimaciones analíticas, la mejora del coste de los extremos y la constante $0{,}16974726\ldots$. El [control de axiomas](research/lean/273-serial.log) se refiere a las declaraciones de Lean con las hipótesis que figuran en ellas.

## El otro lado del umbral

Para cada $0<\kappa<1$ fijo se estudia una [construcción](concentracion/ronda3/innovacion.md) con $b=\lceil n/2\rceil$ y todas las clases centradas hasta $n/4$. La [transferencia de grados corregida](research/packets/aristasmixtas/alcance.md) ha pasado [revisión entre familias](research/reviews/densidades/informe.md). Usa estimaciones de Harper y Teräväinen y una aproximación con soporte separado de las fronteras. El control es del error absoluto sumado para cada malla fija antes de seleccionar las clases.

La [selección de las clases y el emparejamiento](research/packets/seleccion/informe.md) tienen una propuesta y un control racional de 94 registros sobre 242 intervalos. La [revisión solicitada](research/briefs/opinion/consumo.json) se interrumpió sin dictamen. Este paso continúa abierto. Aun si se certificara el umbral completo de este modelo, seguiría faltando un argumento para las clases libres del problema original.
