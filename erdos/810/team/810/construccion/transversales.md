# Traslaciones de un emparejamiento con sumas distintas

27-XII-2026. Programa de construcción para 810. El color queda determinado por una función arbitraria de la suma de las dos coordenadas y por la primera coordenada. Las pruebas siguientes reducen esta vía a un sistema explícito de restricciones. Los ejemplos pequeños no dan una respuesta asintótica.

## Antecedente directo y alcance de estos cálculos

En la revisión de prioridades del 27 de diciembre el principal identificó el [informe de Xiuzhi Yang del 25 de diciembre de 2026](https://github.com/HandsomeSteven666/math-physics/tree/main/erdos-810-rainbow-c4/stage-report-2026-12-25). Su [criterio de aplicaciones parciales equivariantes por traslaciones](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/translation-equivariant-mappings/proof.md) es exactamente (1) en grupos abelianos. En las coordenadas de Yang, (r,u)=(c−a_s,c+b_s), basta poner x=−r, y=u, z=−c para obtener la fórmula de esta nota. Yang incluye la recíproca para coloraciones equivariantes, la cota de empaquetamiento |S_V||V|≤n y una obstrucción robusta para intervalos. Estas partes se conservaron aquí para explicar la búsqueda. No se reivindica prioridad.

* La [desigualdad ponderada de Yang](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/fourier-concentration-obstruction/proof.md) implica la barrera de traslaciones casi invariantes del apartado 2. De hecho excluye que la energía de Fourier se concentre en un número acotado de caracteres.
* Su [argumento de energía aditiva](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/additive-energy-obstruction/proof.md) descarta el acuerdo afín en un subconjunto de tamaño lineal sobre cuerpos primos fijos sin exigir invertibilidad. En grupos binarios demuestra E₊({(s,a_s):s∈S})=o(n³) usando Balog–Szemerédi–Gowers, Freiman–Ruzsa en característica dos y Hales–Jewett de densidad. La obstrucción afín del apartado 2 es más elemental y en ese régimen más restringida. En [energía de las transversales](energia_transversales.md) propongo una prueba que extiende la cota de energía a grupos abelianos finitos de exponente arbitrario.
* El informe de Yang contiene ejemplos de traslaciones verificados hasta lado 512. La búsqueda de aquí destaca los máximos dentro del modelo en unos pocos órdenes pequeños, según la búsqueda exhaustiva que se describe al final. No mejora el alcance de sus ejemplos grandes.

## 1. Criterio suficiente

Sea G un grupo abeliano de orden n. Búsquese un conjunto S⊂G de tamaño k y para cada s∈S elíjase una descomposición s=a_s+b_s, con la condición

    si s≠t en S, entonces {a_s+b_t,a_t+b_s} no está contenido en S.      (1)

Las listas de a y de b tienen necesariamente k elementos distintos cada una, pues una colisión daría los dos cruces en S. Sobre G×G se ocupa la posición (x,y) si x+y∈S y entonces se pone el color x−a_{x+y}. En efecto, el color z aparece exactamente en

    (a_s+z,b_s−z)     para s∈S.

Por inyectividad es un emparejamiento y sus cruces tienen las dos sumas de (1). Por tanto todo rectángulo completo tiene cuatro colores distintos. Se obtienen nk celdas y n colores. Si k/n se mantiene separado de cero a lo largo de una sucesión de órdenes con cocientes acotados, añadir vértices aislados da una respuesta afirmativa a 810.

En un grupo no conmutativo sirven s=a_s b_s y las parejas (a_s z,z⁻¹ b_s). También allí basta excluir que ambos productos cruzados estén en S.

La condición corresponde a pedir un transversal parcial de la tabla de sumas que sea un emparejamiento compatible en el soporte dado por sus propios símbolos. No se exige que a sea un endomorfismo ni que se extienda a una permutación completa que conserve las sumas. En particular, el color de la tabla construida tampoco tiene por qué ser una operación de grupo.

## 2. Restricciones exactas y barreras

En el caso abeliano (1) equivale a

    a_t−a_s ∉ (S−s) ∩ (t−S)       (s≠t).                              (2)

Si G es binario, para cada h≠0 póngase L_h=S∩(S+h). Entonces (2) equivale a

    a(L_h) ∩ (a(L_h)+h) = ∅.

Esto identifica el acoplamiento entre las restricciones. No se pueden elegir independientemente las diferencias que quedan fuera de cada intersección.

En cualquier grupo se tiene 3k≤2n+1. Para s fijo los t con a_s+b_t∈S son al menos 2k−n, y lo mismo vale para aquellos con a_t+b_s∈S. Las dos listas sólo tienen en común a s. De ahí 2(2k−n)≤k+1.

Una condición local análoga para familias de diferencias da una barrera al usar soportes muy estables por traslación. Sean V⊂G y

    S_V = {s∈S : s+V−V ⊂ S}.

Si s,t∈S_V son distintos, a_s−a_t no puede estar en V−V, por (2). Los conjuntos a_s+V con s∈S_V son disjuntos y |S_V|≤n/|V|. En particular, supóngase que k≥δn y que hay conjuntos U de tamaño tendiendo a infinito con

    max_{u∈U} |(S+u)△S| = o(n).

Tomando un subconjunto V de U de tamaño fijo mayor que 2/δ, se tendría |S_V|≥k−o(n), imposible. Esta barrera descarta la simple restricción a una gran región interior de un cuerpo redondeado con desplazamientos pequeños.

Hay una segunda barrera si a está de acuerdo en Ω(n) argumentos con una transformación afín c+L(s) cuya parte lineal L y la identidad menos L sean automorfismos. Restringir S a esos argumentos da una tabla cuyo color es (id−L)x−Ly−c. Es una subtabla densa de la tabla del grupo tras renombrar filas, columnas y símbolos, lo que contradice [Solymosi, Theorem 5](https://arxiv.org/abs/1309.0133).

## 3. Búsqueda finita

En este directorio se reproduce mediante `python3 -B verifica_transversales.py`. El controlador compila [transversales.cpp](transversales.cpp) en C++20, ejecuta las búsquedas y comprueba directamente que en toda pareja de filas todos los colores de las columnas comunes son distintos. También comprueba los grados y la inyectividad por filas y columnas. El archivo [transversales.txt](transversales.txt) contiene las descomposiciones s:a_s y los números de sistemas y de nodos buscados, con semilla 810 en el muestreo.

Para un tamaño k fijo se usa búsqueda en profundidad con propagación de los dominios mediante (2). Se puede suponer 0∈S y a_0=0 por traslaciones. El intercambio de a y b permite ordenar sus dos valores para el segundo argumento asignado. En la búsqueda exhaustiva cíclica se omiten los conjuntos S para los cuales algún cambio s↦u s+v con u invertible da un conjunto que contiene 0 y tiene máscara binaria menor. Estos cambios conservan (1). Si se rebasa el límite de nodos el programa no certifica imposibilidad. Como (1) se conserva al quitar elementos de S, alcanzar k y descartar k+1 basta para certificar el máximo dentro del modelo.

La enumeración da los siguientes máximos en grupos cíclicos.

    n     2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23
    k     1  2  2  3  3  4  5  5  6  6  7  7  8  8  9  9 10 10 11 12 12 12

En los grupos binarios de órdenes 4, 8 y 16 se obtienen respectivamente los máximos 3, 4 y 9. Por muestreo se verifican testigos de 16 sobre 32 en el binario y de al menos 2n/5 para los primos entre 29 y 61 en el cíclico. Las restricciones individuales son poco exigentes a estas escalas. En órdenes grandes haría falta explicar cómo coordinar los dominios simultáneamente para todas las diferencias.
