# B-158 · Hasta dónde llega la optimización por perfiles

El [informe](informe.md), SHA-256 `3e2344de9cbcfc018a26d8e3f145b583057609e93f15251223cd189cfa73b7fa`, queda admitido como prueba matemática escrita, tras [revisión independiente](../../reviews/perfiles/informe.md) de la rama `027e84db`. La revisión contrastó las cotas del [cálculo original](verificar.py) con una [integración mediante ecuaciones con retardos](../../reviews/perfiles/control.py).

En el cambio $0{,}36\to0{,}18$, para $F(dt)=1_{[180,360]}dt/t$, cada centro admite una medida $0\le\nu_i\le F$, con masa $\lambda_i$, y una altura $x_i\ge1000$. Si $\sum_i\lambda_i\le\log 2$, la ganancia $\Gamma$ de la fórmula de [B-139](../centrodil/alcance.md) extendida según el §1 del informe alcanza su máximo $G_*$ con un solo centro de perfil $F$ y altura $1000$. Se pueden añadir centros de masa cero. Si $\Gamma>0{,}009$, entonces hay un único centro de masa mayor que $\log(360/195)$ y
$$
 G_*-\Gamma\ge(\log 2-\lambda_i)/2500+\log(x_i/1000)/50 .
$$
Así queda descartada una mejora de esta fórmula por reagrupar las franjas, dividir sus densidades o aumentar sus alturas. Se mantiene la cota suficiente de [B-141](../alturaoptima/alcance.md). La precisión adicional de los decimales en el dictamen procede del control independiente.

La afirmación para una familia numerable de perfiles vale para el funcional. La aplicación a clases de primos usa los diseños fijos y las hipótesis analíticas de B-139. Queda abierta la posibilidad de acoplar los orígenes mediante traslaciones y la de encontrar una asignación inicial con pocos huecos en un exponente positivo fijo.
