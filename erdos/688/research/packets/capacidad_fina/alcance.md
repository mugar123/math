# B-213 · Segundo término de corrección para la elección fraccionaria

Se aceptan como prueba escrita las fórmulas (1), (2), (12) y (16) del [informe](informe.md) con las precisiones siguientes. Los [dos](../../reviews/capacidad_fina/dictamen.md) [dictámenes](../../reviews/capacidad_fina/segunda.md) de Opus delimitan la lectura y valoran la [respuesta del orquestador](../../reviews/capacidad_fina/respuesta.md). Se solicitó Opus 5.6 y los dos registros de la interfaz indican también 5.5 y 5. Las búsquedas se repitieron desde cero, con idénticas tablas comprimidas. Ni las salidas del optimizador ni la optimalidad de los recorridos se usan como prueba.

Sea $L=\log n$. Se permiten distribuciones sobre las clases de cada primo en $(n^c,n]$. Si $F_n(c)$ es el máximo de la mínima suma de probabilidades de quedar cubierto en una posición, la primera fórmula es uniforme para $c$ en compactos de $(0,1)$.
$$
 F_n(c)=-\log c+C/L+K/L^2+o(L^{-2}),\qquad
 \varepsilon_n\le \varepsilon_n^*=
 \frac1e+\frac C{eL}+\frac{K+C^2/2}{eL^2}+o(L^{-2}).
$$
La igualdad se refiere al umbral **fraccionario**. Ambos desarrollos son asintóticos, sin una cota numérica del resto a tamaño dado. El argumento de los huecos (12) sirve para cualquier elección, también entera. Se pesan las repeticiones. Para $c=\exp(-1+C/L+\zeta/L^2)$ con $\zeta$ acotado se deducen al menos $(\frac35(\zeta-K)_+-o(1))n/L^2$ huecos en la elección entera.

Se han contrastado los extremos
$$
 0{,}148821703710<C<0{,}14923041,\quad
 0{,}0847513<K<0{,}1267283,\quad
 0{,}0352521<(K+C^2/2)/e<0{,}0507171.
$$
La certificación requiere los resultados de [B-106, incluida la cola del §4](../perfil/informe.md) y [B-107](../fraccional/informe.md), el [verificador racional](verificar.py), las dos comparaciones enteras de H4 en el [contraste suplementario](../../reviews/capacidad_fina/contraste.py) y la prueba escrita. En (5) se aplica el límite de un término **a cada traslación por separado antes de promediar**. Se fija un representante acotado en toda la recta. Después de promediar pueden contribuir dos términos. El programa de producción calcula una cota superior del cruce. Su posición a la derecha de 14 se deduce de $8/(3(C_+-C_-))>3^7$ como se detalla en la respuesta.

**Relación con la ronda 5.** La segunda lectura no incluía la fuente de esa ronda. He cotejado su [definición truncada](../../../concentracion/ronda5/capacidad_geometrica.md). Si $C_\delta$ es allí el ínfimo truncado sobre perfiles continuos en $[0,1]$, entonces $V_{1,\delta}\le C_\delta$ porque para esos perfiles el máximo de fases domina al supremo esencial. Para un perfil continuo en la recta soportado en $[0,1]$ ambos máximos coinciden, pues las sumas periódicas son continuas y los términos adicionales no negativos. Sus costes truncados están acotados superiormente por los completos. Restringiendo a esos perfiles en (6) se obtiene $C_\delta\le C$. Ahora $0\le C-V_{1,\delta}\le42\sqrt{\delta}$ da la coincidencia de las constantes al tomar el límite. Es una observación que no interviene en (1), (2), (12) ni (16).

El primer término es $1/e$ y la corrección positiva. Este resultado describe con más precisión el límite de los argumentos que solo asignan pesos a posiciones. Queda abierta la pérdida que impone elegir una sola clase por primo.
