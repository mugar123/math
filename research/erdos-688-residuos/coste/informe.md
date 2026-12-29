# El coste de la paridad se compara con una suma de máximos independientes

[Pregunta C, §§1 y 3](../../erdos-688-revision-estrategia/c/informe.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2) · [Estado del problema](../../../erdos/688/docs/STATE.md)

**29 de diciembre de 2026. Argumento de autor, vía del coste.** Se prueba una comparación en las dos direcciones, uniforme sobre las clases altas genuinas, para todas las funciones binarias locales de coste total a lo sumo $`.006`$. Se permite además restringir de antemano cuántos residuos puede usar cada primo. La comparación elimina la optimización conjunta de la paridad y da una obstrucción a la cancelación en los sitios múltiples. La separación fija del nuevo máximo respecto de su extremo sigue abierta.

## 1. Planteamiento y comparación cuantitativa

Sea $`E`$ la media uniforme sobre los enteros de $`[1,n]`$. Por cada primo $`q\in H=(n^{.369},n]`$ se elige una clase. Sean $`D_H`$ la suma de sus indicadoras, $`Z=1_{D_H=0}`$, $`w=E(D_H-1)_+`$ y $`a_n=E Z`$. Por Mertens y el error de redondeo por primo,

```math
 a_n=1+\log(.369)+w+o(1),\qquad a=1+\log(.369)=.003041365\ldots
```

Para los primos $`p\in P=(n^{.367},n^{.369}]`$ se fijan capacidades enteras $`0\le k_p\le p`$. Son posibles la versión libre $`k_p=p`$, la de **a lo sumo** un residuo $`k_p=1`$ y cualquier restricción a un subintervalo de primos mediante capacidades cero. Una elección consta de subconjuntos $`B_p\subseteq\mathbb Z/p\mathbb Z`$ de tamaño a lo sumo $`k_p`$. Pongo

```math
 D(x)=\sum_p1_{x\bmod p\in B_p},\qquad Y=D\bmod2\in\{0,1\},
 \qquad \rho_p=|B_p|/p,\qquad g=\sum_p\rho_p.
```

El error óptimo de paridad con presupuesto es

```math
 e_* = \min_{g\le.006} \Pr(Y\ne Z).
```

Defino un número que se calcula de forma independiente para cada primo. En cada clase $`j\bmod p`$ contar los sitios libres y restar $`1.1`$ veces el número de sitios ocupados. Conservar las $`k_p`$ mayores ganancias positivas si hay tantas y todas las positivas si hay menos. En fórmulas, con $`X_{p,j}=1_{x\equiv j\bmod p}`$,

```math
 \Phi=\sum_{p\in P}\max_{|B_p|\le k_p}
    \sum_{j\in B_p} E\left[X_{p,j}\left(Z-1.1(1-Z)\right)\right],\qquad
 \Delta=a_n-\Phi . \tag{B1}
```

El máximo no tiene presupuesto global.

**Proposición.** Uniformemente en las capacidades y en las clases altas con $`w\le10^{-5}`$, para todo $`n`$ suficientemente grande, la elección anterior de ganancias estrictamente positivas satisface $`g\le.006`$ y

```math
 e_*\le \Delta+.042w+O(n^{-.01}),\qquad
 \Delta\le1.20 e_*+.10w+O(n^{-.01}). \tag{B2}
```

La primera desigualdad vale incluso al sustituir $`e_*`$ por el error medio absoluto del **grado entero** de la elección maximizadora frente a $`Z`$. La segunda vale con el óptimo de paridad, aunque se hayan coordinado todas las cancelaciones. Para $`w=o(1)`$, un ajuste de Hamming en $`o(n)`$ sitios existe si y solo si $`\Delta=o(1)`$.

## 2. Cruzar con una franja alta sin pagar el exceso por período

Sea $`J=(n^{.369},n^{.495}]\cap\mathbb P`$, con grado $`d=D_J`$, $`V=1_{d\gt0}`$, $`G=d-V`$, $`b=\sum_{q\in J}1/q\to\log(.495/.369)\gt .29`$ y $`w_J=E G\le w`$. Para la parte baja escribo

```math
 L=1_{D\gt0},\quad F=D-L,\quad W=E F,\quad
 W_Z=E ZF,\quad S_2=\sum_p\rho_p^2,\quad
 m=E D(1-Z),\quad m_J=E DV\le m .
```

El número de clases bajas elegidas es a lo sumo $`g n^{.369}`$. Por redondeo y el teorema chino de los restos, sin suponer de momento que $`g`$ esté acotado,

```math
 E D=g+O(gn^{-.631}),\quad
 E D^2=g+g^2-S_2+O(gn^{-.631}+g^2 n^{-.262}).
```

Dos residuos distintos del mismo primo nunca coinciden. Para $`g=O(1)`$, usando $`O_*=O(n^{-.01})`$ en lo sucesivo, obtenemos

```math
 E F^2=g^2-S_2-W+O_*,\quad
 E G^2=b^2-w_J+O_*,\quad E Dd=gb+O_* . \tag{B3}
```

Se usó la identidad $`(D-L)^2=D(D-1)-(D-L)`$. Los pares altos cuestan $`O(n^{.990-1})`$ en redondeos y $`\sum_{q\in J}q^{-2}=O(n^{-.369})`$ en el término diagonal.

Pongo $`r=g/b`$. Como $`E F G=E Dd-E DV-E L G\ge gb-m_J-w_J+O_*`$, al desarrollar el cuadrado se sigue

```math
 \|F-rG\|_2^2+S_2+W
 \le 2r(m_J+w_J)-r^2 w_J+O_* . \tag{B4}
```

Para $`e=\Pr(Y\ne Z)`$ se tiene $`m\le e+2W`$ porque $`0\le D-Y\le2F`$. Al imponer $`g\le.006`$ queda

```math
 W\le \frac{2r}{1-4r}(e+w)+O_*\le\frac6{133}(e+w)+O_* . \tag{B5}
```

En particular, si $`e+w=o(1)`$, entonces $`S_2+W=o(1)`$, $`g\to a`$ por $`E|D-Z|\le e+2W`$ y

```math
 \left\|D-Z-\frac ab G\right\|_2=o(1).
```

La última conclusión usa (B4), $`\Pr(L\ne Z)\le e+W`$ y $`\|G\|_2=O(1)`$. La comparación de excesos en distintas franjas con pérdida total ya pequeña aparece en [B-381 A, §2](../../../erdos/688/research/packets/compatibilidad_listas/a/informe.md). Aquí se deduce la pérdida pequeña de las bajas a partir de la sola paridad, incluso con varios residuos en cada primo.

## 3. Cuánto pueden ganar los solapamientos en los sitios libres

La comparación de (B4) mejora sobre los sitios donde $`Z=1`$. Allí $`G=0`$. Por (B3) y $`E DZ=g-m+O_*`$,

```math
 E(D-Z-rG)^2=a_n-g+2m-S_2+2r m_J-r^2 w_J+O_* .
```

En cada sitio se cumple $`(D-Z-rG)^2\ge |D-Z|-2rG`$. Si $`Z=1`$ basta la integridad. Si $`Z=0`$, para $`D\ge1`$ y $`v=rG`$ se usa $`(D-v)^2-D+2v=(v-D+1)^2+D-1\ge0`$, y para $`D=0`$ es inmediato. Al comparar con $`E|D-Z|=a_n-g+2m+2W_Z+O_*`$ resulta

```math
 2W_Z+S_2\le2r(m_J+w_J)-r^2 w_J+O_*. \tag{B6}
```

Esta vez se cobra el doble de la pérdida en los libres. No se supone que el candidato ajuste la paridad.

**Presupuesto automático.** En la elección de (B1), cada clase elegida tiene fracción libre mayor que $`h=11/21`$. Por Cauchy,

```math
 h^2(E D)^2\le (E DZ)^2\le a_n E D^2 .
```

Para $`w\le10^{-5}`$ y $`n`$ suficientemente grande se tiene $`a_n\le .00306`$. Los dos momentos generales del §2 dan, si $`g\gt0`$,

```math
 (h^2-a_n+o(1))g\le a_n+o(1).
```

Por tanto $`g\lt.012`$. Ahora $`h g\le E DZ+O_*\le a_n+W_Z+O_*`$ y $`m\le(1-h)g+O_*`$. Si ya sabemos $`g\le c`$, (B6) da

```math
 \left(h-\frac c{.29}(1-h)\right)g
 \le .00306+\frac c{.29}10^{-5}+O_*.
```

Con $`c=.012`$ se obtiene $`g\lt .0061`$, y al repetir con $`c=.0061`$ resulta $`g\lt .006`$. La argumentación permite que el número de residuos de un solo período crezca con $`n`$.

**Cierre de la comparación.** Para cualquier elección sea $`\Delta_D=a_n-E[D(Z-1.1(1-Z))]`$. Por (B6), si $`g\le.006`$,

```math
 E|D-Z|=\Delta_D-.1m+2W_Z
 \le\Delta_D+.042w+O_*
```

pues $`2r\le .012/.29\lt.042`$. Usar el maximizador de (B1) y $`e\le E|D-Z|`$ da la primera mitad de (B2). En la otra dirección,

```math
 \Delta\le\Delta_D\le 1.1 E|D-Z|
 \le1.1(e+2W)
 \le1.20e+.10w+O_*
```

por (B5), ya que $`2.2\cdot6/133\lt.10`$. Aplicar esto al óptimo de paridad concluye la prueba.

## 4. Relajaciones y efecto sobre la pregunta original

**Relajación fraccionaria.** Se puede permitir $`0\le f_p(j)\le1`$ con $`\sum_j f_p(j)\le k_p`$ y considerar $`D_f(x)=\sum_p f_p(x\bmod p)`$ sobre los reales, incluso sin presupuesto global. El máximo de la forma lineal de (B1) sigue siendo $`\Phi`$ por ordenación independiente en cada primo. Por tanto

```math
 \Delta\le 1.1 E|D_f-Z|
```

para todo ajuste fraccionario. Con $`w=o(1)`$, la existencia de un ajuste fraccionario con error absoluto medio $`o(1)`$ equivale a la de un ajuste entero con ese error y a la de un ajuste de paridad de coste $`g\le.006`$ con error de Hamming $`o(n)`$. Las equivalencias usan (B2), no la factibilidad de la cobertura fraccionaria usual del intervalo.

**Caso de un residuo forzoso por cada primo.** Si se exige una clase en todos los primos de $`P`$, entonces $`g\to\log(.369/.367)`$ y $`E Y\ge g-g^2-o(1)`$ por $`D-Y\le D(D-1)`$. Para $`w=o(1)`$ la diferencia de densidades frente a $`Z`$ supera $`.0023`$ para $`n`$ grande. Esa condición no es necesaria en una cobertura crítica. Para obtener una condición necesaria se toma, por ejemplo, $`k_p=1`$ si $`p\gt n^{1/e}`$ y cero en los demás. Cuando el corte efectivo difiere de $`1/e`$ en $`o(1)`$, retirar las clases por debajo del umbral cuesta $`o(n)`$ en Hamming por Mertens, y las altas siguen siendo las mismas.

**Punto pendiente.** En la versión con esas capacidades, si $`\limsup\varepsilon_n=1/e`$, una sucesión de coberturas críticas daría $`w=o(1)`$ y $`e_*=o(1)`$, porque fuera de los sitios múltiples el grado bajo es $`Z`$. En consecuencia sería necesario $`\Phi\to a`$. Una cota uniforme $`\Phi\le a-c`$ con $`c\gt0`$ en las tablas altas de exceso decreciente bastaría para mejorar el exponente. La [recuperación B-287](../../../erdos/688/research/packets/consultas_distintas/alcance.md) identifica clases bajo la hipótesis crítica. La novedad aquí es una comparación bilateral entre dos costes óptimos válidos también cuando no hay ajuste. No se ha separado el máximo en todas las asignaciones altas.
