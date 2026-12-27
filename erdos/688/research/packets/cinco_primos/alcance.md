# B-232 · Qué obliga a ocurrir una concentración en la potencia crítica

Se acepta el [teorema de §1](informe.md) con la siguiente precisión que identifica la [lectura independiente](../../reviews/lectura_grupos/informe.md).

**Alcance de (7).** La poda de [B-218](../incidencias_altas/informe.md) se aplica a la población con $d(y)\le H=2\sqrt s$. La cota es falsa sobre la población sin ese límite, como muestra el caso de un solo centro de §1 de la revisión. Para la aplicación se eligen únicamente sitios con $d(y)\le D n^\beta<H$, de modo que se puede restringir a ellos la poda inicial. La cota de energía sobre pares de raíces de §5 tiene ese mismo alcance.

## Consecuencia

En los primos de $(n^u,bn^u]$ con $1/e\le u\le0{,}37$, $1<b<2$, sean $\delta=(3u-1)/2$ y $W_S$ el número de aciertos sobrantes. Si $W_S\le n^{1-\delta+o(1)}$, se exigen grupos con $n^{\delta-o(1)}$ coincidencias del siguiente tipo para casi todo desplazamiento, tomando $J=1$, $\ell=2$ y eligiendo las pérdidas fijas de la prueba arbitrariamente pequeñas.

* Cada coincidencia involucra cinco primos. Dos parejas alcanzan el mismo índice en dos sitios diferentes, con el mismo producto módulo un quinto primo $r$. Los extremos de cada pareja no aciertan en el otro sitio.
* Entre coincidencias se fija $r$ y el índice. La primera pareja de cada coincidencia debe dar el mismo producto desplazado módulo $r$. Sus productos sin desplazar son distintos módulo $r$.
* Ningún primo salvo $r$ puede acertar en sitios de dos coincidencias distintas del grupo. Dentro de una coincidencia se permite que sus dos sitios compartan otro primo que no sea extremo de sus parejas.

El [programa independiente](../../reviews/lectura_grupos/control.py) construye una prolongación del ejemplo del [autor](verificar.py) con los mismos 825 primos. Se repite un par de productos al olvidar las marcas, aunque los datos con primo y sitio siguen distinguiendo los casos.

## Qué sería necesario para ganar una potencia

La revisión muestra que casi toda selección inicial suficientemente grande de listas admisibles recupera grupos como estos por la cota de conflictos y el número de clases. Una obstrucción nueva tiene que aprovechar cómo se realizan las listas en progresiones de enteros. El teorema por sí solo conserva la potencia de B-218. No demuestra una pérdida lineal.
