# B-111 · La transición cuando se permiten más primos

Orquestador, 26 de diciembre de 2026. Argumento escrito para revisión junto a B-110.

## 1. Resultado

Usamos $L=\log n$, $\ell=\log L$, $Q=n/L$, $T=L/\ell$. Consideramos una clase por primo $P<p\le n$, con
$$
 n^a\le P=o(n/T),\qquad 0<a<1\ \text{fijo},\qquad \sigma=\log\frac{L}{\log P}.
$$
Sea $H$ una muestra independiente con probabilidad $r=O(\ell/L)$ por entero de $[1,n]$. Sea $b_0=\lim_{d\downarrow0}b(d)$ definido en el [trabajo sobre el corte crítico](../transicion/informe.md). Para cualquier $\omega>0$ fijo y $n$ suficientemente grande se obtienen las siguientes conclusiones de alta probabilidad, cada una en la región indicada.

* Si $e^{-\sigma} Lr\le\log T+b_0-\omega$, existe cobertura entera de $H$.
* Si $(1-\sigma)Lr\ge\log T+b_0+\omega$, no hay cobertura fraccionaria de $H$.

La segunda condición puede ser vacía, en particular si $\sigma\ge1$. Las dos expresiones no coinciden para $\sigma$ fijo positivo. Para $\sigma=o(1/\sqrt\ell)$, en cambio, $Lr\,|e^{-\sigma}-1+\sigma|=o(1)$ y se determina el umbral hasta un error $o(1/L)$ en la probabilidad por posición, en el sentido de constantes fijas a cada lado. En particular,

1. si $P=n^{1-\lambda/\ell}$ con $\lambda>0$ fijo y $r=(\log T+c)/L$, el umbral en $c$ es $b_0+\lambda$;
2. si $P=n/L^\alpha$ con $\alpha\ge1$ fijo, la constante es $b_0$;
3. si $P=n^a$ con $0<a<1$ fijo, basta $Lr\le(\log T+b_0-\omega)/a$. Para $a>1/e$ se excluye la cobertura cuando $Lr\ge(\log T+b_0+\omega)/(1+\log a)$. En este caso queda un intervalo entre los dos coeficientes.

Estas conclusiones se transfieren por monotonía a muestras uniformes de $\lfloor nr\rfloor$ puntos, cambiando la constante de separación $\omega$ por otra menor si hace falta. Para el límite inferior, la probabilidad de inclusión puede elevarse hasta el valor de la igualdad antes del acoplamiento. Para el límite superior se puede disminuir en una cantidad constante por $1/L$ conservando separación positiva. La desviación típica del tamaño es $O(\sqrt{Q\ell})=o(Q)$. No se supone que las posiciones que quedan sin cubrir en el #688 sean estas muestras.

## 2. Cota de imposibilidad para toda asignación de clases

Fijamos $0<d<1$ pequeño y $U=n/L^{3/2}$. Separamos tres grupos de primos, con el primero vacío cuando $P\ge U$:

* bajos $P<p\le U$,
* intermedios $\max(P,U)<p\le dn/T$,
* altos $dn/T<p\le n$.

Tomamos un único $w$ como en la fórmula (3) de B-110 con coste a lo sumo $b(d)+\zeta$, donde $0<\zeta<\min(1,\omega/8)$. Se puede suponer $\|w\|_\infty\le 10$ uniformemente en $d$, pues $J(w)\ge\|w\|_\infty/2-\log 2$ y $b(d)\le\gamma+1$. La variación de $w$ puede depender de $d,\zeta$. Con alta probabilidad la demanda, suma de los pesos de las posiciones de $H$ dividida por $Q$, es $Lr+o(1)$ por la varianza.

Para los altos el argumento del §3 de B-110 acota la oferta, suma de los máximos en clases de cada primo dividida por $Q$, por $\log T+b(d)+2\zeta+o(1)$. La estimación de la probabilidad de una clase con demasiados puntos de $H$ usa solo $r\le C\ell/L$ con $C$ fijo. El término $O_w(\epsilon)$ de aquella prueba se hace menor que $\zeta$.

Para los intermedios, cada clase tiene a lo sumo $L^{3/2}+1$ posiciones. Con $k=\lceil 9T\rceil$ la probabilidad de tener al menos $k$ aciertos de $H$ en una clase dada es como máximo
$$
 \left(\frac{e(L^{3/2}+1)r}{k}\right)^k
 \le \exp\big((-9/2+o(1))L\big).
$$
Hay a lo sumo $n^2$ clases y $(d+o(1))Q/T$ primos como máximo. Con alta probabilidad el coste normalizado de los intermedios es a lo sumo $90d+o(1)$.

Para cada clase de un primo bajo, su suma de pesos de los puntos de $H$ tiene esperanza a lo sumo
$$
 \mu_p=r\left(\frac np+O_w(1)\right).
$$
En esta expresión se escoge una misma cota superior no negativa para todas las clases, por la variación de la extensión por cero. La varianza es a lo sumo $10\mu_p$. Bernstein con un múltiplo suficientemente grande de $\sqrt{L\mu_p}+L$ y unión sobre a lo sumo $n^2$ clases dan simultáneamente cotas superiores $\mu_p+O(\sqrt{L\mu_p}+L)$. Como $a$ es fijo, por el teorema de los primos con resto clásico
$$
 \sigma_*=\sum_{P<p\le U}\frac1p=\sigma+O_a(\ell/L).
 \tag{1}
$$
También en el caso vacío se cumple esta estimación, ya que entonces $\sigma=O(\ell/L)$. El número de primos bajos es $O(Q/L^{3/2})$. Resulta $\sum\mu_p=\sigma LrQ+o(Q)=O_a(Q\ell)$ y, por Cauchy,
$$
 \sum_{P<p\le U}\big(\sqrt{L\mu_p}+L\big)
 \ll_a Q\left(\sqrt{\ell/L^{1/2}}+L^{-1/2}\right)=o(Q).
$$
La oferta total de una cobertura, incluso fraccionaria, debe alcanzar la demanda. Usando $b(d)\le b_0$ obtenemos con alta probabilidad como condición necesaria
$$
 (1-\sigma)Lr\le\log T+b_0+2\zeta+90d+o(1).
$$
Tomar $d$ con $90d<\omega/4$ da la conclusión.

## 3. Selección de una clase aleatoria por primo bajo

Para la suficiencia usamos además de $H$ una elección aleatoria independiente. Por monotonía basta demostrar el resultado con $Lr=e^\sigma(\log T+b_0-\omega)$. Tomamos una clase uniforme e independiente por cada primo bajo y llamamos $D$ al conjunto que evita todas ellas. Ignoramos el grupo intermedio. Para cualquier posición la probabilidad de pertenecer a $D$ es
$$
 V=\prod_{P<p\le U}(1-1/p)=e^{-\sigma}(1+O_a(\ell/L))
$$
por (1) y $\sum_{p>P}1/p^2\ll n^{-a}$. En particular $V$ está separado de cero y
$$
 r_0=rV=\frac{\log T+b_0-\omega+o(1)}{L}.
$$
Elegimos $d>0$ pequeño pero fijo con $b(d)>b_0-\omega/2$. La construcción determinista del §4 de B-110 para los primos altos proporciona pesos $w_{p,S}$ de subconjuntos no vacíos de clases, con masa por primo a lo sumo uno, masa por clase $\le n^{-1+o(1)}$, carga exacta por punto $r_0$, subconjuntos de tamaño $\le R=\lfloor(1-\epsilon)T\rfloor$ y reserva de al menos $\beta Q$ primos, para ciertos $\epsilon,\beta>0$ fijos.

La dificultad es que $D$ no es un conjunto de Bernoulli independiente. Dentro de una clase alta, la diferencia de dos puntos distintos es $jp$ con $1\le |j|\le T/d$. Todo primo bajo $q$ es mayor que $|j|$ y distinto de $p$. Luego dos puntos de esa clase nunca coinciden módulo $q$. Para cualquier subconjunto $S$ de tal clase con $m=|S|\le R$,
$$
 \mathbb P(S\subset D)=\prod_{P<q\le U}(1-m/q)
   =V^m(1+O(R^2n^{-a})). \tag{2}
$$
La segunda igualdad se obtiene tomando logaritmos. El error uniforme también vale para el conjunto vacío.

## 4. Grados después de fijar la criba inferior

Conservamos las aristas con $S\subset H\cap D$ y peso $w_{p,S}r_0^{-|S|}$. Antes de revelar $H$ necesitamos controlar las esperanzas de los grados condicionalmente a $D$. Para cada primo alto no reservado y cada posición definimos las funciones de la criba inferior
$$
 A_p(D)=\sum_S w_{p,S} V^{-|S|}1_{\{S\subset D\}},
$$
$$
 A_x(D)=\frac1{r_0}\sum_{p,S:x\in S}
       w_{p,S} V^{-(|S|-1)}1_{\{S\setminus\{x\}\subset D\}} .
$$
La primera es la esperanza del grado del primo, pues $r/r_0=1/V$. La segunda se define en todas las realizaciones, incluso si $x\notin D$, haciendo caso omiso de las prohibiciones en el propio $x$. Cuando $x\in D$ es la esperanza del grado del punto condicionada a que $x\in H$ y a $D$. Por (2),
$$
 \mathbb E A_p\le1+O(R^2n^{-a}),\qquad \mathbb E A_x=1+O(R^2n^{-a}).
$$

Cambiar la clase elegida para un solo primo bajo $q$ modifica el estado de a lo sumo $2\lceil n/q\rceil$ posiciones. En $A_p$, una de esas posiciones puede afectar a lo sumo a la masa de una clase de $p$, aumentada por el factor $V^{-R}=n^{o(1)}$. En $A_x$ el cambio en $x$ no tiene efecto. Para cada otra posición modificada $z$, el par $x,z$ pertenece a lo sumo a una clase asociada a un primo alto, pues el producto de dos de estos primos supera $n$. El mismo argumento funciona incluyendo un factor adicional $1/r_0=n^{o(1)}$. Por tanto la oscilación de cualquiera de estas funciones al cambiar la coordenada $q$ es a lo sumo
$$
 2\lceil n/q\rceil\,n^{-1+o(1)}\le n^{o(1)}/q.
$$
La suma de los cuadrados de las oscilaciones es $\le n^{-a+o(1)}$. Esta suma evita necesitar $q=n^{1-o(1)}$. La desigualdad de diferencias acotadas con tolerancia $n^{-a/4}$, seguida de una unión sobre los a lo sumo $2n$ índices, da con alta probabilidad
$$
 \max_p A_p\le1+2n^{-a/4},\qquad \max_x |A_x-1|\le2n^{-a/4}.
$$
Si el conjunto de primos bajos es vacío los grados esperados ya tienen las cotas sin error.

## 5. Conclusión

Fijada una elección buena de las clases bajas, revelamos $H$. Las variables de inclusión en $H$ son independientes sobre $D$. En el grado de cada primo se agrupa por clase, y en el grado de cada punto presente por primo. Dentro de cada suma se obtiene independencia exactamente como en el §5 de B-110, y cada sumando y cada codegrado está acotado por $n^{-1+o(1)}r_0^{-R}=n^{-\epsilon+o(1)}$. Los grados esperados anteriores están acotados por 2. Aplicando Bernstein con tolerancia $n^{-\epsilon/5}$ y dividiendo por $1+2n^{-a/4}+n^{-\epsilon/5}$ se recuperan las hipótesis del lema de redondeo del §6 de B-110, tomando allí un parámetro positivo menor que $\min(a,\epsilon)/2$. Hay $O(Q\ell)$ vértices con alta probabilidad porque $|H|=O(Q\ell)$.

El emparejamiento y la reserva cubren todo $H\cap D$ con alta probabilidad. El resto de $H$ ya está cubierto por las clases bajas. Que el procedimiento tenga éxito con alta probabilidad en el espacio conjunto implica que con alta probabilidad sobre $H$ existe la elección requerida. Esto demuestra la suficiencia. Los ejemplos del §1 se obtienen por sustitución, usando $\log T=\ell-\log\ell$ y $\sigma=\lambda/\ell+O_\lambda(1/\ell^2)$ para el primer corte.

El [programa adjunto](verificar.py) contrasta (2), las esperanzas condicionales y los cambios de coordenada en un ejemplo pequeño con todas las realizaciones. La transferencia, los límites y los errores asintóticos son argumentos escritos.

