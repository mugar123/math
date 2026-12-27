# B-126 · Restricción con pesos y liberación simultánea

Codex, agente restar. Argumento escrito para revisión. Uso UR con [su alcance](../reparar/alcance.md), incluidas las consecuencias de Mertens y del teorema de los primos usadas en sus §§4–5. Las probabilidades siguientes son elecciones nuestras, válidas frente a una cobertura fija arbitraria.

## Resultado

Escribo $t=1/θ$, $u=1-s$, $0<s<1$, $Φ(s)=1/s-1+\log s$. Para $n/m\to t>1$ fijo doy tres pruebas suficientes para concluir
$$
 \liminf \varepsilon_m/\varepsilon_n\ge s.                       \tag{1}
$$
Se puede tomar el supremo de los $s$ que pasen cualquiera de ellas. Los dos desarrollos siguientes describen cotas para ese límite inferior, tomando primero el límite en los tamaños.

* Si $t=1+d$ y $d\downarrow0$, se obtiene
$$
 1-\sqrt{2d}+\tfrac{11}{6}d+O(d^{3/2}).
$$
La restricción simple con UR daba $4/3$ en lugar de $11/6$. El coeficiente nuevo es óptimo para el modelo de recuento por primo del §3.
* Si $t\to\infty$, se obtiene
$$
 \frac1{\log t+\log\log t+1-\Delta+o(1)},\qquad
 \Delta=\sum_{j\ge1}\left(\frac1j-\frac1{\sqrt{j(j+1)}}\right)-\frac16>0{,}39.
$$
Para $k$ bloques consecutivos de igual peso con $k=\lfloor t\rfloor$ y UR sin corregir longitudes, la constante correspondiente era $1+\gamma$, donde $\gamma=\lim(H_k-\log k)$ y $H_k=\sum_{j=1}^k1/j$. Corregir las longitudes da $1$. El peso parabólico ahorra además $\Delta$.

## 1. Regla finita y paso al límite

Partimos de cobertura completa en $n$ con corte $y<m$. Elegimos una progresión de $m$ términos dentro de $[1,n]$ con una ley prefijada, de paso coprimo con cada primo original (basta paso fijo menor que $y$). Sea $N_p$ el número de términos de la clase original de $p$ sobre la progresión. La preimagen es una clase módulo $p$, por invertibilidad del paso. Para $1<z<y$ sean $s_0=\prod_{z<q\le y}(1-1/q)$ y $E=\sum_{z<q\le y}q^{-2}$ sobre primos. Basta
$$
 s_0\sum_{m<p\le n}\mathbb E N_p
   < \sum_{y<p\le m}\mathbb E(1-s_0)^{N_p}-E\pi(m).          \tag{2}
$$
En efecto, existe una progresión con margen positivo antes de promediar. Los huecos al retirar los primos grandes son a lo sumo la suma izquierda sin $s_0$. Para cada primo retenido el número de posiciones atribuidas disjuntamente es a lo sumo $N_p$. Aplica (4) de UR en esa progresión. Así se liberan simultáneamente los primos y se toma la parte positiva solo al final.

Con $x=p/m$, $h=\lfloor1/x\rfloor$, $f=1/x-h$, siempre $N_p\in\{h,h+1\}$. Si $B$ acota superiormente $\mathbb E N_p$, acotamos la contribución retenida por abajo mediante
$$
 R_s(x,B)=u^h(1-s\min(1,B-h)).
$$
Para los descartados usamos $\min(1,B)$. Sean $G$ la integral de la primera expresión en $(0,1)$ y $C$ la de la segunda en $(1,t)$, usando las cotas límite indicadas abajo. El test es $G/s>C$.

Justificación para cortes móviles. Elegimos $y$ con cobertura y $\log y=(1+o(1))\varepsilon_n\log n$ aproximando el supremo desde abajo. Por UR §5, $y\to\infty$ e $y=o(m)$. Tomamos $z=y^s$, así $s_0\to s$ y $E=o(1)$. Dividiendo (2) por $Q_m=m/\log m$, las sumas se comparan con las integrales por la cuenta de primos de UR en cada intervalo fijo $am<p\le bm$ de masa límite $b-a$. En $x\ge\eta>0$ las fórmulas tienen solo un número finito de fronteras y convergen uniformemente fuera de entornos arbitrariamente pequeños de ellas, por sus expresiones continuas por tramos. Se aproxima por escalones y en $x<\eta$ se pierde a lo sumo $\pi(\eta m)/Q_m\to\eta$. Esto prueba la suficiencia con margen estricto y da (1) porque $\log n/\log m\to1$. También vale para cualquier corte inicial divergente $y=o(m)$ con cobertura, dando corte $y^s$.

## 2. Bloques y progresiones de paso fijo

Para cualquier entero fijo $k$ con $km\le n$ finalmente, elegimos uno de los $k$ bloques consecutivos de longitud $m$ del prefijo de longitud $km$, uniformemente. También se puede elegir una de las $k$ progresiones de paso $k$ que particionan ese prefijo. Ambas leyes dan exactamente las mismas medias para cada clase, pues la suma de las longitudes es su cuenta en el prefijo. Incluso la distribución de $N_p$ coincide por tener dos valores consecutivos. El peor caso por primo es
$$
 B_k=\lceil k/x\rceil/k,\qquad C_k=H_{k-1}+(t-k)/k.
$$
En efecto, en $1<x<k$ se integra $(1+\sum_{j=1}^{k-1}1_{x<k/j})/k$ y en $k<x<t$ queda $1/k$. Para $x<1$ la proporción máxima de clases largas es $\lceil kf\rceil/k$. Por tanto el primer test es
$$
 Φ(s)+\int_0^1 u^h(1-\lceil kf\rceil/k)\,dx>C_k.              \tag{3}
$$
Aquí usamos $\int_0^1 u^{h+1}dx=sΦ(s)$ de UR. Si $t$ es entero y $n/m$ se aproxima por debajo, se usa $k<t$ o el test parabólico. Para $k\to\infty$, $s\to0$, la integral añadida tiende a $\gamma$, pues $1-\lceil kf\rceil/k$ difiere de $1-f$ en a lo sumo $1/k$ y
$$
 \int_{1/(h+1)}^{1/h}(1-f)dx=1/h-\log(1+1/h).
$$
Estas sumas parciales convergen al ser positivas y acotadas por la suma telescópica de $1/h-1/(h+1)$. Esto justifica también la definición de $\gamma$. El paso fijo no mejora este promedio particular. Para una sola progresión el máximo por clase sigue siendo $\lceil m/p\rceil$.

## 3. Cerca de uno y límite del método

Para $1<t<2$ tomamos los bloques inicial y final con igual probabilidad. En
$$
 I_h=\left(\max\{(1-d)/h,t/(h+1)\},1/h\right),\quad h\ge1
$$
interpretamos un intervalo invertido como vacío. Con los parámetros finitos $d=(n-m)/m$, si $p/m\in I_h$ no caben $h+2$ aciertos en $[1,n]$ y tampoco $h+1$ en la intersección de longitud $2m-n$. Por tanto al menos uno de los dos bloques es corto. Se gana al menos $su^h/2$ sobre la estimación de UR. El segundo test es
$$
 Φ(s)+\tfrac12\sum_{h\ge1}|I_h|u^h>d.                         \tag{4}
$$
Para $d<1/3$, solo $h=1$ aporta ya $du/2$. Los demás suman $O(du^2)$ para $u\le1/2$ por $|I_h|\le d/h$. La raíz con solo el primer sumando es única por crecimiento estricto en $u$ y satisface
$$
 d=u^2/2+2u^3/3+du/2+O(u^4).
$$
Primero $u\sim\sqrt{2d}$ y luego sustituir $u=\sqrt{2d}+a d$ da $a=-11/6$ al anular el término de orden $d^{3/2}$. El error en $u$ es $O(d^{3/2})$ por la derivada de orden $\sqrt d$. Sin el sumando $du/2$ sale $a=-4/3$.

**Obstrucción precisa.** Supongamos que se fija cualquier ley de bloques y se maximiza por separado $\mathbb E N_p$ sobre los residuos de cada primo en (2), sin explotar compatibilidad ni solapamientos entre primos. Para $d<1/3$ solo cabe paso uno para tamaños grandes. Cada descartado puede alcanzar el punto $m$, común a todos los bloques. Para $x<1$ con $hx<1-d$ se pueden colocar $h+1$ puntos en la intersección común. El resto de la banda $h$ tiene anchura a lo sumo $d/h$, así que para $h\ge2$ toda ganancia dividida por $s$ es $O(du^2)$.

Para $h=1$ en $1-d<x<1$ sea $D=n-m$, $b=m-p$. Los comienzos $a$ de bloques $[a+1,a+m]$ están en $[0,D]$ entero. La pareja $b,b+p$ sirve para $0\le a<b$ y la pareja $D+1,D+1+p$ para $D+1-b\le a\le D$. Así la probabilidad máxima $M_b$ de ver dos puntos domina las masas de los primeros y últimos $b$ inicios. Para anchos complementarios $b,D+1-b$ las dos masas complementarias suman uno. Para evitar cualquier hipótesis sobre primos en intervalos diminutos, definimos en $0\le v\le1$ la función creciente
$$
 A(v)=\max\{\Pr(a/D\le v),\Pr(a/D\ge1-v)\}.
$$
Se tiene $A(v)+A(1-v)\ge1$ por complementariedad y $M_b\ge A((b-1)/D)$. La suma sobre primos de este minorante en la banda, dividida por $Q_m$, es al menos $d/2-o(1)$. En efecto, en una partición de $[0,1]$ en $J$ partes iguales la suma inferior difiere de la integral en a lo sumo $1/J$ por monotonía, incluso si cambia la ley con $n$. Cada parte pesa $d/J+o(1)$ por la cuenta de primos para $J$ fijo, y luego se hace crecer $J$. Se gana a lo sumo $du/2+O(du^2)$ en el test límite. Esto prueba la optimalidad indicada dentro de ese modelo. Elegir la ley después de estudiar la cobertura o mejorar la reparación queda fuera de esta obstrucción.

## 4. Peso parabólico para bloques cortos

Pongamos $D=n-m$, $T=D/m$. Tomamos inicio $a=\lfloor V\rfloor$ con $V$ de densidad $g(v/D)/D$, donde $g(w)=6w(1-w)$ en $[0,1]$ y cero fuera. Para $r>0$ definimos
$$
 M(r)=\max_{l\ge1}\left(\tfrac32 l-\tfrac12 l(l^2-1)r^2\right)
 =\tfrac32\sum_{j\ge0}[1-j(j+1)r^2]_+.
$$
Toda suma de $g$ sobre una retícula de paso $r$ es a lo sumo $M(r)$. En efecto, sus $l$ puntos en el soporte son consecutivos. Escribir $g(w)=3/2-6(w-1/2)^2$ y centrar su media en $1/2$ maximiza la suma cuadrática con signo negativo. La suma de los cuadrados de los desplazamientos en unidades del paso es $l(l^2-1)/12$ por suma de enteros y cuadrados. Si no hay puntos la cota es inmediata. Las diferencias sucesivas del polinomio en $l$ son los términos de la serie antes de tomar parte positiva, decrecientes, lo que prueba la igualdad.

Para cada índice $i=1,\ldots,m$ del bloque, el suceso $a+i\equiv c_p\pmod p$ corresponde a intervalos de longitud uno con inicios separados por $p$. Integrando primero en la coordenada interna de esos intervalos, la probabilidad es a lo sumo $M(p/D)/D$. Por suma vale
$$
 B_T(x)=M(x/T)/T.
$$
El tercer test, válido para todo $t>1$ con $T=t-1$, es
$$
 Φ(s)+\int_0^1 u^h[1+h-B_T(x)]_+\,dx
   >\int_1^t\min(1,B_T(x))\,dx.                               \tag{5}
$$
También se puede usar la integral derecha sin truncar. Llamémosla $C^*$. Para $J$ máximo entero no negativo con $J(J+1)<T^2$ se obtiene
$$
 C^*=\tfrac32+\sum_{j=1}^J\frac1{\sqrt{j(j+1)}}-
 \frac{3J}{2T}+\frac{J(J+1)(J+2)}{6T^3}.
$$
En efecto, el término constante se integra sobre longitud $T$ y los demás desde $1/T$ hasta $1/\sqrt{j(j+1)}$ en la variable $r=x/T$. Como $J=T+O(1)$,
$$
 C^*=\log t+\gamma-\Delta+o(1).
$$
La serie de $\Delta$ converge por comparación con $1/j-1/(j+1)$. La desigualdad decimal se deduce de los primeros mil sumandos, redondeando cada inversa de raíz por exceso a múltiplos de $10^{-12}$ mediante raíz cuadrada entera, como hace el verificador.

Además
$$
 1\le rM(r)\le 1+\tfrac12(1+r)r^2.
$$
La primera desigualdad sale al promediar el desplazamiento de la retícula en un período, pues $\int g=1$. Para la segunda, el maximizador puede tomarse con $(l-1)l r^2\le1$, de donde $v=lr\le1+r$. Entonces $rM(r)=3v/2-v^3/2+vr^2/2$ y los dos primeros términos suman a lo sumo uno, por $(v-1)^2(v+2)\ge0$. Así, en $(0,1)$, $B_T(x)-1/x=O(x/T^2)$ para $T\ge1$. La integral de ganancia en (5) converge a $\gamma$ cuando $T\to\infty$ y $s\to0$, por la cuenta del §2 y acotación por uno. Se concluye resolviendo
$$
 1/s-\log(1/s)=\log t+1-\Delta+o(1).
$$
Para precisar la inversión, en $1/s=\log t+\log\log t+1-\Delta+\eta$ con $\eta>0$ fijo queda margen $\eta+o(1)$. Lo mismo con signo contrario da el otro lado para el test sin truncar. El lado izquierdo de (5) crece al bajar $s$. Igual cálculo con (3) da las constantes del resumen.

Como comparación, en el modelo del §3 la media sobre residuos siempre es $1/x$ para cualquier ley de progresiones admisibles. El máximo por primo es al menos esa media. Por tanto $C\ge\log t$ y la ganancia izquierda es a lo sumo $\int_0^1u^h(1-f)dx\le\gamma$. La mejor constante de denominador dentro del modelo queda entre $1-\gamma$ y $1-\Delta$. No se afirma que la parábola sea óptima.

## 5. Cuando también cambia el cociente

Si $m\to\infty$, $t=n/m\to\infty$ y $\log t=o(\log m)$, se obtiene directamente
$$
 \varepsilon_m/\varepsilon_n\ge (1-o(1))/\log t.              \tag{6}
$$
No se usa uniformidad del desarrollo de segundo orden. Con el mismo corte $y$ del §1 todavía $y=o(m)$. Tomemos $k=\lfloor t\rfloor$ y bloques consecutivos. El coste medio dividido por $Q_m$ es a lo sumo
$$
 \log m\sum_{m<p\le n}1/p+\pi(n)/(kQ_m)=(1+o(1))\log t.
$$
El segundo sumando es acotado. Para el primero, sumando $1/p=1/n+\int_p^n v^{-2}dv$ se obtiene antes de multiplicar por $\log m$ la diferencia $\pi(n)/n-\pi(m)/m$ más $\int_m^n\pi(v)v^{-2}dv$. Los extremos contribuyen $O(1)$ tras multiplicar, y en toda la integral $\pi(v)=(1+o(1))v/\log m$ por el régimen supuesto y la cuenta de UR.

Fijado $0<\lambda<1$, usemos $z=y^{\lambda/\log t}$. Si $\log y/\log t\to\infty$, Mertens en UR da $s_0\sim\lambda/\log t$, de modo que la izquierda de (2) normalizada es a lo sumo $\lambda+o(1)$. La derecha es al menos $1-o(1)$ por UR (6) aplicada en $m$ con $N_p\le\lceil m/p\rceil$. Si $\log y/\log t$ permanece acotado, $\varepsilon_m\log m\to\infty$ ya basta. Toda subsucesión tiene una subsucesión de uno de esos tipos, y se hace $\lambda\uparrow1$. Para $n/m\to1$ el coste de descartar es $o(Q_m)$ por la cuenta de primos y (2) da límite inferior al menos uno con cualquier $s<1$ fijo. El desarrollo del §3 no da una tasa uniforme cuando $d$ decrece junto con el tamaño.

## 6. Control y alcance

En este directorio, con Python 3, ejecutar `python3 verificar.py` y `python3 verificar.py --self-test`. El primero comprobó 9455 ternas $2\le n\le31$, $1\le m<n$, $2\le p\le n$ y todos los residuos. Comprueba los pesos integrados, la cota parabólica, su cola, los bloques, las progresiones para primos mayores que el paso, los extremos y el punto común en sus rangos. Verifica además la suma racional inferior de $\Delta$. Salió `CONTROL_OK` con código 0. El segundo divide por dos la cota de la misma rutina en $(6,3,5)$ y salió `VIOLATION:` para el residuo 3 con código 10. El recibo local de ejecución está en `gate0_receipt.json`.

El control es finito. Los límites y la optimalidad restringida se justifican por escrito. Sin auditoría del proyecto, ejecución de lean_gate ni revisión entre familias en este encargo. No se resuelven I ni II.
