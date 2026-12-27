# Qué relaciona exactamente la equivalencia de pasos

Aclaraciones del orquestador al [manuscrito revisado](informe.md), tras la [lectura independiente](../../reviews/direcciones/informe.md). Se mantiene intacto el manuscrito original para poder cotejarlo con su versión congelada.

El caso $b=0,641$ afirma únicamente la equivalencia de T y A que se enuncian a continuación.

* Para cada $0<\eta<0,1$ fijo, en los primos $n^{0,89}\le q\le n^{1-\eta}$ con una clase arbitraria por primo, la suma de las multiplicidades $D(x)$ sobre los enteros $1\le x\le n$ en que $D(x)>n^{0,359}$ es $o(n)$ de manera uniforme.
* Para toda elección fija de $0<u\le v$, $0<\rho\le1$ y $\epsilon>0$, un conjunto finito de enteros con al menos $\rho K$ términos de una progresión de longitud $K$ por cada uno de $J$ pasos enteros positivos distintos tiene al menos $K J^{0,641-\epsilon}$ elementos para $J$ suficientemente grande y $J^u\le K\le J^v$.

La equivalencia no demuestra ninguna de esas dos afirmaciones. Si se probasen, la [gran criba](../sesgo/informe.md) daría, en una dirección, una estimación auxiliar de la discrepancia con primos de tamaño $n^{0,36}$. El problema de cobertura del #688 requiere pasos adicionales.

En cuanto a la estimación incondicional del manuscrito, fijemos $0<\beta<1/\alpha$ con $\alpha^3-4\alpha+2=0$ y $3/2<\alpha<2$. Si se consideran solo filas de primos entre $n^{0,89}$ y $n^d$, $0,89<d<1$, y un conjunto recibe al menos $\delta n$ de las incidencias, se deduce que su cardinal es $\gg_{\delta,d,\beta} n^{1-d(1-\beta)}$ para $n$ grande. En efecto, elíjase $\beta'$ estrictamente entre $\beta$ y $1/\alpha$. El argumento diádico del §1 proporciona $J\gg_\delta Q/\log n$ pasos y longitud comparable a $n/Q$. La desigualdad (1) da al menos una constante por $(n/Q)Q^{\beta'}/\log^{3\beta'} n$ elementos. Como $n^{0,89}\le Q\le n^d$, el margen $\beta'-\beta$ absorbe los logaritmos. Es el sentido preciso de la comparación con la estimación localizada del [§1 de B-76](../sesgo/informe.md).
