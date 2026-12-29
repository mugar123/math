# Precio diagonal óptimo y coste de mezclar rectángulos

Investigación de Erdős 688, 28–29 de diciembre de 2026. **Prueba escrita de autor.** Se usa la [propuesta D1](../../erdos-688-revision-estrategia/d/informe.md) y se compara con [B1 y B3](../../erdos-688-revision-estrategia/b/informe.md). La [segunda nota](ley.md) demuestra la comparación con la información común a tolerancia fija. Queda abierta la desigualdad aritmética que excluiría la igualdad en $`1/e`$.

## 1. Resultado para los parámetros propuestos

Se usa $`m=\lfloor(n+1)/2\rfloor`$, $`0\le x,y\lt m`$ y $`s=x+y+1`$. Sea $`U(s)`$ la indicadora de que alguna clase alta cubre $`s`$. La ley de la pareja uniforme condicionada a $`U=0`$ es $`\mu`$, la ley de su suma es $`\mu_S`$ y la probabilidad de condicionar es $`a\gt0`$. Los cálculos de esta nota valen para cualquier máscara diagonal de ese tipo. Todos los logaritmos son naturales.

Para un rectángulo no vacío $`R=A\times B`$ sean $`\pi_R`$ la ley de la suma bajo la distribución uniforme en $`R`$ y

```math
 d_R=\frac{\log(m^2/|R|)}{\log n}.
```

Una mezcla $`\rho`$ elige un rectángulo y luego una pareja uniforme en él. Su ley de sumas es $`\pi=\sum_R\rho_R\pi_R`$. Con $`0\lt\eta\le1/2`$, los precios admitidos cumplen $`0\le g\le1`$, $`Ug=0`$ y $`E_{\mu_S}g\le\eta`$. Defino

```math
 L_\eta(\pi)=\max_g E_\pi g,\qquad
 S(B,\eta)=\min_\rho\left(E_\rho d_R+B(E_\pi U+L_\eta(\pi))\right),\quad B\gt0.
```

Se maximiza en la **ley mezclada**, con un único presupuesto. Para $`k`$ filas y $`k`$ columnas uniformes independientes con reemplazo, $`K=k/\log n`$ y $`T=U+g`$, escribo

```math
 R_k(g)=E\exp\left(-\sum_{i,j=1}^k T(X_i+Y_j+1)\right),\qquad
 P(K,\eta)=\max_g\frac{-\log R_k(g)}{k\log n}.
```

Si $`k=\lceil 2000\log n\rceil`$, para todo presupuesto se tiene

```math
 \left(1-\frac{1}{40(1-e^{-5})}\right) S(100,\eta)-o(1)
 \le P(K,\eta)\le S(K,\eta). \tag{1}
```

El error es uniforme en la máscara. **Si falla D1** para $`\eta=10^{-6}`$ y $`n`$ suficientemente grande, existe una mezcla apoyada enteramente en rectángulos de área al menos $`n^{1.22}`$ con

```math
 E_\pi U+L_\eta(\pi)\lt .0078. \tag{2}
```

En efecto $`.760/(1-1/(40(1-e^{-5})))\lt .7797`$. Por (1) resulta $`S(100,\eta)\lt .7797`$ eventualmente. Al quitar los rectángulos pequeños de una mezcla minimizadora se elimina una masa con $`d_R\ge .78-o(1)`$. Para cada precio, la parte que queda tiene por tanto coste medio menor que $`.7797`$ una vez renormalizada, incluido $`d_R`$. Esa parte tiene masa positiva. Se maximiza otra vez en el precio y se descarta $`d_R\ge0`$. Así se obtiene (2).

En particular basta conseguir a la vez coste $`.008`$ en todos esos rectángulos con el presupuesto de D1. Esta forma de B3 cambia tanto el presupuesto como el área. La implicación desde B3 con **sus propios parámetros** no se deduce de (1).

## 2. Ley de Gibbs al precio óptimo

El precio óptimo $`g_*`$ existe por compacidad. Sea $`Q`$ la ley de las $`2k`$ variables con densidad $`\exp(-\sum_{i,j}T)/R_k(g_*)`$ respecto de la ley uniforme $`Q_0`$, usando $`T=U+g_*`$. Por simetría cualquier celda tiene la misma ley de sumas $`\nu`$. La derivada de $`-\log R_k`$ en la dirección $`g-g_*`$ es $`k^2 E_\nu(g-g_*)\le0`$. Luego

```math
 \tau=E_\nu T=E_\nu U+L_\eta(\nu),\qquad
 P(K,\eta)=\frac{D(Q\Vert Q_0)}{k\log n}+K\tau . \tag{3}
```

La última igualdad se obtiene tomando logaritmos en la densidad. La propia definición de $`P`$ y Jensen sobre el suceso de que todas las filas estén en $`A`$ y todas las columnas en $`B`$ dan, para cada $`R=A\times B`$,

```math
 P(K,\eta)\le d_R+K E_{\pi_R}T.
```

Promediar contra cualquier $`\rho`$ da la cota superior de (1).

### Revelar una fila y una columna cada vez

Sea $`Z_i=(X_1,\ldots,X_i,Y_1,\ldots,Y_i)`$, para $`0\le i\lt k`$. Defino

```math
 h_i=H(X_{i+1}\mid Z_i)=H(Y_{i+1}\mid Z_i),\quad
 I_i=I(X_{i+1};Y_{i+1}\mid Z_i),\quad
 d_i=\frac{2\log m-2h_i}{\log n}.
```

Por simetría entre las filas futuras, $`h_{i+1}\le H(X_{i+2}\mid Z_i,Y_{i+1})=h_i-I_i`$. Con $`d_k=2\log m/\log n`$ se mantiene la desigualdad en el último paso porque $`I_{k-1}\le h_{k-1}`$. La regla de la cadena da

```math
 d_{i+1}-d_i\ge\frac{2I_i}{\log n},\qquad
 \sum_{i=0}^{k-1}I_i\le\log m,\qquad
 P(K,\eta)=\frac1k\sum_{i=0}^{k-1}\left(d_i+\frac{I_i}{\log n}\right)+K\tau . \tag{4}
```

Se conserva la ley conjunta real de la celda para medir su coste. Solo después, en cada prefijo, se sustituye por el producto de sus dos marginales condicionales. Denoto por $`\pi_i`$ la ley de la suma de este producto, promediada en el prefijo. Por contracción de la divergencia,

```math
 D(\nu\Vert\pi_i)\le I_i. \tag{5}
```

La contracción se sigue de Jensen para $`x\log x`$ al agrupar por suma y olvidar el prefijo.

### Pasar del producto a rectángulos

Para una marginal $`f_1\ge\cdots\ge f_m`$ reordenada, $`f_{m+1}=0`$, se eligen los primeros $`j`$ elementos con probabilidad $`j(f_j-f_{j+1})`$ y luego un elemento uniforme entre ellos. Esta mezcla reproduce $`f`$. Si $`J`$ es el tamaño y $`V`$ el índice elegido, $`J\ge V`$. Tomando como referencia de $`V`$ la distribución $`1/(jH_m)`$, $`H_m=\sum_{j\le m}1/j`$, se obtiene

```math
 E\log J\ge E\log V\ge H(f)-\log H_m.
```

Usando esta descomposición por separado en ambas marginales resulta una mezcla con suma $`\pi_i`$ y coste medio de área a lo sumo $`d_i+\Delta_m`$, con $`\Delta_m=2\log H_m/\log n`$.

## 3. Conservar la ganancia en el exponente

Para $`\lambda\gt0`$ y $`c=1-e^{-\lambda}`$, la no negatividad de la divergencia respecto de la ley proporcional a $`e^{-\lambda T}\pi_i`$ da

```math
 c E_{\pi_i} T\le -\log E_{\pi_i}e^{-\lambda T}\le I_i+\lambda\tau . \tag{6}
```

A la izquierda se usa $`0\le T\le1`$ y la cuerda de la exponencial. Sea $`D_* =\min_R(d_R+B E_{\pi_R}T)`$. Para la mezcla del paso anterior,

```math
 D_*\le d_i+\Delta_m+\frac Bc(I_i+\lambda\tau).
```

Con $`r=2c/(B\log n)\le1`$ se obtiene de (4)

```math
 d_{i+1}\ge (1-r)d_i+r(D_*-\Delta_m-B\lambda\tau/c).
```

Al iterar desde $`d_0\ge0`$ y promediar, la pérdida geométrica es $`k^{-1}\sum_{i=0}^{k-1}(1-r)^i\le B/(2cK)`$. De aquí se sigue

```math
 P(K,\eta)\ge (1-B/(2cK))D_*-\Delta_m+(K-B\lambda/c)\tau. \tag{7}
```

Para convertir $`D_*`$ en $`S(B,\eta)`$ hay que repetir (4)–(7) a precio **arbitrario**. Solo se necesita la identidad de (3) con $`\tau=E_\nu T`$ y con el valor del precio elegido en vez de $`P`$. Si $`B\le2cK`$ y $`B\lambda\le cK`$, se puede omitir el último término de (7) y maximizar en $`g`$. El minimax finito entre mezclas de rectángulos y el politopo de precios da $`\max_g D_*=S(B,\eta)`$. Con $`B=100`$, $`\lambda=5`$ y $`K\ge2000`$ queda (1).

## 4. Al ajustar las constantes, la ventaja del muestreo desaparece en el criterio cualitativo

Escribo $`\|\cdot\|_{\rm TV}`$ para la variación total, con la convención del supremo sobre sucesos. Defino el coste de aproximar la ley libre por mezclas,

```math
 F(A)=\min_\rho\{E_\rho d_R+A\|\pi-\mu_S\|_{\rm TV}\}.
```

Se cumple la comparación uniforme

```math
 F(K\eta)-\frac{K\eta}{\sqrt{2K}}-\Delta_m
 \le P(K,\eta)-K\eta\le F(K). \tag{8}
```

Para la derecha se usa Jensen como en §2 y $`E_{\mu_S}T\le\eta`$. Para la izquierda tomamos $`0\le f\le1`$ arbitraria y un precio igual a $`\eta(1+f-E_{\mu_S}f)`$ en los libres y cero en los ocupados. Es admisible y $`U+g\ge\eta(1+f-E_{\mu_S}f)`$ en todos los sitios. Por optimalidad en (3),

```math
 \tau\ge\eta+\eta\|\nu-\mu_S\|_{\rm TV}.
```

Promediamos las mezclas de §2 uniformemente en $`i`$. Su coste de área es a lo sumo $`P-K\tau+\Delta_m`$. La ley de sumas $`\pi`$ cumple $`D(\nu\Vert\pi)\le k^{-1}\sum I_i\le1/K`$ por (4)–(5). Por Pinsker, $`\|\pi-\nu\|_{\rm TV}\le1/\sqrt{2K}`$. Basta la versión binaria tras agrupar por el suceso de máxima diferencia, pues la segunda derivada de la divergencia binaria en la primera probabilidad es al menos cuatro. Esto prueba (8).

Para una sucesión de máscaras con $`\liminf a\gt0`$, sea $`b`$ el ínfimo, sobre todas las subsucesiones y mezclas con $`\|\pi-\mu_S\|_{\rm TV}\to0`$, del límite inferior de $`E_\rho d_R`$. Entonces

```math
 b=\sup_{A\gt0}\liminf_n F(A)
  =\sup_{C\gt0,\ 0\lt\eta\le1/2}
    \liminf_n\left(P(K,\eta)-K\eta\right),
 \qquad k=\lceil C\log n\rceil . \tag{9}
```

La primera igualdad se obtiene por selección diagonal. En una dirección se prueba con cualquier sucesión aproximante. En la otra, tomar $`A=j`$ y tamaños crecientes donde $`F(j)`$ esté a menos de $`1/j`$ de su límite inferior. Siempre $`F(j)\le2`$ usando puntos, así que los minimizadores elegidos tienen error a lo sumo $`2/j`$. Para la segunda igualdad se usa (8). En la izquierda se fija $`A`$, se toma $`\eta=A/C`$ y después se deja crecer $`C`$. En la derecha se usa $`K\le C+1`$ para $`n`$ grande. El ajuste es entre constantes fijas antes de pasar al límite en $`n`$.

En una cobertura crítica, los rectángulos de [B, §1](../../erdos-688-revision-estrategia/b/informe.md) ponderados por área dan una mezcla a distancia $`o(1)`$ de $`\mu`$ en parejas y por ello también en sumas. En efecto su densidad antes de normalizar es el grado bajo $`D_P`$, que domina $`1-U`$ y cuya diferencia tiene esperanza $`o(1)`$. Su coste de área medio tiende a

```math
 \beta=\frac{2(.369-1/e)}{1+\log(.369)}=.736878873\ldots,
```

porque el peso relativo de cada primo antes de normalizar es $`1/p+O(1/m)`$, el coste de sus rectángulos es $`2\log p/\log n+o(1)`$ uniformemente y se usa Mertens. Por ello bastaría $`b\gt\beta`$ en toda sucesión alta admisible. El [resultado a tolerancia fija](ley.md) identifica $`b`$ con el umbral asintótico de B1 cuando se permite elegir una tolerancia positiva.

**Alcance.** La comparación (9) usa el valor centrado por el presupuesto. La expresión de D1 para $`K\sim2000`$ y $`\eta=10^{-6}`$ exige un valor centrado de $`.758+o(1)`$. La equivalencia de los criterios con parámetros ajustables no recupera esa cifra para esos parámetros. Una prueba aritmética para la ley generada por el proceso todavía podría ser más sencilla que otra para rectángulos arbitrarios. Las cotas anteriores no aportan esa prueba.
