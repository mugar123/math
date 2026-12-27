# B-164 · Más posiciones con un grupo de once

Para cada fila del resultado se acepta la prueba escrita de los [§§1–3, enunciado y recuento](teorema.md) y [§§4–5, proyecciones y controles](informe.md), con los márgenes de [verificar.py](verificar.py) y del [dictamen independiente](../../reviews/sitios/informe.md). Se usan como entradas externas Szemerédi y las proyecciones de Katz y Tao. El apéndice alternativo del revisor no es necesario para la conclusión.

En la primera fila, supongamos $h\le n/50000$ en el corte $0{,}36$ y $n$ suficientemente grande. Existe un mismo corte de una lista fija de 50000, elegido tras ver las clases, y se tienen simultáneamente

* más de $n/10^{11}$ conjuntos distintos de once primos, con cuatro hasta el corte y siete por encima, todos con productos cruzados $\le n^{0{,}9928}$,
* más de $n^{0{,}59987}$ posiciones donde se da alguna de estas coincidencias,
* más de $n^{0{,}81801}$ incidencias redundantes en esas posiciones.

El margen deja retirar primero hasta $n^{0{,}59987}$ posiciones y después otra parte del conjunto de posiciones cuya pérdida no supere $n^{0{,}81801}$, manteniendo el corte y la cota sobre el número de grupos. En efecto, por la primera y segunda estimación del §4 aplicadas por separado a los dos conjuntos retirados, cada uno contiene $o(n)$ de las parejas del corte. El margen estricto de (4) absorbe ambas retiradas. Los umbrales de grupo de [B-160](../cuatro_once/alcance.md) y B-164 corresponden a elecciones de corte diferentes.

Para la fila $3+8$ se supera $n^{0{,}60109}$ en posiciones y para la fila $5+5$, $n^{0{,}60040}$. Esos exponentes no se trasladan al reparto $4+7$. La pérdida sobre un conjunto concreto es aún sublineal en la cota demostrada. Nada garantiza que supere la capacidad disponible.

## Integridad de los documentos

El primer relevo de autor contenía solo los §§4–5. Al detectarlo el revisor se restituyeron los §§1–3 en un fichero separado, sin alterar la parte anterior. El dictamen de la rama `fc7eb79` y su relevo incluyen las tres huellas juntas. Se pueden contrastar con el [control independiente](../../reviews/sitios/control.py) y el catálogo.

| Archivo | SHA-256 |
|---|---|
| teorema.md | ad3cbd074f1a245fe0d6adab09ac0dedb942be92f62b6d4571445bafeb946ce8 |
| informe.md | d0c05415b580dbb4815ae3f410ae4ec8e8357e3ed4e9724dc90d32685c553c99 |
| verificar.py | 6fcd562d179d281a345bc47d56af70778dfe1df8d0fa089d2f17ed933682cb36 |
