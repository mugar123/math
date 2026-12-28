# Cuatro máscaras con pocas discrepancias

28 de diciembre de 2026. Argumento candidato para Erdős 810. Se combina [la cota por cocientes](energia_por_cocientes.md) con una muestra de filas común a todos los colores. La estimación permite unas pocas discrepancias en las sumas y no necesita que las marcas de las cuatro columnas sean del mismo color.

## Enunciado

Sea $A$ la matriz de ocupación de una tabla propia con $n$ filas y $M$ colores, en la que todo rectángulo completo tiene cuatro colores. Tomamos una familia $Y$ de $m\ge1$ columnas, cada una con al menos $\delta n$ marcas, $\delta>0$ fijo. Escribamos $v_y=A(\cdot,y)$ sobre un cuerpo cualquiera, con $y\in Y$. Se cuentan las columnas por sus índices aunque tengan máscaras repetidas. Para una cuádrupla ordenada $q=(y_1,y_2,y_3,y_4)\in Y^4$, sea
$$
      D(q)=\{x:(v_{y_1}+v_{y_2}-v_{y_3}-v_{y_4})(x)\ne0\}.
$$

**Teorema.** Si $T$ es una muestra uniforme de $k$ filas distintas, $1\le k\le n$, se cumple
$$
 \mathbb E_T\#\{q:D(q)\cap T=\varnothing\}
                       \le C_\delta M^2m^2\frac{\log^2(2k)}{k^2}.    \tag{1}
$$
En particular, para $0\le h\le n$ entero,
$$
 \#\{q:|D(q)|\le h\}
    \le C'_\delta M^2m^2 \left(\frac{h+1}n\right)^2
                           \log^2\left(2+\frac{n}{h+1}\right).      \tag{2}
$$
Cuando $M=O(n)$ y $m\gg n$, la fracción de cuádruplas con a lo sumo $h$ discrepancias es $O_\delta(((h+1)/n)^2\log^2(2+n/(h+1)))$, con dependencia adicional de las constantes de comparación de tamaños.

## Energía en la muestra

Para una medida no negativa $\mu$ con soporte finito en un espacio vectorial, pongamos $E(\mu)=\|\mu*\mu\|_2^2$, usando la convolución aditiva y la norma con medida de conteo. Esto cuenta las cuádruplas de igual suma con pesos multiplicados. Al aumentar los pesos la energía no disminuye. También
$$
             E\left(\sum_z\mu_z\right)^{1/4}
                       \le \sum_z E(\mu_z)^{1/4}.                   \tag{3}
$$
En efecto $\|\mu_z*\mu_w\|_2^2$ es el producto escalar de las autocorrelaciones de ambas medidas, de modo que está acotado por $\sqrt{E(\mu_z)E(\mu_w)}$. La desigualdad triangular sobre la suma de las convoluciones da (3).

Fijemos $T$. Para cada color $z$ tomamos las marcas de ese color en $T\times Y$. A cada una se le asocia la máscara de su columna restringida a $T$. Denotemos por $\mu_z$ la medida que da peso uno por cada una de estas $s_z$ marcas. Las máscaras de un color son distintas. En efecto dos máscaras iguales en filas marcadas por ese color darían las dos cruces. Más generalmente, en cualquier espacio afín de dimensión $d$ hay a lo sumo $(d+1)^2$ de esas máscaras. Basta tomar, en las filas y columnas de las marcas correspondientes, la submatriz $B$ con diagonal de unos tras reordenar. El producto entrada a entrada $B\circ B^\top$ es la identidad y tiene rango a lo sumo $\operatorname{rango}(B)^2\le(d+1)^2$.

Así [el teorema por cocientes](energia_por_cocientes.md) se aplica **con parámetro uno**, sin coste por el cociente entre $M$ y $k$. En los colores vacíos usamos energía cero. Como $s_z\le k$ y $\sum_zs_z\le km$, obtenemos
$$
 E\left(\sum_z\mu_z\right)
      \le K_1\log^2(2k)\left(\sum_z\sqrt{s_z}\right)^4
      \le K_1\log^2(2k) M^2 k^2 m^2.                                \tag{4}
$$
Cada columna $y$ con al menos $\delta k/2$ marcas en la muestra contribuye a la medida de (4) con al menos ese peso. Luego el número de cuádruplas que evitan $D(q)$ en $T$ y en las que las cuatro columnas cumplen este umbral está acotado por (4) multiplicado por $(2/(\delta k))^4$.

## Coste de las demás columnas

Fijada una columna, sea $L$ su número de marcas en $T$. Tras tomar $T$, elijamos un subconjunto conservando cada punto con probabilidad $1/2$ independientemente. La probabilidad condicional de no tomar ninguna de las $L$ marcas es $2^{-L}$. Dado el tamaño $b$ del subconjunto es uniforme sobre los de tamaño $b$ en las $n$ filas, de modo que la probabilidad de evitar todas las marcas de esa columna es a lo sumo $(1-\delta)^b$. Así
$$
       \mathbb E 2^{-L}\le (1-\delta/2)^k,\qquad
       \Pr[L<\delta k/2]\le\exp(-(1-\log 2)\delta k/2).
$$
Por unión, el número esperado de cuádruplas con alguna de esas columnas cuesta a lo sumo $4m^4$ veces la última exponencial. Se tiene $m\le M/\delta$ por la coloración propia en cada fila. Por ello el coste se absorbe en (1). Para (2), si $n/(2(h+1))\ge1$, elegimos $k=\lfloor n/(2(h+1))\rfloor$. Cada cuádrupla considerada evita las discrepancias en la muestra con probabilidad al menos $1-kh/n\ge1/2$. En el otro caso basta la cota trivial $m^4$.

## Paridades e información

Sobre el cuerpo binario, si después de escoger $T$ se toman bits $\alpha_x$ uniformes e independientes en $T$ y cero fuera, para cualesquiera números complejos $|w_y|\le1$ se obtiene por ortogonalidad
$$
    \mathbb E\left|\sum_{y\in Y} w_y(-1)^{\sum_x\alpha_x A(x,y)}\right|^4
                         \le C_\delta M^2m^2\frac{\log^2(2k)}{k^2}.  \tag{5}
$$
En la expansión sólo sobreviven las cuádruplas de (1) y el valor absoluto de cada coeficiente es a lo sumo uno.

Sobre cualquier cuerpo, para $Y_1,Y_2$ uniformes independientes entre sí y de $T$ se sigue que
$$
  H((v_{Y_1}+v_{Y_2})|_T\mid T)\ge
            2\log\frac{mk}{M\log(2k)}-O_\delta(1).
$$
En efecto, condicionado a $T$ la probabilidad de coincidencia con una copia independiente de la suma restringida es la cuenta de (1) dividida por $m^4$. El negativo del logaritmo de esta probabilidad es una cota inferior de la entropía, y aplicamos Jensen en $T$. Aunque se observe un conjunto aleatorio de sólo $n/(\log n)^a$ filas con $a\ge0$ fijo, si $m$ y $M$ son comparables con $n$ sólo quedan en promedio $O(\log\log n)$ nats de incertidumbre sobre la pareja. Esto no establece que se puedan recuperar las marcas ni los colores.

## Comprobaciones finitas

La [salida](verifica_energia_hamming.out) se reproduce con `python3 -B verifica_energia_hamming.py` en este directorio. El [verificador](verifica_energia_hamming.py) parte de tableros cíclicos de orden impar $n$ y trata de añadir las celdas en un orden aleatorio con semilla $810280000+n$, rechazando la que cause un conflicto. Comprueba en todas las muestras no vacías la contabilidad por color, las estimaciones mixtas de Cauchy, el peso mínimo de las columnas retenidas, el momento negativo del tamaño de una columna y la identidad de paridades para pesos uno. No se usa la enumeración como argumento asintótico.
