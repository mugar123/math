# Dos listas distintas con permutaciones que transportan una matriz de Gram

27-XII-2026. Argumento de investigación sobre la construcción por [giros](../../../notes/signed-rotations.md). Se permite que las dos listas sean distintas, sin una cota sobre la dimensión. El transporte se exige en listas completas. Las marcas pueden limitarse a dominios arbitrarios de las permutaciones.

## Enunciado algebraico

Sean X,Y de tamaño n y p_i:X→Y biyecciones, de matrices P_i con P_i(x,p_i x)=1. Sea ν una ley sobre i y M_i un subconjunto del gráfico de p_i. Supongamos para dos constantes d,C>0 que

    E_i |M_i| ≥ dn,           Pr_i[(x,y)∈M_i] ≤ C/n     para todo (x,y).         (1)

Consideremos dos matrices reales simétricas G,H, con diagonal 1 y con G(x,u)≠1 para x≠u. Supongamos que existe una matriz B de filas X y columnas Y tal que para toda i de probabilidad positiva

    P_i H P_iᵀ = G,               B P_iᵀ + P_i Bᵀ = 2G.                         (2)

**Proposición.** El sistema (1), (2) es imposible para n suficientemente grande en función de d,C. No se precisa que G sea semidefinida positiva.

En la formulación con vectores se toman listas unitarias distintas dentro de cada parte, G,H sus matrices de Gram. Si q_i son ortogonales con q_i+q_iᵀ=2τI para un mismo τ≠0 e y_{p_i x}=q_i x, sirve B(x,y)=⟨x,y⟩/τ. Por tanto tampoco existen esas realizaciones. En particular la hipótesis (1) vale para al menos dn permutaciones de gráficos disjuntos y equiprobables, con C=1/d y todas las posiciones de los gráficos marcadas.

## Restricción a una órbita

Por (2), B(x,p_i x)=1 en todas las filas, estén marcadas o no. Identificamos Y con X mediante una de las p_i de probabilidad positiva. Podemos así suponer H=G y que todos los p_i pertenecen al grupo K que generan las permutaciones ahora obtenidas. Este grupo preserva G.

Alguna órbita W de K satisface E_i |M_i∩W²|≥d |W|. En efecto las marcas se reparten entre esas cajas. Como cada celda tiene masa a lo sumo C/n, resulta |W|≥dn/C. Se restringen las matrices y las permutaciones a W, conservando (1), (2), y se escribe m=|W|. Se utilizará la cota C/m. Se puede tomar uniforme en K a un elemento g, actuando transitivamente en W.

## Valores en las órbitas de parejas

Escribamos U(x,z)=Pr_i[(x,z)∈M_i] tras la restricción y elijamos

    η=d/2,       S_x={z∈W : U(x,z)≥η/m}.

Las entradas de B en S_x valen 1 en la fila x. Puesto que la masa total de U es al menos dm y cada entrada es a lo sumo C/m, la densidad media de S_x es al menos a=d/(2C)>0.

Muestreamos de manera independiente x uniforme en W y g uniforme en K y formamos el conjunto aleatorio gS_x. Para cada valor v de G fuera de la diagonal ponemos

    α_v=max_{z,y : G(z,y)=v} Pr[z,y∈gS_x].

Sea O_v una órbita de K sobre parejas ordenadas de W donde se alcanza el máximo. La probabilidad es constante en la órbita por invariancia de g. Las parejas de O_v tienen valor v. Cada punto tiene el mismo número m_v de vecinos salientes e igualmente m_v de entrantes por transitividad y doble recuento. En particular

    ∑_{x∈W} |O_v ∩ S_x²| = m² m_v α_v.                                       (3)

**Lema.** Se tiene ∑_v α_v≤C/η.

Para probarlo, consideremos la suma

    L=∑_v (1/m_v) ∑_{(x,u)∈O_v} E_i [1_{(x,p_i x)∈M_i} 1_{B(x,p_i u)=1}].

Dados x e i con z=p_i x, al variar u por los vecinos salientes de x en O_v, la columna y=p_i u recorre exactamente los vecinos salientes de z. Si z está en S_x se pueden contar al menos las columnas y que pertenecen a S_x. El peso de los índices con p_i x=z y la posición marcada es U(x,z)≥η/m. Por (3),

    L ≥ ∑_v η/(m m_v) ∑_{x∈W} |O_v∩S_x²| = η m ∑_v α_v.

En cambio, fijados u y z=p_i x, para cualquier término contado se obtiene por (2)

    B(u,z)=2G(x,u)−B(x,p_i u)=2v−1.

Esto determina v, y la condición (x,u)∈O_v deja a lo sumo m_v posibilidades para x. Cada una tiene masa de índices marcados a lo sumo C/m. Por tanto L≤m² C/m=Cm, como se quería. □

La selección de una órbita por cada valor v permite controlar el máximo en α_v aunque existan numerosas órbitas con el mismo valor. No se ha supuesto dispersión de p_i u en las posiciones sin marca.

## Una cota inferior de rango

Se procede por elección aleatoria dependiente. Sean γ=a⁸, t=⌊log(m)/(2 log(1/a))⌋. Se intersectan t muestras independientes de g S_x. El tamaño esperado de la intersección es al menos m a^t≥√m. El número esperado de pares distintos con α_{G(z,y)}<γ en ella es a lo sumo m²γ^t=O_{d,C}(m⁻²). Hay por tanto un conjunto R de al menos √m/2 puntos en el que todos los valores de G fuera de la diagonal están en

    Λ={v:α_v≥γ},                |Λ|≤k=⌈C/(ηγ)⌉.

En efecto se retira si hace falta un punto por cada pareja mala y se usa la esperanza de la diferencia de los dos conteos.

Puesto r=rango(G) en W, escribimos G(z,y)=⟨b_z,c_y⟩ con b_z,c_y∈ℝ^r por factorización de rango. Para z∈R, los polinomios

    Q_z(c)=∏_{λ∈Λ}(⟨b_z,c⟩−λ)

son linealmente independientes, puesto que la matriz de evaluaciones sobre los puntos c_y de R es diagonal con entradas no nulas. Aquí se usa que 1 no pertenece a Λ. Se obtiene

    √m/2 ≤ |R| ≤ binom(r+k,k) ≤ (r+k)^k.

En particular r≥m^{c(d,C)} para m grande y alguna constante c(d,C)>0.

## Una cota superior de rango

Denotemos la seudoinversa simétrica de G por G†. Sea Π=G†G la proyección ortogonal sobre la imagen de G. Por (2) con H=G, G† conmuta con todas las P_i. Por tanto la matriz

    F=(G†B+BG†)/2

satisface

    F P_iᵀ+P_i Fᵀ=2Π.

En particular F(x,p_i x)=Π(x,x). La proyección Π tiene traza r y es invariante bajo el grupo transitivo K, por lo que todas sus entradas diagonales son r/m.

Usamos la [cota de entropía en media cuadrática](../../../notes/swap-entropy.md) con las marcas de (1) y f=clip(F m/r) a [−1,1]. Esta función de recorte es impar y de Lipschitz 1. Los valores sobre cada gráfico son 1, de donde el parámetro de masa marcada es al menos d. Para R_i(x,y)=(p_i⁻¹ y,p_i x) se tiene en norma cuadrática normalizada

    E_i ||f+f∘R_i||₂² ≤ 4 (m/r)² · ||Π||_F²/m² = 4/r.

Se ha usado la norma de Frobenius sin normalizar en ||Π||_F. La cota de entropía da a la vez un mínimo de orden 1/(log m)^4, con constante dependiente de d,C. Así r=O_{d,C}((log m)^4), lo cual contradice la cota inferior. □

## Alcance

La prueba permite las marcas parciales y necesita el transporte (2) sobre los gráficos enteros. Si la isometría sólo describe los pares de una biyección parcial, la ampliación con puntos ficticios de la [formulación por intercambios](../../../notes/reflections.md) da la dispersión, pero no conserva las identidades (2). La prueba también usa un segundo miembro G común a todas las permutaciones. Las proyecciones variables de coordenadas fijas no satisfacen en general esta exigencia.
