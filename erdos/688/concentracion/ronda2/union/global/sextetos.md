# Congruencias simultáneas que exige una cobertura

Fijamos c=9/25. En cada posición m ordenamos los primos incidentes de (n^c,n^b] como p₁<…<p_a y los de (n^b,n^(1−c)] como q₁<…<q_d. Llamaremos arista a un par (i,h) con p_i q_h ≤ n. Sus filas y columnas son iniciales, pues si (i,h) es arista, también lo es cualquier (i′,h′) con i′≤i y h′≤h. Denotamos por X_m el número de aristas y por w_m la redundancia total en m. Si a,d>0 se tiene a+d−1 ≤ w_m. En una cobertura y para n grande, ∑w_m ≤ 0.021651248 n por la cota precisa de capacidad de ColorTight.lean.

## Recuento de sextetos

Con b=89/200, la escalera de Eleven.lean da ∑X_m ≥ 0.0622 n. Sea Y_m el número de elecciones de tres filas y tres columnas tales que las nueve parejas sean aristas. Se tiene exactamente

    Y_m = ∑_{(i,h) arista} C(i−1,2) C(h−1,2).

Cada sexteto determina sus índices máximos, y la arista de esos máximos basta para exigir las nueve. La suma sobre m cuenta sextetos de primos distintos sin repetición, ya que tres primos admisibles no pueden incidir juntos en dos posiciones.

Puntualmente

    30 X_m − Y_m ≤ ∑_{i≤a,h≤d} (30−C(i−1,2)C(h−1,2))₊ ≤ (966/13) w_m.

Para verificar la última desigualdad basta examinar a,d entre 1 y 10. Cualquier fila o columna añadida por encima de ese umbral aporta a lo sumo 60, que es menor que 966/13. Si a o d es cero la desigualdad es inmediata. En el cuadrado 7 por 7 se alcanza la igualdad para la cota con partes positivas. Se puede reemplazar Y_m por min(Y_m,30 X_m). Resulta

    ∑ min(Y_m,30 X_m) ≥ 0.2571457255 n.

Por ejemplo, el modelo de clases independientes uniformes daría en esperanza para ∑Y_m/n el límite

    ∫_c^b log(u/c)^2 log((1−u)/b)^3 du/(12u) ≈ 0.00000485.

En esta integral se fija el exponente del mayor p y se suman los recíprocos de los otros dos primos inferiores y de los tres superiores sin orden. Se usa Mertens, las diagonales son o(1) al estar todos los primos por encima de n^c. El decimal para la esperanza es orientativo y no interviene en la prueba.

## Once primos con todas las congruencias cruzadas forzadas

Se puede exigir una propiedad adicional respecto a tener once incidencias. Con b=21/50, contamos aristas (i,h) con min(i,h)≥3 e i+h≥11. Sea Z_m su número. Cada una produce un conjunto distinto de once primos incidentes, con al menos tres de cada lado y **todos** los productos cruzados ≤ n. En efecto elegimos r=max(3,11−h) filas que terminan en la i y 11−r columnas que terminan en la h. Ambos índices máximos se recuperan del conjunto. Cada uno de esos conjuntos sólo se cuenta en un m.

Para las demás aristas vale

    12 (X_m−Z_m) ≤ 24 w_m + 7 a(a−1).

Basta verificar el número de casillas del rectángulo con min(i,h)<3 o i+h<11. Al superar la dimensión 10 cada fila o columna adicional aporta a lo sumo dos. El recuento de pares pequeños, sin elección de residuos, da ∑a(a−1)=(log²(b/c)+o(1))n. Por CRT y Mertens, para cualquier partición fija c=u₀<…<u_N=b,

    ∑ X_m/n ≥ ∑_{i=1}^N log(u_i/u_{i−1}) log((1−u_i)/b) + o(1).

Para cada primo de exponente en (u_{i−1},u_i] se incluyen los superiores con exponente en (b,1−u_i]. El error de contar suelos en cada rectángulo es O(n/log² n). Con N=128 intervalos iguales, el certificado da ∑Z_m≥0.0004 n para todo n suficientemente grande. Es una cuenta de conjuntos de once primos, no de posiciones.

## Alcance

Ambos recuentos se deducen de la combinación de las coincidencias forzadas con el coste total y, para los once primos, de los pares pequeños. No contradicen el modelo de barrera.md. Una estimación superior uniforme de las configuraciones truncadas que explotase las diferencias aritméticas reales entre posiciones sería información nueva.

El programa certificado.py comprueba las dos tablas finitas y los márgenes con fracciones. Para log x, x≥1, usa z=(x−1)/(x+1) y suma los k primeros términos de 2∑ z^(2i+1)/(2i+1). La cola se acota por 2z^(2k+1)/((2k+1)(1−z²)).
