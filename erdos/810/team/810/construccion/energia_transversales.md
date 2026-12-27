# Energía en el modelo de traslaciones sobre grupos abelianos arbitrarios

27-XII-2026. Argumento candidato para una clase especial de 810. El criterio de los dos cruces y el resultado de energía para grupos binarios son de [Xiuzhi Yang, informe del 25 de diciembre](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md). La idea adicional es separar con caracteres las fibras de las diferencias y usar cubos en un conjunto de suma pequeña. Así puede evitarse el paso por un subgrupo que cubra el conjunto y tratar órdenes y exponentes arbitrarios.

## Enunciado

Sean G un grupo abeliano finito, N=|G| y S⊂G. Elíjanse elementos a_s, b_s con a_s+b_s=s de forma que

    s≠t en S  ⇒  {a_s+b_t, a_t+b_s} ⊄ S.                      (1)

Para Γ={(a_s,b_s) : s∈S} y cualquier sucesión de tales modelos con N→∞ se tiene

    E₊(Γ) = |{(g₁,g₂,g₃,g₄)∈Γ⁴ : g₁+g₂=g₃+g₄}| = o(N³).

La energía coincide con la de la presentación de Yang {(s,a_s)} por el automorfismo (a,b)↦(a+b,a) de G².

## Prueba

Supongamos que en una subsucesión E₊(Γ)≥κN³ para una constante κ>0. Entonces κ^{1/3}N≤|Γ|≤N, pues E₊(Γ)≤|Γ|³. Por Balog–Szemerédi–Gowers hay Γ₀⊂Γ con |Γ₀|≥cN y |Γ₀+Γ₀|≤C|Γ₀| para ciertas constantes positivas dependientes sólo de κ. Por la desigualdad de Plünnecke–Ruzsa,

    |3Γ₀−2Γ₀|≤C⁵|Γ₀|,        |Γ₀−Γ₀|≤C²|Γ₀|.

Sea π(u,v)=u+v. El conjunto K=(2Γ₀−2Γ₀)∩ker π tiene tamaño ≤C⁵. En efecto las sumas γ+k, γ∈Γ₀, k∈K, pertenecen a 3Γ₀−2Γ₀ y son todas distintas porque π es inyectiva en Γ₀.

Para cada k∈K no nulo elíjase un carácter χ_k de G² con valores en ℝ/ℤ tal que la distancia de χ_k(k) a cero sea al menos 1/3. Esto es posible porque si k tiene orden m, sobre el grupo generado por k se puede asignar a k el valor ⌊m/2⌋/m y extender el carácter. Alternativamente, los caracteres de G² separan puntos y sus valores en k forman un subgrupo de orden m. Partir Γ₀ según los intervalos [j/16,(j+1)/16) que contienen cada uno de estos caracteres. Una clase B tiene tamaño al menos ηN para una constante η>0 dependiente sólo de κ. Se tiene

    (2B−2B)∩ker π = {0},

porque en cualquier elemento de 2B−2B todos los caracteres elegidos distan de cero a lo sumo 2/16. En particular π es inyectiva en B−B.

Fijemos d tal que el teorema de Hales–Jewett de densidad con cuatro letras y densidad η dé una recta en longitud d. Para N suficientemente grande B contiene un cubo aditivo propio de dimensión d, esto es, los 2^d puntos distintos

    z + ∑_{i∈I} h_i,       I⊂{1,…,d}.

En detalle, partiendo de B₀=B y de los sumandos parciales T₀={0}, supóngase que B_j+T_j⊂B, |B_j|≥c_jN y que T_j consiste en 2^j sumas distintas. La suma sobre h de |B_j∩(B_j−h)| es |B_j|² y tiene a lo sumo C²N términos no nulos, pues B_j⊂Γ₀. Los h de T_j−T_j aportan en total a lo sumo 4^jN. Existe por tanto h=h_{j+1} fuera de T_j−T_j con intersección de tamaño al menos c_j² N/(2C²) para N grande. Tómense B_{j+1}=B_j∩(B_j−h) y T_{j+1}=T_j∪(T_j+h). Esto prueba la afirmación con cualquier z∈B_d. En particular toda suma no vacía de los h_i es un elemento no nulo de B−B.

Escribamos h_i=(u_i,v_i). Para w∈G aleatorio uniforme considérese el conjunto de palabras

    (ε_i,δ_i)_{i=1}^d ∈ ({0,1}²)^d
    tales que w+∑_i (ε_i u_i+δ_i v_i)∈πB.

Su densidad media es |πB|/N≥η, por linealidad de la esperanza. Algún w da una recta combinatoria. Si I es su conjunto no vacío de posiciones variables y (u,v)=∑_{i∈I}h_i, se obtienen

    s, s+u, s+v, t=s+u+v ∈ πB.

Aquí s≠t ya que (u,v)≠0 en B−B y π es inyectiva en B−B. Los representantes de s y t en B tienen diferencia (u,v) por la misma inyectividad. Por lo tanto s+u=a_t+b_s y s+v=a_s+b_t. Ambos pertenecen a S, contradicción con (1). Esto concluye la prueba.

## Consecuencias y limitación

* No hay acuerdo en Ω(N) argumentos con una transformación afín c+L(s) para a_s, con L un endomorfismo cualquiera. El acuerdo daría un subconjunto de Γ en una clase lateral de un subgrupo de tamaño N y por Cauchy–Schwarz energía Ω(N³).
* Para cada diferencia h entre argumentos, elíjase cualquier lista de a lo sumo K posibles diferencias de a, con K fijo. El número de parejas correctamente predichas es a lo sumo (KN E₊(Γ))^{1/2}=o(N²), por Cauchy–Schwarz sobre las etiquetas (h,a_t−a_s). Yang da ambas consecuencias en el régimen binario.
* La condición E₊(Γ)=o(N³) es compatible en principio con tener |S|≥δN, pues el ambiente G² tiene tamaño N². El argumento no demuestra que esas aplicaciones de baja energía den o no una construcción.

Se usan las formas cualitativas uniformes de Balog–Szemerédi–Gowers y Plünnecke–Ruzsa en grupos abelianos finitos, como en Tao y Vu, *Additive Combinatorics*, y [Hales–Jewett de densidad](https://annals.math.princeton.edu/2012/175-3/p06). No se emplea una estimación cuantitativa del umbral.

Una extensión a [dos acciones que conmutan](energia_acciones.md) usa un argumento diferente con el teorema de estructura de los grupos aproximados e incluye el caso de las traslaciones en grupos finitos no abelianos.
