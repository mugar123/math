# C-14 · Alcance tras la revisión

La [nota matemática](informe.md) se conserva intacta con su [revisión independiente](../../reviews/limiteparidad/informe.md). Para leer la prueba úsense las precisiones que siguen.

* Fijados $K>0$ y $|\kappa-1|\le Kt/L$, los errores son uniformes en esas elecciones y en el entero $0\le b\le n$. Cuando se desplaza el centro, siempre se hace dentro de ese intervalo. Un entero sin restricción de tamaño podría realizar cualquier familia de clases por el teorema chino de los restos. La observación del revisor sobre una posible extensión a distancias exteriores no se incorpora al resultado.
* En (1.6) de [Gorodetsky](https://doi.org/10.1017/prm.2023.115) se fija el exponente $a=1/3$. Así el error clásico $\exp(-c\sqrt{\log x})$ con cualquier $c>0$ basta. Se usa una elección fija pequeña del otro parámetro del enunciado, por ejemplo $1/4$. La desigualdad $\log y\gg(\log\log x)^{3+1/4}$ vale en todos los intervalos usados.
* La estimación de (2) con resto absoluto $o(1/L)$ se extiende a $0\le z\le1$ si se interpreta $z\log z=0$ para $z=0$. En $z\ge L^{-2}$ la misma prueba da errores cuadráticos $O(t^4/L^2)$, pues $|\log z|\le2t$. En el resto basta monotonía desde $L^{-2}$ y la cota $z|\log z|\le2t/L^2$. Esta observación permite formular las hipótesis de la demostración en Lean con un solo resto uniforme en ambas longitudes, incluidas las mitades redondeadas.
* El valor aproximado de $A(a_*)/2$ es $0,16974726$. Es una cota inferior para la constante de los huecos en la escala $n\log\log n/(\log n)^2$ bajo $\kappa=1$. No se afirma que la constante sea óptima. El caso libre de Erdős 688 sigue abierto.

La [repetición](../../reviews/limiteparidad/repeticion.log) confirma la coincidencia del texto de la referencia, las cuentas de los dos controles y la detección de un borde alterado. La cuadratura del revisor aproxima los costes con un error de $1/96000$ en los ejemplos. La nota los integra exactamente. La revisión ha cotejado los enunciados externos empleados, sin volver a demostrar los resultados analíticos.

