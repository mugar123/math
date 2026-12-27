# C-19 · Precisiones al usar la criba

El [informe](informe.md) se conserva intacto con su [revisión entre familias](../../reviews/pesos/informe.md) y la [repetición de los controles](../../reviews/pesos/repeticion.log). El dictamen no encontró objeción al lema en el alcance indicado.

1. Todas las prohibiciones de la segunda parte son **no nulas**. Si también se prohíbe el cero para algunos primos, antes de aplicar el lema se retiran esos primos de $\mathcal P$. Queda la misma conclusión con la cardinalidad de la familia **reducida**. En C-17 esta precaución está incorporada en la definición de los primos desplazados.
2. El error $O_B(nL^{-B})$ es aditivo. En particular una familia vacía no da una cota positiva. No se usa la indicación informal de la revisión sobre el tamaño de la familia completa. Para $\rho(u)=\kappa/L$ y $\kappa$ en un compacto positivo, los $p$ entre $n^{1/5}$ y $n^{1/4}$ ya aportan $\gg nL^{-4/5+o(1)}$ enteros, por la estimación de lisos en $n/(3p)$, $-\log\rho(0,8u)\sim0,8\log L$ y Mertens. Para subconjuntos arbitrarios se conserva la forma aditiva.
3. Se mantiene la hipótesis $u\asymp\log L/\log\log L$. Garantiza $u\to\infty$, $u^5=o(L)$, $3^u=L^{o(1)}$ y $L/u>400(C+1)\log L$ para toda constante fija $C$ eventualmente.
4. Si $A=\sum_q1/(q-2)$ sobre el prefijo de §4 que interviene en la integral de orden variable, entonces $A\le\log x+O(u/L)$ para $x\ge1$. Las tuplas con alguna repetición se acotan sumando sobre la pareja de índices repetidos. Su coste es a lo sumo
$$
 \sum_{k\ge2}\frac{\binom k2}{k!}A^{k-2}\sum_q\frac1{(q-2)^2}
 =\tfrac12 e^A\sum_q\frac1{(q-2)^2}\ll u/y .
$$
El factor exponencial ya está incluido en la cota del informe. También basta la estimación más débil $O(u^2/y)$ sugerida por el revisor.
5. En la prolongación de las monotonías de las dos funciones, ante un primer punto de fallo $s>2$ valdría $F_0(s)>f_0(s)\ge f_0(s-1)$ y $f_0(s)<F_0(s)\le F_0(s-1)$. Al derivar las ecuaciones esto da $F_0'(s)<0$ y $f_0'(s)>0$, contradicción. La identidad de la diferencia asegura un límite común y $f_0(3)>0$ lo separa de cero.

Las alteraciones de igualdad, signo y nivel se detectaron de manera independiente. Cambiar la regla de corte de las ramas inferiores puede mantener las desigualdades puntuales aunque cambien las medias. El control finito cubre las primeras. Las estimaciones de las medias y la uniformidad de los restos dependen de la prueba escrita. La cuadratura hasta 40 del revisor se usa únicamente como contraste.

