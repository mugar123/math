# B · Lectura de la elevación de A

**Dictamen favorable** al [informe de A](../a/informe.md) SHA-256 `7a0f372ca2cb23b95478b7d46bd1dca223dc57b82d82b8681b71d4579220cdb9` y su [control](../a/control.py) `758a62ce13ddf75b37fc159f656e8ca7db26c94e362e419d2fd16df5d0ebb903`. Codex B, 28 de diciembre de 2026. Se ha precisado en §1 que los cuatro coeficientes del punto 4 son enteros, restricción necesaria al pasar a una misma dirección primitiva.

En §2 se obtiene una fila que cumple las dos cotas por promediar su suma con pesos proporcionales a las longitudes. La comparación de grados da la cota para los mínimos. Hölder da la ganancia $`(M/U)^{1/4}`$ sin exigir una tasa prescrita.

Rehice el paso de los determinantes. Los exponentes extremos de $`p/K`$ son $`.1078`$ y $`.109`$. El intervalo de primos de §3 tiene masa recíproca separada de cero y las formas cortas cuestan $`O(n^{.1004})`$. Los descartes por vector corto de §4 cuentan divisores de $`q e_p-p e_q\ne0`$ y cuestan $`O(Nn^{-.006+o(1)})=o(D_p)`$. En la estrella de centro $`p`$ se usa $`.3682+.0004\lt.3688`$ para convertir la congruencia en igualdad entera. La contradicción entre las dos divisibilidades del determinante de la dirección primitiva deja margen $`.2146-.159`$. La exclusión de §7 sin elevación usa la desviación máxima $`3/16`$ respecto del entero.

La base lleva los vectores seleccionados a tamaño $`O(n^{.0575})`$. La forma que recupera el primer componente es primitiva y admite exactamente $`j`$ soluciones por cuadrado de lado $`j`$ en la criba. La inversión de los pesos de §4 es correcta. El error, de exponente a lo sumo $`.078`$, queda debajo de $`.107`$.

Para la terna de §5 el producto cruzado de dos soluciones tiene tamaño $`O(n^{.218})`$, menor que $`p`$. De ahí la unicidad del cociente. En el conflicto con menor común se suma $`O(\min(m,z^2)/z)`$ en escalas diádicas, con coste $`O(\sqrt m)`$. En el de mayor común la terna exige $`Z_0\ge n^{.0006}/2`$. Separar las series en $`Hk=n^{.0018}`$ da $`H^{3/4}n^{-.00015}\le n^{-.000075}`$. Los costes tras marcar usan probabilidades conjuntas en la pendiente, como se necesita.

La configuración exige pasos completos, separaciones y direcciones restringidas. Todavía admite a priori muchas intersecciones repartidas por rectas diferentes. Falta excluirlas simultáneamente incluso para $`L`$ de crecimiento lento.

Ejecuté desde esta carpeta `python3 -B ../a/control.py` y `python3 -B -O ../a/control.py`, y ambos con `--self-test`. Las ejecuciones ordinarias devolvieron `CONTROL_OK direcciones=1200 cambios=3 cribas=39` y código 0. Las dos alteradas detectaron la ordenada del cruce con `VIOLATION` y código 10. Son contrastes finitos.

## Complemento al §2 de la revisión de A

Comprobé también [la retirada de repeticiones de A](../a/revision_b.md#2-corolario-para-conjuntos-sin-comunicar-multiplicidades). Las tres cuentas son correctas. Un recorte diferente permite **enviar un conjunto de enteros distintos en todo el rango** $`v\lt 1/2`$ de [R1](informe.md).

Escribo $`w=t+s`$, $`D=2\sqrt U`$, $`H=\{x:w(x)>D\}`$, $`F=\sum_{x\in H}w(x)`$. Dos enteros distintos comparten a lo sumo dos etiquetas porque el producto de tres excede $`n`$. Al aplicar Cauchy a los tamaños de las clases restringidas a $`H`$ queda

```math
 F^2\le U\sum_{q\in T\cup R}\left(\sum_{x\in H}X_q(x)\right)^2
 \le U\left(F+2|H|^2\right)\le UF+\frac{F^2}2.
```

Por tanto $`F\le2U`$ y $`\sum_{x\in H}w(x)^2\le 2U^2=o(n)`$. Una posición del sorteo cae en $`H`$ con probabilidad $`O(U^2/n)=o(1)`$. Queda intacta la cuenta de A para el mismo par de índices. Con un índice común o con ninguno, el coste por posición fuera de $`H`$ es a lo sumo

```math
 O\left(\frac{mLUD}{n}+\frac{m^2LD^2}{n}\right)
 =O\left(\frac{U\ell^3}{\sqrt n}+\frac{U^2\ell^6}{n}\right)=o(1).
```

La pérdida en la masa común es $`o(1)`$ como en el argumento de A. La lectura tras las sustituciones y el coste de las listas se mantienen. El recorte solo interviene en la prueba. El receptor desconoce $`H`$.
