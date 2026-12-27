# Ronda 26 · Cuánto cuesta elegir una sola clase por primo

**Resultado principal.** El modelo que reparte cada primo entre varias clases tiene un exponente estrictamente mayor que el modelo entero para todo tamaño suficientemente grande. Hemos demostrado una cota inferior de esa diferencia. Su escala tiende a cero. La mejor cota general de primer orden sigue siendo $1/e=0{,}36787944\ldots$ y las dos preguntas del [problema 688](https://www.erdosproblems.com/688) continúan abiertas.

[Estado de la investigación](docs/STATE.md) · [Cuaderno ejecutado](Erdos688.ipynb) · [Ronda anterior](RONDA_25.md) · [Auditoría de Lean](AUDITORIA.md)

## 1. Los dos exponentes en el mismo intervalo

En ambos modelos se usan exactamente los primos $n^c<p\le n$. En el entero elegimos una clase de residuos por primo. En el fraccionario repartimos una unidad entre las clases de cada primo y exigimos una carga total de al menos uno en cada posición. Escribamos $\varepsilon_n,\varepsilon_n^*$ para los supremos admisibles y
$$
 \alpha=1/e,\quad \delta=(3\alpha-1)/2=0{,}051819\ldots,\quad
 \sigma_n=\frac{n^{-\delta}}{\sqrt{\log n}},\quad
 R=n\sigma_n,\quad Q=n/\log n.
$$
La [prueba de B-228](research/packets/brecha_entera/informe.md), con [revisión independiente](research/reviews/lectura_exponentes/informe.md), da
$$
 \boxed{\quad\liminf_{n\to\infty}
 \frac{\varepsilon_n^*-\varepsilon_n}{\sigma_n}>0{,}09520.\quad}
$$
También exige al menos $0{,}0909R$ huecos al bajar el corte fraccionario en $0{,}04\sigma_n$, y $0{,}0085R$ al bajarlo en $0{,}09\sigma_n$. Las garantías son eventuales. No se conoce un valor de $n$ a partir del cual puedan usarse.

**Ejemplo exacto.** Con $n=23$, desde el primo 3 se pueden repartir las clases de forma que cada entero reciba $74394429/74364290>1$. Las uniones máximas al elegir una sola clase por primo, comprobadas por enumeración y por un segundo cálculo que empareja los huecos, son las siguientes.

| Primer primo permitido | Unión entera máxima | Huecos enteros mínimos |
|---|---:|---:|
| 2 | 23 | 0 |
| 3 | 21 | 2 |
| 5 | 17 | 6 |

Al excluir el 3 ni siquiera la suma de las longitudes máximas llega a 23. Por el extremo estricto, $\varepsilon_{23}=\log2/\log23$ y $\varepsilon_{23}^*=\log3/\log23$. Es un ejemplo para entender el salto.

**Cómo se compara.** Se usa un certificado de pesos en el último salto del modelo fraccionario. Promediar traslaciones truncadas conserva el precio máximo de las clases antiguas como cota superior y permite valorar las nuevas. En la elección entera hay que pagar además por las repeticiones. [B-218](research/packets/incidencias_altas/alcance.md) controla incidencias de un tercer primo en una progresión que ya reúne a otros dos. B-228 incorpora pesos de posición dividiendo las parejas por el tamaño de su producto y suma las diferencias entre dos conjuntos de nivel. La cuenta de primos en intervalos cortos se apoya en el [corolario 1.3 de Guth y Maynard](https://arxiv.org/abs/2405.20552v2). Se conservan versiones con menos dependencias en el §7.

**Lo que falta.** La separación garantizada es menor en escala que $1/(\log n)^A$ para todo $A>0$ fijo. La [expansión del óptimo fraccionario de B-213](research/packets/capacidad_fina/alcance.md) tiene una corrección positiva de orden $1/\log n$ sobre $1/e$. La nueva cota ni siquiera absorbe esa primera corrección. La diferencia real podría ser mucho mayor.

## 2. Qué tendrían que cubrir los últimos primos

Ahora fijamos el corte en $n^{1/e}$. Llamemos $H$ al mínimo entero de huecos y $H^*$ al mínimo defecto fraccionario, esto es, la suma de las cargas que faltan para llegar a uno, contada solo donde falta algo.

* Antes de admitir los primos mayores que $n/2$, [B-222](research/packets/paresfinales/alcance.md) y [B-224](research/packets/defecto_mitad/alcance.md) dan $H^*>0{,}5372820244Q$ para todo $n$ suficientemente grande. Al combinar [B-229](research/packets/brecha_parejas/alcance.md) con [B-228](research/packets/brecha_entera/alcance.md) resulta además $H>H^*+0{,}25421R$.
* Cuando se añaden algunos de los primos superiores, $H>H^*+0{,}07475R$ si $H^*>0$. El modelo fraccionario consigue $H^*=0$ con todos los primos a este corte. Por ello no se deduce que la elección entera deje huecos al final.

Si acaban quedando $o(Q)$ huecos, asignemos cada sitio nuevo a uno de los primos superiores que lo cubren. Cuando se le asignan dos sitios, su diferencia es el primo. En un mismo reparto las parejas son disjuntas y no repiten diferencias. Deben cumplirse simultáneamente estas cuotas, que pueden solaparse.

| Diferencias permitidas | Parejas necesarias, más de |
|---|---:|
| $(n/2,0{,}92n]$ | $0{,}03728Q$ |
| $(n/2,0{,}75n]$ | $0{,}00357Q$ |
| $(n/2,0{,}74071n]$ | $0{,}00001784Q$ |
| $(n/2,0{,}74068n]$ | $0{,}00000572Q$ |

Las dos primeras filas proceden de B-222 y las dos siguientes de [B-230](research/reviews/contraste_compresion/alcance.md). En el modelo fraccionario, la mayor posición relativa $a_n$ a la que se puede retrasar la primera pareja converge a $a_*\in(0{,}738706,0{,}740666)$. Se tiene eventualmente
$$
 0{,}02769<(\log n)(a_n-a_*)<0{,}1818.
$$
Si los huecos finales enteros son $o(R)$, en todo reparto hay más de $0{,}00006R$ parejas antes de $(a_n-0{,}2146R/Q)n$. La comparación es con el óptimo fraccionario del mismo tamaño. No se ha demostrado la existencia de tales elecciones enteras.

En todo reparto a partir de $o(Q)$ huecos finales, [B-220](research/packets/todas_bandas/alcance.md) da también al menos $(1-\gamma-o(1))Q$ primos por encima de la raíz que reciben una clase larga entera, con $\gamma$ la constante de Euler. Se cuentan sitios asignados. Antes de asignar pueden estar cubiertos por varios primos.

## 3. Qué condiciones de concentración siguen en pie

[B-218](research/packets/incidencias_altas/alcance.md) da más de $0{,}30980826R$ aciertos sobrantes con los primos entre $n^{1/e}$ y la raíz. Para una banda $(P,bP]$, $P=n^u$, $1/e\le u\le0{,}37$, $1<b<2$, [B-232](research/packets/cinco_primos/alcance.md) describe la organización simultánea de coincidencias de cinco primos que haría falta para alcanzar la potencia crítica. El límite de energía requiere el recorte de grados indicado en la revisión. Sigue pendiente una cota aritmética para el número de coincidencias compatibles.

[B-221](research/reviews/lectura_global/alcance.md) y [B-225](research/reviews/listas_globales/alcance.md) tratan la hipótesis de que la pérdida normalizada de los primos con exponentes en $(0{,}368,0{,}499]$ tienda a cero. A tolerancia $1/100$ y con la escala mínima de consulta indicada en B-225, para más del 23,10 % de la masa recíproca la clase elegida sirve para todas las consultas y hay a lo sumo tres opciones en su unión. El porcentaje se refiere a pesos $1/p$.

[B-217](research/reviews/frontera_mensaje/alcance.md) y [B-223](research/reviews/lectura_centro/alcance.md) estudian un prefijo aleatorio que se congela antes de elegir las clases restantes. Sus conclusiones se restringen a ese modelo. Los manuscritos [B-227](research/packets/energia_espectral/informe.md) y [B-231](research/packets/marca_alta/informe.md) se incluyen como trabajo en revisión. Las afirmaciones anteriores no los utilizan.

## 4. Qué comprobó Lean

* [B-219](research/statement_checks/lectura26/contraste.md) añade 55 teoremas en quince módulos. Con grados $x,y$ en dos grupos inferiores, $d=x+y$, y grado $b$ en el tercero, cada sitio aporta $b(4xy/d-1)_+$ puntos, tomando cero cuando $d=0$. En tres bandas equilibradas de la forma indicada en [HarmonyBands](HarmonyBands.lean), un déficit uniforme $\rho>0$ respecto de la referencia da $\limsup\varepsilon_n\le \exp(-1-2\rho/5)$ si el lado derecho es menor que el extremo inferior $u$. Falta probar ese déficit. En el dominio de esta transferencia el lado derecho supera $0{,}3642$, lo que limita esta fórmula concreta.
* [B-226](research/statement_checks/lectura26b/contraste.md) añade 47 teoremas en ocho módulos. A partir de dos estimaciones explícitas de perfiles, [UpperWitnessNumbers](UpperWitnessNumbers.lean) deduce las dos primeras cuotas de parejas para el mismo reparto. El lema de anidación usa además el mínimo central de uno de los perfiles. Las pruebas analíticas de los perfiles son escritas.
* En total se han recompilado [2.072 teoremas públicos en 406 módulos](AUDITORIA.md). Se ha completado la [reproducción del núcleo](research/lean/406-serial.log) y se han repetido 786 controles de axiomas. El [cuaderno](Erdos688.ipynb) contiene 250 celdas, 124 de código ejecutadas. Las secciones 111–124 corresponden a esta ronda.
* Los [controles locales](verificar.sh) incluyen verificadores numéricos con mutaciones y revisiones independientes. Las lecturas de Claude se solicitaron con Opus 5.6. Algunos registros mencionan también 5.5 y 5. La separación asintótica de §1 se ha revisado por escrito y mediante controles finitos.

**Siguiente ensayo.** Formalizar la alternativa dual en el corte exacto y el cálculo de las traslaciones. En paralelo, buscar una obstrucción que afecte a una proporción fija de los cruces en una banda de masa fija.
