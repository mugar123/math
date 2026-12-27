# C-24 · Corrección de la referencia y alcance

La [prueba escrita](informe.md) se aplica a $\rho(u)=1/\log n$, $y=n^{1/u}$ y a todos los primos $y<p\le n$. Se elige una clase por primo. Únicamente para $n^{0{,}251}<p\le n/4$ se impone la clase del mismo entero exterior $b$. La distancia mínima a las posiciones se escribe $a+1$. Para cada $B\ge0$ fijo y $0\le a\le n(\log n)^B$ queda
$$
 h\ \ge\ (1/3-o_B(1))\,n/\log n.
$$
Se incluye $b=n+1$ para $a=0$. El caso de un centro en $[0,n]$ tiene [otra cota](../polimath/alcance.md).

**Sustitución en el §1.** Para evitar una ambigüedad entre dos artículos de Gorodetsky, en el primer párrafo que sigue a la fórmula de $\Psi$ usaremos solo el teorema 1.2(1), ecuación (1.5), de [Smooth numbers and the Dickman ρ function, versión 6, p. 2](https://arxiv.org/pdf/2211.08973v6). La copia facilitada al revisor es la de este artículo. El artículo sobre $\Lambda$ citado en C-14 es otro. Se cotejó el enunciado de (1.5) y se comprobó la aplicación que sigue.

En la notación de la prueba, $L=\log n$, $t=\log L$, $1/3\le z\le 2$, $n^{0{,}74}\le W\le 2nL^B$ e $Y\in\{y,y/4\}$. Con $x=zW$, $v=\log x/\log Y$, se cumple $\log Y\sim L/u\gg(\log\log x)^{5/3+1/4}$, de hecho con cociente tendente a infinito, e $Y\le 3x/4$. Así
$$
 \Psi(x,Y)=x\rho(v)\big(1+O(\log(v+1)/\log Y)\big).
$$
El error relativo es $O(u\log u/L)=o(1)$. La diferencia entre $v$ y $u-\log_y p$ es $O_B((t+u)u/L)$, incluso con $Y=y/4$. La derivada logarítmica de $\rho$ es $O(\log u)$ en $[0{,}7u,1{,}1u]$. El producto de ambas cotas tiende a cero. Esto permite el cambio de argumento sin ningún factor adicional. La misma referencia basta para los prefijos del §4, aplicándola desde $\epsilon n$ para $\epsilon>0$ fijado y usando monotonía por debajo antes de hacer $\epsilon\downarrow0$. La diferencia de prefijos no se utiliza para la cota inferior en una ventana de anchura relativa logarítmicamente pequeña. Esa parte requiere el intercambio de primo del §1.

Las relaciones $u\sim t/\log t$ y $\rho(u-1)\sim t/L$ se pueden obtener directamente de [C‑14, §2](../frontera_centro/informe.md), como señala el [dictamen independiente](../../reviews/ventanaext/informe.md). Se mantiene disponible la prueba de [C‑17](../desplazados/alcance.md). El revisor no volvió a comprobar toda la deducción analítica de C-19 y C-20. Su hora de cierre consignada en el texto es aproximada. El registro de ejecución de Orca indica 419 segundos.

**Control finito.** El [resultado repetido](../../reviews/ventanaext/repeticion.log) confirma los 7482 ensayos de capacidad, 1568 de sustitución y 35 de localización, con rechazo de la capacidad alterada. Se ensayan divisores y cajas pequeñas. Esto no comprueba las tasas asintóticas, el coste de las celdas descartadas ni los teoremas de distribución. C‑24 queda como argumento escrito y revisado con la sustitución anterior.

