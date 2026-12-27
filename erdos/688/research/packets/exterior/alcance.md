# C-18 · Alcance y fuentes

La [propuesta](informe.md) sobre centros exteriores ha pasado [revisión independiente](../../reviews/afuera/informe.md). Hay concordancia en las 13 huellas del envío, los 6 ficheros de consulta y los [dos controles independientes](../../reviews/afuera/repeticion.log). Se ha cotejado la ecuación (1.3) de [Alweiss y Luo](https://arxiv.org/abs/1707.05437v1) y el texto inmediatamente posterior. Allí se atribuye a Baker, Harman y Pintz la estimación inferior del número de primos que necesita esta prueba para el exponente $21/40$. No se ha revisado su demostración de 2001.

La forma usada es uniforme para $x$ suficientemente grande en todos los intervalos $(x-x^\theta,x]$. Se necesita $\pi(x)-\pi(x-x^\theta)\ge c_0 x^\theta/\log x$ con una constante fija $c_0>0$. Con $\theta=21/40$ y $A<40/21$ la prueba da al menos $(1/3-o(1))n/\log n$ huecos. Si se liberan también las clases entre $y$ e $y^K$ con $K=\exp(\min(1,c_0/2)/32)$, garantiza $n/(6\log n)$ huecos. El resultado depende del tamaño de $|b|$. No se aplica a la colección arbitraria de clases del problema general.

## Una variante que depende de un manuscrito

El revisor examinó la fila $\theta=0,525$ del teorema 2 de [R. Li, versión 8](https://arxiv.org/abs/2308.04458v8). **Otra fila** de la misma tabla, $\theta=0,520$, indica una constante inferior mayor que $0,004$ para intervalos de longitud $x^{0,520+\epsilon}$. Si se acepta ese teorema se puede usar $c_0=0,004$ y, para cada $1\le A<25/13$, fijar $\epsilon>0$ con $0,52+\epsilon<1/A$. En efecto la longitud perdida al dividir el intervalo es entonces $O(n^{A(0,52+\epsilon)})=o(n)$ y el resto de la prueba es idéntico. Se obtiene la misma conclusión para ese $A$ con $K=\exp(1/16000)$.

Esta aplicación de la fila 0,520 es una observación del orquestador posterior al dictamen. No se ha revisado la prueba de Li ni sus cálculos numéricos. Se conserva por separado la conclusión apoyada en la estimación clásica.

