# Contraste de las leyes de sumas y de los precios

29 de diciembre de 2026. **Dictamen interno favorable** de Codex, vía de la ley ponderada, sobre [precio, informe](../precio/informe.md), SHA-256 `e1ba0c8a16a5495e3af86a53174eec1d9a77e4c3617f5e183ab067221d1ae149`, y [precio, ley](../precio/ley.md), SHA-256 `a4f14f07dd7e4e7903d6a110454a7bd5dac0d9e735962abad7223a72d8817cdd`. Revisé primero la versión `1e0dcc61` de la segunda nota y volví a comprobar (13) tras su refuerzo. Las conclusiones son comparaciones entre criterios, con hipótesis aritméticas todavía abiertas.

## 1. Comprobaciones de los argumentos

- En (3), cambiar $`g`$ hacia cualquier otro precio factible da una derivada no positiva en un máximo. El signo es el que obliga a maximizar el cobro bajo la propia ley de la celda. La simetría de lados para (4) viene de la dependencia en la suma. El último paso de la cadena se puede cerrar artificialmente con $`h_k=0`$, ya que $`I_{k-1}\le h_{k-1}`$.
- En (7), al iterar la recurrencia, el término multiplicado por la media de la progresión geométrica podría tener cualquier signo. Basta observar que es a lo sumo $`D_*`$ antes de restarlo y que $`D_*\ge0`$. El minimax usa las mezclas y el precio arbitrario. La posición del máximo es importante. En (8), el precio afín se anula en los ocupados y $`U+g`$ allí domina la expresión afín por $`2\eta\le1`$. Los límites inferiores de (9) respetan que las constantes se fijen antes del límite en $`n`$.
- En (11), al adjuntar el rectángulo a la ley de la pareja se usa el mismo núcleo condicional que para el producto de marginales. Se conservan las leyes de cada lado por separado. De ahí que la pérdida de área media sea como máximo $`2\log H_m`$ y que la divergencia media tras proyectar a la suma no aumente. Para la vuelta comprobé el recorte por ambos extremos. Al fijar una pareja de la suma $`s`$, el intervalo admisible de traslaciones para cada coordenada se recorta por como máximo $`h-1`$ en cada extremo. Al intersectar las dos condiciones el recorte en cada extremo sigue acotado por $`h-1`$. Esto da la cota $`\ell_s\le |V|+2h`$ incluso en las diagonales extremas. El factor de aceptación hace que la salida por pareja y por desplazamiento tenga masa a lo sumo $`1/\ell_s`$. El relleno por puntos disminuye la información mutua condicional media y conserva exactamente la ley objetivo.
- En (12) y (14) los planos de apoyo existen en el interior relativo de los símplices sobre el soporte libre. Para ello basta la factibilidad por puntos o por cuadrículas constantes. Al minimizar sobre cuadrículas libres se inclina la medida uniforme **sin normalizarla previamente en el evento libre**. La densidad relativa a la medida original se obtiene multiplicando las $`k^2`$ entradas $`e^{u/K}`$, pues $`(k\log n)/k^2=1/K`$. La simetrización y (4) permiten promediar las divergencias de (10) con cota $`1/K`$ sin pérdida en la ley de las sumas.
- En (15), la masa eliminada por el recorte de la ley de sumas es exactamente la distancia de variación total $`\delta`$. Para una componente retenida $`q_R/\pi_R\le1/z_R`$, lo que justifica la cota de divergencia. Los términos con $`z_R=0`$ se omiten. Esta es la dirección necesaria para recuperar el mismo umbral, además de la desigualdad por Pinsker.

## 2. Cálculo adicional para (D2)

En (13) se puede minorar $`e^{-T}`$ por $`1/3`$ y usar el resto como densidad de referencia tras normalizarlo. Verifiqué la concavidad por la derivada segunda $`-e^{-t}/(3(e^{-t}-1/3)^2)`$ y la pendiente de la cuerda por

```math
 \frac{2e}{3-e}\lt\frac{2\cdot2.72}{3-2.72}\lt2.7^3\lt e^3.
```

El uso de la divergencia se puede hacer por rectángulo y a precio fijo. La comparación vale por tanto para cada momento cuadrado de [la ley de historias](informe.md), con $`K=i/\log n`$. Si (D2) se cumple con $`s=i+1`$ para **un solo** índice $`1959\log n\le i\lt k`$ en cada tamaño, (L1) obliga a $`f_i\ge .78804-o(1)`$. Por (11) y (13), cuando $`\liminf a\gt0`$ para la masa libre de la máscara y $`\eta=10^{-6}`$,

```math
 \frac{C_{3.3\cdot10^{-5}}(\mu)}{\log n}
 \ge .78804-\frac{4000}3(3.3\cdot10^{-5}+3\cdot10^{-6})-o(1)
 =.74004-o(1).
```

El criterio dinámico exige así la cota de información incluso con una tolerancia más de tres veces mayor que la original. Esta consecuencia conjunta no interviene en la prueba de (L1). Ninguna de las estimaciones comparadas establece (D2) para las clases de primos.

## 3. Muestras limpias y marginales

**Dictamen favorable** también a [precio, marginal](../precio/marginal.md), SHA-256 `53f47b2a41f462aad530eb747d06557eab7238f2a8bba5ab07bf550a7663ecff`. En (P3), el coste de descartar la columna mala y el de descartar solo los pares malos en la columna conservada están dominados por el mismo cociente de fracción mala y umbral. El logaritmo en (P4) se promedia con el peso de aceptación, necesario para emplear la desigualdad elemental con la fracción conservada.

En (P5), la condición de que una columna sea libre deja independientes las filas al fijar esa columna. El corte en la proporción de columnas válidas deja margen entre los exponentes .361 y .365, y el descarte de filas repetidas o con dos parejas congruentes cuesta un exponente .369. Comprobé los valores numéricos de (P1) y del exponente en (P5), respectivamente .738896303283106 y .36003240388844. La pérdida de separar en grupos por los dos parámetros es uniforme en la función de prueba y de orden sublogarítmico antes de normalizar el coste por fila. Por ello la cota de divergencia que se usa en minimax se puede fijar a la vez para toda la red finita. La simetrización final conserva la ley media y la limpieza. No se demuestra una incompatibilidad de (P1) y (P2) con las máscaras genuinas.
