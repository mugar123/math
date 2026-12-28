# D · Localización simultánea con signo y clases completas

**Complemento a [D14–D19](informe.md).** Mantengo su onda real $`W`$, la misma familia $`J`$ y los mismos parámetros $`\kappa,T,v,\varepsilon=.60-v`$. Combino el control de amplitudes de [C3](../../c/revision_a.md), la localización [C12](../c/informe.md) y el paso entero de las progresiones. Una comparación fallida de D11 exigiría el siguiente conjunto de posiciones.

## 1. Un único soporte para toda la familia

Fijar cualquier polinomio entero no nulo $`F`$ con el coste $`B`$ de C12 y $`Bw=o(1)`$. Escribir $`D_*`$ para el grado de las clases que no cumplen $`q\mid F(z_q)`$. Hay constantes $`c,d\gt0`$ que solo dependen de $`\kappa`$ tales que, poniendo

```math
 S=\{x:F(x)\ne0,\quad c/w\lt -W(x)\le 2n^{.195},\quad
      d/w\lt D(x)\le n^{.395},\quad D_*(x)\gt d/(2w)\},
```

se tiene, salvo primos de $`J`$ de masa recíproca $`o(1)`$,

```math
 E_q[(-W)1_S]\ge\kappa/16,\qquad
 |S\cap X_q|\ge(\kappa/32)|X_q|n^{-.195} .
 \tag{D20}
```

La familia superviviente puede depender de $`F`$. No se hace intersección sobre todos los polinomios. El signo se fija antes de elegir las progresiones supervivientes.

**Prueba.** En cada $`q\in J`$, $`E_q[(-W)(1-1/D)]=d_q-E_q W\ge\kappa/8-\kappa/128`$. Restringir a $`-W\gt c/w`$ cuesta a lo sumo $`(c/w)\gamma_q\le cT`$ en la cota inferior. La parte de $`D\le d/w`$ cuesta en módulo

```math
 \sqrt{e_q}\left(E_q[D(1-1/D)^2 1_{\{D\le d/w\}}]\right)^{1/2}
 \le\sqrt{T(d/w)\gamma_q}\le T\sqrt d .
```

Elegir $`c=\kappa/(128T)`$ y $`d=c^2`$. El coste agregado con pesos $`m_q`$ de quitar $`|W|\gt 2n^{.195}`$ es $`o(1)`$ por C3. Las raíces enteras también cuestan $`o(1)`$ por C9 y $`\|W\|_\infty\le n^{.39}`$. Como en C8, (D14) exige $`w\gt n^{-.20}`$ eventualmente, así que el grado de $`F`$ es a lo sumo $`n^{.20}`$.

Para quitar los sitios $`D\gt n^{.395}`$ se aplica el núcleo de C8 a $`V=D1_{\{D\gt n^{.395}\}}\mathrm{sgn}(W)`$. La diagonal cuesta $`O(n^{-.02})`$ pues $`EV^2\le ED^2\ll n^{.20}`$. Fuera de la diagonal el coste es $`O(n^{.39}(E|V|)^2)=o(1)`$ por $`E|V|\le n^{-.395} ED^2\ll n^{-.195}/\log^2 n`$. Cauchy con los coeficientes de $`W`$ da $`E[VW]=o(1)`$, el coste absoluto buscado.

Por Markov, las últimas tres retiradas juntas cuestan a lo sumo $`\kappa/128`$ en cada fila salvo una masa $`o(1)`$. Fuera de las raíces enteras hay a lo sumo $`O(B)=o(1/w)`$ primos altos que dividen $`F(x)`$. Por tanto la condición sobre $`D_*`$ es automática para las posiciones conservadas. Como $`0\le 1-1/D\le1`$ y $`-W`$ es positivo en $`S`$, queda (D20).

## 2. Tamaño y distribución espectral

Escribir $`J'`$ para los primos conservados y $`K_q=|X_q|`$. Se obtiene

```math
 n^{.505+\varepsilon/2}\ll_\kappa |S|\le n w^2/c^2 .
 \tag{D21}
```

En efecto, $`\sum_{q\in J'} K_q\gg_\kappa n`$ y cada $`K_q\gg n^{1-v}`$. Dos posiciones distintas solo pueden pertenecer a la vez a una de esas progresiones, pues de lo contrario su diferencia sería divisible por dos primos mayores que $`\sqrt n`$. Como $`K_q n^{-.195}`$ tiende a infinito uniformemente, de (D20) resulta

```math
 |S|^2\ge\sum_{q\in J'} |X_q\cap S|(|X_q\cap S|-1)
 \gg_\kappa n^{-.39}\sum_{q\in J'}K_q^2
 \gg_\kappa n^{1.61-v}.
```

El otro lado de (D21) usa $`EW^2\le1`$. La comparación tiene por objeto el soporte de la onda de defecto de D11. En C12 se usa otra onda, la proyección inicial, para la cual también se puede aplicar el argumento de (D14) en adelante una vez normalizada y con el signo adecuado.

Por último $`Z=(-W)1_S`$ cumple $`EZ\le w/c`$, $`EZ^2\le1`$. Se puede retirar de ella cualquier conjunto $`\Gamma`$ de a lo sumo $`n^{.80+\varepsilon}`$ frecuencias físicas. Por D18 y Parseval, $`\sum_{q\in J'}m_q|(E_q-E)P_\Gamma Z|\ll n^{-\varepsilon/2}\log n`$. Así, salvo masa adicional $`o(1)`$, la media relativa de la señal restante sigue siendo al menos $`\kappa/32`$ en parte real.

La [objeción de B12](../b/revision_d.md) muestra que el tamaño de la transformada por sí solo no basta para una contradicción. La propiedad pendiente es la concentración del mismo signo en clases auténticas para la onda que se obtiene del producto común. (D21) es compatible con un exceso que decrezca despacio.
