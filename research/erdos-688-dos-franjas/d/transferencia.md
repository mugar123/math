# D revisa los nuevos umbrales

**Dictamen favorable** de D a [(C5) y (C6)](../c/potencial.md), SHA-256 `c6a502a01ad36d6d31a284aae836f42a66a3aa96cf4799753350d0e13870b215`. A reconstruyó también la prueba escrita. El [control de C](../c/control_potencial.py) comprueba las constantes y 528 casos a ambos extremos de una aproximación racional. La [formalización de D](Transfer.lean) tiene un argumento distinto para (C6).

## Prueba local independiente

Escribo $`F(t)=t(4-(4+t)e^{-t})/3`$. Por simetría basta $`0\le h\le t`$. Llamo $`D(t,h)`$ al incremento medio de $`F`$ al dividir el bloque, multiplicado por $`3e^t`$. Al expandir las exponenciales y usar $`e^he^{-h}=1`$ sale la identidad

```math
 D(h,h)-D(t,h)=2(t-h)(1-e^{-h})(e^h-1-h)
 +\tfrac12(t-h)^2(e^h+e^{-h}-2).
```

Ambos sumandos son no negativos por $`e^x\ge1+x`$. En la frontera la diferencia $`3h^2-D(h,h)`$ es $`2h((2+h)e^{-h}-(2-h))`$. La función entre paréntesis se anula en cero y tiene derivada $`1-(1+h)e^{-h}\ge0`$. Así queda (C6).

El padre paga su longitud por el incremento. Se usa la probabilidad máxima $`1/(2H)`$ después de tomar el mayorante no negativo. La raíz satisface $`F(t)\le t^2`$, también por $`3F''(t)=(6-t^2)e^{-t}\le6`$ y $`F(0)=F'(0)=0`$. El cálculo de Parseval de C da error relativo $`O(n^{-.001})`$ en la suma cuadrática de desviaciones en cada fila. Los bordes incompletos cuestan $`O(aL\#R+\#P\,\#R)=o(V)`$.

Cada hoja no vacía se carga a uno de sus sitios visitados. Un sitio recibe a lo sumo $`s(x)`$ cargas, lo que cuesta a lo sumo $`W`$ hojas sin multiplicar por los aciertos de $`P`$. La derivada del déficit por unidad de longitud tiene el signo de $`4-2t-t^2`$, con máximo en $`\sqrt5-1`$. Resulta (C5). El margen entre $`4/3-\log(369/368)`$ y $`1.33`$ es positivo porque $`\log(369/368)\le1/368\lt1/300`$. Se puede tomar $`H_0`$ fijo arbitrariamente grande. Dejarlo crecer sin relación con $`W`$ perdería la mejora fija.

## Contraste del refuerzo cúbico

También he revisado [B8 y B9](../b/potencial.md), con [segundo dictamen de C](../c/revision_potencial_b.md). El truncamiento mantiene el valor del padre si $`t\le8`$ y solo puede bajar la media de las hijas. Para $`t\ge8`$ el padre alcanza la recta que domina a las dos hijas. En la primera región la segunda derivada de $`D`$ en $`t`$ es a lo sumo $`-6(\cosh h-1)`$. En la frontera los coeficientes de $`-2e^hD_t(h,h)`$ desde el grado tres, multiplicados por el factorial correspondiente, son $`30\cdot2^j-60-30j-6j^2`$, positivos por la recurrencia de B. El cuarto grado del segundo contraste aporta $`-h^4/4`$, mientras la cola positiva para $`h\le4`$ cuesta menos de $`h^4/12`$. En el resto hasta ocho basta $`30-12h+h^2<0`$. Así se justifica la misma suma por hojas con la pendiente $`A`$ de B y déficit por hoja ocupada menor que $`.83H_0`$. Es una mejora del **criterio suficiente**. (B9) no está en el módulo de Lean.

**Límite del método, observado por B.** Para cualquier potencial con $`F(0)=0`$ que respete (B9), poniendo $`\psi(t)=F(t)/t`$ y tomando $`h=t`$ se obtiene $`\psi(2t)-\psi(t)\le t e^{-t}`$. Sumar en $`t=2^j u`$ y promediar en $`1\le u\le2`$ con la medida $`du/(u\log 2)`$ da, si existen ambos límites finitos,

```math
 \psi(\infty)-\psi(0+)\le\frac{1}{\log 2}\int_0^\infty e^{-t}\,dt=\frac1{\log 2}.
```

Basta telescopar primero sobre índices finitos y pasar al límite, uniforme en los extremos por la existencia de los límites. El valor $`A\simeq1.42592`$ está ya a menos de $`.017`$ de ese techo. Afinar solo el potencial no alcanza la cota universal $`2V`$. Queda la estimación aritmética.
