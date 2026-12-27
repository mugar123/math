# Transferencia por una familia creciente

27-XII-2026. Se usan las notaciones del [acoplamiento de bloques](../../../notes/block-coupling.md) y del [informe de obstrucción](../obstruccion/macro.md). Se considera primero una instancia exacta. Para un tipo D, sea L_D el grafo de cruces opuestos, con bucles en el soporte activo A_D. Sea H_D la unión del soporte y las reservas. En dos celdas distintas unidas por L_D no puede una estar en A_D y la otra en H_D. Para cada j entre 1 y t, P_j,Q_j constituyen un par permitido para D. No se exige relación entre los diferentes pares.

En cada posición h se definen las cadenas binarias de 2t letras

    a(h) = (1_{A_{P_j}}(h),1_{A_{Q_j}}(h))_{j=1}^t,
    c(h) = (1−1_{H_{Q_j}}(h),1−1_{H_{P_j}}(h))_{j=1}^t.

Para toda arista (h,k) de L_D, incluidos los bucles, se tiene a(h)≤c(k) coordenada a coordenada. Por tanto para toda familia creciente F de palabras son válidas

    A'=A_D ∩ {a∈F},        H'=H_D ∪ {c∉F}.

Se conserva el color de D en A'. En efecto, dos aristas retenidas del mismo color en D siguen formando una arista de cruces en L_D. Si el primer cruce pertenece a A', el segundo queda fuera de H_D por la hipótesis en D y en él se cumple c∈F por monotonía. En particular se excluye su pertenencia a H'. Por los bucles de L_D los nuevos puntos con c∉F no pertenecen a A'. El mismo cálculo da una desigualdad de errores si el viejo H_D admite alguna violación.

Para la familia de todas las palabras no nulas, si los pares se toman independientemente con las leyes del acoplamiento y cada marginal tiene probabilidades de actividad α en toda posición, se retiene una proporción esperada 1−(1−2α)^t de A_D. Los bits de cada pareja no pueden ser simultáneamente activos en esas posiciones, por los bucles. En cada posición fuera de H_D se gana reserva con probabilidad

    Pr(h∈H_{P_1} ∩ H_{Q_1})^t

si se toma idéntica ley para las parejas. Bastaría que esa base fuese mayor que 1−2α en una fracción positiva de las posiciones libres para poder ganar más de lo que se pierde, con t grande fijado. El acoplamiento no garantiza esa desigualdad. Si los marginales son constantes, con α≤1−Pr(H), y la base en todo hueco es ≤1−2α, la ley de los dos bits a en una posición activa está dominada estocásticamente por la ley de los dos bits c en cada hueco. Basta comprobar las familias crecientes de dos bits (coordenadas, conjunción y disyunción). La dominación se conserva al tomar productos y ningún F de esta forma gana entonces en la razón entre activos y huecos.

## Sobre la hipótesis espectral

Si C es la covarianza de los indicadores A_P como vectores en L² de las K² posiciones con probabilidad uniforme, y L_D el operador normalizado por 1/K, la última sección de [macro.md](../obstruccion/macro.md) implica, para marginal constante α>0,

    tr(C L_D²) ≥ α³/(1−α) · ||L_D 1||²₂ .

Si A_D tiene densidad p y K colores, la última norma al cuadrado es al menos p⁴ por Cauchy–Schwarz en los tamaños de las clases y después en las posiciones. Por tanto tr(C²) tr(L_D⁴) es al menos una constante positiva para p y α fijos. En particular, si tr(L_D⁴)=o(K), la dimensión efectiva (tr C)²/tr(C²) es o(K). Esto no asegura compacidad uniforme de la covarianza. El argumento de [iteración](../../../notes/block-iteration.md) sí funciona con un número acotado de modos grandes a umbral fijo. El paso a un número creciente de modos no se ha justificado. La [energía de Hamming](../obstruccion/energia.md) tampoco demuestra por sí sola tr(L_D⁴)=o(K), pues sólo controla acuerdos en una proporción 1−o(1) de las posiciones.
