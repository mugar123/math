# B-193 · Revisión de los refinamientos por orden y por segmentos

26 de diciembre de 2026. Acepto como argumento escrito los §§7–8 de la [propuesta de B-185](../segmentos/informe.md) con los límites del [dictamen independiente](dictamen.md). La revisión tomó las estimaciones previas de B-163, B-79 y B-170 tal como ya se usaban en [B-185](../../packets/primer_libre/alcance.md). El revisor no repitió esas tres pruebas. El orquestador comprobó el manifiesto, el [control](../segmentos/control.py) y el valor de los dos márgenes. El [registro](registro.json) de la consulta de Opus identifica 5.6 y 5.5.

## La cifra

En el mismo modelo de ofertas escasas, usando todos los primos del corte $0{,}36$, con probabilidad tendente a uno, todo perfil que deje a lo sumo $n/50000$ huecos y obtenga $T=s_C\ge0{,}02182$ de las ofertas satisface
$$
 x=\sum_{\substack{p\in C\\p>n^{3/4}}}1/p<0{,}0011533.
$$
Para ello se retiene la masa disponible hasta $n^{3/4}$, que depende de $x$. El cálculo a 60 cifras de precisión da para $\Phi(0{,}02182,x)-1/50000$ aproximadamente $8{,}2772\cdot10^{-13}$ en el extremo anunciado y $-7{,}0196\cdot10^{-13}$ en $0{,}0011532998$. El control racional de la propuesta certifica los signos. Es un umbral de esa estimación asintótica. No se deduce un tamaño efectivo ni una restricción sobre cuántos primos libres deben aceptar las ofertas.

## Comparación de segmentos

Acepto (A)–(E) con el conjunto de etiquetas $P$ **común** a los segmentos, el límite de segmentos de B-185 y las restricciones para la altura $K$ del §8. En (D) el conjunto inicial de supervivientes depende solo del perfil inferior. Las filas de $B_0$ preceden a las consultas, por lo que no hay que excluir una fila propia. Se usa una única función en la criba. La corrección $\rho_j$ se calcula con las filas ya conocidas, y la sustitución por la corrección global se hace después en el sentido $\rho\le\rho_j$.

En el paso al límite la desigualdad $\log(1+t)\ge t-t^2/2$ controla el producto por abajo. Pasar de un extremo del tramo al peso puntual cuesta a lo sumo $e^T\max t_k$ por unidad de masa. En (F) hace falta $B\le n^u<C$ en una banda interior fija con separación en el exponente y altura fija. Allí $k_d\le 1_{d=0}+2\eta$. Los bloques iniciales descartados cuestan como máximo $K\sum_i(t_i+|C_i|/n)=o(1)$ al restringir la suma a esos bloques. Esta igualdad no está establecida en el orden inverso.

El §8 del dictamen señala una condición suficiente para obtener la cota exponencial cuando $C$ precede a $B$. Queda abierta la minoración allí propuesta. Ninguna de estas mejoras cambia por sí sola el exponente general.
