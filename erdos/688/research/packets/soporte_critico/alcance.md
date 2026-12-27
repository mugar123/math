# B-189 · Alcance tras la revisión independiente

26 de diciembre de 2026. Acepto el [informe de autor](informe.md) §§1–7 como prueba escrita en el proyecto. El [dictamen independiente](../../reviews/soporte/dictamen.md) reconstruyó la estimación y examinó las hipótesis. Se verificaron las [huellas](../../reviews/soporte/dictamen.sha256), los [metadatos de la consulta](../../reviews/soporte/registro.json) y el [control racional](verificar.py), incluido el fallo provocado. La consulta se pidió a Opus 5.6. El registro de uso cita también las versiones 5.5 y 5. Esta prueba probabilística no está formalizada en Lean.

## Resultado

En una franja fija de exponentes $(u,v]\subset(1/e,1/2)$ usamos las notaciones del informe. Se incluyen primos independientemente con probabilidad $\beta=n^{-(1-v)/2}$ y se escribe $m=n^{(3v-1)/2}$. Se aceptan (1) y (2) para **el máximo** $J(C)$ de posiciones de grado tres con las restricciones de §1 sobre una parte de los primos sorteados, con clases libres. Se admiten también los vetos de §4 bajo las condiciones allí declaradas.

El teorema exige hallar para cada tamaño suficientemente grande una cota sobre ese máximo para conjuntos de probabilidad al menos $\exp(-o(n^{u-(1-v)/2}))$. Puede bastar una fracción inversamente polinómica. Dentro de cada muestra que cumpla el tope, éste debe valer para toda elección admisible de las clases. El coste de considerar todas las asignaciones expuesto en el dictamen es una advertencia sobre una posible técnica. No impide usar una cota de unión si se consigue un error bastante menor para cada asignación. El error exponencial de (1) corresponde a la deducción necesaria partiendo de un solo perfil libre fijado para cada tamaño.

* Si $4u\ge 1+v$, un déficit fijo en la suma de las capacidades por etiqueta, para alguna $\kappa>0$ fija, implicaría una mejora estricta de $1/e$. Al comparar con la capacidad efectiva de la muestra se tiene en cuenta también (11).
* En $(0{,}37,0{,}495]$ para $\kappa=5/2$, las cotas $J(C)\le (1/38+o(1))m$ y $J(C)\le(1/39+o(1))m$ con la probabilidad indicada darían respectivamente límites superiores estrictamente menores que $0{,}36$ y $0{,}3599$. En esta banda $m=n^{0{,}2425}$. Aquí se ha cargado el coste de restringir productos según §2.1.
* Estas cotas siguen abiertas. La [variante de grado tres de la ronda 22](../listas_intervalo/alcance.md) y el [criterio formal de las listas](../../../MenuTarget.lean) son distintos.

Para (13), se toma una sucesión de tolerancias tendiendo a cero por un argumento diagonal. Por ejemplo, para cada entero $j\ge1$ se escoge un tamaño creciente desde el que los fallos de (1) y (11) con tolerancia $1/j$ sumen a lo sumo $1/j$. Se usa esa tolerancia hasta el siguiente tamaño. Las podas de grado mínimo de §5.2 se deducen bajo $w_*\to0$ con probabilidad tendente a uno. Para inferir $\liminf w_*>0$ mediante su exclusión habría que descartar **toda** subsucesión con $w_*\to0$. En §5.3 la afirmación sobre relaciones prohibidas tiene también probabilidad tendente a uno. La estimación exponencial de (1) sí se puede usar condicionada a la ausencia de relaciones, pagando la división por la probabilidad del evento condicionante.

## Correcciones a las cifras del dictamen

El informe usa desigualdades racionales correctas. Las aproximaciones del §6 del dictamen tienen errores. Los valores que gobiernan la decisión son
$$
 s=\log(99/74)=0{,}29105475693042\ldots,\qquad
 b_0=0{,}00010135394626\ldots .
$$
Definiendo $A=s^2-6b_0$ y $w_j=((5/2)A-3/j)/6$, resultan $w_{38}=0{,}02188575020\ldots$ y $w_{39}=0{,}02222313211\ldots$. Para los huecos, el límite inferior que se obtiene para $3J/m$ antes de restar una tolerancia es $0{,}08023438444\ldots$ y para $J/m$ es $0{,}02674479481\ldots$. En el [programa](verificar.py) se certifican $w_{38}>0{,}0218857$, $w_{39}>0{,}02222$ y los márgenes exponenciales con la serie en $(t-1)/(t+1)$ hasta el grado 15 para el logaritmo y la suma hasta grado 10 para la exponencial. Se prescinde de los redondeos intermedios del revisor.

En el argumento adicional del revisor para optimizar $\kappa$, la igualdad $c_\kappa=4\kappa-4$ solo se usa como igualdad en $[5/2,7/2]$. Para justificar el máximo global, cuando el numerador es positivo, se puede usar $c_\kappa\ge3\kappa-3/2$ hasta $5/2$ y $c_\kappa\ge4\kappa-4$ a partir de ahí. El numerador positivo exige $\kappa>3/(jA)>1/2$. El primer cociente mayorante es creciente porque $9/j>3A/2$ y el segundo decrece porque $12/j<4A$, para $j=38,39$. Las dos rectas son exactas en $5/2$. El cociente en $7/2$ con $j=38$ es $0{,}0215419\ldots$. La elección efectuada en el informe basta sin optimización.
