# B-268 · Cuatro sitios de una progresión alta, sin elegir su residuo

Codex, producción `rectas_altas`, 27 de diciembre de 2026 UTC. Lote 127. Base `a5809bcf0019927fe53bcae1cbfb79dbc21b004d`, copia `3a572174b952c2d9e6a4bde3dec5b5c811cf74f8` de `r20/rectas_altas`, versiones 89/13/163. Prueba escrita de autor, pendiente de revisión independiente.

**Resultado.** Si casi toda la masa de los primos altos dispone de una clase que elude a la vez la unión de una primera banda y los colores únicos de una segunda, debe divergir la suma con signos (5) calculada **solo a partir de las dos bandas inferiores**. Cada término usa cuatro sitios distintos y seis etiquetas distintas. Un factor primo de su máximo común divisor determina el primo alto. Se impone un segundo factor primo que hace que **ninguno de los seis pares de sitios comparta residuo módulo ningún primo inferior de las dos bandas**. La suma puede limitarse a las desviaciones negativas de los colores únicos. Es posible borrar $n^{0{,}880}$ sitios de la primera banda y centros algebraicos por la parte alta. En el régimen aleatorio del §7.1 la suma tiende a cero aun eligiendo la primera banda al final.

Hay además una condición que **solo consulta la banda $P$**. Las clases deficientes en colores únicos tendrían que cruzarse en $\gg n$ parejas distintas de primos altos sobre $O(\delta^2 n)$ sitios, incluso tras borrados globales y locales, conservando el mismo primer residuo para todos los compañeros de cada primo. La fórmula (22) se calcula por máximos separados y no requiere buscar una asignación conjunta de las clases altas.

Queda abierta la cota superior para clases libres. La condición necesaria vale sin hipótesis de pérdida dentro de cada banda. En particular se aplica si el exceso total es sublineal. La deducción de un margen fijo a partir de la cota pendiente está en §6.

**Ensayo, falsación y regla de parada.** La primera idea era contar los aciertos en $z+jq=b_p\bmod p$ por una desviación de cuarto orden. Había que distinguir el número de parejas del de sitios, comprobar el origen común incluso fuera del intervalo y buscar ejemplos sin ese origen. El objetivo era excluir la casi cobertura o conseguir una condición de primer orden que eliminase una hipótesis de control de los grados o de la elección alta. El recuento por un centro ya aparece en [treinta, §2](../../../concentracion/ronda3/treinta.md). El §7.2 muestra por qué incluso la ausencia de grandes grupos alineados deja ejemplos con muchas filas vacías. La idea nueva es multiplicar el contraste de los colores únicos por el de las parejas **obligadas en la progresión original**, y demostrar que su masa sobrevive al pasar a progresiones donde **ya no hay ningún encuentro individual obligado**.

## 1. Datos y enunciado

Todos los exponentes decimales son racionales exactos. Escribo $I=[1,n]\cap\mathbb Z$, $\mathbb E$ para su media, y tomo los primos de

$$
 \begin{split}
 S&=(n^{0{,}368},n^{0{,}369}],&
 P&=(n^{0{,}4992},n^{0{,}4998}],\\
 Q&=(n^{0{,}501},n^{0{,}502}],&
 T&=(n^{0{,}141},n^{0{,}143}].
 \end{split}
$$

$T$ es una familia de multiplicadores auxiliares. No se asignan clases a $T$. Para $E$ una banda pongo $s_E=\sum_{p\in E}1/p$ y $\sigma_E=\lim s_E$, el logaritmo de la razón de los extremos en exponentes. En $S,P$ tomo una clase $b_p$ por primo y su indicador $I_p$ en $I$. Defino
$$
 D=\sum_{r\in S} I_r,\qquad D_P=\sum_{p\in P}I_p,\qquad
 V=1_{\{D>0\}\,\cup\,\{D_P=1\}}.
$$
Para $m\ge1$ entero y $z\bmod m$, sean
$$
 X_{m,z}=\{x\in I:x\equiv z\bmod m\},\qquad
 T_m f(z)=\frac mn\sum_{x\in X_{m,z}}f(x).
$$
La cantidad que se intenta separar de cero es
$$
 \delta=\sum_{q\in Q}\frac1q\min_{z\bmod q} T_q V(z).
 \tag{1}
$$
La progresión original tiene términos $z+jq$ con $1\le z\le q$ y $0\le j<1+\lfloor(n-z)/q\rfloor$. Cada $p\in P$ acierta a lo sumo una vez, porque $pq>n$. Cada $r\in S$ acierta $n/(rq)+O(1)$ veces. El indicador $V$ solo cobra un sitio una vez en cada progresión. No se pide que las distintas progresiones de $Q$ sean disjuntas.

### 1.1. Las cuatro marcas

Fijo un entero $J\ge 2$, por ejemplo 3, y cualquier conjunto $H\subset I$ con $|H|\le n^{0{,}880}$. Pongo $L=n^{0{,}060}$ y
$$
 D_* = D\,1_{\{J\le D\le L\}\setminus H},\qquad
 a_e=2\,1_{\{J\le D\le L\}\setminus H}I_r I_s
 \quad(e=\{r,s\}\in\tbinom S2),\qquad
 A=\sum_e a_e=D_*(D_*-1).
$$
En la segunda banda se puede usar
$$
 b'_p=I_p1_{D_P=1},\qquad B=\sum_{p\in P}b'_p=1_{D_P=1}.
$$
En general se admite **cualquier** $0\le b'_p\le I_p1_{D_P=1}$ tal que $\mathbb EB\ge\beta$ para una constante fija $\beta>0$. En la elección anterior sirve $\beta=\sigma_P/2$ para $n$ grande, pues
$$
 \mathbb EB\ge \mathbb E D_P-\mathbb E D_P(D_P-1)
   =s_P-s_P^2+o(1)
$$
por el resto chino y $2\cdot0{,}4998<1$. Los datos $H,b'_p$ son comunes a todos los módulos de la prueba, y se pueden elegir tras ver todas las clases.

Para $t\in T$ se centra cada marca **en su propia clase módulo $t$**. Sea
$$
 m_t f(x)=\frac{\sum_{y\in X_{t,x}} f(y)}{|X_{t,x}|},\qquad
 f^t(x)=f(x)-m_t f(x).
$$
Las dos parejas de marcas forman los núcleos simétricos
$$
 \begin{split}
 C_t(x,x')&=\sum_{e,f\in\binom S2,\ e\cap f=\varnothing}
                    a_e^t(x)a_f^t(x'),\\
 E_t(y,y')&=\sum_{p,p'\in P,\ p\ne p'}(b'_p)^t(y)(b'_{p'})^t(y').
 \end{split}                                                     \tag{2}
$$
Se cuentan ambos órdenes de las etiquetas en cada núcleo. No se sustituye la segunda suma por el producto de los grados $D_P$.

### 1.2. Una suma sin elecciones de clases altas

Sea $\mathcal L\subset Q\times T$ cualquier conjunto con
$$
 \sum_{(q,t)\in\mathcal L}\frac1{qt}\ge \eta>0
$$
para una constante fija. Para $d=qt$ y $z\bmod d$ defino
$$
 F_{q,t}(z)=T_d A^t(z),\qquad G_{q,t}(z)=T_d B^t(z).
$$
Para cada $t$ se puede dar una lista $\mathcal F_t$ de a lo sumo $k$ polinomios enteros **no nulos**, de grado $\le k$ y altura $\le n^k$, con $k$ fijo. Se permite una máscara $0\le h_{q,t}(z)\le1$ que valga uno siempre que
$$
 F_{q,t}(z)\ge 1,\qquad G_{q,t}(z)\le-\beta/4,\qquad
 q\nmid f(z)\quad(f\in\mathcal F_t).
 \tag{3}
$$
Se puede tomar la indicadora de (3), o bien $h=1$. La segunda opción evita toda consulta local a las progresiones para definir la máscara.

Para cuatro sitios $x,x',y,y'$ **distintos dos a dos** escribo $g=\gcd(|x'-x|,|y-x|,|y'-x|)$. Formo la suma
$$
 \mathcal C(\mathcal L,h)=
 \sum_{\substack{x,x',y,y'\in I\\\text{distintos}}}
 \ \sum_{\substack{(q,t)\in\mathcal L\\qt\mid g}}
 \frac{(qt)^3}{t\,n^4}\,h_{q,t}(x\bmod qt)\,C_t(x,x')E_t(y,y').
 \tag{4}
$$
Hay a lo sumo un $q$ en la suma interior, pues $g<n$ y $q>\sqrt n$. Para ese $q$ hay a lo sumo tres $t$ distintos por $0{,}501+4\cdot0{,}141>1$. No se supone $g=qt$. La diferencia de dos de los sitios es $jtq$ con $0<|j|<n^{0{,}358}$. Ningún primo de $S\cup P$ puede dividirla. Esto vale incluso para cualquier primo $>n^{0{,}36}$ distinto de $q$. En particular, en estas subprogresiones cada recta $z+jtq=b_p\bmod p$ da a lo sumo un sitio.

**Teorema.** En toda sucesión de elecciones de las clases de $S,P$ con $\delta\to0$, para todo $n$ suficientemente grande en ella se tiene simultáneamente
$$
 \boxed{\qquad \mathcal C(\mathcal L,h)\ \gg_{\eta,\beta,J,k}\ \delta^{-2}.\qquad}
 \tag{5}
$$
La suma tiene signo y no se divide otra vez por el número de primos. No se necesita una velocidad para $\delta\to0$. Se admite cualquier dependencia de las listas y $\mathcal L$ con las clases. El §5 da también una variante en que se escoge **un solo multiplicador por $q$**, ya sin el peso $1/t$ y en otras escalas.

## 2. Qué masa tiene que atravesar las subprogresiones

### 2.1. Cuentas básicas y por qué se puede recortar

Para recordar la entrada de primos, la suma de $\log p$ sobre las potencias primas $p^j$ en $(m,2m]$ está acotada por $\log\binom{2m}m\le m\log 4$, contando la base una vez por potencia. Se suman los intervalos de extremos potencias de dos y se obtiene $\sum_{p^j\le x}\log p\ll x$, de donde $\pi(x)\ll x/\log x$ separando en $\sqrt x$. En la cuenta de factores de $\lfloor x\rfloor!$ se pueden cambiar los suelos a coste $O(x)$ y las potencias de orden $\ge2$ cuestan $O(x)$ por convergencia de $\sum_{m\ge2}\log m/(m(m-1))$. Por comparación con la integral de $\log x$ resulta $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La suma parcial con $1/\log x$ da $s_E=\sigma_E+O(1/\log n)$ en cada banda y también en cualquier banda de exponentes fijos positivos hasta uno.

Elijo $z_q$ que minimice (1) y escribo $D_Q=\sum_q1_{X_{q,z_q}}$. En particular $\mathbb E D_Q V=\delta$. Para todo residuo de cada $q$ se cumple $T_q D=s_S+O(q|S|/n)=\sigma_S+o(1)$ uniformemente, de modo que $\delta>0$ para $n$ grande. Además
$$
 \mathbb E D^2=O(1),\qquad \mathbb E D_Q^2\ll n^{0{,}004}.             \tag{6}
$$
La primera cuenta suma el error $O(1)$ por clase y por pareja mediante el resto chino. En la segunda, cada pareja de módulos altos comparte a lo sumo un punto, y la diagonal tiene $O(n)$ incidencias.

Utilizo la desigualdad finita [B-253, (1)](../copias_filas/informe.md), leída con su [dictamen](../../reviews/lectura_copias/informe.md). Para cualquier subconjunto de $m$ primos en $(U,2U]$, $U\ge2$ real, $n<U^3$, una clase por primo, grado $d_i$ en el sitio $i$ y $K=\lceil n/U^2\rceil$, esa desigualdad da
$$
 \sum_{i\in I}d_i(d_i-1)\min((d_i-2)_+,2K)\le24m^2\sqrt{mK}.
$$
Solo se usa esta versión truncada. Divido $S$ en $O(\log n)$ bandas de razón dos empezando en $n^{0{,}368}$ y recorto la última. En cada una $K\ge n^{0{,}262}$, $n<U^3$, $m\le2U$ y el lado derecho es $O(n^{1/2}U^{3/2})\ll n^{1{,}0535}$. Por tanto
$$
 \mathbb E D^3 1_{D\le L}\ll n^{0{,}0535+o(1)},\qquad
 \mathbb E D^2 1_{D>L}\ll n^{-0{,}0065+o(1)} .                          \tag{7}
$$
En la primera suma, cada grado de una banda está bajo $L<2K$ y su cubo está acotado por una constante por el término truncado más el grado. Se aplica $(\sum d_i)^3\le m_0^2\sum d_i^3$ con $m_0$ el número de bandas y los $d_i$ ahora los grados de banda en un mismo sitio. Para la segunda, en cada sitio con $D>L$ la banda de máximo grado tiene grado $d\ge D/m_0>L/m_0$ y el término truncado es $\gg d^2 L/m_0$. Se suman esas cotas pagando a lo sumo $O(m_0^3)$ y se divide por $L$.

De (6) y (7) por Cauchy se pierde $O(n^{-0{,}00125+o(1)})$ de $\mathbb E D D_Q$ en $D>L$. En $H$ con $D\le L$, por Hölder de exponentes $3,2,6$, se pierde
$$
 \ll n^{0{,}0535/3+0{,}004/2-0{,}120/6+o(1)}
       =n^{-1/6000+o(1)}.
$$
Los grados entre uno y $J-1$ cuestan a lo sumo $J\delta$. Resulta
$$
 \sum_{q\in Q}\frac1q T_q(D-D_*)(z_q)=o(1).
 \tag{8}
$$
En particular $T_qD_*(z_q)\ge 3\sigma_S/4$ salvo en una familia de masa recíproca $o(1)$. El recorte admite literalmente cualquier $H$ del tamaño indicado. No hemos supuesto acotación del segundo momento promedio de $D_Q$.

### 2.2. Centros en los dos lados de la raíz

Si $f$ es uno de los polinomios de (3), todo primo $q$ con $q\mid f(z_q)$ que acierta en $x$ divide $f(x)$. Fuera de a lo sumo $k$ raíces enteras hay $O_k(1)$ de esos primos por sitio, por $|f(x)|\le(k+1)n^{2k}$. Para la subfamilia $Q_f$ que satisface la congruencia, el soporte común con $D>0$ tiene tamaño a lo sumo $n\delta$. Así
$$
 \frac{\sigma_S}{2}\sum_{q\in Q_f}\frac1q
 \le\mathbb E D D_{Q_f}\ll_k \sqrt{\delta}+n^{0{,}369+0{,}502-1}
 \tag{9}
$$
por Cauchy fuera de las raíces y la cota trivial de los dos grados en ellas. Para cada $t$ se puede borrar la unión de sus listas a coste $o(1)$ uniforme en la masa de $q$. Esto incluye centros racionales de altura polinómica, dentro o fuera del intervalo.

Por la parte baja, si $w_P=\mathbb E(D_P-1)_+$, la masa $\phi$ de primos de $P$ con $p\mid f(b_p)$ satisface
$$
 \phi^2\ll_k w_P + n^{2\cdot0{,}4998-1}+n^{-0{,}4992}.
$$
En efecto, fuera de las raíces el segundo factorial de las clases alineadas es $O_k((D_P-1)_+)$ por el mismo argumento de divisores. Se cobran las raíces a coste $O_k(|P|^2/n)$ y se aplica el resto chino a todas las parejas, reponiendo la diagonal recíproca. Ocurre lo mismo en $S$ con sus exponentes. Esta observación, en la línea de [B-262, §2](../momento_filas/informe.md), aclara el papel de la pérdida en el ejemplo de un centro. No hace falta suponer $w_P\to0$ para (5).

## 3. Refinar la fila sin perder las dos señales

### 3.1. Criba que se emplea dos veces

Para frecuencias $\theta_i$ de la circunferencia separadas por $1/R$ y una sucesión $c_j$ en $M$ enteros consecutivos, se tiene, con $e(x)=\exp(2\pi\mathrm i x)$,
$$
 \sum_i\left|\sum_j c_j e(j\theta_i)\right|^2
       \le (R+13M)\sum_j|c_j|^2 .
$$
Tras trasladar los índices a $1,\ldots,M$, sean $U$ la suma trigonométrica y $J_i$ el arco de longitud $1/R$ centrado en $\theta_i$. Se acota $|U(\theta_i)|^2$ por su media cuadrática en $J_i$ más $\int_{J_i}2|U U'|$. Los interiores son disjuntos y Cauchy y Parseval dan la cota, pues $4\pi<13$. En particular, para primos $l\le R_0$,
$$
 \sum_l\frac1l\sum_{b\bmod l}
 \left|\frac{l}{M_0}\sum_{j\equiv b\ (l)} c_j
                 -\frac1{M_0}\sum_j c_j\right|^2
 \le \frac{R_0^2+13M}{M_0^2}\sum_j |c_j|^2                         \tag{10}
$$
con cualquier $M_0>0$. En efecto, por ortogonalidad aditiva el miembro izquierdo suma los cuadrados de Fourier en $h/l$ con $1\le h<l$, divididos por $M_0^2$. Son fracciones reducidas distintas. La cuenta reproduce la criba aditiva usada en [B-260, §2.1](../segmentos_crt/informe.md) sin utilizar allí ninguna conclusión sobre segmentos.

### 3.2. Una medida de prueba en las prolongaciones de $z_q$

Para cada $(q,t)\in\mathcal L$ y cada $z\bmod qt$ que reduce a $z_q$ módulo $q$, pongo masa $1/(qt^2)$. Escribo $\nu$ para esta medida en ternas $(q,t,z)$. Su masa es al menos $\eta$ y a lo sumo $s_Qs_T$. Los $t$ residuos $z$ son una subdivisión de la clase original. En cada uno el paso es $qt$ y la coordenada $z\bmod t$ identifica el subíndice por el resto chino.

Dentro de $X_{q,z_q}$ aplico (10) con $j$ el índice de los términos, $c_j=D_*(z_q+jq)$, $M_0=n/q$, $M=M_0+O(1)$ y $l=t$. Vale $\sum_j c_j^2\ll L M_0$ por el recuento uniforme de $D$, y $n^{2\cdot0{,}143}=o(M_0)$. Para cada $q$ obtengo
$$
 \sum_{t\in T}\frac1t\ \frac1t\sum_{z\equiv z_q\ (q)}
 |T_{qt}D_*(z)-T_qD_*(z_q)|^2\ll n^{-0{,}141} L=o(1).              \tag{11}
$$
Aquí y en adelante en esa suma $z$ recorre los residuos módulo $qt$. Un $1/t$ corresponde a la media de ellos, y el otro es el peso recíproco del multiplicador. El último se ha mayorado por $n^{-0{,}141}$ tras la criba. Por (8) y (11), salvo masa $\nu$ que tiende a cero, $T_{qt}D_*(z)\ge\sigma_S/2$.

Para $B$ aplico (10) directamente en $I$, con $M=M_0=n$, $l=t$. Reemplazar $T_tB$ por la media exacta $m_t B$ cuesta $O(t/n)$ por $0\le B\le1$. Así
$$
 \sum_{t\in T}\frac1t\,\mathbb E_{r\bmod t}|m_t B(r)-\mathbb EB|^2=o(1),
$$
donde $\mathbb E_{r\bmod t}$ es media uniforme. Al variar $z$ en los $t$ levantamientos de $z_q$ se usan exactamente esos $t$ residuos. Por tanto $m_tB(z)\ge 3\beta/4$ salvo otra masa $\nu$ despreciable. Además $m_t A(z)=O(1)$ siempre. En efecto el segundo factorial de $D$ en esa columna tiene media a lo sumo $s_S^2+O(t|S|^2/n+t/n)$ por $t<\min S$ y el resto chino.

En cambio, para $a=T_{qt}V(z)$, la identidad de subdivisión da
$$
 \int a\,d\nu\le \sum_{t\in T}\frac1t
                    \sum_{q\in Q}\frac1q T_q V(z_q)=s_T\delta .
$$
Por Markov retiro $a>4s_T\delta/\eta$. Retiro también las excepciones anteriores y las de (9) con sus listas por $t$. Queda masa al menos $\eta/2$. En toda ella $a>0$, pues $D_*$ tiene media de fila positiva y su soporte está en $V=1$. Escribiendo $d=qt$ y $m=T_dD_*(z)\ge\sigma_S/2$, Cauchy da
$$
 T_d A(z)\ge m^2/a-m\gg_{\eta}\delta^{-1}.
$$
Además $T_dB(z)\le a$, $T_d1(z)=1+O(d/n)$, de modo que
$$
 F_{q,t}(z)\gg_\eta\delta^{-1},\qquad G_{q,t}(z)\le-\beta/2 .
$$
La máscara vale uno en todas estas ternas para $n$ grande. Como cada terna retiene su peso en la suma sobre todos los residuos, la no negatividad demuestra
$$
 \sum_{(q,t)\in\mathcal L}\frac1t
 \mathbb E_{z\bmod qt} h_{q,t}(z) F_{q,t}(z)^2 G_{q,t}(z)^2
 \gg_{\eta,\beta}\delta^{-2}.                                        \tag{12}
$$
En particular se puede pasar la frontera de los productos también para $S$ al elegir los dos sitios de grado grande. El recuento directo por resto chino en la subprogresión no justificaría ese paso.

## 4. Retirar las coincidencias con error absoluto sumable

Este apartado no requiere $\delta\to0$. Todas las cotas son uniformes para los datos de §1. Escribo $R=0{,}645$, $\ell=0{,}060$, $\lambda=0{,}060$, $\theta=0{,}014$. En la variante de §5 el corte de grado será $L=n^\ell$ y se permitirá
$$
 a_e=2\,1_{\{J\le D\le L\}\setminus H}I_r I_s
                 \min(1,n^\lambda/(D-1))
$$
cuando $D\ge2$ y cero en otro caso. Por ahora esta expresión coincide con la original. Se cumple
$$
 A=D_*\min((D_*-1)_+,n^\lambda),\qquad A\le n^\lambda D .
$$
Sea $\langle Z\rangle=\sum_{q\in Q,t\in T}t^{-1}\mathbb E_{z\bmod qt} Z(q,t,z)$. Para abreviar pongo $F=F_{q,t}(z)$, $G=G_{q,t}(z)$, $d=qt$, $K=n/d$. Así $K^{-1}\le n^{R-1}$, $\langle 1\rangle\ll n^{0{,}502}$.

### 4.1. Segunda aplicación de la criba, ahora en las columnas de $t$

Para todo $f$ real en $I$ y $t$ fijo, la estimación (10) en cada columna $r\bmod t$ con $c_j=f^t(r+jt)$, $M_0=n/t$, $l=q$, da
$$
 \sum_{q\in Q}\mathbb E_{z\bmod qt}|T_{qt}f^t(z)|^2
   \ll (1+n^{2\cdot0{,}502}t/n)\,\mathbb E f^2 .
$$
Se usa que la media de cada columna es cero, que la suma de las normas cuadráticas de las columnas antes de dividir por $n$ no supera $\sum_I f^2$ y que $q\nmid t$. La restricción $z\bmod q$ equivale a una clase de $j$ porque $t$ es invertible módulo $q$. Se paga una media $1/t$ por las columnas y otro $1/t$ al incorporar el peso de $\langle\cdot\rangle$. Con $\mu=2\cdot0{,}502+0{,}143-1=0{,}147$ resulta
$$
 \langle F^2\rangle\ll n^{\mu+2\lambda},\qquad
 \langle G^2\rangle\ll n^{\mu}.                                       \tag{13}
$$
Aquí usamos (6), $A\le n^\lambda D$ y $B\le1$. Centrar en todo $I$ y dejar las frecuencias de denominador $t$ podría costar una repetición por cada $q$.

### 4.2. Etiquetas y sitios dentro de cada pareja

En una clase $X=X_{d,z}$ escribo $T f=K^{-1}\sum_{x\in X} f(x)$ solo en los cálculos de este apartado. Pongo
$$
 \alpha(x)=\sum_e |a_e^t(x)|,\qquad
 \gamma(x)=\sum_p |(b'_p)^t(x)| .
$$
Cada $I_r$ con $r\in S\cup P$ satisface $T I_r\le1/r+1/K$, y $m_t I_r\ll1/r$ por invertibilidad y $t r=o(n)$. Además $T D\le s_S+|S|/K\ll n^\theta$ con $\theta=(R+0{,}369-1)_+$. Así
$$
 \begin{split}
 \alpha&\ll n^{\ell+\lambda},\qquad T\alpha\ll n^{\lambda+\theta},
     \qquad \gamma\le 2,\\
 U&:=\max_{r\in S}\sum_{e\ni r} T|a_e^t|
    \ll n^\lambda(n^{-0{,}368}+1/K),\\
 V'&:=\max_{p\in P} T|(b'_p)^t|\ll1/K .
 \end{split}                                                          \tag{14}
$$
En efecto $\sum_{e\ni r}a_e\le2n^\lambda I_r$, y para $P$ se tiene $p>K$ ya desde la progresión original. Se ha cobrado el centrado por suma de módulos. No se restringe la posición de las clases ni la forma de $H$.

Defino
$$
 P_A=K^{-2}\sum_{x\ne x'\in X} C_t(x,x'),\qquad
 P_B=K^{-2}\sum_{y\ne y'\in X} E_t(y,y').
$$
Al pasar de $F^2$ a $P_A$, las parejas que repiten una etiqueta cuestan a lo sumo
$$
 \sum_{r\in S}\left(\sum_{e\ni r}T|a_e^t|\right)^2\le2U\,T\alpha.
$$
Borrar la diagonal $x=x'$ en el resto cuesta $\le K^{-1}T(\alpha^2)$. En $P_B$ se procede igual con $V',\gamma$. Se deduce
$$
 |P_A-F^2|\ll n^{-0{,}161},\qquad |P_B-G^2|\ll n^{-0{,}355}.             \tag{15}
$$
El primer exponente es $R-1+\ell+2\lambda+\theta$. La parte de etiquetas de $S$ solo cuesta $O(n^{-0{,}221})$. En consecuencia
$$
 \langle|P_A P_B-F^2G^2|\rangle
 \ll n^{-0{,}161+\mu}+n^{-0{,}355+\mu+2\lambda}
                  +n^{0{,}502-0{,}161-0{,}355}\ll n^{-0{,}014}.          \tag{16}
$$

### 4.3. Coincidencias entre las dos parejas

Sean
$$
 R_A(x)=K^{-1}\sum_{x'\in X,\ x'\ne x} C_t(x,x'),\qquad
 R_B(x)=K^{-1}\sum_{y'\in X,\ y'\ne x} E_t(x,y').
$$
Si $\Psi$ es $K^{-4}$ por la suma de $C_t(x,x') E_t(y,y')$ en cuatro sitios distintos de $X$, la inclusión y exclusión exacta es
$$
 \Psi=P_A P_B-\frac4K T(R_A R_B)
           +\frac{2}{K^4}\sum_{x\ne x'\in X} C_t(x,x')E_t(x,x').
 \tag{17}
$$
Hay cuatro formas de identificar un sitio de la primera pareja con uno de la segunda y dos biyecciones que identifican los dos sitios. No puede haber otras intersecciones entre esas cuatro igualdades porque ya se retiraron las diagonales internas.

Para un $e$ fijo la contracción con todas las otras parejas de etiquetas daría $F$. Retirar las que tocan $e$ cuesta a lo sumo $2U$ y retirar $x$ en el resto cuesta $\le\alpha(x)/K$. De modo análogo para la otra contracción,
$$
 \begin{split}
 |R_A(x)|&\le \alpha(x)(|F|+2U+\alpha(x)/K)
              \le \alpha(x)(|F|+O(n^{-0{,}235})),\\
 |R_B(x)|&\le \gamma(x)(|G|+V'+\gamma(x)/K)
              \le \gamma(x)(|G|+O(n^{-0{,}355})).
 \end{split}
$$
Los cuadrados de los paréntesis satisfacen las mismas cotas de (13), pues $0{,}502-2\cdot0{,}235<\mu+2\lambda$ y $0{,}502-2\cdot0{,}355<\mu$. Así el módulo del segundo término de (17), sumado con $\langle\cdot\rangle$, cuesta por (14) y Cauchy
$$
 \ll n^{R-1+\lambda+\theta} n^{\mu+\lambda}
       =n^{-0{,}074}.
$$
El tercero está acotado puntualmente por $2K^{-2}(T(\alpha\gamma))^2$ y cuesta en total $O(n^{0{,}502+2(R-1+\lambda+\theta)})=O(n^{-0{,}060})$. Por (16) queda
$$
 \boxed{\quad \langle|\Psi-F^2G^2|\rangle\ll n^{-0{,}014}.\quad}        \tag{18}
$$
Se puede restringir a $\mathcal L$ y multiplicar por cualquier máscara de módulo $\le1$. En la suma de $\Psi$ los cuatro sitios determinan el residuo $z$ exactamente cuando $d\mid g$, y $K^{-4}/(td)=d^3/(tn^4)$. Esto recupera (4) y, por (12), demuestra (5).

## 5. Elección libre de un multiplicador por primo alto

Hay otra forma de aprovechar el conflicto, que evita promediar en $t$. Elijo cualquier $Q'\subset Q$ con $\sum_{q\in Q'}1/q\ge\eta$ y, para cada $q\in Q'$, un entero
$$
 1\le t_q\le n^{0{,}631}/q.
$$
Puede ser compuesto y elegirse tras observar todos los datos. Mantengo $\ell=0{,}060$ y uso el recorte de §4 con $\lambda=0{,}020$. En (3) exijo ahora una lista de polinomios **común** para todos los $q$. Exijo las demás condiciones del §1 con estas modificaciones. Sustituyo (4) por
$$
 \mathcal C_*=\sum_{\substack{x,x',y,y'\in I\\\text{distintos}}}
      \sum_{\substack{q\in Q'\\qt_q\mid g}}
 \frac{(qt_q)^3}{n^4}\,h_{q,t_q}(x\bmod qt_q)\,
       C_{t_q}(x,x') E_{t_q}(y,y').
$$
Si $\delta\to0$, entonces
$$
 \mathcal C_*\gg_{\eta,\beta,J,k} (\delta+n^{-0{,}020})^{-2}.       \tag{19}
$$
Para $t_q=1$ en todo $Q'$ vale incluso $\mathcal C_*\gg_{\eta,\beta,J,k}\delta^{-2}$ con las marcas originales sin reducción de peso ($\lambda=0{,}060$). En las dos variantes las cuatro posiciones y las seis etiquetas siguen siendo distintas. Ahora las diferencias pueden contener factores de $S$.

**Prueba de la señal.** Cada levantamiento de $z_q$ tiene masa $1/(qt_q)$. En toda clase de $d=qt_q$ tenemos
$$
 T_dD=s_S+O(d|S|/n)=\sigma_S+o(1).
$$
En el extremo $d=n^{0{,}631}$ se usa $|S|\ll n^{0{,}369}/\log n$. Todos los $t_q$ son menores que $\min S$. La pérdida al cambiar a $D_*$ promediada en los levantamientos está acotada por (8), usando la identidad exacta de subdivisión para cada $q$. En consecuencia $T_d D_*\ge \sigma_S/2$ salvo masa $o(1)$. Sigue siendo $m_{t_q} A=O(1)$ por el resto chino. Como $\mathbb EB\ge\beta$ y $B\le1$, al menos una fracción $\beta/3$ de las columnas de cada $t_q$ tiene $m_{t_q} B\ge\beta/2$ para $n$ grande, por la diferencia de a lo sumo uno entre sus tamaños. Cada levantamiento usa una columna distinta.

Por (9) suprimo los $q$ de la lista común a coste $o(1)$. Por Markov suprimo $a=T_dV(z)>12\delta/(\eta\beta)$ a coste $\le\eta\beta/12$. Queda masa al menos $\eta\beta/6$ donde $G\le-\beta/4$ y $m=T_dD_*(z)\ge\sigma_S/2$. En un sitio con $u=D_*\ge2$ vale
$$
 u\min(u-1,n^\lambda)\ge \frac{u^2}{2(1+u/n^\lambda)} .
$$
Por Cauchy en el soporte de $D_*$ se sigue
$$
 T_d A\ge\frac{m^2}{2(a+m n^{-\lambda})}
             \gg_{\eta,\beta}(\delta+n^{-\lambda})^{-1}.
$$
Aquí $m=O(1)$ por el recuento uniforme de $D$. Restar la media de columna cuesta $O(1)$. En la opción $t_q=1$ sin reducción del peso sirve directamente $T_d A\ge m^2/a-m$ como en §3. Así queda el análogo de (12) en cada caso, con peso uno en vez de $1/t$ y el nuevo miembro derecho.

**Prueba de los errores.** En $\langle\cdot\rangle$ se suma ahora sobre $q\in Q'$ con $t=t_q$ y peso uno. Escribo $R=0{,}631$ para la variante adaptativa y $R=0{,}502$ para $t_q=1$. En ambos casos $\theta=0$. Para dominar las energías basta sumar en todos los pares $q\in Q$, $1\le t\le n^R/q$. Hay $O(n^R)$ por la masa de $Q$. Para $t$ fijo se usa (10) en cada columna con $q\le n^R/t$. El factor por $t$ de §4.1 pasa a $O(1+n^{2R-1}/t)$. Sumando para $t\le n^{R-0{,}501}$ queda $O(n^\mu\log n)$, con $\mu=2R-1$ y $R-0{,}501\le\mu$. Para $t=1$ se puede quitar el logaritmo. Esto da (13) con ese factor adicional a lo sumo.

Para explicitar toda la contabilidad sean $\varepsilon=R-1$, $u=\lambda+\max(-0{,}368,\varepsilon)$ y $v=\max(u,\varepsilon+\ell+\lambda)$. Los exponentes de $U$ y del error en el paréntesis que acompaña a $\alpha(x)$ en $R_A(x)$ son $u,v$ respectivamente. El error en $P_A$ tiene exponente $\Delta_A=\lambda+v$ y el de $P_B$ tiene $\varepsilon$. En los dos casos $R+2v\le\mu+2\lambda$ y $R+2\varepsilon\le\mu$, por lo que las energías de los paréntesis quedan cubiertas por el mismo argumento de §4.3. La tabla da los exponentes en milésimas, sin el logaritmo.

| Variante | $u$ | $v$ | $\Delta_A$ | $\Delta_A+\mu$ | $\varepsilon+\mu+2\lambda$ | $R+\Delta_A+\varepsilon$ | $\varepsilon+\mu+2\lambda$ en (17) | $R+2(\varepsilon+\lambda)$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Adaptativa | −348 | −289 | −269 | −7 | −67 | −7 | −67 | −67 |
| Unidad | −308 | −308 | −248 | −244 | −374 | −244 | −374 | −374 |

Las cinco columnas finales corresponden en orden a los tres costes de (16) y los dos de (17). Por tanto la suma de errores absolutos es $O(n^{-0{,}007}\log n)$ o $O(n^{-0{,}244})$, respectivamente. El peso de cada cuaterna se recupera ahora de $K^{-4}/d=d^3/n^4$. Esto prueba (19) y la variante de unidad.

## 6. Consecuencia exacta para la cobertura

Sea $W_{SPQ}=\sum_{x\in I}(D(x)+D_P(x)+D_Q(x)-1)_+$, donde ahora las clases de $Q$ son las efectivamente elegidas. En cada sitio el sumando es al menos $D_Q V$. Por (1)
$$
 W_{SPQ}/n\ge\mathbb E D_Q V\ge\delta .
$$
Por ello bajo pérdida sublineal en las tres bandas son necesarias (5) y (19). Más explícitamente, para cualquier elección admisible de marcas y máscaras de §1, la cantidad
$$
 Z(q,t)= q\,\mathbb E_{z\bmod qt} h_{q,t}(z)\Psi(q,t,z)
$$
tiende a $+\infty$ en probabilidad para la medida proporcional a $1/(qt)$ sobre $Q\times T$ si $\delta\to0$. Si $Z$ se mantuviese por debajo de una constante en una subfamilia de masa positiva a lo largo de una subsucesión, se tomaría esa subfamilia como $\mathcal L$ en (5), pues $\mathcal C=\sum_{\mathcal L} Z(q,t)/(qt)$. Hay una conclusión análoga para el mínimo en $t_q$ de la variante adaptativa por (19).

Bastaría probar que en toda sucesión hipotética con $W_{SPQ}=o(n)$ se puede encontrar en una subsucesión una elección admisible con parámetros fijos tal que $\mathcal C=O(1)$, o incluso $\mathcal C=o(\delta^{-2})$. Bastaría también la cota análoga con el miembro derecho de (19). Por extracción se obtendría entonces $W_{SPQ}\ge c n$ uniformemente para algún $c>0$ y $n$ grande. En efecto, la negación de este último enunciado permite escoger $n$ crecientes con pérdida relativa tendente a cero.

Para precisar la ganancia condicional, tomo $\tau=\exp(-1-c/2)<1/e$. Las tres bandas están dentro de $(n^\tau,n]$, pues $1/e<0{,}368$ ya por $\sum_{j=0}^6 1/j!>125/46$. Con una clase por primo de ese intervalo, el número total de incidencias es $n(\log(1/\tau)+o(1))$ por §2.1, incluyendo el error $O(\pi(n))=o(n)$ de los suelos. El exceso total domina a $W_{SPQ}$, de modo que habría al menos $(c/2-o(1))n$ huecos. Por monotonía del conjunto de primos disponibles se obtendría $\limsup\varepsilon_n\le \tau$. **Falta la cota superior para datos libres.** Con solo (13), $|G|\ll1$ y (18) se llega a $O(n^{0{,}267})$, que no basta para una divergencia arbitrariamente lenta.

### 6.1. Una prueba alternativa que solo consulta las clases de $P$

La necesidad de muchos cruces entre los propios primos altos permite eliminar de otro modo las etiquetas auxiliares de $S$. En este criterio no se elige ninguna clase alta, ni se mira $S$ al calcular el estadístico. Sean $B=1_{D_P=1}$ y $\rho>0$. Con $\mathcal L,\mathcal F_t$ como en §1, defino para cada sitio
$$
 \begin{split}
 d_q(x;\rho)&=\sum_{t:(q,t)\in\mathcal L}\frac1t
    1_{\{T_q B(x)\le\rho,\ T_{qt}B(x)\le\rho,\ m_t B(x)\ge\beta/2,\
                 q\nmid f(x)\ \text{para todo }f\in\mathcal F_t\}},\\
 M_\rho(x)&=\sum_q d_q(x;\rho),\qquad
 X_\rho(x)=\sum_{q\ne q'} d_q(x;\rho)d_{q'}(x;\rho).
 \end{split}
$$
$T_d B(x)$ se evalúa en el residuo de $x$. El orden de los dos primos se cuenta. Se suman **todas** las clases deficientes sin escoger una por primo. Cada pareja de clases de primos distintos se puede cruzar en un solo sitio, por $qq'>n$.

Si $\delta\to0$, hay constantes $C,c>0$ dependientes solo de las bandas y los parámetros fijos tales que, con $\rho=C\delta$, para **todo** $H$ de tamaño $\le n^{0{,}880}$ existe $U\subset I\setminus H$ con
$$
 |U|\le C\delta^2 n,\qquad
 M_\rho(x)\ge c/\delta\ (x\in U),\qquad
 \frac1n\sum_{x\in U} X_\rho(x)\ge c .                                 \tag{20}
$$
Las tres conclusiones también valen con la versión más sencilla que solo comprueba $T_q B(x)\le\rho$ y asigna peso uno por $q$ en cualquier subfamilia de masa recíproca fija positiva. Bajo $W_{SPQ}=o(n)$ se puede usar incluso $B=1_{D_P>0}$ en (20), sustituyendo $\delta$ por $W_{SPQ}/n$. Así se cobra el sitio entero aunque varios colores de $P$ lo ocupen.

**Demostración.** En la prueba de §3, además de acotar $T_{qt}V$, pido $T_q V(z_q)\le C\delta$. Su integral para $\nu$ es a lo sumo $s_T\delta$, luego con $C$ suficientemente grande queda masa $\ge\eta/4$ de ternas favorables. En cada una se cumplen las condiciones de $d_q$, y $T_{qt}D_*(z)\ge\sigma_S/2$. Considero durante la prueba
$$
 Y(x)=\sum_q d_q(x;\rho) 1_{X_{q,z_q}}(x).
$$
Entonces $\mathbb E YD_*\ge \eta\sigma_S/8$ por la normalización exacta $1/(qt^2)$ de los levantamientos. A la vez $Y\le s_T D_Q$ da $\mathbb E Y1_{\{D_*>0\}}\le s_T\delta$. Por Cauchy y (6),
$$
 \mathbb E Y^2 1_{\{D_*>0\}}\ge c_0>0.
$$
Los términos con $Y\le c_1/\delta$ contribuyen como máximo $c_1s_T$, que hago menor que $c_0/2$. Tomo $U=\{D_*>0,\ Y>c_1/\delta\}$. Tiene tamaño a lo sumo $s_T\delta^2 n/c_1$ y es ajeno a $H$. En él $M_\rho\ge Y$ y $X_\rho\ge M_\rho^2-s_T M_\rho\ge M_\rho^2/2$ para $n$ grande, lo que prueba (20) ajustando las constantes. Es importante retirar el caso $q=q'$ antes de interpretar el número de cruces.

Para la versión sin $t$ uso $\mathcal L=Q'\times T$ y aumento las incidencias, salvo un factor permanente $s_T$, al olvidar todas las pruebas excepto la primera. Para la versión con la unión de $P$ tomo las clases efectivas de $Q$, sustituyo $V$ por $1_{\{D+D_P>0\}}$ y uso $\mathbb E D_QV\le W_{SPQ}/n$. El argumento de §§2 y 3 solo usa esta desigualdad, $B\le V$, $0\le B\le1$ y $\mathbb EB\ge\beta$. El resultado sigue, sin suponer una cota sobre $\mathbb E D_P D_Q$.

**Cómputo y límite del criterio.** Fijado $\rho$, basta para probar una cota superior retirar los $\lfloor n^{0{,}880}\rfloor$ mayores valores de $X_\rho$ y sumar los siguientes $\lceil C'\rho^2 n\rceil$, para cualquier $C'$ fijo suficientemente grande. Haría falta que esa suma fuese $o(n)$ cuando $\rho\to0$, al menos para una elección admisible de las pruebas en cada sucesión hipotética. En esta formulación se puede olvidar la condición sobre $M_\rho$. Si se usa (20) con $\rho=C\delta$, basta $C'\ge1$ después de tomar $C\ge1$ común. La dependencia de la escala se puede quitar probando esta cota para toda sucesión $\rho\to0$. El criterio detecta la concentración de **dos** clases deficientes distintas de $Q$ en muy pocos sitios. Un recuento de clases deficientes por separado no registra dónde se cruzan.

### 6.2. Una sola clase en el primer extremo de cada pareja y borrados locales

Se puede reforzar (20) sin volver a elegir toda la familia de clases altas. Para cada $q,t$ y **cada** clase $z\bmod qt$ permito borrar arbitrariamente
$$
 E_{q,t,z}\subset X_{qt,z},\qquad |E_{q,t,z}|\le n^{-0{,}061} n/(qt).
$$
En la suma de $d_q(x;\rho)$ solo mantengo el término $t$ si $x\notin E_{q,t,x\bmod qt}$. Se evalúan las pruebas de densidad antes del borrado. Los conjuntos se pueden elegir tras ver los datos, de forma distinta en cada clase. Con los pesos reducidos, abrevio $d_q(x)=d_q(x;\rho)$.

Para el mismo tipo de $U$ que en (20), con constantes ajustadas, se cumple
$$
 \begin{split}
 c n
 &\le \Phi(U):=
  \sum_q\max_{z\bmod q}
    \sum_{q'\ne q}\max_{x\in U\cap X_{q,z}} d_q(x)d_{q'}(x)\\
 &\le \sum_{q\ne q'}\max_{x\in U}d_q(x)d_{q'}(x)
  \ \le\ \sum_{x\in U} X_\rho(x).
 \end{split}                                                          \tag{22}
$$
El máximo vacío vale cero. En consecuencia quedan $\gg n$ parejas distintas de primos altos, cada una con dos filas deficientes que se cruzan dentro de $U$. Se pueden incluso retirar $o(n)$ parejas prescritas en (22), pues cada una cuesta a lo sumo $s_T^2$. Por ejemplo se pueden pedir $|q-q'|>n^{0{,}497}$, excluyendo a lo sumo $O(n^{0{,}502+0{,}497})$ parejas.

En efecto, la disminución de $\mathbb E YD_*$ por los borrados locales es a lo sumo
$$
 \frac1n\sum_{(q,t)\in\mathcal L}\frac1t
    \sum_{\substack{z\bmod qt\\ z\equiv z_q\ (q)}} L |E_{q,t,z}|
    \le n^{-0{,}001}s_Qs_T=o(1).
$$
Se repite la prueba de (20) con el nuevo $Y$ y se obtiene $\sum_{x\in U}Y(x)^2\gg n$, mientras que la contribución con los dos primos iguales es $\le s_T\sum_{x\in U}Y(x)\le s_T^2\delta n=o(n)$. Para cada pareja distinta el factor $1_{X_{q,z_q}}1_{X_{q',z_{q'}}}$ restringe a lo sumo a un solo sitio. Se conserva $z_q$ y se mayoran las posibilidades del segundo extremo por el máximo en $U\cap X_{q,z_q}$. Tomando finalmente el máximo en el primer residuo se obtiene la primera desigualdad. Las otras dos se siguen de la no negatividad. La prueba vale también para $B=1_{D_P>0}$ con el cambio de escala de §6.1.

Las desigualdades pueden ser estrictas ya en una instancia finita del cálculo de parejas. Con $n=301$, $P=\{17\}$, $b_{17}=1$, $Q=\{29,31,37\}$, $T=\{2,3\}$, $U=\{2,12,\ldots,292\}$, se pide que la fila de $q$ evite $B$ y que haya $B$ en la columna de $t$. Así se exige evasión exacta, con listas vacías. De cada subfila admisible $w\bmod qt$ quito el sitio de índice $(q+z+3w)\bmod |X_{qt,w}|$ por orden creciente desde cero, donde $0\le z<q$ y $w\equiv z\bmod q$, $0\le w<qt$. En unidades de $1/36$ el máximo real de cruces orientados en $U$ usando una sola clase por cada $q$ es 62, frente a 75 en $\Phi$, 120 con el máximo por pareja y 362 con la suma por sitio. Se enumeran las 33 263 elecciones. Son bandas pequeñas para comparar las cuatro cuentas, sin pretensión de modelar el límite de exponentes.

## 7. Ensayos que separan casos

### 7.1. Comprobación en clases bajas independientes

Tomo las clases de $P$ independientes y uniformes y $B=1_{D_P=1}$. Para todo $x$ la esperanza de $B(x)$ respecto a esas elecciones es
$$
 \lambda_P=\sum_{p\in P}\frac1p\prod_{p'\in P\setminus\{p\}}(1-1/p')
             \ge s_P-s_P^2 .
$$
Con probabilidad $1-o(1)$ para **todas** las clases de $d=qt$ consideradas en §§1 y 5, simultáneamente,
$$
 T_d B(z)=\lambda_P T_d1(z)+O(K^{-1/2}\log n).
 \tag{21}
$$
La estimación sirve para los sitios con exactamente un color, cuyos indicadores en distintas posiciones pueden depender entre sí.

Para demostrarla fijo una fila de $M=K+O(1)$ sitios. Al revelar las clases una por una sigo la esperanza condicional del número de sitios con exactamente un color. Cada $p$ puede afectar a lo sumo un sitio de la fila, pues $p>K$ y $p\nmid d$. Comparo, en el paso de $p$, la esperanza condicional dada su clase con la que se tendría omitiendo $p$ y promediando los colores futuros. La diferencia $V_p$ vale cero salvo en un suceso de probabilidad a lo sumo $M/p$ y tiene módulo $\le1$. El incremento de la esperanza condicional es $Y_p=V_p-\mathbb E(V_p\mid\text{pasado})$. Tiene módulo $\le2$ y segundo momento condicional $\le M/p$. Para $|\theta|\le 1/2$ se tiene $\exp(\theta Y_p)\le1+\theta Y_p+\theta^2Y_p^2$, por la serie exponencial en $[-1,1]$. Iterando expectativas condicionales se obtiene
$$
 \mathbb E\exp(\theta\sum_pY_p)\le\exp(\theta^2 M s_P).
$$
Tomando ambos signos de $\theta$ con módulo una constante pequeña por $(\log n)/\sqrt M$ y aplicando Markov, la probabilidad de error $>\sqrt M\log n$ es $\le2\exp(-c_2\log^2 n)$ con $c_2>0$. Hay solo una cantidad polinómica de ternas $q,t,z$. Una unión de sucesos da (21). El argumento usa exposición de las clases, como en [B-73](../extension/informe.md), y aquí aprovecha la cota de un sitio por color.

Al sumar sobre los $q$ residuos de una columna de $t$ y dividir por su tamaño se obtiene $m_t B=\lambda_P+O(K^{-1/2}\log n)$ para cada par $q,t$. Por tanto $\sup|G|^2\ll n^{R-1}\log^2 n$. Por (13) y (18) en el régimen principal,
$$
 \langle|\Psi|\rangle\ll n^{-0{,}014}+n^{-0{,}355+0{,}267}\log^2 n=o(1).
$$
En §5 los exponentes respectivos del segundo término pasan a $-0{,}369+0{,}302$ y $-0{,}498+0{,}124$, con a lo sumo un logaritmo más. Estas conclusiones son uniformes en las elecciones de $S,H,\mathcal L,h$ incluso si se hacen tras observar $P$. También $M_\rho=0$ para $\rho\to0$, usando (21) con $d=q$. La fila completa ya excluye la evasión en este modelo. La comprobación de la suma de cuatro sitios examina además su normalización y el efecto del borrado de las diagonales. No decide el régimen de pérdida sublineal en $P$.

### 7.2. Lo que permiten los ejemplos aritméticos

**El centro único.** Si $b_p=z_q=0$ como residuos, no hay encuentros de $P$ con $Q$ dentro de $I$ porque $pq>n$. Sin embargo $D_P\le2$ porque $3\cdot0{,}4992>1$. Así $w_P=s_P^2/2+o(1)$ por el resto chino. Mover el centro a un entero $x_0\in I$ hace que las $|P||Q|$ parejas se encuentren en **un** sitio, que carece de color único de $P$ si $|P|\ge2$. Aquí $|P||Q|\gg n^{0{,}4992+0{,}501}$ usando las masas recíprocas. El coste interno sigue siendo lineal por §2.2.

**Muchas filas disjuntas vacías sin centro algebraico de masa fija.** En esta construcción uso todo el dominio de la ficha, $P=(n^u,n^v]$, $1/e<u<v<1/2$, $Q=(n^a,n^b]$, $1-u<a<b<2/3$. Fijo $0<\zeta<u+a-1$ y escojo cualesquiera $N=\lfloor n^\zeta\rfloor$ primos de $Q$. Existen clases en esos primos con filas disjuntas y una clase en cada $p\in P$ que evita **todos** sus sitios. Se pueden hacer simultáneamente $w_P\gg1$ y la siguiente exclusión. Ningún polinomio primitivo entero no nulo de grado $\le\log n$ y altura $\le n^{\log n}$ contiene $\lceil\log^4 n\rceil$ de las clases elegidas de una misma banda entre sus raíces modulares.

Elijo las $N$ clases altas uniformes e independientes. El número esperado de intersecciones entre sus filas es a lo sumo $n^{1+2\zeta-2a}=o(1)$ por $\zeta<u+a-1$ y $2u<1$. Sean o no disjuntas, su unión excluye a lo sumo $N(n^{1-a}+1)=o(n^u)$ residuos por $p$. Elijo las clases de $P$ independientes y uniformes en los residuos restantes. La evasión es exacta.

Hay $\exp(O(\log^3 n))$ polinomios en la prueba anterior. Cada polinomio primitivo permanece no nulo módulo cada primo, luego para cada clase la probabilidad de incidencia es $\le2(\log n)/p$ en la banda baja condicionalmente y $\le(\log n)/q$ en la alta antes de elegir la baja. En cualquiera de ellas la suma de probabilidades es $O(\log n)$ por las masas recíprocas. Para $h=\lceil\log^4 n\rceil$, por independencia en cada etapa la probabilidad de $h$ o más aciertos se acota por $(C_3\log n)^h/h!$, sumando los subconjuntos de tamaño $h$. La unión sobre los polinomios y las dos bandas todavía tiene probabilidad $o(1)$. Un factor de contenido no primitivo de altura $n^{O(1)}$ añade solo $O(1)$ primos en estas bandas.

Para comprobar el coste interno, condicionado en las filas altas, en cada sitio la probabilidad de que ningún otro color de $P$ acierte, dados dos aciertos de colores distintos posibles, es $\ge\prod_{p\in P}(1-2/p)\ge e^{-4s_P}$ para $n$ grande. En toda elección se cumple
$$
 \sum_{x\in I}\binom{D_P(x)}2=(s_P^2/2+o(1))n
$$
uniformemente porque $2v<1$. Al sumar sobre los sitios y las parejas se deduce que la esperanza del número de sitios de grado exactamente dos es $\gg n$. Como esa variable es $\le n$, con probabilidad acotada inferiormente por una constante positiva es $\ge c_4 n$ para cierto $c_4>0$. Esto es compatible con los dos sucesos de probabilidad $1-o(1)$ anteriores. El ejemplo deja fuera dos exigencias de la casi cobertura, la masa recíproca de las filas elegidas es $o(1)$ y la pérdida de $P$ es lineal.

**Muchos aciertos, pocos sitios, ningún color único y varios centros.** Vuelvo a las bandas del §1. Fijo cualquier $q\in Q$ y una clase, y en su fila tomo $m=\lfloor n^{0{,}2}\rfloor$ sitios distintos. Para cada $p\in P$ elijo independientemente uno de ellos con probabilidad $1/m$ y uso su residuo. Se producen $|P|$ aciertos de parejas en esa fila, todos en esos $m$ sitios, pues $pq>n$. Con probabilidad $1-o(1)$ la masa recíproca asignada a cada sitio está entre $s_P/(2m)$ y $3s_P/(2m)$. En efecto la suma de las varianzas de las $m$ masas es $\le\sum_{p\in P}p^{-2}=O(n^{-0{,}4992})$ y Chebyshev da coste $O(m^2n^{-0{,}4992})$. En ese suceso cada sitio recibe al menos dos colores, por $n^{-0{,}4992}=o(1/m)$. Hay $m=o(n/q)$ sitios y ningún color único. Tampoco hay centro polinómico de masa fija en $P$. Para un polinomio no nulo de grado $\le k$ y altura $\le n^k$, las raíces enteras aportan $O_k(1/m)$ de masa y los demás sitios aportan en total $O_k(m n^{-0{,}4992})$ por la cuenta de divisores de §2.2. Es una cota simultánea para todos esos polinomios.

De nuevo se puede asegurar $w_P\gg1$. Fuera de los $m$ sitios, en cada $x$ hay a lo sumo $2m$ primos posibles que aciertan, pues cada diferencia no nula $x-x_i$ admite a lo sumo dos divisores primos de $P$. Cada uno acierta con probabilidad $1/m$ porque los $m$ sitios son distintos módulo cada $p$. Condicionados dos aciertos en $x$, los restantes faltan con probabilidad $\ge(1-1/m)^{2m}\ge e^{-4}$ para $m\ge2$. La masa de parejas en los $m$ sitios es a lo sumo $\binom{|P|}2=o(n)$, pues cada pareja acierta allí a lo sumo una vez. Fuera de ellos siguen quedando $\gg n$ parejas por el resto chino. Igual que en el ejemplo anterior la esperanza del número de sitios de grado dos es $\gg n$, lo que permite combinar las dos propiedades. Este último ejemplo afecta a una sola clase alta. El contraste con la cifra $|P|$ de parejas explica la necesidad de usar sitios o colores únicos cuando se intenta interpretar la pérdida.

### 7.3. Primer paso siguiente, una prueba local calculada con $P$

Una consecuencia unidimensional de (22) evita buscar también el conjunto $U$. Uso aquí
$$
 M_\rho^0(x)=\#\{q'\in Q:T_{q'}B(x)\le\rho\},\qquad B=1_{D_P=1}.
$$
Fijado $H$ de tamaño $\le n^{0{,}880}$, defino
$$
 R_\rho(q)=\frac qn
 \max_{\substack{z\bmod q\\T_qB(z)\le\rho}}
 \ \min_{\substack{E\subset X_{q,z}\\|E|\le n^{-0{,}061}n/q}}
 \#\left\{q'\in Q\setminus\{q\}:
 \begin{array}{l}
  \exists x\in X_{q,z}\setminus(H\cup E),\\
  M_\rho^0(x)\ge 1/\rho,\ T_{q'}B(x)\le\rho
 \end{array}\right\}.
 \tag{23}
$$
El máximo vacío vale cero. Si $\delta\to0$, $\rho\to0$ y $\delta=o(\rho)$, para cada $\eta_0>0$ existe $c_{\eta_0}>0$ tal que, eventualmente y para todo $H$,
$$
 \sum_{q:R_\rho(q)\le c_{\eta_0}}\frac1q<\eta_0 .                       \tag{24}
$$
Esto pide muchos compañeros **distintos** en sitios donde coinciden muchas filas deficientes, incluso después de que se borren los sitios más útiles de cada fila.

En efecto, si la subfamilia $Q'$ de la suma tuviera masa al menos $\eta_0$, tomaría $\mathcal L=Q'\times T$ y listas vacías en (22). Se puede borrar el minimizador $E$ de (23) en cada fila de $q$. Aunque ese borrado podría concentrarse en una sola subfila de $qt$, el coste global en $\mathbb E YD_*$ es $\le s_T L n^{-0{,}061}s_Q=o(1)$ sumando directamente sobre las filas de $q$ elegidas en la prueba de (20). Se aplica, pues, la misma demostración de (22) con estos borrados. En $U$ toda fila usada satisface la prueba de $T_q B$ en (23) porque $C\delta\le\rho$. Además $M_\rho^0(x)\ge M_{C\delta}(x)/s_T\ge c/(\delta s_T)>1/\rho$. Cada pareja cuesta $\le s_T^2$ en $\Phi$ y el número de compañeros por primer residuo está acotado por $(n/q)R_\rho(q)$. Así
$$
 c n\le\Phi(U)\le s_T^2 n\sum_{q\in Q'}\frac{R_\rho(q)}q
                 \le s_T^2 n s_Q c_{\eta_0}.
$$
Las masas están acotadas y $c>0$ depende solo de $\eta_0$ y los datos fijos del teorema, pues $s_T$ tiene límite positivo. Tomar $c_{\eta_0}$ suficientemente pequeño da la contradicción. La versión con la unión vale con $W_{SPQ}/n=o(\rho)$.

El ensayo siguiente sería acotar (23) en una subfamilia de masa fija para $\rho\to0$ y $w_P\to0$, permitiendo elegir $H$. Para una clase $z'$ de $q'$ que también sea deficiente, el sitio de encuentro en $X_{q,z}$ solo puede venir del índice
$$
 j\equiv(z'-z)q^{-1}\pmod{q'},\qquad
 0\le j\le\lfloor(n-z)/q\rfloor,\quad 1\le z\le q.
$$
Se puede empezar quitando en cada fila los índices de mayor $M_\rho^0$, hasta el tope de (23), y contando los $q'$ con alguna solución restante de multiplicidad $\ge1/\rho$. Bastaría hacer tender a cero la puntuación resultante en una masa fija de $q$ para descartar la casi cobertura. El primer fallo del recuento sin condición sobre el índice es preciso. Da a lo sumo $q|Q|/n\ll n^{0{,}004}/\log n$ y puede omitir el efecto de que las soluciones se amontonen en los mismos sitios. En (22) el coste correspondiente es $O(n^{1{,}004}/\log^2 n)$ frente al umbral lineal. La comprobación de las 33 263 elecciones muestra que incluso la forma de maximizar por compañero cambia la cuenta. Queda abierta la cota superior para (23), así como la evasión si solo se postula $w_P\to0$ y se prescinde de la banda $S$. La necesidad de (24) para el problema 688 sí utiliza las clases de $S$ en su demostración.

## 8. Relevo, cobertura de lectura y comprobaciones

La ficha B-268 en `docs/research/priority-state.json` de la copia indicada al principio tiene clave de encargo `5a04471274d5645095ed3181b2de5efe1d2b4f21da12bb7cb9c32803be808d9c`. Cotejé los SHA-256 de sus siete fuentes entre la base, la copia de trabajo y `main` en `11cf6ac4fca7719da0ba3dc0301f997f0543d78a`, versiones 92/13/168. Coinciden con los siete valores de `sources` de esa ficha, que permanece igual. Sin remoto configurado. Los cambios de estado sobre B-265, B-260 y B-266 no alteran las entradas usadas. Trabajé en la copia asignada, sin integrar esos cambios.

Leí las instrucciones de la ronda, el estado, el documento del obstáculo, la ficha, los relevos pertinentes y las otras seis fuentes de la ficha. Las decisiones de [B-163/167](../poisson_altos/alcance.md), [choque entre bandas](../choque_entre_bandas/alcance.md), [B-256](../opus_particion/alcance.md) y [B-209](../cola_exacta/alcance.md) se leyeron con el alcance allí indicado. Se conserva el coste por unión del choque entre bandas, pero se analizan ahora módulos altos y se evita usar el control del cuarto valor como control del primero. Frente a los desplazamientos comunes de B-256 se usan cuatro sitios con paso compartido recuperado de sus diferencias. Los informes de B-260 y B-262 se leyeron completos como antecedentes. No se aplica aquí su conclusión fuera de sus franjas.

La única desigualdad especializada importada es B-253 (1). Sus ficheros leídos completos son `research/packets/copias_filas/informe.md` de SHA-256 `3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1`, `alcance.md` de SHA-256 `58a31d0db507ad32f9d02a6ed3b8e9cea85afba8fd8176fb5e332d565b40ac1f` y `research/reviews/lectura_copias/informe.md` de SHA-256 `60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334`. También leí B-73 `research/packets/extension/informe.md` y, en la misma copia, `concentracion/ronda3/{treinta,dispersion,dispersion_bloques,fracciones,cuarto}.md` y `concentracion/ronda5/pendientes.md`. La lectura del archivo histórico, del diario y de los cambios en otras producciones de la ronda fue parcial. No se usan otras conclusiones matemáticas de esos materiales.

**Reproducción.** Python 3.12.14, biblioteca estándar, sin archivos de datos. Desde la raíz de la copia ejecuté los cuatro modos siguientes, con escritura de bytecode deshabilitada, límite de 8 segundos y espacio de direcciones de $2\cdot10^9$ bytes por proceso.

```sh
python3 research/packets/rectas_altas/verificar.py
python3 research/packets/rectas_altas/verificar.py --self-test
python3 -O research/packets/rectas_altas/verificar.py
python3 -O research/packets/rectas_altas/verificar.py --self-test
```

Salida ordinaria, código 0, idéntica con y sin optimización.

```text
CONTROL_OK filas (3270, 2834, 1080, 3052, 710, 5) mcd (178, 1623, 1405, 193) masa (50421, 50325) ejemplos (60, 44, (8, 3, 0)) subfilas (60884, 8265, 0, 262090) cruces (33263, 215, 62, 75, 120, 362) potencias (-5, -1, (-28, -14, -488))
```

Mutante, código 10, por salida estándar idéntica en ambos modos.

```text
VIOLATION: doble coincidencia 0 31 1 0 directa 138460752000 fórmula 135383846400 corrección 3076905600
```

El fallo quita el último término de (17) manteniendo intacta la suma directa sobre las cuatro posiciones distintas. En 2 834 de las 3 270 filas la corrección es no nula. Hay también sumas negativas, columnas desiguales, filas de menos de cuatro sitios, pesos recortados y máximos por compañero estrictamente distintos. Se eliminan denominadores por factores enteros exactos. El control de potencias usa milésimas y duplica los cinco exponentes de error para evitar raíces cuadradas. En la prueba local con límites, cada ejecución propia duró menos de dos segundos y el máximo de memoria residente informado para los hijos fue inferior a 20 MiB. Son controles finitos de identidades y escalas. La criba, los pasos asintóticos y la conexión con la cobertura dependen de la prueba escrita.

También ejecuté en los cuatro modos los tres controles indicados en `existing_checks` y los de B-253, `research/packets/copias_filas/verificar.py` y `research/reviews/lectura_copias/control.py`. En cada uno hubo `CONTROL_OK` con código 0 y `VIOLATION:` con código 10 en el ensayo negativo, sin cambios de salida por `-O`. Pasaron los controles locales siguientes.

```sh
python3 tools/verification/packet_gate.py check --packet-dir research/packets/rectas_altas --allow-no-receipt --strict-warnings
python3 tools/check_public.py
git diff --check
```

La puerta informó cero errores y cero advertencias, sin recibo ni manifiesto de constantes. El control público de la copia informó 2 507 archivos y control local correcto. No se ejecutó Lean en este encargo de prueba escrita y control finito. No hay revisión independiente de este paquete ni mejora demostrada de $1/e$. El siguiente ensayo delimitado es (23)–(24).
