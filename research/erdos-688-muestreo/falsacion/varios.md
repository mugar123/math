# Extensión de la barrera cuando los pesos se solapan

[Prueba base y notación de (R1)–(R6)](pesos.md) · [Objetivo (F1)](informe.md) · 29 de diciembre de 2026. Argumento de autor.

La conclusión $`h\ge .8(1-\lambda)-o(1)`$ de (R1) sigue siendo válida en cualquiera de estos dos casos.

- Un residuo ponderado por cada potencia prima hasta $`n^{.54}`$.
- Hasta dos residuos de pesos arbitrarios por cada potencia prima hasta $`n^{.38}`$.

En ambos casos se conserva $`D`$ y se admiten pesos no negativos. El primer caso sale del intervalo en que se ha justificado (F1) por el recuento elemental del [§1](informe.md). Es una barrera para el coste, sin extender el criterio de suficiencia a esos módulos. El segundo sí excluye (F1) para dos residuos por potencia y $`.369\le v\le .38`$.

## 1. Cambios en los momentos

Denotamos por $`v`$ el exponente máximo y por $`K`$ el número de residuos permitido por potencia. Tomamos $`\kappa=.2299`$ en el primer caso y $`\kappa=.249`$ en el segundo. En ambos,

```math
 4\kappa<1,\qquad v+2\kappa<1,\qquad
 L\le K\log(v/\kappa)+o(1)<.855 .
```

En el §2 de la prueba base se agrupan los términos del mismo residuo antes de recortar los pesos, se paga como máximo $`K`$ veces la cola de potencias propias y se condiciona en un módulo fijo que incluye los primos hasta $`10^4 K`$. El redondeo de los términos cuesta $`O(K R n^{v-1})=o(1)`$. En el §3 se ordena y retira **por residuo individual**, con $`C,\nu`$ sumados por residuos, incluso si hay dos con la misma base. La prueba de (R3) no cambia.

Para calcular momentos de $`H`$, llamemos $`X_p`$ a la contribución total retenida del primo $`p`$ en un período uniforme. Está en $`[0,3d]`$ y su probabilidad de ser positiva es $`\rho\le 10^{-4}`$. Tomamos $`r^2=d^2+\sum_p\mathop{\mathrm{Var}} X_p`$ y $`J=(d+r)/2`$. Las sustituciones por variables independientes del §4 se hacen por base, no por residuo. El producto de períodos sigue siendo como máximo $`n^{4\kappa}`$. Para el tercer y cuarto momentos centrados de $`X_p`$, escribiendo $`m_j=E X_p^j`$ y $`Y=X_p-m_1`$, se tiene

```math
 E Y^3\ge(1-3\rho)m_3,\qquad
 E Y^4-3(EY^2)^2\le m_4+6m_1^2m_2\le(1+6\rho^2)m_4.
```

Se usaron $`m_1m_2\le\rho m_3`$ y $`m_1^2m_2\le\rho^2 m_4`$ por Hölder en el soporte. Como $`m_4\le3d m_3`$, el cuarto cumulante es a lo sumo $`4d E Y^3`$. Basta para la misma cota (R4).

Para un residuo de $`P`$ o de $`T`$ se conserva (R5), porque $`v+2\kappa<1`$ y el primo no aparece en $`H`$. Si es un residuo de $`B`$, puede quedar otro de esa base en $`H`$. Al condicionar en el retirado, la contribución retenida de esa base vale cero. En los dos momentos condicionados de $`Z`$, el modelo independiente tiene entonces media $`d+m_1`$ y varianza a lo sumo $`r^2-d^2`$. Por $`m_1\le 3d\cdot10^{-4}`$ y la desigualdad triangular euclídea, en (R5) basta sustituir $`J`$ por $`J+.001d`$ para los retirados.

## 2. Cobrar solo el peso aprovechable

Bajo la hipótesis contradictoria (R2), las dos primeras líneas de (R6) con el ajuste anterior dan de nuevo

```math
 r\le1.75d,\qquad J\le1.375d,\qquad \delta<.022d,
 \qquad C<.0082d .
```

Para la última cota se usa $`C\le aJ+\nu(J+.001d)+o(1)`$ y $`\nu\le (.01+1/3)C/d`$. En particular $`\lambda_T=d-\delta-C>.9698d`$.

La última línea de (R6) pierde información sobre cada peso alto. Para un término de $`T`$ de peso $`w_i`$, primo $`q_i`$ e indicador de clase $`I_i`$, escribimos $`E_i`$ para la media condicionada en su clase y definimos

```math
 e_i=E_i(w_i-Z_+)_+,\qquad \mathcal L=\sum_{i\ \mathrm{en}\ T} e_i/q_i.
```

La contribución útil del término nunca supera $`I_i\min(w_i,Z_+)`$, incluso cuando intervienen a la vez muchos términos. Por tanto se puede añadir $`\mathcal L-o(1)`$ al lado derecho de la **primera** línea de (R6). Los redondeos se pagan sobre una suma de masas acotada. De aquí y (R2),

```math
 \mathcal L\le aJ+o(1)<.0043d.
```

En cada término con $`w_i>d`$ la probabilidad condicional de $`Z<0`$ es a lo sumo $`e_i/w_i`$. Con $`E_i Z=d+o(1)`$, $`E_i Z^2=r^2+o(1)`$ y Cauchy,

```math
 w_i-d\le E_i(w_i-Z)_++o(1)=e_i+E_i Z_-+o(1)
 \le e_i+r\sqrt{e_i/w_i}+o(1).
```

Sumar solo los términos positivos de $`\lambda_T-Ld`$ y volver a aplicar Cauchy da

```math
 \lambda_T-Ld\le\mathcal L+r\sqrt{L\mathcal L/d}+o(1)
 \le (.0043+1.75\sqrt{.855\cdot.0043})d+o(1)<.111d.
```

En cambio $`\lambda_T-Ld>(.9698-.855)d=.1148d`$. Se obtiene la contradicción. El argumento requiere que $`d`$ esté separado de cero, lo que sigue del margen fijo en la hipótesis de fallo de (R1).

**Límite.** No se ha probado la barrera débil para cualquier número de residuos ni para una masa de soportes altos cercana a uno. La reducción a uniones con muchos residuos de [§3](informe.md) sigue abierta. No se usa verificación en Lean.
