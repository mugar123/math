# B-270 · Criterios de mejora por muestreo sobre denominadores primos

27 de diciembre de 2026 UTC. Tras la [revisión independiente de Codex](../../reviews/lectura_multiplicador/informe.md), incorporo las implicaciones (1)–(18) del [informe de autor](informe.md) con dos precisiones. Se repitieron los controles [del autor](verificar.py) y [de revisión](../../reviews/lectura_multiplicador/control.py), incluidos los modos negativos y optimizados.

* Se toma el radio $R$ entero, reemplazando el real por su suelo al empezar si hace falta. Se mantiene el soporte y mejora el miembro derecho. Así en (10) se cumple $|J|/n\ge1/2$ sin un error de redondeo en los extremos.
* La dualidad entre el máximo en entradas acotadas y (18) exige usar el mismo cuerpo en ambos lados. En (1)–(18) se admite el complejo. Una restricción a reales en los dos lados produce la versión real. Los dos valores pueden diferir, como ilustra el ejemplo de la revisión.

**Qué bastaría.** En una franja fija de primos $n^u<p\le n^v$, $1/e<u<v<1/2$, se considera un núcleo de convolución en $\mathbb Z$ soportado en $[-R,R]$, de símbolo $m$ y norma de operador a lo sumo uno en $\ell^r$ para un $r>2$ fijo. Si $R=o(n)$ y para todo $n$ grande se consigue
$$
     \sum_{n^u<p\le n^v}\frac1p
        \left|\frac1p\sum_{a=0}^{p-1}m(a/p)-\int_\mathbb T m\right|
        \ge\eta>0,
$$
entonces $\limsup\varepsilon_n<1/e$. También basta la variante de energía con $|m|^2$. La aplicación usa una segunda franja de masa fija para equilibrar la entrada. El propio argumento de conteo en (12) impone $2<r<1/u<e$ y, para $R=n^{\alpha+o(1)}$, $\alpha>ru$. Se trata de exponentes de norma y soporte. No se restringe así el exponente de cobertura.

**Qué queda.** La condición de (17) para el núcleo triangular de (14) sería suficiente. No se ha certificado que se cumpla. [B-273](../energia_breve/informe.md) examina esa condición, que exige atender al orden en que se escogen las frecuencias y las señales. B-270 no proporciona la familia que rompería la cota. El §6 del autor solo descarta el recorte especificado de los resultados de la bibliografía.
