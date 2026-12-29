# Rellenos no negativos con presupuesto de Fourier

[Criterio por clases](informe.md) · [Barrera con pesos](pesos.md) · [Diseño de D](../../erdos-688-revision-estrategia/d/informe.md) · [Incidencia 2](https://github.com/mugar123/math/issues/2)

**29 de diciembre de 2026. Argumento de autor.** Se identifica el dual exacto al permitir rellenos no negativos sin representación por clases. Para una cobertura crítica se prueba una cota inferior de energía después de borrar cualquier conjunto de frecuencias de cardinal $`n^{1-\epsilon}`$. La existencia de los rellenos suficientemente baratos permanece abierta.

## 1. Objetivo y casos que bastarían

Se mantienen $`D,M,a,P,u,E`$ del [§1](informe.md), con $`E`$ uniforme en el intervalo. Para distinguir el grupo cíclico del intervalo escribimos explícitamente

```math
 \widehat f(j)=E_t f(t)e^{-2\pi i jt/n},\quad j\in\mathbb Z/n,\qquad
 \|f\|_A=\sum_j |\widehat f(j)| .
```

Fijemos $`u<\alpha<\gamma<1/2`$, $`L=n^\alpha`$ y $`\sigma=\log((1/2)/\gamma)`$. Consideremos

```math
 C_L=\min_{G\ge0,\ \|G\|_A\le L}
 \left(EG+\sigma^{-1} E(1-D-G)_+\right). \tag{W1}
```

Se tiene $`C_L\le1`$ tomando $`G=1`$. En una cobertura crítica se exige $`C_L\to1`$ por el §3. Bastaría por tanto separar $`C_L`$ de uno en toda sucesión de bajas con $`E(D-1)_+=o(1)`$. Esta versión permite cancelaciones entre períodos y no requiere que cada componente sea no negativa.

Una vía concreta sería mayorar el exceso $`g=(D-1)_+`$ por $`H`$ con $`EH\le a-\delta`$ y $`\|H\|_A=o(L)`$, para algún $`\delta>0`$ fijo. En efecto $`G=1-D+H`$ sería no negativo y de defecto cero. Se usa $`\|D\|_A=O(n^u\log n)`$. Cada clase se desarrolla en caracteres racionales con suma de módulos uno, y la expansión en la rejilla cíclica de cada uno de ellos cuesta $`O(\log n)`$ por la serie geométrica.

Por ejemplo, $`H=D(D-1)/2`$ mayoriza $`g`$ por integralidad y $`EH=a^2/2+o(1)`$ por el resto chino. Esto da el siguiente contraste preciso. En una cobertura crítica tanto $`\|g\|_A`$ como $`\|D(D-1)\|_A`$ deben ser al menos $`n^{1/2-o(1)}`$. En efecto, una cota $`O(n^{1/2-\delta})`$ de cualquiera en una subsucesión permitiría elegir $`\alpha`$ entre $`\max(u,1/2-\delta)`$ y $`1/2`$. La cuenta directa de todos los pares solo da $`O(n^{2u}\log n)`$ para la segunda norma. Habría que controlar sus cancelaciones en la rejilla física. Un coste bajo de $`D`$ por sí solo no controla el cuadrado.

## 2. Qué exige exactamente que falle el relleno

La siguiente equivalencia es válida para cualquier máscara $`M=1_{D>0}`$ con $`D`$ entero no negativo, $`L\to\infty`$ y $`0<\sigma<1`$ fijo. Se tiene $`C_L\to1`$ si y solo si existen funciones reales $`d\ge0`$ tales que

```math
 E(d-1)_++E(dM)=o(1),\qquad
 \|\widehat{d-\sigma}\|_\infty=o(1/L). \tag{W2}
```

No se exige que $`d`$ sea entero ni que esté formado por clases. La norma incluye el coeficiente cero.

**Prueba.** La identidad exacta es

```math
 \sigma C_L=\max_{0\le w\le 1-M,\ e\ge0}
 \left(Ew-L\|\widehat{w+e-\sigma}\|_\infty\right). \tag{W3}
```

En efecto, $`E(1-D-G)_+=\max_{0\le w\le1-M} E[w(1-G)]`$ cuando $`G\ge0`$. Se intercambian mínimo y máximo por minimax bilineal finito en conjuntos compactos convexos. Para el mínimo interior se usa

```math
 \max_{G\ge0,\ \|G\|_A\le1} E(fG)
 =\min_{e\ge0}\|\widehat{f+e}\|_\infty
```

para $`f`$ real. Una dirección es inmediata por positividad y Parseval. Para la otra, si $`f`$ no pertenece a la suma de la bola $`\|\widehat h\|_\infty\le t`$ y el cono negativo, se separa estrictamente por una forma $`E(G\,\cdot)`$. La suma es cerrada por compacidad de la bola. El separador debe satisfacer $`G\ge0`$ por el cono. El máximo de la forma en la bola es $`t\|G\|_A`$, eligiendo las fases conjugadas por parejas de índices opuestos para que $`h`$ sea real. Esto prueba la igualdad y (W3). El mínimo en $`e`$ se alcanza porque el coeficiente cero limita $`Ee`$ en cada subnivel.

Si $`C_L\to1`$, en un óptimo de (W3) ponemos $`d=w+e`$ y $`t=\|\widehat{d-\sigma}\|_\infty`$. Como $`Ed\le\sigma+t`$,

```math
 Ee+(L-1)t\le\sigma(1-C_L)=o(1).
```

Ambos excesos de (W2) tienen suma a lo sumo $`2Ee`$. Recíprocamente, dado (W2), tomar $`w=(1-M)\min(d,1)`$ y $`e=d-w`$ da $`Ee=o(1)`$, $`Ew=\sigma+o(1)`$ y coste espectral $`o(1)`$ en (W3).

El dual capta una limitación del ensayo. Una refutación del criterio de Fourier solo tendría que producir el grado abstracto de (W2) para unas bajas genuinas. No tendría por qué proporcionar clases altas ni una cobertura. Al contrario, una refutación de (D1) exige una tabla alta real.

## 3. Grado aritmético y energía después de borrar frecuencias

Sea $`Q=(n^\gamma,\sqrt n]\cap\mathbb P`$, $`d=D_Q`$ y $`\sigma_n=\sum_{q\in Q}1/q\to\sigma`$. Para cualquier elección de las clases se tiene

```math
 \|\widehat{d-\sigma_n}\|_\infty\ll n^{-\gamma}\log^2 n,
 \qquad E(d-\sigma_n)^2=\sigma+o(1). \tag{W4}
```

Para la primera cota, en cada bloque $`R\le q<2R`$ los caracteres no constantes $`j/q`$ son distintos, están separados por $`1/(4R^2)`$ y sus coeficientes tienen módulo a lo sumo $`1/R`$. Al tomar el coeficiente en $`l/n`$ se suma sobre esas frecuencias el mayorante $`\min(1,(2n\|j/q-l/n\|)^{-1})`$ de la media geométrica, con valor uno cuando coinciden. Al ordenarlas por distancia en el círculo el coste total del bloque es $`O(1/R+(R/n)\log n)`$, incluido el factor $`1/R`$. Se suman $`O(\log n)`$ bloques. Para la segunda cota, el error de todos los pares en el resto chino es $`O(\pi(\sqrt n)^2/n)=o(1)`$ y el término diagonal da la varianza indicada.

En una cobertura crítica $`E(d-1)_++E(dM)=o(1)`$. El reescalado $`(\sigma/\sigma_n)d`$ conserva esas cotas y cumple el segundo requisito de (W2) por (W4), sin exigir tasa para $`\sigma_n\to\sigma`$. Esto justifica el criterio del §1.

Para $`0<\epsilon<1-2u`$ y cualquier conjunto de frecuencias $`\Omega_n`$ de tamaño a lo sumo $`n^{1-\epsilon}`$, una cobertura crítica exigiría además

```math
 \liminf_n\sum_{j\notin\Omega_n}|\widehat g(j)|^2
 \ge a^2\log\frac{1}{1-\epsilon}. \tag{W5}
```

En efecto $`Eg^2=a^2+o(1)`$ por $`g^2+g=D(D-1)`$. El resto chino da $`E(dD)=\sigma a+o(1)`$ y $`E(dM)=o(1)`$ por poco exceso total. Así $`E[(d-\sigma_n)g]=\sigma a+o(1)`$. Para cualquier $`\gamma>(1-\epsilon)/2`$ el aporte de $`\Omega_n`$ es, por (W4) y Cauchy,

```math
 O\left(n^{-\gamma+(1-\epsilon)/2}\log^2 n\right)=o(1).
```

Sobre el resto, Cauchy y la segunda parte de (W4) exigen energía al menos $`\sigma a^2-o(1)`$ de $`g`$. Primero se toma el límite inferior en $`n`$, después se baja $`\gamma`$ hasta $`(1-\epsilon)/2`$. Esto prueba (W5), incluso eligiendo los índices tras ver toda la cobertura.

**Alcance.** La novedad del contraste aquí es permitir un mayorante unilateral del exceso y quitar los períodos del problema dual. La masa de (W5) se obtiene con el grado sin transformar y su segundo momento por debajo de la raíz. No excluye la dispersión de energía que exige. No se ha estimado la norma del recuento de parejas por debajo del umbral necesario. Prueba escrita, sin Lean nuevo.
