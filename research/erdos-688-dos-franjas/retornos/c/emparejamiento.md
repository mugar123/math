# C · Un emparejamiento de residuos para muchas pendientes

Prueba auxiliar de [la construcción de retornos](informe.md). Codex C, 28 de diciembre de 2026. Se desarrolla aquí el argumento por rondas aleatorias para precisar las probabilidades de inclusión que requiere la construcción.

## 1. Enunciado

Sea $`n^{.368}\lt p\le n^{.369}`$ primo. Supongamos $`D\to\infty`$, $`D\le\log\log n`$. Sea $`g=n^{-o(1)}`$ en $`(0,1]`$ y $`S\subset\mathbf F_p`$, con

```math
 \left|\frac{|S|}{pg}-1\right|\le n^{-.04}.
```

Se puede elegir un subconjunto aleatorio $`A\subset S\times\mathbf F_p`$ con las propiedades siguientes.

- En cada una de las $`D`$ pendientes $`t=0,\ldots,D-1`$, los residuos $`v-tu`$ de los pares $`(u,v)\in A`$ son todos distintos.
- Para cada par permitido su probabilidad de inclusión es exactamente $`(1-1/D)/(pg)`$.
- Para $`k`$ fijo, la probabilidad de incluir conjuntamente $`k`$ pares distintos dados está acotada por $`n^{o(1)}p^{-k}`$, uniformemente en los datos.

Construimos un hipergrafo con vértices $`(t,z)`$, $`0\le t\lt D`$, $`z\in\mathbf F_p`$. El par $`(u,v)`$ da una arista de $`D`$ vértices $`(t,v-tu)`$. Dos aristas distintas comparten a lo sumo un vértice, por interpolación de dos valores de una función afín. Todos los grados son $`|S|`$. Las aristas de un emparejamiento dan la primera propiedad.

## 2. Sorteos y grados

Poner $`\alpha=D^{-3}`$, $`m=D^4`$ y

```math
 d_j=pg\exp(-(D-1)j\alpha)\qquad(0\le j\le m).
```

En particular $`d_j=p n^{-o(1)}`$. En la ronda $`j=0,\ldots,m-1`$ se proponen independientemente las aristas que sobreviven con probabilidad $`\alpha/d_j`$. Se aceptan las propuestas que no tocan ninguna otra propuesta. Se borran todos los vértices de todas las propuestas, incluidas las rechazadas, y toda arista que toca algún vértice borrado. Las propuestas se pueden sortear por adelantado para cada arista y ronda, ignorando las que no sobreviven hasta entonces.

Salvo con probabilidad $`\le e^{-n^{.15}}`$, al inicio de cada ronda todos los grados restantes difieren de $`d_j`$ en proporción a lo sumo $`\eta_j=10^j n^{-.04}\le n^{-.03}`$ para $`n`$ grande. En efecto, vale al inicio. Supóngase para la ronda $`j`$ y fíjese un vértice $`w`$. Calcular el grado $`Z_w`$ que le quedaría si se ignoraran las propuestas que lo contienen. Si sobrevive, será su grado efectivo. Para una arista que contiene $`w`$, los otros $`D-1`$ vértices tienen entre todos

```math
 (D-1)\big(d_j(1+\xi)-1\big),\qquad |\xi|\le\eta_j
```

aristas que podrían borrarla en este cálculo. La linealidad del hipergrafo garantiza que no se cuentan dos veces. La probabilidad de que ninguna se proponga es

```math
 (1-\alpha/d_j)^{(D-1)(d_j(1+\xi)-1)}
 =\exp(-(D-1)\alpha)\left(1+O(D\alpha\eta_j+D\alpha/d_j)\right).
```

Como $`D\alpha=o(1)`$ y $`1/d_j=o(\eta_j)`$, al sumar en las aristas de $`w`$ el error relativo en $`\mathbb E Z_w`$ respecto de $`d_{j+1}`$ es a lo sumo $`2\eta_j`$.

Para la concentración, exponer las propuestas externas a $`w`$. Modificar una cambia $`Z_w`$ a lo sumo en $`D`$, por la misma linealidad. La diferencia de medias condicionales al revelar un indicador $`X`$ es $`c(X-\alpha/d_j)`$, con $`c`$ determinado por el pasado y $`|c|\le D`$. Para $`|\lambda|D\le1`$, su exponencial de parámetro $`\lambda`$ tiene media condicional a lo sumo $`\exp(\lambda^2 D^2\alpha/d_j)`$, por $`e^u\le1+u+u^2`$ en $`[-1,1]`$. Iterar sobre a lo sumo $`p^2`$ indicadores y usar Markov con $`\lambda=\pm n^{-.12}`$. El término cuadrático del exponente es $`\le n^{.129+o(1)}`$ mientras $`|\lambda|\eta_jd_{j+1}\ge n^{.208-o(1)}`$. La desviación mayor que $`\eta_jd_{j+1}`$ cuesta a lo sumo $`2e^{-n^{.18}}`$. La unión sobre vértices y rondas concluye la inducción.

## 3. Probabilidad marginal y conjunta

Para una arista presente al inicio de una ronda regular, el número de otras aristas que la tocan es $`D(d_j(1+O(\eta_j))-1)`$. En consecuencia su probabilidad condicional de sobrevivir es $`e^{-D\alpha}(1+O(n^{-.03}))`$. La de ser aceptada es $`(\alpha/d_j)e^{-D\alpha}(1+O(n^{-.03}))`$, pues debe ser la única propuesta entre esas aristas y ella misma.

Para cada arista original su probabilidad de estar presente al inicio de la ronda $`j`$ es por tanto $`e^{-D\alpha j}(1+O(n^{-.02}))`$. En esta iteración los historiales irregulares añaden en valor absoluto como máximo $`m e^{-n^{.15}}`$, despreciable aun respecto de $`e^{-D\alpha m}=e^{-D^2}`$. Sumando las probabilidades de aceptación en las distintas rondas, que son eventos disjuntos, resulta

```math
 (1+O(n^{-.01}))\,\frac{\alpha e^{-D\alpha}}{pg}\,
       \frac{1-e^{-\alpha m}}{1-e^{-\alpha}} .
```

Esta cantidad supera $`(1-1/D)/(pg)`$ para $`n`$ grande, pues $`D\alpha=D^{-2}`$ y $`\alpha m=D`$. Borramos independientemente cada arista aceptada con la probabilidad precisa para igualar su marginal a la del enunciado, usando la razón entre la probabilidad deseada y la anterior **exacta**. La ley anterior es finita, y basta la existencia de las probabilidades de corrección.

Para seleccionar $`k`$ aristas distintas, cada una debe figurar entre las propuestas anticipadas de alguna ronda. Estos últimos sucesos son independientes para aristas distintas, y para una arista la suma de las probabilidades de propuesta es $`\le m\alpha/d_m=n^{o(1)}/p`$. Esto prueba la cota conjunta y el lema.
