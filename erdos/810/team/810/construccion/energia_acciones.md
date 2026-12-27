# Dos acciones que conmutan y energía multiplicativa

27-XII-2026. Argumento candidato para extender la [energía de las transversales](energia_transversales.md). El antecedente para grupos binarios y la idea de obtener ambos cruces por Hales–Jewett son de [Xiuzhi Yang](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md). Aquí se usa una acción de producto directo y se controlan las posibles elecciones de representantes en las órbitas de un subgrupo abeliano o de una progresión cíclica.

## Enunciado

Sean F y H dos grupos finitos y sea Ω un conjunto de tamaño N con una acción izquierda de F×H. Fijemos ω∈Ω y pongamos π(g)=g·ω. Supóngase que Γ⊂F×H se proyecta inyectivamente por π y cumple

    (a,b)≠(a',b') en Γ  ⇒  { π(a,b'), π(a',b) } ⊄ πΓ.           (1)

Para cualquier sucesión con N→∞ se tiene

    max_{ε,δ∈{1,−1}} E(Γ^ε,Γ^δ) = o(N³),

donde E(U,V) cuenta las soluciones u v = u' v' en U×V×U×V y Γ^{-1} denota el conjunto de inversos. Los órdenes de F y H no se suponen comparables con N.

En particular, en el modelo de traslaciones sobre un grupo G cualquiera se toma F=H=G, Ω=G, ω=1, (a,b)·x=a x b^{-1}. Si s=a_s b_s en las coordenadas del [criterio de traslaciones](transversales.md), el conjunto aquí considerado es Γ={(a_s,b_s^{-1}) : s∈S}. El inverso en la segunda coordenada importa para el orden de los factores.

## Reducción a un grupo aproximado

Si alguna de las cuatro energías es ≥κ N³ para κ fijo, entonces κ^{1/3}N≤|Γ|≤N. El [teorema 5.4 de Tao, *Product set estimates for non-commutative groups*](https://arxiv.org/abs/math/0601431), de (i) a (iv), da un K-grupo aproximado L de tamaño comparable con N y un trasladado de L que contiene al menos cN elementos de Γ, con K,c y las comparaciones de tamaños dependientes sólo de κ. Si se obtuvo una intersección grande de Γ^{-1} con un trasladado izquierdo de L en la conclusión para el primer factor, al invertir se obtiene una contención de parte de Γ en un trasladado derecho de L, que se escribe como uno izquierdo del grupo aproximado conjugado. En todos los casos escribamos la contención resultante como Γ₀⊂xL, Γ₀⊂Γ, |Γ₀|≥cN.

La condición (1) se conserva al pasar a un subconjunto y al trasladar por la izquierda todos los elementos, ya que las imágenes por π, incluidos los cruces, cambian por la misma permutación. Así, sustituyendo Γ por x^{-1}Γ₀, podemos suponer Γ⊂L con |Γ|≥cN. Escribamos U=πΓ y g_s el único elemento de Γ con imagen s∈U.

En cada fibra de π hay a lo sumo C elementos de L⁵, para un entero C que sólo depende de κ. En efecto dos elementos de una misma fibra tienen cociente izquierdo en R=L^{10}∩Stab(ω). Las expresiones g r, g∈Γ, r∈R, son todas distintas, pues π(g r)=π(g). Luego |Γ||R|≤|L^{11}|=O_κ(N). Fijado un elemento de la fibra, los demás se obtienen multiplicando por la derecha por elementos de R.

## Dos formas de encontrar traslaciones abelianas

Por el [teorema 2.10 de Breuillard, Green y Tao, *The structure of approximate groups*](https://arxiv.org/abs/1110.5008), L⁴ contiene una nilprogresión por clases laterales de tamaño Ω_κ(N), rango acotado y en forma normal con constante acotada. Esto da, tras pasar a una subsucesión, una de las dos alternativas siguientes.

* Hay un elemento u cuyas potencias u^j con |j|≤M son distintas y pertenecen a L⁴, con M→∞.
* Hay un subgrupo A≤F×H contenido en L⁴ e isomorfo a un espacio vectorial sobre un cuerpo primo fijo, de dimensión que tiende a infinito.

En detalle, en el cociente por el subgrupo finito asociado a la nilprogresión, si algún lado se hace arbitrariamente largo, la propiedad de inyectividad local de la forma normal da directamente la primera alternativa, levantando el generador por la aplicación cociente. Si los lados están acotados, por la cota de volumen de la forma normal el subgrupo finito asociado, contenido en L⁴, tiene orden que tiende a infinito. Por tanto contiene subgrupos abelianos de tamaño no acotado. Para justificar esta última afirmación, si todos los subgrupos abelianos de un grupo finito tuvieran tamaño ≤m, cada primo divisor del orden sería ≤m. En un subgrupo de Sylow P sea B un subgrupo abeliano normal maximal. Entonces C_P(B)=B, pues si C_P(B)/B fuera no trivial contendría un elemento no trivial del centro de P/B por la fórmula de clases para grupos de orden potencia de primo. Al levantar ese elemento y adjuntarlo a B se obtendría un subgrupo abeliano normal mayor. Así |P|≤|B|·|Aut B|≤m·m!, lo que acota el orden del grupo finito. Finalmente, dentro de un grupo abeliano de tamaño no acotado hay elementos de orden no acotado tras pasar a una subsucesión, o bien el exponente está acotado y por la descomposición en factores cíclicos hay subgrupos elementales de rango no acotado para algún primo fijo. Esto da las dos alternativas indicadas.

## Elección de representantes coherentes

Fijemos d tal que Hales–Jewett de densidad con cuatro letras y densidad c/(6C) dé una recta en palabras de longitud d. En ambas alternativas encontraremos d elementos h_i que conmutan y U'⊂U, |U'|≥cN/(6C), con la propiedad siguiente para cada I⊂{1,…,d} no vacío y h=∏_{i∈I}h_i.

    s∈U' ⇒ h·s≠s.  Si además t=h·s∈U', entonces g_t=h g_s.          (2)

**Progresión cíclica.** Tomar h_i=u para todo i. Ningún punto s∈U tiene período ≤4d bajo u para N grande. De lo contrario las potencias de u de exponentes 0,p,2p,…,Cp para tal período p darían C+1 elementos distintos de L⁵ sobre s al multiplicar por g_s, una contradicción. En cada órbita que corta U dividir el ciclo en segmentos consecutivos de longitudes entre d y 2d, por ejemplo formando segmentos de d y adjuntando el resto al último. Colorear el ciclo de segmentos con a lo sumo tres colores, de forma que adyacentes tengan colores distintos. Retener en cada órbita una clase con al menos un tercio de sus puntos de U. Así dos puntos retenidos separados por j pasos hacia delante, 1≤j≤d, están en un mismo segmento.

En cada segmento retenido de origen s₀, para cada s=u^i·s₀ que pertenece a U, etiquetar s por u^{-i}g_s. Todas las etiquetas están en L⁵ sobre s₀, por lo que hay a lo sumo C. Conservar en cada segmento una clase máxima de etiquetas iguales. Se cumple (2) pues los índices i de dos puntos del mismo segmento separados por j pasos difieren en j, y ambas etiquetas son iguales. Se conserva al menos cN/(3C) en total.

**Subgrupo elemental.** Sea A de dimensión m sobre el cuerpo de p elementos. Para s∈U el estabilizador en A tiene a lo sumo C elementos, pues al multiplicar por g_s se obtiene una inyección de dicho estabilizador en la fibra de L⁵ sobre s. Para un subespacio D de dimensión d aleatorio uniforme en A, la probabilidad de que contenga un elemento no trivial de ese estabilizador es a lo sumo C(p^d−1)/(p^m−1). Por tanto podemos elegir D de forma que al menos la mitad de U esté en órbitas libres de D. Tomar h_1,…,h_d una base de D.

En cada órbita libre elegir un origen s₀. Para cada s∈U de la órbita hay un único w∈D con s=w·s₀. Las etiquetas w^{-1}g_s están en L⁵ sobre s₀. Conservar en cada órbita una clase máxima de etiquetas iguales, y descartar las órbitas no libres. Resulta |U'|≥cN/(2C). Como toda suma no vacía de los vectores de la base es no nula y la acción en esas órbitas es libre, se obtiene (2).

## Los dos cruces

Escribir h_i=(u_i,v_i). Como los h_i conmutan en el producto directo, también conmutan entre sí los u_i y, por separado, los v_i. Para w∈Ω uniforme, la densidad media de palabras ((ε_i,δ_i)) en el alfabeto {0,1}² tales que

    (∏_i u_i^{ε_i}, ∏_i v_i^{δ_i})·w ∈ U'

es |U'|/N≥c/(6C), porque cada palabra da una permutación. Para algún w existe una recta combinatoria por [Hales–Jewett de densidad](https://annals.math.princeton.edu/2012/175-3/p06). Si I son las posiciones variables y h=(u,v)=∏_{i∈I}h_i, sus cuatro puntos en U' tienen la forma

    s,   (u,1)·s,   (1,v)·s,   t=h·s.

Por (2), s≠t y g_t=h g_s. Si g_s=(a,b), entonces g_t=(u a,v b), por lo que ambos cruces π(u a,b) y π(a,v b) pertenecen a U'. Esta contradicción prueba la afirmación.

El teorema es sólo una obstrucción de energía. La condición (1) puede estudiarse con |Γ| proporcional a N y energías pequeñas. Esta prueba no resuelve ese régimen ni la cuestión general de 810.
