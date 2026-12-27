# Cuando $\log K$ llega a $\sqrt{\log n}$

Nota de Codex, agente `lectura_frontera`, del 26 de diciembre de 2026. **Propuesta separada, pendiente de revisión independiente.** Parte de la [ley polilogarítmica de lectura_mensaje](../coste_mensaje/frontera.md) y de su [contraste B-217](informe.md). El centro común para primos altos tiene antecedentes en el proyecto, por ejemplo [B-209, bloque III](../../packets/cola_exacta/alcance.md). A continuación solo necesito el recuento elemental de sus filas cuando los productos superan $n$. El objetivo es aislar el papel de los cruces al crecer $K$ con los presupuestos de B-215.

## 1. Resultado propuesto

Uso exactamente el modelo del [dictamen](informe.md), con $0<u<1$ fijo, $L=\log n$, $\ell=\log L$, $S=n/L$, prefijo aleatorio independiente uniforme $P=(n^u,n/K]$ congelado, una clase por primo alto $Q=(n/K,n]$ y un libro de hasta $2^b$ palabras anterior al prefijo. $T_b$ maximiza la esperanza de su mejor unión nueva. Los parámetros $d,z=u/d,C$ son los del §1 del dictamen. Supongo ahora
$$
 K\ge L^4,\qquad t=\log K,\qquad x=t/L=o(1).
$$
En particular $n/K>\sqrt n$ y $n/K>n^u$ eventualmente. Para **$t=o(L/\ell)$**, uniformemente en el entero $b\ge0$, propongo
$$
 \frac{T_b}{S}=(d-u)\ell+dC(z)+
 \frac{uL}{1-x}\log\frac1{1-x}+o(1).                    \tag{1}
$$
La superior para cualquier libro prefijado y la inferior para un libro por presupuesto valen también con alta probabilidad. El resultado coincide con (I) para las potencias fijas incluidas en este dominio.

Para comparación impongo que las clases de los primos en $(n/K,n/L^4]$ se sorteen de modo independiente uniforme y sean comunes a todas las palabras. Estas clases son independientes del prefijo y se pueden conocer antes de preparar el libro. Denoto por $T_b^{\rm al}$ la media, sobre ese sorteo, del óptimo esperado condicional. En el mismo régimen $t=o(L/\ell)$,
$$
 \frac{T_b^{\rm al}}S=(d-u)\ell+dC(z)+\frac{ut}{1-x}+o(1).             \tag{2}
$$

En todo el régimen inicial $t=o(L)$, al poner $G_0=(d-u)\ell+dC(z)+ut$, se conservan las expansiones
$$
 \frac{T_b}{S}=G_0+\frac{3u\,t^2}{2L}+o(1+t^2/L),\qquad
 \frac{T_b^{\rm al}}S=G_0+\frac{u\,t^2}{L}+o(1+t^2/L).              \tag{3}
$$
Así, si $t\sim\lambda\sqrt L$ con $0<\lambda<\infty$, extrapolar (I) poniendo $A=t/\ell$, $\kappa=1$ pierde $3u\lambda^2/2$ en unidades de $S$. La restricción de escoger independientemente las filas largas cuesta $u\lambda^2/2$. Estos dos efectos son distintos. Cuando $t=o(\sqrt L)$ ambos son $o(1)$. Si $t/\sqrt L\to\infty$ con $t=o(L)$ la diferencia entre ambos óptimos dividida por $S$ es equivalente a $ut^2/(2L)$. La estimación (3) por sí sola puede tener un error mayor que $o(1)$ en este último caso.

## 2. Separar las longitudes

Fijo $H=L^4$, $Q_1=(n/K,n/H]$ para las filas largas y $Q_0=(n/H,n]$ para las demás. Pongo
$$
 \rho=\sum_{q\in Q_1}1/q,\quad D_1=|Q_1|,\quad
 \nu=1-\prod_{q\in Q_1}(1-1/q),\quad
 \omega=\prod_{p\in P}(1-1/p).
$$
Por el TNP con resto y suma parcial del dictamen, con $h=4\ell/L$,
$$
 D_1=O(S/H),\quad
 \rho=\log\frac{1-h}{1-x}+O_u(L^{-3}),\quad
 \nu=\frac{x-h}{1-h}+O_u(L^{-3}),\quad
 \omega=\frac u{1-x}+O_u(L^{-3}).
 \tag{4}
$$
Se puede tomar un resto $O(y/\log^5 y)$ para $\pi(y)-\operatorname{Li}(y)$ y absorber los cuadrados en los productos, pues sus primos exceden $n^u$. Los productos sobre familias vacías valen uno. En particular $\rho,\nu=O(x)$.

Sea $T^0_b$ el óptimo esperado sobre los mismos huecos de $P$, usando solo $Q_0$. Con $\bar d=\min(d,1-x)$, $\bar z=u/\bar d$,
$$
 T^0_b/S=
 \frac{(\bar d+3u)\ell+\bar d C(\bar z)}{1-x}+o(1).             \tag{5}
$$
En efecto, para todo $R\subseteq P$ determinista, también $R\subseteq(n^u,n/H]$. Se aplica directamente (II) del dictamen a $Q_0$, con supervivencia $w$ respecto a $R$. Su valor esperado normalizado es $\ell+3w\ell+C(w)+o(1)$. El paso de información del §5 del dictamen se hace ahora solo con los primos de $P$. Al truncar los dos extremos del mensaje a $[n^u,n/K]$, $\log Y_\pm/L=\bar d+O(\ell/L)$. Las supervivencias respectivas son $w_\pm=\bar z+O_u(\ell/L)$ y $v_\pm=\bar d/(1-x)+O_u(\ell/L)$. Los errores multiplicados por $\ell$ son $o(1)$, la función $C$ es uniformemente continua y $w_\pm v_\pm=\omega$. Se obtiene (5), también si $b=0$ o el mensaje revela todo el prefijo. En particular $T^0_b=O(S\ell)$.

## 3. Cota superior sobre el bloque largo

Sea $A_1$ la suma de los máximos individuales de sitios libres de $P$ en las filas de $Q_1$. Se cumple
$$
 \mathbb E A_1\le \omega n\rho+o(S).                        \tag{6}
$$
Cada fila tiene entre $\lfloor H\rfloor$ y $K+1$ puntos. La comparación relativa de B-215 §2 reconstruida en el dictamen vale aún para tantos sitios, ya que $K^3 n^{-u}=n^{-u+o(1)}$. Para longitud $a$ y $\delta=L^{-5/4}$, la probabilidad de superar $a(\omega+\delta)$ queda acotada por
$$
 (1+O_u(K^3 n^{-u}))\exp(-2a\delta^2)
$$
por la cola binomial y la convexidad de $D$, o vale cero si $\omega+\delta\ge1$. Esta vez sí basta unir los sucesos de hasta $n^2$ filas de todos los primos, porque $a\delta^2\gg L^{3/2}$. La suma de longitudes máximas es $n\rho+O(D_1)=O(n)$. El margen cuesta $O(n\delta)=o(S)$ y los fallos $o(S)$. Se sigue (6). Proyectar cualquier libro a sus elecciones en $Q_0$ conserva el límite de palabras, luego
$$
 T_b\le T^0_b+\omega n\rho+o(S).                            \tag{7}
$$
Esta cota permite incluso adaptar sin límite de información las clases de $Q_1$ al prefijo, porque cada una paga a lo sumo su máximo individual.

## 4. Centro común frente a clases independientes

Tomo un libro óptimo para $Q_0$ y alargaré todas sus palabras con las mismas clases de $Q_1$. Sorteo provisionalmente un único centro $a$ uniforme en $[1,n]$, independiente de todo lo demás. Para $q\in Q_1$ tomo la clase de $a$ y al calcular su contribución ignoro el punto $a$. Las filas restantes son disjuntas, pues si $y\ne a$ estuviera en dos se tendría $qq'\mid y-a$ y $qq'>n$. Para cada sitio fijo $y$,
$$
 \Pr_a(y\text{ cubierto sin contar el centro})
 =\frac1n\sum_{q\in Q_1}
 \left(\left\lfloor\frac{y-1}{q}\right\rfloor+
       \left\lfloor\frac{n-y}{q}\right\rfloor\right)
 =\rho+O(D_1/n).
$$
El error puede acotarse por $2D_1/n$, ya que el número de representantes de la clase de $y$ es $\lfloor n/q\rfloor$ o $\lceil n/q\rceil$ y se quita uno. Una vez conocido el prefijo uso la mejor palabra del libro corto, sin mirar el centro. El número medio de sitios aún libres es $\omega n-T^0_b$. Por linealidad y promediando sobre centros se obtiene, para al menos **un centro fijo anterior al prefijo**,
$$
 T_b\ge T^0_b+\rho(\omega n-T^0_b)-2D_1.                      \tag{8}
$$
La puntuación real puede contar también el centro. Este paso evita restar el gran número de parejas que podrían coincidir allí. El libro resultante tiene el mismo número de palabras.

En el modelo de clases independientes cada sitio entra en la unión de $Q_1$ con probabilidad $\nu$. Usar el libro corto independiente del sorteo da la inferior de
$$
 T^0_b+\nu(\omega n-T^0_b)\le T_b^{\rm al}\le T^0_b+\nu\omega n.   \tag{9}
$$
Para la superior se condiciona a las clases largas. La proyección de cualquier libro sobre $Q_0$ sigue fijada antes de sortear $P$ y su puntuación media es a lo sumo $T^0_b$. El bloque largo aporta a lo sumo su unión sobre los huecos de $P$, de media no condicionada $\nu\omega n$. En particular se ha cobrado el exceso de incidencias del bloque largo exactamente a través de $\rho-\nu$.

## 5. Evaluación y márgenes

Los intervalos de (7)–(9) tienen ancho $O(x\ell)+o(1)$ al dividir por $S$. Para (7), al insertar (4)–(5) y usar $L\log(1-h)=-4\ell+O(\ell^2/L)$, resulta
$$
 \frac{T_b}S
 =
 \frac{(\bar d-u)\ell+\bar d C(\bar z)+uL\log(1/(1-x))}{1-x}
 +O_u(x\ell)+o(1).                                           \tag{10}
$$
En (9), $L(x-h)/(1-h)=t-4\ell+O(x\ell+\ell^2/L)$ y se obtiene la misma estimación sustituyendo $L\log(1/(1-x))$ por $t$. Como $|\bar d-d|\le x$, las diferencias de los términos que llevan $\ell$ son $O_u(x\ell)$ y las de los que llevan $C$ son $o(1)$. Así se prueban (1) y (2) si $x\ell=o(1)$. Para (1), el libro fijo de (8) y cada libro de la superior admiten concentración a tolerancia $S/L$ con fallo $\le2\exp(-c'n^u/L^4)$ por diferencias acotadas en las etiquetas de $P$. La uniformidad se refiere a las cotas, sin un suceso común a todos los libros.

Para todo $t=o(L)$,
$$
 \frac{L\log(1/(1-x))}{1-x}=t+\frac{3t^2}{2L}+O(t^3/L^2),\qquad
 \frac{t}{1-x}=t+\frac{t^2}{L}+O(t^3/L^2).
$$
El resto cúbico es $o(t^2/L)$ y $x\ell/(1+t^2/L)\le\ell/(2\sqrt L)=o(1)$. Esto da (3). El término cuadrático del óptimo contiene una corrección $ut^2/L$ debida a la supervivencia $\omega$ y otra $ut^2/(2L)$ debida a la suma recíproca. En el modelo aleatorio ese segundo término se pierde al pasar de suma a unión. La posibilidad de reunir los cruces en un centro explica por qué no se descuenta esa pérdida en el óptimo.

## 6. Presupuesto nulo y primer obstáculo

Para $b=0$ se obtiene una precisión adicional en **todo** $t=o(L)$,
$$
 \frac{T_0}S=
 \frac{u}{1-x}\left(L\log\frac1{1-x}+\gamma\right)+o(1).       \tag{11}
$$
En efecto, la media de una palabra fija es exactamente $\omega$ por el tamaño de su unión. Para maximizar esa unión sin prefijo, sea $J=\exp(\min(\ell,1/\sqrt x))$, de modo que $J\to\infty$, $J\le L$ y $x\log J=o(1)$. En $(n/J,n]$ la suma de capacidades es $(\log J+\gamma+o(1))S$ por el recuento de capas del §2 del dictamen, con error $O(S(1/J+(1+\ell)^2/L))$. Se descartan temporalmente los primos con $s_q<L^{-1/4}q$, a coste total $o(S)$ por el TNP con resto como allí. Para cada uno de los demás se escoge independientemente una de sus clases máximas. La probabilidad por sitio es $\le L^{1/4}/q$, los cruces esperados cuestan $O(S(1+\ell)^2/\sqrt L)=o(S)$ y se completa cada primo descartado. Alguna palabra corta consigue toda esa capacidad salvo $o(S)$.

Para $(n/K,n/J]$ se centra como en (8). El número de primos es $O(S/J)$ y la masa recíproca es
$$
 \log\frac{1-(\log J)/L}{1-x}+O_u(L^{-3})=O(x).
$$
La pérdida por cruce con la palabra corta es $O(Sx(1+\log J))=o(S)$. La capacidad de este tramo, salvo $o(S)$, es $n$ veces su masa recíproca. Al sumar ambos tramos se cancela $\log J$, quedando $S(L\log(1/(1-x))+\gamma+o(1))$ tanto para la superior por capacidad como para la inferior construida. Multiplicar por $\omega$ prueba (11). También sirve el lado derecho de (11) para cualquier presupuesto con $(d-u)\ell=o(1)$, por la misma inferior y la superior de (7), evaluada con (4)–(5) antes de pagar los cruces de (8).

Para $t\asymp L/\ell$ y $d$ separado de $u$, el coste $\rho T^0_b$ de (8) puede alcanzar el orden $S$. La prueba sin hipótesis deja indeterminado en ese caso el término constante del óptimo. En todo el régimen de esta nota la capacidad de $Q$ sigue siendo $o(n)$ y los huecos típicos de $P$ siguen siendo $(u+o(1))n$. No se modifica la cota general del #688.

## 7. Un criterio suficiente para quitar el error de (10)

Con $t=o(L)$, supongo que para cada $B>1$ fijo arbitrariamente grande y para todo $n$ suficientemente grande en función de $B$ existen los siguientes datos deterministas, anteriores al sorteo de $P$.

* En $(n/K,n/(BL)]$ todas las clases pasan por un centro $a\in[1,n]$ común. Denoto por $U$ su unión.
* En $(n/(BL),n]$, salvo un conjunto de primos de suma de longitudes máximas $o(S)$, cada $q$ admite una lista $\mathcal A_q$ de $s_q^*\ge n^{1-o(1)}$ clases distintas de longitud máxima contenidas en $[1,n]\setminus U$. La cota es uniforme en los primos incluidos.
* Con $I_q(y)=1$ si la clase de $y$ pertenece a $\mathcal A_q$, cero en otro caso, se pide
$$
 \sum_{y=1}^n\left(\sum_{q\ \mathrm{incluido}}\frac{I_q(y)}{s_q^*}\right)^2=o(S).       \tag{12}
$$

Entonces el lado derecho de (10) vale con **solo $o(1)$ de error**, uniformemente en $b$. La hipótesis se puede pedir a lo largo de una sucesión fija de $B$ que tienda a infinito. No hace falta uniformidad de los errores en $B$.

**Prueba de la implicación.** En el bloque corto se usa la inferior de (II) del dictamen con $K$ sustituido por $BL$ y $R\subseteq P$. Se limita la búsqueda a las listas antedichas. Para $m<c_0L$ la probabilidad binomial de libertad total es al menos $(u/2)^{c_0L+1}$. Para $c_0L\le m<BL$ se toma primero un margen $\epsilon>0$ fijo en el umbral de §3 del dictamen. Si el tipo $k$ está por encima de la media, la misma convexidad da
$$
 MD(k/M\Vert w)\le L+1/c_0-c_0\epsilon^2 L/2
$$
eventualmente, porque $m\le M\le m+1$. Si está por debajo o en la media, la probabilidad es $\ge1/(M+1)$. Así $s_q^*p_q$ crece como mínimo en una potencia positiva de $n$ para cada $\epsilon$ fijo. El segundo momento permite omitir las listas con menos de la mitad de sus éxitos esperados a coste total esperado $o(S)$. La probabilidad de tocar un sitio $y$ por las dos filas contadas de una pareja se acota por
$$
 O_u\left(\frac{I_q(y) I_{q'}(y)}{s_q^* s_{q'}^*}\right).
$$
Por (12) el coste esperado de cruces es $o(S)$. El margen afecta solo a $m\ge c_0L$, cuyas longitudes suman $O_{B,u}(S)$, de modo que se puede hacer $\epsilon\downarrow0$ después de tomar el límite inferior. Solo se acreditan filas de las listas, disjuntas de $U$. Las omisiones se completan sin disminuir lo acreditado.

Al aplicar la construcción del mensaje con $y_-$ se elige para cada vector transmitido una palabra corta que maximiza lo acreditable sobre las listas, sin computar los primos exceptuados. Se añaden las mismas clases centradas a todas las palabras. La supervivencia del prefijo oculto multiplica la contribución corta como en (5). Además la unión $U$ fija da $\omega |U|$ en esperanza por sus propios sitios. Como $qq'>n$, los únicos cruces internos de ese bloque están en $a$, y la cantidad de primos es $O(S/(BL))=o(S)$. El TNP da
$$
 |U|/S=L\log(1/(1-x))-\ell-\log B+o(1).
$$
La parte corta aporta como mínimo, tras dividir por $S$,
$$
 \frac{\bar d}{1-x}\left(\ell+\log B+\gamma-J_B(\bar z)\right)+o(1)
 =
 \frac{\bar d}{1-x}\left(\ell+\bar z\log B+C(\bar z)
       -\int_B^\infty(r(c,\bar z)-\bar z)\frac{dc}{c}\right)+o(1).
$$
Al sumar se cancela $\log B$ y se obtiene la expresión principal de (10) con pérdida a lo sumo $\sqrt{2/B}+o(1)$, pues $\bar d/(1-x)\le1$. La superior de (7) sigue teniendo error $o(1)$ por (4)–(5) usando su corte original $L^4$. Dejar crecer $B$ concluye la implicación.

**Paso abierto.** Incluso con centro $a=1$, habría que contar clases largas que evitan todos los múltiplos de esos primos en las diferencias con $1$. El primer ensayo sería cuantificar por primo la abundancia de tales filas para $m$ proporcional a $L$, conservando además (12). Una densidad global de $U$ que tiende a cero no garantiza ninguna de esas dos propiedades.
