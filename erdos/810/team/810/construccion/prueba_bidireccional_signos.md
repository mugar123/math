# Dos lecturas con inversión de signos

28-XII-2026. Estos argumentos usan el mismo modelo de giros con marcas parciales y el mismo registro que la [prueba en los dos sentidos](prueba_bidireccional.md). El coste de la dispersión de los puntos fijos se puede medir también usando sólo los recorridos que terminan con signo negativo.

## Escape sin restricción cuadrática en la cardinalidad

Se conservan los datos de aquella nota. Supondremos por el momento h≤h_i≤H. En el paso activo i se usa

    (T_i v)_l=(−1)^{1_{l∈F_i}} v_{π_i l}.

En un paso inactivo T_J=I. Denotemos por K=E_J T_J su matriz de transición con signo y a_l=Pr_i[l∈F_i] bajo la ley activa. Se tiene K=P−diag(a) con P el paseo perezoso sin signo. K es simétrica, positiva semidefinida, de entradas no negativas y de sumas de fila a lo sumo uno. Es la media de las proyecciones (I+T_i)/2. Las firmas r_i satisfacen T_i r_i=−r_i.

Para cualquier subconjunto S de coordenadas no vacío y longitud L, la entropía del registro

    (T_{J₁} … T_{J_L})[S,S]

es a lo sumo O(m log(2m|S|)) con m=log n. Basta el argumento de [dos tiempos](inversiones_dos_tiempos.md) usando O(log(2m|S|)) palabras de cada lista para el registro restringido, más el registro completo de O(m²) nats en caso de fallo de probabilidad ≤m^{-3}.

En las estadísticas Z→ y Z← de aquella prueba bidireccional se retienen ahora sólo los términos cuyos recorridos de una palabra completa tienen signo negativo. Esto se conoce en las dos lecturas del registro anterior por prefijo y sufijo, respectivamente. Los dos términos que se cancelaban lo siguen haciendo, puesto que recorren el mismo trayecto en sentidos inversos. Por tanto su suma vale dos veces el número de puntos de F_J que unen extremos en S con signo negativo, para pasos activos. Dado l∈F_J, ese signo es negativo si el signo del prefijo desandado coincide con el del sufijo. Para s y r pasos a los dos lados, la probabilidad de esos extremos en S y esa coincidencia es

    ((P^s 1_S)_l (P^r 1_S)_l + (K^s 1_S)_l (K^r 1_S)_l)/2
    ≥ (P^s 1_S)_l (P^r 1_S)_l / 2.

Aquí se emplean la independencia de los dos segmentos y la no negatividad de K. Además el número total de trayectos negativos es a lo sumo LH, ya que cada pérdida de signo necesita pasar por alguna de las coordenadas fijas y en cada paso se usan todas las coordenadas una sola vez. Para L≤2t la probabilidad de que una firma independiente dé un valor ≥εh_i/2 es por tanto a lo sumo

    p_* = 8 C tH / (δ² ε² h²).

Repitiendo la prueba bidireccional, si p_*<1, con b como allí,

    ∑_l b_l ((1/t)∑_{s<t}(P^s1_S)_l)²
        ≤ 2ε + O((1+m log(2m|S|)/t) / log(1/p_*)).                    (1)

Así, si H=O(h) y h/(m log m)→∞, el paseo que comienza en una coordenada fija aleatoria debe dispersarse en media fuera de cualquier conjunto de tamaño polinómico en m en un tiempo t=o(h). Por ejemplo sirve t=⌈√(hm log m)⌉.

## Un lema de comparación de medias

Usamos nats. Dos estadísticas reales Z₁,Z₂ bajo una ley conjunta real tienen |Z₁+Z₂|≤B siempre. Cada una tiene además su propia ley de comparación, bajo la cual su segundo momento no supera R². No se presupone que las dos leyes de comparación formen parte de una misma prueba ni que se observe la pareja en una sola lectura. Sean I₁,I₂ cotas superiores de las entropías relativas de cada estadística real respecto de su comparación. Para I=I₁+I₂,

    |E(Z₁+Z₂) − E' Z₁ − E'' Z₂| ≤ O(R√I + BI).                           (2)

En efecto, para dos leyes de entropía relativa ≤I, el cuadrado de la distancia L² entre las raíces cuadradas de sus densidades, respecto de la suma de ambas medidas, es a lo sumo I por la desigualdad de Jensen aplicada al logaritmo. Por Cauchy–Schwarz y la desigualdad triangular, una variable truncada a [−T,T] con segundo momento de comparación ≤R² tiene diferencia de medias a lo sumo 2R√I+TI. La probabilidad real de que |Z|>T es a lo sumo 2R²/T²+2I. Si se truncan las dos variables a la vez en la ley real, el cambio de su suma es a lo sumo B y sólo ocurre en la unión de las dos excepciones. En efecto el recorte es impar, monótono y de Lipschitz uno. En las comparaciones el error de truncar cuesta a lo sumo R²/T para cada una. Tomando T=B+R/√I se obtiene (2). Los casos nulos se siguen directamente o por límite.

## Forma bilineal detectada

Sea r=E_i r_i para la ley activa, con ‖r‖₂≤√(C/δ) por (2) de [la primera nota](prueba_bidireccional.md). Para t≥0 escribimos

    A_t = (I+t(I−K))^{−1} = ∑_{s≥0} (1+t)^{−1}(t/(1+t))^s K^s.

Es una media geométrica de potencias, con longitud media t. Para f,g reales soportadas en S y de norma infinita ≤1, sean v=A_t f, w=A_u g. Se considera la forma bilineal simétrica

    B(v,w) = ∑_l a_l v_l w_l + (1/2)⟨r, v ⊙ K w + w ⊙ K v⟩.

Con Λ=m log(2m|S|), q=1+min(t,u), se cumple

    |B(v,w)| ≤ O_{C,δ}( min(‖f‖₂,‖g‖₂)√(Λ/q) + HΛ/q ).                  (3)

Para probarlo tomemos el prefijo y el sufijo con longitudes independientes de las leyes geométricas de medias t,u. En una palabra con esos dos segmentos, B₀ el prefijo y D₀ el sufijo, ahora son productos con signo. Pongamos x=B₀ᵀ f, y=D₀ g y leamos

    Z→=⟨r_J, x ⊙ T_J y⟩,               Z←=⟨r_J, y ⊙ T_J x⟩.

Se usa M=B₀ T_J D₀ en la primera lectura y Mᵀ en la segunda. Al multiplicar dos factores en la misma coordenada, el transporte del producto usa la permutación **sin signo** porque el signo del prefijo aparece dos veces. En efecto, escribiendo |B₀| para el valor absoluto entrada a entrada,

    |B₀|ᵀ (f ⊙ M g) = (B₀ᵀ f) ⊙ (T_J D₀ g).

Por tanto basta el registro en S y el segmento correspondiente.

La suma de las dos estadísticas es −2∑_{l∈F_i} x_l y_l en el paso activo i y es cero si está inactivo. Su valor absoluto es ≤2H. En comparación se usa para la firma un paso independiente, dejando los vectores observados intactos. Así la suma de esperanzas reales menos las de comparación es −B(v,w), contando el factor 1/2 de los pasos activos. Los segundos momentos de comparación se acotan por O_{C,δ}(min(‖f‖₂²,‖g‖₂²)) por la cota de las firmas. Las entropías relativas necesarias en (2) se pueden acotar promediando las de cada pareja de longitudes. Para cada longitud total L suman O(Λ) sobre los L emplazamientos por las reglas de cadena en ambos órdenes. La suma sobre L de la probabilidad máxima de una pareja de esas longitudes es 1/q. En efecto si t≥u se alcanza con todo el tramo de longitud L−1 en el prefijo y las probabilidades suman 1/(1+u), y simétricamente si u≥t. Con ello I=O(Λ/q). Aplicar (2) prueba (3).
