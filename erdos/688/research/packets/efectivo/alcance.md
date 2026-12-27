# B-240 · Decisión tras la revisión independiente

A 27 de diciembre de 2026 UTC, el orquestador incorpora (1), (2) y el criterio de §7 de la [prueba escrita](informe.md) tras el [dictamen independiente de Codex](../../reviews/lectura_efectivo/informe.md). La propuesta adicional del [lector de B-236, §5](../../statement_checks/lectura27b/revision.md) queda confirmada en su dominio. Los umbrales de este texto son para $L=\log n$ natural. En [Lean](../../../GapResult.lean) se ha probado la afirmación eventual.

Sean $E$ y $F$ los supremos entero y fraccionario para $n^c<p\le n$, respectivamente, $r=n^F$, $R=n/r^3$ y $\delta=3/e-1$. Para **todo** $L\ge1000$ la prueba da
$$
 F-E\ge (0{,}0312/8{,}3)R>0{,}0007 n^{-\delta}.
$$
Para todo $0\le\kappa\le 0{,}0312/8{,}3$, en todo corte $c\ge F-\kappa R$ y para cualquier elección de las clases, hay más de $(0{,}0312-8{,}3\kappa)nR/3{,}05$ huecos. En particular, eligiendo $c\ge F-0{,}0005 n^{-\delta}$ quedan más de $0{,}0005n^{1-\delta}$. La desigualdad estricta en el recuento no implica por sí sola desigualdad estricta en el primer paso entre supremos. El paso a la potencia $n^{-\delta}$ aprovecha que $r\le(7/4)n^{1/e}$ y hay margen en las constantes. Para $\rho=0{,}10364$, el ejemplo de B-236 se obtiene ya en $L\ge4\,600\,000$.

El punto clave es controlar con la misma distribución el precio de los sitios y los impactos de las dos franjas. Se han contrastado los extremos en la suma de techos, los costes al desplazar las clases y la criba del intervalo añadido, incluso cuando el corte solo se mueve una cantidad diminuta. En §7 se puede sustituir $R$ por $U=\lambda R$ **si** $\lambda\ge1$, $U\le 10^{-9}/L^3$ y se cumple (21). La condición suficiente sin peso cuenta ternas **ordenadas**, para toda elección, tras recortar los grados. El paso a un factor creciente requiere una prueba adicional. La demostración no mejora la constante principal $1/e$.

La huella SHA-256 de la prueba es `1a4fe2eed2a24b6bc3191262067d9a9c9c87cd128dcb7c7fd5d1a108a03da1f0`. El [control de autor](verificar.py) y el [control independiente](../../reviews/lectura_efectivo/control.py) separan los cálculos finitos del argumento general. En la repetición del segundo se comprobaron entre otros 1140 traslados. El cambio de un extremo en (11) se detectó con código 10 en modo normal y optimizado.
