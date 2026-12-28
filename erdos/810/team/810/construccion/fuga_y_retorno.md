# Oposición entre fuga y retorno en los giros con marcas parciales

28-XII-2026. Argumento candidato que combina las dos lecturas del producto, la información de los signos y una estimación de ocupación para un paseo reversible. No requiere dispersión de los gráficos fuera de las marcas ni crecimiento lento de las bolas de coordenadas. Se necesita una restricción sobre cuánto se pueden comprimir las proyecciones en subconjuntos de coordenadas fijas.

## Datos y resultado

Usamos los [giros con marcas parciales](flujos_marcas.md). Las listas X,Y de n palabras de signos tienen columnas ortonormales y cada giro monomial U_i envía X biyectivamente a Y, fija las coordenadas F_i y forma pares con signos opuestos en el resto. La restricción a F_i separa las palabras de X. En la ley de los índices se tiene

    Pr_i[x∈D_i, U_i x=y] ≤ C/n     para todo (x,y)∈X×Y,
    E_i |D_i| ≥ δ₀ n.

Escribimos m=log n. Supongamos que existe 1≤R≤m^{1/4−ε} para cierto ε>0 fijo, tal que para toda i y todo subconjunto J⊂F_i

    Pr_{x,x' uniformes independientes en X}[x_J=x'_J] ≤ 2 exp(−|J|/R).     (1)

**Proposición.** El sistema anterior es imposible cuando n tiende a infinito.

Esta condición permite redundancia creciente en los conjuntos fijos. Por ejemplo se satisface si |F_i|≤log₂ n + m^{1/4−2ε} para todos los i, para 0<ε<1/8 y n grande. En efecto toda fibra de la restricción a J tiene a lo sumo 2^{|F_i|−|J|} palabras por inyectividad sobre F_i. Cuando |J| supera el doble de la redundancia |F_i|−log₂ n, basta esta cota. Para J de menor tamaño basta que cualquier fibra tenga probabilidad ≤1/2 para |J|≥2, por ortogonalidad de dos columnas. El factor 2 en (1) permite que una columna individual sea constante o esté muy desequilibrada.

## Reducción de la ley y paseos

Recortemos la ley a β_i=|D_i|/n≥δ=δ₀/2, conservando masa positiva. Se sigue escribiendo C para la constante de dispersión. Sea

    r_i = E_{x∈D_i} x ⊙ (U_i x),          r=E_i r_i.

Vale r_i(l)=1 en F_i y r_i(l)=−r_i(k) en cada pareja l,k intercambiada por la permutación π_i del giro. Por [la cota de las firmas](prueba_bidireccional.md) se tiene

    E_i |⟨r_i,v⟩|² ≤ (C/δ) ‖v‖₂²,         ‖r‖₂²≤C/δ.                    (2)

Todas las normas en las coordenadas son sin normalizar.

Se puede suponer que a_l=Pr_i[l∈F_i] vale 1 o es ≤1−α con una constante α>0. Para verlo, antes del nuevo recorte hay a lo sumo 9C/δ coordenadas con a_l≥2/3, pues r_l≥2a_l−1. Se elige α<1/10 tan pequeña que (1+9C/δ)α<1/4. Cada vez que en la ley actual 1−α<a_l<1 se condiciona a l∈F_i. Las coordenadas ya tratadas siguen siendo fijas en toda la ley. Hasta el paso 1+⌊9C/δ⌋ la masa conservada es al menos 3/4, luego toda coordenada que hubiera que tratar tenía a_l≥2/3 en la ley de partida. Por ello el procedimiento termina. Aumentamos C en un factor acotado y mantenemos las mismas letras para la ley final.

Sea h=∑ a_l. Por separación y (1) aplicada a F_i,

    m/log 2 ≤ |F_i| ≤ 2m R,         m/log 2 ≤ h ≤ 2m R.                      (3)

Tomemos el paso perezoso de la [prueba con signos](prueba_bidireccional_signos.md), inactivo con probabilidad 1/2 y con la otra mitad extraído de esta ley. Las matrices medias del paso sin signo y con signo son

    P=(I+E_i π_i)/2,        K=P−diag(a).

La matriz P es estocástica simétrica y K es simétrica no negativa de sumas de fila a lo sumo uno. Sea u_s=K^s 1. Es decreciente coordenada a coordenada y está entre cero y uno. Definimos

    B_s = ∑_l a_l u_s(l)².

## De la entropía de los subconjuntos a la masa

Para cualquier conjunto fijo S de coordenadas y cualquier s≥1, ordenamos los índices de S por u_s(l) decreciente, rompiendo los empates de forma fija. En este orden sea e_l la entropía condicional del bit de pertenencia a F_i dados los bits anteriores en S, bajo la ley activa.

    ∑_{l∈S} a_l u_s(l)² ≤ O_{C,δ,α}(R) ∑_{l∈S} e_l u_s(l)².              (4)

En efecto para 0<z≤1 sea A_z={l∈S:u_s(l)²≥z} y J=F_i∩A_z. Si un valor no vacío J₀ de J tiene probabilidad p, entonces

    δ p ≤ C Pr_{x,y uniformes independientes}[x_{J₀}=y_{J₀}]
        ≤ 2 C exp(−|J₀|/R).

La primera desigualdad cuenta las marcas de esos índices y la segunda usa (1). La distribución de las restricciones de X y de Y a J₀ es la misma por cualquiera de los giros que fija J₀. Como u_s(l)>0 excluye a_l=1, se tiene p≤1−α. Luego |J₀|≤O_{C,δ,α}(R) log(1/p). Se promedia en J₀. La entropía de J es la suma de e_l sobre A_z porque A_z es un segmento inicial del orden. Integrar en z prueba (4).

## Primero un registro completo

Pondremos T₀=⌈m^{30}⌉. Un producto de T pasos independientes con los signos de inversión se denota M. Su registro completo cuesta O(m²) nats por [dos tiempos](inversiones_dos_tiempos.md). En el paso j se quita el prefijo y se observa la coordenada l del producto restante aplicado al vector 1. Condicionado a que el paso sea activo i, la esperanza es −u_{T−j}(l) si l∈F_i y es u_{T−j}(π_i l)≥0 si no. Las cotas persisten dados bits anteriores de F_i porque la cola es independiente.

Por Pinsker y la regla de la cadena en los bits, con todos los índices en el orden de (4) para s=T, se tiene

    ∑_l e_l u_T(l)²
      ≤ O(m) I(J_j;M | prefijo) + O(m/n).                                 (5)

En detalle, en una rama de probabilidad condicional p para el bit, una prueba de valores en [−1,1] cuyas dos esperanzas distan al menos d aporta información ≥c min(p,1−p)d², con c>0 absoluto. Basta aplicar Pinsker en el resultado menos probable, que dista en esperanza al menos d/2 de la mezcla. La entropía binaria es ≤O(m) min(p,1−p) salvo si este mínimo es ≤1/(2n²), caso en el que basta sumar la cota trivial de la entropía en a lo sumo D≤n coordenadas. El coste de condicionar a que el paso sea activo es sólo el factor 2, por la cadena en el indicador de actividad y luego en el índice activo. Promediando (5) en j y usando (4),

    B_{T₀} ≤ O(R)( m³/T₀ + m/n ) ≤ m^{−25}.

Sea ahora S={l:u_{T₀}(l)≤1/2}. Por la telescópica 1−u_{T₀}=∑_{s<T₀}K^s a se tiene |S|≤2T₀ h, polinómico en m. Además

    ∑_l a_l (P^q 1_{Sᶜ})_l ≤ 2(q+1) √(h B_{T₀})                         (6)

para todo entero q≥0. En efecto 1_{Sᶜ}≤2u_{T₀} y P u_{T₀}≤u_{T₀}+a⊙u_{T₀}. Se itera, se usa P^j a≤1 y se aplica Cauchy–Schwarz. Para q≤m³ el lado derecho es O(m^{−8}).

## Después un registro restringido

Para todo entero 1≤T≤m³ se tiene

    B_T ≤ O( R m (log m)² / T ).                                           (7)

En efecto ahora se registra M[S,S], con la misma S para todos los T. Cuesta O(m log m) nats por el registro restringido de [dos tiempos](inversiones_dos_tiempos.md). En el paso j y l∈S, si al desandar el prefijo se llega a S, se observa la coordenada l del producto restante aplicado a 1_S, usando el registro y retirando el signo del prefijo. Si no se alcanza S se responde cero. Para una rama p de los bits de F_i, la distancia de esperanzas de la prueba bajo esos dos valores del bit, conocido el prefijo, es al menos

    1_{se alcanza S} ( u_T(l) − (P^{T−j}1_{Sᶜ})_l )_+ .

Esto usa K^{T−j}1_S≥u_T−P^{T−j}1_{Sᶜ}, por la no negatividad y K≤P, y la esperanza no negativa si el bit no se activa. La probabilidad de desandar el prefijo hasta S es 1−(P^{j−1}1_{Sᶜ})_l. Al promediar en prefijos, la pérdida respecto de u_T(l)² en el cuadrado de la distancia es como máximo

    (P^{j−1}1_{Sᶜ})_l + 2(P^{T−j}1_{Sᶜ})_l.

Esta pérdida se multiplica por min(p,1−p) en la estimación de información. En media sobre las ramas ese factor es ≤a_l y las ramas son independientes del prefijo. Así la suma de pérdidas cuesta O(m^{−8}) por (6). Para pasar a entropía se puede ahora truncar las probabilidades en m^{−60}, por |S|≤2T₀h=O(m^{32}), pagando sólo un factor O(log m) y un error O(m^{−20}) en vez de los de (5). Promediando en j se obtiene

    ∑_{l∈S} e_l u_T(l)² ≤ O(log m) (m log m/T + m^{−8}) + O(m^{−20}).

Aplicar (4) en S. La parte de fuera de S se acota por (6) con q=0. Esto demuestra (7).

## Ocupación del paseo sin signos

Daremos una cota que también vale sin la condición (1) de compresión. Para t≥2 entero y ρ=1−1/t sea

    G=∑_{s≥0} ρ^s P^s a.

Entonces

    ∑_l a_l G_l² ≤ O_{C,δ}( t² + h t √(log t) ).                          (8)

Para la prueba, la antisimetría de las firmas da, para todo vector real f,

    ⟨a,f⟩ ≤ √(C/δ) ‖f‖₂ + ∑_{l,k} P_{lk} |f_l−f_k|.                       (9)

En efecto r_l−a_l es la suma en k≠l de E_i 1_{π_i l=k} r_i(l), coeficientes antisimétricos de módulo ≤2P_{lk}. Se usa (2).

Escribamos J=⟨a,G⟩. Se tiene ‖G‖∞≤t, ‖G‖₁=ht y

    a=(1/t)G + ρ(I−P)G,     J=(1/t)‖G‖₂²+ρ⟨G,(I−P)G⟩.

Aplicamos (9) a f=(G−1)_+. Para x,y≥0, con cociente cero en x=y=0,

    ((x−1)_+−(y−1)_+)²/(x+y)
      ≤ (x−y)(log(x∨1)−log(y∨1)),

por la cota inferior de la diferencia de logaritmos mediante la derivada en el extremo mayor. Por simetría y la identidad para a del párrafo anterior se obtiene

    ∑_{l,k} P_{lk} (f_l−f_k)²/(G_l+G_k)
       ≤ 2⟨log(G∨1),(I−P)G⟩ ≤ 4 h log t.

Cauchy–Schwarz con ∑P_{lk}(G_l+G_k)=2ht acota así la variación de f. Como G≤1+f y ‖G‖₂≤√(tJ),

    J ≤ h + √(C/δ)√(tJ) + O(h √(t log t))
      ≤ O_{C,δ}( t + h √(t log t) ).                                      (10)

Para el último paso se absorbe J/2 en la izquierda.

Denotemos ahora por Z=⟨a,G²⟩ el miembro que queremos acotar, con potencias coordenada a coordenada. Se tiene

    ‖G²‖₂² ≤ t ⟨a,G³⟩ ≤ t² Z

porque ⟨G³,(I−P)G⟩≥0 por simetría y monotonía del cubo. Además

    ∑_{l,k}P_{lk}|G_l²−G_k²| ≤ O(√t J),

por Cauchy–Schwarz, ∑P_{lk}(G_l−G_k)²≤4J y ∑P_{lk}(G_l+G_k)²≤4tJ. Aplicando (9) a G² se concluye Z≤O_{C,δ}(t√Z+√t J). Absorber Z/2 y usar (10) da (8).

## Retorno y contradicción

Escogemos

    t=⌈m(log m)²⌉,         T=⌈m R² (log m)⁸⌉ ≤ m³.

Para 0≤j≤t, por P u_T≤u_T+a⊙u_T y la simetría se tiene

    ⟨a,P^j u_T⟩ ≤ ⟨a,u_T⟩ + ∑_{s<j} ⟨P^s a,a⊙u_T⟩
                ≤ √(h B_T) + 4√(Z B_T) = o(m).                            (11)

En la segunda desigualdad se usa ρ^s≥1/4 para s<t. Para la última se aplican (3), (7) y (8), que dan B_T=O(1/(R(log m)⁶)) y Z=O(m² R (log m)⁴).

Sea U={l:u_T(l)≤1/2}. Su tamaño admite la cota

    |U| ≤ 2 ∑_l (1−u_T(l))
        = 2 ∑_{s<T} ⟨a,u_s⟩
        ≤ O( m R log m √T )
        ≤ O( m^{3/2} R² (log m)⁵ ).

La igualdad usa la telescópica y la simetría de K. Para la primera estimación se usa Cauchy–Schwarz en ⟨a,u_s⟩ y (7) si s≥1, y ⟨a,u₀⟩=h. Por la restricción R≤m^{1/4−ε} se obtiene |U|≤m^{2−ε} para m grande.

Por (11), en la ley b_l=E_i 1_{l∈F_i}/|F_i| de la [prueba de fuga bidireccional](prueba_bidireccional.md) se tiene uniformemente en 0≤j<t

    ⟨b,P^j 1_{Uᶜ}⟩ ≤ (2 log 2/m) ⟨a,P^j u_T⟩ = o(1).

Por tanto la masa desde b que se encuentra en U, promediada en esos tiempos, tiende a uno. La proposición de dicha prueba da que tiende a cero porque t/m→∞, |U|≤m^{2−ε} y cada |F_i|≥m/log 2. La contradicción demuestra el resultado.

## Límite del argumento

El único uso esencial de (1) es pasar de entropía de los subconjuntos a masa en (4) y acotar el tamaño de F_i en (3). Si hay muchos bits de pertenencia que se deducen de pocos de ellos, una estimación como (5) puede ser muy pequeña incluso cuando B_T no lo sea. Columnas ortonormales solas sólo acotan el tamaño de cada fibra en |J| coordenadas por n/|J|. Eso no implica (1).
