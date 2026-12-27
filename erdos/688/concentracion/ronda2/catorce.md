# Catorce colores y límite del recuento agregado

**Agente de concentración.** Continuación escrita de [gran_criba.md](gran_criba.md). Las dos partes usan cortes distintos. [catorce.py](catorce.py) comprueba con racionales tanto el criterio suficiente como el modelo que delimita su alcance.

## 1. Condición suficiente de reparto

Mantenemos los centros de tamaño $O(n)$ en el tramo de exponentes $(0.36,0.64]$, permitiendo ahora catorce colores. Definimos el peso de los pares mixtos del mismo color

$$\tau_n=\sum_{\substack{n^{0.36}<p\le\sqrt n<q\le n^{0.64}\\pq\le n,\ \chi(p)=\chi(q)}}\frac1{pq}.$$

Si $\liminf\tau_n\ge0.00225$, entonces $U>0.000002n$ para todo $n$ suficientemente grande. Es suficiente, por ejemplo, que cada color reciba al menos una fracción asintótica $1/19$ de la masa recíproca en cada prefijo fijo $(n^{0.36},n^x]$, $0.36<x\le0.5$. En ese supuesto, para cada tramo fijo de exponentes de $q$ usamos el prefijo determinado por su extremo superior, aplicamos Mertens y finalmente afinamos la partición. Así,

$$\liminf\tau_n\ge\frac1{19}\int_c^{1/2}\log\frac{1-y}{1/2}\,\frac{dy}{y}>0.00225.$$

En este caso la cota de huecos mejora a $U>0.00005n$. La hipótesis de prefijos se cumple si los colores están equidistribuidos en cada intervalo fijo de exponentes.

Para la demostración, en la sección 2 del informe anterior tomamos $x=0.43$. Agrupamos las dos últimas bandas y escribimos $y=k+r$, $s=l+m+u+v$. Se comprueba para los catorce colores que

$$15 j y-9\binom j2+(110-28j)i+(45-15j)s\le45(j+y-1)_+.$$

Tras aplicar el lema de la gran criba al tercer primo en la primera banda, los coeficientes inferiores normalizados de $i,l,m,u,v$ son $A,B,C,B,C$ respectivamente, donde

$$A=6/5-28\lambda/45,\quad B=2/3-\lambda/3,\quad C=1-\lambda/3,\qquad
\lambda=\log(x/c),\quad\mu=\log(0.5/x).$$

Para los tres primeros se procede como antes por Jensen, ya que $AC>B^2$. Para $u,v$ conservamos solo los pares de producto $\le n$. El recuento por congruencias y $C>B>0$ dan $B\tau_n n+o(n)$ como cota inferior de su contribución. La eliminación de la banda $(\sqrt n,D\sqrt n]$ de la prueba anterior vuelve a costar $o(1)$ en recíprocos. Queda

$$\frac Wn\ge
\frac13\int_c^x\log\frac{1-y}{x}\,\frac{dy}{y}
-\frac{\lambda^2}{10}
+\frac{A\lambda^2+2B\lambda\mu+C\mu^2}{28}+B\tau_n+o(1).$$

El programa certifica los márgenes anteriores. Así, una cobertura con catorce centros en una subsucesión exigiría que el peso mixto se mantuviese por debajo de $0.00225$ en esa subsucesión para $n$ suficientemente grande.

## 2. Modelo exacto para los datos agregados del argumento de trece centros

Aquí volvemos al corte $x=0.422$ y escribimos $L,M,R$ para las tres bandas. Consideramos solo frecuencias formales de los tipos de posición. Las condiciones que probamos compatibles con $U=0$ son las siguientes.

- Los primeros momentos de cada banda son sus masas recíprocas límite.
- Los pares $LL,LM,MM$ tienen sus masas exactas y en cada tipo la fracción del mismo color es $1/14$.
- Los recuentos $LR,MR$ alcanzan las cotas inferiores dadas por los pares elegibles con producto a lo sumo $n$.
- Cada color puede aportar dos primos, con a lo sumo uno de $R$. Las desigualdades del lema de la gran criba para un tercer primo de $L$ o $M$ se cumplen para las cinco clases de pares del mismo color.
- No se exige masa mínima para los pares $LR,MR$ del mismo color. Tampoco se asignan identidades concretas a los primos, ni posiciones aritméticas a las intersecciones.

Usamos $\lambda,\mu$ como antes con el nuevo corte y ponemos $h=\lambda+\mu$. Las masas de pares de las dos primeras bandas son

$$T=(\lambda^2/2,\lambda\mu,\mu^2/2).$$

Para cada componente de $T$ tomamos su fracción $1/14$ como un par del mismo color en una posición. A ese par le añadimos una incidencia de otro color de $L$ con probabilidad $13\lambda/14$, una de $M$ con probabilidad $13\mu/14$ y ninguna con la probabilidad restante. La disyunción de estas tres alternativas es parte del modelo. Así los momentos de tercer orden entre el par y otra incidencia de $L$ o $M$ tienen factores respectivos $13\lambda/14$ y $13\mu/14$, por debajo de las cotas del lema. No hay pares mixtos del mismo color. Restando los pares ya utilizados, los objetivos pendientes son

$$\left(\frac{13}{14}(1-h/7)T,\quad
\int_c^x\log\frac{1-y}{1/2}\frac{dy}{y},\quad
\int_x^{1/2}\log\frac{1-y}{1/2}\frac{dy}{y}\right).$$

Para cumplir esos cinco objetivos usamos posiciones con catorce colores distintos y grados $(j,k,r)$ entre los cinco siguientes,

$$(4,0,10),\quad(4,2,8),\quad(5,2,7),\quad(5,5,4),\quad(5,8,1).$$

Cada columna del sistema es $\big(\binom j2,jk,\binom k2,jr,kr\big)$. El programa certifica la inversa racional de esta matriz y la positividad de las cinco masas $w_i$ que da al aplicarse a los objetivos. Los términos usados hasta aquí consumen una redundancia

$$w_* =\frac{h^2}{28}\left(1+\frac{13h}{14}\right)+13\sum_i w_i<0.02162<\omega.$$

Todas las bandas tienen primeros momentos sobrantes. Completamos con incidencias simples salvo una masa $\omega-w_*$ de posiciones dobles ocupadas por primos de la banda libre de exponentes $(0.64,1]$. Hay masa suficiente en esa banda. La suma de los primeros momentos es $1+\omega$, la redundancia es $\omega$ y por ello la masa total de posiciones no vacías es uno.

Este modelo descarta una prueba para catorce centros basada **solo en las condiciones agregadas enumeradas**. No proporciona residuos. En particular, no explica cómo disponer realmente los colores para hacer desaparecer todos los pares mixtos del mismo color con los demás momentos fijados. La interacción entre la distribución de los colores según el tamaño de los primos y las incidencias de la banda alta es información adicional pertinente.

Reproducción desde Erdos688

~~~sh
python3 -B concentracion/ronda2/catorce.py
~~~
