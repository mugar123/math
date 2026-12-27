# B-152 · Arcos en los índices de las filas

Se admite el resultado escrito en el alcance del [informe](informe.md), SHA-256 `22809a07a4add12663875d97e485b36c869ef62d0656226deba4c6f451030f21`, tras [revisión independiente](../../reviews/estructura_filas/informe.md). El revisor reconstruyó el paso de las frecuencias locales a una frecuencia común salvo excepciones de peso pequeño y una segunda demostración de la dispersión en el caso racional.

Para $0<u<v<1/2$ fijos, sean $A,B$ dos subfamilias disjuntas de primos de $(N^u,N^v]$ con $\sum_{p\in A}1/p\ge c_0>0$. Elegimos una clase por primo. Si $x$ pertenece a la fila de $p\in A$ aparece en ella con índice $t_p(x)$ empezando por cero. Se marca el punto si $\ell_p t_p(x)/p$ módulo uno pertenece a un arco $J_p$. El entero $\ell_p$ no es múltiplo de $p$. El arco y ese entero pueden elegirse para cada fila después de ver todas las clases. Sean $I_p$ la indicadora de la fila, $\Psi_p$ la de la marca y $\bar\Psi$ la proporción de las incidencias de $A$ marcadas. Para cualquier conjunto $E$ de posiciones se cumple
$$
 \frac1N\left|\sum_{x\in E}D_B(x)\sum_{p\in A}I_p(x)
             \big(\Psi_p(t_p(x))-\bar\Psi\big)\right|
 \ll_{u,v,c_0}\delta\log(2/\delta),
 \qquad \delta=\min(1,\sqrt{W/N}+N^{-\eta}),
$$
con $\eta>0$ explícito en el §1 y $W=\sum_x(D_A(x)+D_B(x)-1)_+$. Los sumandos fuera de la fila se interpretan como cero.

La prueba controla simultáneamente todos los $E$ comunes a las filas, incluso si se escogen al final. No se permite escoger las posiciones por incidencia. Si $W=o(N)$, una ventaja fija en un conjunto de masa de cruces comparable con $N$ es imposible. Lo pendiente es probar que las clases de toda cobertura hipotética tienen que producir esa ventaja u otra contradicción. El [control independiente](../../reviews/estructura_filas/control.py) reproduce las diferencias finitas de los cuantificadores y un ejemplo que impide suprimir las excepciones del levantamiento. El argumento no está formalizado en Lean.
