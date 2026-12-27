# La configuración de cuatro ternas, eliminación y restricciones de perfiles

27 de diciembre de 2026. Convenciones y lemas auxiliares para el problema 810.

## 1. Qué configuración prohíbe exactamente 810

En un grafo bipartito propio con partes $X,Y$ y colores $Z$, sustituir una arista $(x,y)$ de color $z$ por la terna $(x,y,z)$. El sistema $H$ obtenido es lineal, pues dos coordenadas siempre determinan la tercera. A la inversa, cualquier sistema lineal tripartito con una coordenada por parte da un grafo bipartito propio. Las reducciones desde un grafo general se detallan en [el plan](../PLAN.md) y [la nota de límites](../orquestador/graphon.md).

Con $A$ la proyección a $X\times Y$, 810 prohíbe exactamente

$$
 (x,y,z),\quad(x',y',z),\quad(x,y',z_1),\quad(x',y,z_2)
 \tag{F}
$$

para $x\ne x'$, $y\ne y'$. Por linealidad $z_1,z_2$ son distintos de $z$, pero pueden ser iguales entre sí. Sólo la parte $Z$ se distingue como color.

**Clasificación.** Cuatro ternas distintas de un sistema lineal tripartito ocupan a lo sumo siete vértices exactamente cuando forman una configuración (F), permitiendo permutar los nombres de las tres partes.

En efecto, si un vértice pertenece a las cuatro ternas, las dos coordenadas restantes de éstas son todas distintas en cada parte, dando nueve vértices. Si pertenece a tres ternas, éstas ya ocupan siete vértices y la cuarta usa un vértice nuevo en la misma parte. Por tanto cada grado es a lo sumo dos. Como se cuentan doce incidencias, cada parte contiene al menos dos vértices. Las únicas distribuciones posibles con a lo sumo siete son $(2,2,2)$ y $(2,2,3)$, salvo permutaciones. Las dos partes de tamaño dos forman una cuadrícula completa porque no se repiten parejas. La tercera contiene un símbolo doble, necesariamente en diagonal. Esto prueba la clasificación.

La diferencia entre las dos prohibiciones ya se ve en un camino de cuatro aristas con colores alternos. Sus ternas son $(x_0,y_1,a),(x_1,y_1,b),(x_1,y_2,a),(x_2,y_2,b)$. Usan siete vértices pero el grafo no contiene cuadrilátero. Este ejemplo se documentó también en el [hilo 879 de Davis y Codex](https://github.com/1337isnot1337/solved-conjectures/issues/879). Así, invocar simplemente una versión de Brown–Erdős–Sós que fuerza cuatro ternas sin especificar la parte repetida deja una laguna.

## 2. Criterio suficiente de eliminación por tetraedros

Sea $H$ como arriba. Considérense cuatro conjuntos $A_0,B_0,C_0,D_0$ de tamaño a lo sumo $N$ y funciones parciales

$$
 X_1(b,d),\ X_2(a,c)\in X,\qquad
 Y_1(b,c),\ Y_2(a,d)\in Y,\qquad Z_0(c,d)\in Z.
$$

Forma parte de $S\subset A_0\times B_0\times C_0\times D_0$ cada cuádrupla en que estén definidas todas las funciones y

$$X_1=X_2,\qquad Y_1=Y_2,\qquad (X_1,Y_1,Z_0)\in H.$$

Si la multiplicidad de cada una de las cuatro proyecciones triples de $S$ está acotada por una constante $M$, entonces la ausencia de (F) obliga a $|S|=o(N^3)$ para $N\to\infty$ con $M$ fijo.

**Prueba.** Tómese el hipergrafo cuatripartito de las cuatro proyecciones triples de $S$. En todo tetraedro, las caras $bcd$ y $acd$ garantizan $(X_1,Y_1,Z_0),(X_2,Y_2,Z_0)\in H$. Las caras $abd$ y $abc$ garantizan que las dos parejas $(X_1,Y_2)$ y $(X_2,Y_1)$ tienen aristas en la proyección de $H$. Si las dos primeras ternas son distintas se obtiene (F). Si coinciden, la cuádrupla pertenece a $S$. Por tanto el conjunto de tetraedros es exactamente $S$ y tiene tamaño a lo sumo $MN^3$. Por el lema de eliminación de tetraedros se pueden destruir borrando $o(N^3)$ caras, cada una de las cuales pertenece a lo sumo a $M$ tetraedros. Se sigue $|S|=o(N^3)$.

Por ejemplo, para un cuadro parcial con etiquetas $x+y$ en un grupo abeliano, se puede tomar $X_1=b+d$, $Y_1=c-b$, $X_2=a+c$, $Y_2=d-a$, $Z_0=c+d$. La igualdad se reduce a $a=b+d-c$. La cuarta coordenada es única dados los tres parámetros restantes. Cada pareja $(x,y)$ genera $N$ cuádruplas. El argumento contiene aquí el caso conmutativo del [teorema 5 de Solymosi](https://arxiv.org/abs/1309.0133).

**Obstáculo.** El criterio no da tales funciones para un sistema lineal arbitrario. La cara $bcd$ ya exigiría que la operación latina en $X_1(b,d),Y_1(b,c)$ devolviese $Z_0(c,d)$ para una proporción positiva de todas las ternas $(b,c,d)$. La linealidad por sí sola no produce esta factorización. La abundancia de tales representaciones con un grado de libertad adicional es justamente la parte que habría que demostrar.

## 3. Separación de filas y de colores

Sea $N_x\subseteq Y$ la vecindad de una fila $x$ y $C_x\subseteq Z$ su paleta. Para cualesquiera dos filas distintas se tiene

$$
 |C_x\cap C_{x'}|\le |N_x\triangle N_{x'}|.
 \tag{2}
$$

En efecto, para cada color común deben faltar al menos una de las dos cruces, de modo que alguna de las columnas correspondientes pertenece a la diferencia simétrica. Las columnas así elegidas para colores distintos son distintas, por pertenecer a la vecindad de exactamente una de las dos filas. El mismo resultado vale en columnas.

Si las filas tienen grado al menos $\delta n$ y $|Z|\le Cn$, una bola de radio $\delta^2 n/(4C)$ en distancia de Hamming sobre sus indicadores contiene a lo sumo $2C/\delta$ filas. Para $k$ filas de esa bola cada intersección de paletas tiene tamaño a lo sumo $\delta^2 n/(2C)$. Si $t_z$ cuenta las filas en que aparece $z$ y $T=\sum_z t_z$, Cauchy–Schwarz da

$$T^2/(Cn)\le \sum_z t_z^2\le T + k(k-1)\delta^2 n/(2C).$$

Como $T\ge k\delta n$, resulta $T^2/(2Cn)\le T$, y la cota. Este enunciado cuantifica por qué una fila casi repetida no puede representar una clase de tamaño creciente a densidad fija.

Una restricción análoga para las extensiones a permutación de clases cromáticas se usa en [energia.md](energia.md). La separación de las filas no obliga por sí sola a que las composiciones de las permutaciones estén concentradas.

## 4. Pruebas y experimentos distintos

En [mezcla.md](mezcla.md) se deduce una cota cúbica para familias con mezcla de pares relativa a los invariantes de una acción de grupo. [Extensiones](extensiones.md) desarrolla dos formas de heredar esa cota. [Lie](lie.md) cubre discretizaciones métricas regulares. Son teoremas condicionados a hipótesis adicionales, sin afirmar una clasificación exhaustiva.

Los controles finitos de signos, normalizaciones y direcciones de las composiciones se ejecutan con

```bash
python3 verifica.py | tee verificacion.txt
```

La semilla es 810271226. Se usan sólo módulos de la biblioteca estándar y cuentas enteras para las aserciones. Los valores decimales se imprimen únicamente como resumen. El programa no forma parte de las demostraciones.
