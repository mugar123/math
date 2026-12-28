# Altura de los giros con marcas parciales

28-XII-2026. Argumento candidato que mejora la cota de altura usada en [flujos_marcas.md](flujos_marcas.md). Sigue sin resolver el régimen de alturas de orden log n.

## Notación y resultado

Se conservan los giros, las marcas y (1) de [flujos_marcas.md](flujos_marcas.md). Se supone β_i≥δ>0 y se analiza primero la ley condicionada a una banda

    h ≤ |F_i| < 2h

de probabilidad p>0, usando logaritmos naturales y m=log n. Todos los promedios en lo que sigue, salvo la última conclusión, usan esa ley. No se requiere que las coordenadas fijas separen las palabras.

**Proposición.** Uniformemente en la banda se tiene

    p h = O_{C,δ}( m^{9/5} ).

En particular se puede recortar la ley a alturas de ese orden, conservando al menos la mitad de la masa y aumentando por un factor a lo sumo dos la constante de dispersión. Basta sumar por bandas de razón dos desde un múltiplo suficientemente grande de m^{9/5}.

Se puede suponer p h ≥ m^{9/5} y m grande. Se empieza con una estimación directa para obtener un control polinómico previo de h.

## Registro completo y cotas de energía

Usamos los pasos J mitad inactivos y la notación de la [prueba con signos](prueba_bidireccional_signos.md). Escribimos a_l=Pr_i[l∈F_i], K=E_J T_J y r=E_i r_i. En particular

    E_i |⟨r_i,v⟩|² ≤ C ‖v‖₂²/(δ p),           T_i r_i = −r_i,
    ⟨r_i,1⟩ = h_i = |F_i|,                      (I−K)1=a.

El factor p viene de condicionar a la banda. Sea w_s=1−K^s 1, con s entero no negativo. Se tiene 0≤w_s≤1 y ‖w_s‖₁≤2hs por la suma telescópica y la contracción de K. Definimos

    μ_s=⟨r,K^s 1⟩.

Si μ_s,μ_{s+1}≥h/2 para 0≤s<L, entonces

    p h log(1+L/h) ≤ O_{C,δ}(m²).                                       (1)

En efecto registramos el producto completo M=T_{J₁}…T_{J_L}, cuyo coste es O(m²) por [la prueba de dos tiempos](inversiones_dos_tiempos.md). En el paso j se conoce el producto restante T_J W al quitar el prefijo, con s=L−j. La estadística ⟨r_J,T_J W1⟩, con firma cero para el paso inactivo, tiene media real −μ_s/2 y media μ_{s+1}/2 si se reemplaza sólo la firma por la de un paso independiente. Su segundo momento en ambas leyes es O_{C,δ}(h²+(s+1)h/p). Para verlo, en la ley real activa se escribe la variable como −⟨r_i,W1⟩, con i independiente de W. Se separan 1 y W1−1. Este último vector tiene cuadrado de norma ≤8sh pues cada paso cambia a lo sumo 2h signos. Se aplica la cota de las firmas. En la otra ley se hace lo mismo con s+1 pasos.

La diferencia de las medias es a lo sumo la raíz cuadrada de la entropía relativa multiplicada por la suma de las raíces de los dos segundos momentos. Es la desigualdad por raíces cuadradas de densidades usada en el [lema de comparación](prueba_bidireccional_signos.md). Por tanto la información condicional sobre el paso dado el prefijo es al menos c(C,δ) p h/(s+h+1). Se suma en j por la regla de la cadena para obtener (1).

En particular ‖r‖₂≤√(C/(δp)) y la cota de ‖w_s‖₁ dan μ_s≥h/2 para s≤c(C,δ) p h. Con L de ese orden se obtiene p²h=O_{C,δ}(m²). Como p h≥m^{9/5}, se deduce p≥c(C,δ)m^{−1/5} y h=O_{C,δ}(m^{12/5}). Sólo se necesita este control polinómico previo.

## Una comparación localizada

Fijemos un parámetro k≥log m, para m grande. Sean f_s vectores soportados en un conjunto común de tamaño exp(O(k)), s=0,…,N−1, con N≤exp(O(k)). Supongamos

    ‖f_s‖∞ ≤ C₀/(b+s),            ∑_s ‖f_s‖₂² ≤ E,

donde 1≤b≤N. Escribamos x=∑_{s<N} K^s f_s. La siguiente cota es una versión en suma de la prueba de las dos lecturas,

    | ∑_l a_l x_l² + ⟨r,x ⊙ Kx⟩ |
        ≤ O_{C,δ,C₀}( k √(EΛ/p) + hΛ k/b ),             Λ=m k.           (2)

Las constantes incluyen las de los O(k) de soporte y longitud.

Para cada pareja s,t de longitudes se aplican las estadísticas de la última sección de [la nota con signos](prueba_bidireccional_signos.md) usando f_s,f_t en los dos extremos. La suma de las diferencias de medias, cambiada de signo y sumada sobre las parejas, es el miembro de dentro del valor absoluto en (2). En la ley real de esa pareja la suma de las estadísticas tiene valor absoluto ≤4h ‖f_s‖∞ ‖f_t‖∞. Para las comparaciones el segundo momento en cada lectura se acota por

    R_{s,t}² = O_{C,δ}( p^{−1} min(‖f_s‖∞² ‖f_t‖₂², ‖f_s‖₂² ‖f_t‖∞²) ).

En efecto el producto coordenada a coordenada está acotado en norma euclídea por cualquiera de los dos productos de normas. A longitud total L=s+t+1 fija la suma sobre los emplazamientos de las informaciones de las dos lecturas es O(Λ), pues se usa el mismo registro de la submatriz en el soporte común. Llamando I_{s,t} a la suma de esas dos informaciones para la pareja, el [lema de comparación](prueba_bidireccional_signos.md) y Cauchy–Schwarz dan para ese L

    ∑_{s+t=L−1} R_{s,t} √I_{s,t} ≤ O( √(EΛ/p)/(b+L) ),
    ∑_{s+t=L−1} h ‖f_s‖∞ ‖f_t‖∞ I_{s,t} ≤ O( hΛ/(b(b+L)) ).

Se ha usado que max(s,t)≥(L−1)/2. Sumar en L demuestra (2).

## El potencial de las inversiones

Para cualquier entero s≤exp(k) probaremos

    ⟨r,w_s⟩ ≤ O_{C,δ}( k² √(mh/p) + h m k²/b + √(b h k/p) ) + o(1),       (3)

con b entero entre 1 y exp(2k). Sea τ=exp(−20k) y tomemos coordenada a coordenada

    v=(√w_s−√τ)_+.

El vector v está entre cero y uno, su soporte tiene tamaño ≤2hs/τ=exp(O(k)), y ‖w_s−v²‖₂²≤4τ‖w_s‖₁, escribiendo v² para el cuadrado coordenada a coordenada. El error al sustituir w_s por v² en el producto con r es o(1) por el control polinómico previo.

La energía de v satisface

    ℰ=⟨v,(I−K)v⟩ ≤ O(hk).                                               (4)

En efecto para números 0≤a'≤b'≤1 se tiene
(√(b'∨τ)−√(a'∨τ))² ≤ (b'−a') log((b'∨τ)/(a'∨τ))/4
por Cauchy–Schwarz en la integral de 1/(2√x), con ∨ el máximo. Se aplica a las diferencias en la energía, incluyendo la pérdida en cada vértice como un salto al valor cero con peso a_l. Por simetría,

    ℰ ≤ (1/4)⟨(I−K) w_s, log((w_s∨τ)/τ)⟩.

Ahora (I−K)w_s=a−K^s a≤a y ∑a_l<2h, lo que prueba (4).

## Construcción de los vectores para (2)

Para T entero positivo sea C_T=T^{−1}∑_{s<T}K^s. Escogemos N=b2^J con J mínimo no negativo tal que N≥exp(4k). La identidad C_T−C_{2T}=C_T (I−K^T)/2 permite escribir C_b v como ∑_{s<N} K^s f_s, con

    f_s = v/N + ∑_{T=b,2b,…,N/2: T>s} (I−K^T)v/(2T).

Como K es no negativa y de sumas de fila a lo sumo uno, ‖f_s‖∞≤O(1/(b+s)). Además

    ∑_{s<N} ‖f_s‖₂² ≤ O(ℰ + ‖v‖₂²/N) ≤ O(hk).                           (5)

Para verificarlo se diagonaliza K, de espectro en [0,1]. En una dirección propia de valor λ, el término de la suma sobre T tiene coeficientes escalares c_s=∑_{T>s}(1−λ^T)/(2T). Al expandir ∑ c_s² aparecen pares T≤U, con contribución individual a lo sumo (1−λ^T)(1−λ^U)/(2U), contando ambos órdenes. Si d_T=(1−λ^T)/√T, esta suma se acota por una constante por ∑ d_T² usando 2d_T d_U≤d_T²+d_U² y que ∑_{U≥T}√(T/U) y ∑_{T≤U}√(T/U) están acotadas en las escalas diádicas. Finalmente,

    ∑_T d_T² ≤ ∑_T min(1/T, T(1−λ)²) ≤ O(1−λ)

por las dos series geométricas. Se suma sobre las direcciones y se incluye el término v/N por la desigualdad del cuadrado de una suma.

Para imponer el soporte común se truncan f_s poniendo a cero las entradas de valor absoluto menor que exp(−200k). En efecto ‖v‖₁≤2hs/τ con s el tiempo fijado en (3), de modo que cada ‖f_s‖₁≤O(exp(30k)) por la contracción de K. La unión de los soportes truncados tiene tamaño exp(O(k)). El cambio en ∑ K^s f_s tiene norma euclídea ≤O(N exp(−85k)) por la cota de norma uno y la contracción euclídea. Esto cuesta o(1) en el miembro izquierdo de (2), pues ‖C_b v‖∞≤1, ‖a‖₂≤√(2h) y ‖r‖₂≤√(C/(δp)). Se conservan las cotas de los f_s.

## Conclusión

Pongamos x=C_b v. Por (2) con (5) y la no negatividad de ∑ a_l x_l²,

    ⟨r,x ⊙ Kx⟩ ≤ O_{C,δ}( k²√(mh/p) + h m k²/b ) + o(1).

Por el teorema espectral ‖x−v‖₂≤√(bℰ) y ‖Kx−v‖₂≤√(bℰ), usando (1−λ^s)²≤s(1−λ) para 0≤λ≤1 y s≤b. Todos esos vectores toman valores entre cero y uno. Por tanto el coste de sustituir x ⊙ Kx por v² es O_{C,δ}(√(b h k/p)) en el producto con r. Esto prueba (3).

Elijamos k=c₀(p h/m)^{1/4} con c₀>0 suficientemente pequeño según C,δ y b=⌈m k³⌉. Por la suposición p h≥m^{9/5}, k/log m→∞. En (3) el primer y el tercer término son O_{C,δ}(c₀²h) y el segundo es O_{C,δ}(h/k). Se sigue μ_s≥h/2 para todo s≤exp(k). Tomando L=⌊exp(k)⌋ en (1), donde log(1+L/h)≥k/2 por el control polinómico de h, resulta

    p h (p h/m)^{1/4} ≤ O_{C,δ}(m²).

Esto equivale a la cota anunciada.

## Alcance

La prueba recorta la altura típica de O((log n)²) a O((log n)^{9/5}) con el supuesto de marcas parciales y el modelo monomial. Una altura comparable con log n sigue siendo posible a este nivel. No se ha eliminado la hipótesis geométrica ni se ha probado que existan ejemplos de tal altura.
