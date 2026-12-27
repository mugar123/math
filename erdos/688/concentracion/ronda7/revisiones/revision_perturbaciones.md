# Revisión de las coberturas con desplazamientos permitidos

Dictamen favorable de [casi_clases](../casi_clases.md) y [perturbaciones](../perturbaciones.md), incluida la versión con cierre final en §§6–7. Las dos construcciones son de familias de conjuntos. No producen sistemas de congruencias que resuelvan el problema original.

## 1. Comprobaciones comunes

El exponente de los activos está entre $c$ y $1-c$, con $0,36\le c\le1/e$. Así $1-3c\le-0,08$ y $2c-1\le 2/e-1<0$. Todos los términos de error que usan estas dos desigualdades son uniformes. La masa de los activos es como máximo $\log(16/9)+o(1)<0,576$, y la de los finales al menos $-\log(0,64)+o(1)>0,43$.

La reflexión en el borde respeta los radios, también para los aciertos muy próximos a los extremos, y la fórmula del núcleo es simétrica. La normalización por columnas es por tanto exacta. Para cada primo activo las zonas de dos aciertos son disjuntas, de modo que como máximo una de ellas contribuye al núcleo de un punto fijo. En ambos textos, al sustituir un lugar provisional por otro de su celda se suman a lo sumo $2H$ al desplazamiento. La holgura entre el radio inicial y el definitivo excede $2H$ uniformemente. Cada biyección conserva el orden. Para cualquier prefijo, solo puede pasar un acierto de un mismo primo de un lado al otro de su extremo porque el radio definitivo es menor que $p/2$. Aplicar esto a los dos extremos de un intervalo y añadir el error de redondeo de la clase da la discrepancia tres.

## 2. Casi_clases

En la selección inicial se cuentan también los pares no obligatorios al acotar los créditos por etiqueta. La suma de los créditos iniciales truncados es una suma de variables independientes entre perfiles para cada etiqueta fija. La desviación de $0,005 n/p$ tiene exponente de concentración $\gg n/(p\sqrt{\log n})$ al dividir por el máximo de cada sumando. Se puede imponer para todos los activos a la vez. La reparación de los perfiles de dos no debe contarse dos veces. Para un normal, lo añadido inicialmente cuesta a lo sumo $0,01 n/p$, y el reemplazo de las incidencias con excepcionales cuesta $o(n/p)$ porque su masa es $O(1/\sqrt{\log n})$. Para el propio excepcional quedan solo las incidencias obligatorias. Hay margen en ambos casos hasta $0,60 n/p$.

La reserva decreciente por tamaño es válida. En tamaño $k\ge3$ se excluye por las zonas reservadas una fracción a lo sumo $0,60k/(k-1)\le0,90$. En tamaño dos, el conjunto de pesadas tiene masa $O(1/\sqrt{\log n})$, por lo que durante la primera etapa de parejas pesadas se toma a lo sumo $0,60+o(1)$ entre ambos extremos. Al quedar al menos un extremo ligero la cota es $0,60+0,30+0,04=0,94$. Se puede retirar desde el principio cualquier perfil de dos sin par obligatorio. La pérdida de borde $O(1/p+p/n)$ por etiqueta se puede sumar sobre $O(\sqrt{\log n})$ etiquetas sin afectar el margen.

En el sorteo entre lugares libres, para cada etiqueta del perfil la probabilidad condicional de afectar a la zona que contribuye al punto $y$ es $O(p/n)$, porque se elige entre $\gg n$ opciones. El coste por zona es $O(1/p)$. Tras sumar las esperanzas sobre etapas queda $O(1/\sqrt{\log n})$. La concentración condicional por la cota puntual del incremento da holgura de potencia frente a la unión sobre puntos. En la asignación final por celdas, el exponente de Chernoff puede hacerse mayor que $2\log n$ aumentando la constante de la desviación, ya que el ancho mínimo es $\lceil(\log n)^2\rceil$.

## 3. Perturbaciones

Con la notación de este segundo texto,
$$
 T=L^{0,48},\quad \eta=L^{-0,05},\quad \delta=L^{-0,24},
 \quad T^2\log L=o(L),\qquad \delta/\eta^2=L^{-0,14}.
$$
El primer margen es lento, pero basta para absorber $O(n\log L/L)$ en $O(n/T^2)$. El último es $o(L^{-1/8})$ y basta para el cierre.

### Muestreo y reparación ordinaria

En el interior $J$ las zonas periódicas y las reales coinciden. Para $p,q$ fijados se cuenta por separado cada par de residuos de sus zonas y luego se resta un error $O(P)$ en la cuenta total, al quitar el complemento de $J$. El error en la media es $O(P/(w_pw_q)+T^2/(pq))=o(1)$. Cuando $pq>n$, antes de condicionar a (1), la esperanza de la media es a lo sumo $\lambda$ y la media está deterministamente acotada por $\min(1,O(\lambda/\eta^2))$. Esto da (3) por el segundo momento factorial. No se presupone que las clases sigan independientes tras fijar (1). La esperanza de la suma de defectos condicionada a las clases elegidas puede hacerse $O(n\log L/L)$ por Markov simultáneamente con (1), porque (1) tiene probabilidad $1-o(1)$ antes de elegir las muestras.

Después de fijar las clases, los excesos de triples se acotan sin usar independencia entre clases por $O(n^{2-3c} T^2\eta^{-6})$. Para una zona individual la media de usos es a lo sumo $1/T$ al sumar sobre los $M_0$ sorteos. La suma de sus excesos queda en $O(n/T^2)$. El truncado de grupos grandes controla la pérdida en pares por la suma de cuadrados, no solo el número de etiquetas retiradas. Cada retirada posterior reduce algún exceso y pierde a lo sumo $C_0T$ pares. El déficit total final es por tanto $O(n/T)$.

La definición de excepcionales considera apariciones más déficits. Al retirar las excepcionales se conservan todos los pares normal-normal. En la primera etapa de reparación solo se usan $\delta n/p$ zonas por normal y $\beta n/p$ por excepcional, con $\beta=O(\delta)$. La fracción de lugares prohibidos por esas zonas es $O(\delta\eta)=o(\eta^2)$, frente a la fracción disponible $\gg\eta^2$ por CRT. El coste esperado por paso para un punto fijo es $O(1/(\eta^2 n))$ y no se necesita independencia entre pasos para aplicar (2).

### Reparación por flujo

Para cada excepcional $p$, la prohibición de las zonas ya utilizadas de cada $q$ sigue costando $O(\delta\eta n)$, también a mitad de las etapas, porque los pares anteriores con excepcionales consumen a lo sumo $\beta n/q$ zonas de $q$. La cota fraccionaria $l_q/|E_{pq}|\le(1+o(1))/(w_pw_q)$ es uniforme. Por una zona libre de $q$ pasan a lo sumo $w_q$ arcos de lugar, luego su carga es $\le(1+o(1))/w_p$. Por una zona de $p$ la suma puede intercambiarse primero sobre lugares y después sobre normales. En $J$ la suma interna de inversos de anchuras está acotada por (1), dando carga menor que uno. Ambos límites respetan la capacidad impuesta al acierto individual.

La mezcla de flujos enteros preserva las medias arco por arco. La conservación con demandas enteras impide que un vértice sea incidente con exactamente un arco fraccionario. Un ciclo del multigrafo no orientado de arcos fraccionarios permite variar la circulación en ambos sentidos, con signos según orientación, incluidos ciclos de dos arcos paralelos. Cada extremo elimina al menos un arco fraccionario y deja enteros los que ya lo eran. La inducción es finita y se puede realizar condicionalmente a toda la historia anterior.

Una etapa fija usa a lo sumo un lugar de cada celda por la separación de las zonas de $p$. El control del coste por etapa para $y$ requiere un argumento distinto. En la franja $(Q,2Q]$ todos los lugares de las zonas de normales que contribuyen a $y$ están a distancia $\le4\eta Q$ de $y$, por lo que hay $O(1+\eta Q/p)$ de ellos y cada uno cuesta $O(1/(\eta Q))$. Tras sumar franjas queda $O(L/(\eta n^c))$ por etapa, como se necesita en (2). El coste de las excepcionales se puede cargar entero por $O(\beta/\eta)$. Las desviaciones por celdas y por punto son simultáneas. En particular $H\delta/\eta^2\ge L^{1,86}$ y $H(\delta/\eta^2)^2\ge L^{1,72}$.

## 4. Finales y alcance

En los dos textos cada pareja de finales presente en dos celdas distintas necesariamente es incompatible, pues al restar los aciertos de las clases originales en ambas celdas se obtiene $|iq-jr|\le4H$ con $i,j$ positivos en los rangos indicados. Para $q$ fijo, la cuenta por divisores de $iq+d$ usa enteros positivos de tamaño $\le2n$ y divisores $>P$. El décimo momento factorial da probabilidad total de fallo $O(n^2(H^2n/P^2)^{10})=o(1)$ por $2+10(2/e-1)<0$. El exceso a repartir es menor que $0,03$ de cada celda frente a una disponibilidad superior a $0,4$, suficiente para formar parejas disjuntas evitando los incompatibles. Los finales nunca comparten posición con activos.

No detecté ninguna corrección necesaria. La propiedad exacta que falta en ambos modelos es que dos puntos de coincidencia de $p,q$ tengan diferencia múltiplo de $pq$. Esta diferencia exacta se utiliza, por ejemplo, en [ciclos](../ciclos.md). La revisión no afirma que los modelos excluyan todas las configuraciones aisladas allí descritas.
