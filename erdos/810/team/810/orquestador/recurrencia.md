# Dos acciones regulares en el modelo de traslaciones

27-XII-2026. Reducción exacta, con ampliación de orden por un factor cuatro, para los [transversales](../construccion/transversales.md). Se admiten grupos finitos arbitrarios G. Los productos actúan por la izquierda.

Como antecedente, Xiuzhi Yang dio el [criterio de transversales abelianos](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/translation-equivariant-mappings/proof.md) y una [desigualdad de concentración de Fourier para sus soportes](https://github.com/HandsomeSteven666/math-physics/blob/main/erdos-810-rainbow-c4/stage-report-2026-12-25/fourier-concentration-obstruction/proof.md) en su informe del 25 de diciembre de 2026. Aquí se estudia la condición de retorno para una extensión a todas las posiciones de un grupo mayor, incluidas las que quedan fuera del soporte.

**Proposición.** Sean S⊂G y descomposiciones s=a_s b_s para s∈S con la propiedad de que si s,t∈S, s≠t, entonces no están simultáneamente en S ambos a_s b_t y a_t b_s. Se puede embeber G en un grupo H de orden 4|G| y extender s↦a_s a una permutación α de H de forma que, para todas las traslaciones U_h(x)=hx y sus conjugadas V_h=α⁻¹ U_h α,

    S ∩ U_h⁻¹ V_h U_h⁻¹ S = ∅             (h≠1 en H).                   (1)

El recíproco no requiere ampliar. Si se satisface (1), entonces a_s=α(s), b_s=α(s)⁻¹ s tienen la propiedad de los dos productos en H. En particular una familia de conjuntos S de densidad positiva con (1), en órdenes de cociente acotado, daría una respuesta afirmativa al 810. La imposibilidad de tal familia sólo descartaría este programa concreto.

**Prueba.** La condición (1) equivale a que nunca existan x,y con

    α(y)=h α(x),         h x∈S,         h⁻¹ y∈S,         h≠1.             (2)

Si x,y∈S, los dos elementos que se piden en S son precisamente a_y b_x y a_x b_y. Se deduce el recíproco y se descarta este caso en la otra dirección.

Sea H=G×F₂² y S situado en la capa de segundo componente cero. Sean e₁,e₂ los vectores coordenados. Definimos

    α(x,0)=(a_x,0) para x∈S,         α(x,0)=(x,e₁) para x∉S.

Es inyectiva pues las a_x eran distintas. La capa e₂ se envía por cualquier biyección a las plazas restantes de las capas de llegada 0,e₁. Enviamos cada una de las otras dos capas de origen por separado a una de las dos capas de llegada aún libres.

Si h tiene componente de capa c≠0, (2) requiere que x,y estén ambos en la capa c. Si c=e₂, sus imágenes difieren en capa por cero o por e₁. Si c≠e₂ sus imágenes están en la misma capa. En ambos casos falla la primera igualdad de (2). Si c=0, las dos entradas de origen han de estar en la capa cero y ser ambas activas o ambas inactivas. El primer caso ya se ha excluido. En el segundo, α(y)=h α(x) implica y=h x, imposible porque h x∈S e y es inactiva. □

## La matriz de retornos

Escribimos n=|H| y usamos las matrices de permutación en la convención e_x↦e_{hx}. Definimos

    L=E_h U_h⁻¹ V_h U_h⁻¹ .

Es estocástica simétrica por la sustitución h↦h⁻¹. La condición (1) es equivalente a

    ⟨1_S,L1_S⟩ = |S| / n

en producto escalar de suma. En particular el vector centrado prueba que, para d=|S|/n entre cero y uno,

    λ_mín(L) ≤ (1/n−d)/(1−d).

En un grupo binario cada sumando es una involución y sólo el del origen puede fijar un punto. Para expresar el operador en coordenadas de Walsh fíjese

    W_{uv}=n⁻¹ ∑_x (−1)^{u·x+v·α(x)}.

Si F es la matriz ortogonal de Walsh, entonces

    (F L Fᵀ)_{uv}= W_{u,u+v} W_{v,u+v}.                                 (3)

En efecto U_h se diagonaliza con signos (−1)^{u·h}, y V_h se conjuga por W desde esa diagonal. Al promediar en h sólo permanece el índice intermedio u+v. En particular la diagonal de (3) se anula fuera del origen, y el origen aporta el autovalor uno de las constantes. Es importante que W sea el cambio de base de una permutación de H.

La restricción al modelo de traslaciones en (1) está en que U y V son acciones regulares del **mismo** grupo. Para permutaciones de filas arbitrarias aún no se ha logrado imponer una relación de este tipo. La expresión (3) tampoco da por sí sola el control de los autovalores negativos.

## Verificación

Desde esta carpeta, ejecutar `python3 -B recurrencia.py`. El programa lee los testigos de [transversales.txt](../construccion/transversales.txt), verifica el par de cruces y comprueba la matriz de retornos en la ampliación por un factor cuatro. Para los casos binarios comprueba también (3), con aritmética entera. Se conserva la [salida](recurrencia.out).
