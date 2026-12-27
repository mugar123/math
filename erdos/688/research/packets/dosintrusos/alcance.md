# B-151 · Dos posiciones por primo de reserva

Aceptación escrita del 26 de diciembre de 2026 a partir del [informe](informe.md) y el [dictamen independiente de Codex](../../reviews/dosintrusos/informe.md). Se mantienen las entradas analíticas y combinatorias allí indicadas, con las precisiones de [C-13](../aristasmixtas/alcance.md).

Para cada $0<\kappa<1/2$ fijo, sean $L=\log n$, $\rho(u)=\kappa/L$ con $\rho$ de Dickman, $y=n^{1/u}$ y $g=\lfloor n e^{-5\sqrt L}\rfloor$. Para todo entero $n$ suficientemente grande hay una elección de una clase por primo impar $p\le n/2$ tal que, simultáneamente para $2\le z\le y$, los huecos al usar las clases con $z<p\le n/2$ son la misma lista $H$. Todas sus distancias con signo a $\lfloor n/2\rfloor$ son coprimas a cada primo impar hasta $y$. Con todos los primos $n/2<p\le n$ quedan $F(H)=|H|$ en la relajación fraccionaria e $I(H)=|H|-g$ en la optimización entera.

El ejemplo incluye $\kappa=1/4$, que quedaba en el borde de [B-147](../listacritica/alcance.md). La demostración por parejas deja abierto $1/2$. Los primos hasta $n/2$ permanecen fijados. No se puede deducir una obstrucción al óptimo global de Erdős, donde también se eligen esas clases.

El dictamen sobre la [prueba escrita](informe.md) de huella `dedbca273dd7cd474b4eed42ec112a8f9d12883a83ec4818964d628085fe92de` comprueba la conservación de los dos signos de cada primo de reserva. El [control independiente](../../reviews/dosintrusos/control_revisor.py) ensaya las dos paridades de $n$ y detecta la pérdida de un signo al suprimir una exclusión. Ni el control ni la revisión constituyen formalización en Lean.
