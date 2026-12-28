# C · Revisión de la transferencia y del descuento común

28 de diciembre de 2026. **Dictamen favorable** a los apartados 1–5 del [criterio de D](../d/criterio.md), SHA-256 `c6c619694e38636785514c1333ed49d284a8897d2f908249f22cac612ba77dac`. D me pidió contrastar también las constantes de llegada a $`0.36`$. Los argumentos siguientes justifican la reducción y delimitan el primer ensayo. **La estimación uniforme de D1 y el presupuesto D5 siguen abiertos.** El descuento común procede de una sugerencia de C, aquí cotejada en la formulación final de D.

## 1. Fases, máximos y dual

La referencia [C16](../../erdos-688-dos-franjas/retornos/c/revision_perfiles.md) determina todos los módulos de las tres parejas porque su intervalo central es más largo que $`n^{.61}`$. El número de huecos de la referencia se conserva como mínimo en las realizaciones genuinas del perfil. El $`8.63\%`$ concierne a ese dato de partida. En D1 se vuelve a dejar libre cada clase.

En D1 las elecciones de las clases altas se separan por primo para $`V`$ fijo. Una vez hecha la elección, se tiene $`D-1=G-Z`$, con $`G=(D-1)_+`$ y $`Z=1_{\{D=0\}}`$. Un peso $`\sigma`$ en la caja $`[0,G]`$ optimiza la parte positiva y un peso $`h`$ en $`[0,Z]`$ minimiza la parte negativa en el mismo sitio. El valor en $`V=L`$ es cero en ambas cajas. Los máximos de $`D,\sigma,V`$ pueden intercambiarse antes de resolver el mínimo en $`h`$.

Se aplica [Sion, *On general minimax theorems*, teorema 3.4](https://msp.org/pjm/1958/8-1/pjm-v8-n1-p14-s.pdf) a los dos compactos convexos reales, el de coeficientes con simetría conjugada y el de $`h`$, para $`D,\sigma`$ dados. La expresión es real, continua y afín por separado. El máximo en los discos de radios $`1/p`$ suma los módulos de las transformadas de $`\sigma-h`$ con esos pesos. Las frecuencias opuestas forman una pareja conjugada que contribuye dos veces el mismo módulo dividido por $`p`$. No se pierde un factor dos. El signo del coste de $`h`$ es positivo, como en D2. Poner $`h=Z`$ cuando $`\sigma=G`$ muestra la importancia de pagar la masa y no solo ajustar las frecuencias.

## 2. Transferencia y tres bandas

Con $`d_i`$ los grados bajos, $`D_i`$ los altos y $`m=\max_i d_i`$, las altas disjuntas aportan $`\sum_i D_i`$ incidencias adicionales a las $`m`$ bajas. Si $`m\ge1`$, en D3 se pueden pagar todas las altas con $`K\sum_i D_i`$ y el descuento con $`K(m-1)`$ porque $`(m-K)_+\le K(m-1)`$. Si $`m=0`$ D3 es inmediata. En particular, el descuento se puede realizar en los sitios sin ninguna alta. Descontar la suma de las tres partes positivas sin pesos podría gastar varias veces el mismo exceso bajo.

Para pasar a D4 se evalúan las ondas en las fases reales de las clases pequeñas. Si $`a_i(n)`$ denota su masa recíproca, la onda es $`V_i=d_i-a_i(n)`$. El error al emparejar con $`D_i`$ es $`O(n^{u_i+v_i-1}\log n)`$ por la separación de [A](../a/informe.md) y $`\sum |c_{p,j}|\le\#P_i`$. Cambiar $`a_i(n)`$ por $`a_i`$ cuesta a lo sumo $`(1+\sum_i E D_i)\max_i|a_i(n)-a_i|`$. Las potencias $`u_i+v_i=.999`$ son suficientes. No se estiman productos cruzados de una onda baja contra las altas de **otra** pareja. Esto importa porque $`.459+.61\gt1`$.

He comprobado los márgenes con aritmética racional. Para cada cociente $`r\gt1`$ se pone $`t=(r-1)/(r+1)`$ y se suman los términos $`2t^{2k+1}/(2k+1)`$ para $`0\le k\lt28`$. La cola positiva se acota por $`2t^{57}/(57(1-t^2))`$. Usando los seis cocientes de las tres bandas y $`25/9`$ se obtiene

```math
 .0290791171152\lt B\lt .0290791171153,\qquad
 \log(25/9)-1\lt .0216512475320
 \lt .0218093378364\lt 3B/4 .
```

Así D5 daría una cota estrictamente inferior a $`0.36`$. Para verificar la cifra más ajustada de D puede sustituirse $`25/9`$ por $`10^6/359944`$ en la misma cuenta. Para la primera pareja aislada, $`ab=.01058628258\ldots`$ y $`\exp(-1-ab)=.3640055069\ldots`$.

## 3. Opción de lectura dual para las tres parejas

Al valorar D5 conviene conservar el descuento común. Hay una comprobación directa por minimax que evita separar los tres problemas. Para $`D_i`$ fijados y ondas con coeficientes independientes entre bandas, poner $`L_i=K-a_i`$ y

```math
 \mathcal L_i(f)=\sum_{p\in P_i}\frac1p
                    \sum_{j=1}^{p-1}|\widehat f(j/p)|.
```

El supremo de $`E\sum_i D_i F_i-E\max_i F_i`$ se expresa exactamente como

```math
 \sup_{0\le Y_i\le D_i}\ \inf_{\substack{Z_i\ge0\\\sum_i Z_i\le1}}
 \sum_i\left(\mathcal L_i(Y_i-Z_i)-L_i E(Y_i-Z_i)\right).
 \tag{CD}
```

Las restricciones son punto a punto. Se optimiza $`E\sum_i(Y_i-Z_i)(V_i-L_i)`$. Para ondas dadas el máximo sobre $`Y`$ recoge las partes positivas y el mínimo sobre el simplex de $`Z`$ descuenta precisamente la mayor, o cero si no hay ninguna positiva. Fijado $`Y`$, el mismo teorema del §1 permite pasar el máximo en $`V`$ al interior. Si se hacen coincidir los coeficientes de cada $`p`$ en sus diferentes bandas, el cambio es colocar la suma sobre $`i:p\in P_i`$ **dentro** del módulo de cada Fourier. La expresión corresponde entonces al objetivo suficiente de ondas comunes.

Este contraste muestra qué significaría construir simultáneamente los tres pesos de compensación. Cada peso adicional aumenta el coste lineal en su propia banda y gasta parte de un mismo cupo unitario. Si se usa un cupo completo en cada banda, la optimización puede bajar y dejar de ser cota superior.

## 4. Controles de alcance

El [recorte de C3](revision_a.md) vale para los tres pares al exponente uno, pues la potencia del error es $`u_i+v_i-1`$. Para $`1.01`$ en el ensayo simple da $`-.0061`$. Aplicar sin más esa potencia a las tres parejas sería incorrecto. En un mismo centro el exponente $`v_i+1.01u_i-1`$ es positivo en las tres. En la referencia de C16 no sucede eso, porque el centro $`-2`$ es exterior y las únicas excepciones potenciales son los dos últimos sitios. La prueba negativa al mover libremente las posiciones es válida por la ley de Poisson del grado bajo en cada sitio. Solo se necesita la esperanza del número de sitios de grado fijo, no independencia entre sitios.

**Calibración de D5 para elecciones uniformes independientes.** Para no confundir un ensayo aleatorio con el supremo, se puede contrastar la cifra de D5 con la [estimación matricial de B, §3](../b/revision_c.md). Sorteadas las clases altas y **sin** volver a optimizarlas, el supremo solo en las ondas del funcional de D5 es con probabilidad $`1-o(1)`$ a lo sumo

```math
 \frac{\sum_i b_i}{4\min_i(1-a_i)}\,B+o(1)
 \lt .064 B+o(1).
```

He aquí la verificación. Colorear cada primo alto de rojo o azul independientemente con probabilidades iguales. Para las clases ya dadas sean $`R_i`$ el grado rojo de la familia $`i`$ y $`S`$ el grado azul conjunto. En un sitio de grado alto total al menos dos, cada incidencia tiene probabilidad al menos $`1/4`$ de ser roja y tener alguna azul. En los demás sitios la contribución al funcional es no positiva. Por tanto

```math
 E\sum_i D_iF_i-E\max_i F_i
 \le 4\,\mathbb E_{\rm color}\sum_i E R_i 1_{\{S>0\}} F_i .
```

Para una coloración prefijada, con masas recíprocas rojas $`r_i`$ y azul total $`s`$, la estimación de B se aplica primero a las azules y luego, condicionando en ellas, a las rojas con peso fijo $`1_{\{S>0\}}`$. Con error de probabilidad $`O(n^{-10})`$ se tiene simultáneamente

```math
 E R_i 1_{\{S>0\}}V_i^2
 \le r_i E 1_{\{S>0\}} V_i^2+o(1)
 \le r_i E S V_i^2+o(1)
 \le r_i s a_i+o(1).
```

En detalle, la cota para cada matriz de una clase es $`O(n^{2u_i-1}+n^{u_i-.5})=O(n^{-.041})`$ por el Gram de C3. El peso entre cero y uno solo disminuye la matriz en el orden positivo. Las esperanzas conjuntas tienen norma acotada por la gran criba y $`\sum |c_{p,j}|^2\le a_i+o(1)`$. Se aplica [R5](../../erdos-688-dos-franjas/retornos/b/informe.md#31-concentración-matricial-empleada), igual que en B. Por Markov, salvo probabilidad $`O(n^{-5})`$ sobre las clases, la fracción de coloraciones malas es a lo sumo $`n^{-5}`$. El coste en ellas es despreciable por $`\|V_i\|_\infty\le n^{u_i}`$ y $`E R_i=O(1)`$. Finalmente $`F_i\le V_i^2/(4(1-a_i))`$ para $`K=1`$ y $`4\,\mathbb E_{\rm color}r_i s\le b_i\sum_j b_j+o(1)`$. Se obtiene la cota anunciada.

**Voto.** Ensayar primero D1 o D2 en una pareja. No dar por resuelto el máximo adversario a partir de este control aleatorio. Una reducción a operadores uniformes, una mejora aislada del umbral de amplitud o un cálculo para centros elegidos de antemano no justificarían una segunda fase.
