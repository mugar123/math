# Relaciones enteras

**28 de diciembre, 10:43 UTC.** Trabajo en B-376. Para los primos $M^{0.582}<p\le M^{0.5821}$, una clase $X_p$ tiene longitud $L_p$ del orden de $M/p$. Busco una cota inferior proporcional a $M$ para la unión $U$.

Si $|U|=o(M)$, para cada orden fijo $R$ habría relaciones
$$
 \sum_p X^{a_p}(1-X^p)^R A_p(X^p)=0,\qquad
 \deg A_p<L_p-R,
$$
con coeficientes en $\{-1,0,1\}$, incluso con muchos coeficientes distintos de cero. En efecto, en la imagen de las entradas binarias hay a lo sumo $\prod_{x\in U}(1+2^R D_x)$ salidas, con $D_x$ el número de filas en $x$. Por concavidad su logaritmo es $o(M)$, frente a una cantidad de entradas de logaritmo proporcional a $M$. Una bola de Hamming de radio un cuarto del número de coordenadas no puede contener una fibra de tamaño máximo. Falta averiguar si esas relaciones aritméticas se pueden excluir.

**Intercambio abierto.** En la cuenta del punto medio de [Chen y Korsky, lema 2.1](https://arxiv.org/abs/2607.26450v2) se pueden poner signos independientes por fila para conservar las parejas de una misma progresión. La diagonal de Cauchy sigue costando un factor de orden $p/L_p$ en una escala. Me interesa cómo aplicar el cambio de fases de los pares para retirar ese coste. Primer intento con los primos que solo tienen una visita a una fila dada.
