# B-139 · Una mejora estricta en la reparación

26 de diciembre de 2026. La [lectura independiente de la transferencia](../../reviews/dilatacioncomun/informe.md) no encontró objeciones bajo el caso de (U) que se especifica abajo. El [lema de uniformidad](../franjadiv/alcance.md) recibió su propia revisión, con los resultados de Teräväinen y las dependencias externas allí detalladas. Se cotejaron 12 archivos y la salida en R139. La justificación analítica es escrita. Las dos lecturas son independientes de los autores respectivos. No se ha certificado todo el argumento en Lean.

## Resultado combinado

Fijados $0<b<a<1$, consideremos una asignación arbitraria de una clase por primo $n^a<p\le n$ que deja $h$ huecos. Escribamos $Q=n/\log n$. La [demostración](informe.md) da una elección de $0<s<b/a$ y una asignación al corte $n^b$ con a lo sumo
$$
 \max\{0,(s+o(1))h-(1-s+s\log s+o(1))Q\}
$$
huecos. Los errores son uniformes en la asignación inicial. El nuevo valor suficiente de $h/Q$ puede ser cualquier constante fija estrictamente inferior a $\Phi(s)=1/s-1+\log s$. Al ser $\Phi$ decreciente, se gana estrictamente para toda pareja de exponentes. No se ha producido aquí una asignación inicial con $O(Q)$ huecos para ningún exponente positivo fijo en una sucesión infinita.

## Compatibilidad de las hipótesis

Para cualquier franja de exponentes $B\subseteq(b,a]$ admitida en el informe y cualquier altura $C\ge1$ fija ponemos $N=\lfloor n^C\rfloor$. Para $\delta\in(0,b/(2C))$ fijo se aplican los resultados de B-140 a
$$
 c_d=\mu(d)1_{d\le N^{1-\delta}}1_{\text{todos los primos de }d\text{ pertenecen a la franja}}.
$$
Los módulos de los coeficientes son a lo sumo uno. Cada factor primo de $d$ es mayor que $n^b>N^\delta$. Para $z\le(2A+k+1)N$ entero positivo el número de primos de la franja que lo dividen es a lo sumo $(C+1)/b$ para $n$ suficientemente grande en función de $k,A$. Por tanto la suma truncada sobre divisores tiene módulo a lo sumo $2^{(C+1)/b}$, aunque haya truncamientos parciales en el último nivel. No se presupone que esa suma siga siendo un indicador. El centro es exactamente $\sum c_d/d$, el mismo que usa el §4.1. Ambos intervalos de aplicación están en $[1,(2A+k+1)N]$ y tienen longitud al menos $AN$. Para cada $k$ se necesitan órdenes entre 2 y $\max(2,k+1)$ y basta el ahorro $(\log N)^{-3}$. Con ello se absorbe el factor $O(\log n)$ del cambio de promedios. El error de la franja descartada se estima directamente sobre $z$ antes de este cambio. Así B-140 cubre el uso preciso en B-139.

## Ejemplo en la frontera

Para $a=0{,}36$, $b=0{,}18$, $C=1$ y $B=(1/4,1/3]$, las dos desigualdades estrictas de la receta de franja estrecha se convierten en igualdades. La fórmula integral (1) se aplica directamente. El nivel tres se incluye entero salvo un conjunto de medida cero y el cuarto es vacío. Con $\lambda=\log(4/3)$,
$$
 s=\tfrac23(1-\lambda+\lambda^2/2-\lambda^3/6),\qquad
 0{,}30721264<\Phi(s)<0{,}30721266.
$$
El caso que deja todos los primos nuevos independientes da $1-\log 2=0{,}30685281\ldots$. El número de franjas de la reserva usado en el certificado es suficiente y no se reivindica que sea mínimo. La optimización sobre franjas más amplias se estudia [por separado](../alturaoptima/informe.md).

