# B-257 · Giros comunes y primeras opciones

Codex, producción `giros_comunes`, 27 de diciembre de 2026 UTC. Base científica `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, copia `ecac594b63c4bbe0283b3f9934cb1e50ac011c30`, versiones 82/13/143, reserva `80c017a1ed212a1f186818ca19c229e0f05f53a2ec2ac298f20248a2031ab2b7`.

**Ensayo inicial.** En una banda fija de exponentes $1/e<u<v<1/2$ y con una clase libre por primo, busco excluir $w=n^{-1}\sum_x(D(x)-1)_+\to0$. Esto bastaría para mejorar $1/e$. La primera hipótesis a probar es que los ecos vistos desde las filas elegidas mantienen una restricción simultánea aunque cada fila escoja su desplazamiento. Intento evitar el factor $|\mathcal H|w$ de B-211 cobrando solo los errores que tocan las filas seleccionadas. Contrasto las elecciones posteriores al sitio, los desplazamientos que conservan uno o dos primos, la pérdida arbitrariamente lenta, los centros múltiples y los modelos sin el paso primo. Si no obtengo una separación fija, busco aislar y probar el primer obstáculo a esa transferencia.

**Resultado de autor.** Hay una separación entre las dos preguntas de la ficha.

* Para las progresiones verdaderas, se puede pasar de $Kw=o(1)$ a **$K w^2=o(1)$** al averiguar si el salto prescrito a cada fila llega a un sitio de grado comparable o mayor desde un sitio de masa de parejas. Se controla en variación total la medida conjunta de la posición y el desplazamiento, incluso al marcar sitios después de ver todo el perfil. En (1a) se toma el máximo por fila, también para una lista fija de pendientes afines y subbandas de llegada elegidas después de los dos sitios. El precio de la clase entera tiene un término adicional, identificado en (8). En el régimen disperso y barato, casi todo ese precio favorable debe proceder de aumentos de grado por un factor que tiende a infinito o de sitios simples.
* Para cada fila fuera de masa recíproca $o(1)$, también doy en (11) un límite al número de desplazamientos enteros, entre **todos** los del intervalo, que transfieren una puntuación fija desde sitios múltiples. La estimación distingue entre un residuo candidato y los muchos enteros que lo representan.
* **Primer orden.** En (11b)–(11c) se cobra en una sola lista tanto el precio de opciones baratas como el solapamiento del exceso conservado. La suma de las tres mejores entradas tiene media límite superior $<2{,}361012$ en la banda de B-225. En el modelo de abajo se llega a tres. La prueba permite buscar el mejor solapamiento en todas las traslaciones centradas no nulas de cada primo, además de las consultas de clases enteras de una lista corta.
* En (11d) se controla la propagación a un segundo primo del mismo sitio, seleccionado después de la llegada. El resultado tiene un tope de grado de llegada, detallado en §3.6.
* Construyo una obstrucción con **traslaciones de enteros** de tamaño $o(n)$, sin vuelta. Hay tres opciones por fila, cuotas exactas para las parejas que se especifican, unicidad de ternas con dos opciones activas y autocorrelación del exceso $o(1)$ en todo salto no nulo. Con $K\asymp1/w$, una misma lista de saltos lleva cada clase propia a las otras dos salvo error despreciable, también en las puntuaciones. Con $K\asymp1/w^2$ hay una **segunda** familia que lleva las mismas clases a las mismas alternativas, ahora conservando casi toda la masa alta. El ejemplo deja libres los pasos de las filas. Aísla por qué, incluso eliminando el ejemplo $h_p=p$ que reproduce la propia, no se puede recuperar sin más la conclusión sin truncar.

No he demostrado una brecha fija en el problema 688. Los §§1–3 dan condiciones de primer orden para ella. Los §§4–6 falsan la extensión descrita en un modelo auxiliar.

## 1. De los desplazamientos por fila a la masa de parejas

Fijo $1/e<u<a<3/8$, $a<v<1/2$. Se puede tomar, por ejemplo, $(u,a,v)=(0{,}368,0{,}369,0{,}499)$. Uso todos los primos $P=(n^u,n^v]\cap\mathbb P$ y la subbanda $A=(n^u,n^a]\cap\mathbb P$. Se fija **una clase arbitraria** $b_p$ por primo. En $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_I$, $X_{p,z}=1_{x\equiv z\bmod p}$, $X_p=X_{p,b_p}$, y para $J\subseteq P$,
$$
 s_J=\sum_{p\in J}1/p,\qquad D_J=\sum_{p\in J}X_p,\qquad
 U_J=1_{D_J>0},\qquad g_J=D_J-U_J .
$$
Sin subíndice uso $P$. Sean $w=E g$, $f=g/s$, $f_0=g_A/s_A$, $B=\{D\ge2\}$ y $\rho=n^{2v-1}+n^{-u}$. Prolongo por cero fuera de $I$ salvo indicación expresa. Las constantes dependen de los exponentes fijos y, si se indica, de los parámetros fijos de prueba.

Sea $\mathcal H\subseteq\{1-n,\ldots,n-1\}$ un conjunto de $K\ge1$ enteros. Cada primo escogido recibe un solo $h_p\in\mathcal H$. Pueden quedar primos sin escoger. Sean $J_h=\{p:h_p=h\}$, $t_h=s_{J_h}$, $t=\sum_h t_h$, $f_h(x)=f(x+h)$ y $C_h=E f f_h$. Tanto los grupos como los desplazamientos pueden depender de todas las clases, y se permite el cero. Para $L\ge1$,
$$
\boxed{
 \sum_{h\in\mathcal H} E\left|
 D_{J_h}\min(f_h,Lf)-t_h f f_h\right|
 \ll \sqrt{Lw(\sqrt K+Kw)}+L^{-1}+\sqrt{w+\rho}.
}
\tag{1}
$$
La misma cota, sin $L^{-1}$, vale con $\min(f_h,Lf)$ multiplicando $|D_{J_h}-t_hf|$ en el lado izquierdo. El valor absoluto está **dentro** de la media. En particular se permiten marcas de módulo a lo sumo uno distintas en todos los pares $(x,h)$. No se permite escoger $h_p$ según $x$ en cada incidencia de una misma fila.

### 1.1. Recuentos y alineación con una franja baja

Reconstruyo los pasos de [B-211 §§1 y 5.1](../ecos_traslados/informe.md) que intervienen. Para la masa, la valoración de $\binom{2m}{m}$ da
$\sum_{m<d\le2m}\Lambda(d)\le2m\log2$ con $\Lambda(p^j)=\log p$ en las potencias primas y cero fuera. Sumar en potencias de dos da $\sum_{d\le X}\Lambda(d)\ll X$ y $\pi(X)\ll X/\log X$ separando en $\sqrt X$. En $\log(\lfloor X\rfloor!)=\sum_{d\le X}\Lambda(d)\lfloor X/d\rfloor$, cambiar los suelos por $X/d$ cuesta $O(X)$. Comparar con la integral de $\log t$ y retirar las potencias de orden al menos dos mediante $\sum_{j\ge2}\log(j)/(j(j-1))<\infty$ da $\sum_{p\le X}(\log p)/p=\log X+O(1)$. Por partes con $1/\log t$,
$\sum_{n^b<p\le n^c}1/p=\log(c/b)+O_b(1/\log n)$ para $0<b<c\le1$ fijos. En particular $s_A,s$ están separados de cero.

Una clase tiene $n/p+O(1)$ sitios. Las clases de dos primos distintos tienen $n/(pq)+O(1)$ encuentros por el resto chino. Ambos redondeos cuestan como máximo un sitio. Así
$$
 E D=s+O(n^{v-1}),\qquad
 E D(D-1)=s^2+O(\rho),\qquad
 E f^2=1-w/s^2+O(\rho),\qquad E 1_B D\le2w.
 \tag{2}
$$
Se usó $g^2+g=D(D-1)$. Para $r=s_J$, de $|J|\le rn^v$ y $E D_J g=E D_J(D-1)$ resulta
$$
 E g_J g\ge sr-w-r n^{-u}-|J||P|/n.
$$
En las normas puras se pueden omitir las pérdidas y las diagonales negativas. Por tanto
$$
 \|g_J-r f\|_2^2\ll rw+r^2\rho,
 \qquad \|f-f_0\|_2\ll\sqrt{w+\rho}.
 \tag{3}
$$
En particular, la suma de las masas de los errores de redondeo en norma, con la segunda parte de $\sqrt{rw}+r\sqrt\rho$, cuesta $O(\sqrt\rho)$ para grupos disjuntos.

Usaré la estimación elemental $w\gg n^{1-3a}$. En efecto, escribiendo $d=D_A$, una terna incide en a lo sumo un sitio porque $3u>1$. Así $E d(d-1)(d-2)\le n^{3a-1}$, y $E d^2(d-1)_+\ll 1+n^{3a-1}$ al sumar dos veces el segundo factorial. Por Cauchy,
$$
 0<c\le(E d(d-1))^2\le w E d^2(d-1)_+
$$
eventualmente, por el recuento en $A$. De $8a<3$ y $u>1/e$ se deduce
$$
 \rho_0=n^{2a-1}+n^{-u}=o(w^2).
 \tag{4}
$$
Esta elección evita exigir a $w$ una velocidad con relación al extremo superior $v$.

### 1.2. Una estimación para el conjunto de desplazamientos

Para $h$ uso solo en este párrafo $D_A^{[h]}(x)=D_A(x+h\bmod n)$, tomando el representante en $I$. Para $h,k$ de residuos distintos módulo $n$ vale
$$
 \left|E(D_A^{[h]}-s_A)(D_A^{[k]}-s_A)\right|\ll \rho_0.
$$
Al trasladar el origen, los pares de primos distintos se cuentan en dos tramos. En cada tramo el salto es un entero no nulo de módulo menor que $n$ y tiene como máximo dos divisores primos de $A$. Solo ellos pueden contribuir en la diagonal, con $O(n^{-u})$ en la media. Cambiar las medias por $s_A$ cuesta $O(n^{a-1})$. Para el mismo residuo la cota es $O(1)$ por (2). Hay como máximo dos representantes por residuo en $\mathcal H$.

Para $b_h\ge0$, el mayorante $0\le f_0(x+h)\le D_A^{[h]}(x)/s_A$, Cauchy en el producto con $f$ y (4) dan
$$
 \sum_h b_h E f(x) f_0(x+h)
 \ll w\sum_h b_h+\left(\sum_h b_h^2\right)^{1/2}.
 \tag{5}
$$
En efecto, la media de $f$ es $w/s$ y la norma cuadrática de la suma centrada de los grados es $O(\|b\|_2+\sqrt{\rho_0}\|b\|_1)$. Interesa centrar el **grado**, antes de usar la pérdida. Con $b_h=1$ sale $O(\sqrt K+Kw)$. Con $b_h=t_h$ y (3) se obtiene
$$
 \sum_h t_h C_h\ll \sqrt{\max_h t_h}+\sqrt{w+\rho}.
 \tag{6}
$$
Esta última cota no limita $K$.

### 1.3. Prueba de (1)

Primero tomo $m_h(x)=\min(f_0(x+h),Lf(x))$. Se anula fuera de $B$, $\|m_h\|_2\ll1$ y, por (5),
$$
 \sum_h\|m_h\|_2^2\le L\sum_h E f(x)f_0(x+h)\ll L(\sqrt K+Kw).
$$
Por (3) y $D_{J_h}=U_{J_h}+g_{J_h}$ se llega a
$$
 \sum_h E m_h |D_{J_h}-t_h f|
 \ll \sum_h \|m_h\|_2
 \left(\|1_B U_{J_h}\|_2+\sqrt{t_h w}+t_h\sqrt\rho\right).
$$
Los cuadrados de las primeras normas suman a lo sumo $E1_BD\le2w$ por disjunción de los grupos de etiquetas. Los $t_h w$ suman $O(w)$. Cauchy en $h$ da el primer término de (1), y se suma aparte el término de redondeo, sin factor $\sqrt K$.

Para pasar de $f_0(x+h)$ a $f_h$ dentro del mínimo, la parte con $t_h f$ cuesta $O(\sqrt{w+\rho})$ por (3). En la otra parte cambiamos variable a $y=x+h$. Entonces
$$
 0\le\sum_h D_{J_h}(y-h) \le \sum_{p\ \mathrm{escogido}} X_{p,b_p+h_p}(y)\quad(y\in I).
$$
El lado derecho tiene norma dos acotada por (2) aplicado a esas clases. Así se paga de nuevo (3) una sola vez. Aquí sí es esencial que los movimientos de cada fila sean traslaciones enteras y que haya una sola por primo. Finalmente
$$
 0\le E f(f_h-Lf)_+\le L^{-1} E f_h^2\ll L^{-1},
$$
lo cual prueba (1). No se ha prolongado el recuento de clases a través de los extremos del intervalo.

### 1.4. Máximos simultáneos por fila, permutaciones afines y subbandas de llegada

Para la comparación directa con [B-211 (20)](../ecos_traslados/informe.md), (1) implica
$$
 \boxed{\quad
 \sum_{p\in P}\frac1p\max_{h\in\mathcal H}
 \left|p E X_p\min(f_h,Lf)-C_h\right|
 \ll \sqrt{Lw(\sqrt K+Kw)}+L^{-1}+\sqrt{w+\rho}.
 \quad}
 \tag{1a}
$$
Se elige para cada primo el entero que maximiza el módulo. Aplico (1) dos veces, dejando la primera vez solo los primos de signo no negativo y la segunda los de signo negativo. El signo se fija **después de promediar en la fila**. La variación en (1) admitía marcas dependientes de $(x,h)$, aquí se admite una decisión por primo. No se combinan ambas libertades para deducir una estimación en variación total por separado en cada primo.

También valen (1), (1a), (6) y (7) en el ciclo para repertorios de $K$ permutaciones
$$
 T(x)=(a' x+b')/c'\pmod n
$$
con $0\le b'<n$, cociente por el inverso modular y $(a',c')$ en una lista **fija y finita** de pares de enteros, $a'\ne0$, $c'>0$ y ambos unidades módulo $n$. Esto incluye las traslaciones y las reflexiones. Se sustituyen $f_h$ por $f\circ T$ y $C_h$ por $E f(f\circ T)$. Las constantes pueden depender de esa lista. En efecto, para cada par fijo, las imágenes de dos de estos mapas difieren en una traslación cíclica fija, no nula si los $b'$ son distintos. Por cambio de variable, se aplica §1.2 a la familia de grados $D_A\circ T$. Se suma (5) sobre los pares fijos y se aplica Cauchy en ese número acotado de partes.

En el otro paso que usa la forma del traslado, el grado en la llegada es $\sum_T D_{J_T}\circ T^{-1}$. Para la fila de $p$, la igualdad $c'y=a'x+b'+j n$ con $x,y\in I$ permite $O(1+|a'|+c')$ valores de $j$. El primo $p$ es mayor que $c'$ eventualmente. Cada valor fija una clase de $y$ módulo $p$ cuando $x\equiv b_p\bmod p$. Una suma de un número acotado de grados con una clase por primo domina por tanto el grado de llegada, y tiene norma dos acotada. Esto prueba la extensión. No se deduce una fórmula de clase entera como (8) para esas permutaciones.

Por último, se puede sustituir **dentro del mínimo** el primer argumento por $f_S(x+h)$ o $f_S(Tx)$, con $f_S=g_S/s_S$, para cualquier subfamilia común $S$ de masa separada de cero. Se mantiene la referencia $C_h$ o $E f(f\circ T)$ del perfil total. En efecto, (3) da $\|f_S-f\|_2\ll\sqrt{w+\rho}$ y se usa de nuevo la norma del grado de llegada. Esto admite que $p$ pertenezca a $S$ o quede fuera.

Si $S$ varía con la fila y el sitio, puede elegirse **después de conocer los dos extremos** entre intervalos de $P$ o de $P\setminus\{p\}$ de masa al menos $\mu$. En (1), el producto del grado por el mínimo se entiende como la suma de los mínimos elegidos en las incidencias de ese grupo. Hay que añadir al error
$$
 O\left(\sqrt{w+\rho}\log(2/(w+\rho))/\mu\right)
$$
cuando $w+\rho\to0$. En efecto, por la estimación de máximos reconstruida en §3.5, válida con los exponentes de §1, se tiene esa cota para $\|\sup_S |f_S-f|\|_2$, pues $s_S(f_S-f)=R_S-1_B U_S$ en la notación de allí. El supremo se forma en el destino antes de usar Cauchy con el grado de llegada. En (1a) se puede así maximizar además sobre la regla de elección de $S$. La conclusión de (7), con la misma sustitución en el suceso de llegada, se mantiene cuando el error adicional tiende a cero.

## 2. Qué exige una elección barata por fila

Considero una sucesión con $w\to0$. Si $Kw^2\to0$, elijo
$$
 L=[w(\sqrt K+Kw)]^{-1/3}.
$$
Es $\ge1$ eventualmente y tiende a infinito. El error de (1) es $O([w(\sqrt K+Kw)]^{1/3}+\sqrt{w+\rho})=o(1)$.

### 2.1. El paso desde el sitio de partida

Si además $\max_h t_h\to0$, para todo $c>0$ fijo,
$$
 \boxed{\quad\sum_h E f(x) D_{J_h}(x)
       1_{f(x+h)\ge c f(x)}=o(1).\quad}
 \tag{7}
$$
En efecto, para $L\ge c$ la función de la izquierda se mayora por $D_{J_h}\min(f_h,Lf)/c$ antes de sumar. Aplico (1) y (6). Como $s f D=D(D-1)$, se puede escoger uniformemente una pareja ordenada incidente en cualquier sitio del intervalo, contando sus repeticiones en sitios distintos. La probabilidad de que el primer primo esté escogido y su salto conserve al menos la fracción $c$ del exceso tiende a cero. Esto permite también quedarse con cualquier subconjunto de las parejas al calcular el numerador. Elegir el desplazamiento del primer primo después de conocer la segunda etiqueta ya sería otra pregunta.

En particular, (7) sigue siendo necesaria con hasta $\lfloor w^{-3/2}\rfloor$ traslaciones y $t_h\le\sqrt w$. Este ejemplo deja crecer $Kw$. La estimación sería falsa para $h_p=0$ en todos los primos si se suprime la condición sobre $t_h$. La hipótesis de que se puede elegir tal repertorio y tales grupos con una fracción de parejas $\ge\eta>0$ que conservan la mitad del exceso, para toda asignación de pérdida suficientemente pequeña y todo $n$ grande, daría una brecha fija. No he forzado esa selección.

### 2.2. El paso desde la clase de llegada

Supongo $\max_h |h|=o(n)$ y escribo $z_p=b_p+h_p\bmod p$ para cada fila escogida. Sea
$$
 M'=\sum_{p\ \mathrm{escogido}:\ z_p\ne b_p} E X_{p,z_p}U_{P\setminus\{p\}} .
$$
En una clase distinta a la propia, $g=D_{P\setminus\{p\}}-U_{P\setminus\{p\}}$. En la propia $g=D_{P\setminus\{p\}}$. Luego
$$
 \boxed{\quad
 \sum_h E D_{J_h}(f_h-Lf)_+
   = t-M'/s-\sum_h t_h C_h+o(1).
 \quad}
 \tag{8}
$$
En efecto, en cada clase el término del grado sin $p$ aporta, tras multiplicar por $p$, $s-1/p+O(p|P|/n)$. Al suprimir la tira de llegada de longitud $|h|$ se pierden a lo sumo $s|h|/n+p|P|/n$ en esa escala por el mismo recuento, pues $g\le D_{P\setminus\{p\}}$ en todo punto. Por tanto $\sum_h E D_{J_h} f_h=t-M'/s+o(1)$ uniformemente, y basta restar (1).

En particular, si $M'=o(1)$ y $\max t_h\to0$, la parte de los aciertos ponderados que procede de $f_h>Lf$ tiene masa $t+o(1)$. Esta conclusión es compatible con que **todas** las llegadas procedan de sitios simples, a error despreciable. Para un solo $p$, el salto $p$ conserva su clase dentro del intervalo, aunque un entero no nulo $|h|<n$ solo pueda conservar simultáneamente las de dos primos. El ejemplo de §§4–6 trata dos alternativas distintas a la propia.

### 2.3. Relación con el primer coste de B-196

En una partición $A,P\setminus A=T$, sea $M=E U_A D_T$ y $r=s_T/s_A$. Para no depender de una equivalencia implícita, tomo $F=g_T+U_A U_T$. En $U_A=1$ vale $F=D_T$ y en el complemento vale $F=g_T$. Así,
$$
 E F^2=E D_T(D_T-1)-E g_T+2M-E U_AU_T,
 \qquad E F g_A=E D_A D_T-M.
$$
Expandiendo el cuadrado y contando pares se recupera [B-196 (1)](../choque_entre_bandas/informe.md),
$$
 \|F-rg_A\|_2^2+E g_T+r^2 E g_A+E U_AU_T=2(1+r)M+O(\rho).
$$
Como $M\le w=E g_A+E g_T+E U_AU_T$ y $r$ tiene límite positivo finito, el mínimo de $M$ tiende a cero en una sucesión exactamente cuando se puede conseguir $w\to0$ en ella. Para $A$ fijada, el mínimo de $M$ se toma por separado en cada primo de $T$.

Si se forzara la violación de (7) indicada en §2.1, no habría sucesión con $w\to0$. La negación de una cota uniforme positiva produciría precisamente tal sucesión, de modo que habría $w\ge b>0$ para toda elección y todo $n$ suficientemente grande. Lo mismo bastaría para $M$. Para cualquier corte fijo $\xi$ con $\exp(-1-b)<\xi<u$, las clases de $(n^\xi,n]$ tienen capacidad total $(-\log\xi+o(1))n$ por §1.1, cobrando un redondeo por primo. Una cobertura requeriría al menos $(1+b)n$, pues la pérdida no disminuye al añadir clases. Por monotonía respecto del corte y después $\xi\downarrow\exp(-1-b)$ se obtendría $\limsup\varepsilon_n\le\exp(-1-b)<1/e$. La deducción no presupone que el supremo se alcance.

## 3. Cuántos representantes de un mismo residuo llevan una puntuación grande

Hay otra diferencia entre una traslación de cada fila y una permutación. Para $p\in P$ defino
$$
 \theta_p=p E X_p1_B,\qquad
 Y_p(h)=p E X_p(x)1_B(x) f(x+h).
$$
Fijada $\gamma>0$, todos los desplazamientos $1-n\le h\le n-1$ que satisfacen $Y_p(h)\ge\gamma$ se pueden examinar **a la vez**. Para $p$ fuera de un conjunto de masa $o(1)$, y en cada residuo de $h\bmod p$, su número es
$$
 \ll_\gamma \theta_p\,p n^{2a-1}.
 \tag{9}
$$
La estimación es para $w\to0$ y los exponentes del §1. Aquí $Y_p$ conserva íntegro el peso de llegada cuando el origen es múltiple, aun si el grado aumenta sin límite.

### 3.1. Cálculo en una fila

Puedo sustituir $f$ por $f_0$ a coste $<\gamma/2$ en **todos** estos máximos fuera de masa $O_\gamma(\sqrt{w+\rho})$. En efecto escojo en cada $p$ un maximizador del error y aplico la última comparación de §1.3 al sumar con pesos $1/p$, incluso sin límite de cardinal.

Para la fila de $p$, escribo $x=b+pi$ con $1\le b\le p$, $0\le i<N=n/p+O(1)$. Pongo $N_0=n/p$. Fijo $h=c+pj$ con $0\le c<p$. Siempre $g_A(y)\le D_{A\setminus\{p\}}(y)$ en $I$, aunque $p\in A$. El grado mayorante evaluado en $b+c+p(i+j)$ se prolonga por sus congruencias a todos los índices, dando $d(i+j)$ de masa $s'=s_{A\setminus\{p\}}$. Es una sola clase de índice para cada primo restante, pues el paso $p$ es invertible en él.

Tomo $J$ no vacío con $M$ valores distintos de $j$ correspondientes a los saltos en examen en ese residuo. Se tiene
$$
 \frac1{N_0}\sum_{i<N,\ i\ge0}
  \left|\frac1M\sum_{j\in J}d(i+j)-s'\right|^2
 \ll \frac{n^{2a}}{N_0}\left(M^{-1}+n^{-u}\right).
 \tag{10}
$$
Es la máscara de [ronda 7, §1](../../../concentracion/ronda7/saltos.md) con longitud y denominadores separados. Doy la prueba para incluir las filas cercanas a la raíz. Expando las clases centradas de período $r$ en frecuencias $k/r$, $1\le k<r$. La suma de los cuadrados de los coeficientes del promedio, por ortogonalidad y añadiendo por separado el término constante de cada período para mayorar, es a lo sumo
$$
 \frac1{M^2}\sum_{j,j'\in J}\sum_{r\mid j-j',\ r\in A\setminus\{p\}}1/r
 \ll M^{-1}+n^{-u}.
$$
Las diferencias no nulas son de módulo $<2n$ y tienen a lo sumo dos de esos divisores para $n$ grande. Las frecuencias están separadas en el círculo al menos por $\Delta=n^{-2a}$. Para $G(\alpha)=\sum_{i=0}^{N-1} c_i e^{2\pi\mathrm i i\alpha}$, el valor de $|G|^2$ en cada frecuencia se mayora por su media en el arco de largo $\Delta$ centrado allí más $2\int|GG'|$ en ese arco. Al sumar los arcos disjuntos, Parseval y Cauchy dan $(\Delta^{-1}+4\pi N)\sum_i|c_i|^2$. La matriz traspuesta conjugada tiene la misma norma por dualidad euclídea. Como $N\ll n^{1-u}\ll n^{2a}$, se obtiene (10).

El supuesto sobre $Y_p$, la sustitución y Cauchy aplicados a los índices con $x\in B$ dan
$$
 \gamma s_A/2\le s'\theta_p+
 O\left(\sqrt{\theta_p\,p n^{2a-1}(M^{-1}+n^{-u})}\right).
$$
Retiro una vez las filas con $\theta_p>\sqrt w$, de masa $\le2\sqrt w$ por (2). Como $2a+v-1-u<0$, la parte con $n^{-u}$ tiende a cero uniformemente. Resulta (9), incluyendo el caso vacío.

### 3.2. De cada residuo a todos

Sea $k_p$ el número de residuos $z$ con $p E X_{p,z} f\ge\gamma$. Solo estos residuos de llegada intervienen en (9). Se tiene $\sum_p k_p/p\ll_\gamma1$. En efecto, si $m$ suma sus indicadores y $y=\sum k_p/p$, entonces
$$
 \gamma y\le E mf,\qquad
 \operatorname{Var} m\le y+O(\rho y^2+n^{v-1}y),\qquad
 E m=y+O(n^{v-1}y).
$$
Para la varianza se usa $\sum k_p\le n^v y$, disjunción en un mismo primo y un redondeo por pareja distinta. Al centrar $m$ y aplicar Cauchy con (2), los términos $O((w+\sqrt\rho)y)$ se absorben para $n$ grande, lo que prueba la cota. Este recuento basta aquí, sin redondear las opciones a un número fijo como en [B-225](../../reviews/listas_globales/alcance.md).

Para la familia $P_*$ que queda fuera de las dos excepciones de §3.1, se deduce
$$
 \boxed{\quad \sum_{p\in P_*}\frac1p
 \frac{\#\{h\in[1-n,n-1]\cap\mathbb Z:Y_p(h)\ge\gamma\}}{p n^{2a-1}}
 \ll_\gamma\sqrt w.\quad}
 \tag{11}
$$
Con los exponentes del §1 el denominador es $p n^{-0{,}262}$, a lo sumo $n^{0{,}237}$. Un residuo de llegada se representa del orden de $n/p$ veces. Esta restricción no dice que cada candidato haya de recibir una sola consulta ni que la primera opción falle. Por ejemplo, $Y_p(0)=pE X_p f=1+o(1)$ uniformemente por el recuento contra los demás primos.

### 3.3. Un impedimento aritmético a dos listas de representantes

Para dos repertorios comunes $H_1,H_2\subseteq[1-n,n-1]$, cada primo $p$ que tenga dos representantes distintos $h\in H_1$ y $k\in H_2$ de la misma diferencia de residuos divide $h-k$. Esta diferencia no nula tiene a lo sumo dos divisores primos de $P$ eventualmente. Así,
$$
 \sum_{p\in P:\ \exists(h,k)\in H_1\times H_2,\ h\ne k,\ h\equiv k\bmod p}1/p
 \le 2 n^{-u}|H_1||H_2|.
 \tag{11a}
$$
En particular la masa es $o(1)$ si $|H_1|=O(1/w)$ y $|H_2|=O(1/w^2)$. En efecto escojo $u<b<\min(a,(3+u)/9)$, posible por $8u<3$. La prueba de (4) en $(u,b]$ da $w\gg n^{1-3b}$, y $9b-3-u<0$. En estos tamaños, si una segunda lista lograra reutilizar en masa positiva las mismas opciones que la primera, tendría que repetir casi todos los mismos **enteros** en esa masa. El modelo siguiente permite separar ambas coincidencias incluso con cambios de clase que se ven como traslaciones en el intervalo salvo una fracción despreciable.

### 3.4. Un presupuesto conjunto para la clase entera y la conservación del exceso

Especializo los exponentes a $(0{,}368,0{,}369,0{,}499)$. El siguiente ensayo tiene **dos clases de consultas en una misma lista**. Un desplazamiento centrado de $p$ es un entero $j$ con $0<|j|\le(p-1)/2$. Sea $H$ una lista común de enteros con $|H|w^2=o(1)$. En la fila de $p$ se ofrecen

* para cada desplazamiento centrado $h\in H$ con $A_p(h)\ge19/20$, la puntuación de clase entera $A_p(h)=p E X_{p,b_p+h}f$,
* para **todos** los desplazamientos centrados $k$, la puntuación de conservación $Z_p(k)=p E X_p(x)\min(f(x),f(x+k))$.

Las dos entradas se ofrecen incluso cuando $k=h$. El máximo de la segunda familia se puede buscar después de ver todo el perfil, sin imponer ninguna lista común a esta búsqueda. La primera refleja el coste del §2.2, pues uniformemente para $h$ centrado,
$$
 A_p(h)=1-\frac p{s-1/p}E X_{p,b_p+h}U_{P\setminus\{p\}}+o(1).
$$
Esto se sigue directamente del recuento en (8). El §3.5 trata las consultas de intervalos de B-225 en media, sin atribuirles esta equivalencia punto por punto.

Sea $m$ fijo. Escojo a voluntad hasta $m$ entradas de la lista de cada fila, sin repetir una entrada. Sea $y$ su masa total con peso $1/p$ por entrada y $T$ la suma de las puntuaciones con los mismos pesos. Pongo $F(d)=d$ para $0\le d\le1$ y $F(d)=\sqrt{1+(d-1)^2}$ para $d\ge1$. Si $w\to0$, entonces
$$
 \boxed{\qquad T\le F(s+y)-s+o(1).\qquad}
 \tag{11b}
$$
La selección, las repeticiones entre tipos y $H$ son simultáneos. Más precisamente, la conclusión vale para toda sucesión de elecciones con las hipótesis indicadas.

**Por qué se puede pagar dos veces el mismo desplazamiento.** Primero veo que para cada $h\in H$ la masa de las filas donde se ofrece $A_p(h)$ es $o(1)$ uniformemente. Reconstruyo una ventana de [B-211 §2](../ecos_traslados/informe.md). Para un $h\ne0$ con $|h|\le n^v$, escribo $\widetilde f_i,D_i,U_i$ para los trasladados **cíclicos** por $ih$, $i=0,1,2,3$, y $C=E\widetilde f_0\widetilde f_1$ solo en este párrafo. Los cuatro desplazamientos son distintos en el ciclo para $n$ grande. El recuento de §1.2 con $P$ en vez de $A$ da
$$
 s^2\sum_{i,j=0}^3 E \widetilde f_i\widetilde f_j
 \le E\left(\sum_i D_i\right)^2-\left(E\sum_i U_i\right)^2
 \le 4s+o(1).
$$
En efecto $D_i=U_i+s\widetilde f_i$ y el término cruzado es no negativo. Por la desigualdad triangular $\|\widetilde f_i-\widetilde f_j\|_2\le |j-i|\|\widetilde f_1-\widetilde f_0\|_2$. Como $\sum_{i,j}(j-i)^2=40$, el sumatorio sin $s^2$ es al menos $16-40(1-C)+o(1)$. Así $C\le 14/15+o(1)$ usando $s>3/10$ eventualmente. La correlación sin vuelta es a lo sumo la cíclica.

Para cualquier subfamilia $J$ de las filas donde se ofrece $A_p(h)$, la media con pesos $1/p$ sin normalizar de estas entradas es $s_J C_h+o(1)$ uniformemente. En efecto, quitar los extremos cuesta $o(1)$ por el recuento de (8), $E U_J f_h\le w/s$ y se aplica (3) a $g_J$. Como $14/15<19/20$, tomando la subfamilia completa se obtiene la dispersión afirmada.

Un duplicado de residuo entre tipos tiene $k=h$ por la elección de representantes. Divido los duplicados elegidos en a lo sumo $m$ tandas, con a lo sumo uno por primo en cada tanda. En una tanda, la suma ponderada de las entradas $Z$ duplicadas es $o(1)$ por la segunda forma de (1) con $L=1$ y por (6). Se aplica la dispersión recién probada a las masas $t_h$. Puedo por tanto retirar esas entradas a coste total $o(1)$.

**Por qué cuesta una opción cada entrada restante.** Para el desplazamiento $k$ se tiene $Z_p(k)\le p E X_{p,b_p+k}f$ por cambio de variable, incluidos los extremos. Quedan clases distintas de cada primo, todas distintas de la propia. Sea $r\le y$ su masa total, $M$ la suma de sus indicadores y $\alpha=E M f$. Entonces $T\le\alpha+o(1)$. Doy la desigualdad entera de [B-225 §2.2](../../reviews/lectura_global/nota.md) en esta normalización. Por (2) y el mismo recuento, con $m$ fijo,
$$
 E M=r+o(1),\qquad E M(M-1)=r^2+o(1),\qquad E M D=sr+o(1).
$$
Las parejas de un mismo primo que se omiten en los productos cuestan $O_m(n^{-u})$ en las referencias. Así $E M^2=O_m(1)$, $\alpha=O_m(1)$ y $E M U=s(r-\alpha)+o(1)$. En particular $\alpha\le r+o(1)$. Sea $G=(D+M-1)_+-g$, que vale $M$ donde $U=1$ y $(M-1)_+$ fuera. De las dos expresiones se deduce
$$
 E G f=\alpha,\qquad
 E G^2=r^2+2s(r-\alpha)-E G+o(1).
$$
Como $G$ es entero no negativo, en el complemento de $B$ vale $(G-\alpha f)^2=G^2\ge G$. En $B$, $E 1_B G\le E1_B M=O_m(\sqrt w)$. Además $E G\ge s+r-1-o(1)$ por la capacidad de la unión y $E g=w$. Por tanto
$$
 r^2+2s(r-\alpha)-\alpha^2=E G+E(G-\alpha f)^2+o(1)\ge 2(s+r-1)-o(1).
$$
Al completar el cuadrado, $(s+\alpha)^2\le1+(s+r-1)^2+o(1)$. Se combina con $\alpha\le r+o(1)$ y la monotonía de $F$ para obtener (11b).

**Alcance del recorte.** Se puede reemplazar la segunda puntuación por
$$
 Z_{p,L}(k)=p E X_p(x)\min(f(x+k),L f(x))
$$
con cualquier $L\ge1$ tal que $L w(\sqrt{|H|}+|H|w)=o(1)$. Puede incluso tender lentamente a infinito. Para los duplicados se aplica la segunda forma de (1) con ese $L$ y se sigue acotando el término principal por $\sum_h t_h C_h$. En las clases no duplicadas solo se usó la mayoración por la puntuación de la clase entera, que sigue valiendo. Se puede por tanto exigir la transferencia desde orígenes múltiples con un factor creciente de aumento de grado. No se cubren todos los aumentos sin límite como en $Y_p$.

**Una separación de primer orden.** El promedio de la suma de las **tres entradas mayores** de cada fila, con pesos $1/(s p)$, tiene límite superior
$$
 \le \frac{\sqrt{1+(4s_*-1)^2}}{s_*}-1 < 2{,}361012,
 \qquad s_*=\log(499/368).
 \tag{11c}
$$
La última cifra se certifica con $x=131/867$, $s_*>2\sum_{i=0}^5 x^{2i+1}/(2i+1)>3/10$, por la expansión de $\log((1+x)/(1-x))$. Basta sustituir esa cota inferior y elevar al cuadrado, pues $16-8/s_*+2/s_*^2$ decrece para $0<s_*<1/2$.

En particular, si salvo masa $o(1)$ hay dos desplazamientos centrados distintos de $H$ de coste relativo frente a la unión de las otras propias $\le1/100$, el promedio de $\max_k Z_p(k)$ tiene límite superior $\le0{,}381012$. Ello incluye maximizar en **todos** los representantes centrados no nulos, aun si el mejor ya se usó como opción barata. El modelo de los §§4–6 da límite uno para ese máximo y límite tres para la suma de las tres ofertas de interés, al numerar las alternativas por $h_t,2h_t$ y probar $k_{t,c}$ para la conservación. En él falta precisamente que al sumar un entero a toda una clase se obtenga, salvo bordes, la clase cuyo índice aumenta en ese entero módulo el primo.

También se puede usar (11b) con entradas de conservación restringidas a un segundo repertorio común $H_2$ de tamaño $O(1/w^2)$ permitiendo $1-n\le k\le n-1$, y con $H$ de tamaño $O(1/w)$ y $\max_{h\in H}|h|=o(n)$ sin exigir representantes centrados. En esa variante se excluye $h=0$ y $k=0$ y se elige **a lo sumo una** entrada de conservación por fila. Uso (11a) para retirar las colisiones entre enteros diferentes de $H\cup\{0\}$ y $H\cup H_2\cup\{0\}$, de masa recíproca total $o(1)$ al tomar la unión excepcional. Cada entrada cuesta $O(1)$ por los recuentos de (8) y la cota trivial de la propia. La prueba de dispersión solo necesita $|h|=o(n)$. El resto es idéntico. Si se obligara a que las tres entradas excediesen en promedio el umbral (11c) por una cantidad fija en el régimen de pérdida pequeña, §2.3 daría un margen constante. El ejemplo deja abierta esa obligación para las clases de primos.

### 3.5. Uso directo de las consultas de B-225

También valen (11b)–(11c) si, en la primera familia, se ofrece una entrada por $h$ de puntuación
$$
 A'_p(h)=1-\min_{I',J'}\frac p{s_{I'}} E X_{p,b_p+h}\frac{D_{I'}}{1+D_{J'}}
 \quad\text{cuando}\quad A'_p(h)\ge 99/100 .
$$
Aquí $I',J'$ son intervalos disjuntos en el orden de $P\setminus\{p\}$, de masas $\ge\mu$, $\mu\le s/4$, con $\sqrt\epsilon\log(2/\epsilon)=o(\mu)$, $\epsilon=w+\rho$. Los intervalos pueden variar **por entrada**. Existen pares admisibles eventualmente porque la masa de cada primo es $o(1)$. Así la consecuencia de $0{,}381012$ vale igualmente con dos alternativas en la unión de las listas de B-225, con la condición del repertorio corto para sus representantes.

Para hacer explícita la dependencia de [B-225 (2)](../../reviews/lectura_global/nota.md), reconstruyo la estimación de máximos. Escribo $R_J=1_B(D_J-s_J f)$. Para toda partición de $P$,
$$
 \sum_{J\ \mathrm{parte}}\|R_J\|_2^2\ll\epsilon
$$
por (3) y $\sum \|1_B U_J\|_2^2\le 2w$. Asigno a cada primo el extremo izquierdo de su segmento de masa en $[0,s)$ en el orden natural. Divido ese intervalo en $2^l$ partes iguales a nivel $l$, con lados izquierdos incluidos y derechos excluidos, hasta lograr longitud $\le\epsilon$ por primera vez. Las masas de las últimas partes son $\le\epsilon+n^{-u}$ por el tamaño de los átomos. Para cada intervalo de primos tomo una descomposición en a lo sumo dos partes completas por nivel y a lo sumo dos trozos de las últimas partes. En efecto, al subdividir se completan como máximo las dos mitades interiores de los intervalos que contienen un extremo, y ya no se subdivide lo incluido. Para $J'$ dentro de una última parte $J$,
$$
 |R_{J'}|\le |R_J|+2s_J f
$$
por positividad. En cada nivel la norma dos del máximo sobre las partes se acota por la raíz de la suma de cuadrados. Por la desigualdad triangular
$$
 \left\|\max_{J\ \mathrm{intervalo\ de}\ P}|R_J|\right\|_2
 \ll \sqrt\epsilon\log(2/\epsilon).
$$
Omitir $p$ introduce como mucho dos intervalos de $P$ en cada uno de $I',J'$. Ahora
$$
 \frac{D_{I'}D_{J'}}{s_{I'}(1+D_{J'})}-f
 =\frac{R_{I'}D_{J'}}{s_{I'}(1+D_{J'})}
    -\frac{1_B D_{J'}-R_{J'}}{s_{J'}(1+D_{J'})}
$$
en $B$, y en el complemento ambos lados son cero por disjunción. La norma dos del máximo en valor absoluto sobre todas las consultas es $o(1)$ por la condición sobre $\mu$. Además $p E X_{p,b_p+h}D_{I'}/s_{I'}=1+O(n^{2v-1})$ por la exclusión de $p$. En la lista de primeras entradas seleccionadas, el grado de las clases tiene norma dos acotada por el recuento en (11b). Aplicando Cauchy con ese grado se obtiene
$$
 \sum_{(p,h)\ \mathrm{seleccionados}}\frac{|A'_p(h)-A_p(h)|}{p}=o(1).
$$
Se descartan las entradas seleccionadas con $A_p(h)<19/20$, de masa $o(1)$ porque $99/100>19/20$. Las restantes se sustituyen por $A_p(h)$ y se aplica (11b) con la monotonía de $F$. Esto no convierte una condición sobre los segundos candidatos en una sobre la primera clase de B-196.

### 3.6. ¿Hereda la opción otro primo del mismo sitio?

Hay una restricción incluso si se busca el segundo primo **después de conocer los dos sitios**. Vuelvo a los exponentes del §1, con $w\to0$. Fijo $\gamma>0$ y pongo
$$
 V_h=\{q\in P:q E X_{q,b_q+h} f\ge\gamma\},\qquad t_*=\max_h t_h.
$$
Para todo $R>0$,
$$
 \boxed{\quad
 \sum_h\sum_{p\in J_h} E X_p(x) f_h(x)
 1_{D(x+h)\le R/w}
 1_{D_{V_h\setminus\{p\}}(x)>0}
 \ll_\gamma \frac{R}{w}\big(t_*+n^{-u}K\big).\quad}
 \tag{11d}
$$
En particular, si $K=O(w^{-2})$, $t_*=o(w)$ y $R$ es fijo, esta masa es $o(1)$. En efecto $n^{-u}w^{-3}=o(1)$ por el argumento de (11a). Esto se aplica, por ejemplo, a $K\asymp w^{-3/2}$ y $t_h=O(1/K)$. No exige que el primer primo $p$ esté en $V_h$.

Para probarlo, por cada $q$ y residuo de $h$ que lo incluya en $V_h$ conservo un solo $h$. La contribución conservada a $\sum_h t_h s_{V_h}$ es $O_\gamma(t_*)$ por §3.2. Para cada $h$ eliminado en una fila hay un $k\ne h$ con $q\mid h-k$. Sumando primero con ese $h$ fijo y usando (11a), la parte eliminada cuesta a lo sumo $2 n^{-u}K\sum_h t_h$. Por otra parte, en (11d) se puede mayorar el último indicador por el grado correspondiente y el exceso normalizado de llegada por $R/(s w)$. El recuento de las parejas distintas de $J_h\times V_h$ cuesta a lo sumo $(1+n^{2v-1})t_h s_{V_h}$ incluido el redondeo, lo que prueba la fórmula. Como $Y_q(h)\le q E X_{q,b_q+h} f$, la conclusión también vale si se pide al segundo primo transferir puntuación desde sitios múltiples. La hipótesis de grado en la llegada es esencial para **esta prueba**. La identidad $E f^2\sim1$ por sí sola no permite descartar el peso sobre grados mucho mayores que $1/w$.

## 4. Prueba adversaria con tres opciones y saltos de enteros

La pregunta que falsaré es la siguiente. A partir de recuentos de parejas, escasez de opciones y ecos pequeños, ¿se podría extender a $K\asymp 1/w$ la conclusión de [B-211 (20)](../ecos_traslados/informe.md) para la **puntuación completa**, al menos si los desplazamientos son traslaciones enteras cortas dirigidas a una clase distinta y no se permiten permutaciones arbitrarias? En el modelo que sigue la respuesta es negativa. En los enteros con pasos primos la respuesta sigue abierta.

### 4.1. Enunciado del ejemplo

Sea $0<\sigma<1/3$ fijo. Admite tanto $1-\log 2$ como $\log(499/368)$. Para un primo impar $q\to\infty$ pongo
$$
 N=q^{20},\qquad Q=q^8=N^{2/5},\qquad
 m=\lfloor\sigma q\rfloor,\qquad M=(q-1)m q^6,\qquad s=M/Q.
$$
Hay $M$ particiones del intervalo de $N$ enteros, cada una en $Q$ clases de $N/Q$ sitios. Llamo fila a una partición con una clase propia. En cada fila se designan tres clases activas $R'_{e,0},R'_{e,1},R'_{e,2}$, la primera propia. Las otras clases son inactivas. Defino $D,g,w,f$ como en §1, usando las propias, pesos $1/Q$ y media $E$ en $N$ sitios. Las propiedades son simultáneas.

1. Toda pareja de clases de filas diferentes con al menos una activa tiene exactamente $N/Q^2$ encuentros. Ninguna terna de filas distintas con dos o tres clases activas se repite. Las parejas de dos inactivas y las ternas con menos de dos activas quedan sin prescribir.
2. Se tiene $s\to\sigma$, $qw\to\sigma+\sigma^2/2$. Respecto de la unión de las otras propias, cada fila tiene exactamente tres clases de coste relativo $\le1/100$ para $q$ grande. En un orden de filas fijado en §4.3, también son exactamente esas tres para **todos** los precios de [B-225 §2.1](../../reviews/lectura_global/nota.md) en intervalos de masa fija positiva o con el mínimo especificado en §5.2.
3. En el ciclo de tamaño $N$, para todo salto $h\ne0$,
$$
 E f(x)f(x+h)\ll q^{-1},\qquad
 \sum_{e,e'}\left|E X_e(x)X_{e'}(x+h)-Q^{-2}\right|\ll q^{-1},
 \tag{12}
$$
donde $X_e=1_{R'_{e,0}}$. La segunda estimación incluye la diagonal. También vale sumando sobre las tres activas de cada fila. Es una cota **agregada de errores absolutos**. No se asigna a una pareja concreta el error de dos sitios de las progresiones verdaderas.
4. Hay $q-1$ grupos de $m q^6$ filas y un entero $0<h_t\ll q^{3/2}$ por grupo. Desde cada fila $e$ del grupo $t$ los dos saltos $h_t,2h_t$, sin vuelta, llevan la propia a las otras dos salvo $o(N/Q)$ errores por fila. Para $j=1,2$ y cualquier conjunto $S$ de filas de masa separada de cero, incluso omitiendo $e$, se cumple uniformemente
$$
 \boxed{\quad Q E X_e(x) f_S(x+j h_t)=1+o(1),\qquad
 Q E X_e(x)1_{D(x)\ge2} f_S(x+j h_t)=o(1).\quad}
 \tag{13}
$$
Aquí $f_S=(D_S-1)_+/s_S$ se prolonga por cero. En particular $K=q-1$ y $Kw\to\sigma+\sigma^2/2$ bastan para la segunda opción. Los dos saltos por grupo bastan para las dos alternativas. Los destinos están muy separados de la propia en diferencia simétrica, puesto que son clases disjuntas.
5. Cada grupo $t$ se parte a su vez en $q$ subgrupos iguales de índice $c$. Hay $q(q-1)$ enteros distintos $0<k_{t,c}\ll q^{11/3}$, diferentes también de los $h_t$, que llevan las mismas propias a las mismas alternativas a error $o(N/Q)$ por fila, con $j k_{t,c}$ para $j=1,2$. Las dos expresiones de (13) con esos saltos valen ahora **ambas** $1+o(1)$. En particular la conclusión de (7) para $c=1/2$ falla en este modelo al llegar a $K\asymp1/w^2$, incluso para clases de llegada distintas a las de partida. Es una frontera en el ejemplo, sin afirmar optimalidad para las progresiones primas.

### 4.2. Una familia de formas alternantes que cambia con la fila

Adapto el modelo de [B-70 §2](../armonicosp/informe.md). Una única forma con radical fijo daría un salto común que conserva el conjunto de grado alto. Hacen falta radicales **diferentes** sin perder la ecuación lineal en el parámetro. En $V_7=\mathbb F_q^7$, con base $e_1,\ldots,e_7$, pongo
$$
 \Phi(X,W)=\sum_{i=1,3,5}(X_i W_{i+1}-X_{i+1} W_i),
 \qquad \Psi(X,W)=X_7W_1-X_1W_7 .
$$
Sea $U_0=\langle e_3,e_4,e_5,e_6\rangle$. Los sitios son las tuplas
$$
 (U,V,W,Y,Z)\in U_0\times V_7^2\times\mathbb F_q^2 .
$$
Para $t\in\mathbb F_q^*$ pongo $B_t=\Phi+t^{-1}\Psi$ y $v_t=e_7+t^{-1}e_2$. Directamente, $\ker B_t=\langle v_t\rangle$ en el primer argumento y también en el segundo. Introduzco una reetiquetación para distinguir los dos tipos de salto. Sea $\ell(W)=W_2+W_3$. Fijo escalares $r_{t,c}$ para $c\in\mathbb F_q$ que se elegirán en §6.2. La clase potencial $(t,b)$, $b\in V_7$, $c=b_1$, es
$$
 R_{t,b}:\qquad U+tV+t^2W=b+r_{t,c}\ell(W)v_t,\qquad Y+tZ=B_t(b,W).
 \tag{14}
$$
Tiene $q^{12}$ sitios, al quedar libres $U,W,Z$. Dos $b$ diferentes del mismo parámetro dan clases disjuntas. En efecto, la coordenada 1 de la primera ecuación determina $c$ antes de recuperar $b$. Para dos parámetros distintos $t,r$ fijo primero un valor $l=\ell(W)$. Llamo $b^*,b'^*$ a los lados derechos de las primeras ecuaciones con ese valor. Estas dan
$$
 U=b^*-t(b'^*-b^*)/(r-t)+trW.
$$
Quedan fijadas las coordenadas $1,2,7$ de $W$, y la 3 vale $l-W_2$. Son libres las otras tres, se recupera $V$ y luego se fijan $Y,Z$. Hay $q\cdot q^3=q^4$ encuentros.

Para tres clases con parámetros distintos se recuperan primero $W_3$ y $W_2$ usando respectivamente los dos polinomios
$$
 b_3=U_3+tV_3+t^2W_3,\qquad
 b_2-b_7/t=-V_7+t(V_2-W_7)+t^2 W_2.
$$
El segundo elimina la reetiquetación porque $(v_t)_2-(v_t)_7/t=0$. El dato de los tres valores fija los coeficientes cuadráticos. Ahora $\ell(W)$ está fijado y la interpolación de todas las primeras ecuaciones da $U,V,W$, de modo que no se repite ninguna terna.

Al sustituir $b$ en la segunda ecuación desaparecen el sumando en el radical y los términos en $W,W$ y $\Psi(U,W)=0$. Queda
$$
 Y-\Phi(U,W)-\Psi(V,W)+t(Z-\Phi(V,W))=0.
$$
Sea $\mathcal C$ el conjunto de los $q^{18}$ sitios donde ambos coeficientes se anulan. Fuera incide a lo sumo una clase potencial. Dentro, para cada $t$ incide exactamente la de $b=U+tV+t^2W-r_{t,c}\ell(W)v_t$ con $c=(U+tV+t^2W)_1$. Cada clase potencial tiene $q^{11}$ sitios en $\mathcal C$, con $U,W$ libres. Una traslación de $V$ por $\lambda v_t$ lleva $R_{t,b}$ exactamente a $R_{t,b+t\lambda v_t}$.

Para todo vector no nulo $\delta=(\alpha,\beta,\gamma,\eta,\zeta)$ del espacio de sitios,
$$
 |\mathcal C\cap(\mathcal C-\delta)|\le q^{17}.
 \tag{15}
$$
Sobre $\mathcal C$ las dos condiciones trasladadas son afines en $U,V,W$. Sus partes lineales son
$$
 \Phi(\alpha,W)+\Psi(\beta,W)+\Phi(U,\gamma)+\Psi(V,\gamma),
 \qquad \Phi(\beta,W)+\Phi(V,\gamma).
$$
Si se anulan idénticamente, la segunda da $\beta,\gamma\in\langle e_7\rangle$. En la primera, el término en $V$ fuerza $\gamma=0$, y los coeficientes de $W_1$ y de $W_3,\ldots,W_6$ dan $\beta=0$ y $\alpha=0$, pues $\alpha\in U_0$. Solo habría soluciones con $\eta=\zeta=0$. En los demás casos una condición lineal no nula quita al menos un factor $q$. En cambio, al suprimir $t^{-1}\Psi$, todo el conjunto $\mathcal C$ es invariante al sumar $e_7$ a $V$. Se controla esta falsación en el programa.

### 4.3. Empaquetar tres opciones

En §6 elegiré un escalar $\lambda_t\ne0$ por parámetro. El argumento de este apartado vale para cualquier elección. En cada una de las $q^6$ rectas paralelas a $v_t$ del espacio de $b$, recorro los $q$ valores con paso $t\lambda_t v_t$. Desde un origen libre en la recta tomo $3m$ valores seguidos, repartidos en $m$ ternas consecutivas. Cada terna constituye una fila $e$, con clases iniciales $R_{e,j}$, $0\le j\le2$, en ese orden. No se ha usado una misma clase potencial para dos fines. Son $m q^6$ filas por parámetro, de las que $m q^5$ tienen un $c$ fijado, porque $v_t$ no tiene componente 1.

Ordeno las filas por bloques de un mismo $t$, en cualquier orden de los bloques. Es posible fijar los orígenes para que, para **cada** $x\in\mathcal C$, y para todo intervalo $I'$ de filas en ese orden, incluso después de suprimir una fila, el grado de las propias iniciales satisfaga
$$
 D_{I'}(x)=q s_{I'}+O(\sqrt{q\log q}).
 \tag{16}
$$
Basta elegir los orígenes uniformes independientes entre rectas y parámetros. En cada bloque completo la probabilidad de que el $b$ de $x$ sea propio es $m/q$, igual a $q$ veces la masa del bloque. Los indicadores son independientes entre bloques. Para una variable de rango de largo uno, la segunda derivada del logaritmo del momento exponencial es la varianza bajo una inclinación y no supera $1/4$ por comparación con el punto medio. Integrando dos veces y aplicando Markov a la suma centrada y a su opuesta, la probabilidad de error $>z$ es a lo sumo $2\exp(-2z^2/q)$. Hay $q^{18}$ sitios y menos de $q^2$ intervalos no vacíos de bloques completos. Tomando $z=5\sqrt{q\log q}$ basta sumar. Los dos bloques extremos parciales y la supresión de una fila cuestan $O(1)$ en total, ya que cada bloque aporta como máximo un acierto. En particular $D(x)=q s+O(\sqrt{q\log q})$ en $\mathcal C$.

## 5. Reparar las parejas y llenar las particiones

### 5.1. Opciones activas

Para dos filas diferentes del mismo parámetro y cada elección de una de las tres clases en cada una, añado $q^4$ encuentros fuera de $\mathcal C$ en sitios antes vacíos de activas. Son
$$
 J=9(q-1)\binom{m q^6}{2}q^4=O(N/q)
$$
sitios, todos distintos, cada uno con solo esas dos activas. Hay al menos $(1-3s)N-|\mathcal C|$ vacíos admisibles. Para cada pareja que reparo evito adicionalmente $\mathcal C\pm j h_t$ y $\mathcal C\pm j k_{t,c}$, $j=1,2$, en la numeración entera de §6, solo para los parámetros y subgrupos de las dos filas implicadas. En cada paso estos traslados excluyen a lo sumo $12q^{18}$ sitios y lo ya reservado ocupa $O(N/q)$, de modo que sigue habiendo margen. No se toma la unión sobre todos los subgrupos. De cada activa quito $3(m q^6-1)q^4=O(q^{11})$ de sus sitios simples fuera de $\mathcal C$, disponibles entre $q^{12}-q^{11}$. Llamo $R'_{e,j}$ a las clases reparadas. Los nuevos sitios de grado dos no crean ternas y las clases de una misma fila siguen disjuntas. No se altera (16).

En $\mathcal C$ la suma de las propias es $M q^{11}$, y todos sus sitios tienen grado $\ge2$ eventualmente por (16). Fuera solo hay exceso en los encuentros añadidos de dos propias. Por consiguiente
$$
 w= s/q-q^{-2}+(q-1)\binom{m q^6}{2}q^4/N,
 \qquad q w\to\sigma+\sigma^2/2 .
 \tag{17}
$$

### 5.2. Clases inactivas y precios

Para precisar la comparación con [B-225 §§5–7](../../reviews/lectura_global/nota.md) completo cada partición. Se hace por separado para cada fila $e$. En los sitios sin activa de $e$ con al menos dos activas, se asignan $Q-3$ colores inactivos disponibles. Impongo que dos sitios que compartan al menos dos activas reciban distinto color. El grado del grafo de estas prohibiciones es $O(q^2q^4)=O(q^6)$, por la cota $q$ de activas en cada sitio y las cuotas de parejas. Recorro los sitios en orden arbitrario y sorteo el color entre los permitidos. La probabilidad condicional de un color fijo es $\le 2/Q$ eventualmente. Cada activa ajena toca $O(q^{11})$ sitios múltiples, contando incluso los añadidos, de modo que puedo exigir que cada color ocupe $O(q^3)$ sitios de cada una en este paso. En efecto, para $b$ ensayos con probabilidades condicionadas $\le 2/Q$ el momento exponencial a parámetro uno del recuento es $\le\exp(2(\exp(1)-1)b/Q)$ por iteración. Un múltiplo fijo suficientemente grande de $q^3$ da probabilidad de fallo $\le\exp(-q^3)$, sumable sobre todas las elecciones de fila, activa y color.

Para cada activa de otra fila y cada color completo su cuota $q^4$ con los sitios individuales de esa activa. La cantidad que falta es no negativa por el paso anterior. La suma de los déficits es exactamente el número de sitios individuales, pues las tres clases activas de $e$ ya ocupan cada una $q^4$ sitios de la activa ajena. Cada color ha usado ahora a lo sumo $3(M-1)q^4<q^{12}$ sitios, ya que cada sitio usado toca al menos una activa ajena. Los restantes sitios vacíos se reparten hasta completar $q^{12}$ por color. Las sumas coinciden por agotamiento de los sitios. No puede repetirse una terna con dos activas y una inactiva por la prohibición inicial.

Para una fila $e$ y dos intervalos disjuntos $I',J'$ de filas tras omitirla, el precio de la clase $R$ de $e$ es
$$
 \frac{Q}{s_{I'}} E 1_R \frac{D_{I'}}{1+D_{J'}}.
$$
Supongo $s_{I'},s_{J'}\ge\mu$, $\sqrt{\log q/q}=o(\mu)$, con parejas admisibles no vacías. Por (16) en $\mathcal C$ el cociente, incluida la división por $s_{I'}$, es $O(1/\mu)$. La fracción de cada activa en $\mathcal C$ es $1/q$. Fuera, solo pueden contribuir sus sitios de pareja añadidos, también de fracción $O(1/q)$ y con $D_{I'}\le1$. El precio es $O(1/(q\mu))=o(1)$. En una inactiva basta mirar los $q^4-O(q^3)$ sitios individuales de cada propia de $I'$ con ese color. Allí $D_{J'}=0$ y se obtiene al menos $1-O(1/q)$. La comparación con la unión de las otras propias normalizada por su masa se deduce igualmente de los sitios individuales y de la fracción de sitios múltiples. El modelo tiene exactamente tres opciones, incluso al cambiar los intervalos por clase. No pretendo que sean óptimas sus otras estadísticas.

## 6. Poner las filas en un intervalo

Identifico los sitios con $[0,N)$ usando las veinte cifras en base $q$ de una biyección lineal del espacio de sitios a $\mathbb F_q^{20}$. Al pasar a $[1,N]$ se suma uno a toda la numeración. Exijo que el subespacio $H$ de vectores que solo cambian $V_2,V_7,W_2,Z$ vaya a las **cuatro cifras menos significativas** en ese orden, conservando esas cuatro coordenadas en $H$. Las elecciones escalares de §6.2 solo usan esta restricción a $H$ y se hacen antes de sortear la extensión. El efecto de las demás coordenadas en las cifras se elegirá enseguida. En el ciclo, sumar un entero fijo se descompone en a lo sumo $2^{20}$ traslaciones vectoriales, una por patrón de acarreos. Cada patrón ocupa un producto de intervalos de las cifras de origen, pues, fijados los acarreos de entrada y salida, cada cifra tiene una sola desigualdad. Si el salto es no nulo en el ciclo, ninguna de las traslaciones usadas es el vector cero.

### 6.1. Elección de las cifras y control agregado de parejas

Uso una extensión lineal aleatoria uniforme de la acción fijada sobre $H$ a una biyección. En una base complementaria de $H$ se eligen uniformemente los cuatro primeros dígitos de cada imagen y una base aleatoria del cociente en las otras 16 coordenadas. Cada dirección $W_*$ de una intersección de dos clases potenciales de parámetros distintos tiene dimensión cuatro y corta $H$ en dimensión a lo sumo uno. En efecto, en esa intersección de direcciones, imponer además $\Delta W_2=0$ da $\Delta W=0$ y por (14) se anulan $\Delta V$ y $\Delta Z$. Para todo carácter no constante de las cifras, la probabilidad de que se anule su forma lineal en la imagen de $W_*$ es $O(q^{-3})$. En efecto, puedo tomar tres vectores de $W_*$ independientes módulo $H$. Si la forma no se anula en $H$ hay tres condiciones independientes sobre los primeros dígitos. En otro caso, tres vectores independientes uniformes del cociente han de estar en un hiperplano. Revelándolos por orden se paga a lo sumo $q^{15}/(q^{16}-q^i)$ en el paso de índice $i=0,1,2$.

Para cualquier trasladado afín de la imagen de $W_*$, la diferencia entre su proporción dentro de un producto de intervalos de cifras y la proporción del producto en todo el espacio es a lo sumo
$$
 B(W_*)=\sum_{k\ne0\ \mathrm{que\ anulan\ la\ imagen\ de}\ W_*}
 \prod_{i=0}^{19}\frac{1}{\max(1,|k_i|)},
 \tag{18}
$$
con representantes centrados de los $k_i$. En efecto, al promediar un carácter sobre el trasladado la suma es cero salvo en el anulador, por traslación de un sumando. Se expande el producto de intervalos en caracteres, con promedio como normalización de la transformada. Cada coeficiente de intervalo en frecuencia no nula tiene módulo $\le1/(2|k_i|)$ por la progresión geométrica. Esto prueba (18), incluida la uniformidad en traslados y cajas.

Hay menos de $Q^2$ parejas ordenadas de clases potenciales de parámetros distintos. La esperanza de la suma de $Q^{-2} B(W_*)$ sobre ellas es $O(q^{-3}\log^{20}(2q))$. Pido a la vez que ninguna cifra sea constante en $\mathcal C\cap R_{t,b}^{(d)}$, para toda clase potencial y todo $d\in\mathbb F_q$. En la notación auxiliar $R_{t,b}^{(d)}$ se sustituye el coeficiente $r_{t,c}$ de (14) por $d$, incluso si $d$ no es el de la clase. Esto cubre las llegadas con acarreos en las que cambia la coordenada 1 de $b$. La dirección del espacio afín generado por esta intersección se proyecta sobre las once coordenadas de $U,W$ y, por tanto, su imagen módulo $H$ tiene dimensión al menos diez, omitiendo $W_2$. El mismo recuento en diez vectores da probabilidad de fallo $O(20qQ q^{-10})=o(1)$ por unión. Por Markov se fija una sola extensión con esta condición y con la suma de (18) en el orden de su cota de esperanza.

En cada patrón de acarreo, para parámetros distintos el encuentro trasladado es un espacio afín de la misma dirección $W_*$ y tamaño $q^4$. Al restringir al patrón se paga un error $\le Q^{-2}B(W_*)$ en la media del intervalo. Las proporciones de los patrones en todo el espacio suman uno. Así la suma de errores absolutos de (12) para esas parejas antes de reparar es $O(q^{-3}\log^{20}(2q))$.

Para parejas del mismo parámetro $t$, la suma de las masas de los encuentros sobre todos los $b,b'$ solo depende de la unión de las clases potenciales del bloque, puesto que son disjuntas. Esta unión no cambia al poner $r_{t,c}=0$ para todos los $c$ por la eliminación del radical en la segunda ecuación. Hago este cambio solo para la suma de masas en este párrafo. Para una traslación vectorial no nula $\delta=(\alpha,\beta,\gamma,\eta,\zeta)$, la primera ecuación impone $b'=b+\lambda$, $\lambda=\alpha+t\beta+t^2\gamma$. La segunda pide
$$
 \eta+t\zeta=B_t(\lambda,W)+B_t(b+\lambda,\gamma).
$$
Si $\lambda\notin\ker B_t$ la fracción de la clase de origen que sirve es $1/q$, por libertad de $W$. Si $\lambda\in\ker B_t$ y $\gamma\notin\ker B_t$, solo sirve una fracción $1/q$ de los posibles $b$. En ambos casos la suma de las masas sobre todos los $b,b'$ de ese parámetro es a lo sumo $q^{-2}$. Para que exceda este coste se necesitan a la vez $\gamma,\lambda\in\ker B_t$ y $\eta+t\zeta=0$. Si $\gamma\ne0$ esto ocurre para a lo sumo un $t$ por la distinción de los radicales. Si $\gamma=0$, que $\alpha+t\beta$ esté en el radical para dos parámetros distintos implica $\alpha,\beta\in\langle e_2,e_7\rangle$. Luego $\alpha=0$ por definición de $U_0$ y $\beta=0$ por los dos radicales. La última ecuación para dos parámetros daría $\eta=\zeta=0$, imposible. El parámetro excepcional cuesta a lo sumo $1/q$. Sumar los patrones y los correspondientes términos $Q^{-2}$ de referencia da $O(1/q)$ también para el error absoluto agregado.

Las modificaciones en §5.1 tienen suma de cambios absolutos por sitio $\le2$, media $O(1/q)$. Los grados totales de las activas iniciales y finales son $\le2+q1_{\mathcal C}$. Para dos sitios cualesquiera, la suma sobre parejas de las diferencias absolutas entre productos se mayora por los cambios en el primero multiplicados por el grado inicial del segundo más el grado final del primero por los cambios en el segundo. En media sobre una permutación, estos costes son $O(1/q)$ pues $q|\mathcal C|/N=1/q$. Así se mantiene la parte de parejas de (12). Para la parte de exceso, la contribución con los dos sitios en $\mathcal C$ es $O(q^2 q^{-3})$ por (15) y la división en patrones. Las demás usan $g\le1$ fuera de $\mathcal C$ y $Eg=O(1/q)$. Esto termina (12).

### 6.2. Saltos cortos con clase distinta

En $H$ cada recta $\lambda v_t$ en la coordenada $V$ admite un vector no nulo cuyas dos cifras con signo tienen módulo $O(\sqrt q)$. En efecto, reparto las $q$ parejas de cifras en $\lfloor\sqrt q\rfloor^2<q$ cajas de lado a lo sumo $\lceil q/\lfloor\sqrt q\rfloor\rceil$. Resto dos de una caja. Sean $d_0,d_1$ esas diferencias, con signo elegido para que $h_t=d_0+q d_1>0$. El entero es no nulo porque $|d_0|<q$ y el vector no es cero. Tomo el correspondiente escalar $\lambda_t$ en §4.3. Para $q$ grande los $h_t$ son distintos, incluso al incluir $2h_t$, pues no hay dos representaciones con las cifras de módulo $<q/2$ usadas aquí y los radicales son distintos. Además $2h_t=O(q^{3/2})=o(Q)$.

Para $t,c$ tomo el vector de $H$ con las cuatro coordenadas
$$
 \mu_{t,c}(-t,0,1,c/t).
$$
Elijo $\mu_{t,c}\ne0$ de modo que las tres cifras con posibilidad de ser no nulas tengan representantes de módulo $O(q^{2/3})$. Uso la misma prueba, con $\lfloor q^{1/3}\rfloor^3$ cajas. Con el signo apropiado el entero formado por las cifras es $0<k_{t,c}\ll q^{11/3}=o(Q)$. Los vectores determinan $t,c$ por sus proporciones, y la tercera cifra es no nula en lugar de la segunda. Así los $k_{t,c}$ y sus dobles son distintos entre sí y de los anteriores para $q$ grande. Fijo
$$
 r_{t,c}=-t\lambda_t/\mu_{t,c}
$$
en (14). El traslado vectorial de $k_{t,c}$ deja $U+tV+t^2W$ invariante y aumenta $\ell(W)$ en $\mu_{t,c}$. De ahí que también lleve $b$ a $b+t\lambda_t v_t$. En la segunda ecuación ambos lados aumentan en $\mu_{t,c} c$ porque $B_t(b,e_2)=b_1=c$. Además conserva la pertenencia a $\mathcal C$ en toda la clase. La expresión de $Y$ no cambia, pues $U_1=0$ y $e_2$ anula $\Psi$. La expresión de $Z$ aumenta en $\mu_{t,c}(V_1+tW_1)=\mu_{t,c} c/t$, exactamente el cambio de la coordenada $Z$. Todo ello vale con el doble de las cifras y los incrementos para la tercera opción.

Si al sumar $j d_0,j d_1$, $j=1,2$, ambas cifras permanecen en $[0,q)$, sumar $j h_t$ en los enteros es exactamente la traslación vectorial que envía $R_{e,0}$ a $R_{e,j}$. No hay salida del intervalo en este caso. Las excepciones en $R_{e,0}$ están en tiras de anchura $O(\sqrt q)$ de las cifras bajas. Cada cifra es uniforme en la clase afín por §6.1. También en $\mathcal C\cap R_{t,b}^{(d)}$ toda cifra toma cada valor en proporción a lo sumo $2/q$. Al sustituir $U,W$ libres, la cifra es un polinomio no constante de grado total a lo sumo dos. Una ecuación no nula de grado $d$ en $l$ variables tiene a lo sumo $d q^{l-1}$ ceros por inducción, separando el coeficiente principal en la última variable y contando aparte sus ceros. Por tanto las tiras cuestan $O(q^{-1/2})$ en ambas proporciones. Con la reparación de una fracción $O(1/q)$ de cada clase, la diferencia simétrica entre clase trasladada recortada y alternativa tiene tamaño $O(q^{-1/2}N/Q)$.

Para las puntuaciones hace falta más que esta diferencia simétrica, pues en $\mathcal C$ el exceso puede ser grande. En $\mathcal C\cap R_{e,j}$ el grado de las propias de $S$ suma exactamente $q^4$ por cada propia de $S$ de otro parámetro, por (14). Todas las intersecciones de parámetros distintos están en $\mathcal C$. Para $j=1,2$ las propias del mismo parámetro dan cero. El coste de restar la unión en esa intersección es a lo sumo $q^{11}$. Por tanto
$$
 Q E 1_{\mathcal C\cap R_{e,j}} f_S=1+O(1/q),
$$
con constante según el mínimo de $s_S$, ya que un bloque de parámetro tiene masa $m/q^2$. En la llegada a $\mathcal C$, las posiciones de $R_{e,j}$ que no tienen preimagen por la traslación sin acarreos se cuentan en tiras de anchura $O(\sqrt q)$ al restar las dos cifras. Cuestan $O(q^{-1/2})$ en la puntuación por $f_S\ll q$ y la cota de tiras en $\mathcal C$.

Hay que contar también los borrados de §5.1. Para que no alteren este último argumento elijo, en cada propia del subgrupo $(t,c)$, los borrados **fuera** de las preimágenes de $\mathcal C$ bajo $h_t$, $2h_t$, $k_{t,c}$ y $2k_{t,c}$. Es posible porque para cada patrón de acarreo la llegada desde una clase inicial satisface la primera ecuación de (14) con el coeficiente $d=r_{t,c}$ de origen y el nuevo término $b'=b+\alpha+t\beta+t^2\gamma-d\ell(\gamma)v_t$ para el vector del patrón. Solo $q^{11}$ sitios de $\mathcal C$ satisfacen esa primera ecuación y forman $\mathcal C\cap R_{t,b'}^{(d)}$. Hay a lo sumo $2^{20}$ patrones por salto. Así quedan $q^{12}-O(q^{11})$ sitios simples disponibles. Se mantienen los recuentos de §5.

Las llegadas a $\mathcal C$ por algún acarreo o préstamo provienen de las mismas tiras de origen. En cada patrón la cifra de llegada difiere de la de partida en una constante modular. Por tanto sigue en una unión de intervalos de longitud total $O(\sqrt q)$, y la primera ecuación trasladada fija $b'$. El recuento de tiras en $\mathcal C\cap R_{t,b'}^{(d)}$ da otra vez coste $O(q^{-1/2})$. Los añadidos se eligieron sin llegada a $\mathcal C$. Fuera de $\mathcal C$, $f_S=O(1)$ y se anula salvo en sitios múltiples. La alternativa solo tiene $O(q^{11})$ sitios múltiples fuera de $\mathcal C$. Usar la diferencia simétrica ya demostrada cuesta $O(q^{-1/2})$ en la puntuación exterior. Queda la primera igualdad de (13).

Finalmente, una partida en $\mathcal C$ y llegada en $\mathcal C$ sin acarreos exige $W_1=0$ por el término $\Phi(j\lambda_t v_t,W)$ en la ecuación de $Z$, pues $\Phi(v_t,W)=-W_1/t$. En $\mathcal C\cap R_{e,0}$ esto deja $q^{10}$ sitios. Cuestan $O(1/q)$ en la puntuación. Las llegadas con acarreos y las exteriores ya están pagadas, y los añadidos no llegan al núcleo. Esto prueba la segunda igualdad de (13). Así el fallo de la transferencia sin truncar persiste con dos opciones realmente distintas. Los sitios simples que faltan al truncar llevan en este modelo una masa como la del término adicional de (8).

Para $k_{t,c}$ y su doble la misma prueba de los acarreos en cuatro cifras cuesta $O(q^{-1/3})$ en lugar de $O(q^{-1/2})$, por la anchura $O(q^{2/3})$ de las tiras. Ahora la preimagen sin acarreos de cada llegada en $\mathcal C\cap R_{e,j}$ está en $\mathcal C\cap R_{e,0}$. Así las dos puntuaciones valen $1+O(q^{-1/3})$. Por (16) el cociente de los excesos en esos saltos tiende a uno uniformemente sobre los sitios del núcleo que evitan las tiras. La masa de parejas cuyo primer primo es una fila dada del modelo y cuya partida se pierde en las tiras se acota usando $O(q^{11-1/3})$ sitios por fila y grado $O(q)$. Sumando y dividiendo por $N$ cuesta $O(q^{-1/3})$. Fuera de $\mathcal C$ las parejas cuestan $O(1/q)$. Por tanto la probabilidad análoga a la de (7) para $c=1/2$ tiende a uno cuando se usa $k_{t,c}$ en cada fila. Aquí cada grupo tiene masa $m/q^3\to0$ y $Kw^2$ tiene límite positivo.

Para comprobar también la comparación con (11c), numero en cada fila las tres activas con $0,h_t,2h_t$ módulo $Q$ y reparto el resto de los índices arbitrariamente. Son índices distintos y centrados los dos últimos para $q$ grande. El repertorio común $\{h_t,2h_t:t\ne0\}$ cumple $|H|w^2=o(1)$. Por la cuenta en $\mathcal C$ y los precios de §5.2, las dos puntuaciones de clase, tanto las de §3.4 como las de §3.5, tienden a uno uniformemente. Además $Q E X_e f=(M-1)/M$ por las parejas exactas. Salvo las tiras ya acotadas, los $q^{11}$ sitios de $\mathcal C\cap R_{e,0}$ tienen $f(x),f(x+k_{t,c})=q+O(\sqrt{q\log q})$ por (16). Con $Q/N=q^{-12}$, esto prueba
$$
 Q E X_e(x)\min(f(x),f(x+k_{t,c}))=1+o(1)
$$
uniformemente por fila. Como todas las puntuaciones de conservación con $L=1$ son a lo sumo $(M-1)/M$ y las de clase a lo sumo uno, se obtiene exactamente el límite tres en la suma de las tres mayores. El entero $k_{t,c}$ da una entrada de conservación, sin identificar su índice con $h_t$ módulo $Q$.

En suma, una vía que busque usar ambas representaciones de una misma alternativa tropieza en las clases reales con (11a). El ejemplo tiene igual destino a error despreciable con dos desplazamientos de tamaño incluso $o(Q)$ y órdenes de crecimiento diferentes para los repertorios.

## 7. Relevo, procedencia y controles

**Objeto y límite.** B-257 pregunta si escoger un giro por fila obliga a una colisión o un coste positivo. (1a) amplía el repertorio con un recorte del cociente de grados. (11b)–(11c) imponen un presupuesto conjunto de primer orden, también para las consultas de B-225. (11d) limita cuándo otro primo del mismo sitio puede heredar el salto. En ningún paso he forzado una segunda clase barata en una proporción dada, una cota uniforme positiva de $w$ ni una contradicción en $1/e$. Los §§4–6 separan los recuentos enunciados de la identificación modular de las clases bajo traslación. En particular (12) no tiene la precisión por pareja del resto chino ni la precisión agregada de [B-211 (22)](../ecos_traslados/informe.md). El modelo no satisface todas las hipótesis aritméticas de (1) ni constituye una cobertura de primos.

**Primer ensayo siguiente.** En (11d) tomar $K\asymp w^{-3/2}$ y $t_h=O(1/K)$. Separar las llegadas con $D(x+h)>R/w$ y estudiar el peso de las restantes en que, para **todo** $q\ne p$ incidente en $x$, el desplazamiento tiene puntuación $q E X_{q,b_q+h} f<\gamma$. El primer test es decidir si esa parte de $\sum_h\sum_{p\in J_h}Y_p(h)/p$ puede seguir siendo positiva al bajar $\gamma$, manteniendo fijo $R$. Un caso adversario a probar es un origen de grado dos, con el segundo primo distinto en cada llegada y el destino de grado comparable a $1/w$. Forzar que el compañero tenga también una clase de puntuación fija en una fracción positiva permitiría aplicar (11d). El caso de las llegadas desde sitios simples de (8) seguiría separado.

**Cobertura de lectura.** Consulté AGENTS, autoresearch, el procedimiento, el estado, el obstáculo, la ficha, los relevos, el diario y los intentos relacionados. Las primeras nueve huellas de abajo son las fuentes de la ficha. Para el argumento usé los recuentos y la comparación de B-211 §§1–2 y 5.1, contrastando su §7, las consultas y los modelos de B-225, y las filas de B-70. Reconstruí directamente la parte utilizada de B-196 (1), la de máscaras de ronda 7 y la de máximos de intervalos de lectura_global §§3.3–4.2. La lectura de los otros informes y dictámenes fue parcial, en particular las pruebas de B-196, B-227 y B-237. No utilizo como premisas las estimaciones más profundas de energía o flujo.

Sin remoto. Al cotejar la referencia local en `c8e7ca262dd15d0ca84796ab6048cb68de97f4b6`, versiones 85/13/148, la ficha seguía idéntica a la de la base y la reserva a la de la copia. Las incorporaciones de las versiones 83–85 sobre la franja móvil y B-253 no modificaban los insumos usados aquí. Verifiqué las huellas previas en la base, la copia y esa referencia. La última corresponde al programa de esta entrega.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
95428c349f998ff13d1f2e394fcaa23d93d84d6642956f36428a6ff0746ae80b  research/packets/ecos_traslados/informe.md
f257fe51dc0af9a703b07baf494dadfb9a9f64c5e0998f709c16f42d2b8a2fb9  research/packets/ecos_traslados/alcance.md
2cadf180bdd1454df0d553ad53272a25da9c425c615f77c4dc451307f1423e1d  research/reviews/listas_globales/alcance.md
9868ffa1616dc16d3aa8cea481093034b581424bf950cadd55333b01d836b546  research/reviews/lectura_global/nota.md
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
81f88d9f3ecb75ee5fd60da7047aaafaa6c637a003a2defdd277507812778ed6  research/packets/energia_espectral/alcance.md
5a65e2dcc6319c0740b1c63fadc8c8caebfdaf98e036789f4df42b07092a4ab9  research/packets/flujo_real/alcance.md
12346e5260387088df7ed29e3b73d537ba72cdc518884dd2d5feeb0df98a9e0e  research/packets/armonicosp/informe.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
623f6812a9ab44a94f4464a2af588e11b96f73b82b2d45d0e6b5cf799b6f954b  research/reviews/lectura_global/informe.md
4be206a78d3ab46da2f6fc4ae6f3bc835c607439a503e03b5cb7fd829fd2a190  concentracion/ronda7/saltos.md
1464685e334be69ed2d314d1f1b7d997f2a1953c8a0b5af1993bde523510e5b5  research/packets/ecos_traslados/verificar.py
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
17c3c3ffebe5fca6f0e2c69cda0b0ee3992998f5408e17a2232b6ed14e98b600  research/reviews/lectura_global/control.py
e6529cc01d0a38c8b6fe31b723e2d9088fbe476e2254fbca32aa1f78d9ae33d5  research/reviews/listas_globales/contraste.py
8718ebd3c274d6fe11c5b2674e7617f910a1b9b9ad943b36aba97cf618504419  research/packets/giros_comunes/verificar.py
~~~

**Reproducción.** Python 3.12.14, desde la raíz de la copia. Ejecuté los cuatro modos de cada programa y comparé sus salidas y códigos.

~~~sh
dir=research/packets/giros_comunes
for f in "$dir"/verificar.py research/packets/ecos_traslados/verificar.py research/packets/choque_entre_bandas/verificar.py research/reviews/lectura_global/control.py research/reviews/listas_globales/contraste.py
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$dir"/verificar.py
python3 -B tools/verification/packet_gate.py check --packet-dir "$dir" --allow-no-receipt --strict-warnings
git diff --check
git diff --no-index --check /dev/null "$dir"/informe.md
git diff --no-index --check /dev/null "$dir"/verificar.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

En los cinco programas coincidieron sin y con `-O` los resultados normales, con código 0 y `CONTROL_OK`, y las falsaciones, con código 10 y `VIOLATION:`. Se reprodujeron los fallos de la diagonal cíclica, los factores del cambio de variable, la diagonal de N6 y el redondeo de la media superior en los cuatro controles previos. En el [programa propio](verificar.py) las salidas fueron

~~~text
CONTROL_OK enteros (231, 1485, 89, 789) afines (18064, 480, 15) máscaras (207, 126) opciones (84, 5, 4, 420) consultas (22650, 168) rangos [(1, 0), (6, 4), (15, 20)] traslados (24984, 23184) cifras (484, 362262) modelos [(54, 36, 729, 0), (300, 200, 33750, 10800)] orientaciones {'1/3': 72, '1/4': 8}
VIOLATION: rango de la restricción de traslaciones (15) 3 16 esperado 18
~~~

* Las 231 configuraciones de filas verdaderas incluyen 89 términos de borde no nulos. Se comprueban 1 485 recortes y 18 064 incidencias en capas afines. En 15 selecciones hay máximos con los dos signos. Se contrasta el cálculo de las máscaras con colisiones en 126 casos.
* En las 84 pruebas de opciones hay cinco entradas duplicadas. Tomando solo las parejas repetidas, en cuatro perfiles se perdería masa sin la corrección por duplicados. Se prueban las dos desigualdades de las 420 ventanas, la cifra de (11c) con fracciones y el resto de la serie, y 22 650 identidades de intervalos de §3.5. Son contrastes finitos, varios fuera de las bandas asintóticas. No se computa un tamaño inicial para (11d).
* En dimensión veinte se comprueban rangos para parámetros de muestra y 24 984 dobles traslados, de los que 23 184 distinguen la conservación del núcleo. El mutante suprime $\Psi$ y pierde dos dimensiones en (15). Los ensayos de cifras usan primos de 17 a 97. Las miniaturas usan dimensión ocho y tres componentes sin la reetiquetación, con la tabla de diferencias vectoriales completa para $q=3$ y 10 800 reparaciones para $q=5$. La prueba de orientaciones es una miniatura del cálculo de probabilidad por carácter. No agotan la coloración inactiva, la elección probabilística ni los límites de los §§4–6.

Los dos controles estáticos pasaron sin advertencias. No generé recibo ni manifiesto. `git diff --check` no dio errores y los contrastes contra el archivo vacío devolvieron 1 por diferencia, sin diagnósticos de espacios. El control público de la copia dio 2 412 archivos, 482 módulos, 247 lemas y objetivos, 116 investigaciones y 13 reservas. Quedan separadas la prueba escrita de autor y las comprobaciones finitas. No se ha realizado revisión independiente de esta entrega ni formalización en Lean.
