# B-300 · La tercera visita, las repeticiones y el sitio de llegada

Codex, producción `tercera_visita`, lote 176, 27 de diciembre de 2026 UTC. Base `0df48ba3420f389b6a23cece653aead23628aca6`, copia `c42c9d81058d5f0e6bc9c9ddde45c19b5deaef8a` de `r20/tercera_visita`, versiones **111/13/226**. Reserva `cb02c6fc4d5586797c733a0eb3fec54c8801644cb193d1cfb3f60ecfc4009c5c`. Prueba escrita de autor.

**Pregunta.** En una misma opción alta de [B-293 §3.1](../dobles_reales/informe.md), ¿obliga la tercera expansión desde los dobles exactos a ocupar una proporción fija de la fila? Empecé contando hacia atrás desde la última etiqueta, con una sola clase por primo. El ensayo puede fallar tanto por muchos caminos de un mismo origen como por la coincidencia entre orígenes diferentes. Fijé como criterio obtener el margen, eliminar una de las hipótesis necesarias para probarlo o comprobar dónde falla el argumento de expansión.

**Resultados.**

* Con la **palabra y la cuota originales** controlo el segundo factorial de las contribuciones de **visitas distintas** a una misma etiqueta final, en (8)–(10). El pago de cada visita a cada etiqueta se limita a uno. La cota es constante en masa recíproca, simultánea en las opciones y válida después de las prohibiciones. Así, si la masa de etiquetas alcanzadas tiende a cero, casi todo el transporte normalizado se pierde en el recorte de **una sola visita**. En (11) identifico los caminos que causan ese recorte. (11b) controla también el número entero de visitas hasta una bifurcación de $n^{0.0205-o(1)}$ elecciones en cada uno de los dos sitios intermedios. Una cota uniforme de 17 para el número bruto de visitas por etiqueta en esta etapa no es una premisa.
* En las consultas propias de la palabra original, y en **todas las opciones ajenas** con una palabra más larga de $n^{0.373+o(1)}$ primos en la banda completa, la tercera expansión alcanza etiquetas de masa $s_S-o(1)$. Basta el primer salto exacto $y=x+qp$. Las progresiones usadas hasta la segunda etapa suman $o(\rho^{10}K_q)$ en longitud. Puedo conservar **un solo prefijo por etiqueta final**, y en cada llegada hacer que los prefijos sean disjuntos en todos los sitios anteriores y en las tres etiquetas bajas. En la consulta ajena también son disjuntas las parejas de la palabra. Se mantienen $(s_S-o(1))K_q$ llegadas con multiplicidad. La prueba usa el grado de los sitios por los que se entra en cada última progresión. El parámetro de muestreo cambia expresamente en la versión ajena.
* Al comparar **consultas diferentes** en §6.1 con $\beta=0.0965$, la misma llegada $t$ obliga a una tabla casi completa entre las consultas por $t$ y las etiquetas bajas de $t$, con todos los demás primos distintos. Se fuerza el reúso por muchos $q$ de la misma terna $(t,r,s')$ de llegada y dos etiquetas finales. Esta estructura debe darse sobre una masa positiva de incidencias.
* Por tanto, en la hipótesis de las listas reales habría acumulación aun con todas esas separaciones. En (21) falta descartar una suma de **parejas de caminos disjuntos** hasta su llegada, con un prefijo común a las llegadas de cada etiqueta. Se da la escala del ahorro suficiente. En §7 construyo además progresiones en el intervalo entero que separan las dos causas de repetición y superan 17 por una potencia. El ejemplo usa menos primos bajos para la cota de ocupación.

No he obtenido una pérdida de proporción fija ni una mejora de $1/e$.

## 1. Datos y dependencia de B-293

Todos los exponentes decimales son exactos. Trabajo en $I=[1,n]\cap\mathbb Z$, con media $\mathbb E$ y $\ell=\log n$. Uso todos los primos de las bandas
$$
 S=(n^{0.368},n^{0.369}],\qquad P=(n^{0.4992},n^{0.4998}],
 \qquad Q=(n^{a},n^{b}],\quad a=0.501,\ b=0.502.
$$
Para una familia $C$ escribo $s_C=\sum_{p\in C}1/p$, $D_C$ para el grado de una clase por primo, $U_C=1_{D_C>0}$ y $w_C=\mathbb E(D_C-U_C)$. Abrevio $s=s_Q$, $D=D_S$, $S_x=\{p\in S:x\in C_p\}$, con $C_p$ la clase de $p$ en $I$. Para $q\in Q$, $1\le z\le q$ (cero representado por $q$), pongo $X_{qz}=I\cap(z+q\mathbb Z)$, $K_q=n/q$ y $T_qf(z)=K_q^{-1}\sum_{x\in X_{qz}} f(x)$.

Fijadas las clases de $P,S$, sea $\rho\to0$, $\rho\ge\ell^{-1/100}$. Se forman **antes de borrar**
$$
 \mathcal A_q=\{z:T_qU_P(z)\le\rho\},\qquad
 \mathcal B_q=\{z\in\mathcal A_q:T_qU_S(z)\le\rho^{10}\},
 \qquad G=\{q:\mathcal B_q\ne\varnothing\}.
 \tag{1}
$$
La hipótesis es $s_G=s-o(1)$. Vale también la variante de B-293 con ambas listas iguales a $\{z:T_qU_S(z)\le\rho^{10}\}$, recalculando los datos. No supongo pérdida pequeña para los resultados de §§2–6. Pongo $M(x)=\sum_{q\in Q}1_{\{x\bmod q\in\mathcal A_q\}}$. Se admiten $H\subset I$ con $|H|\le n^{0.880}$, $E_{qz}\subset X_{qz}$ con $|E_{qz}|\le n^{-0.061}K_q$, e $I_{qz}=1_{X_{qz}\setminus E_{qz}}$.

Uso $J=G$ o el prefijo creciente de $G$ hasta masa $\sigma=\sqrt{\rho s}$, $\tau=s_J$. Pongo
$$
 \alpha=n^{-\beta},\quad \gamma=\alpha\sigma,\quad
 v=\lfloor n\gamma^2/2\rfloor,\quad
 L=n^{0.064},\quad \Delta=n^{0.0576},\quad
 c_*=\frac{s_S}{8\rho^{10}},\quad \omega=\mathbb E D1_{\{D\ge c_*\}} .
$$
En §§2–3 se usa $\beta=0.249$ de B-293. En §§4–6 se precisa el resultado también para $\beta=0.129$ y en §6.1 se comprueban los cambios para $\beta=0.0965$. En todos los casos
$$
 u=1+\sum_{q\in G}|\mathcal B_q|/q,\quad
 \Lambda=u\ell^{1/4},\quad J'=\{q\in J:|\mathcal B_q|\le\Lambda\},
 \quad t_0=\lfloor n^{0.498}\ell^{1/2}/u\rfloor .
$$
Para $d_0\ge1,h_0>0$ fijos se permite una lista $\mathcal L$ de hasta $t_0$ polinomios primitivos irreducibles enteros de grados entre 1 y $d_0$, altura $\le n^{h_0}$, salvo signo, elegida después de la palabra y de sus sitios. Se prohíbe un par de primos si su producto divide algún $f(x)$ de la lista en el sitio de encuentro $x$.

### 1.1. Premisa de autor y comprobación de sus escalas

Uso como premisa escrita [B-293 §§1–2.6 y §3.1](../dobles_reales/informe.md), con la huella de §8. Está pendiente de revisión independiente. Detallo los datos intermedios que utilizo para que se distinga qué se modifica. En las referencias **B-293 (j)** la numeración es la del antecedente. Los $o(1)$ se toman para $n\to\infty$ con los parámetros fijos de altura y grado, uniformemente en clases y elecciones dentro del orden indicado. La masa de una banda $(n^u,n^v]$ para $0<u<v$ fijos es $\log(v/u)+O(1/\ell)$ por la suma parcial de B-293 §1.

Por conteo en progresiones, $T_qD(z)=s_S+O(n^{-0.129})$ y $\mathbb E D(D-1)=s_S^2+o(1)$ por el resto chino. En particular $0<\omega\ll\rho^{10}$, pues $D<c_*$ aporta a cualquier opción a lo sumo $s_SK_q/8$ y en el resto se usa el segundo factorial. Por B-293 §2.2 la criba aditiva con separación $n^{-2b}$ da $u\ll n^{0.004}$ y $\mathbb E M^2\ll n^{0.008}$. Para el grado $Y$ de cualquier selección de una clase por primo alto se tiene $\mathbb E Y^2\ll n^{0.004}$ por $qr>n$ para altos distintos. La cota truncada de [B-253 (1)](../copias_filas/informe.md), con [su alcance](../copias_filas/alcance.md), se aplica en cada tramo diádico de $S$ pues $n<R_0^3$ para su extremo inferior $R_0$. Con $\lceil n/R_0^2\rceil\ge n^{0.262}$ da el exponente $1/2+3(0.369)/2=1.0535$ para la suma truncada del tramo. Al sumar en $O(\ell)$ tramos se recupera B-293 (8), con coste $n^{o(1)}$. La cola en $\mathbb E DY$ se paga por Cauchy con exponente $(0.0535-0.0576+0.004)/2<0$. En $H\cup\{M>L\}$ el grado recortado se paga por Hölder con exponente $(2\cdot0.0535+3\cdot0.004-0.120)/6<0$. Estos cálculos permiten tomar una opción maximizante por primo.

Sea $1\ll R\le\rho^{-1/5}$ con $R\to\infty$ y $c=\rho^{-10}/R$. Las leyes $\pi_{qz}$ de B-293 (3), una por primo, y los precios $C_q\ge1$ se fijan antes de $H,E$. Se admiten las dos elecciones de $\epsilon$ de esa fórmula, con $\sum_{q\in J} C_q/q\ll\tau/\epsilon$. Las dos elecciones son $\epsilon=1/2$ y $\epsilon=R^{-1/4}$, con $\pi_{qz}\ge(1-\epsilon)/|\mathcal B_q|$. Si $w_S=o(\rho^{10})$ se puede tomar además $w_SR^2=o(\rho^{10})$ como en B-293. En la transferencia basta $\epsilon=1/2$. Escribo
$$
 Z_1=\sum_{q\in J',z\in\mathcal B_q}\pi_{qz}I_{qz},\qquad
 N=\sum_{q\in J',z\in\mathcal B_q}1_{X_{qz}} .
$$
Para cada borrado, B-293 (14)–(17) da un conjunto $V_1\subset I\setminus H$, donde $M\le L$, $c\le D\le\Delta$, $Z_1\ge\tau D/(s_SR)$, y en cada buena consulta un conjunto
$$
 \mathcal I^0=\mathcal I_{qz}\subset V_1\cap\{I_{qz}=1\},
 \qquad \sum_{\mathcal I^0}D=(s_S+o(1))K_q .                 \tag{2}
$$
«Buena» se exige para **toda** opción salvo primos de masa $o(\tau)$, antes del sorteo. Se incluye $q\in J'$, $C_q\le R$ y $q\le n^b/\ell^3$ como en B-293 §2.5. La masa de los últimos primos omitidos es $O(\log\ell/\ell)=o(\tau)$. La prueba de (2) usa la ley obtenida por punto fijo para acotar $\mathbb E F_\pi Y/Z^0$ de B-293 (12) incluso si las opciones que definen $Y$ tienen peso pequeño. El corte adicional de B-293 (17) protege los pares con la consulta.

Dentro de $X=X_{qz}$ escribo $K=K_q$,
$$
 A_p=X\cap C_p,\quad l_p=|A_p|=K/p+O(1),\qquad
 l_-=\min_{p\in S} l_p\ge n^{0.129}\ell^3-1,\qquad
 l_+=\max_{p\in S}l_p\le n^{0.131}+1 .                      \tag{3}
$$
Para $p\ne r$ se tiene $|A_p\cap A_r|\le1$ por $qpr>n$. Si $x\in A_p$, entonces $A_p=I\cap(x+pq\mathbb Z)$. Son todas las progresiones aritméticas reales de la consulta.

Recuerdo la poda de §3.1 extendida a tres pasos. Para $j=1,2,3$ son buenas de nivel $j$ las etiquetas $p$ con $1-o(1)$ de $A_p$ en $\mathcal I^{j-1}$. Se toma $\mathcal I^j\subset\mathcal I^{j-1}$ conservando los sitios con $1-o(1)$ de sus etiquetas buenas de ese nivel. En efecto, el número de incidencias perdidas en $\mathcal I^0$ es $o(K)$ por (2). Si es $\le eK$ en el nivel precedente, se admite una fracción mala $\sqrt e+1/\ell$ en cada progresión. Las etiquetas que fallan cuestan en total $\le\sqrt eK$ incidencias por (3) y la propia definición con $l_p$. Usando después $e^{1/4}+1/\ell$ en cada sitio se pierden a lo sumo $e^{1/4}K$ más. Queda (2) en los tres niveles con errores uniformes. En B-293 (20) se puede usar $\mathcal I^3$ porque $1-1/8-1/4>1/2$ deja margen para esa pérdida.

### 1.2. Palabra, cuota y orden de las elecciones

Se sortean independientemente una clase $y_r$ de ley $\pi$ por primo $r\in J$ y su inclusión en $T$ con probabilidad $\theta=(1+o(1))\gamma/\tau$ de B-293 §2.5. Hay un conjunto $V_T$ con
$$
 |T|\sim\gamma |J|/\tau,\quad s_T\sim\gamma,\quad |V_T|=v,
 \qquad \sum_{r\in T} I_{r y_r}(x)=2\quad(x\in V_T).
 \tag{4}
$$
Todo sitio de $V_T$ está en $V_1$ y los dos primos están en $J'$. Para $q\notin T$ una visita admisible en la opción $z$ es un $x\in V_T\cap\mathcal I^3$ donde se admiten los tres pares de la terna del consultado y los dos compañeros. En la cuota se pide además $D(x)\ge c_*$. La cuota es
$$
 h_*=\left\lceil\frac{s_Sv}{2048\,\omega q C_q^2}\right\rceil .
 \tag{5}
$$
La palabra y $V_T$ preceden a **toda** lista $\mathcal L$. Para cada lista, salvo primos de masa $o(\tau)$, se puede escoger la cuota en cada opción. En §4 justifico que la ampliación de las reservas que usaré conserva (4)–(5) en ambos tamaños. La selección de los recorridos puede depender de la consulta, la opción y la lista. Las afirmaciones de existencia conjunta siguientes valen con probabilidad $1-o(1)$ para cada borrado prescrito antes del sorteo.

## 2. El segundo factorial de las etiquetas en la palabra corta

Tomo $\beta=0.249$ y $q\notin T$. En una buena consulta, para $x\in\mathcal I^3$ y un $p\in S_x$ bueno de nivel 3, defino $f_{xpr}$ por el siguiente transporte.

1. Desde $x$ se recorre $A_p\setminus\{x\}$ uniformemente. Se exige $y\in\mathcal I^2$.
2. En $y$ se elige uniformemente $p'\in S_y\setminus\{p\}$, se exige que sea bueno de nivel 2 y se recorre $A_{p'}\setminus\{y\}$ uniformemente hasta $z'\in\mathcal I^1$.
3. En $z'$ se elige uniformemente $r\in S_{z'}\setminus\{p'\}$ y se exige que sea bueno de nivel 1. Se asigna a $r$ la masa recibida $f_{xpr}$. La tercera progresión puede entonces recorrerse en todos los sitios $t\in A_r\cap\mathcal I^0$ distintos de $x,y,z'$.

Un fallo elimina masa, sin renormalizar. Se tiene $z'\ne x$ y $r\ne p$ ya que $A_p$ y $A_{p'}$ solo comparten $y$. Los tres pasos dan
$$
 t-x=q(i p+j p'+k r),\qquad i,j,k\in\mathbb Z\setminus\{0\}.     \tag{6}
$$
La poda asegura $\sum_r f_{xpr}=1-o(1)$ uniformemente. Sea $f_{xr}$ la media en los $p$ buenos de $x$ (cero fuera de $\mathcal I^3$). La conservación que interesa es
$$
 \sum_x D(x)f_{xr}\le (1+o(1))l_r .                             \tag{7}
$$
En efecto, al dar a cada par $(x,p)$ peso uno, el transporte uniforme sin volver a $x$ en $A_p$ tiene suma entrante uno por cada $(y,p)$. La sustitución de $p$ por $p'\ne p$ en $S_y$ tiene la misma propiedad por cada $(y,p')$. Lo mismo ocurre en $A_{p'}$ y $S_{z'}$. La poda solo disminuye los totales. Sustituir en el origen el grado bueno por $D(x)$ cuesta el factor $1+o(1)$. Esta es una conservación por **incidencia**, sin presuponer grados comparables en sitios vecinos.

**Teorema de las visitas distintas.** Se puede escoger la cuota (5), con exactamente una etiqueta inicial $p_x$ buena de nivel 3 por visita, de modo que, con $B$ el conjunto de las visitas elegidas y
$$
 \lambda=\frac{\theta^2\tau^2}{8\omega},\qquad
 b_{xr}=\frac{f_{x p_x r}}{\lambda l_r},\qquad b'_{xr}=\min(1,b_{xr}),
$$
se cumpla
$$
 \boxed{\quad \sum_{r\in S}\frac1r
      \sum_{\substack{x,x'\in B\\x\ne x'}} b'_{xr} b'_{x'r}\ll 1.\quad}    \tag{8}
$$
Con la misma cuota se consigue (8) sustituyendo $f_{x p_x r}$ por $f_{xr}$. No hay factor $u$ a la derecha. Se conservan las propiedades 1 y 2 y el tope de 17 visitas de la **segunda** aplicación de B-293 §3.1. En efecto, sus pruebas de umbrales se hacen sobre todos los dobles candidatos antes de seleccionar $V_T$ y la cuota, y la nueva poda solo quita candidatos.

### 2.1. Exposición de los dobles y cota simultánea

En el cálculo de B-293 (18)–(21) denoto por $\bar a$ la suma de reservas que se utiliza en la moneda inferior, y
$$
 a_0=\tfrac14\,1_{\{D\ge c_*\}}\min(1,\tau^2D/(\omega Z_1^2)).
$$
Tanto la reserva original como la del §4 satisfacen $\bar a\ge a_0$. Para examinar una consulta quito del sorteo la etiqueta $q$. Sea $U_x$ el peso $a_0/\bar a$ si pasa la moneda inferior de probabilidad $(1-12\delta)\bar a$, con $\delta=o(1)$ de B-293 §2.5, y si hay al menos dos compañeros de $J'\setminus\{q\}$ en $x$. Pongo cero fuera de $\mathcal I^3$ o si el denominador es cero. Se obtiene
$$
 0\le U_x\le1,\qquad
 \mathbb E_{\rm azar} U_x\le a_0\theta^2 Z_1^2/2\le\lambda D(x).
 \tag{9}
$$
No exijo aquí que el grado sea exactamente dos. El pago efectivo $W_x$ de la cuota, después de quitar terceros y pares prohibidos, está entre cero y $U_x$.

Los $U_x$ de una misma consulta tienen asociación negativa. Cada etiqueta ajena puede acertar en un solo sitio de $X$ por $qr>n$. Dos funciones crecientes de grupos disjuntos de sus indicadores tienen covarianza no positiva, pues restar sus valores en cero deja dos funciones no negativas de producto nulo. La propiedad se conserva por producto independiente, condicionando primero en un factor y usando que las medias condicionales siguen siendo crecientes en el otro. Se añaden las monedas de sitio y se componen las funciones crecientes de bloques disjuntos. El argumento requiere el umbral «al menos».

Fijo $a_{xr}=\min(1,f_{xr}/(\lambda l_r))$ y $w_r=1/r$. Resultan
$$
 \sum_x\mathbb E_{\rm azar}U_x\, a_{xr}\le 1+o(1),\qquad
 \sum_r w_r a_{xr}\le \frac{2}{\lambda K}
$$
por (3), (7) y (9). Para el polinomio no negativo
$$
 F=\sum_r w_r\sum_{x\ne x'} U_x a_{xr} U_{x'}a_{x'r}
$$
el momento entero de orden $m=\lceil 10\ell\rceil$ es a lo sumo el de variables independientes con las mismas marginales. Se expande $F^m$ y se aplica la asociación negativa a las potencias de las variables de **sitios distintos**. Voy a probar $\|F\|_m\ll1$ para las independientes.

Para independientes $0\le X_i\le A$ de media total $\mu$, la cota
$\mathbb E_{\rm azar}\exp(\sum X_i/A)\le \exp((e-1)\mu/A)$
por convexidad da $\|\sum X_i\|_m\ll\mu+m A$. Basta integrar la cola a partir de $(e-1)\mu$, que cuesta a lo sumo $m! A^m$ en el momento del exceso. El caso $A=0$ es inmediato. Coloreo cada sitio, independientemente, rojo o azul con igual probabilidad. El valor de $F$ es cuatro veces el promedio sobre las particiones de la suma con $x$ rojo y $x'$ azul. Por convexidad basta una cota uniforme para cada partición fija. Sea $R_r=\sum_{x\ {\rm rojo}} U_x a_{xr}$. Las cotas anteriores dan
$$
 \|\max_r R_r\|_m\ll |S|^{1/m}(1+m)\ll m,\qquad
 \left\|\sum_r w_r R_r\right\|_m\ll 1+\frac m{\lambda K}.
$$
En la segunda se agrupa por sitio rojo. Condicionando en los rojos, la suma cruzada es una suma de independientes azules con media $\le(1+o(1))\sum_r w_r R_r$ y cada sumando a lo sumo $2\max_r R_r/(\lambda K)$. Luego su norma de orden $m$, ya sin condicionar, es $O(1+m^2/(\lambda K))=O(1)$ porque $\lambda K\gg\ell^3$ al quitar el extremo superior de $Q$. Así $\Pr(F>C)\le 2^{-m}$ para una constante fija grande. Esto permite la unión sobre todas las opciones de todos los primos, incluso antes de conocer $\mathcal L$.

### 2.2. Cuota entera y una etiqueta inicial

En las consultas que sobreviven a la lista, $\sum W_x\ge h_*$. En detalle, antes de las prohibiciones pequeñas se alcanza el doble del argumento del techo de (5), por B-293 (21) con la poda de (2). El coste agregado de B-293 (22) es de orden menor que la suma de las cotas inferiores con $C_q$ cambiado por $R$. Podemos por Markov perder a lo sumo un cuarto de (21) salvo masa $o(\tau)$, y el argumento del techo tiende a infinito. Tomo probabilidades $t_x=h_*W_x/\sum W_x\le W_x$. Hay un sorteo de exactamente $h_*$ sitios distintos con esas marginales e inclusión por parejas $\le t_xt_{x'}$. Mientras haya dos coordenadas fraccionarias, mantengo fija su suma y sorteo entre los dos extremos del segmento factible conservando las medias. El producto del par es cóncavo en el desplazamiento y los demás productos de dos coordenadas distintas son afines o constantes. En cada paso se fija al menos una coordenada y la suma entera impide una última fraccionaria.

Elijo independientemente un $p_x$ uniforme bueno por visita. Por concavidad de $\min(1,\cdot)$, para cada $x,r$ la media de $b'_{xr}$ no supera $a_{xr}$. La esperanza de la suma de los dos segundos factoriales solicitados es a lo sumo $2F$. Fijando una realización se obtiene (8) en ambas versiones. Todos estos últimos sorteos solo demuestran existencia después de fijar la consulta y la lista.

## 3. Lo que queda en una sola visita de la cuota original

En cualquiera de las versiones de (8), escribo $B_r=\sum_{x\in B} b_{xr}$, $B'_r=\sum_{x\in B} b'_{xr}$. Por (3), la conservación de masa saliente y $h_*\to\infty$,
$$
 \sum_r\frac{B_r}{r}=(1+o(1))\frac{h_*}{\lambda K}
    =(1+o(1))\frac{s_S}{512 C_q^2},\qquad
 \sum_r\frac{(B'_r)^2}{r}\ll 1 .
 \tag{10}
$$
Para la segunda se suma (8) con la diagonal $\sum_{x,r}(b'_{xr})^2/r\le\sum_r B_r/r$. Por Cauchy la masa de las etiquetas alcanzadas es $\gg(\sum B'_r/r)^2$. Con $\epsilon=1/2$ los $C_q$ son acotados en una fracción arbitrariamente próxima a uno de la masa, eligiendo la cota fija suficientemente grande. Si en consultas de precio acotado la masa alcanzada tiende a cero, entonces $\sum B'_r/r=o(1)$ y para cada constante fija $A$ la parte de la **primera** suma de (10) con $b_{xr}\le A$ tiende a cero. Esto distingue la obstrucción de una repetición entre orígenes diferentes.

En concreto, en la versión con una $p_x$ la condición de recorte se lee directamente con las alturas y los pasos reales. Para $p=p_x$, sea $\mathcal N(x,p,r)$ el conjunto de $p'\ne p,r$ con los sitios admitidos $y=A_p\cap A_{p'}$, $z'=A_{p'}\cap A_r$, usando el único elemento de cada intersección, distintos entre sí y de $x$. Se imponen todas las condiciones del §2. Entonces
$$
 b_{xr}=
 \frac{1}{\lambda l_r(l_p-1)}
 \sum_{p'\in\mathcal N(x,p,r)}
 \frac{1}{(D(y)-1)(l_{p'}-1)(D(z')-1)} .
 \tag{11}
$$
La razón es que $qpp'>n$ y $qp'r>n$. Esta fórmula da una prueba de qué hace falta estimar para que (8) asegure expansión. Basta conservar una proporción fija del transporte donde la suma de (11) antes del prefactor sea $O(\lambda l_r(l_p-1))$. Incluso con expansión de las etiquetas quedaría la coincidencia entre **etiquetas diferentes en un mismo sitio**.

El coste de no tener bastantes caminos ya se ve en un caso límite. Como en B-293 §3.1, $\omega\gg\tau/L$ al promediar (2) en las propias leyes en $J'$, pagar a lo sumo $s_SK/8$ por $D<c_*$ y usar $Z_1\le L$. Por tanto $h_*\le n^{0.065+o(1)}$. Si los grados en las tres primeras posiciones usadas se acotan por $n^\xi$ con $0\le\xi<0.040/3$, ni siquiera usando todos los $p$ iniciales se alcanzan $K$ llegadas con multiplicidad. La suma de longitudes es $\le h_* n^{3\xi} l_+^3\le n^{0.458+3\xi+o(1)}=o(\rho^{10}K)$. Esta es una comparación condicional de longitudes. No se sabe imponer tal cota sobre los grados reales.

### 3.1. Número de visitas sin pesos fraccionarios por camino

Hay una consecuencia de (8) para el **número entero de orígenes diferentes** que llegan a $r$. Pongo
$$
 m_0=\left\lfloor\frac{1}{\lambda l_+^3}\right\rfloor,\qquad
 k_0=\lfloor\sqrt{m_0}\rfloor .
$$
En particular $m_0\ge n^{0.041-o(1)}$ y $k_0\ge n^{0.0205-o(1)}$ porque $\omega\gg\tau/L$, $2\beta-0.064-3\cdot0.131=0.041$ y $\tau\ge\sigma$. Con la misma cuota y los mismos $p_x$ de (8) se pueden mantener a la vez los siguientes caminos.

* **Todos** los que satisfacen
$$
 \lambda l_r(l_p-1)(D(y)-1)(l_{p'}-1)(D(z')-1)\le1,
 \tag{11a}
$$
en particular todos los que tienen $(D(y)-1)(D(z')-1)\le m_0$.
* Desde cada $y$ admitido, al menos $k_0$ elecciones buenas de $p'$ o todas si hay menos. En cada $p'$ así elegido se conservan **todos** los $z'$ admitidos y desde cada uno al menos $k_0$ elecciones buenas de $r$ o todas si hay menos. Ni los $y$ ni las longitudes de las progresiones $A_r$ se recortan más que en §2.

Si $n_r$ cuenta las visitas distintas que alcanzan $r$ de alguna de estas dos maneras, se obtiene
$$
 \boxed{\quad \sum_r\frac{n_r^2}{r}\ll 1.\quad}                    \tag{11b}
$$
En efecto, la primera familia solo usa pares $(x,r)$ con $b'_{xr}=1$ por (11). En la segunda escojo en cada bifurcación una muestra uniforme sin reposición, independiente entre orígenes y con el tamaño indicado. La probabilidad de usar un camino dado es a lo sumo
$$
 (1+o(1))\frac{k_0^2}{(D(y)-1)(D(z')-1)}
$$
por la poda en $y,z'$. Puesto que $k_0^2\le 1/(\lambda l_+^3)$, la unión sobre los caminos de $x$ a $r$ da probabilidad $\le(1+o(1))b'_{xr}$ de alcanzar esa etiqueta, incluso agregando la primera familia. La independencia entre orígenes y (8) acotan la esperanza de la parte de parejas de (11b). La de la diagonal se acota por (10). Fijo un resultado con la cota conjunta.

Así el número de visitas puede dejar de admitir un tope puntual aunque su segundo momento por masa recíproca esté acotado. Si los grados de las dos bifurcaciones son $n^{o(1)}$, (11b) vale para **toda** la expansión de §2 desde un $p_x$ por visita, sin eliminar más ramas. El argumento no excluye que muchos $p'$ de la misma visita lleven a un mismo $r$. Tampoco permite identificar las $n_r$ llegadas por etiqueta con sitios diferentes de la fila.

## 4. Alcanzar las últimas etiquetas y eliminar las repeticiones de prefijo

Doy dos versiones. En ambas se conservan (1)–(5) con sus parámetros y una única palabra para todas las consultas. La masa excepcional puede depender de la lista posterior.

| Consulta | $\beta$ | Visita en $x$ | Masa exceptuada | $\eta$ |
|---|---:|---|---|---|
| Ajena, $q\in J'\setminus T$, cada $z\in\mathcal B_q$ | $0.129$ | Dos compañeros de $T$ y los tres pares permitidos con $q$ | $o(\tau)$ | $\theta^2\tau^2/(2R)$ |
| Propia, $q\in T\cap J'$, $z=y_q$ | $0.249$ | $q$ y un compañero de $T$, con ese par permitido | $o(\gamma)$ de $T$ | $\theta\tau/R$ |

En la segunda fila la palabra sigue satisfaciendo el teorema del §2 para sus consultas ajenas. En la primera fila hay $n^{0.373+o(1)}$ primos en la palabra si $J=G$ y $n^{0.372+o(1)}$ en el prefijo. Los sitios son exactamente $v=n^{0.742+o(1)}$ en esta versión. **No se traslada la conclusión de la primera fila a los dos compañeros de una consulta ajena con $\beta=0.249$.**

**Teorema.** En cada consulta indicada se pueden escoger $\le 3\eta K$ visitas distintas de $V_T\cap\mathcal I^3$ y una etiqueta $p_x$ buena de nivel 3 por visita. Para un conjunto $S'\subset S$ con $s_{S'}=s_S-o(1)$ se consigue **un solo prefijo por $r\in S'$**
$$
 x_r\ \xrightarrow{\ p_{x_r}\ }\ y_r^*=x_r+q p_{x_r}
      \ \xrightarrow{\ p'_r\ }\ z'_r
      \ \xrightarrow{\ r\ }\ t\in A_r^* .
 \tag{12}
$$
Se impone $y_r^*\in\mathcal I^2$, $p'_r$ bueno de nivel 2, $z'_r\in\mathcal I^1$, $r$ bueno de nivel 1. Los tres pasos cumplen (6) con $i=1$. Se usa $A_r^*\subset A_r\cap\mathcal I^0$ de tamaño $(1-o(1))l_r$, uniformemente. Se cumplen simultáneamente las siguientes restricciones.

* Los $p_x$ son distintos. Ningún $p'$ usado en la segunda etapa pertenece a dos visitas iniciales diferentes ni es uno de los $p_x$ usados. En la primera etapa se puede contar la progresión completa, aunque solo se sale de $y=x+qp_x$ en la segunda. La **suma** de las longitudes de las primeras progresiones y de todas las segundas desde estos $y$ es
$$
 \le 3\eta K(1+\Delta)l_+
        \le n^{-0.0604+o(1)} K=o(\rho^{10}K).
 \tag{13}
$$
* Para cada $t$, los recorridos que llegan a $t$ tienen **todos** sus sitios anteriores distintos dos a dos, también entre recorridos, y todos distintos de $t$. Las tres etiquetas bajas son distintas dos a dos y no se reutilizan entre estos recorridos. También son disjuntos sus compañeros altos fuera de $q$. Se admiten repeticiones de prefijo entre llegadas a **sitios diferentes**.
* La suma de las longitudes finales es $(s_S-o(1))K$. La multiplicidad media por sitio de llegada es al menos $(s_S-o(1))/\rho^{10}$ por (1).

En la consulta ajena, $3\eta K=o(h_*)$ por (5) y $\omega R=o(1)$. Estas visitas pueden incluirse en un conjunto de tamaño $h_*$ completado con visitas que pasan el umbral $c_*$. Para las que dan (12) se exige en general $D\ge c$, como en (2). Si además $T_q U_S(z)\le\rho^{11}$, se puede exigir $D\ge c_*$ en **todas** ellas. En efecto basta retirar de los orígenes antes del transporte los $D<c_*$, que cuestan entonces $O(\rho K)$ incidencias. Esta última variante se aplica a las clases auténticas salvo masa $o(1)$ si $w_{S\cup P\cup Q}=o(\rho^{11})$. En la consulta propia el número de visitas permitido en (12) es de otro orden que (5).

### 4.1. Reservas para la ley de los orígenes

Conservo las leyes y precios de B-293 hasta (17) y su elección de $\delta,\theta$ en §2.5, sustituyendo $\alpha$ por la de §1. En $V_1$ añado a las reservas $a_0$ y $a_1=\tau^2 DN/(\Lambda R Z_1^2)$ de B-293 (18) las dos siguientes, nulas fuera de $V_1$,
$$
 a_e=\frac{\tau^2 D}{R Z_1^2},\qquad a_p^{\,o}=\frac{\tau D}{R Z_1},
 \qquad \bar a=a_0+a_1+a_e+a_p^{\,o}.
 \tag{14}
$$
El superíndice $o$ denota consulta propia. No depende de una etiqueta baja. Por (2) y B-293 (14), $a_e\le s_S^2 R/D=o(1)$, $a_p^{\,o}\le s_S$, $a_0,a_1\le1/4$. Así $\bar a\le1$. Con $A=\sum_{r\ne t\in J'}Z_r Z_t$ de B-293 §2.5, $Z_r=\sum_y\pi_{ry}I_{ry}$, las nuevas reservas cuestan
$$
 \mathbb E A(a_e+a_p^{\,o})
 \le \frac{\tau^2}{R}\mathbb E D+\frac{\tau}{R}\mathbb E DZ_1
 \ll \tau^2/R ,
$$
usando (3) para la media de $D$ en cada opción. Por tanto $\mathbb E\bar a A\le\tau^2(1/4+O(1/R))$. Sigue siendo $\mathbb E1_{V_1}A\ge(1-o(1))\tau^2$ por B-293 §2.5, que usa (2), la cota $\mathbb E(D-U_S)^2\le s_S^2+o(1)$ y el coste de la diagonal $\le\tau\rho^{10}$. Se interpola igual hasta $a_*\in[\bar a,1_{V_1}]$, con $\mathbb E a_* A=\min(\tau^2,\mathbb E1_{V_1}A)$.

Conservo las dos monedas anidadas por sitio de esa sección para el tamaño exacto y uso la misma uniforme de sitio hasta $(1-12\delta)\bar a$ para todos los pagos. Las varianzas de la masa y el tamaño de $T$ siguen dando (4) porque $n^{-a}\theta\tau=o(\gamma^2)$ y $\theta|J|\to\infty$. La varianza para las parejas antes de borrar terceros se acota por su media más $O((\theta|J|)^3)$, puesto que cada pareja se encuentra a lo sumo en un sitio y dos parejas distintas dependientes requieren tres etiquetas. En ambos tamaños $3(b-\beta)<2(1-2\beta)$ y $\delta\ge\ell^{-1/8}$. El coste relativo del tercero es $\le\theta L=o(\delta)$. La varianza adicional por las monedas es a lo sumo de orden $v$. Así se mantiene el encaje entre los dos tamaños de B-293 §2.5, y el pago aparece en los sitios de la moneda inferior que se conservan necesariamente al completar hasta $v$.

La cuota original se paga con $a_0/\bar a$, que mantiene las cotas superiores de B-293 (19). En la consulta ajena de la tabla empleo $P_e=a_e/\bar a$, en la propia $P_o=a_p^{\,o}/\bar a$. Los cocientes se toman cero con denominador cero. En particular
$$
 N P_e\le\Lambda,\qquad Z_1 a_e\le s_S\tau .                       \tag{15}
$$
La primera desigualdad procede de $a_1=N a_e/\Lambda$. El pago toma en cuenta todas las opciones de la lista, aun cuando el valor de $N$ sea grande.

### 4.2. Exactitud de los dobles y masa después de las prohibiciones

En cada consulta omito $q$ del experimento de los compañeros. Para la versión propia se condiciona por $q\in T,y_q=z$ si ese suceso es posible. Así los demás primos siguen independientes. En la ajena se exige una pareja admisible de compañeros de $J'\setminus\{q\}$, en la propia uno. La admisibilidad inicial incluye las marcas de peso uno de B-293 (9) en cualquiera de los extremos de cada par. Las listas posteriores de marcas pequeñas se aplicarán al final. En $\mathcal I^0$ queda $1-o(1)$ de la carga para un compañero y $1-o(1)$ de su cuadrado para dos ordenados distintos. En efecto B-293 (16)–(17) paga $1+O(\rho^{-1})=o(Z_1)$ por el propio y las incompatibilidades con él, $O(Z_1^2/R^2)$ por las incompatibilidades entre compañeros y $Z_1$ por la diagonal.

Denoto por $W_x$ el pago auxiliar $P_e$ o $P_o$ si pasa la moneda inferior de (14), hay los compañeros admisibles exigidos y **ningún otro compañero ajeno de todo $J$**. Se usa solo en $\mathcal I^3$. Defino el pago antes del encaje de los tamaños y sin condicionarlo a su éxito. Cuando el encaje funciona, cada sitio con pago positivo está en $V_T$ en las consultas de la tabla. Para la versión propia $I_{qz}(x)=1$ asegura el otro acierto. En las dos
$$
 \mathbb E_{\rm azar} W_x=(1+o(1))\eta D(x) \quad(x\in\mathcal I^3).
 \tag{16}
$$
En efecto, la media sin el requisito de exactitud se acota por arriba por $\theta^2 Z_1^2 a_e/2$ o $\theta Z_1 a_p^{\,o}$, y para la inferior se suman los sucesos exactos disjuntos con pérdida relativa $O(\theta L)+o(1)$.

Para concentrar sumas se escribe la condición exacta como diferencia de dos sucesos crecientes. Del suceso «existen los compañeros admisibles» se resta **ese mismo suceso junto con** uno o más compañeros en exceso. La segunda media es a lo sumo $\theta L$ veces la cota superior por unión sobre los compañeros exigidos y un tercero ajeno (un segundo ajeno en la versión propia). Esto evita usar $\theta L^3=o(1)$, que sería falso con $\beta=0.129$. La misma modificación vale para el pago de la cuota original. Para sumandos en $[0,B_0]$ de las dos sumas crecientes con los mismos factores fijos por sitio, se aplica a cada una el argumento de asociación negativa de §2.1, con momentos exponenciales para ambos signos porque la propiedad vale también para funciones decrecientes. Tras dividir por $B_0$, una suma de media $\mu$ tiene momento exponencial a parámetro $t$ a lo sumo $\exp(\mu(e^t-1))$. Así, si la media principal dividida por $B_0$ es $\gg\ell^3$ y el coste relativo es de orden $\theta L$, las pérdidas relativas adicionales $\ell^{-1/4}$ tienen probabilidad menor que cualquier potencia inversa de $n$. Se usan $t=\pm\ell^{-1/4}/2$ en la principal y $t=1$ en la que se resta. En B-293 (20) la media principal de la cuota satisface esta condición en ambos tamaños.

En la consulta ajena el coste de todos los pares con dos incidencias pequeñas de una lista posterior, sumado en **todas** las opciones buenas de $J'\setminus T$, es para el pago auxiliar
$$
 \ll t_0\theta^2\Lambda D_0^2=o(n\eta\tau),\qquad
 D_0=C_0 n^{b/2}/\sqrt\ell .                                    \tag{17}
$$
Detallo el uso de B-293 (10) y §2.6. Cada polinomio tiene a lo sumo $D_0$ incidencias pequeñas en probabilidad y $\Lambda D_0$ en número. El momento exponencial con parámetro uno deja $\le3\theta D_0$ incidencias pequeñas muestreadas por polinomio, simultáneamente, pues $\theta D_0\ge n^{0.002+o(1)}$ y el universo es de tamaño polinómico. Las parejas de la palabra cuestan $\ll\theta^2 D_0^2\Lambda$ por polinomio por unicidad y (15). Para los pares que incluyen al consultado, las raíces enteras cuestan $\le d_0\Lambda$. En una fila posible del otro extremo hay $\le\Lambda D_0$ sitios de encuentro con las opciones pequeñas de ese polinomio. Fuera de las raíces enteras cada sitio corresponde a $O(1)$ de esas consultas por divisores. Al pedir un compañero más de $J'$ en ese sitio, la media del pago se acota por $\theta Z_1 a_e\le s_S\theta\tau$. El mismo argumento exponencial por fila da un coste $O(\theta\Lambda D_0)$ simultáneo, antes de exigir que ese extremo entre en la palabra. Multiplicar por $3\theta D_0$ prueba la cota. La razón en (17) es $O(R/(\tau^3\ell^{1/4}))=o(1)$. Para el pago de la cuota se sustituye $\Lambda$ por $O(\Lambda R/\omega)$ y $Z_1a_e$ por $O(\tau R/\omega)$ como en B-293 (19). Se sigue perdiendo $o(v\tau/(\omega R^2))$ por $R^3/(\rho\tau\ell^{1/4})=o(1)$. Queda justificada (5).

En la consulta propia solo se pierde el par de la palabra, que se cobra a lo sumo en dos consultas propias. El coste es $\ll t_0\theta^2 D_0^2=o(n\eta\gamma)$ pues $u\ge1$ y $R/(\tau^2\sqrt\ell)\to0$. La masa de $T$ en consultas descartadas antes del sorteo es $o(\gamma)$ con probabilidad $1-o(1)$ por Markov, usando $\theta o(\tau)=o(\gamma)$. Resulta en ambas versiones que salvo la masa exceptuada, para cada lista posterior se pierde $o(\eta K)$ de pago auxiliar por consulta, simultáneamente en las opciones indicadas. Se conserva este pequeño orden con un mayorante uniforme en las listas.

## 5. Recorrer la fila y conservar un prefijo por etiqueta

### 5.1. El primer salto fijo y el lugar de entrada en la última progresión

En cada sitio $x\in\mathcal I^3$ sorteo una sola $p_x$ uniforme en $S_x$, independientemente entre sitios y del sorteo anterior. Descarto su contribución si no es buena de nivel 3. Ahora elijo **solo** $y=x+qp_x$ y pido $y\in\mathcal I^2$. Esto cambia el primer transporte de §2. Los dos siguientes, hasta la etiqueta $r$, se hacen como allí. Sea $g_{xp}(z',r)$ la masa que llega a la incidencia $(z',r)$ por este procedimiento con $p_x=p$, antes de lanzar las monedas de los dobles. Si se usa la variante de umbral fuerte de §4 se descartan además los orígenes allí especificados. Pongo cero fuera de los orígenes admitidos.

Con peso inicial uno por $(x,p)$,
$$
 0\le b(z',r):=\sum_{x,p}g_{xp}(z',r)\le1,\qquad
 \sum_{r\in S}\sum_{z'\in A_r}(1-b(z',r))=o(K).                  \tag{18}
$$
En efecto, para cada $p$ el avance $+qp$ es inyectivo en la progresión y solo pierde su último elemento en el borde. Los bordes cuestan $\le |S|=o(K)$. Tras quitar los orígenes y etiquetas malos se pierden $o(K)$ incidencias, y pedir $y\in\mathcal I^2$ solo cuesta $o(K)$ por inyectividad. El resto del transporte no aumenta la masa en una incidencia por (7) y conserva $1-o(1)$ de la masa restante por los niveles de la poda. El grado total de partida es $\sum l_p=(s_S+o(1))K$. Esto prueba (18). No se exige que el vecino fijo funcione en todas las visitas.

Tomo $\xi\to0$, $\xi\ge1/\ell$, suficientemente lenta. En particular pido que los errores relativos $o(1)$ de (18), del último párrafo de §4.2 y de la supresión de repeticiones de §5.2 sean $o(\xi^3)$. Se pueden elegir mayorantes deterministas que tiendan a cero en los sucesos de probabilidad $1-o(1)$ por las cotas uniformes y Markov. Para cada $r$ tomo $B_r^+\subset A_r$ con los $\lceil\xi l_r\rceil$ mayores valores de $D$, desempatando en orden creciente de sitio. Sea $d_r$ el menor grado en ese conjunto. Salvo etiquetas $r$ de masa $o(1)$,
$$
 \sum_{z'\in B_r^+} b(z',r)=(1+o(1))\xi l_r,\qquad
 c\le d_r\le\Delta,\qquad
 D(t)\le d_r\quad(t\in A_r\setminus B_r^+).
$$
Por (18) puedo exigir defecto total $\le\xi^2 l_r$ en $A_r$, lo que justifica la primera igualdad y la existencia de $(1-\xi^2)l_r$ sitios de grado en $[c,\Delta]$ en la progresión. Esta última propiedad da las cotas de $d_r$. La última desigualdad es determinista.

Sea $g_{xp,r}=\sum_{z'\in B_r^+}g_{xp}(z',r)$. Para cada $x,p$,
$$
 \sum_r g_{xp,r}\le1,\qquad
 0\le g_{xp,r}\le \frac{1}{(l_- -1)(d_r-1)}                      \tag{19}
$$
en la segunda desigualdad para las etiquetas retenidas. En efecto, dado el primer salto, **por cada $p'$** hay a lo sumo un $z'\in A_{p'}\cap A_r$, ya que $p'\ne r$ y $qp'r>n$. Su probabilidad es $\le1/(l_- -1)$ y la de elegir $r$ allí es $\le1/(d_r-1)$. Se promedia en $p'$.

Por (16) y la elección de $p_x$, la media de $\sum_x W_x g_{x p_x,r}$ es $(1+o(1))\eta\xi l_r$. Se cumple con probabilidad $1-o(1)$, simultáneamente para todas las buenas consultas y todas sus etiquetas retenidas,
$$
 \sum_x W_x g_{x p_x,r}=(1+o(1))\eta\xi l_r,\qquad
 \sum_x W_x\le 2\eta K .                                         \tag{20}
$$
Para la primera, (19) permite dividir por una cota $B_0$ con media principal reescalada $\gg\eta\xi l_-^2 d_r$. Esta cantidad es $\gg\ell^4 d_r$ por (3), $\tau\ge\sigma$, $\eta\gg n^{-0.258}\rho/R$ en ambas versiones y $\rho\ge\ell^{-1/100}$. Para la segunda se usa $B_0=1$, con $\eta K$ mayor que una potencia positiva de $n$ y $s_S<1$ eventualmente. La estimación exponencial de §4.2 sigue siendo válida con los factores aleatorios de sitio independientes. Basta condicionar primero en los factores para acotar el momento por el producto de los individuales, e integrar esos factores independientes. Las pruebas condicionales por la opción propia o la ausencia del consultado permiten la unión sobre un número polinómico de opciones, sin imponer de una vez todas las condiciones sobre $T$.

### 5.2. Quitar las segundas etiquetas compartidas

Considero solo $x$ que pasaron el filtro del primer salto. Escribo $y_x=x+qp_x$ y $E_x=S_{y_x}$, que incluye a $p_x$. Defino
$$
 J_x(r)=1_{\{r=p_x\}}+
         \frac{1_{\{r\in E_x\setminus\{p_x\}\}}}{D(y_x)-1}.
$$
Tomo $E_x$ vacío y $J_x=0$ si falló el filtro. Se tiene $\sum_r J_x(r)\le2$. Considero el coste
$$
 \mathcal D=\sum_{x\ne x'} W_x W_{x'}
       \sum_{r\in S} J_x(r)1_{\{r\in E_{x'}\}} .
$$
Para dos sitios diferentes, los pagos tienen esperanza de producto $\le\eta^2 D(x)D(x')$ al mayorar por las pruebas crecientes de §4.2 y aplicar la asociación negativa. Los $p_x$ son independientes de esos pagos. Fijada $r$, la media en esas elecciones cumple
$$
 \sum_{x'} D(x')\Pr(r\in E_{x'})\le
 \sum_{y\in A_r\cap\mathcal I^2}D(y)\le l_+\Delta .
$$
Para la primera cota se cuenta al revés por $(y,p)$, que fija $x'=y-qp$. Luego $\mathbb E_{\rm azar}\mathcal D\ll\eta^2 K l_+\Delta$. El factor $\eta l_+\Delta$ tiene exponente a lo sumo $-0.249+0.131+0.0576=-0.0604$. En la versión ajena la suma con pesos $1/q$ en todas las opciones introduce a lo sumo $u\ll n^{0.004}$. En la propia la esperanza ponderada restringida a la opción sorteada de $q\in T$ introduce $\theta\tau$. Por Markov podemos pedir a la vez $\mathcal D=o(\xi^3\eta K)$ salvo la masa exceptuada. Este paso es anterior a las listas.

Después de cada lista pongo a cero los pagos perdidos de §4.2. La primera suma de (20) solo ha perdido en total $o(\xi^3\eta K)$, sumando en $r$, por (19). Sigue siendo al menos $3\eta\xi l_r/4$ salvo etiquetas de masa $o(1)$. Sorteo ahora independientemente cada $x$ con probabilidad su pago restante. Por (19) y la misma estimación exponencial con la escala de (20), con probabilidad $1-o(1)$ hay $\le3\eta K$ seleccionados y las sumas sin pesos sobre ellos son $\ge\eta\xi l_r/2$ en las etiquetas restantes. Para la cota superior del número de seleccionados basta el momento exponencial a parámetro fijo pequeño con la segunda cota de (20). El coste $\mathcal D$ calculado con los indicadores seleccionados en vez de los pagos tiene esperanza a lo sumo la cota anterior al borrado. Por Markov puedo fijar una selección en la que ese coste sea $o(\xi^2\eta K)$.

Si $p_x$ pertenece a otro $E_{x'}$ seleccionado, descarto $x$. En cada $x$ restante descarto las ramas de $p'\in E_x\setminus\{p_x\}$ compartidas con otro $E_{x'}$ seleccionado. La pérdida de masa de transporte en todas las $r$ es a lo sumo el coste recién calculado, pues se cobran uno y $1/(D(y_x)-1)$ respectivamente. Esto deja, salvo masa $o(1)$ de etiquetas, al menos $\eta\xi l_r/4$ de transporte por etiqueta. Las etiquetas usadas en las dos primeras etapas quedan disjuntas entre visitas. También son distintos sus $y_x$, pues si se repitiera el sitio se habría descartado el origen por su $p_x$. En particular se consigue (13). Estos sorteos finales pueden hacerse por separado después de fijar la lista, pues se ha demostrado una condición suficiente simultánea para todos ellos.

### 5.3. Coincidencias en el último sitio

En cada $r$ restante fijo aleatoriamente un prefijo $(x,p_x,y_x,p',z')$ con probabilidad proporcional a su masa de transporte conservada, con independencia entre etiquetas terminales. Por (19) para cualquier $x$ la probabilidad de ese origen es
$$
 \ll \frac1{\eta\xi l_-^2 d_r}\ll \frac1{\ell^4 d_r}.
$$
La cota vale para cada valor prescrito de $y_x$, $p_x$ o $p'$ por la separación de §5.2. No es necesario suponerla para $z'$.

Uso primero como llegadas de $r$ todos los $t\in(A_r\cap\mathcal I^0)\setminus B_r^+$, quitando además los sitios de su propio prefijo. La pérdida total es $o(K)$ por (2), (3) y $\xi\to0$. Si $r\ne s$ comparten $t$, sus puntos de entrada $z'_r,z'_s$ son automáticamente distintos, pues pertenecen a las progresiones respectivas y ninguna entrada es $t$. Para comparar $z'_r$ con $x_s$ o con $y_s^*$, condiciono en el prefijo de $r$ y uso la cota de átomo de $s$. Lo mismo vale en dirección inversa. Para las demás comparaciones de sitios y para las de etiquetas se usa al menos una coordenada con la cota de átomo, pues $r\ne s$. Para los candidatos a llegada antes de quitar sitios del propio prefijo, $D(t)\le\min(d_r,d_s)$ por el orden de $B_r^+,B_s^+$. Por unión, el riesgo de un conflicto entre llegadas conservadas a ese $t$ es $O(1/(\ell^4D(t)))$. Los compañeros altos no añaden riesgo una vez distintos los orígenes, por la unicidad del encuentro con $q$.

Retiro las dos incidencias terminales de cada conflicto. El coste esperado es
$$
 \ll\ell^{-4}\sum_{t:D(t)>0}\frac{D(t)^2}{D(t)}
 =O(\ell^{-4}K),
$$
con la suma en $X$. Fijo una realización con ese coste y por Markov suprimo etiquetas de masa $o(1)$ para que las restantes conserven $1-o(1)$ de cada progresión. Esto prueba (12). El uso de las entradas de grado mayor evita pagar el máximo $\Delta$ por cada sitio final. Con $\beta=0.129$ no bastaría el ahorro logarítmico de (20) para absorber ese máximo.

## 6. Qué estimación daría un margen fijo

La cuenta de §5 suprime tres posibles causas de una multiplicidad alta. Se ha fijado un solo prefijo por etiqueta final, se han separado las etiquetas de la segunda etapa entre visitas y se han separado incluso los orígenes en cada llegada. Pese a ello, en la hipótesis (1) las llegadas deben coincidir en muchos sitios.

He aquí una prueba aritmética suficiente que ya **no solicita las listas de (1)** ni la banda $P$. Fijo $\beta=0.129$, $J=G$ solo para la deducción por contradicción. Dados $S$ con sus clases, una palabra de primos distintos $T\subset Q$ de una clase por primo y un conjunto $V$ de sitios de grado exacto dos en esa palabra sin borrados, supongo
$$
 |T|\le 2 n^{-0.129}|Q|,\qquad s_T\le2n^{-0.129},\qquad |V|\le n^{0.742}.
$$
Para cada $q\in Q\setminus T$ maximizo sobre $z\bmod q$ y los datos siguientes.

* Hay a lo sumo $n^{-0.257}K_q$ orígenes $x\in X_{qz}\cap V$, una etiqueta inicial $p_x$ por origen y $y_x=x+qp_x$. Se usan prefijos (12) en esa misma clase, todos los sitios en $I$, sin niveles de poda, con todos los pasos no nulos, distintos los cuatro sitios y distintas las tres etiquetas en cada recorrido. Cada paso de etiqueta $p$ une dos sitios de $C_p$.
* Hay un solo prefijo por $r$ y se conserva la separación entre visitas de las dos primeras etiquetas. Para cada $r$ se permite cualquier subconjunto de llegadas $t\in A_r$ con $D(t)\le\Delta$. En cada llegada se exige la separación de sitios anteriores y de todas las etiquetas bajas de §4.

Sea $F(q)$ el máximo de $\sum_t m(t)(m(t)-1)$, donde $m(t)$ es el número de llegadas a $t$ en esos datos. Se cuentan pares ordenados y solo puede contribuir una vez cada pareja de etiquetas terminales. El máximo vacío es cero. Bastaría que, para toda sucesión con $w_S\to0$ y toda sucesión de palabras y conjuntos como arriba, a lo largo de alguna subsucesión hubiese una constante $C$ y una masa recíproca separada de cero de $q$ con
$$
 F(q)\le C K_q .                                                  \tag{21}
$$
La cota directa conservando la separación de las etiquetas y el recorte es $\le\Delta\sum_r l_r\ll n^{0.0576}K_q$. Así el ahorro de potencia $n^{-0.0576}$ sobre esa cota, sin pérdida logarítmica, sería suficiente. La ley de §2 no da (21).

En efecto, si $w'=w_{S\cup Q}\to0$ tomo $\rho=\max((w')^{1/12},\ell^{-1/100})$. La desigualdad puntual $D_QU_S\le(D_{S\cup Q}-1)_+$ y Markov dan $T_q U_S\le\rho^{11}$ en las clases auténticas salvo masa $o(1)$. Se cumple (1) en su variante de $S$ sola. Tomo $H,E$ vacíos y $\mathcal L$ vacía. La palabra y $V_T$ de §4 en la versión ajena cumplen los límites anteriores por (4), $\sigma/\tau=o(1)$ y $\rho\to0$. Se cumple también $3\eta\le n^{-0.257}$. Así salvo masa $o(1)$, por Cauchy con (12) en una opción y el soporte de (1),
$$
 \frac{F(q)}{K_q}\ge\frac{(s_S-o(1))^2}{\rho^{10}}-O(1)\longrightarrow\infty .
$$
Esto contradice (21). Por extracción se obtendría $w_{S\cup Q}\ge\eta_0>0$ uniformemente para todo $n$ grande y toda elección. En el corte $c_0=\exp(-1-\eta_0/2)<1/e<0.368$ ambas franjas están incluidas. La masa de los primos de $(n^{c_0},n]$ es $-\log c_0+o(1)$ y los redondeos cuestan $O(\pi(n))=o(n)$ por la suma parcial de B-293 §1. El exceso total dominaría a $\eta_0 n$, de modo que habría al menos $(\eta_0/2-o(1))n$ huecos. Por monotonía $\limsup\varepsilon_n\le c_0$ aunque no se alcance el supremo. **La estimación (21) permanece abierta.**

### 6.1. La misma llegada y las mismas dos etiquetas vistas desde otros primos

Se puede insistir en la comparación entre consultas. Doy una prueba con más letras en la palabra. Tomo **$\beta=0.0965$**, $J=G$, y uso la versión ajena de §4. Después de la lista posterior se elige arbitrariamente **una** opción por cada primo bueno $q\notin T$. Llamo $Q_*$ al conjunto de esos primos, de masa $s-o(1)$, y $Y(t)$ al número de esas consultas que contienen $t$ antes de borrar. La conclusión es que en las llegadas a cada $t$ puedo imponer la separación de §4 también **entre consultas distintas**, permitiendo que una misma etiqueta terminal $r$ se reutilice en otra consulta. Más precisamente, para las incidencias conservadas $(q,t,r)$ puedo pedir a la vez lo siguiente.

* En cada $t$ no se repiten ni los orígenes, ni los sitios intermedios, ni los compañeros altos de la palabra, ni los primos de las dos primeras etapas. Esos primos están además fuera de **todo** $S_t$. Se mantienen por consulta las propiedades de (12), con un solo prefijo por etiqueta.
* Sumando sobre todas las consultas se conservan
$$
 \sum_{q\in Q_*}\sum_{r} |A_{q,r}^*|
     =\sum_t Y(t)D(t)-o(n)=(s_S s+o(1))n ,                         \tag{22}
$$
donde se indica la consulta en $A^*$ y se permite descartar consultas o etiquetas. La suma $Y D$ es la inicial. Los conjuntos $A^*$ de las consultas y etiquetas conservadas tienen las longitudes de (12) tras descartar masa $o(1)$ de consultas y, en cada una, masa $o(1)$ de etiquetas.

**Escalas.** Verifico los cambios en §§4–5. La palabra tiene $n^{0.4055+o(1)}$ primos y $v=n^{0.807+o(1)}$. Las escalas de concentración de (4) siguen sirviendo pues $3(0.502-0.0965)=1.2165<2(0.807)$, $\theta L\le n^{-0.0325+o(1)}$ y $0.0965<a$. Las cotas relativas por lista en (17) no cambian porque ambos miembros tienen el factor $\theta^2$, y $\theta D_0=n^{0.1545+o(1)}$ aumenta. En (13), (19), (20) y §5.2 se tiene ahora
$$
 \eta=n^{-0.193+o(1)},\quad
 \eta l_+\Delta\le n^{-0.0044+o(1)},\quad
 u\eta l_+\Delta\ll n^{-0.0004+o(1)},\quad
 \eta\xi l_-^2\ge n^{0.065-o(1)}.
$$
Así permanece el pequeño orden en (13), con el nuevo exponente $-0.0044$. El tercer cálculo permite todavía Markov **antes** de elegir las opciones. El cuarto da en §5.3 una probabilidad $\le n^{-0.065+o(1)}/d_r$ para cada átomo de origen o de las otras coordenadas allí acotadas. Esto último incluye cada compañero de la palabra, pues una letra corta la fila de $q$ en un solo sitio a lo sumo. Las cotas son uniformes. La prueba de §2 para la palabra corta no se usa en este cambio de escala.

**Separación.** En §5.3 sorteo los prefijos independientemente para cada $(q,r)$, después de la elección de las opciones. Para cada $t$ solo considero las llegadas candidatas de ese párrafo, así $D(t)\le d_r$, $Y(t)\le M(t)\le L$ si hay alguna. Para dos candidatos de la misma consulta ya se hizo la comparación. Los de consultas diferentes tienen sus sitios anteriores necesariamente disjuntos, una vez quitadas las llegadas a su propio prefijo, porque $qq'>n$ y ambas filas contienen $t$. Las coincidencias de compañeros o de primos de las dos primeras etapas cuestan, por independencia y la cota de átomo, $O(n^{-0.065+o(1)}/D(t))$ por pareja. Una etiqueta de las dos primeras etapas que pertenezca a $S_t$ cuesta $O(n^{-0.065+o(1)})$ por candidato, sumando la cota del átomo sobre $S_t$.

Como hay a lo sumo $Y(t)D(t)$ candidatos, el coste esperado de las supresiones por conflicto es
$$
 \ll n^{-0.065+o(1)}\sum_{t:\,Y(t)\le L}
         (Y(t)+1)Y(t)D(t)\le n^{-0.001+o(1)} n .
$$
Aquí $\sum Y D=(s_Ss+o(1))n$ por el conteo en cada opción. Las otras pérdidas de §5.3 son $o(n)$. Fijo la elección y aplico Markov primero en las consultas con pesos $1/q$, después en las progresiones con pesos $1/r$, para obtener (22). La afirmación vale para **cada** elección de una opción por primo. Los prefijos finales pueden depender de esa elección.

**Consecuencia.** En $t$ formo la tabla de $Y(t)$ filas y $D(t)$ columnas con una entrada en $(q,r)$ si se conserva $(q,t,r)$. Su defecto respecto de la tabla llena suma $o(n)$ por (22). Fuera de sitios de coste $o(n)$ en la medida $Y D$, hay $(1-o(1))Y(t)D(t)$ entradas. Además, sobre un conjunto de sitios de masa $\gg n$ en esa medida puedo exigir
$$
  \frac{s_S}{4\rho^{10}}\le D(t)\le\Delta,\qquad
  \frac{s}{4s_S}D(t)\le Y(t)\le L .                              \tag{23}
$$
En efecto, la cota inferior de $D$ falla por coste $\le (s_S s/4+o(1))n$ usando $\sum_t Y(t)U_S(t)\le\rho^{10}s n$. Entre los sitios restantes, el fallo de la cota inferior de $Y$ cuesta a lo sumo otro $(s_S s/4+o(1))n$ pues allí $D^2=(1+o(1))D(D-1)$ y se conoce el segundo factorial de $D$. Las cotas superiores se cumplen cuando hay una entrada.

En cada tabla conservada, para $1-o(1)$ de los pares ordenados $r\ne s'$ de $S_t$ hay $(1-o(1))Y(t)$ filas en que **ambas** entradas están presentes. Cada casilla vacía elimina a lo sumo $2(D(t)-1)$ coincidencias ordenadas. Por tanto una misma terna $(t,r,s')$ se reutiliza por un número creciente de $q$, pese a toda la separación de los otros primos. En particular para cada entero fijo $h$ aparecen subtablas completas de $h$ filas y $h$ columnas. Basta tomar $h$ columnas de defecto relativo $o(1)$, que dejan $(1-o(1))Y(t)$ filas comunes.

### 6.2. Una estimación suficiente en términos de ternas

Esta segunda prueba del margen sería independiente de (21). En el ensayo de §6 sustituyo los límites de la palabra y los sitios por
$$
 |T|\le 2n^{-0.0965}|Q|,\qquad s_T\le 2n^{-0.0965},\qquad |V|\le n^{0.807}.
$$
Fijo cualesquiera $Q_*\subset Q\setminus T$ y una clase por cada $q\in Q_*$. No exijo (1). Para $t$ con $D(t)\le\Delta$, $Y(t)\le L$ y $r\ne s'$ en $S_t$, sea $B(t;r,s')$ el máximo número de **consultas distintas** por $t$ en las que caben a la vez dos caminos, uno por $r$ y otro por $s'$, con la separación de §6.1 en toda la familia. En cada camino se exige $x\in V$, los cuatro sitios distintos en la consulta, las incidencias bajas de (12) y su primer salto exacto. No se piden podas, presupuestos de visitas, ni compatibilidad de las elecciones para ternas distintas. Para las demás ternas pongo $B=0$.

Hay una descripción sin búsqueda de coeficientes del primer paso. Dado $x\ne t$, el consultado, si existe, es el único divisor primo de $t-x$ en $Q$. Para dos orígenes $x,\tilde x$ de una misma fila que terminan en $r,s'$, el mismo primo se recupera también de $\tilde x-x$. Las dos representaciones satisfacen
$$
 \tilde x-x=q(p-\tilde p+j p'-\tilde j\tilde p'
                         +k r-\tilde k s'),\qquad
 1\le |j|,|\tilde j|,|k|,|\tilde k|\le n^{0.131}+1 ,
$$
con seis primos bajos distintos. Para la equivalencia hay que conservar las incidencias en las clases, la llegada $t$ y los límites del intervalo, además de la ecuación.

La estimación suficiente para palabras y clases arbitrarias en sucesiones con $w_S\to0$ es
$$
 \sum_t\sum_{r\ne s'\in S_t} B(t;r,s')=O(n).                       \tag{24}
$$
La cota inmediata es $O(n^{1.0576})$ por $B\le Y$ y $\sum Y D=O(n)$. En la hipótesis $w_{S\cup Q}\to0$ uso las clases auténticas y la construcción de §6.1 con la elección de $\rho$ de §6, sin borrados ni lista posterior. Los datos caben en el ensayo. La contribución de los sitios de (23) con tabla casi llena es $\gg\sum_{t\ {\rm así}} Y(t)D(t)^2\gg n/\rho^{10}$. Incluso basta demostrar (24) restringida a $Y\ge sD/(4s_S)$ y a las ternas con $B\ge Y/2$. La contradicción daría el mismo margen de §6. **No he demostrado (24).** El ejemplo de §7.3 muestra por qué imponer un tope constante a cada una de las ternas por separado exige más información.

## 7. Ensayo aritmético para separar las dos repeticiones

Aquí distingo lo que da la geometría de una fila de lo que exige la lista completa. Construyo en $I$ una **misma** clase alta y dobles exactos de una misma palabra con los dos fenómenos siguientes.

1. Desde $m=\lfloor n^{0.070}\rfloor$ visitas distintas se llega a **la misma** etiqueta terminal $r_0$ por prefijos disjuntos, con entradas $z'_i$ diferentes. Cada sitio de la progresión final salvo esas entradas recibe los $m$ recorridos.
2. En la misma consulta hay $k=\lfloor n^{0.050}\rfloor$ recorridos más con etiquetas terminales diferentes y con las separaciones de §4 en una llegada común.

Se mantienen los pasos de las tres etapas, las longitudes completas de las progresiones, la separación de las etiquetas iniciales de todas las visitas, la unicidad de la visita para cada etiqueta de segunda etapa y grados crecientes en **todos** los sitios de las progresiones de primera y segunda etapa y de las terminales señaladas. La hipótesis que se cambia para la prueba de ocupación es la masa de la franja baja.

### 7.1. Elección de las progresiones

Fijo cualquier $q\in Q$ y su clase $X$ de representante 1. Uso índices $j$ en $1+jq$, de modo que cada progresión baja tiene paso $p$ en esos índices. Todos los índices pertenecen a un intervalo de longitud $\le n^{0.499}+1$. Dado un centro de índice $i$, imponer que la progresión por él evite otro índice $j\ne i$ excluye a lo sumo un $p\in S$, pues $0<|j-i|<n^{2\cdot0.368}$. Por eso puedo añadir sucesivamente progresiones por un sitio prescrito evitando cualquier conjunto de $\le n^{0.34}$ otros sitios y sin repetir primos entre $\le n^{0.34}$ ya usados. En efecto $|S|\ge s_S n^{0.368}$.

Sea $\rho=\ell^{-1/100}$ y $d=\lceil 2\rho^{-10}\rceil$. Tomo un índice central $t_0$ y $k+1$ primos distintos $r_0,\ldots,r_k$ de $S$ con progresiones por él. No comparten otro sitio. En la primera escojo $m$ entradas diferentes de $t_0$ y en cada una de las otras una. Puedo tomar todas las entradas entre $0.4K$ y $0.6K$ en índices por (3) sin el factor $\ell^3$ en la cota inferior. Llamo $j_i$ a esas $m+k$ entradas.

Por cada $j_i$ añado una progresión de paso $p'_i$ evitando todos los sitios ya usados salvo el propio $j_i$. Elijo $y_i$ de índice $j_i+p'_i$. Por $y_i$ añado una progresión de paso $p_i$ con la misma regla y tomo $x_i$ de índice $j_i+p'_i-p_i$. Los nuevos índices quedan en la fila porque $\max S=o(K)$. Así $y_i=x_i+qp_i$ en sitios y el segundo salto tiene coeficiente $-1$. Las entradas y el último salto dan las dos familias solicitadas.

Añado $d-1$ progresiones iniciales más por cada $x_i$, evitando siempre todos los sitios ya usados distintos del centro. En cada sitio distinto de las visitas sobre las primeras progresiones completo el grado a $d$ con nuevas progresiones de segunda etapa bajo la misma regla. Los $p'_i$ ya cuentan en $y_i$. No hay interferencia entre dos visitas, ni siquiera al permitir todas las elecciones de las dos primeras etapas desde cada una. En efecto toda etiqueta distinta de la inicial en un sitio de la primera expansión distinto del origen se ha reservado para ese sitio. Para ver que se respeta el presupuesto, la unión $\mathcal C$ de las progresiones construidas hasta aquí tiene tamaño
$$
 O((m+k)d^2 l_+^2+(k+1)l_+)\le n^{0.332+o(1)} .
$$
En cada sitio de $\mathcal C$ todavía de grado menor que $d$ agrego etiquetas hasta ese grado, evitando $\mathcal C$ salvo el sitio. Estas últimas progresiones no se agregan a $\mathcal C$. Se han usado en total $\le n^{0.332+o(1)}$ primos, y en $\mathcal C$ queda grado $d$ salvo en $t_0$, donde es $k+1<\Delta$ para $n$ grande. El paso a clases en $I$ consiste en dar a cada primo el residuo del sitio prescrito. El argumento por diferencias era exactamente la condición en $X$ porque $p\nmid q$.

### 7.2. Palabra, opciones y límites de la construcción

Para cada visita $x_i$ asigno a dos nuevos primos de $Q\setminus\{q\}$ el residuo de $x_i$. No tocan ningún otro sitio de la consulta. Ya quedan dobles exactos. Detallo también cómo se conservan (4) en su parte de tamaño y masa con los parámetros cortos y $J=Q$.

Tomo $m_T=\lfloor\gamma |Q|/s\rfloor=n^{0.253+o(1)}$. Incluyo los $2(m+k)$ primos anteriores, que puedo tomar del extremo superior, y primos del extremo inferior hasta masa $\gamma$ en total, excluyendo $q$. Se necesitan $o(m_T)$, pues la masa en $(n^a,n^{a+0.0004}]$ es fija y el número que se necesita allí es $\le 1+\gamma n^{a+0.0004}$. Completo la palabra con primos de $[c_0'n^b,n^b]$ para una constante $c_0'>0$ suficientemente pequeña, que en total añaden $O(m_T/n^b)=o(\gamma)$ de masa. Hay $\gg n^b/\ell$ para elegir por la cuenta de B-293 §3.2.

Dentro de esa última reserva hay un intervalo de longitud $n^{1-b}/8$ con $\gg n^{1-b}/\ell$ primos disponibles por partición y promedio. Tomo $p_0$ el menor y $A=p_0^2-U$ con $U$ entero uniforme de 1 a $\lfloor n/4\rfloor$. La clase $-A$ de cada primo $r$ del intervalo toca $X$ con probabilidad $\le |X|(1/r+O(1/n))=o(1)$. Fijo $U$ con al menos la mitad de los primos sin ese encuentro y doy a $\lceil 3\sqrt v\rceil$ de ellos esa clase, dentro del presupuesto $m_T$ pues $\sqrt v=n^{0.251+o(1)}$. Cada pareja $r,t$ da un sitio distinto $rt-A$ dentro de $I$ por la anchura del intervalo. Ningún tercer primo del grupo incide por factorización. Fuera del grupo, las parejas de las visitas prescritas afectan a lo sumo $2(m+k)\lceil 3\sqrt v\rceil=o(v)$ de esos sitios. Las demás letras de la palabra se eligen uniformes entre las clases que no tocan $X$. Cada una cuesta a lo sumo $2/r$ en probabilidad de tocar un sitio prescrito pues $|X|=o(r)$. Por la masa $o(1)$ se pueden conservar más de $v$ sitios dobles del grupo. Tomo solo los necesarios para completar las $m+k$ visitas hasta tamaño $v$.

Si $S_0$ son los primos usados en §7.1, **todas** las opciones altas satisfacen $T_{q'}U_{S_0}\le |S_0|(n^{-0.368}+n^{b-1})=o(\rho^{10})$. Esta es la prueba de ocupación de $S$ sola con $S_0$ en su lugar. Pero $s_{S_0}=o(1)$, y con las listas completas de esta variante $M=|Q|$ viola el corte en $V_1$. Tampoco se exige (2) ni el grado bajo en los sitios de relleno. Si completo $S$ con todos los demás primos evitando $\mathcal C$ en la consulta, posible porque $|\mathcal C|<\min S$, se conservan exactamente las dos repeticiones, las progresiones indicadas y sus grados. Se pierde la justificación de la cota de ocupación. El ejemplo no desmiente la existencia de un margen para las franjas plenas. Sí desmiente que los pasos, los dobles exactos, los grados locales y la unicidad hasta la segunda etapa basten para extrapolar la cota de 17.

### 7.3. Muchas consultas por la misma pareja de etiquetas

En un ejemplo separado puedo hacer la tabla de §6.1 **completa en un sitio**. Tomo $m_1=\lfloor n^{0.025}\rfloor$, $t=\lfloor n/2\rfloor$, $m_1$ primos distintos $q$ de $Q$ y $m_1$ primos distintos $r$ de $S$, todos con clase por $t$. Las progresiones terminales $I\cap(t+qr\mathbb Z)$ para esos pares solo comparten $t$, por $qq'>n$ o $qrr'>n$. Sus otros sitios están exactamente en la clase del $r$ correspondiente entre las clases bajas fijadas. Llamo $\mathcal C$ a la unión de las progresiones.

En cada par $(q,r)$ tomo $z'=t-qr$ y añado una progresión de paso $qp'$ por $z'$ en su consulta. Tomo $y=z'+qp'$ y añado por $y$ otra de paso $qp$ en la misma consulta. Pongo $x=y-qp$. Todos esos sitios están en $I$ por $q\max S=o(n)$. En este proceso incorporo a $\mathcal C$ cada progresión completa en su consulta al elegirla.

Justifico la elección de cada nuevo primo bajo $b$ por un sitio $i$ de la consulta de $q$. Exijo que su clase $C_b$ evite toda $\mathcal C$ salvo $i$ y que los sitios nuevos de la progresión $i+jqb$ no estén en ninguna clase baja anterior. En todo el proceso $|\mathcal C|\le 3m_1^2(n^{0.131}+1)=n^{0.181+o(1)}$. Cada diferencia de $i$ con otro sitio de $\mathcal C$ excluye a lo sumo dos primos de $S$. Para cada una de las $O(m_1^2)$ clases anteriores de primo $b'$ y cada $0<|j|\le n^{0.131}+1$, evitar que $i+jqb$ caiga en esa clase excluye un residuo de $b$ módulo $b'$ pues $b'\nmid jq$. Esto excluye a lo sumo $n^{0.001}+1$ enteros disponibles. El coste total es $\le n^{0.182+o(1)}=o(|S|)$, incluso excluyendo los primos usados. La primera condición evita repetir sitios de $\mathcal C$ fuera del centro. La segunda garantiza que cada nuevo sitio comienza con grado uno.

Completo el grado en $\mathcal C$ fuera de $t$ a $d$ de §7.1, solo evitando ahora las incidencias adicionales en $\mathcal C$ por el argumento de diferencias. Así $D(t)=m_1<\Delta$, $Y(t)=m_1<L$ para las consultas dadas. Los otros sitios de las progresiones tienen grado $d$ y los primos de las dos primeras etapas son todos distintos y exteriores a $S_t$. Por cada $x$ tomo dos nuevos primos altos diferentes de los $q$ ya usados, evitando el resto de $\mathcal C$ en sus clases por $x$, lo que excluye a lo sumo $|\mathcal C|$ primos por diferencias. La palabra tiene $2m_1^2$ letras y $V$ puede constar de los $m_1^2$ orígenes, que son dobles exactos. Así todas las ternas $(t,r,s')$ con $r\ne s'$ en esas columnas se reutilizan $m_1$ veces con la separación de §6.1. En particular las cotas superiores de tamaño de §6.2 se respetan.

El número de clases bajas empleadas es $n^{0.181+o(1)}$, lo que permite la misma comprobación de ocupación adelgazada y la misma extensión local a $S$ plena evitando $\mathcal C$ que en §7.2. Con la extensión **no** se exige $w_S\to0$ ni la ocupación pequeña. Tampoco se logra una masa apreciable de consultas ni muchos sitios $t$ con esa estructura. En particular esto no contradice (24).

## 8. Evidencia y relevo

### 8.1. Fuentes exactas

Encargo expreso del orquestador, sin nuevo sorteo. Además del procedimiento, el estado, la ficha y las nueve fuentes de B-300, cotejé la estimación de B-253, su alcance, la parte del dictamen de §§1–2 sobre el determinante y el §3.1 de B-241. La lectura de los dos últimos informes fue parcial, como las consultas de antecedentes de orientación, del diario, del historial de intentos y de los cambios paralelos. La dependencia matemática externa de §§1–6 es la de §1.1. Ni los ensayos de otros paquetes ni los controles finitos son premisas.

Cotejo local de §§1–7 con `main` en `57d5efacbb6bb37a948823e305826f9f91126a6f`, versiones **113/13/230**, frente a la copia de cabecera. La ficha y reserva de B-300 y las fuentes de la tabla coinciden. Las revisiones de B-298 y B-299 y las entregas de B-297 y B-302 no modifican las dependencias de este informe. En el segundo cotejo, `9aaa50268a3f877daafbc3fbabf3666041c59f04`, **113/13/231**, solo cambió el catálogo. La ficha nueva B-304 estudia los saltos de parejas de dos primos bajos. Aquí se fija una clase alta en los tres pasos. No había remoto configurado. No se cambió de base.

| Ruta en la copia | SHA-256 |
|---|---|
| `docs/research/bottleneck-brief.md` | `fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194` |
| `research/packets/dobles_reales/informe.md` | `e4a34bcbe2c10df707d4bd682d9aa4ee60100d5d13df27b9e2e3bbba76935260` |
| `research/packets/ley_opciones/alcance.md` | `2839754cb539a79a87e99279c9546f99d59a8ca9d2b8ffd0c8064da9d6b5fc87` |
| `research/packets/ofertas_reales/alcance.md` | `99cfa1dbb14f9e1faf4b8cc80729bcbfb48007ce9e426e7a6e8cafe6d5b2ea41` |
| `research/packets/muestra_comun/informe.md` | `d5ba6d2e038cdd6253ddabbf02b3337b239639c1c8f3398464e341fff463c3c1` |
| `research/packets/rectas_altas/informe.md` | `dff492e3b4f02d6d8c24541c4175d200f35cfed3e834b2485460f49cb17c12eb` |
| `research/packets/vecinos_altos/informe.md` | `d4cf918adff7de16d4c12544fc0793f8e22c27e2a797ac5a10764497da460072` |
| `research/packets/incidencias_altas/alcance.md` | `696a9f7fadb572c48666e3fb7b68c1e1d268077af405ba0b36cf824bfbe962b4` |
| `concentracion/ronda5/propagacion.md` | `6c89c9e1711f588b0f425951605655b4467b808c424f65d41682d78d51b706b5` |
| `research/packets/copias_filas/informe.md` | `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1` |
| `research/packets/copias_filas/alcance.md` | `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` |
| `research/reviews/lectura_copias/informe.md` | `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334` |
| `research/packets/curvatura/informe.md` | `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6` |

### 8.2. Controles exactos

El [verificador](verificar.py) usa enteros y fracciones de la biblioteca estándar de Python. La primera prueba construye progresiones completas en $[1,131072\cdot131101]$ en la clase de 1 de $131101$. Un segundo cálculo recupera por congruencias cada sitio en el intervalo y las incidencias de la palabra. Enumero desde los orígenes y en sentido inverso desde $367$. Los máximos de visitas por etiqueta en los tres niveles son $1,1,21$. En la llegada central quedan seis etiquetas distintas con prefijos separados. La ocupación de la fila adelgazada es $8494/131072$. El ensayo de fallo impone el 17 de la segunda aplicación a la tercera en esos mismos datos. La violación se encuentra **después** de cotejar el recorrido inverso.

Para el transporte sumo caminos con sus denominadores y vuelvo a calcular independientemente, alternando las sumas por sitio y progresión. Incluyo extremos de una progresión, el primer salto fijo, exclusiones de sitio, (11) por intersecciones, el recorte de (11a) y probabilidades de alcance de §3.1 para ramas de longitud a lo sumo 4 con $\lambda=1/64$. Hay 354 pares con el tope activo y 78 sin él entre los ensayados con ramas cortas. Para la prueba de (19) se ordenan las entradas por grado, con longitud mínima de las progresiones al menos tres. El otro testigo entero tiene $n=131072^2$, cinco consultas y cinco etiquetas por una llegada, 501 sitios controlados y las 20 parejas ordenadas de columnas reutilizadas en las cinco filas. Estos ejemplos usan primos explícitos en lugar de las bandas asintóticas.

En $n=939$ reconstruyo además por dos vías las listas completas de una prueba de ocupación de $S$ sola con umbral $49/100$, siete compañeros y consulta $43$. En tres sitios de esa consulta enumero las 2592 palabras comprimidas por incidencias visibles, con sus multiplicidades. Cotejo la resta de terceros, el promedio por colores y la dominación estricta de los momentos de órdenes $1,2,3,4,8,12$ por los independientes para una matriz positiva de prueba. El redondeo recorre 6720 hojas para cinco marginales en sextos con suma entera y comprueba cuota, marginales e inclusión por parejas. Al final se controlan las potencias en diezmilésimas. Ningún ejemplo certifica por sí solo un pequeño orden.

Ejecuté en Python 3.12.14 los cuatro comandos siguientes por cada ruta de la tabla, con `PYTHONDONTWRITEBYTECODE=1`, límite de 8 segundos por ejecución y `RLIMIT_AS` de 2 000 000 000 bytes. En las 40 ejecuciones la salida de error estuvo vacía y la salida estándar fue idéntica con y sin optimización en cada caso. Sin mutación se obtiene `CONTROL_OK` y código 0, con mutación `VIOLATION:` y código 10. Los dos últimos campos son los primeros 16 dígitos hexadecimales del SHA-256 de la salida estándar.

```sh
python3 "$ruta"
python3 -O "$ruta"
python3 "$ruta" --self-test
python3 -O "$ruta" --self-test
```

| Ruta | SHA-256 del programa | Ordinaria | Mutada |
|---|---|---|---|
| `research/packets/tercera_visita/verificar.py` | `4b4fe853034448d550e19c4d9642de52fc2aa77b8bb9c0b1b2df5261ff49542b` | `752770e44817f7f7` | `72016b12b6a35403` |
| `research/packets/dobles_reales/verificar.py` | `34f03be8fc1d038b6c5719ad6ec5086da8ab6bd43e0badac2e97effb0638b99a` | `d5ab626800fdd86d` | `352fefe71c89c3ef` |
| `research/packets/ley_opciones/verificar.py` | `aec9ecfb4a242830dda25921c1702fd06c7a351f61b700d2ef2b52ef37920ccd` | `0fa19b8a63d30db6` | `378fc8eafcace513` |
| `research/packets/ofertas_reales/verificar.py` | `71c594da574b753bdccb0fac4c0d92a70f700d293af5ba698b05cbceee86c42c` | `8f3bf92667f8b441` | `6fecfd4ec61d79c2` |
| `research/packets/muestra_comun/verificar.py` | `89b30adbad11d70287267b011db341ff7607f8242f29cf20202cb626fb23fb00` | `3f3fa5ab38abc546` | `9c070db951e07562` |
| `research/packets/rectas_altas/verificar.py` | `77ba9144bc83ef7ee5a07d387c81838be993063a8c8c20876176589f17c7853d` | `77da50b8988e11fb` | `105ebb75537f209b` |
| `research/packets/vecinos_altos/verificar.py` | `aa16b6c0d20b287c11728c1b900313d3f00a1a21f14c390e8ece621e1c96759e` | `b724c39d0b41a9df` | `756ac80605335996` |
| `research/packets/incidencias_altas/verificar.py` | `43d4ad128e487c488670f3b9389c3bcdf587d4a13c8ad50f8a4806827ab1fb37` | `2fbcea7b199147ba` | `5c61f9579d3b6913` |
| `research/packets/copias_filas/verificar.py` | `aa2742632bc395252c80e138454af09583bddb6df1abf685ac6cf67fb8bb88d4` | `1254aac3751c27b0` | `227bf642a4298f74` |
| `research/reviews/lectura_copias/control.py` | `a278431a9c0f21179c69d836115ffa1c759d9ff431849969b674638b6d87cf48` | `73cd97886c681e71` | `424d98d535cb5934` |

Salidas de esta entrega en orden ordinario y de fallo.

```text
CONTROL_OK B-300
filas (2418, 8494, 1207, (1, 1, 21), 21, 6) transporte (1636, 1425, Fraction(27791, 356), 796, 354, 78) (624, 624, Fraction(78, 1), 278, 0, 0)
cuadrícula (501, 1005, 25, 20, 100)
palabras (2592, (21, 24, 24, 31, 31, 38, 46, 21), 8) hojas 6720 exponentes 27
VIOLATION: etiqueta terminal 367 visitas 21 tope 17
```

Los controles de la copia dieron `Control local OK` en `python3 tools/check_public.py` y `PASS (0 error(s), 0 warning(s))` en `python3 tools/verification/packet_gate.py check --packet-dir research/packets/tercera_visita --allow-no-receipt --strict-warnings`. La compuerta revisó el programa, sin recibo ni manifiesto de constantes. Ejecuté `git diff --check` y para cada archivo nuevo `git diff --no-index --check /dev/null "$ruta"`, sin incidencias.

### 8.3. Relevo único

**Conclusión.** En la misma opción real, (8) y (11b) controlan repeticiones entre visitas de la palabra corta con los recortes indicados. Al ampliar la palabra, (12) hace innecesaria una hipótesis de independencia de prefijos y alcanza masa casi plena de etiquetas. La ocupación aún podría ser pequeña. En (22)–(23) esto exigiría tablas casi completas en muchas llegadas, sin repetir entre casillas de una tabla los primos de las dos primeras etapas ni los dos compañeros altos. §7 descarta la extrapolación local del 17 y la exclusión puramente local de esas tablas. Las cotas suficientes (21) y (24) siguen abiertas. No se deduce un margen constante.

**Primer obstáculo y ensayo siguiente.** Las tablas de §6.1 deben coexistir **a lo largo de cada progresión terminal**, conservando el mismo prefijo por $(q,r)$. (24) permite en cambio cambiarlo en cada terna. El primer ensayo sería imponer esa compatibilidad, fijar un $(q,r)$ y dos llegadas $t\ne u$ en su progresión y contar las otras consultas reutilizadas por sus tablas. Ningún otro $q'$ puede usar ambas llegadas, por $qq'>n$. En cada llegada la casilla de $q'$ y $r$ aporta un origen de $V$ que recupera $q'$ por diferencia con la llegada. Hay que sumar esas restricciones sobre las progresiones completas con sus pesos $1/r$ y los orígenes de la misma palabra. Una sola tabla, incluso con todos los primos distintos fuera de sus ejes, deja pasar §7.3.

Prueba escrita y control de autor, sin Lean por el alcance del encargo. Faltan la revisión matemática independiente de esta versión y la de la premisa B-293. Los resultados y límites de la copia de cabecera permanecen intactos.
