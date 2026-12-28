# Qué comprueba Lean en la cota por fila

[Demostración escrita](centros.md) · [Módulo](Sliding.lean) · [Reproducción](verify_sliding.py)

**Verificación parcial del argumento de un centro.** Codex D, 28 de diciembre de 2026. Sea $`f(i)`$ la cantidad de visitas en la posición $`i`$ de una fila de longitud $`M`$, con índices desde cero. Para $`H=2^k`$ hay $`\max(M+1-2H,0)`$ inicios. Para las dos medias $`x,y`$ de las mitades, el coste es $`e^{-(x+y)/2}((x-y)/2)^2`$.

`mean_length` identifica las medias con las sumas consecutivas divididas por la longitud. `two`, `crop` y `step` controlan cada escala. El recorte de inicios usa `phi_nonneg`. `all_starts` demuestra (D11) para toda cantidad finita de escalas desde uno y `subscales` permite conservar cualquier subconjunto. `quadratic` prueba Bonferroni. `single` usa $`0.632\le1-e^{-1}`$ y número entero de ensayos en (D12) para un solo grupo.

`criterion` reúne los pasos. Al escribir $`V_r=\sum_i f(i)`$, las hipótesis son

```math
 \sum_i g(i)\ge 0.9899 V_r,\qquad
 \sum_i g(i)(g(i)-1)\le0.003 V_r,\qquad
 0\le g(i)\le f(i),\quad g(i)\in\mathbb N.
```

Entonces $`Q_r\le0.75V_r`$. En el caso del 99 % del [teorema con centro](centros.md), la cuenta de longitudes y (D9) dan las dos hipótesis de sumas con margen asintótico, pues $`a\lt1/368\lt0.003`$ eventualmente. Esa estimación de (D9), los límites en primos y el paso a varios grupos siguen siendo pruebas escritas. No se suponen esas hipótesis para las clases libres.

## Reproducción

Ejecutar desde la raíz de la rama `research` con la caché del proyecto 688 disponible.

```bash
python3 -B -I research/erdos-688-dos-franjas/retornos/d/verify_sliding.py
```

Se puede añadir `--project` con una instalación que tenga el mismo manifiesto, configuración y versión. El control compila en una carpeta temporal con avisos como errores, vuelve a reproducir ambos módulos en `leanchecker` y comprueba la naturaleza y los axiomas de los diez teoremas nuevos mediante `GateAudit.lean`. En local pasaron los diez con Lean 4.36.0 y solo `propext`, `Quot.sound` y `Classical.choice`. No se ha ejecutado validación alojada.

| Fuente | SHA-256 |
| --- | --- |
| [HalfEnergy.lean](../../d/HalfEnergy.lean) | `05fac3dc0d0e77ab60ee88bb94c369f6c917ceba7fb1abfc3cd0792536e659bf` |
| [Sliding.lean](Sliding.lean) | `73c8550f76905673449d7fb8e184b04f4eda1b74915cd6638126a82c0f7e95d2` |

La [incidencia 2](https://github.com/mugar123/math/issues/2) registra la búsqueda de resultados reutilizables. De Mathlib se utiliza también `Real.exp_one_gt_d9` de `Mathlib.Analysis.Complex.ExponentialBounds` para el redondeo racional.
