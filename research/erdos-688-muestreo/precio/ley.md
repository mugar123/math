# Las sumas determinan el coste de información común hasta un error sublogarítmico

Investigación de Erdős 688, 28–29 de diciembre de 2026. **Prueba escrita de autor.** Se usa la [notación del precio óptimo](informe.md) y la [definición de B1](../../erdos-688-revision-estrategia/b/informe.md). Todos los resultados hasta §5 valen para cualquier máscara diagonal con masa libre $`a\gt0`$. Los errores asintóticos se aplican si $`\liminf a\gt0`$.

## 1. Un problema de mezclas sobre la recta

Sea $`C_\gamma(\mu)`$ el ínfimo de $`I(X,Y;L)`$ sobre auxiliares finitos para $`(X,Y)\sim\mu`$ con $`I(X;Y\mid L)\le\gamma`$. En una mezcla $`\rho`$ de rectángulos admito ahora que la ley de sumas $`\pi_R`$ en cada rectángulo se cambie a una ley $`q_R`$, pagando divergencia. Defino

```math
 B_\gamma=\min E_\rho d_R,\qquad
 \sum_R\rho_R q_R=\mu_S,\qquad
 E_\rho D(q_R\Vert\pi_R)\le\gamma . \tag{10}
```

La minimización se hace sobre $`\rho`$ y todas las $`q_R`$ soportadas donde $`\pi_R\gt0`$. Se permiten repeticiones del mismo rectángulo. Se pueden fusionar por convexidad. La restricción es exacta para la suma. El problema es factible mediante puntos. Para $`1\le J\le m`$ entero, $`h=\lceil m/J\rceil`$ y $`H_m=\sum_{j\le m}1/j`$ se cumple

```math
 B_\gamma -\frac{2\log H_m-\log a}{\log n}
 \le \frac{C_\gamma(\mu)}{\log n}
 \le B_\gamma+\frac{\gamma+2\log J}{\log n}+\frac{8h}{am}. \tag{11}
```

Con $`J=\lceil\log n\rceil`$ y $`\gamma`$ acotada, el error es $`O_a(\log\log n/\log n)`$. Se conserva **la misma tolerancia**, incluso si es cero. El argumento usa que las parejas libres son uniformes dentro de cada diagonal de la caja.

## 2. De etiquetas a sumas

Dada una etiqueta $`l`$ con probabilidad positiva, sea $`Q_l`$ la ley de la pareja y sean $`\alpha_l,\beta_l`$ sus marginales. Descompongo $`\alpha_l\otimes\beta_l`$ en rectángulos uniformes como en [§2 de la primera nota](informe.md). Dado $`(x,y)`$ bajo $`Q_l`$, se elige el rectángulo con las probabilidades condicionales de esa descomposición dado $`(x,y)`$. La elección del lado de filas solo depende de $`x`$ y la del lado de columnas solo depende de $`y`$. Por tanto la esperanza del logaritmo del área sigue siendo al menos

```math
 H(\alpha_l)+H(\beta_l)-2\log H_m.
```

Al adjuntar el rectángulo mediante el mismo núcleo condicional a las dos leyes, su divergencia sigue siendo $`D(Q_l\Vert\alpha_l\otimes\beta_l)`$. Por la regla de la cadena, la divergencia media de las leyes condicionales respecto de la uniforme de cada rectángulo es a lo sumo esa cantidad. Al pasar a las sumas tampoco aumenta. Las leyes obtenidas promedian exactamente $`\mu_S`$ y son admisibles en (10). Promediando la cota de área, usando $`H(\mu)=2\log m+\log a`$ y $`H(X,Y\mid L)\le H(X\mid L)+H(Y\mid L)`$, se deduce la izquierda de (11).

## 3. De sumas a etiquetas sin aumentar la tolerancia

Para cada rectángulo de (10), una vez elegida la suma con ley $`q_R`$, se sortea una pareja uniforme entre las que tienen esa suma en $`R`$. La ley resultante $`Q_R`$ cumple

```math
 D(Q_R\Vert\mathrm{Unif}(R))=D(q_R\Vert\pi_R),\qquad
 H(Q_R)=\log|R|-D(q_R\Vert\pi_R).
```

Divido cada eje de la caja en $`J`$ intervalos de tamaño a lo sumo $`h`$. Añado a la etiqueta los dos intervalos que contienen la pareja. El nuevo rectángulo $`R'=A'\times B'`$ se obtiene por intersección. El descenso medio de entropía condicional es a lo sumo $`2\log J`$. La divergencia media respecto de la uniforme en los nuevos rectángulos no aumenta, por la regla de la cadena aplicada a los dos índices de intervalo. Esa divergencia domina la información mutua condicional porque la referencia es producto.

La decisión clave es **trasladar y aceptar por rectángulo**. En cada etiqueta nueva sea $`V`$ el conjunto de enteros $`v`$ tales que $`(A'+v)\times(B'-v)`$ sigue dentro de la caja. Contiene cero. Para una pareja concreta de suma $`s`$ en el rectángulo, todos sus desplazamientos posibles forman un intervalo de tamaño $`\ell_s=\min(s,2m-s)`$. Al exigir la inclusión del rectángulo completo, cada extremo pierde a lo sumo $`h-1`$ posiciones, porque ambos lados tienen diámetro a lo sumo $`h-1`$. En particular

```math
 |V|\le\ell_s\le |V|+2h.
```

Se acepta la etiqueta con probabilidad $`|V|/(|V|+2h)`$ y, al aceptarla, se añade a la etiqueta un $`v`$ uniforme en $`V`$ y se aplica la traslación. Para una pareja de entrada fija, la masa sin normalizar que llega a cada pareja de su diagonal es a lo sumo $`1/(|V|+2h)\le1/\ell_s`$. Como la suma original tiene ley $`\mu_S`$, la subprobabilidad de salida está dominada punto por punto por $`\mu`$. La masa perdida es a lo sumo

```math
 \delta\le\sum_s\mu_S(s)\frac{2h}{\ell_s}\le\frac{4h}{am}.
```

Se completa a $`\mu`$ exactamente, usando una etiqueta puntual para cada déficit. Las elecciones de aceptación y de $`v`$ son independientes de la pareja dada la etiqueta. Se conservan las entropías y la información mutua de cada componente aceptada, y las componentes de relleno tienen ambas cantidades nulas. La información mutua condicional media sigue siendo a lo sumo $`\gamma`$. En la entropía condicional media se pierden como máximo otros $`2\delta\log m`$. Así

```math
 H(X,Y\mid L)\ge E_\rho\log|R|-\gamma-2\log J-2\delta\log m.
```

Restando de $`H(\mu)`$ se obtiene la derecha de (11). Aceptar con una probabilidad dependiente de la pareja dentro del rectángulo habría requerido controlar la dependencia condicional que se introduce.

## 4. Precio diagonal sin cota de amplitud

Para $`\lambda\gt0`$ defino $`D_\lambda`$ como el mínimo de $`E_\rho[d_R+\lambda D(q_R\Vert\pi_R)]`$ imponiendo solo la restricción de suma de (10). Entonces

```math
 B_\gamma=\sup_{\lambda\gt0}(D_\lambda-\lambda\gamma),\qquad
 D_\lambda=\sup_f\min_R\left(d_R-\lambda\log E_{\pi_R}f\right), \tag{12}
```

con $`f\gt0`$ en el soporte de $`\mu_S`$, $`f=0`$ fuera y $`E_{\mu_S}\log f=0`$. Se interpreta $`-\log0=+\infty`$. El precio $`-\log f`$ puede tener ambos signos. El parámetro $`\lambda`$ ajusta el coste de la divergencia de las sumas.

Para la primera igualdad, $`B_\gamma`$ es una función convexa, no creciente y finita para $`\gamma\ge0`$, por mezcla. En $`\gamma\gt0`$ una pendiente de apoyo $`-\lambda\le0`$ da la igualdad al minimizar la función penalizada. Si es cero, basta aproximarla con $`\lambda\downarrow0`$, pues las divergencias finitas de (10) están acotadas por $`2\log m`$. En cero vale por compacidad tomando $`\gamma\downarrow0`$. La desigualdad en sentido contrario se obtiene evaluando cualquier mezcla admisible.

Para la segunda igualdad, Jensen da $`D(q_R\Vert\pi_R)\ge E_{q_R}\log f-\log E_{\pi_R} f`$. Recíprocamente, el mínimo penalizado, visto como función $`V(\sigma)`$ de la ley de sumas prescrita sobre el soporte libre, es convexo y finito por las etiquetas puntuales. En el punto interior relativo $`\mu_S`$ hay un plano de apoyo, es decir, un vector $`u`$ tal que $`V(\sigma)\ge V(\mu_S)+E_\sigma u-E_{\mu_S}u`$. Se puede centrar $`u`$. Para cualquier rectángulo y cualquier ley $`q`$ libre admitida en él,

```math
 d_R+\lambda D(q\Vert\pi_R)-E_q u\ge V(\mu_S).
```

Al minimizar en $`q`$ se obtiene $`d_R-\lambda\log E_{\pi_R} f`$ con $`f=\exp(u/\lambda)`$ sobre los libres y cero fuera, usando la ley proporcional a $`f\pi_R`$. Esto concluye (12).

### D1 implica B1 con la tolerancia original

Aquí se aprovecha que $`e^{-T}\ge e^{-1}`$ incluso en los ocupados. Para los precios acotados de la [primera nota](informe.md) se tiene

```math
 P(K,\eta)\le B_\gamma+\frac{2K}{3}(\gamma+3\eta). \tag{13}
```

En efecto, al restringir las filas y columnas a un rectángulo y aplicar dos veces Jensen como en §5, el valor a precio fijo es a lo sumo $`d_R-K\log E_{\pi_R}e^{-T}`$. Para $`0\le t\le1`$ la función $`\log(e^{-t}-1/3)`$ es cóncava. Su cuerda da

```math
 \log(e^{-t}-1/3)\ge\log(2/3)-3t,
```

pues $`(2/3)/(e^{-1}-1/3)\lt e^3`$ por $`2.7\lt e\lt2.72`$. La divergencia relativa respecto de la ley proporcional a $`(e^{-T}-1/3)\pi_R`$ da

```math
 E_{\pi_R} e^{-T}\ge
 \frac13+\frac23\exp\left(-D(q_R\Vert\pi_R)-3 E_{q_R}T\right)
 \ge\exp\left(-\frac23(D(q_R\Vert\pi_R)+3 E_{q_R}T)\right).
```

Promediar los logaritmos con una mezcla óptima de (10) y usar $`E_\rho E_{q_R}T=E_{\mu_S}g\le\eta`$ prueba (13). En particular, para $`K\to2000`$, $`\eta=10^{-6}`$ y $`\gamma=10^{-5}`$, **D1 implica**

```math
 \frac{C_{10^{-5}}(\mu)}{\log n}
 \ge .760-\frac{4000}3(10^{-5}+3\cdot10^{-6})-o(1)
 =.742666\ldots-o(1).
```

Así se obtiene B1 con margen en el coeficiente. La deducción usa solo la izquierda de (11).

## 5. Qué aportaría prohibir por completo las celdas ocupadas

Considero aparte la variante sin cota de amplitud de (12), con el mismo conjunto de funciones $`f`$,

```math
 P_\infty(K)=\sup_f\frac{-\log E\prod_{i,j}f(X_i+Y_j+1)}{k\log n}.
```

Con $`\Delta_m=2\log H_m/\log n`$ se tiene

```math
 B_{1/K}-\Delta_m\le P_\infty(K)\le D_K\le B_\gamma+K\gamma . \tag{14}
```

Para la parte superior se condiciona a que toda la muestra esté en $`R`$. Para cualquier matriz no negativa, el promedio de su producto en la cuadrícula es al menos la media de una entrada elevada a $`k^2`$. En efecto, al fijar las filas se obtiene la esperanza de una potencia $`k`$ del promedio de una columna de productos. Jensen quita la potencia exterior. Al promediar en las filas independientes queda para la columna el promedio de la potencia $`k`$ de la media por columna, y se aplica otra vez Jensen. Así se obtiene $`P_\infty(K)\le D_K`$ por (12). El último paso de (14) es inmediato por definición.

Para la parte inferior, $`P_\infty(K)`$ es el mínimo de $`D(Q\Vert Q_0)/(k\log n)`$ entre leyes de cuadrículas libres cuyo promedio de las leyes de sumas de sus $`k^2`$ celdas sea $`\mu_S`$. En efecto Jensen da una dirección. Para la otra se repite el plano de apoyo de §4 en la ley prescrita de sumas, factible para cualquier distribución libre usando cuadrículas constantes. Si $`u`$ es la pendiente centrada, minimizar

```math
 \frac{D(Q\Vert Q_0)}{k\log n}-\frac1{k^2}E_Q\sum_{i,j}u(X_i+Y_j+1)
```

sobre leyes de cuadrículas libres da el valor de la expresión que define $`P_\infty`$ para $`f=\exp(u/K)`$ en los libres. La identidad resulta al tomar la ley proporcional al producto de los $`f`$ respecto de $`Q_0`$.

Se simetriza un minimizador bajo las permutaciones de filas y de columnas y el intercambio de ambos lados. En (4) de la primera nota se aplican las identidades de entropía sin término de energía, ya que el coste es ahora solo la divergencia normalizada. Condicionando en cada prefijo, se usa para la celda siguiente la descomposición de §2 de esta nota. Promediando en los $`k`$ prefijos y en sus valores se obtiene exactamente $`\mu_S`$ porque todas las celdas tienen esa ley. La divergencia media de las sumas es a lo sumo $`k^{-1}\sum I_i\le1/K`$ y el coste de área es a lo sumo $`P_\infty(K)+\Delta_m`$. Esto da (14).

## 6. Comparación de los tres umbrales

Para una sucesión de máscaras con $`\liminf a\gt0`$ y el número $`b`$ de [§4 de la primera nota](informe.md),

```math
 b=\lim_{\gamma\downarrow0}\liminf_n B_\gamma
 =\lim_{\gamma\downarrow0}\liminf_n\frac{C_\gamma(\mu)}{\log n}
 =\sup_{C\gt0}\liminf_n P_\infty(K),\quad k=\lceil C\log n\rceil. \tag{15}
```

En (10), al volver a los rectángulos uniformes se comete un error en variación total de a lo sumo $`\sqrt{\gamma/2}`$ por Pinsker. Por tanto $`B_\gamma\ge F(A)-A\sqrt{\gamma/2}`$ para cada $`A`$. Recíprocamente, partiendo de una mezcla de ley $`\pi`$ a distancia $`\delta`$ de $`\mu_S`$, se retiene cada suma con probabilidad $`r(s)=\min(1,\mu_S(s)/\pi(s))`$ donde $`\pi(s)\gt0`$. En cada rectángulo se usa $`q_R=r\pi_R/z_R`$, con $`z_R=E_{\pi_R}r`$, y peso $`\rho_R z_R`$, omitiendo los términos nulos. Se completa el déficit con puntos. La divergencia media es a lo sumo

```math
 \sum_R\rho_R z_R\log(1/z_R)\le\sum_R\rho_R(1-z_R)=\delta,
```

mientras que el coste de área sube como mucho $`2\delta`$. Se deduce la primera igualdad de (15). La segunda es (11) y la última se sigue de (14), fijando $`C`$ antes del límite en $`n`$ y usando la monotonía de $`B_\gamma`$.

**Dictamen.** El muestreo de D1 con precios óptimos y constantes ajustables, el de cuadrículas totalmente libres con pesos de amplitud arbitraria y la información común de B1 con tolerancia positiva ajustable tienen el mismo umbral asintótico en (9) y (15). Una ley de sumas basta para capturar la información común en la escala principal. Para separar el caso crítico de Erdős 688 aún hace falta mostrar que en las máscaras aritméticas genuinas el umbral excede $`\beta`$, o demostrar una condición suficiente más débil usando cómo se generan los rectángulos bajos.
