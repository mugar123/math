# La brecha asintótica persiste al repartir el peso de todos los primos hasta una potencia mayor que la raíz

[Redondeo](rigidez.md) · [Versión efectiva hasta la raíz](../coste/mixto.md) · [B-228](../../../erdos/688/research/packets/brecha_entera/informe.md) · [Límites de su revisión](../../../erdos/688/research/packets/brecha_entera/alcance.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. D, prueba escrita.** A los resultados de B-228 para clases enteras añadimos una transferencia a coberturas mixtas. El margen conserva la escala y la constante asintótica de ese trabajo. No se convierte en una constante positiva al tomar el límite. La cuestión de bajar de $`1/e`$ permanece abierta.

## 1. Resultado

En $`I=[1,n]\cap\mathbb Z`$ se admite por cada primo $`n^c\lt p\le n`$ una clase de peso uno. Para algunos primos se permite sustituirla por una distribución de probabilidad cualquiera en las clases módulo $`p`$. La carga $`T(i)`$ suma los pesos de las clases que contienen a $`i`$. La cobertura requiere $`T(i)\ge1`$ en todos los sitios. El déficit es $`\Delta=\sum_i(1-T(i))_+`$, que coincide con el número de huecos para las elecciones enteras. Siguiendo la convención del problema escribimos $`E`$ para el supremo entero de los cortes factibles y $`F`$ para el supremo cuando se permite repartir el peso en **todos** los primos.

Sea $`E_{\rm mix}`$ el supremo permitiendo repartos solo en los primos

```math
 p\le n^{v_0},\qquad v_0=e^{-1/2}=.6065306597\ldots .
```

Todos los supremos se toman con valor cero si no hay corte positivo factible. En particular $`E\le E_{\rm mix}\le F`$. Ponemos

```math
 \alpha=1/e,\quad L=\log n,\quad
 d_*=(3\alpha-1)/2,\quad \sigma=n^{-d_*}/\sqrt L ,
```

```math
 J=.14923041,\quad R=1.650015,\quad Q=.937,\qquad
 A=(1-\log 2)\sqrt{\frac{3}{8\alpha}}\exp(-3\alpha J/2).
```

**Proposición.** Con $`\Delta_n(c)`$ el déficit mínimo mixto, para todo $`\kappa\ge0`$ fijo,

```math
 \boxed{\quad
 \liminf_n\frac{\Delta_n(F-\kappa\sigma)}{n\sigma}
 \ge \frac{(AQ^{3/2}-\kappa/\alpha)_+}{R},
 \qquad
 \liminf_n\frac{F-E_{\rm mix}}{\sigma}
 \ge\alpha A Q^{3/2}\gt .09520 .
 \quad} \tag{M1}
```

**Variante.** En lugar del umbral $`v_0`$ se puede autorizar a la propia tabla a escoger el conjunto $`P`$ de primos con reparto, siempre que, para $`v`$ y $`\gamma`$ fijos,

```math
 \alpha\lt v\lt1-\alpha,\qquad
 0\lt\gamma\lt\min(d_*,(1-v-\alpha)/2),\qquad
 p\le n^v\ (p\in P),\qquad
 \sum_{p\in P}\frac1p\le \frac12-n^{-\gamma}. \tag{M2}
```

El mínimo existe por compacidad para cada una de las posibles elecciones finitas de conjuntos y clases fijas. El corte escrito en la primera parte de (M1) es positivo para $`n`$ grande. Una elección a un corte superior se extiende a ese corte añadiendo clases enteras. El déficit no crece y se conservan las restricciones de la variante. Así, la cota de déficit para cada $`\kappa\lt\alpha AQ^{3/2}`$ implica la segunda afirmación incluso si el supremo no se alcanza.

## 2. Qué se reutiliza

Usamos la prueba escrita de [B-228, apartados 2–6](../../../erdos/688/research/packets/brecha_entera/informe.md), con las precisiones de [su revisión](../../../erdos/688/research/reviews/lectura_exponentes/informe.md). Explicitamos las entradas para distinguirlas de los pasos nuevos. Se mantienen sus dependencias sobre el teorema de los números primos, la estimación en intervalos cortos y el perfil fraccionario. Para incluir el extremo $`v_0`$ usamos también [B-213](../../../erdos/688/research/packets/capacidad_fina/alcance.md).

1. Se tiene $`F=\alpha+\alpha C/L+o(1/L)`$ con $`.148821703710\lt C\lt J`$. En concreto, para $`c=F-\kappa\sigma`$ vale $`c\gt\alpha`$ eventualmente. La suma recíproca en $`(n^c,n^{v_0}]`$ es $`\log(v_0/c)+o(1/L)=1/2-C/L+o(1/L)`$ por el teorema de los números primos con resto clásico. En particular se cumple (M2) con $`v=v_0`$ y, por ejemplo, $`\gamma=.003`$ para todo $`n`$ suficientemente grande. Basta probar la variante.
2. En el último salto fraccionario $`p_*=n^F`$ es primo y hay precios $`z_i\ge0`$ de suma uno en $`I`$ con $`n\max z_i\le R`$ para $`n`$ grande. Sumando sobre todos los primos de $`(p_*,n]`$ los mayores precios de una clase por primo se obtiene menos de uno. Se usan (2), (3) y (20) de B-228.
3. Sea $`w_i=h^{-1}\sum_{j=0}^{h-1}z_{i-j}`$, extendiendo $`z`$ por cero fuera de $`I`$. Para $`h=\lfloor n^{.9}\rfloor`$, $`f_i=nw_i`$, tenemos $`0\le f_i\le R`$, $`|f_{i+1}-f_i|\le R/h`$, $`\sum_i w_i=1-O(h/n)`$ y $`\liminf n^{-1}\sum_i f_i^{2/3}\ge Q`$ por (4) y (21) de B-228.
4. Por (23) del mismo informe,
```math
 \sum_{n^c\lt p\le p_*}(1/p+1/h)
 =(\kappa/\alpha+o(1))\sigma. \tag{M3}
```
Para sustituir $`\tau/p`$ por $`1/p`$ basta $`1-\tau=O(h/n)=o(\sigma)`$ y una suma recíproca acotada. En particular (M3) vale con la misma principal para cualquier ventana mayor.
5. Se usan el recorte de grados altos (8) y la cota de marcas (7) del lema 2 de B-228. Se aplicarán únicamente a **clases enteras en una franja completa**. El resto de la prueba adapta el paso del lema 3 a pesos de clase.

## 3. Una primera ventana para encontrar coeficientes próximos a uno

Basta considerar sucesiones con $`\Delta=O(n\sigma)`$ en $`c=F-\kappa\sigma`$. Si el límite inferior del cociente de déficits es finito se puede tomar una subsucesión con esta propiedad. Extendemos $`T`$ a todos los enteros usando las mismas clases. Para cualquier $`h'\ge h`$ hasta $`n`$, elegimos $`i`$ con ley $`z`$ y $`j`$ uniforme de 0 a $`h'-1`$, independientes. Por cada traslado, el coste de todas las clases antiguas, incluso con reparto, sigue acotado por la suma de máximos del punto 2. Cada clase nueva tiene coste en media a lo sumo $`1/p+1/h'`$. La masa de los datos con $`i+j\gt n`$ es $`O(h'/n)`$. Así,

```math
 E T(i+j)\le 1+(\kappa/\alpha+o(1))\sigma,\qquad
 E(1-T(i+j))_+\le R\Delta/n+O(h'/n).
```

La identidad $`|T-1|=T-1+2(1-T)_+`$ da $`E|T(i+j)-1|=O(\sigma+h'/n)`$. Si usamos $`h'=h`$ y omitimos los datos exteriores en lugar de contarlos, la misma cuenta da la desigualdad principal

```math
 W_f:=\sum_{i\in I} f_i(T(i)-1)_+
 \le R\Delta+(\kappa/\alpha+o(1))n\sigma . \tag{M4}
```

El exceso sin peso satisface $`W_1=o(n)`$ por $`\sum_I T\le n\sum_{n^c\lt p\le n}1/p+\pi(n)=n+o(n)`$ y la cota sobre $`\Delta`$.

Por (M2) se pueden fijar $`\alpha\lt t\lt \min(.43,v)`$ y $`\rho\gt\gamma`$ con $`t+v+\rho\lt1-\gamma`$. Tomamos $`h'=\lfloor n^{1-\rho}\rfloor`$, disminuyendo $`\rho`$ si hace falta para que $`\rho\lt .1`$. Aplicamos [D1–D3](rigidez.md) a los sumandos fraccionarios de $`T`$, con $`P_0=P\cap[1,n^t]`$, $`\theta=1/2`$ y $`A,B`$ de aquella nota iguales a $`n^t,n^v`$. Los demás sumandos dan un entero no negativo. El coeficiente de D1 es al menos $`n^{-\gamma}-o(n^{-\gamma})`$. Se obtiene para algún $`\lambda\gt0`$ fijo

```math
 \sum_{n^c\lt p\le n^t}\frac{1-\max f_p}{p}
 \ll n^\gamma(\sigma+n^{-\rho})=O(n^{-2\lambda}), \tag{M5}
```

donde $`f_p`$ en (M5) es la distribución por residuos del primo, no el precio espacial $`f_i`$. Los primos enteros dan cero. En adelante llamamos buenos a los primos hasta $`n^t`$ con peso máximo al menos $`1-\eta`$, $`\eta=n^{-\lambda}`$. La masa recíproca descartada en esta franja es $`O(n^{-\lambda})`$. No se resta ese error de la brecha, pues podría superar a $`\sigma`$.

## 4. Recuperar la masa hasta la raíz sin redondear toda la familia

Consideramos los buenos en $`(p_*,n^t]`$. Llamamos $`D_0`$ a la suma de las indicadoras de sus clases máximas y $`m_0`$ a su masa recíproca. Sea $`V`$ la suma de **las distribuciones originales** de los primos en $`(n^t,\sqrt n]`$, de masa $`\beta`$. Así $`T\ge(1-\eta)D_0+V`$, $`m_0\to\log(t/\alpha)\gt0`$ y $`m=m_0+\beta\to1-\log 2`$.

Sea $`\Omega=\{D_0\ge2\}`$. Escribimos $`E_\Omega U=n^{-1}\sum_{i\in\Omega}U(i)`$, sin dividir por $`|\Omega|`$. Afirmamos que

```math
 E_\Omega D_0^2=m_0^2+o(1),\qquad
 E_\Omega \left(V-\frac\beta{m_0}D_0\right)^2=o(1). \tag{M6}
```

En efecto $`(1-2\eta)(D_0-1)\le T-1`$ y $`V\le T-1`$ en $`\Omega`$, de modo que $`E_\Omega(D_0+V)=o(1)`$ por $`W_1=o(n)`$. Todos los términos de $`D_0(D_0-1)`$ están en $`\Omega`$. El resto chino da la primera igualdad. Por el mismo recuento en el intervalo completo $`E D_0 V=m_0\beta+o(1)`$. Fuera de $`\Omega`$, cuando $`D_0=1`$ tenemos $`V\le (T-1)_++\eta`$, luego $`E_\Omega D_0 V=m_0\beta+o(1)`$.

En $`V^2`$ los términos diagonales suman a lo sumo $`V`$ porque cada peso está entre cero y uno. Los productos de primos distintos son no negativos, de modo que podemos acotarlos sobre **todo** el intervalo. Dan $`E_\Omega V^2\le\beta^2+o(1)`$. En las tres cuentas el error por pareja es a lo sumo $`1/n`$ después de promediar en los residuos con sus pesos de suma uno. Hay $`O(n/L^2)`$ parejas. La diagonal omitida de los recíprocos tiene suma de cuadrados $`o(1)`$. Desarrollar el cuadrado prueba (M6). La conclusión permite incluir toda la masa hasta la raíz sin sustituir el exceso de una tabla por el de otra a un coste comparable con el error de redondeo.

## 5. Las marcas se cuentan en una tabla entera

Fijamos $`b\gt1`$ y $`0\lt\xi\lt b-1`$. Usamos $`S=(p_*,bp_*]`$, $`S_0=(p_*,(1+\xi)p_*]`$, solo primos, de tamaños $`s,s_0`$. Completamos las clases máximas de los buenos de $`S`$ con una clase cualquiera por cada primo descartado de $`S`$. El grado entero **completo** es $`d_S`$. Sea $`X`$ el grado de los buenos de $`S_0`$ y $`Y`$ la suma de sus análogos en los buenos de $`S`$, estos últimos con factores $`\omega_r=p_*/r`$. Sus medias en períodos completos son $`a,g`$. Por (M5) y el teorema de los números primos, como en (14) de B-228,

```math
 s_0\sim\frac{\xi p_*}{FL},\qquad a\sim\frac{\log(1+\xi)}{FL},
 \qquad g\sim\frac{1-1/b}{FL},\qquad
 \sum_{r\in S}\omega_r^2=(1+o(1))p_*g. \tag{M7}
```

En la última suma se incluyeron también los primos descartados. Su masa recíproca es $`o(1/L)`$.

Para usar la mejora (12a) de B-228, fijamos $`\zeta\gt0`$ y ponemos

```math
 B_i=\frac{f_i}{(f_i+\zeta)^{2/3}},\qquad
 l_i=\sqrt{f_i B_i},\qquad
 d_l=n^{-1}\sum_i l_i,\qquad q_B^2=n^{-1}\sum_i B_i^2.
```

Ambos pesos son acotados, con diferencias sucesivas $`O_\zeta(1/h)`$ por derivación, $`l_i\le\zeta^{-1/3}f_i`$ y $`d_l`$ separado de cero. El coste ponderado de $`D_0`$ en $`\Omega`$ es $`O_\zeta(W_f)=O_\zeta(n\sigma)`$ con el peso $`l`$, pues $`D_0\le 2(D_0-1)`$ allí. Afirmamos que

```math
 E_\Omega l D_0^2=d_l m_0^2+o(1),\qquad
 E_\Omega l\left[\left(X-\frac{a}{m_0}D_0\right)^2+
                  \left(Y-\frac{g}{m_0}D_0\right)^2\right]=o(L^{-2}). \tag{M8}
```

Para cualquier clase módulo $`r`$, su media ponderada en el intervalo completo es $`d_l/r+O_\zeta(1/h)`$ al dividir por $`n`$, por bloques de longitud $`r`$ como en (13) de B-228. Los productos entre dos buenos distintos se soportan en $`\Omega`$. El error total es $`O_\zeta(n^{2t}/h)=o(L^{-2})`$. En una combinación centrada de sus indicadoras con coeficientes $`c_p`$ acotados y $`\sum c_p/p=0`$, la principal de los términos cruzados es $`-d_l\sum c_p^2/p^2\le0`$. En las tres cuentas los términos diagonales cuestan $`O_\zeta(\sigma)`$. Esto prueba (M8).

Por (M6) y (M8) podemos conservar una parte $`\Omega'`$ de $`\Omega`$ donde valen simultáneamente

```math
 D_0\ge L^3,\quad d_S\le2\sqrt s,\quad
 X=(1+o(1))aD_0/m_0,\quad Y=(1+o(1))gD_0/m_0,\quad
 V=(\beta/m_0+o(1))D_0,\quad
 E_{\Omega'}l D_0^2=d_l m_0^2+o(1). \tag{M9}
```

En efecto, descartar $`D_0\lt L^3`$ cuesta $`O_\zeta(L^3\sigma)`$ en la última media. Se descartan después las desviaciones relativas con tolerancia que tienda a cero bastante despacio, usando $`a,g\asymp1/L`$ y que $`l`$ está acotado. Para quitar los grados completos $`d_S\gt2\sqrt s`$, usamos $`D_0\ll L X\le Ld_S`$ en lo que queda y el recorte (8) de B-228. El coste es $`O_{b,\xi,\zeta}(L^2s^2/n)=o(1)`$. Así, en $`\Omega'`$ se tiene $`T-1\ge(m/m_0-o(1))D_0`$ y por ello

```math
 \sum_{\Omega'} f_iD_0(i)\le (m_0/m+o(1))W_f. \tag{M10}
```

En la tabla completa contamos como en (7) de B-228 las marcas por un tercer primo $`r\in S`$ en una fila dada por una pareja no ordenada de $`S_0`$, recortando en $`d_S\le2\sqrt s`$. Damos a la marca peso $`\omega_r B_i`$ donde $`i`$ es el sitio de la coincidencia. Sea $`\mathcal M`$ el doble de la suma, para contar los dos órdenes del par. En $`\Omega'`$, elegir primero una pareja de buenos y después un buen tercero distinto da una cota inferior. Por (M9), (M10) y Cauchy,

```math
 \begin{aligned}
 \mathcal M &\ge\sum_{\Omega'} B_i X(X-1)(Y-2)
 \\ &\ge (1-o(1))\frac{a^2g}{m_0^3}
 \frac{(\sum_{\Omega'} l_i D_0^2)^2}{\sum_{\Omega'} f_iD_0}
 \\ &\ge (1-o(1))\frac{d_l^2\,m\,a^2g\,n^2}{W_f}.
 \end{aligned}
```

Las cantidades $`X,Y`$ crecen uniformemente en $`\Omega'`$. Los denominadores son positivos para $`n`$ grande por (M9) y porque $`l_i`$ se anula donde $`f_i=0`$. El lema 2 de B-228 con **todas** las parejas de $`S_0`$, $`K=\lceil n/p_*^2\rceil`$ y el peso $`B_i`$ da, usando (M7),

```math
 \mathcal M\le(\sqrt{8/3}+o(1))q_B s_0^2\sqrt{K p_*g}.
```

No se ha aplicado el lema a una familia mixta. Las clases completadas solo intervienen en el recorte y en el lado de la cota superior.

## 6. Cierre del cálculo

Combinar ambas estimaciones y (M7) da

```math
 \frac{W_f}{n}\ge (1-o(1))\frac{d_l^2}{q_B}
 m\left(\frac{\log(1+\xi)}{\xi}\right)^2
 \sqrt{\frac{3(1-1/b)}{8F}}\,
 \frac{n^{(1-3F)/2}}{\sqrt L}.
```

Al dividir por $`\sigma`$, el último cociente de potencias aporta al menos $`\exp(-3\alpha J/2)-o(1)`$ por el punto 1 del apartado 2. Primero pasamos al límite inferior en $`n`$, luego hacemos $`\xi\downarrow0`$ y $`b\to\infty`$. Finalmente, cuando $`\zeta\downarrow0`$, tanto $`l_i`$ como $`B_i^2`$ se aproximan uniformemente a $`f_i^{2/3}`$ sobre $`[0,R]`$. Se puede separar el rango $`f_i\le\sqrt\zeta`$ del resto para comprobarlo. La cota del punto 3 del apartado 2 da por tanto

```math
 \liminf_n\frac{W_f}{n\sigma}\ge A Q^{3/2}.
```

Comparar con (M4) prueba (M1) y su variante. La constante numérica es exactamente la comprobada para (1) de B-228.

**Qué queda.** Por el primer punto del apartado 2, $`F-\alpha`$ es positivo de orden $`1/L`$, mayor que $`\sigma`$. Esta transferencia excluye usar únicamente la libertad de repartir los primos pequeños para alcanzar el óptimo completamente fraccionario. Para demostrar que el óptimo entero queda por debajo de $`1/e`$ falta un margen de orden mayor. Las hipótesis que se conservan sobre los primos grandes todavía permiten concentraciones que este argumento no descarta.
