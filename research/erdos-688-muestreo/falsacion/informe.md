# Falsación · Qué tendría que cubrir un relleno de las clases bajas

[Diseño de D](../../erdos-688-revision-estrategia/d/informe.md) · [Modelo de campo](../../../erdos/688/concentracion/ronda8/campo.md) · [Problema y estado](../../../erdos/688/docs/STATE.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Argumento de autor.** Se obtiene una barrera incondicional para una forma de atacar el problema y se explica por qué la geometría afín de la ronda 8 no da de inmediato una refutación de (D1). No se construye una tabla crítica ni se demuestra (D1) o (D2).

## 1. Un precio alternativo y una restricción de signo

La media $`E`$ de esta nota es uniforme en $`[1,n]`$. Pongo $`u=.369`$, $`c_n\to1/e`$ y $`P=(n^{c_n},n^u]\cap\mathbb P`$. Se escoge una clase por primo de $`P`$. Llamo $`D`$ a su grado, $`M=1_{D>0}`$ y supongo $`E(D-1)_+=o(1)`$. Por Mertens y el resto chino,

```math
 a=1+\log u=.003041365\ldots,\qquad b=1-a,
 \qquad ED=EM+o(1)=a+o(1),\qquad ED^2=a+a^2+o(1).
```

En efecto, una clase pesa $`1/p+O(1/n)`$ y dos de primos distintos $`1/(pp')+O(1/n)`$. El error total de las parejas es $`O(n^{2u-1})`$. Para $`V=\{D\ge2\}`$ se sigue que $`\Pr(V)=o(1)`$ y $`E[D^2 1_V]=a^2+o(1)`$.

Fijemos $`u\le v\lt 1/2`$. Buscamos una suma $`G`$ de funciones no negativas de períodos enteros $`m\le n^v`$, con coste y defecto

```math
 \lambda=EG=O(1),\qquad h=E(1-D-G)_+ .
```

El defecto solo cuenta sobre $`D=0`$. Un avance suficiente sería obtener, para cada sucesión de bajas con las hipótesis anteriores,

```math
 \limsup_n (\lambda+h/\sigma)\lt1,\qquad
 \sigma=\log(2(1-v)). \tag{F1}
```

Se permite escoger un relleno diferente para cada tabla. También bastaría cualquier $`G\ge0`$ de coste acotado que cumpliese la estimación de mezcla siguiente para todas las elecciones altas.

**Prueba de suficiencia.** Si hubiera coberturas críticas, el exceso total normalizado sería $`o(1)`$ por capacidad. Sea $`d`$ el grado de los primos en $`(n^{1/2},n^{1-v}]`$. Entonces $`Ed=\sigma+o(1)`$, $`E(d-1)_+=o(1)`$ y $`E(dM)=o(1)`$. En cualquier clase de período $`m\le n^v`$ la media condicional de $`d`$ es $`\sigma+o(1)`$ uniformemente. Cada primo es coprimo con $`m`$ y el error de redondeo acumulado en esa clase es $`O(m\pi(n^{1-v})/n)=O(1/\log n)`$. Por no negatividad,

```math
 \sigma\lambda+o(1)=E(dG)\ge E[d(1-M)]-E[d(1-D-G)_+]
 \ge \sigma-h-o(1).
```

Esto excluye (F1). La misma prueba sirve para el peso triangular de D, contando una clase y una intersección por filas. No se ha intercambiado la ley en una misma estimación.

**Relación con los picos.** Si el relleno tiene $`\lambda=b+o(1)`$ y $`h=o(1)`$, la función $`F=D+G`$ vale uno salvo error $`o(1)`$ en media absoluta y domina $`D`$ punto a punto. Se tendría $`E[d(F-1)_+]=o(1)`$, pero en una cobertura crítica $`E(dD)=\sigma a+o(1)`$ y $`E(dM)=o(1)`$. La incompatibilidad depende del signo de $`d`$. Los testigos con signos que separan rangos no satisfacen en general esta exigencia.

## 2. Barrera cuantitativa para clases de potencias primas

En adelante solo suponemos la hipótesis sobre $`P`$ del §1. Supongamos que los períodos del relleno son potencias primas $`\ell^j\le n^v`$. Se permite cualquier función no negativa por período. En los períodos $`\ell^j>n^{1/3}`$ se exige que el soporte use a lo sumo $`K`$ residuos por potencia, tras sumar todos los términos de esa potencia. Entonces

```math
 b\lambda+h\ge b-a K\log(3v)-o(1). \tag{F2}
```

En particular, si $`K\log(3v)\lt b`$, es imposible alcanzar simultáneamente $`\lambda\le b+\epsilon`$ y $`h\le\epsilon`$ con

```math
 \epsilon<\frac{a(b-K\log(3v))}{1+b}.
```

Para $`v=.46`$ y $`K=3`$ el umbral excede $`.000046`$. Para $`v=.37`$ y $`K=9`$ excede $`.000087`$. Si solo se emplean potencias hasta $`n^{1/3}`$, se toma $`K=0`$ y queda excluida incluso la ganancia débil (F1), pues $`\sigma\lt b`$. Con $`K>0`$ esta cuenta deja en general un intervalo de costes donde (F1) podría funcionar. La [cota (R1)](pesos.md) cierra ese intervalo para un residuo por potencia, incluidas las pequeñas.

**Prueba.** Agrupar por base prima los términos de potencias $`\le n^{1/3}`$ y por separado los de potencias mayores. Recortar cada suma por base y grupo a uno. La nueva función $`G'=H+J\le G`$ tiene el mismo defecto, ya que el objetivo por posición es a lo sumo uno. Aquí $`H`$ recoge las potencias pequeñas. Para las mayores,

```math
 EJ\le K\sum_{n^{1/3}<\ell^j\le n^v}\ell^{-j}+o(1)=K\log(3v)+o(1).
```

El número de potencias es $`O(n^v\log n)`$ y el redondeo total es despreciable. Las potencias propias solo dan una cola de la serie convergente $`\sum_\ell 1/(\ell(\ell-1))`$.

Escribamos $`H=\sum H_\ell`$, con $`H_\ell\in[0,1]`$ de período $`m_\ell\le n^{1/3}`$ igual a la máxima potencia pequeña usada de esa base. Los períodos son coprimos dos a dos. Si $`\rho_\ell`$ es la media en un período, $`\sum\rho_\ell=EH+o(1)=O(1)`$ porque el error relativo por término es $`O(m_\ell/n)`$. En el desarrollo de $`EH^3`$ se agrupan los índices repetidos y se usa $`H_\ell^k\le H_\ell`$ para $`k\ge1`$. Un producto de hasta tres bases distintas tiene período $`\le n`$. Por el resto chino su media es a lo sumo dos veces el producto de las medias respectivas. En consecuencia $`EH^3=O(1)`$.

Como $`n^{1/3}\lt n^{c_n}`$ para $`n`$ grande, todos los períodos de $`H`$ son coprimos con los primos de $`P`$. El recuento por clases de §1 da $`E(DH)=aEH+o(1)`$. En los sitios múltiples,

```math
 E[D H 1_V]\le (ED^2)^{1/2}(EH^3)^{1/3}\Pr(V)^{1/6}=o(1).
```

Así $`E[M H]=aEH+o(1)`$. No hace falta ninguna independencia de $`J`$ con $`P`$ ni de $`J`$ con $`H`$. En particular pueden repetirse las bases entre grupos. Con $`\lambda'=EG'`$ resulta

```math
 \lambda'\ge E[(1-M)G']+E[MH]
 \ge b-h+a(\lambda'-K\log(3v))-o(1).
```

Esto prueba (F2), pues $`\lambda\ge\lambda'`$.

## 3. Permitir pesos fraccionarios no amplía el extremo óptimo

Sin límite $`K`$, supóngase $`\lambda\le b+o(1)`$ y $`h=o(1)`$ para períodos que son potencias primas $`\le n^v`$. En tal caso se puede rellenar con indicadores de uniones de residuos de esos períodos, de coste $`b+o(1)`$, dejando $`o(n)`$ posiciones sin cubrir. La afirmación recíproca es inmediata. Se permiten muchos residuos de un mismo período.

**Agrupación y solapamiento.** Ahora se agrupan todas las potencias de cada base $`\ell`$ en su máxima potencia usada $`m_\ell`$ y se recorta cada suma a uno. Si $`\ell\in P`$, se anula la función en la clase elegida en $`P`$. Allí $`D\ge1`$, por lo que tampoco este cambio afecta al defecto. De hecho $`m_\ell=\ell`$ en ese caso, pues $`2c_n>v`$ eventualmente. Seguimos llamando $`G=\sum g_\ell`$ a la suma. Su media sigue siendo $`b+o(1)`$, ya que $`E[(1-M)G]\ge b-o(1)`$. En particular $`E[MG]=o(1)`$ y los recortes solo quitaron $`o(1)`$ de media.

Sean $`\rho_\ell`$ y $`\tau_\ell`$ las medias de $`g_\ell`$ y $`g_\ell^2`$ en un período. Como $`2v\lt1`$, las medias de productos de bases distintas tienen error relativo $`O(n^{2v-1})`$. Además $`\sum\rho_\ell=b+o(1)`$. Al calcular $`E(DG)`$ se omite la pareja $`p=\ell`$ si existe, porque su producto es nulo. La resta en el término principal es a lo sumo $`\sum_{\ell\in P}\rho_\ell/\ell=o(1)`$. Se obtiene

```math
 E(DG)=ab+o(1),\qquad
 EG^2=b^2+\sum_\ell (\tau_\ell-\rho_\ell^2)+o(1)\le b^2+b+o(1).
```

**Rigidez de los pesos.** Toda la primera correlación proviene de $`V`$ salvo $`o(1)`$. Dos aplicaciones de Cauchy sobre conjuntos disjuntos dan

```math
 E[G^2 1_V]\ge \frac{(E[DG1_V])^2}{E[D^2 1_V]}=b^2+o(1),\qquad
 E[G^2(1-M)]\ge \frac{(E[G(1-M)])^2}{E(1-M)}=b+o(1).
```

La comparación con la cota superior obliga a

```math
 \sum_\ell(\rho_\ell-\tau_\ell)+\sum_\ell\rho_\ell^2=o(1).
```

Como $`|z-1_{z\ge1/2}|\le2z(1-z)`$ en $`[0,1]`$, el redondeo de todas las funciones a la vez cuesta $`o(1)`$ en media absoluta. El defecto crece a lo sumo en esa cantidad. También se deduce $`E[(G-(b/a)D)^2 1_V]=o(1)`$ al desarrollar el cuadrado. Los picos del relleno han de seguir a los de las clases bajas.

Por la prueba de (F2), el peso de las potencias pequeñas originales es $`o(1)`$ en este extremo. En efecto $`E[MH]\le E[MG_{\rm original}]=o(1)`$ y los recortes tampoco pueden perder masa apreciable. Por tanto el problema que queda es construir una cobertura de casi todo el intervalo, de coste total casi uno, **con las bajas prescritas**, usando para el resto uniones de numerosas clases de potencias entre $`n^{1/3}`$ y $`n^v`$. El resultado no da una equivalencia con el #688, donde se exige otra familia y una clase por primo. Los pesos fraccionarios tampoco quedan descartados para el objetivo más débil (F1).

## 4. Por qué el modelo afín saturado no es una refutación

En el [modelo de campo, §§1 y 6](../../../erdos/688/concentracion/ronda8/campo.md), hay $`N=r^{19}`$ sitios y $`r^7=N^{7/19}`$ clases afines de índice $`r^7`$ en el grupo de dígitos en base prima $`r`$. Su suma completa $`F`$ tiene media uno y vale uno salvo en $`O(N/r)`$ sitios. Al elegir una subfamilia de masa $`a+o(1)`$ como $`D`$, el resto $`G=F-D`$ es no negativo y rellena salvo $`O(N/r)`$ sitios.

Incluso en el intervalo ordinario, tras identificar $`t`$ con los dígitos de $`t-1`$, cada indicador afín tiene una expansión en caracteres digitales de suma de módulos uno. Se obtiene promediando los caracteres del anulador del subgrupo director, con la fase de la traslación. Cada carácter digital se expande a su vez en los caracteres ordinarios módulo $`N`$ con suma de módulos $`O((\log N)^{19})`$. En efecto, para el dígito $`j`$ con coeficiente $`c`$, el período es $`r^{j+1}`$ y solo aparecen los índices $`k\equiv c\pmod r`$ con coeficiente de módulo

```math
 r^{-j}\left|\sum_{s=0}^{r^j-1}e^{-2\pi i ks/r^{j+1}}\right|.
```

Al centrar los representantes $`k`$, se usa $`\min(1,r/(2|k|))`$ para los no nulos, y se suma en progresión de paso $`r`$. La cota de los 19 factores se multiplica. Así $`G`$ y $`D`$ tienen suma de módulos de Fourier $`\le N^{7/19+o(1)}`$ individualmente.

Con la media triangular de D, cada carácter ordinario en la suma desplazada da un producto de dos caracteres de módulo uno. Aplicando la cota de operador de la prueba de (D3), para $`d`$ de la franja $`.50`$ a $`.54`$ se obtiene

```math
 |E_\triangle[(d-\sigma_N)G]|\le N^{-.46+7/19+o(1)}=o(1),
 \qquad \sigma_N=\sum_{N^{.50}\lt q\le N^{.54},\ q\ \mathrm{primo}}1/q .
```

La misma conclusión se deduce directamente del enunciado de (D3), descomponiendo la parte real e imaginaria del carácter de las columnas en partes positivas y negativas y aplicando Cauchy a las filas. El exceso y los huecos de $`F`$ siguen teniendo media $`o(1)`$ al pasar a la ley triangular, ya que cada sitio pesa $`O(1/N)`$. Si $`D`$ representase las bajas de masa triangular $`a+o(1)`$, se tendría $`E_\triangle G=b+o(1)`$. Con $`d\ge0`$, $`E_\triangle(d-1)_+=o(1)`$ y $`E_\triangle[d1_{D>0}]=o(1)`$ esto contradice la desigualdad del §1. Por tanto el modelo no puede simular a la vez esas propiedades de una cobertura crítica y (D3). Esto no excluye los modelos sin relleno de Fourier barato ni demuestra (D1) a partir de (D3).

## 5. Alcance y siguiente contraste

La mezcla que se necesita en §1 solo usa la forma de las clases altas y el signo del grado. Las barreras de §§2–3 son para progresiones auténticas y no suponen que exista un relleno. No se ha deducido la existencia de las tablas con $`E(D-1)_+=o(1)`$. Queda por ver si una función de Fourier barata y no negativa, sin una descomposición positiva por períodos cortos, puede cubrir suficientemente bien el complemento de las bajas. No bastaría prolongar el intento con una o pocas clases por primo y coste asintóticamente óptimo.

Base local de lectura `8ece7012e5a279c015358c6d146c89da85073246`, versiones `179/16/382` del archivo del 688. Argumento escrito, sin Lean nuevo. La comprobación de fuentes externas y reservas de la campaña se comparte en la incidencia. Lectura focalizada del archivo, en particular las [33 rondas](../../../erdos/688/docs/estrategia-2026-12-28/historial.md), la [separación de rango en grupos](../../../erdos/688/concentracion/ronda8/campoTernas.md) y [B-295](../../../erdos/688/research/packets/rango_producto/corregido.md). La prueba de mezcla para períodos cortos es elemental y no exige la estimación de (D2).
