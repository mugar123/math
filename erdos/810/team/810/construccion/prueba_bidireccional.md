# Dos lecturas del mismo producto y fuga de los puntos fijos

28-XII-2026. Argumento de investigación sobre los giros con marcas parciales del [lema de flujos](flujos_marcas.md). Se usan las marcas para fabricar una prueba con varianza pequeña frente a una etiqueta independiente. La suma de las lecturas en los dos sentidos del producto cancela las contribuciones de todas las coordenadas intercambiadas.

## Datos

Se mantienen los datos y la dispersión (1) de [flujos_marcas.md](flujos_marcas.md), suponiendo β_i≥δ>0 y h_i=|F_i|≥h≥1 en la ley estudiada. No se piden alturas iguales. Si cada F_i separa la lista X entonces h_i≥log₂ n. Se escribe m=log n y se usa un paso J igual a la identidad con probabilidad 1/2 y con la otra mitad igual al índice i con la ley dada. Se pone π_J=I en el caso inactivo. Sean

    P = E_J π_J,          b_l= E_i 1_{l∈F_i}/h_i,

identificando la permutación π_i con la matriz que actúa por (π_i v)_l=v_{π_i l}. La ley b, de masa uno, escoge una etiqueta activa y luego una de sus coordenadas fijas al azar.

**Proposición.** Sean S un conjunto fijo de a lo sumo m^{O(1)} coordenadas y t≥1 entero. Para 0<ε<1 defínase

    p_* = 4 C |S| / (δ² ε² h²).

Si 0<p_*<1, se cumple

    ∑_l b_l ( (1/t)∑_{s=0}^{t−1} (P^s 1_S)_l )²
       ≤ ε + O( (1+m log m/t) / log(1/p_*) ).                          (1)

En particular si h≥c m y t/m→∞, la masa media que llega a S en los primeros t tiempos desde b tiende a cero para |S|≤m^{2−c'} con cualquier c'>0 fijo. Basta Cauchy–Schwarz en la ley b. Se permite que el grafo de coordenadas tenga grados arbitrarios.

## La firma de una etiqueta

Para una etiqueta activa usamos

    r_i = E_{x∈D_i} x ⊙ (U_i x),

con el producto por coordenadas. Se tiene r_i(l)=1 en F_i y r_i(l)=−r_i(k) en cada pareja l,k intercambiada por π_i. Además para cualquier v∈ℝ^D

    E_i |⟨r_i,v⟩|² ≤ (C/δ) ‖v‖₂².                                     (2)

En efecto Jensen permite poner el cuadrado dentro del promedio en D_i. La pareja (x,U_i x) muestreada primero por i y luego por x uniforme en D_i tiene densidad a lo sumo C/δ respecto del producto uniforme por (1) de la nota de flujos. Los productos de coordenadas x_l y_l son ortonormales. En lo sucesivo puede usarse la cota más floja C/δ². Para un paso inactivo pondremos r_J=0.

## La lectura del registro

Sea L≥1 y tómense pasos independientes J₁,…,J_L. Registramos sólo M[S,S], donde

    M=π_{J₁} … π_{J_L}.

Este registro tiene entropía O(m log m) independientemente de L. En efecto la demostración del registro restringido en [inversiones_dos_tiempos.md](inversiones_dos_tiempos.md) determina también la submatriz sin signos. Se usan O(log m) palabras de cada lista para distinguir las columnas de S de las que realmente se observan al transformar esas palabras, con la información completa de reserva si fallan las firmas.

En el paso j escribamos M=B π_J D con J=J_j, el prefijo B y el sufijo D. Pongamos u=Bᵀ1_S, w=D1_S. Considérense dos estadísticas

    Z→ = ⟨r_J, u ⊙ π_J w⟩,             Z← = ⟨r_J, w ⊙ π_J u⟩.

Para calcular la primera, dado el prefijo, el registro y la etiqueta que se quiere probar, basta conocer u ⊙ π_J w. Este vector es Bᵀ(1_S ⊙ M1_S), que se calcula de esos datos sin acceder a J fuera de la etiqueta probada. Para la segunda se usa el registro traspuesto y el sufijo por la misma razón. En ninguna prueba hace falta revelar los dos lados de la posición j.

Al evaluar las dos con la etiqueta real se tiene la identidad puntual

    Z→ + Z← = 2 ∑_{l∈F_J} u_l w_l                                       (3)

para pasos activos, y cero en los inactivos. Cada pareja intercambiada da dos aportaciones opuestas. Éste es el motivo de registrar los dos extremos. No se requiere control de las imágenes de coordenadas que salen de S.

Sea éxito en cada sentido que la etiqueta probada sea activa y la estadística correspondiente sea ≥ε h_i/2 para esa etiqueta i. Una etiqueta independiente de la palabra entera da éxito con probabilidad a lo sumo p_* por (2) y Markov, pues el vector de prueba tiene a lo sumo |S| unos. Para la etiqueta real, si se llama q→ a la probabilidad de éxito en el primer sentido y q← a la del segundo, (3) da

    ∑_l b_l (P^{j−1}1_S)_l (P^{L−j}1_S)_l ≤ ε + 2(q→+q←).             (4)

En efecto, condicionado a que el paso sea activo, el lado izquierdo es la media de ∑_{F_J}u_l w_l/h_J, que toma valores en [0,1] y es menor que ε/2 si no hay éxito en ningún sentido. El factor 2 paga el condicionamiento.

## Presupuesto de información

En la primera prueba la entropía relativa de la ley real de (J_j,prefijo,registro) respecto de la ley con etiqueta independiente es I(J_j;registro | prefijo), pues el paso es independiente de su prefijo. Al aplicar la prueba de éxito y usar la entropía binaria ≤log 2 se tiene

    q→ log(1/p_*) ≤ log 2 + I(J_j;registro | prefijo).

Análogamente q← usa la información condicional dado el sufijo. Al sumar sobre j cada familia de informaciones cuesta a lo sumo la entropía del registro, aplicando la regla de la cadena en los dos órdenes por separado.

Sumemos ahora (4) en j y después en L=1,…,2t−1. Por no negatividad, el lado izquierdo contiene todos los pares de longitudes j−1 y L−j entre 0 y t−1. Para que el término de ε en (1) sea literal se puede sumar sólo los términos de (4) que corresponden a esos pares, acotando por la suma entera las informaciones. Tras dividir por t² se obtiene (1).

## Alcance

Esta prueba fuerza la dispersión rápida de la ley de los puntos fijos en el paseo de las permutaciones sin signos. El paso que falta es relacionar esta fuga con la pérdida de información sobre los puntos fijos en el paseo con inversiones de signo. Un paseo que se aleja pronto después de oscilaciones en un entorno donde se mata con alta probabilidad no se descarta sólo por (1).
