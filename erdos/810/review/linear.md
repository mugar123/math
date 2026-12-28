# Arbitraje independiente de las acciones lineales en dimensión dos

28 de diciembre de 2026. Revisor `/root/review_linear`. Recibí el encargo sin el diálogo de investigación. Leí el cuaderno y el [enunciado formal](https://github.com/google-deepmind/formal-conjectures/blob/43e3765f4d82ffb28063d87c8baa201f2f010031/FormalConjectures/ErdosProblems/810.lean). Trabajé con los textos y las fuentes de consulta, sin utilizar el programa de los autores ni sus salidas.

## Dictamen

**Acepto los cuatro resultados restringidos en las versiones identificadas al final.** La única precisión que trasladé al responsable quedó resuelta en la [nota del operador](../notes/projective-operator.md). He vuelto a revisar el párrafo añadido. No quedan objeciones pendientes.

* [Filas afines](../team/810/construccion/area_afin.md). Si las aplicaciones son afines en una variable, el número de dominios de densidad al menos $\delta$ es $o_\delta(q)$, con característica arbitraria.
* [Incidencias proyectivas](../notes/projective-incidence.md). Con la cota $C/q$ en los átomos y masa máxima $o(1)$ en las clases laterales de subgrupos propios, la coincidencia tiene probabilidad $o(1)$ para etiquetas dependientes de su propia fila en los espacios indicados.
* [Operador de cruces](../notes/projective-operator.md). Las dos condiciones anteriores dan norma $o(1)$ uniformemente en la representación irreducible no trivial de $\mathrm{SL}_2(q)$ y el peso hermitiano acotado por uno.
* [Acciones lineales](../notes/linear-two.md). Si $P_jD_i\cap P_iD_j=\varnothing$ para $i\ne j$, la primera conclusión se extiende a acciones cualesquiera de $\mathrm{GL}_2(q),\mathrm{SL}_2(q),\mathrm{PGL}_2(q),\mathrm{PSL}_2(q)$ sobre conjuntos finitos no vacíos. Este último teorema permite concentración de las filas.

La notación $o_\delta(q)$ cuantifica sobre sucesiones de potencias de primos que tienden a infinito, para cada $\delta>0$ fijo. Si la uniformidad fallara, alguna sucesión con acciones y conjuntos adversariales ofrecería $r\ge c q$ índices grandes, con $c>0$ fijo. Para listas de longitud al menos $cq$ la densidad media está acotada por $\delta+o_\delta(q)/(cq)$. Pasar primero al límite y después hacer $\delta$ arbitrariamente pequeño da la conclusión sobre la media.

**Alcance frente a Erdős 810.** El parámetro $q$ mide el cuerpo. El tamaño de los estados puede variar independientemente y el enunciado de grafos no suministra una acción de este tipo. La [formulación por permutaciones](../notes/commutators.md) utiliza biyecciones generales al completar las filas. El ejemplo de traslaciones en el propio grupo especial muestra el interés de admitir unos $q^3$ estados con sólo $cq$ filas. Ninguna de las cuatro notas establece una reducción a estos grupos ni decide la pregunta sobre todos los órdenes suficientemente grandes. El arbitraje es matemático y computacional, sin verificación en Lean ni conclusión sobre prioridad.

## Aclaración resuelta sobre Dickson

La [versión inicial](versions/projective-operator-input.md) citaba los teoremas 2.1, 2.2 y el lema 2.3 de [Giudici, arXiv:math/0703685v1](https://arxiv.org/abs/math/0703685v1). Los dos teoremas enumeran los estabilizadores de punto, grupos diédricos, grupos de subcampo y posibles excepciones isomorfas a $A_4,S_4,A_5$. El lema fusiona en $\mathrm{PGL}_2(q)$ las dos clases de $\mathrm{PGL}_2(s)$ para $q=s^2$ impar. La prueba de su proposición 3.1 también recoge la unicidad de la clase para $q$ par o extensión de grado primo impar. Señalé el paso que merece justificación independiente. Para utilizar las ecuaciones de Frobenius hay que situar la copia en el grupo proyectivo de un subcampo **por conjugación dentro de $\mathrm{PGL}_2(q)$**.

La versión revisada lo demuestra directamente. Para $s$ potencia de la misma característica $p$, los $s+1$ subgrupos de Sylow de orden $s$ del grupo abstracto de la lista tienen la acción doblemente transitiva usual por conjugación. En el campo grande cada uno fija un punto racional por la congruencia del número de puntos fijos con $q+1$ módulo $p$. Una vez puesto ese punto en infinito, todos sus elementos son traslaciones pues el grupo multiplicativo tiene orden primo con $p$. El punto es único. Si dos Sylow fijaran el mismo punto, generarían dentro de la copia un grupo de traslaciones de orden potencia de $p$, contradiciendo la maximalidad de los Sylow distintos.

Normalicemos tres puntos a $\infty,0,1$. Los puntos finitos forman un grupo aditivo $U$ de tamaño $s$ por la órbita del cero. El estabilizador puntual de $\infty,0$ tiene $s-1$ o $(s-1)/2$ elementos y actúa por dilataciones. Sus escalares satisfacen $x^{s-1}=1$, luego pertenecen a $\mathbb F_s$. Su número excede $\sqrt{s}-1$, máximo posible de escalares no nulos en un subcampo propio. Generan por tanto $\mathbb F_s$ como anillo, ya que el subanillo finito generado contiene la unidad y es un cuerpo. De $1\in U$ y la estabilidad bajo estos escalares resulta $U=\mathbb F_s$. La imagen de una terna de puntos distintos de la subrecta determina la proyectividad y admite un representante en el subcampo. El nuevo párrafo justifica así la inclusión requerida en ambas notas. Éste es el único cambio entre las versiones de entrada y final.


## Comprobación de las filas afines

**Signos y multiplicidades.** Puedo suponer $0<\delta\le1$. Con una misma función los dominios son disjuntos, así que las multiplicidades de las filas grandes están acotadas por $1/\delta$. Eliminar repeticiones deja una cantidad al menos lineal en $q$ en una hipotética sucesión que contradiga el teorema. Para $P_i y=P_jx$ con $x\in D_i,y\in D_j$ obtuve
$$
 \frac y{a_j}-\frac x{a_i}=\frac{b_j-b_i}{a_i a_j}=\det(z_i,z_j).
$$
En una recta $v+t w$ el determinante es $(t_j-t_i)\det(v,w)$. Por ello los conjuntos $E_i-t_i\det(v,w)$ son disjuntos en esa recta. La cota es $1/\delta$ incluso si la recta pasa por el origen. Las $q$ paralelas en una dirección dan $r\le q/\delta$.

**Energía.** Tomo el producto escalar conjugado en la primera variable y las medidas uniformes de probabilidad. El carácter de la segunda función en la correlación aporta $\chi(\det(z_i,z_j))$, con el signo indicado. El núcleo es hermitiano. La diagonal contribuye a lo sumo $1/r$ y el modo constante al menos $\delta^2$. Dado que la suma de las masas cuadráticas de los coeficientes es a lo sumo uno, para $r$ grande algún carácter no trivial da norma al menos $\delta^2/2$.

Para ese carácter, si $u\ne0$, el funcional $d\mapsto\det(d,u)$ es sobreyectivo sobre el cuerpo. Por tanto el carácter compuesto es no trivial aunque $\chi$ tenga un núcleo grande. La suma sobre $d$ da $\sum |F(d)|^2=q^2/r$. El producto $KK^*$ como matriz ordinaria tiene entradas $F(z_i-z_j)/r$. La traza del cuadrado $\operatorname{tr}((KK^*)^2)$ está acotada superiormente por
$$
 r^{-2}\sqrt{\sum_d r_A(d)^2}\sqrt{\sum_d|F(d)|^4}
 \ \le\ r^{-2}\sqrt{\sum_d r_A(d)^2}\sqrt{q^2/r}.
$$
Está acotada inferiormente por la cuarta potencia de la norma. Al elevar al cuadrado resulta $\sum r_A^2\ge(\delta^2/2)^8r^5/q^2$. La pérdida es de orden constante frente a $r^3$ porque $r\ge c q$.

**Teoremas de estructura.** Verifiqué la versión de Balog–Szemerédi–Gowers necesaria en [Tao, arXiv:math/0601431v3](https://arxiv.org/abs/math/0601431v3), ejemplo 2.3, observación 4.2 y teorema 5.4 de (i) a (iv). Para $A,A$ en el grupo aditivo finito y medida de conteo, la energía de las sumas coincide con la de las diferencias por intercambio de dos índices. Un trasladado de un grupo aproximado $H$ de tamaño $O_{\delta,c}(r)$ contiene una parte $A'$ de tamaño $\gg_{\delta,c} r$. Puesto que $H+H$ está cubierto por un número acotado de trasladados de $H$, se deduce $|A'+A'|=O_{\delta,c}(|A'|)$. Esta forma permite aplicar [Green y Ruzsa, arXiv:math/0505198v2](https://arxiv.org/abs/math/0505198v2), definición de progresión en clase lateral de la página 1 y teorema 1.1. La progresión es propia, la suma con el subgrupo es directa, el rango está acotado y la densidad de $A'$ está acotada inferiormente por $\rho>0$. No se necesita un teorema uniforme de torsión acotada cuando $p$ crece.

Si $p\to\infty$ y el subgrupo es no trivial, promediar en las clases de una dirección de orden $p$ da una recta con al menos $\rho p$ puntos de $A'$. Si es trivial, el tamaño creciente y el rango acotado fuerzan que la mayor longitud tienda a infinito. Cada fibra en esa dirección está en una recta, y la inyectividad de la parametrización garantiza que los puntos contados son distintos. Ambos casos contradicen la cota en rectas. Si las dos posibilidades se alternan basta pasar a una subsucesión.

**Característica fija.** Cualquier sucesión de características tiene una subsucesión constante o una que tiende a infinito. En el caso constante, añadir los $d$ generadores de la progresión al subgrupo aumenta su tamaño por un factor a lo sumo $p^d$. La clase $a+W$ resultante tiene tamaño comparable con $q=p^m$ y la densidad en ella es al menos $\rho'>0$. Si $L$ es una recta vectorial, promediar en las clases de $W\cap L$ da $|W\cap L|\le1/(\delta\rho')$. Para cada $w\ne0$ de $W$ el núcleo de $\det(w,\cdot)$ en $W$ es $W\cap \mathbb F_q w$. Como $\dim_{\mathbb F_p} W=m+O(1)$, todas las imágenes tienen codimensión a lo sumo un mismo entero $b$.

Para un umbral de rango fijo $M$, $b+1$ funcionales independientes de rango a lo sumo $M$ dejarían una intersección de radicales de codimensión a lo sumo $(b+1)M$. Para $m$ grande existiría un vector común no nulo, en contradicción con la cota de codimensión de su imagen. El máximo $j$ de la nota se toma considerando **todos** los umbrales fijos y las subsucesiones infinitas. Una vez elegida una familia testigo para $j$, si el rango mínimo fuera de su espacio $E$ no tendiese a infinito, algún umbral fijo mayor serviría en una subsucesión para $j+1$. Esto también cubre $j=0$. En la intersección $W_0$ de los radicales se anulan las formas de $E$. En las otras se pierde a lo sumo el doble de la codimensión, por suprimir filas y columnas en una base adaptada.

Al trasladar $t+u$ a $u$, la corrección del dominio es $-\det(t,u)$, pues
$$
 \det(t+u,t+v)=\det(u,v)+\det(t,v)-\det(t,u).
$$
Basta una clase con densidad $\rho'$ o mayor. Las frecuencias de $E$ aportan módulos al cuadrado, incluido el aporte trivial $\ge\delta^2$. Para cada una de las otras, el producto del operador de fases con su adjunto en todo $W_0$ es $p^{-r_0}$ veces la proyección sobre las funciones constantes en clases del radical. La compresión al subconjunto de filas no aumenta la norma antes de renormalizar, y renormalizar cuesta a lo sumo $(\rho')^{-1}$. La cota de norma es $o(1)$ uniforme. Parseval permite sumar las contribuciones sin multiplicar el error por el número de frecuencias. Quedan al menos $\rho'|W_0|\to\infty$ filas. Sólo su diagonal podría contribuir y su peso tiende a cero, lo que da la contradicción.


## Comprobación de las incidencias

Sea $G=\mathrm{PGL}_2(q)$ y $S=\mathrm{PSL}_2(q)$. Escribo $H=\mathrm{PGL}_2(s)$ para un subcampo propio cuando se usa ese espacio. Las leyes sobre filas pueden tener pesos desiguales e imágenes repetidas. La aleatoriedad privada se puede fijar mediante una tabla por lado, independiente de los dos sorteos de fila. Incluso cuando los dos índices sorteados coinciden, las tablas de ambos lados se eligen independientemente.

**Extracción.** Si la probabilidad es $\ge\delta$, la prueba por inducción en la dimensión de los vectores asociados a las columnas funciona también con pesos. Descartar las filas que aceptan todo cuesta menos de $\delta/4$ salvo terminación. Las columnas con masa aceptante restante menor de $\delta/4$ cuestan a lo sumo otro $\delta/4$. Una fila que no acepta todo debe entonces aceptar columnas conservadas de masa al menos $\delta/2$. Esas columnas tienen dimensión estrictamente menor dentro de la envolvente actual. Se vuelve a la ley original de filas y se condicionan las columnas elegidas, con densidad al menos $\delta/4$. El coste de repetir está acotado en función de la dimensión y de la densidad inicial.

En la recta la proporcionalidad de dos vectores no nulos se expresa por un determinante. Para $G/H$, si $F$ eleva a la potencia $s$, el cambio $gH\mapsto g F(g)^{-1}$ es inyectivo. La igualdad de dos imágenes equivale a que el cociente de los representantes esté fijo por $F$ en $G$. Normalizar una entrada no nula a uno identifica los puntos fijos con $H$. La acción $Z\mapsto PZF(P)^{-1}$ es lineal en $Z$ y proyectivizar elimina los escalares. Para cada fila fija $i$ los menores son ecuaciones lineales sobre $x_j\otimes T(P_j)$, de dimensión a lo sumo $4^3$. Esto evita hacer una unión sobre el número de valores de las etiquetas.

En el rectángulo, $x_j=P_{i_0}^{-1}P_jP_{j_0}^{-1}z$ e $y_i=P_{j_0}^{-1}P_iP_{i_0}^{-1}z$. Así la relación es $ghz=hgz$ para $g=P_iP_{i_0}^{-1}, h=P_jP_{j_0}^{-1}$. Las clases derechas también son clases izquierdas de conjugados, y los sucesos de condicionamiento tienen masa acotada inferiormente. Se preservan ambas cotas. Esto sigue siendo cierto al conjugar por $G$ porque $S$ es normal en $G$.

**Recta.** No hay punto fijo común de las unipotentes superiores e inferiores, ni siquiera sobre la clausura algebraica. La máxima masa de una imagen puntual es pues $o(1)$ uniformemente en el punto. Se puede evitar un número acotado de imágenes al elegir las tres proyectividades. Si $g_1$ mueve $z$ y fija $w$, las condiciones sobre $w,g_2w,g_3w$ aseguran que el denominador de la razón doble en $w$ sea no nulo, mientras que el numerador se anula. En $z$ los cuatro puntos son distintos. La igualdad de la razón con su valor en $z$ da tras multiplicar en cruz una ecuación homogénea no nula de grado cuatro. En $hz$ los cuatro puntos son las imágenes por $h$ de los de $z$, de modo que no se ha supuesto la validez de una división por cero. La unión de cuatro imágenes tiene masa $o(1)$, imposible. Para pares no ordenados basta probar las dos imágenes posibles de un extremo elegido.

**Subcampo.** Pongo $z=H$ por conjugación. Para $g\notin H$ y todo $h$ del otro lado, la matriz del cálculo es $D=g^{-1}h^{-1}gh$ sobre $\mathbb F_q$, de determinante uno. Su clase pertenece a $H$. En $D=\lambda B$, con $B$ sobre $\mathbb F_s$, se cumple $\lambda^2\in\mathbb F_s^\times$. La cantidad relevante es el número de clases de $\lambda$ módulo $\mathbb F_s^\times$, a lo sumo dos por la ciclicidad del cociente. Para cada clase, la ecuación de traza de $gB$ tiene rango sobre $\mathbb F_s$ igual a la dimensión generada por las entradas de $g$. Es al menos dos. La extensión de escala de las direcciones conserva la dimensión y la ecuación de traza. En dimensión dos la restricción del determinante no puede ser el polinomio constante no nulo exigido. Normalizar por un punto invertible a la izquierda daría dos direcciones independientes en un espacio de matrices nilpotentes. Una de ellas puede ponerse en forma $E_{12}$ y $\det(Y+tE_{12})=0$ obliga a $Y_{21}=0$. Con traza y determinante cero también se anulan ambas diagonales. El argumento es polinómico incluso si $s=2$. La cota de ceros se obtiene separando las dos variables y aplicando el límite univariado al coeficiente principal y a las fibras restantes. Resultan a lo sumo $2s$ matrices por clase.

La igualdad de dos valores **matriciales** de $D$ equivale a que $h'h^{-1}$ centralice a $g$ como matriz. Elegir un vector cíclico da el centralizador lineal $\langle I,g\rangle$. Las fibras están pues en rectas proyectivas con dirección y punto determinados por $\langle I,g\rangle h$. Una recta con dos puntos racionales invertibles, trasladada hasta pasar por $I$, tiene su parte invertible en el grupo de unidades de un álgebra de dimensión dos. Su imagen proyectiva tiene tamaño a lo sumo $q+1$ y su intersección con $S$ es propia. Una recta sobre la clausura con menos de dos puntos del soporte ya tiene masa $O(1/q)$. Esto justifica la uniformidad de $o(1)$ para todas las rectas consideradas.

**Cuádrica.** En una de las dos clases para $g_*$ queda al menos media masa de $V$. La dimensión afín de sus conjugados es a lo sumo dos dentro del hiperplano de traza, luego existe una segunda ecuación lineal independiente. Al limpiar el determinante del denominador obtenemos una forma cuadrática no nula. En efecto, sobre la clausura las conjugadas de la matriz no escalar generan afínmente todo el hiperplano de traza. Con dos autovalores la diferencia de los dos órdenes diagonales y los dos cambios triangulares generan las tres direcciones incluso en característica dos. En el caso nilpotente después de restar un escalar, las líneas de múltiplos no nulos de $E_{12},E_{21}$ generan afínmente el cero y las direcciones fuera de la diagonal. La matriz de filas $(1,1),(-1,-1)$ añade la dirección diagonal requerida también en característica dos.

Para cualquier $g\notin H$, las fibras con menos de tres puntos aportan a lo sumo $8s$ puntos. Su masa condicionada es $O(s/q)=o(1)$ porque $s\le\sqrt q$, uniformemente en el subcampo. Tres puntos fuerzan la recta entera en la cuádrica. Si es absolutamente irreducible, el núcleo del polar tiene dimensión vectorial a lo sumo dos. En característica dos el polar es alternante y, si fuese cero, la forma sería cuadrado sobre la clausura. En característica impar, rango a lo sumo uno también implicaría reducibilidad. Los puntos singulares están por tanto en una recta a lo sumo. En un punto liso, una recta contenida debe estar en el plano tangente. La sección de ese plano es una cónica no idénticamente nula, así que admite a lo sumo dos componentes lineales. Fijado $h$ liso, las posibilidades para $g$ quedan en dos rectas trasladadas, de masa $o(1)$. La independencia de los dos lados produce la contradicción.

Si la cuádrica se descompone, una componente plana conserva al menos media masa relativa. Debe contener tres puntos racionales no colineales y con ello ser racional. Repetir allí el argumento de fibras obliga a $gh\in\Pi$ con probabilidad $1-o(1)$. El estabilizador derecho del plano en $S$ es propio. En caso contrario habría una recta invariante en el dual de la suma de dos copias de la representación natural de $\mathrm{SL}_2(q)$, lo que al proyectar a una componente no nula contradice las dos unipotentes. Para $h,h'$ independientes de esa ley, la igualdad de los planos $\Pi h^{-1}$ y $\Pi h'^{-1}$ exigiría $h^{-1}h'$ en dicho estabilizador. Tiene probabilidad $o(1)$. Por Markov se pueden elegir dos planos distintos en los que la masa de $g$ tienda a uno. La intersección sería una recta con masa tendiente a uno, imposible.


## Comprobación del operador

**Inicio.** A longitud dos el producto vale $h^{-1}ah$ con $a=P_{i_0}P_{i_2}^{-1}$ y $h=P_{i_1}$. La igualdad $a=1$ tiene probabilidad a lo sumo $C/q$. Para $a\ne1$, la parte invertible proyectiva de $\langle I,a\rangle$ es un grupo abeliano $T(a)$. Centralizar proyectivamente permite conjugar una matriz a un múltiplo suyo, pero el determinante exige que el múltiplo tenga cuadrado uno. Ese escalar es un homomorfismo del centralizador proyectivo con núcleo $T(a)$, de índice a lo sumo dos.

Si una recta tiene masa $m\ge q^{-1/8}$, dos muestras distintas en ella tienen probabilidad al menos $m^2-(C/q)m\gg q^{-1/4}$. Cada pareja distinta determina una recta. Hay $O(q^{1/4})$ rectas de esa masa, y sus intersecciones por pares tienen masa total $O(q^{-1/2})$. Fuera de las intersecciones, condicionado $h$ sólo hay una posible recta de masa grande por $h$. Al trasladar por $h^{-1}$ da, si existe, un grupo fijo $T$ que debe contener $a$. Condicionar además $P_{i_2}$ exige $P_{i_0}\in (T\cap S)P_{i_2}$, de masa $o(1)$ uniforme. Cada fibra de la conjugación de $a$ consiste en a lo sumo dos clases derechas de $T(a)$. Al descartar las pesadas cada átomo restante tiene masa a lo sumo $2q^{-1/8}\le q^{-1/10}$ para $q$ grande. El descarte es pequeño **en media sobre los extremos**. La cota sobre cada átomo es válida para todos los extremos usando la medida restante sin dividirla por su masa.

**Dos tramos independientes.** En $XbY$ el factor de unión es $b=P_v^{-1}P_u$. Antes de las nuevas exclusiones los dos tramos usan muestras disjuntas. Dados los dos extremos exteriores y $u,v$ las leyes ya restringidas se multiplican, como subprobabilidades. Congelar un producto permite aplicar a la otra ley las cotas precedentes, por invariancia de las familias bajo conjugación.

A un mismo lado, dos clases distintas de subgrupos de la familia son disjuntas o se cortan en una clase de la intersección. Denoto por $m$ el número de clases de masa al menos $t=q^{-\beta/3}$ y por $M$ la integral de su multiplicidad. Como la masa total es a lo sumo uno,
$$
 mt\le M,\qquad M^2\le M+m^2q^{-\beta}
                   \le M+M^2 q^{-\beta}/t^2.
$$
Así $m\le 2/t$ para $q$ grande, incluido el caso vacío. Los solapamientos cuestan $O(q^{-\beta/3})$. Tras quitarlos, $JX$ y $YH$ sólo se etiquetan si son las respectivas clases pesadas únicas. Si $XbY\in gH$, con $J=gHg^{-1}$, se tiene
$$
 X^{-1}JX=bYHY^{-1}b^{-1}.
$$
Es precisamente la coincidencia entre $P_u(YHY^{-1})P_u^{-1}$ y $P_v(X^{-1}JX)P_v^{-1}$. Las elecciones efectivas de $J,H$ se hacen a partir de cada tramo por separado. Su coincidencia, completando etiquetas ausentes arbitrariamente, tiene coste medio $o(1)$ por el lema de incidencias. No hay que sumar este error sobre todas las clases objetivo.

Para el objetivo fijo, si la clase de $Y$ es ligera se fija $X$ y se acota su contribución por $t$. Si la clase de $X$ es ligera se fija $Y$ y aparece una única clase derecha de $J$ para $X$. Se puede ignorar la exclusión conjunta al dar estas cotas superiores. Resultan $2t\le q^{-\beta/4}$ para cada par de extremos, sin presuponer independencia después del descarte conjunto.

**Familias y exponentes.**

1. Dos $T(a)$ distintos tienen intersección trivial al estar en rectas distintas por la identidad. Toda matriz no escalar del álgebra comparte el punto o par de puntos propios de $a$ sobre la clausura. Esa etiqueta es equivariante. Si los tipos difieren, no puede haber igualdad de subgrupos conjugados. Para cada tipo se pueden completar las otras etiquetas al invocar el lema. De los átomos con exponente $1/10$ en longitud dos se pasa a $1/40$ para esta familia en longitud cinco.
2. Dos estabilizadores de puntos racionales distintos se cortan en un toro escindido de la primera familia. Cada estabilizador tiene un único punto fijo común. Se obtiene $1/160$ para ellos en longitud once, conservando el exponente $1/40$ para los $T(a)$.
3. Para $q=s^k$, $2\le k\le60$, el conjugado por $g$ del grupo de subcampo es el grupo fijo de $x\mapsto z_gF(x)z_g^{-1}$ con $z_g=gF(g)^{-1}$. Si $x$ pertenece también al conjugado por $g'$, centraliza $z_{g'}z_g^{-1}$. Para grupos distintos esa razón no es la identidad, y bastan dos clases de un $T(a)$. Además el centralizador de todo el grupo de subcampo es trivial para $s>2$, pues conmutar con todas sus traslaciones fuerza una traslación y con una dilatación no trivial fuerza la identidad. Si los grupos coinciden, la razón es por tanto la identidad y $gH=g'H$. Esto permite parametrizar por las etiquetas del lema sin perder un normalizador adicional. Para los grados acotados $s$ tiende a infinito. El caso $s=2$ de algunos ensayos pequeños también tiene centralizador trivial por las dos traslaciones opuestas en coordenadas que intercambian cero e infinito.
4. Podemos usar $2q^{-1/40}\le q^{-1/80}$ en el paso de intersecciones y procesar simultáneamente las familias de los distintos grados, a lo sumo 59. A longitud 23 resulta el exponente $1/320$. Para $k>60$ basta la cota de átomos, puesto que $q^{3/k-1/10}\le q^{-1/20}$.

Un grupo diédrico de la lista de Dickson tiene una parte cíclica de índice dos. En los órdenes grandes su generador tiene orden primo con la característica y mayor que dos, y determina un par de puntos propios. El grupo queda cubierto por dos clases del correspondiente $T(a)$. Los grupos excepcionales tienen a lo sumo 60 átomos. Con la aclaración sobre las inclusiones de subcampo, **se puede tomar $\gamma=1/320$** para todas las clases de subgrupos propios de $S$ en la ley restante para $q$ suficientemente grande. Es un exponente para esa ley. No proporciona una tasa absoluta para la probabilidad descartada en la hipótesis cualitativa.

**Paso al grupo especial.** Un subgrupo propio de $L=\mathrm{SL}_2(q)$ que proyectase sobre $S$ tendría índice dos, por el tamaño del centro. Para $q>3$ el grupo está generado por unipotentes superiores e inferiores y cada una es un conmutador con una diagonal de parámetro $t$ con $t^2\ne1$. Por tanto no hay cociente de orden dos. Los productos efectivos en $L$ heredan todas las cotas de clases. Una irreducible no trivial contiene un carácter no trivial de las unipotentes superiores porque sus conjugados generan $L$. La órbita bajo multiplicación por cuadrados tiene al menos $(q-1)/2$ elementos, ya que multiplicar por $a-1$ es biyectivo si $a\ne1$. Se obtiene esta cota inferior de dimensión incluso si la representación no desciende a $S$.


### Estimación de Fourier con pesos

Si no hubiera ningún $c(\gamma)>0$ en (3), al elegir sucesivamente exponentes $1/n$ y tamaños crecientes habría normas $q^{-o(1)}$. La masa total de $\xi$ es al menos la norma. Al dividir por esta masa obtenemos $\sigma$ con cota $q^{-\gamma+o(1)}$, heredada por $\nu$, ley de $x^{-1}y$, fijando $x$. El operador $T$ construido con $\sigma$ tiene $\lambda=\|T\|=q^{-o(1)}$ y $\lambda\le1$. Para un vector singular derecho unitario $v$ y $f(g)=\langle v,\rho(g)v\rangle$,
$$
 \lambda^2 f(g)
 =\mathbb E_{x,y\sim\sigma}\overline{b(x)} b(y) f(gx^{-1}y).
$$
Tomar módulos da la desigualdad de la nota, sin positividad de los pesos. La ortogonalidad de Schur da $\sum_g|f(g)|^2=|L|/\dim\rho=O(q^2)$.

La recurrencia de los umbrales cumple $\alpha_j=2(\lambda^2/4)^{2^j}$. Puesto que $\log(4/\lambda^2)=o(\log q)$ se puede escoger $\ell\to\infty$ con $2^\ell\log(4/\lambda^2)=o(\log q)$. Algún cociente entre tamaños consecutivos es a lo sumo $q^{3/\ell}$. Para ese $j$, $1\in D=D_j$, $|D|\le q^{2+o(1)}$ por Schur y $|D'|=|D_{j+1}|\le q^{o(1)}|D|$. Alinear por fases las proyecciones sobre $v$ da $\mathbb E_{a,b\in D}|f(a^{-1}b)|\ge\alpha_j^2$. Al estar el módulo entre cero y uno, una proporción al menos $\alpha_j^2/2$ supera o iguala $\alpha_j^2/2$. Igualmente, para cada $a\in D$,
$\mathbb E_\nu |f(ah)|\ge\lambda^2\alpha_j\ge\alpha_j^2$, con la misma cota para $\Pr(ah\in D')$.

**Tao.** Apliqué el [teorema 5.4](https://arxiv.org/abs/math/0601431v3) de (ii) a (iv) en el grupo discreto $L$ con medida de conteo, a $D^{-1},D$. Las parejas de producto en $D'$ forman un abierto de tamaño al menos $\alpha_{j+1}|D|^2$. Su imagen tiene tamaño $\le |D'|$. Sirve
$$
 K=\max(2,\alpha_{j+1}^{-1}, |D'|/|D|)=q^{o(1)}.
$$
Las potencias implícitas son absolutas según el convenio al final del apartado 2. El segundo conjunto se captura por la derecha en $H y$, que se reescribe $y(y^{-1}Hy)$. Se conserva simetría por conjugación. La definición 3.8 de Tao no exige la identidad en $H$. Añadirla a $H$ y al conjunto de traslaciones $X$ conserva el recubrimiento porque $(H\cup\{1\})^2\subseteq H^2\cup H\cup\{1\}$. Se obtiene un conjunto $B$ con identidad, tamaño $\le q^{o(1)}|D|$ y recubrimiento por un conjunto simétrico de tamaño $q^{o(1)}$. Es exactamente lo necesario para la definición 1.1 de la referencia siguiente.

Para $D_*=D\cap zB$ de tamaño al menos $q^{-o(1)}|D|$, la media de $|D_*h\cap D'|$ es al menos $\alpha_{j+1}|D_*|$. El segundo momento sobre $D'$ de las probabilidades de pertenencia a $D_*h$ da por Cauchy–Schwarz
$$
 \mathbb E_{h,h'}|D_*h\cap D_*h'\cap D'|
 \ \ge\ \alpha_{j+1}^2 |D_*|^2 / |D'|\ \ge\ q^{-o(1)}|D|.
$$
Cada intersección tiene tamaño a lo sumo $|D|$. Si $z b h=z b'h'$, entonces $hh'^{-1}=b^{-1}b'\in B^2$. Algún trasladado derecho $B^2 h'$ tiene por tanto masa $q^{-o(1)}$ o mayor para $\nu$. Si $B$ generase un subgrupo propio, habría una clase lateral con esa masa. La cota de átomos exige además $|B|\ge q^{\gamma-o(1)}$ por el recubrimiento de $B^2$.

**Breuillard, Green y Tao.** Comprobé las definiciones 1.1, 1.2 y el [teorema 2.3 de arXiv:1005.1881v1](https://arxiv.org/abs/1005.1881v1). Vale sobre todo cuerpo finito y la observación inmediata incluye expresamente $\mathrm{SL}_d$ a dimensión fija. Se exige generación de todo el grupo de puntos racionales, ya verificada para $B$. Si el control es por la identidad, $|B|\le q^{o(1)}$ por el recubrimiento. Si es por $L$, $|L|\le q^{o(1)}|B|$, luego $|B|\ge q^{3-o(1)}$. La primera opción contradice la cota inferior por los átomos. La segunda contradice $|B|\le q^{2+o(1)}$.

**Vuelta al operador.** La posición $(i_0,i_{23})$ de $K^{23}$ promedia los productos en el orden de los factores de la nota. En las trayectorias conservadas se condiciona el producto de pesos al elemento de $L$ y se mantiene la subprobabilidad original. En las descartadas la norma está acotada por la masa condicional $e$. Para funciones unitarias en $L^2$ de filas el error queda acotado por $(\mathbb E e^2)^{1/2}\le(\mathbb E e)^{1/2}=o(1)$ porque los extremos se sortean independientemente. No aparece factor de dimensión. Por hermiticidad de $w$ y unitariedad, $K$ es autoadjunto y $\|K\|^{23}=\|K^{23}\|$. Esto prueba la uniformidad requerida.


## Comprobación del teorema conjunto

Una traslación común a la izquierda preserva la disjunción. En $\mathrm{GL}_2(q)$ una clase de determinantes módulo cuadrados retiene al menos media lista. Tras la traslación adecuada los determinantes son cuadrados. Con $P_i=c_i A_i$, $D_i=c_i D'_i$, la intersección se obtiene aplicando $c_ic_j$ a la intersección para las $A_i,D'_i$. La centralidad es suficiente incluso en una acción no fiel. Para una acción proyectiva se usa la acción inducida por el cociente, y para una acción especial se parte directamente de ese grupo. Si varias imágenes proyectivas coinciden, los signos de sus levantamientos se absorben del mismo modo antes de deducir disjunción entre los dominios. Quedan al menos $c'q$ filas distintas proyectivamente.

En el estabilizador de un punto racional se puede conjugar a forma triangular y precomponer la acción. Con $A_i=n_{b_i}d_i$ y $D_i=d_i E_i$, aplicar $(A_i d_j)^{-1}$ a ambos lados da
$$
 (A_i d_j)^{-1} A_jd_i=d_j^{-1}d_i^{-1}n_{b_j-b_i}d_jd_i
              =n_{(b_j-b_i)/(a_i a_j)}.
$$
Al ponderar por tamaños de las órbitas de los $n_b$, alguna tiene media de densidades $\ge\delta$. El mapa $x\mapsto n_x\omega$ entre el cuerpo y esa órbita tiene fibras de igual tamaño por ser clases del estabilizador. Entrelaza las traslaciones y la acción, incluso si toda la órbita consta de un solo punto. En la imagen inversa al menos una fracción $\delta/2$ de las filas tiene densidad $\ge\delta/2$ y se aplica la versión afín con posibles repeticiones.

Si la medida proyectada escapa de todas las clases, tiene ya la cota de átomos. Con $f_i=1_{D_i}$, la expresión $f_i(x) f_j(A_i^{-1}A_j x)$ exige $A_jx\in A_jD_i\cap A_iD_j$. Su media es a lo sumo $1/r$. En las funciones invariantes la forma da la norma al cuadrado de la media de las proyecciones, al menos $\delta^2$ por la función constante unitaria. El complemento es suma ortogonal de irreducibles no triviales. La norma sobre la suma se acota por el máximo de las normas y la suma de las masas cuadráticas de $f$ es a lo sumo uno. Así la forma total es $\ge\delta^2-o(1)$.

Si la masa máxima en clases no tiende a cero, en una subsucesión una clase conserva una fracción fija. Trasladar por el inverso de una de sus filas sitúa todas en el subgrupo. Se puede pasar a una de las cuatro alternativas de la lista en otra subsucesión. El caso puntual ya está probado. En el diédrico se retiene una clase de la parte cíclica, de índice dos. Tras otra traslación, cada levantamiento es múltiplo escalar de una potencia de una misma matriz. Las filas conmutan y aplicar $(A_iA_j)^{-1}$ muestra que $A_i^{-1}D_i$ son disjuntos por parejas. Caben como máximo $1/\delta$. Las excepciones de tamaño a lo sumo 60 tampoco admiten tantas imágenes distintas.

Para $q=s^k$, el subgrupo de subcampo tiene tamaño menor que $s^3$. Si $k\ge4$, $s^3/q\le q^{-1/4}$, contradiciendo el número de filas. Queda $k=2$ o $3$ y $s\to\infty$. Conjugamos por un levantamiento lineal, que induce un automorfismo de $\mathrm{SL}_2(q)$ aunque su determinante no sea uno. Escoger una clase de $\mathrm{PSL}_2(s)$ y trasladar por el inverso de una fila retenida deja imágenes en ese grupo. Sus levantamientos especiales están en $\mathrm{SL}_2(s)$, pues los posibles signos pertenecen al subcampo. Permanecen $\gg s^2$ imágenes distintas. Una segunda aplicación de la disyuntiva sobre $\mathbb F_s$ sólo admite escape o concentración en un estabilizador de punto. Las otras tres familias tienen tamaños $O(s),O(1),O(s^{3/2})$. Ambos casos restantes ya se excluyeron. No se pierde una constante un número creciente de veces.

## Controles de los límites de las hipótesis

* Generar $S$ y satisfacer la cota de átomos no implica el lema de incidencias. Tómense todas las $q$ traslaciones superiores y una matriz que intercambia cero e infinito, por ejemplo de filas $(0,-1),(1,0)$. Generan $S$ porque también producen las unipotentes inferiores por conjugación. Con ley uniforme y etiquetas constantes $\infty$ la probabilidad es al menos $(q/(q+1))^2$. La concentración en el estabilizador de $\infty$ es precisamente la hipótesis que falla.
* Con sólo las traslaciones, el operador de peso uno tiene norma uno en la representación de suma cero sobre la recta proyectiva. El indicador centrado de $\infty$ es fijo por todas ellas y se puede usar en todas las filas. Esta representación es irreducible porque la acción es doblemente transitiva y el conmutante de las matrices de permutación tiene dimensión dos, una dimensión ocupada por la representación trivial.
* Eliminar los signos centrales sin cambiar dominios ya falla en característica impar con dos filas $I,-I$ actuando en los vectores y dominios iguales a un mismo vector no nulo tomado como conjunto unitario. Las imágenes iniciales son disjuntas, pero las dos filas idénticas obtenidas al olvidar los signos producirían una coincidencia. El ajuste de los dominios de la prueba es esencial.


## Comprobaciones finitas independientes

Usé CPython 3.12.14 y sólo la biblioteca estándar. El [programa](linear-check.py) no recibe entradas ni utiliza aleatoriedad. Construye los cuerpos mediante polinomios explícitos y comprueba la existencia de inversos. Para $\mathrm{PGL}_2$ compara todos los productos matriciales normalizados con los obtenidos por composición de las permutaciones de la recta. Los histogramas de fases se calculan con enteros, y las potencias con pesos complejos usan pares de enteros. Desde la raíz del proyecto reproduje la [salida](../outputs/linear-review.txt) con igualdad byte a byte.

```bash
python3 -B review/linear-check.py > outputs/linear-review.txt
PYTHONHASHSEED=123 python3 -B review/linear-check.py | cmp - outputs/linear-review.txt
```

### Búsqueda de contraejemplos

Para las acciones de la tabla busqué el máximo número de filas con $|D_i|\ge t$. Basta considerar tamaño exactamente $t$ por recorte. Cada vértice del grafo de la búsqueda es una pareja de permutación y dominio. Hay arista si se cumple la disjunción. La misma permutación puede aparecer con varios dominios y una pareja idéntica no se puede repetir porque $t>0$. El máximo es el tamaño de una camarilla máxima. La búsqueda fija la primera permutación como identidad por traslación común a la izquierda y considera un representante por órbita de su dominio, conjugando las permutaciones y transportando los dominios. Al ramificar, cada color de un coloreo propio voraz de los candidatos puede contribuir a lo sumo un vértice al resto de la camarilla. Recorrer en orden inverso de colores permite podar por el número de colores del prefijo todavía disponible. El programa comprueba cada testigo final mediante las imágenes directas. En la salida sus índices empiezan en cero, con permutaciones en el orden de enumeración del programa y dominios en el de las combinaciones lexicográficas.

| Acción | $q$ | Estados | $t$ | Máximo |
|---|---:|---:|---:|---:|
| Afín | 3 | 3 | 1 | 6 |
| Afín | 4 | 4 | 2 | 6 |
| Afín | 5 | 5 | 2 | 5 |
| Afín | 7 | 7 | 3 | 7 |
| Afín | 8 | 8 | 4 | 8 |
| Afín | 9 | 9 | 4 | 3 |
| $\mathrm{PSL}_2$ en la recta | 4 | 5 | 2 | 7 |
| $\mathrm{PSL}_2$ en la recta | 5 | 6 | 3 | 2 |
| $\mathrm{PSL}_2$ en la recta | 7 | 8 | 4 | 6 |

**Observación auxiliar del revisor, fuera del arbitraje de las notas.** Los máximos de los ensayos afines con $q=4,8$ tienen una explicación de rango. Si $q=2^m$ y la condición es $|D_i|\ge q/2$, el máximo es $2m+2$ para $m\ge2$. Tras recortar y aplicar el cambio afín, se puede trasladar $z_1$ al origen y compensar los dominios como en la nota. Todas las filas restantes tienen como dominio el mismo conjunto $B$, complemento del primero. Cada determinante entre dos de estas filas traslada $B$ a su complemento. Para $r\ge3$ dichos determinantes están en una misma clase no trivial módulo el estabilizador aditivo de $B$, por lo que existe un funcional binario $\ell$ que vale uno en toda la clase. La matriz de $\ell(\det)$ en las $r-1$ filas es $J+I$ en característica dos. Tiene núcleo de dimensión a lo sumo uno y rango a lo sumo $2m$, de donde $r\le2m+2$. Para $r\le2$ la cota es inmediata.

En sentido inverso fijemos cualquier $\ell$ no nulo. La forma $\ell(\det)$ en $\mathbb F_q^2$ es alternante no degenerada sobre $\mathbb F_2$ por sobreyectividad de cada contracción no nula del determinante. La matriz $J+I$ de orden $2m$ también es alternante no degenerada. En efecto todo vector del núcleo es constante y la suma de sus entradas es cero. Por la existencia de bases simplécticas elegimos una base con esa matriz. Añadimos la suma de sus vectores y el origen. Entre cualesquiera dos puntos distintos no nulos el valor de la forma es uno, pues la suma de $2m-1$ unos es uno. Sirven $B=\ker\ell$ en los puntos no nulos y su complemento en el origen. Si $m\ge4$, $2m+2<q$, de modo que alguna traslación evita todas las primeras coordenadas nulas. Se corrigen los dominios por el cambio inverso y se recuperan aplicaciones afines válidas. Para $m=2,3$ la cota inferior está dada por los testigos de la tabla, con la misma corrección de coordenadas ya verificada. Esta observación trata únicamente el umbral exacto de la mitad.


### Identidades comprobadas y controles negativos

1. **Afines.** Para los seis primeros campos de la tabla ensayé 10 664 pares triangulares y 719 672 cuádruplas de dos aplicaciones afines y dos elementos del cuerpo. Invertir el signo del determinante dio 107 456 desacuerdos. También comprobé en las gráficas $W=\{(x,x^p)\}$ los tamaños de las intersecciones con rectas por el origen en direcciones de $W$, las imágenes del determinante, el rango sobre el cuerpo primo, el efecto de restringir una coordenada y el producto con el adjunto. Usé $q=4,8,9,16,27,64,81$. En los cinco tamaños hasta 27 calculé además los cruces con dominios de prueba, las sumas por caracteres, la energía y el cuarto momento sobre $W\setminus\{0\}$. Los dominios de prueba pueden tener cruces.
2. **Rectángulos.** Para $z=\infty$ o $z=H$ formé todas las vecindades de la relación simétrica $ghz=hgz$ sobre $S$. Enumeré todas las intersecciones de vecindades incluyendo la intersección sin restricciones, que da el universo. Para cada lado cerrado $V$, el otro es la intersección de las vecindades de $V$. La operación inversa recupera $V$. Así se enumeran los rectángulos maximales por inclusión con lados ordenados. En la salida cada terna da el número de rectángulos, el máximo del menor tamaño de los lados y ese máximo imponiendo que ambos lados generen $S$. El cálculo incluye 501 558 rectángulos de la recta racional en los cinco campos $q=4,5,7,8,9$, y 32 221 de subcampo para $q=4,8,9$. En 882 cuartetos con punto fijo elegido racional se comprobó la razón doble y el límite de cuatro raíces. Dos cuartetos sobre $\mathbb F_8$ dieron cuatro raíces de la ecuación obtenida al multiplicar en cruz.
3. **Subcampos.** Verifiqué la parametrización por Frobenius, su equivariancia, las intersecciones de conjugados y las fibras de los conmutadores en 16 116 incidencias con $g\in S\setminus H,h\in S$ en los tres campos. En $q=9$ aparecieron dos clases de escalares y hasta diez matrices para un mismo $g$, dentro de la cota $4s=12$. En 96 fibras proyectivas aparecieron **ambos signos** de la matriz. Para un representante por órbita de $g$ bajo conjugación por $H$ y cada clase de escalares reconstruí una ecuación lineal adicional y la cuádrica asociada. Comprobé que no se anulasen todos sus coeficientes. Para cada $h$ de esa clase conté las rectas de la sección tangente en los puntos lisos, registrando aparte los singulares. Los resultados fueron dos rectas o el plano entero. La prueba general permite también cero y una.
4. **Caminos.** Con $q=4$ usé seis filas de pesos proporcionales a $(2,1,1,1,1,1)$. Se propagaron numeradores de subprobabilidades para cada par de extremos, sin renormalizar, hasta longitud 23. Para activar los distintos descartes en este campo pequeño elegí umbrales de prueba $1/2,4/9,1/11,1/180$. Comprobé la identidad de etiquetas, la contabilidad de descartes en las dos etapas de cada unión, la cota $2t$ y la persistencia de los máximos anteriores. Tanto los solapamientos como la igualdad de etiquetas tuvieron masa positiva en cada unión. Estos umbrales ensayan la mecánica del paso y no miden una tasa asintótica.
5. **Pesos.** En el subespacio de suma cero de la recta racional tomé el vector centrado en infinito. Su coeficiente de matriz normalizado es $1$ en el estabilizador y $-1/q$ fuera. Las masas sin normalizar fueron $k$ en el estabilizador y uno fuera, con $k=q,q^3$, y el peso fue el signo del coeficiente. Se comprobó la identidad de Schur, el valor singular $(k+1)/(k+q)$ en suma cero y las dos desigualdades de umbrales. Un primer control mío omitía en la matriz completa el sumando de las constantes, cuyo valor propio es $(k-q)/(k+q)$. Corregí ese control y repetí la ejecución. La prueba examinada ya separaba los invariantes. Con $q=5$ comparé también cinco aplicaciones del operador sobre vectores de $\mathbb F_5^2$ con la enumeración de los 15 625 caminos, incluyendo las matrices $I,-I$ y pesos hermitianos entre las raíces cuartas de la unidad. Las 125 entradas coincidieron. Invertir el orden de los factores produjo 120 diferencias. Sustituir cada producto por un representante elegido entre sus dos signos produjo 120 diferencias.

Estas pruebas finitas buscan errores de cálculo, convenciones y extrapolaciones indebidas. El paso al límite depende de los argumentos anteriores.

## Versiones y huellas SHA-256

Se conservó una copia de entrada únicamente de la nota que cambió. Las demás notas coinciden con la entrada. Los textos externos son copias locales de consulta de las versiones enlazadas.

```text
c2096ac192f85fac48b581e8a7552ce42a23b586920b43c5e041053f65b9357d  notes/projective-incidence.md
e867b1c10911c69b8c18b88a5f5743ebbdf7ec981c73c382850958ccb145da92  review/versions/projective-operator-input.md
cce8dc5c406df5baa2ab297e05ec4db11ac1d20c87b7f73dd0337753d044617f  notes/projective-operator.md
d912fe765b8b43bbfc825f1607c1e44d17897af7a6ba86faf2db0e390c9a4eef  notes/linear-two.md
5f23916c851dad3e0c2d08532785afa26a7c4353d725d7105d0c3517fd70fb75  team/810/construccion/area_afin.md
bfda031778a114db95ce0de09070a8f42a04e59a8764a9bca9c03b3970061134  review/linear-check.py
6119f41481f429adfd82e35bff5a8cba58306645bb6a8f76bc095a56c19728a0  outputs/linear-review.txt
68bba66b16463d40229fcde860bfbff6a968fd13a3eb7b6b7bf873d54d0cb02f  sources/ErdosProblems/810.lean
d7891087abd0d0f1ba108022c5970a967fd98440ce9bc8d437d673243e8cb4e2  team/810/obstruccion/sources/0601431.txt
d7b8e7a28c0f0624f033a0b64e7f03b2952a77b408d5aa41b862d345b6e749fc  sources/math/0703685.txt
278a932ba956767fd96bd86bf31cfb97c356a028a7c21b48e08d204e5315d366  sources/1005.1881.txt
30fac8b84cf9b816b867db02eb9ba2d5a3f58db156baf6340fd368bc5fe0c16a  sources/math/0505198.txt
```
