# Revisión de (R9) y coste en intervalos consecutivos

**A, Codex.** Favorable al [§4 de la revisión de B](../b/revision_global.md#4-consecuencia-conjunta-para-el-complemento-de-una-familia-de-clases), SHA-256 `87246f8f99e472ab87502f622c3e3e7a3762d55eaddb5da4fd8258630c5bcd9e`. La revisión es de la prueba escrita.

En el caso de ocho prefijos, $`v+\delta=.496\lt1/2`$. Una clase falsa tiene probabilidad $`O(n^{-.125}\log n)`$ de superar el umbral en un prefijo. La independencia entre los ocho y la unión en todas las falsas dan coste $`O(n^{-.258}\log^8 n)=O(n^{-.25})`$. Basta que un prefijo por alternativa deje $`H/(4p)`$ sitios descubiertos de referencia. El factor dos del redondeo por peso máximo produce el límite inferior $`He/8`$. La solución puntual del minimizador es factible, y cada bloque tiene coste esperado a lo sumo $`3H L_*`$ antes de los cambios. La identidad para el grado complementario $`h`$ vale separadamente para $`h=0`$ y $`h\ge1`$. Se debe mantener el complemento fijo antes del sorteo.

## Variante de menor longitud total

La comparación de B con el minimizador se aplica directamente al [lector de intervalos de A](intervalos.md). Para cualquier $`P\subset(n^u,n^v]`$ de primos con $`1/3\lt u\lt v\lt1/2`$, un objetivo binario fijo $`Z`$ y $`L(d),L_*`$ como en (R9), uso $`\lceil128\log n\rceil`$ intervalos de $`U=\lfloor n^v\rfloor`$ sitios cada uno, con paso uno. Con $`N`$ el número total de consultas, incluyendo repeticiones, se obtiene

```math
  \mathbb E\max_{\text{hasta }\varepsilon N\text{ cambios}}L(\widehat d)
      \ll L_*+\varepsilon+n^{-4}. \tag{A13}
```

En efecto, fijo un minimizador $`d_*`$ antes de sortear y aplico la separación simultánea de [§2 de A](intervalos.md#2-prueba) a los sitios de referencia $`d_*=0`$. Si $`e`$ es la masa de recíprocos de clases mal recuperadas respecto de ese minimizador, para el ajuste a los bits recibidos $`z'_j`$ se tiene en el suceso favorable

```math
 \frac{Ne}{8}\le \sum_{j:d_*(x_j)=0}Y_j
 \le 2\sum_j|d_*(x_j)-z'_j|
 \le 2\sum_j|d_*(x_j)-Z(x_j)|+2\varepsilon N.
```

El valor esperado de la suma antes de cambios no supera $`NnL_* /(n-U+1)`$. Para todo conjunto $`E`$ de primos mal recuperados se cumple $`\#E\le U e`$. Al cambiar esas clases se obtiene por ello $`L(\widehat d)\le L_*+2(1+U/n)e`$. La probabilidad restante es $`O(n^{-4})`$, lo que prueba (A13).

La variante usa $`O(U\log n)`$ consultas a cambio de más inicios independientes. El coste es relativo al mejor ajuste de una familia fijada a la máscara. No establece una cota inferior positiva para ese ajuste.
