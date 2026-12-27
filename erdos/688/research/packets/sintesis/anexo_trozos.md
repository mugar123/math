# Anexo a ventanas_fases.md · particiones de tamaño polinómico

El paquete inicial queda intacto. Este refuerzo analítico requiere arbitraje. Se mantienen los cuantificadores de §§1, 4 y 5 salvo el cambio siguiente. Cada celda diádica $(Q,2Q]$ de T se divide en $J_0=\lceil n^{4\epsilon}\rceil$ subintervalos de igual longitud $L=Q/J_0$, truncando al final por la pertenencia a T. En cada subintervalo se pueden cambiar **todos** los parámetros del modelo, incluida la lista de fases a p fijo. La lista se sigue compartiendo entre los r de la celda para ese p y ese subintervalo. Las dos familias racionales siguen exentas de lista. Así se obtienen (2) y (7) incluso con un número de trozos que crece como potencia de n.

En efecto $Q/r\gg n^{30\epsilon}$ en las franjas fijadas, y por tanto $L/r\ge n^{24\epsilon}$ para n suficientemente grande. Escribamos $(u,u+L]$ para un trozo. Conservamos $H=n/(pQ)$ y el recorte original con Q. Se repite el recorte por cada trozo usando su propia traslación. En total el número de índices eliminados por fila queda en $O(n^{0.001+4\epsilon}\log n)=o(K_e)$. El caso de los centros racionales retira aún menos.

El cambio en la criba del §2 consiste en tomar
$$ U=b/r+L|b\alpha-a|,\qquad V=\min(L/b,1/(r|b\alpha-a|)). $$
Se mantiene Y. Ahora $V\ge n^{10\epsilon}$ y $UV\le2L/r$. El entero $m=aq-bj$ se cuenta en el intervalo trasladado
$$ |m-b(h-c)/r+(b\alpha-a)u|\le C_1 b/r+L|b\alpha-a|. $$
La traslación es necesaria porque la anchura disponible es L y el tamaño de q sigue siendo del orden de Q. Para un m fijo la longitud en la progresión de q es $O(V)$, usando $q-u\in(0,L]$ en la primera restricción y el mismo coeficiente de q en la segunda. Los recuentos de coprimos son uniformes en el inicio del intervalo. Resulta $O(L/(r\log n))$ por k regular y $|k|\ll H$ como antes.

Para $U<n^\epsilon$ se obtiene exactamente (6) usando $L/r\ge n^{24\epsilon}$. El recuento de ternas del §3 no usa ni la traslación del intervalo de m ni el tamaño de u. La cota de su contribución usa $V\le L/b$, y en el último total del §3 aparece L en el lugar de Q. El coste total del trozo para p fijo, al sumar en r, es por tanto $O(HL/\log^2 n)$. También vale para las fases racionales del §5. Para los centros racionales el número de m es el mismo y la cuenta de q por m se hace en longitud L, con $L/(Dr)\ge n^{4\epsilon}$. Da el mismo coste total del trozo.

Finalmente $J_0HL=HQ=KR$. Esto recupera (3) para la celda completa, con la unión de todos los recortes. Las deducciones del §4 se aplican tal cual. Esta extensión permite elecciones independientes de parámetros en los trozos de la partición especificada. No permite particiones arbitrarias de los primos en conjuntos dispersos.

**Control aritmético de la traslación.** En el trozo (1000,1020] tomamos $q=1013$, $r=31$, $k=3$, $j=110$, $h-c=0$, $\theta=37/101$, $d=0$ y $a/b=5/46$. Se cumple $kq+\lfloor\theta q\rfloor=rj$. Se obtiene $b\alpha-a=-15/3131$, $m=5$. Con $C_1=1$ el miembro izquierdo trasladado vale $655/3131$, inferior al radio $4946/3131$. El miembro izquierdo sin trasladar vale 5 y viola la cota. Se ha comprobado con fracciones exactas el ejemplo en ambos sentidos, como prueba de la identidad local sin suponer aquí las hipótesis de tamaño para la criba.
