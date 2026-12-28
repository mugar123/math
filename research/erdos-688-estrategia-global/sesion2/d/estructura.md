# D · Una restricción simultánea sobre las clases altas

**Consecuencia del mismo signo en D15.** Mantener $`W,J,T,\kappa`$ de [D14–D16](informe.md), antes de retirar ninguna raíz. Hay una sola familia $`J`$ de masa recíproca separada de cero tal que para **todo** $`F\in\mathbb Z[X]`$ no nulo, con $`B=1+\deg F+\log_n\max_i|[X^i]F|`$ y $`X_q`$ la clase de $`z_q`$,

```math
 \sum_{\substack{q\in J\\q\mid F(z_q)}}1/q\ll_\kappa B w .
 \tag{D22}
```

La constante no depende de $`F`$, que puede elegirse conociendo todos los datos. El resultado se refiere a la familia $`J`$ que daría un fallo fijo del transporte. El [criterio C10](../c/informe.md) trata el efecto de aproximar el conjunto completo de las clases altas.

## Prueba

Por (D14) y C8, $`w\gt n^{-.20}`$ para $`n`$ grande. Basta tratar $`B\le n^{.20}`$, pues en el otro caso $`Bw\ge1`$. Usar el primer corte de [D20](soporte.md), pero sin retirar posiciones de grado alto ni de amplitud alta. Así la función no negativa $`Z=(-W)1_{\{-W\gt c/w\}}`$, con $`c=\kappa/(128T)`$, cumple

```math
 EZ\le w/c,\qquad \max Z\le n^{.39},\qquad
 E_q Z\ge\kappa/16\qquad(q\in J).
```

En efecto $`EW^2\le1`$, la suma de módulos de los coeficientes es a lo sumo $`n^{.39}`$ y el corte cuesta a lo sumo $`cT`$ en $`E_q[(-W)(1-1/D)]`$. Aquí no hay subconjunto excepcional de $`J`$.

Sea $`L=\{q\in J:q\mid F(z_q)\}`$ y $`\xi=\sum_{q\in L}1/q`$. Denotar por $`D_L`$ el grado de esas clases. Como $`|X_q|/n\ge1/(2q)`$, resulta $`E D_L Z\ge\kappa\xi/32`$. Si $`F(x)\ne0`$, cada etiqueta de $`L`$ que pasa por $`x`$ divide el entero $`F(x)`$. Por $`|F(x)|\le n^{2B}`$ hay a lo sumo $`4B`$ de ellas. Fuera de las raíces enteras la contribución es por tanto a lo sumo $`4Bw/c`$.

En las raíces enteras contar por separado la primera visita de cada primo de $`L`$. El resto de sus visitas está acotado por el número de parejas de raíces enteras distintas en su clase. Una pareja determina a lo sumo un primo alto. Por tanto el coste en las raíces es a lo sumo

```math
 n^{-.61}\left(\#L+\binom{\deg F}{2}\right)
 \le n^{-.01}\xi+n^{-.61}B^2
 \le n^{-.01}\xi+n^{-.41}B.
```

El primer término se absorbe en $`\kappa\xi/32`$ para $`n`$ grande. El segundo es $`O(Bw)`$. Así se obtiene (D22) sin una pérdida aditiva independiente del tamaño de $`L`$.

En particular, dentro de esta misma familia, la masa de los primos cuyas clases pasan por cualquier centro entero de tamaño $`n^{O(1)}`$ es $`O_\kappa(w)`$ con constante que también depende del exponente de altura. Para una lista de polinomios se pueden sumar los costes de (D22). Todavía falta demostrar que las fases de una familia crítica estén obligadas a concentrarse de esta forma o excluir directamente el signo requerido en (D20).
