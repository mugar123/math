# Flujos desde cada coordenada con marcas parciales

28-XII-2026. Argumento de investigación para el sistema de [giros con signo](../../../notes/signed-rotations.md). La [prueba de dos tiempos](inversiones_dos_tiempos.md) empleaba la dispersión de los gráficos completos. En esta nota sólo se exige dispersión de las marcas y se obtiene una restricción sobre el crecimiento del grafo de las coordenadas.

## Datos

Se tienen listas X,Y de n palabras en {−1,1}^D, con sus columnas de coordenadas ortonormales para la medida uniforme. Cada índice i de una ley finita ν lleva una transformación monomial ortogonal U_i que envía X biyectivamente a Y. Supongamos

    U_i + U_iᵀ = 2 Π_{F_i},

donde Π denota la proyección sobre las coordenadas indicadas. Como antes, la permutación π_i bajo U_i fija F_i con signo positivo y empareja las demás coordenadas con signos opuestos. Para el lema no se exige inyectividad al restringir las palabras a F_i.

Se marcan las posiciones (x,U_i x) con x∈D_i⊂X. Sea d_i el indicador de D_i, β_i=|D_i|/n. La hipótesis de dispersión es

    Pr_i[x∈D_i, U_i x=y] ≤ C/n     para todo x∈X, y∈Y.                    (1)

Se usan normas sin normalizar en los espacios de D coordenadas y la medida uniforme en las listas. Sean

    R_i = E_x d_i(x) x xᵀ,       V_i = U_i R_i,
    Ψ_{lk} = E_i V_i(l,k) R_i(l,k).

Se tiene 0≤R_i≤I en orden semidefinido por la ortonormalidad, y la diagonal de R_i es constante igual a β_i.

## Lema de flujos

**(a)** Se tiene ‖Ψ‖_F²≤C.

**(b)** En cada columna k por separado existe una fuente no negativa

    b_{lk}=E_i 1_{l∈F_i} R_i(l,k)²

y un flujo antisimétrico f^k_{lr}=−f^k_{rl} entre coordenadas, de modo que

    Ψ_{lk}=b_{lk}+∑_r f^k_{lr},           ∑_{l<r}|f^k_{lr}|≤1/2.          (2)

Sólo se usan aristas {l,r} con Pr_i(π_i l=r)>0. En particular la fuente en el propio vértice k vale b_{kk}=E_i β_i² 1_{k∈F_i}.

**Prueba de (a).** Para cualquier función λ(i) con 0≤λ≤1,

    E_i λ(i) V_i(l,k) = E_{x,i} λ(i) d_i(x) (U_i x)_l x_k.

Las D² funciones y_l x_k son ortonormales en X×Y. La medida del segundo miembro en (x,U_i x) tiene masa ≤1 y densidad ≤C respecto de la uniforme por (1). Bessel da ‖E_i λ(i)V_i‖_F²≤C. Ahora se elige λ(i)=d_i(u) para otra palabra u de X y se promedia,

    Ψ = E_u diag(u) (E_i d_i(u) V_i) diag(u).

Cada conjugación conserva la norma de Frobenius, lo que prueba la cota.

**Prueba de (b).** En l∈F_i la contribución es R_i(l,k)². En un par l,r intercambiado se tienen U_i(l,r)=σ y U_i(r,l)=−σ. La contribución en l es σ R_i(l,k)R_i(r,k), y en r es su opuesta. Se toma f^k_{lr} igual a la esperanza de la primera contribución con el indicador del emparejamiento. Para i fijo, la suma de valores absolutos por parejas es a lo sumo la mitad de ∑_l R_i(l,k)²≤1. Esto prueba (2).

## Una consecuencia para bolas

Sea G el grafo no dirigido de las aristas que pueden usarse en (2). Sea B_t(k) la bola de radio entero t≥1 en G. Entonces

    ∑_k (b_{kk}−1/(2t))_+² / |B_t(k)| ≤ C.                              (3)

En efecto, para cada k tomar w_l=(1−dist_G(l,k)/t)_+, con cero para otras componentes. Al multiplicar (2) por w_l y sumar en l la fuente aporta al menos b_{kk} y el flujo resta a lo sumo 1/(2t), pues w cambia en no más de 1/t por arista. Cauchy–Schwarz da la cota de cada término por ∑_l Ψ_{lk}² y (a) concluye.

Si β_i≥δ>0 y a_k=Pr_i[k∈F_i], cualquier conjunto S con a_k≥1/(δ²t) en S satisface

    ∑_{k∈S} a_k² ≤ 4 C δ^{−4} max_{k∈S}|B_t(k)|.                         (4)

El empleo de un flujo por cada columna es importante. Aplicar Bessel sólo a la diagonal de E_i V_i produce un flujo en el grafo entero que puede recorrer caminos muy largos hasta diluirse. En (2) la fuente b_{kk} tiene su propio presupuesto de transporte.

## Combinación con los dos tiempos

Añadamos ahora las hipótesis de que las restricciones de X a F_i son inyectivas para todos los i y E_i β_i≥d>0. Escribamos m=log n. **Proposición.** El sistema (1) es imposible a lo largo de una sucesión n→∞ si para toda constante K>0

    max_k |B_{⌈K(log m)²⌉}(k)| = o( m/(log m)⁵ ).                         (5)

En particular basta una cota uniforme de crecimiento de bolas del tipo exp(o(√t)) al crecer el radio t. Tanto el orden de las listas como la familia de coordenadas pueden variar. Los grados de G no están acotados de antemano.

**Recortes de la ley.** Se restringe primero a β_i≥δ=d/2, conservando masa positiva y aumentando la constante C de (1) sólo en un factor acotado. También se puede restringir a |F_i|≤C₁m² manteniendo ambas propiedades, como sigue. El grupo de intercambios R_i^*(x,y)=(U_iᵀ y,U_i x) tiene orden H con log H=O(m²). En efecto los dos mapas monomiales de cualquier composición se distinguen con las imágenes de O(m) palabras fijas en cada lista por ortonormalidad, como en la [prueba del registro](inversiones_dos_tiempos.md). Se usará la [cota de entropía para este grupo](../../../notes/swap-entropy.md).

Para una banda h≤|F_i|<2h de probabilidad p>0 en la ley recortada, se restringe provisionalmente la ley a la banda y se toma

    f(x,y)=clip_{[−1,1]} (∑_l x_l y_l / h).

En cada gráfico f vale uno porque los pares intercambiados se cancelan en la suma. Por imparidad y constante de Lipschitz uno del recorte, y ortonormalidad de los productos, el promedio s² de ‖f+f∘R_i^*‖₂² es a lo sumo 8/h. La cota del grupo da para todo L par positivo

    2δ ≤ (2C/p)√(8L/h) + √(2 log H/L).

Se elige L de orden m² con una constante que haga el último término ≤δ. Se sigue p≤O_{C,δ}(m/√h). Sumando por bandas de razón dos a partir de C₁m² se deja fuera a lo sumo la mitad de la masa si C₁ es suficientemente grande.

De aquí en adelante la ley ya tiene β_i≥δ y |F_i|≤C₁m², con una constante en (1) que se sigue escribiendo C. El grafo de aristas sólo puede haberse reducido. La inyectividad hace que F_i determine p_i:X→Y, p_i x=U_i x. Para cada valor F posible, de probabilidad p, la masa media de marcas en los índices con F_i=F es al menos δp y a lo sumo C/n por (1), sumando sobre su único gráfico y dividiendo por n. Así H(F_i)≥m−O_{C,δ}(1).

**Tiempos de prueba.** Se usa el [argumento de dos tiempos](inversiones_dos_tiempos.md) con los pasos mitad inactivos J, productos de matrices T_J, probabilidad q_s de inversión y matriz K de esperanza de un paso, con las modificaciones que se detallan a continuación. La letra K empleada en (5) representa sólo una constante de radio. No se usa la cota de Bessel (1) de aquella nota. Sigue siendo cierto que

    q_s=(1−K^s 1)/2=(1/2)∑_{u=0}^{s−1}K^u a,

con K simétrica, no negativa y de sumas de fila a lo sumo uno. Por tanto 0≤q_s≤q_{s+1}≤1/2 y ‖q_s‖₁≤s C₁m²/2.

Tomando ε=1/16, t=⌈m⁴⌉, los conjuntos A={q_t≥ε} y A⁺={q_t≥ε/4} tienen tamaño O(m⁶) por la última cota. El registro completo de un producto cuesta O(m²) nats, y exactamente el mismo test del primer tiempo da H(F(J)∖A)=o(m).

Para el tiempo corto sea L=⌈K₀(log m)²⌉, η=ε²/100 y A₀={q_L>η}. Se elige el radio r=⌈L/(ηδ²)⌉ y se descompone a en a' y a'' según se cumpla o no a_k≥1/(δ²r). La contribución de a'' a cualquier coordenada de q_L es a lo sumo η/2 por la suma de filas de K. Por (4) y la contracción de K en norma euclídea,

    |A₀| ≤ L² ‖a'‖₂²/η² ≤ 4 C δ^{−4} η^{−2} L² max_k |B_r(k)|
         = o(m/log m)

para cualquier constante K₀ fijada previamente, por (5). El segundo tiempo de la misma nota usa sólo este control de A₀ y los anteriores sobre A,A⁺ y q_s. El registro de la submatriz en A⁺ cuesta O(m log m) nats. El test en A∖A₀ da, con constantes independientes de K₀,

    H(F(J)∩(A∖A₀)) ≤ O(log m) · ( m log m / L + 1 + |A₀| )
                     ≤ O(m/K₀) + o(m).

El coste restante en A₀ es o(m). Elegir K₀ suficientemente grande contradice H(F(J))≥m/2−O(1). Esto demuestra la proposición.

**Alcance.** La nueva restricción (5) se aplica aun con multiplicidad arbitraria de los gráficos fuera de las marcas. El método todavía permite que las inversiones estén concentradas en un conjunto de coordenadas con bolas que crecen muy rápidamente. El paso de un grafo de coordenadas a tablas generales tampoco está justificado.
