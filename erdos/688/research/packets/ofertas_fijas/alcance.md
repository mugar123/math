# B-171 · Qué falta para aplicar la condición sobre listas fijas

Se admite como prueba escrita la [transferencia](informe.md) de huella `aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515`, ecuaciones (1)–(12), y las implicaciones de su §7. Se ha cotejado el [dictamen independiente](../../reviews/listas_fijas/dictamen.md), de huella `0620820b97c35c60d2c5e60f1b4ac8b51b97fb3f528c7609151e60a4480fffb3`, con los originales. Queda fuera de esta decisión la ley auxiliar al final de §6. Hace falta detallar la inducción condicionada en el historial y revisarla por separado. Ningún criterio numérico la usa.

## Una condición suficiente

Para cada $n$ grande, sea $P$ el conjunto de primos $n^{0{,}37}<p\le n^{0{,}495}$ y $\alpha=n^{-1/300}$. Se busca **una familia** de listas $M_p$ de $\lfloor\alpha p\rfloor$ clases por primo. Se exige lo siguiente para **cada** subconjunto $A\subseteq P$ con $\sum_{p\in A}1/p\le0{,}3\alpha$ y **cada** elección de una clase de la lista respectiva por primo de $A$. Si $D_A(x)$ es el número de aciertos en $x$, se pide
$$
 d_0\sum_{x=1}^n \binom{\max(D_A(x)-1,0)}{2}\le n^{99/100}.
$$
Con $d_0=24$ bastaría para mejorar estrictamente $1/e$. Con $d_0=49$ daría $\limsup\varepsilon_n<0{,}3599$. La segunda condición es más fuerte. **No se ha demostrado la existencia de ninguna de las dos familias.** Tampoco basta una sola elección de clases dentro de cada lista.

Lo demostrado incondicionalmente es la transferencia. Dada cualquier familia de esas listas y cualquier perfil libre de la banda, se pueden trasladar todas las clases por el mismo entero y conservar aquellas ofrecidas. Para algún traslado la masa recíproca conservada es $(1+o(1))\alpha\log(99/74)$ y la suma ponderada de ternas es al menos $\alpha^3$ veces la original, salvo $o(n\alpha^3)$. De ahí que una asignación con $h\le n/50000$ en $0{,}36$ y $n$ suficientemente grande forzase una violación para $49$ en **todas** esas familias. La suma mide parejas de aciertos posteriores al primero en cada posición. No cuenta posiciones distintas.

## Precisiones de integración

* (2) vale para cualquier perfil. En (3) se usa uno minimizante de la pérdida. Maximiza la suma normalizada de ternas solo salvo $O(R)$, suficiente porque $R=o(\alpha^3)$. La estimación de la proporción de traslaciones malas es una cota superior. El error de Mertens $O(1/\log n)$ no garantiza por sí solo el error que se necesita a escala $\alpha^3$.
* El orquestador repitió el [control racional](verificar.py), incluido el fallo adverso, con y sin optimización de Python. La suma de la serie positiva de la exponencial hasta grado diez en $1{,}0219323$ excede $10000/3599$ en más de $8{,}95\cdot10^{-6}$. Para el criterio con relleno, el valor de $t^2/2-t^3/6$ en $t=0{,}291$ es $0{,}0382334715$. Se usó sin redondear. Una aproximación numérica más holgada en el dictamen no se necesita. No hay un umbral efectivo demostrado para $n$.
* El dictamen reconstruye la criba directamente. Su lectura es parcial respecto de los antecedentes históricos. Las fuentes de la transferencia, sus huellas, la base y las ejecuciones se comprobaron por separado. La petición se hizo con Claude Code y el modelo solicitado Opus 5.6. El registro de uso cita también Opus 5.5 y Opus 5.
* Los ensayos propuestos al final de la revisión son sugerencias. El argumento de un centro común solo controla ese caso, y no toda la masa a grados altos. Un caso finito que supere el umbral tampoco refutaría por sí solo una afirmación eventual. Queda por controlar la suma sobre todas las posiciones para las selecciones posibles.
