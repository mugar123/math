# B-247 · Masa y coste del recuento

Acepto [los dos teoremas de Lean](../../../SieveMass.lean) con el matiz de aplicación señalado por el [lector independiente](../../reviews/lectura_masa_criba/informe.md). La masa $B(D)$ de B-246 es al menos $\log(D+1)/2$, incluido $D=0$. Recibiendo la desigualdad universal de [B-246](../criba_cuadrado/alcance.md), el número de primos de $(A,A+H]$ es a lo sumo $16H/\log H$ para $\log H\ge8$ y $H\le A$, admitiendo las dos igualdades.

En la aplicación del §4 del [informe](informe.md) a la bajada de $v$ a $u$, los primos que se incorporan son los de $(n^u,n^v]\cap(0,n]$. Basta $v\le1$ para poder omitir la intersección. Con $n=4096$, $u=1$, $v=13/12$ la banda sin tope incluye 4099 y en el problema ese primo no se incorpora. El [control](../../reviews/lectura_masa_criba/control.py) se reprodujo en dos modalidades y la mutación de la masa se detectó en 8, con salida 10.
