# B-277 · Revisión del cuarto momento, los traslados y el margen

Codex, `lectura_cuadrado`, lote 149, 27 de diciembre de 2026 UTC. Base de reserva `356e30cc917afcf868f7a63390615fb978f7aff7`. Copia y referencia local `main` al empezar en `0b838081abbba2676f6792108297a12ff19c6afa`, versiones 100/13/192. Solo difieren en la reserva del catálogo. No hay remoto de Git configurado. Encargo explícito de lectura independiente de la producción de Codex, `cuadrado_uniforme`, lote 139.

**Dictamen favorable como prueba escrita** del [manuscrito](../../packets/cuadrado_uniforme/informe.md) con los alcances siguientes. He leído las nueve secciones y el [control de autor](../../packets/cuadrado_uniforme/verificar.py) completos. El §10 precisa qué se comprobó en ese programa. Las dos ampliaciones de los anexos A y B son propuestas mías, separadas del dictamen.

* Se justifican (1)–(14), la identidad (15) y la deducción de (16) con la entrada externa cuantitativa de Green y Tao, cuyo enunciado he cotejado. La estimación externa interviene solo en §6 del autor.
* Se justifican (17)–(21f) con las listas fijas antes del traslado, las condiciones de longitud propias de cada apartado y el límite de pérdida nula donde se exige. Para (22) se comprueban el coste del recorte, la obstrucción sin recorte y la implicación condicional.
* En (5) quedan pendientes las tres cotas superiores. En (22) queda pendiente la existencia de $K$. El nuevo umbral para la familia libre de [B-272 (49)](../../packets/signos_primos/informe.md) es mayor. Esto facilita la condición suficiente. Se conserva la cota general $\limsup\varepsilon_n\le 1/e$ y las dos preguntas del #688 siguen abiertas.

**Ensayos de refutación.** Busqué una sobrecuenta al desplazar la misma clase tres veces, un error lineal al retirar los sitios de grado múltiple, una pérdida de uniformidad cuando las ventanas y los coeficientes se escogen al final y una incoherencia entre los dos órdenes de los límites. El control adversario altera la dependencia del peso de (21c) respecto del traslado. El criterio de parada era reconstruir las implicaciones cuantificadas en sus dominios o aislar el primer fallo con su efecto en el criterio del #688.

## 1. Normalizaciones y premisas

Sea $1/e<u<v<1/2$, $2v<\alpha<1$, con estos exponentes fijos. Uso $A=\mathbb P\cap(n^u,n^v]$, $s_n=\sum_A1/p$, $s=\log(v/u)$, $N=\lfloor n^\alpha\rfloor$, $I=[1,n]$ y $J=[N,n+1-N]$ en enteros. En $E_E$ el divisor es siempre $n$, incluso con $E\subset J$ muy pequeño. En una ventana de $N$ sitios el divisor es $N$. El triángulo es $W(z)=(N-|z|)_+/N^2$. El operador del autor es exactamente la convolución por $W(z)(p1_{p\mid z}-1)$ de B-272. Las entradas se prolongan por cero y las clases completas se pueden prolongar periódicamente. B-272 también estudia $\alpha=2v$. Aquí la desigualdad estricta es importante para (13).

Las tres familias para el cuarto momento restringido de $\left(\sum_p|T_p f_p|^2\right)^{1/2}$ son la entrada común real de módulo $\le1$ para $B_n$, los indicadores disjuntos para $C_n$ y esos mismos indicadores con $F_p\le X_p$ para $C_n^{(1)}$. Cada $X_p$ es una clase de su primo. Se permiten entradas vacías. La pérdida de esa lista completa es $w=E_I(D-1)_+$ con $D=\sum X_p$, $H=I\cap\{D\ge2\}$ y $w_*=\liminf_n\min w$. La clase del problema original se elige una vez por primo y vale en todo $I$.

He reconstruido el recuento elemental de [B-272, §4.1](../../packets/signos_primos/informe.md). Los primos de $(l,2l]$ dividen $\binom{2l}l\le4^l$. Al sumar por escalas sale $\vartheta(x)\le4x\log 2$, y al separar en $\sqrt x$, $\pi(x)\le(8\log2+o(1))x/\log x$. En la factorización de $\lfloor x\rfloor!$ se paga $O(x)$ por el redondeo de los primos y $O(\sqrt x\log x)$ por el de las potencias superiores. Estas últimas cuestan $O(x)$ en el término continuo, pues $\sum_{m\ge2}\log(m)/(m(m-1))<\infty$. Integrar el logaritmo da $\sum_{p\le x}\log(p)/p=\log x+O(1)$. Por partes contra $1/\log x$ se obtiene $\sum_{x<p\le y}1/p=\log(\log y/\log x)+O(1/\log x)$ uniformemente para $y\ge x>2$. Así $s_n=s+o(1)$ y $0<s<1-\log 2<0{,}307$. También $\pi(x)\ge(\log 2-o(1))x/\log x$ porque en el logaritmo del binomial cada primo contribuye a lo sumo $\log(2l)$ y el binomial es al menos $4^l/(2l+1)$.

Para máscaras $R_p$ pongo $t_p=|R_p|/p$, $t=\sum t_p$, $d(x)=\sum_p1_{x\bmod p\in R_p}$. En cualquier intervalo entero $L$ hay a lo sumo $n^v t$ errores unitarios al contar las clases y $n^{2v}t^2$ al contar sus parejas ordenadas de primos distintos. Por el teorema chino de los restos las cantidades principales son $|L|t$ y $|L|(t^2-\sum t_p^2)$. Es (6), también para intervalos que cortan el borde de $I$ si se usan las clases en la recta. En una sola clase por primo $\sum p^{-2}\le n^{-u}s_n$, de donde
$$
 E_I D^2=s+s^2+o(1),\qquad
 E_H D^2=s^2+E_H D+o(1),\qquad E_H D=w+|H|/n\le2w .
$$
Se preserva la corrección de [B-259, §5](../../packets/espectro_farey/alcance.md). Cada intervalo de longitud $o(n)$ cuesta $o(1)$ en el segundo momento con divisor $n$.

La identidad de las ventanas cuenta $N-|x-y|$ inicios si $|x-y|<N$ y cero en otro caso. Para un módulo $r$, la media triangular de cualquier clase difiere de $1/r$ en a lo sumo $1/N$. Por ello, sobre la recta,
$$
 p\sum_z W(y-z)X_p(z)=1+O(p/N),\qquad
 p\sum_z W(y-z)X_p(z)(D(z)-1)
       =s_n-1/p+O(n^{2v}/N)
$$
uniformemente en $y$. En la primera igualdad y la segunda se promedia la clase fija $X_p$ con cualquier centro $y$. En la segunda solo quedan los otros primos. Estas son las dos aplicaciones de (7) que se necesitan en la saturación.

## 2. Reconstrucción de (1), (8), (9) y (9a)

Las letras caligráficas denotan primero límite superior en $n$ y después límite cuando $h\downarrow0$. Al escoger $h=1/j$ y tamaños crecientes que aproximen los límites superiores, se obtiene la misma cola mediante sucesiones con $|E|=o(n)$, permitiendo subsucesiones. La dirección inversa se sigue de la monotonía para cada $h>0$ fijo. Para $Z_n(h)$ el integrando es $D^2$. En $|E|\le hn$,
$$
 E_E D^2
 \le s^2-2w+3E_E D+o(1)
 \le s^2-2w+3\sqrt{h(s+s^2+o(1))}+o(1).
$$
En efecto $D(D-1)\ge2(D-1)_+$ fuera de $E$ y reponer la pérdida de $E$ cuesta a lo sumo $2E_E D$. Esto da $\mathcal Z\le s^2-2w_*$. La misma estimación de densidad fija figura en el [anexo A de la lectura de B-272](../lectura_signos/informe.md) para indicadores en clases. La equivalencia de la brecha con una clase y la pérdida tiene ese antecedente independiente.

En el sitio consultado $x$ escribo $P_p=p\sum_{y\equiv x\bmod p}W(x-y)F_p(y)$ y $L_p=(W*F_p)(x)$. Con $F_p\le X_p$, $P_p\le(1+p/N)X_p(x)$ y $L_p\ll1/p$. Centrar $P_p$ cambia $\sum P_p^2$ en módulo a lo sumo $O(n^{-u})(1+D)$. La media del cambio de su cuadrado es $o(1)$ incluso en todo $I$ por (6). Se obtiene $\mathcal C_1\le\mathcal Z$.

Para la cota de abajo reparto cada sitio cubierto uniformemente entre sus etiquetas. En $x\in J$ activo en $p$, la esperanza de $P_p$ es la suma de $1/D$ con pesos $pW(x-\cdot)X_p$. Su masa es $1+O(p/N)$ y la suma de $D$ con esos pesos es $\le1+s+o(1)$ por (7). Cauchy da (8). Jensen para la cuarta potencia de la norma euclídea y la selección de una realización al menos tan buena como la media integrada dan $\mathcal C_1\ge\mathcal Z/(1+s)^4$. No se necesita independencia entre consultas.

Para los indicadores de sitios simples $F_p=X_p1_{I\setminus H}$, sea $\Delta_p(x)$ la cantidad perdida de $P_p$ al suprimir $H$. En $J$, $P_p=(1+O(p/N))X_p-\Delta_p$. Al intercambiar origen y llegada, la suma $E_{H\cap J}D\sum\Delta_p$ se acota extendiendo la llegada a toda la recta con $X_pD\ge0$. Eso da $(1+s+o(1))E_H D$ por (7), que tiende a cero si $w\to0$. Se recupera (9) directamente, sin la cota dual de B-272. La mejora a densidad fija usa antes de extender $D\le2(D-1)$ en la llegada múltiple. Ahora $X_p(D-1)\ge0$ en todos los enteros y se obtiene
$$
 E_{H\cap J}D\sum_p\Delta_p\le(2s+o(1))E_H D .
$$
Aplicar $a^2\ge2a-1$ en los primos activos y después $S^2\ge2DS-D^2$ con $S=\sum P_p^2$ da $S^2\ge D^2-4D\sum\Delta_p-O(n^v/N)D^2$. El borde cuesta $o(1)$ por (6). Con el centrado ya justificado resulta
$$
 E_{H\cap J}\left(\sum_p|T_p F_p|^2\right)^2
 \ge s^2+(1-8s)E_H D-o(1).
$$
El signo del término lineal se puede aprovechar para $s\le1/8$, incluida la igualdad. Cuando $w\to0$ se obtiene saturación para cualquier $s$ admisible, pues $|H|/n\le w$. Un mínimo con límite inferior cero proporciona tal subsucesión. Junto con las cotas superiores esto da todas las equivalencias de (1).

## 3. Copias y orden de las elecciones en (10), (2a) y (2)

Para $k$ fijo se usan desplazamientos $t_j$ independientes en $[1,M]$ con $M=\lfloor n^{(1+\alpha)/2}\rfloor$. Escribo $X_{p,j}(x)=X_p(x+t_j)$, $D_j(x)=D(x+t_j)$. Recorto $E$ a $E_0=E\cap[N+M,n+1-N-M]$ y pongo $E_j=E_0-t_j$. Si $x=y-t_j$ y $W(x-z)>0$, tanto $z$ como cada $z+t_i$ están en $I$. Se pierden a lo sumo dos intervalos de longitud $M=o(n)$ y el coste es $o(1)$ por (6). Todos los $E_j$ están en $J$.

**Repeticiones.** Un primo se retira de la suma de prueba si dos traslados coinciden módulo ese primo. La probabilidad por pareja es $\le1/p+1/M$. La masa recíproca $b$ retirada satisface $\mathbb E b\le\binom{k}{2}\sum(1/p^2+1/(pM))=o(1)$, pero sumar las probabilidades sin pesos no daría esa conclusión. Para cada resultado, en cada copia, el grado retirado $R_j$ cumple $E_I R_j^2\ll b+b^2$ por (6), uniformemente en la lista retirada. Cauchy da $\mathbb E E_I R_jD_j=o(1)$, suficiente al comparar los cuadrados de las sumas de prueba acotadas por $O_k(D_j)$. La lista común superviviente $A'$ se aplica a la prueba después de estimar el coste. No hay que condicionar la independencia de los $t_i$ al suceso de que todas las clases sean distintas.

**Entradas disjuntas.** Cada sitio se da a la primera copia que lo reclama y al único primo que lo reclama en ella. Para $x\in E_j$ pruebo con los primos activos de la copia $j$. El centrado sobre esos primos cambia la suma de cuadrados en $O_k(n^{-u})D_j$ porque $\widetilde L_p\ll k/p$ y $\widetilde P_p\le1+p/N$. Tras la retirada anterior, en cada sitio los conjuntos de primos de las distintas pruebas son disjuntos, incluso si se solapan los $E_j$. La suma de los cuadrados de esas pruebas positivas no supera el cuadrado de la suma. Contar dos veces el mismo primo habría invalidado este paso.

Antes de la retirada, fijados $t_j$ y el origen $y\in E_0$, en cada sitio consultado la probabilidad de que una copia anterior reclame el sitio es a lo sumo $s_n+O(n^v/M)$ por el recuento en un intervalo de $M$ enteros. Las copias anteriores son independientes en ese sitio. Por tanto
$\mathbb E(\widetilde P_p(y-t_j)\mid t_j)\ge((1-s)^{j-1}-o(1))P_p(y)$.
Jensen sobre el vector de primos activos, integración y el coste de (10) prueban en esperanza la primera cota de (2a). Sirve una realización determinista.

**Entrada común.** Tomo $f=2\,1_{\cup_i\{D_i>0\}}-1$ en $I$. En $x\in E_j$ con $X_{p,j}(x)=1$ la entrada vale uno en la clase consultada. Por tanto $T_p f(x)$ es el doble de la masa triangular libre salvo $O(p/N)$. La propia copia deja al menos $1-s-o(1)$ por (7) y las otras dejan cada sitio libre con probabilidad conjunta al menos $(1-s)^{k-1}-o(1)$ condicionalmente en $t_j$. La media de $T_p f$ es así $\ge2(1-s)^k-o(1)$ en los activos. Jensen y la misma retirada sirven ya que $|T_p f|\le2+p/N$. Cada copia aporta al menos $16(1-s)^{4k} E_E D^2-o(1)$ en la media conjunta.

Los errores anteriores son uniformes en $0\le h\le1/k$ y en el testigo inicial porque se cobraron en intervalos completos. Así, con $S_k=\sum_{j=0}^{k-1}(1-s)^{4j}$,
$$
 C_n(kh)\ge S_k C_n^{(1)}(h)-o(1),\qquad
 B_n(kh)\ge16k(1-s)^{4k} Z_n(h)-o(1).
$$
Se toma límite superior en $n$, luego $h\downarrow0$ y, solo para la primera cota, $k\to\infty$. Esto da (2). Las $k$ clases por primo pertenecen al ensayo con entradas libres. Para deducir una condición sobre el problema original se empezó con una sola clase por primo.

## 4. La cola de las máscaras en (3), (4), (12) y (13)

Llamo $\mathcal U(c)$ a la cola definida en un intervalo de $N$ sitios para máscaras de masa $t\le c$ fija. Por (6) la media de $d^2$ en el intervalo es $\le(1+o(1))(t+t^2)$, con error relativo uniforme incluso para masas grandes. En $o(N)$ sitios y masa acotada, Cauchy permite retirar $d$ con coste $o(1)$, quedando la cota $\mathcal U(c)\le c^2$.

**Margen del presupuesto.** Una sucesión con $t\le c+o(1)$ da la misma cota superior de cola. Para $c>0$ conservo independientemente cada residuo con probabilidad fija $r<1$. La varianza de la masa es a lo sumo $n^{-u}t$ y su media a lo sumo $rc+o(1)$. El suceso de exceder $c$ cuesta $o(1)$ en la media de cuadrados, pues el grado original domina al recortado y tiene segunda media acotada. Jensen conserva al menos la fracción $r^2$ salvo ese coste. Después se toma $r\uparrow1$. Para $c=0$ se usa directamente (6). La conclusión concierne al límite de colas y permite subsucesiones de tamaños.

**Replicación.** En una sucesión que se aproxima a $\mathcal U(c)$, con densidad $h_n\to0$, retirar los primos con $t_p>\eta_n$ cuesta a lo sumo $c\sqrt{h_n}/\eta_n$ en norma cuadrática restringida. Se elige $\eta_n\downarrow0$ lentamente. Conservo $\ell$ copias y una adicional retenida con probabilidad $b\in[0,1)$ por residuo. Para esta última sirve una realización de masa $\le bc+o(1)$ que retenga al menos la fracción $b^2$ del segundo momento salvo $o(1)$, tomando por ejemplo holgura $n^{-u/4}$ sobre la media y usando la misma varianza. Si $b=0$ se omite. Al trasladar las copias independientemente por enteros de un intervalo de longitud $L=\lfloor n^{(v+\alpha)/2}\rfloor$, las repeticiones por pareja de copias tienen masa recíproca esperada
$$
 \le (1+n^v/L)\sum_p t_p^2\le(1+o(1))c\eta_n .
$$
El borde perdido cuesta $O((L+n^{2v})/N)=o(1)$ en media por (6). Queda una elección que permite eliminar los residuos repetidos a coste $o(1)$ en norma cuadrática. El cuadrado de la suma cubre la suma de cuadrados sobre la unión de los conjuntos trasladados, de densidad nula. El margen de presupuesto probado antes da
$\mathcal U((\ell+b)c)\ge(\ell+b^2)\mathcal U(c)$.

**Paso de $I$ a ventanas.** Cada $x\in J$ pertenece a exactamente $N$ ventanas completas de longitud $N$. El promedio sobre sus inicios, con divisor $n$, de las medias de $D^2$ en $E\cap B$ con divisor $N$ es $E_E D^2$. Para $|E|\le hn$ a lo sumo $\sqrt h\,n$ ventanas tienen densidad de $E$ mayor que $\sqrt h$. Su contribución es $O(\sqrt h)$ por (6). Tomando sucesiones de densidad nula y trasladando las ventanas buenas con sus residuos sale $\mathcal U(s)\ge\mathcal Z$ pues $s_n=s+o(1)$. Poner $m=\lfloor1/s\rfloor$, $\theta=1/s-m$ en (12) da (4).

**Perfiles por ventana.** Para el perfil centrado $P_{p,B}$ de §4.2 del autor,
$$
 T_p f_p(x)=N^{-1}\sum_{B\ni x}P_{p,B}(x\bmod p)\qquad(x\in J).
$$
Jensen permite el mismo promedio de ventanas para acotar la cuarta potencia. En el caso disjunto los perfiles antes de centrar están entre cero y $1+n^v/N$. Sus medias suman a lo sumo uno. Por tanto $\sum_p p^{-1}\sum_a |P_{p,B}(a)|^2\le1+o(1)$. Para una entrada común, Parseval en cada primo identifica esta energía con la suma de muestras de Fourier de $f$ en las fracciones no nulas $j/p$. Al incorporar el cero una sola vez, la matriz de Gram de las ondas, normalizadas en $B$, tiene unos en diagonal y suma absoluta fuera de diagonal por fila $O(n^{2v}\log n/N)=o(1)$. En efecto la distancia circular mínima es $n^{-2v}$ y el término de orden $l$ según distancia cuesta $O(n^{2v}/(Nl))$. Dualidad y $2|zw|\le |z|^2+|w|^2$ dan la cota $1+o(1)$ por la energía de cualquier entrada, incluso compleja. Para $|f|\le1$ se resta la muestra cero, de energía $a_0^2$ si $a_0$ es el módulo de la media. Queda (13).

Normalizo los cuadrados por $D_0=(1+n^v/N)^2$ o $(1+a_0+n^v/N)^2$, respectivamente, y uso esos cocientes como probabilidades independientes por residuo. Para cada sitio
$$
 \left(\sum_p|P_{p,B}(x\bmod p)|^2\right)^2
 \le D_0^2\mathbb E d(x)^2 .
$$
La masa aleatoria tiene varianza $O(n^{-u})$ y media $O(1)$. Por (6) ello acota la media total en cada ventana y permite descartar las ventanas densas. En las buenas se puede tomar una ventana maximizadora en cada tamaño y una subsucesión con $a_0\to a$. Salvo probabilidad $o(1)$ la masa es $\le1+o(1)$ en el caso disjunto y $\le (1-a)/(1+a)+o(1)$ en el común. En la excepción $G$, por ejemplo, $\mathbb E1_Gt^2\le2\operatorname{Var}(t)+2(\mathbb Et)^2\mathbb P(G)=o(1)$. Así (6) controla también la contribución excepcional. Aplicar ahora el margen del presupuesto da
$$
 \mathcal C\le\mathcal U(1),\qquad
 \mathcal B\le\sup_{a\in[0,1]}(1+a)^4\mathcal U((1-a)/(1+a)).
$$
Con $a<1$, $r=(1+a)/(1-a)=\ell+b$ se tiene $\ell+b^2\ge r-1/4$. Por (12) basta verificar $8r^4\le(1+r)^4(r-1/4)$. La diferencia es $r^3(r^2-17r/4+5)+5r^2/2-1/4>0$ para $r\ge1$. En $a=1$ se usa $\mathcal U(0)=0$. Se obtiene $\mathcal B\le2\mathcal U(1)$. Además $C_n(h)\le B_n(h)$ al tomar $f=\sum\sigma_pF_p$ con signos reales independientes, promediar el cuadrado, retirar las contribuciones cruzadas no negativas de la suma $\sum_{p,q}|T_pF_q|^2$ y aplicar Jensen.

**Vuelta a indicadores.** Pego el conjunto pequeño de una máscara de masa $\le1$ en el tercio central de cada bloque completo de $3N$ sitios y uso las clases trasladadas en todo el bloque. Los sitios centrales están en $J$ y sus consultas no salen del bloque. Doy a los primos prioridades uniformes independientes. Si $p$ está activo en $x$, fijo su prioridad $\lambda$. En un sitio de su clase, la probabilidad de perder la asignación ante otro primo incidente es $\lambda$ por cada competidor. El recuento (7) en parejas, con error total $O(n^{2v}/N)$, da $\mathbb E(P_p(x)\mid\lambda)\ge1-\lambda-o(1)$. Usando parte positiva y Jensen resulta $\mathbb E P_p(x)^2\ge1/3-o(1)$. Otra aplicación de Jensen da $(1/9-o(1))d(x)^2$ para el cuarto momento. Como $\sum L_p\le1$, $\max P_p\le1+o(1)$ y solo aportan $P_p$ los activos, el centrado cuesta $O(1+d)$, de media restringida $o(1)$. Los tercios aportan la fracción $1/3+o(1)$ de $n$. Así $\mathcal C\ge\mathcal U(1)/27$. Con una sola clase en $I$ la integral correspondiente es $\int_0^1(1-\lambda s)^2\,d\lambda=1-s+s^2/3$, lo que valida también la mejora escrita tras (13).

Se recuperan todas las comparaciones de (3). La alternativa de multiplicidad del §4.3 también es correcta. En $[1,N]$, las máscaras con $|R_p|\le K$ se descomponen en $K$ capas de una clase por primo tras completar ausencias. Si no tienen cola en el caso de una sola clase, para cada $K$ fijo las capas cuestan $o(1)$ en norma cuadrática restringida. Una diagonal lenta en $K$ deja únicamente primos de masa recíproca $\le1/K$. No se identifica sin prueba una clase sobre $N$ con una sobre $n$.

## 5. Qué margen implica (5) y qué descartan los ejemplos

Si $w_*=0$, (1), (2) y (4) dan necesariamente
$$
 \mathcal C\ge\frac{s^2}{1-(1-s)^4},\qquad
 \mathcal B\ge16k(1-s)^{4k}s^2,\qquad
 \mathcal U(1)\ge m s^2+(1-ms)^2.
$$
Para $B$ esto vale para cada entero fijo $k\ge1$. Por tanto cualquiera de las desigualdades estrictas inversas bastaría. El primer umbral es $s/4+O(s^2)$ para franjas estrechas, frente a $s^2$ en (49). El factor adicional corresponde a la libertad en $C$, pues en $C_1$ la saturación sigue en $s^2$. La nueva condición tampoco afirma la integrabilidad uniforme, que exigiría cola cero.

**Densidad fija.** Sean $0<h_0\le1$ y $k$ fijo. Si $w_*<h_0/k$, se eligen infinitos tamaños y una lista en cada uno con $w\le h_0/k-\eta$ para alguna $\eta>0$. Entonces $H\cap J$ es admisible a nivel $h_0/k$. Da $Z_n(h_0/k)\ge s^2-o(1)$ para cualquier $s$, y por (9a) también $C_n^{(1)}(h_0/k)\ge s^2-o(1)$ si $s\le1/8$. Aplicar (2a) contradice respectivamente las cotas estrictas de §1 del autor para $B_n(h_0)$ y $C_n(h_0)$. Si se parte del umbral infinito de $C$ con separación estricta en ese nivel, se toma primero un $k$ finito con $S_k s^2$ mayor que el límite superior.

Para $U_n(1,h_0)$ se toma $k=\lceil1/s\rceil$. Entre las $\lfloor n/N\rfloor$ ventanas completas disjuntas iniciales alguna tiene $|H\cap B|\le h_0 N/k$ porque $N=o(n)$ y existe la holgura $\eta$. En cualquiera de ellas el momento factorial de toda sublista $F$ se concentra íntegramente en $H\cap B$ y vale $(\sum_F1/p)^2+o(1)$ tras dividir por $N$, uniformemente en $F$. Se toman $m$ copias y, cuando $\theta>0$, una de masa $1-ms+o(1)$. Si hace falta se recorta la última lista hasta entrar en el presupuesto uno. También cuando $\theta=0$ se puede recortar la última de las $m$ completas, perdiendo $o(1)$ en masa porque $s_n\to s$ y cada salto es $\le n^{-u}$. Desplazar por $0,\ldots,k-1$ preserva la distinción de restos del mismo primo para todo $n$ grande, pues $p>k$. El borde cuesta $o(1)$ por (6). El cuadrado de la suma mayoriza la suma de los cuadrados en las partes correspondientes. El resultado $U_n(1,h_0)\ge ms^2+(1-ms)^2-o(1)$ en la subsucesión contradice la tercera hipótesis de margen.

**Paso al exponente.** En los tres casos se sigue $w_*\ge h_0/k$. Para $0<\delta<w_*$ la pérdida eventual es al menos $\delta n$ en toda tabla de la franja. Un corte fijo $e^{-1-\delta}<a<1/e$ incluye esa franja y la pérdida es monótona al añadir clases. Por el recuento del §1 la capacidad total es a lo sumo $n(-\log a+o(1))$, incluido el redondeo de hasta $\pi(n)$ clases. Aunque se use toda esa capacidad, queda una proporción de huecos al menos $1+\delta+\log a-o(1)>0$. Todo corte mayor se prolongaría a $a$. Por tanto $\limsup\varepsilon_n\le e^{-1-\delta}$ tomando $a$ decreciente hasta el extremo. Al tomar $\delta\uparrow h_0/k$ resulta $e^{-1-h_0/k}$. El argumento del supremo no exige que el corte extremo se alcance.

**Cifras.** En $u=0{,}368$, $v=0{,}370$, $\alpha=0{,}96$, utilizo las sumas de seis y siete términos de la serie alternada de $\log(1+1/184)$ para encerrar $s$. Se comprueba $184s<1<185s$. Los siguientes son límites inferiores truncados, con redondeo hacia abajo.

| Cantidad de referencia | Valor certificado |
|---|---:|
| $s^2/[1-(1-s)^4]$ | $>0{,}0013660831$ |
| $16\cdot46(1-s)^{184}s^2$ | $>0{,}0079540915$ |
| $184s^2+(1-184s)^2$ | $>0{,}0054127231$ |

También $s^2<0{,}00002938$. Para aplicar (5) habría que demostrar que la cola correspondiente queda estrictamente por debajo del umbral. Las comprobaciones numéricas solo evalúan las expresiones.

**Un centro y (14).** Para las clases que pasan por $z=\lfloor n/2\rfloor$, fuera de $z$ el producto de tres primos excedería cualquier diferencia no nula en $I$. El propio centro cuesta $O(n^{2v-1})=o(1)$ en el segundo momento. Así $E_2=J\cap\{D=2\}$ tiene densidad $s^2/2+o(1)$. Al dar prioridad a los menores, $T_pF_p\ge1-a_p-o(1)$ en sus activos, con $a_p=\sum_{q<p,\ q\in A}1/q$. La masa de sitios sacrificada se controla por (7) en parejas. Sumar en parejas ordenadas omitiendo $z$ y los bordes da la minoración
$$
 E_{E_2}\sum_p |T_pF_p|^2
 \ge s_n\sum_p(1-a_p)^2/p-o(1)
 =s^2(1-s+s^2/3)+o(1).
$$
El error de discretización tiende a cero porque el paso es $\le n^{-u}$. Cauchy y los mejores $\lfloor0{,}48s^2 n\rfloor$ sitios conservan al menos $0{,}96-o(1)$ de la cuarta media sobre $E_2$. Sale (14), pues $\frac{48}{25}(1-0{,}307+0{,}307^2/3)^2>1$. Así (49) falla en estos niveles de $h_0$ ya para una clase. La pérdida del ejemplo es $s^2/2+o(1)$ y en densidad nula su segunda media restringida tiende a cero. Eso impide deducir de él el fallo en todo $h_0>0$.

**Potencias mayores.** Para $\rho\in(u,v)$, la ventana $(n^\rho,32n^\rho]$ tiene $\gg n^\rho/\log n$ primos y masa $o(1)$ por las dos cotas elementales del §1. En cada bloque completo de $2N$ sitios las clases de esos primos se hacen pasar por el sitio número $N$. El triángulo no sale del bloque y, con el mismo orden por primo o con el indicador común de la unión, cada salida propia en el centro vale al menos $1-o(1)$. Los $\gg n/N$ centros hacen divergir la media de la potencia $r$ si $\rho r/2>\alpha$. Esto permite todo $r>2\alpha/v$. Si se exige una clase por primo se conserva un solo centro y la condición pasa a $r>2/v$. No se descartan todos los exponentes mayores que cuatro para $\alpha>2v$ fijo.

## 6. Entrada de Green y Tao, (15) y (16)

He contrastado la formulación en la copia facilitada de Ben Green y Terence Tao, [The primes contain arbitrarily long arithmetic progressions](https://arxiv.org/pdf/math/0404188v6), arXiv:math/0404188v6, 23 de septiembre de 2007. Las huellas del PDF y de la extracción de texto figuran en §10. Cotejé las páginas 1–2 y el §11, p. 49, en particular las líneas 2632–2648 de la extracción. Se trata de un cotejo del resultado invocado. La demostración del artículo y la maquetación de la edición de Annals no se han auditado.

La entrada exacta para la prueba de autor es la cota inferior cuantitativa del primer párrafo de §11, con $\gamma(k)>0$ explícitamente indicada en p. 1. Para $k\ge3$ fijo el número de progresiones de $k$ primos menores que $P$ es al menos $(\gamma(k)+o(1))P^2/(\log P)^k$. Al tomar $\lfloor P\rfloor$ o $\lceil P\rceil$ según convenga, excluir a lo sumo $O(P)$ progresiones constantes y dividir por dos si se cuentan ambas orientaciones, quedan $\ge P^{2-\eta}$ con paso positivo y último término $\le P$ para todo $P$ grande y cada $\eta>0$ fijo. La sola formulación del teorema 1.1 en p. 2 no contiene esta cuenta.

Tomo $P=n^\rho$ con $u<\rho<v$ y $0<\delta<1-u/\rho$. Descartar $q<P^{1-\delta}$ o $d<P^{1-\delta}$ elimina $O(P^{2-\delta})$ pares. Basta $\eta=\delta/2$. Así $p_i=q+id$ pertenece a la banda y $(q,d)=1$ por la primalidad de los dos primeros términos. Para los inversos y $c$ del autor,
$$
 (ad+ibq)(q+id)-(a+ci+bi^2)qd=i(ad^2+bq^2-cqd)=i .
$$
Es (15). Si $i>0$ entonces $p_i>i$ y $p_i\nmid l_i$. Para $i=0$ sirve directamente el inverso $a$. El error de fase en $I$ es $O_k(n/P^{3(1-\delta)})=o(1)$ por $3u>1$. Los dos múltiplos $ax/q,bx/d$ recorren una malla producto exacta en cada período $qd$. Sus dos denominadores divergen y $qd=o(N)$ porque $2\rho<\alpha$. Las uniones finitas de intervalos y las regiones con frontera nula permiten tomar primero una vecindad fija de los bordes y luego reducirla. Para una sucesión de ensayos de cola en el toro se escoge cada tamaño después de fijar sus máscaras y su $k$, y se aplica el margen de presupuesto de §4.

En §6.2 del autor las máscaras tienen masa individual $1/k+o(1)$. En una clase activa de $p_i$ se paga $i/k+o(1)$ por la asignación a índices anteriores y $1/k+o(1)$ en el centrado. En el paralelogramo de los dos extremos se preservan todos los índices al retirar una capa de grosor decreciente. Su área es $1/(k^2(k-1))$ por el determinante $k-1$, y $|Y|\le1/(k(k-1))$ en los representantes elegidos. El término con minoración cero en el último índice se descarta al cuadrar. Con $M_k=(k-1)(2k-1)/(6k)$, seleccionar como máximo $\lfloor hn\rfloor$ sitios da
$$
 \liminf_n C_n(h)\ge M_k^2\min\left(h,\frac1{k^2(k-1)}\right).
$$
La elección $k=\lceil h^{-1/3}\rceil$ se hace antes de crecer $n$. El mismo miembro derecho es $O(\min(k^2h,1/k))$, de modo que incluso su supremo tiende a cero al decrecer $h$. Confirmé con racionales los dos ejemplos, $k=3700$, $h=2\cdot10^{-11}$ y $k=64$, $h=4\cdot10^{-6}$. Refutan los correspondientes umbrales en esos niveles de $h$ para la familia libre. La construcción usa muchos residuos de cada primo elegido y no interviene en (1)–(14) ni en (17)–(22).

## 7. Reconstrucción de la ley de ternas trasladadas, (17)–(20)

La idea de usar un cuarto momento matricial ya aparece en [B-275, §§2–3](../../packets/ondas_exactas/informe.md). Allí se desplaza la ventana de una pareja. Aquí se fija un intervalo $B$ de longitud $L=\lfloor n^a\rfloor$, $5v/2<a<1$, y tres listas de clases en toda la recta. Se traslada solo la primera. El siguiente argumento se hace directamente para (17).

**Momento positivo.** Una coloración independiente de los primos en tres colores conserva cada terna ordenada de primos distintos en el orden de colores pedido con probabilidad $1/27$. Se recupera el total antes de tomar el supremo, y Jensen permite pagar $27^4$ en la cuarta media. En los tres conjuntos separados formo $T_{(p,q),r}=A_{pqr}/\sqrt{pqr}$. Los dos vectores de coeficientes pesan a lo sumo $s_n$ y $\sqrt{s_n}$ en norma dos. La cuarta potencia de la norma de operador es a lo sumo $\operatorname{tr}((T^*T)^2)$.

Llamo $G_p$ al Gram de las filas de un mismo $p$. El sumando con índices $p,p'$ en esa traza es
$$
 \operatorname{tr}(G_pG_{p'})
 =\sum_{q,q'}\left|\sum_r T_{(p,q),r}\overline{T_{(p',q'),r}}\right|^2\ge0 .
$$
Por ello basta la dominación de la ley conjunta de esos dos residuos por $\Lambda$ veces la uniforme, o de un residuo cuando $p=p'$. El traslado común en cualquier intervalo de $M$ enteros da $\Lambda=1+n^{2v}/M$. Se paga este factor una sola vez. Después se puede calcular con residuos uniformes independientes entre primos. La comparación término a término tras abrir los cuadrados habría usado cantidades con signo.

**Divisibilidad.** Una terna fija un residuo módulo $pqr$ cuyo incremento al aumentar $t$ en uno es $-qr\,\overline{qr}$ con la inversa módulo $p$. Tras cancelar el término constante del recuento en $B$, las frecuencias en $t_p$ son $h\overline{qr}/p$, $0<|h|\le(pqr-1)/2$. Se conservan también los $h$ no nulos que sean múltiplos de $p$. La serie geométrica limita las amplitudes por $b_{pqr}(h)\le\min(1,pqr/(L|h|))$ con suma $O((pqr/L)\log n)$. Escribo $R=n^{5v}/L^2=o(1)$ y $l=\log n$.

Para $r\ne r'$ y $D=h_1r'+h_2r\ne0$, después de ampliar a $0<|h_i|\le n^{3v}$, hay $O_{u,v}(1)$ divisores primos de $D$ en la banda por $|D|\le2n^{4v}$. En $P<p\le2P$ se mayoran las dos amplitudes independientemente de $p$ y se suman los divisores primero. El peso $1/p$ da $O(P^{-1}(P n^{2v}l/L)^2)$. Sumando la progresión geométrica en $P$ se llega a $O(Rl^2)$. Para $D=0$ se escribe $(h_1,h_2)=(jr,-jr')$, $j\ne0$, y el producto cuesta $\le(pq/(L|j|))^2$. Basta sumar $j^{-2}$ y los pesos de los primos. Esto da (19).

Las cuatro entradas de (18) tienen peso $1/(pp'qq'rr')$. Para las dos últimas pongo $D'=h_3r+h_4r'$. Verifiqué cada coincidencia posible.

| Índices | Frecuencias y coste total después de los pesos |
|---|---|
| $p\ne p'$, $r\ne r'$ | Se exigen $p\mid D$, $p'\mid D'$. Dos aplicaciones de (19) dan $O(R^2l^4)$, incluso con $q=q'$. |
| $p\ne p'$, $r=r'$ | En un resto fijo de $h_2\bmod p$ la suma de amplitudes es $O(1+qr l/L)=O(1)$ por el espaciado y un término excepcional. Análogamente para $p'$. El peso deja $O(l^2/L^2)$ por elección de cinco primos, con total $O(Rl^2)$. |
| $p=p'$, $q=q'$ o $r=r'$ | Se pueden usar las cuatro sumas completas. Quedan $p^2q^2rr'$ o $p^2qq'r^2$, multiplicados por $O(l^4/L^4)$, con a lo sumo $n^{4v}$ elecciones. Total $O(R^2l^4)$. |
| $p=p'$, $q\ne q'$, $r\ne r'$ | Se exige $p\mid q'D+qD'$. Si el entero es no nulo, su tamaño $O(n^{5v})$ da el coste diádico $O(P^{-2}(P n^{2v}l/L)^4)$. Si es cero, $q\mid D$ y $q'\mid D'$, así que (19) se aplica en $q,q'$ con $p$ fijo. Ambos casos dan $O(R^2l^4)$. |

La separación de colores descarta las demás coincidencias entre familias. La segunda posición de la tabla libre se obtiene intercambiando $q,r$. Para la tabla de las **dos listas fijas** la matriz es $T_{p,(q,r)}$ y agrupa una fila por $p$. Para dos columnas $Q=qr$, $S=q'r'$ el peso es $1/(pp'QS)$. Si son distintas, $g=(Q,S)\le n^v$ porque los colores separan los factores.

* Con $p\ne p'$ y $Q\ne S$ se imponen $p\mid h_1S+h_2Q$ y $p'\mid h_3Q+h_4S$. En la anulación entera se usa $(h_1,h_2)=(jQ/g,-jS/g)$, de coste $\le(pg/(L|j|))^2$. Así sigue siendo válido el coste total $O(R^2l^4)$ de dos sumas por divisibilidad.
* Con $p\ne p'$ y $Q=S$ los restos fijos dan $O(n^{4v}l^2/L^2)$. Con $p=p'$ y $Q=S$ las cuatro sumas completas dan $O(n^{9v}l^4/L^4)$.
* Con $p=p'$ y $Q\ne S$ se exige $p\mid(h_1+h_4)S+(h_2+h_3)Q$. El entero no nulo cuesta $O(R^2l^4)$ como arriba. Cuando se anula, $Q/g\mid h_1+h_4$ y $S/g\mid h_2+h_3$. Cada suma en un resto tiene coste $O(1+pg l/L)=O(1)$. Queda $O(l^2/L^2)$ por elección de cinco índices, en total $O(Rl^2)$.

Se obtiene (17) con lado derecho $O(\Lambda n^{5v-2a}(\log n)^4)$ en los tres casos. Basta $M\ge n^{7v-2a+\epsilon}$ para un ahorro de potencia a ventana fija. El vector $H_{qr}/\sqrt{qr}$ de (19a) es, en cada coloración, la traspuesta de la última matriz aplicada a $d_p/\sqrt p$. Se vuelve a la suma original por media de vectores completados con ceros y Jensen. El resultado permite que $d_p$ se elija tras el sorteo siempre que sea común a todas las parejas.

**Ventanas posteriores.** Para $\alpha>5v/2$ y $M\ge N$, el triángulo en un centro fijo es media de ventanas de longitud $N$. El supremo de la discrepancia está acotado por la media de los supremos y se puede usar Jensen. Para un máximo simultáneo sobre todos los intervalos de $I$ de longitud $\ge N$ se necesita el margen adicional (20). Elijo $(1+5v)/3<a<\alpha$, posible con $v<2/5$, por lo que también $a>5v/2$. Basta cubrir $I$ con bloques consecutivos de $L$ sitios, prolongando el último. El cuarto momento esperado del máximo $\Delta$ por bloques es $O(n^{1+5v-3a}(\log n)^4)=o(1)$. Cada fragmento extremo cuesta, antes de dividir, a lo sumo $L(2s_n^3+\Delta)$ al dominar el recuento sin centrar por el bloque entero con coeficientes uno y sumar el término principal. Dos fragmentos son despreciables porque $L/N\to0$. El máximo de las clases después del traslado queda fuera de esta prueba.

## 8. El óptimo esperado en (11), (21) y (21a)

Siempre en una sucesión con $w\to0$ y un número fijo de copias independientes, la cota inferior procede de §3 aplicado a los indicadores de sitios simples y $H\cap J$. Para cualquier $h>0$ fijo la unión de testigos es admisible eventualmente. Se obtiene una cota para la esperanza del máximo posterior al sorteo.

**Reducción de la cota superior.** El coste de retirar las repeticiones de (10) sigue siendo $o(1)$ en esperanza, pues la suma de cuadrados correspondiente a los primos retirados está dominada por $O_k(\sum R_j+\sum p^{-2})$ y el total por $O_k(1+\sum D_j)$. En $A'$ se descompone $F_p=\sum_j F_{p,j}$ según su resto único y se escribe $a_{p,j}=pW*F_{p,j}$. Con $Y_j=\sum_{p\in A'}X_{p,j}a_{p,j}^2$ se tiene $\sum_{p\in A'} |T_p F_p|^2\le\sum_j Y_j+o(1)$ uniformemente, ya que cada $L_p\ll_k1/p$.

Para índices distintos $i,j$ se tiene $\mathbb E E_E Y_iY_j\ll_k h+o(1)$ aun eligiendo $E$ al final. Cuando ambos grados son $\le1$ basta $|E|/n\le h$. Fuera de ese caso se usa la independencia de los grados de copias distintas en un sitio fijo, antes de la selección. Se tiene $\mathbb E D_i(x)\le s_n+O(n^v/M)$ para todo $x$ y
$$
 \frac1n\sum_{x=1-N}^{n+N}D_j(x)1_{\{D_j(x)\ge2\}}
 \le 2w+O((M+N+n^v)/n).
$$
Este último recuento vale con cualquier traslado del sorteo por (6). Los controles son simultáneos para todas las entradas. La diagonal de $Y_j^2$ cuesta $O(\sqrt h)$ por Cauchy. En los términos positivos restantes se puede extender $E$ a $I$. Como $\|a_{p,j}\|_\infty\le1+p/N$ y su variación en un paso es $O(1/N)$ al sumar sobre una clase, sumar por partes permite cambiar $X_{p,j}X_{q,j}$ por $1/(pq)$ con error medio $O(1/n+1/N)$ por pareja. La discrepancia de cada suma parcial del indicador es $\le1$. El error total es $o(1)$. Cauchy reduce la cota a
$$
 s_n E_I\sum_{p\in A',j}a_{p,j}^4/p.
$$

**Sumas parciales en dos y tres copias.** Para cualquier selección de etiquetas $(p,j)$ con masas $b_j$ y grados parciales $d_j$, la suma de los $a_{p,j}/p$ está acotada por la masa triangular de la unión de sus clases. Con dos copias, $d_1+d_2-d_1d_2$ da el indicador salvo un error dominado por $D_1D_2(1_{D_1\ge2}+1_{D_2\ge2})$, de media integrada esperada $o(1)$ por el cálculo anterior. El peso triangular de los términos dobles es $b_1b_2+o(1)$ por (7). La diagonal ausente cuesta $O(\sum p^{-2})$. Por $(s_n-b_1)(s_n-b_2)\ge0$, el mayor valor de $b_1+b_2-b_1b_2$ a masa total dada tiene pendientes $1,1-s_n$ en tramos de longitud $s_n$.

Con tres copias se usa $1-\prod_j(1-d_j)$. El error se domina por $\sum_j D_j1_{D_j\ge2}\prod_{i\ne j}(1+D_i)$, de media integrada esperada $o(1)$. Los términos de grado tres en $A'$ solo usan primos distintos. Condicionar en los dos últimos traslados permite (17) en el primero para el promedio triangular de cada centro, siempre que $2\alpha>5v$. Las subfamilias se incorporan a los coeficientes y los índices repetidos en el término principal cuestan $O(s_n\sum p^{-2})$. Basta promediar en el centro. No hace falta (20). La cota es ahora $1-\prod_j(1-b_j)$ salvo error de media esperada $o(1)$. A masa fija, concentrar cada par de masas interiores en un extremo reduce el producto de los complementos. Las pendientes son $1,1-s_n,(1-s_n)^2$.

**Recuperación de la cuarta potencia.** Si la cota por sumas parciales tiene pendientes $(1-s_n)^j$ para $0\le j<k$, seleccionar los $a_{p,i}>\lambda$ y restar $\lambda$ por unidad de masa da
$$
 \sum_{p,i}(a_{p,i}-\lambda)_+/p
 \le s_n\sum_{j=0}^{k-1}((1-s_n)^j-\lambda)_++\text{error}.
$$
El error puede tomarse uniforme en $\lambda$ porque lo es en toda la selección. Integrar contra $12\lambda^2$ en $[0,2]$ da la cuarta potencia, ya que $12\int_0^z\lambda^2(z-\lambda)\,d\lambda=z^4$. El factor adicional $s_n$ de Cauchy da finalmente $s^2 S_k$. Los costes $O_k(\sqrt h+h)$ desaparecen después del límite en $n$, lo que justifica ambos límites en (11) y (21). La conclusión concierne a la esperanza y a listas generadas por esos traslados.

### 8.1. Peso previo al sorteo y selectores posteriores, (21c)–(21d)

En una ventana fija de longitud $N$, el peso $F$, $|F|\le1$, y las columnas $Y_\lambda$ son previos al traslado de la primera lista. Las columnas son indicadores disjuntos, cada uno dentro de un resto módulo $Q_\lambda$ de cero, uno o dos factores primos distintos. Se entiende una columna por etiqueta, admitiendo pares ordenados y la columna única $Q=1$ cuando $d=0$. El coloreado en dos colores recupera las parejas con $p\nmid Q_\lambda$ por un factor $2^{d+1}$. Para los dos colores separados es suficiente la traza asociada a
$$
 T_{p,\lambda}=\sqrt{pQ_\lambda}\left\langle(X_p(\cdot+t)-1/p)Y_\lambda F\right\rangle .
$$
En efecto, $\sum1/Q_\lambda\le1+s_n+s_n^2$ y las normas de los dos vectores de coeficientes están acotadas. Reaplico la comparación positiva por parejas de filas de §7 antes de pasar a traslados independientes por primo, con $\Lambda=1+n^{2v}/M$ acotado pues $M\ge N$.

Para el Gram $G_p$ de la fila, si $d\le1$ entonces $pQ_\lambda=o(N)$ y $\operatorname{tr}G_p\ll \sum_\lambda 1/(pQ_\lambda)\ll n^{-u}$. Para $d=2$ el término centrador cuesta lo mismo. Como $pQ_\lambda>N$ por $3u>1$, el cruce propio de una columna cuenta cero o uno. Al sumar sus cuadrados se cuentan a lo sumo $N/p+1$ por disjunción. El coste es $\ll p n^{2v}(N/p+1)/N^2$. Así $\operatorname{tr}G_p\ll\rho_d$ con $\rho_d=n^{-u}+1_{d=2}n^{2v}/N$.

Para $g=F\sum_\lambda\sqrt{Q_\lambda}z_\lambda Y_\lambda$ se tiene $\langle |g|^2\rangle\le(1+n^{2v}/N)\|z\|_2^2$. La fila evaluada en $z$ es el perfil centrado de $g$ en un residuo uniforme dividido por $\sqrt p$. Por tanto, con $\Sigma=\sum_p\mathbb E G_p$,
$$
 z^*\Sigma z
 =\sum_p\frac1p\left(\frac1p\sum_{b\bmod p}|P_{p,B}(b;g)|^2\right)
 \le(1+o(1))n^{-u}\langle|g|^2\rangle .
$$
El paso es la cota de Gram del §4 para entradas complejas. Entre filas diferentes se usa la independencia ahora disponible, lo que cuesta a lo sumo $\operatorname{tr}(\Sigma^2)\le\|\Sigma\|_{\rm op}\operatorname{tr}\Sigma$. En las filas coincidentes basta $(\operatorname{tr}G_p)^2$. El total original se acota por
$O(\Lambda n^v(n^{-u}\rho_d+\rho_d^2))=o(1)$.
Para $d\le1$ basta $2v<\alpha$ y $v<2u$. Para $d=2$ se usa además $5v<2\alpha$. Esto recupera (21c) sin requerir que toda columna sea una clase completa.

En (21d), $I_j=1_{\{D_j=1\}}$ y $U_{p,j}=I_j X_{p,j}$ se forman con **toda** la copia, antes de recortar por $A'$. Si $R\ne\varnothing$ y $i\in R$, el indicador del patrón fuera de $R$ es el peso fijo al condicionar en todos los traslados salvo $t_i$. La actividad en $R$ está implícita en $\prod_{j\in R}B_j$. Se puede sustituir $B_i$ por $\sum_{p\in A_i}X_{p,i}$ pagando localmente la media de $D_i1_{D_i\ge2}$, de media integrada esperada $o(1)$. Todas las columnas de las otras $|R|-1$ listas se preparan como productos de sus $U_{q,j}$ de etiquetas distintas antes de conocer $t_i$. Son disjuntas porque cada lista simple da una única etiqueta en cada sitio. La selección $A_j\subseteq A'$ entra solo por los coeficientes posteriores. Este orden evita depender de $t_i$ al construir las columnas.

Con esas selecciones, repetir un primo entre dos listas en la parte sin centrar da cero por la disjunción de clases trasladadas del mismo primo. En la parte centrada reponer la coincidencia entre $p$ y una columna cuesta a lo sumo $2n^{-u}$ por sitio, porque allí hay a lo sumo una columna activa y tiene como máximo dos etiquetas. Una repetición entre las dos etiquetas restantes sigue dando cero. Por (21c), primero para ventanas y luego para el triángulo, $B_i$ se sustituye por $s_n\lambda_i$ con $\lambda_i=s_n^{-1}\sum_{p\in A_i}1/p$. Todos los errores admiten una envolvente de media integrada esperada $o(1)$, también para coeficientes que dependen del centro. Al iterar, las constantes ya extraídas son acotadas y los pesos de las listas aún no retiradas siguen siendo anteriores al traslado que se promedia. Los bits $I_j$ del patrón exterior se retiran por el caso $d=0$ con la lista entera, y los complementos por linealidad. Queda
$$
 \int 1_{\{P=P_0\}}\prod_{j\in R}B_j\,d\mu_x
 = s^{|P_0|}(1-s)^{k-|P_0|}\prod_{j\in R}\lambda_j+O_k(\epsilon_x)
$$
con $\mathbb E E_I\epsilon_x=o(1)$ simultáneamente para $R\subseteq P_0$ de tamaño $\le r_0$, incluido el vacío. Solo se suman finitos errores para $k$ fijo. Aquí $r_0=2$ o $3$ según la línea de (21b).

### 8.2. Comparación de productos, (21e)–(21f) y (21a)

Con $h_i=\lambda_i(1-\lambda_i)$, $\sum\lambda_i=m_0+b$ y $0\le b<1$, se define $\delta=(\sum h_i-b(1-b))/2$. Sustituir dos masas interiores $a,c$ por su versión de la misma suma en un extremo reduce $\sum h_i$ en $2d$ con $d=\min(ac,(1-a)(1-c))$. El producto $\prod(1-s\lambda_i)$ disminuye exactamente en $s^2d$ por el producto de los demás factores. La suma de los $d$ es $\delta$ y el exceso del producto inicial sobre $(1-s)^{m_0}(1-sb)$ es al menos $s^2(1-s)^{k-2}\delta$.

La disminución de $\sum_{i<j}h_i h_j$ es $a(1-a)c(1-c)+2d\sum_{\rm otros}h_i\le kd/2$. Si $k\ge7$ y $A_0=\sum h_i<k/(4(k-1))$, también es $\le d(1+2A_0)\le kd/4$ en cada paso porque $A_0$ decrece. Para $k/(4(k-1))\le A_0\le k/4$ se usa
$$
 \sum_{i<j}h_i h_j\le\frac{k-1}{2k}A_0^2\le\frac{k}{8}(A_0-1/4)\le k\delta/4 .
$$
Las raíces de la desigualdad central son los dos extremos escritos. Cada producto de tres índices se cuenta tres veces al ampliar las parejas por un índice distinto. Pagar $h_l\le1/4$ da exactamente (21f) con $c_k=k/2$ para $3\le k\le6$ y $c_k=k/4$ para $k\ge7$.

En cada patrón de probabilidad de referencia $\pi=s^{|P_0|}(1-s)^{k-|P_0|}$ expando $1-B_i=(1-\lambda_i)+(\lambda_i-B_i)$ solo en los activos. Se para una rama al alcanzar $r=r_0$ diferencias. Por (21d) los términos no constantes ya terminados promedian cero salvo el error común. En una rama detenida en $R$, $Z=\prod_{i\in R}(\lambda_i-B_i)$ tiene integral $O_k(\epsilon_x)$ y su módulo tiene integral $\pi\,2^r\prod_{i\in R}h_i+O_k(\epsilon_x)$. Se usa $|\lambda_i-B_i|=\lambda_i+(1-2\lambda_i)B_i$. Si quedan factores activos, multiplicar por cualquier producto en $[0,1]$ cuesta a lo sumo la mayor de las dos integrales de las partes positiva y negativa, es decir $\pi\,2^{r-1}\prod h_i+O_k(\epsilon_x)$. Si no queda ninguno, basta el error de la integral de $Z$.

Para un orden fijo cada $R$ aparece una sola vez por patrón que lo contenga. Si $L_R$ índices quedan después del último de $R$, la probabilidad de referencia de que todo $R$ esté activo y quede algún activo es $s^r(1-(1-s)^{L_R})\le s^{r+1}L_R$. En un orden uniforme $\mathbb E L_R=(k-r)/(r+1)$. La pérdida frente a $\prod_i(1-s\lambda_i)$ se acota entonces por
$$
 2^{r-1}s^{r+1}\frac{k-r}{r+1}\sum_{|R|=r}\prod_{i\in R}h_i+O_k(\epsilon_x).
$$
Para $r=2$ el factor de $\delta$ es a lo sumo $2s^3(k-2)c_k/3$. Para $r=3$ es a lo sumo $s^4(k-2)(k-3)c_k/12$. Las dos condiciones de (21b) hacen que la pérdida principal no supere la reserva $s^2(1-s)^{k-2}\delta$. De ahí (21e). Reponer la actividad múltiple cuesta como máximo la suma de las medias locales de $D_i1_{D_i\ge2}$, con media esperada integrada $o(1)$. Cambiar $s$ por $s_n$ en la función a trozos cuesta $o(1)$ uniforme a $k$ fijo. Se recuperan así las pendientes del §8 y la conclusión (21a).

En la franja numérica la primera condición de (21b) funciona para $3\le k\le31$ y falla ya para 32. La segunda funciona para $3\le k\le100$ y falla para 101. Esto delimita las condiciones suficientes. Para $k=150$ y $\lambda_i=1/2$, las cuatro primeras coordenadas activas sujetas a paridad impar conservan independencia en cada proyección de tres. La probabilidad de cero simultáneo es $\sum_{j=0}^3\binom{k}{j}(s/2)^j(1-s)^{k-j}$ porque para cuatro o más activos ese suceso es imposible. La diferencia respecto de $(1-s)^{75}$ supera $1/10000$ en la dirección que viola (21e). Es un contraejemplo en el modelo abstracto con solo esos momentos. No decide el óptimo aritmético para 150 copias.

## 9. El traslado excepcional y (22)

Con un centro común y $t=0$, el recuento en un intervalo de longitud $L$ que lo contenga es al menos $|A|(|A|-1)(|A|-2)/L-O(1)$ en la prueba de (17) con coeficientes uno. Diverge por $|A|\ge n^u s_n$ y $3u>1$. La adaptación de la primera lista al traslado podría restituir el mismo centro. Además, para $V=\sum_p1_{\{t_p=0\bmod p\}}/p$, los dos márgenes de dominación dan directamente
$$
 \mathbb EV^2\le\Lambda\left(\sum p^{-3}+\left(\sum p^{-2}\right)^2\right)
 \ll\Lambda n^{-2u}.
$$
Retener masa fija con probabilidad separada de cero requeriría $\Lambda\gg n^{2u}$, incompatible con el ahorro de (17) porque $2u+5v>2$. La libertad de $d_p$ en (19a) deja una sola elección por primo para todas las parejas. No da el recorte por el grado del sitio.

En (22) sea $T=n^{v/2}$ y escriba $m_A=|A|$, $h_T=\#\{D>T\}$ y $L_T=\sum_{D>T}D$ en $I$. Dos sitios distintos comparten a lo sumo dos primos, por $n^{3u}>n$. Si $l_p$ cuenta los sitios retirados de cada clase, entonces
$$
 L_T^2/m_A-L_T\le\sum l_p(l_p-1)\le2h_T(h_T-1)\le2L_T^2/T^2.
$$
Para $m_A=0$ no hay pérdida. En otro caso $m_A/T^2=O(1/\log n)$ permite concluir $L_T\le2m_A$ eventualmente. El coste cuadrático es $\le2m_A^2/n=o(1)$. Se recupera el argumento de [B-259, §6, punto 2](../../packets/espectro_farey/informe.md) con este umbral distinto. En la parte conservada Cauchy con $\sqrt{(D-1)_+}$ y $D\sqrt{(D-1)_+}$, usando $D^2(D-1)=D(D-1)(D-2)+2D(D-1)$, da bajo la hipótesis de (22)
$$
 (s^2+o(1))^2\le w(K+2s^2+o(1)).
$$
Por ello **si existiera** el $K$ uniforme se obtendría $w_*\ge s^4/(K+2s^2)>0$. Sin el corte un único centro ya da una tercera media factorial $\gg n^{3u-1}$. El paso de la media en traslados al caso excepcional recortado sigue abierto.

**Siguiente ensayo.** Para el objetivo bastaría una subfamilia de las parejas del intervalo original, contabilizadas con su sitio. Si se consiguen pesos $0\le b_x\le D(x)(D(x)-1)$ nulos fuera del recorte, $E_I b\ge c>0$ y $E_I b(D-2)\le K$ uniformemente, entonces $c^2\le w(K+2E_I b)$ por $b_x^2/(D-1)\le b_xD$ en los múltiples. Esto concreta qué retener al contrastar la vía de B-281. El supuesto pendiente concierne al traslado original y necesita controles simultáneos de masa y grado. No presupongo una conclusión de esa ficha.

## 10. Cotejos, cobertura y reproducción

Leí las instrucciones de entrada, el estado, el obstáculo, la ficha, las reservas y los relevos pertinentes. Revisé las últimas rondas del diario y el final del archivo histórico de intentos. La lectura completa se refiere al paquete B-277. En los antecedentes comprobé las demostraciones utilizadas y las secciones de contraste. En B-272 leí §§1–3, §4.1 y §14, además del alcance y §8 y anexo A de su revisión. En B-270 consulté el alcance y §5 del informe, en B-273 el informe completo, en B-259 el alcance y §§5–6, y en B-275 el alcance y §§1–3 con la parte correspondiente de la revisión. Los recuentos nuevos se han reconstruido directamente en este dictamen. No certifico el resto de esos trabajos ni los anexos previos ajenos a la pregunta. De B-281 consulté el relevo sin utilizarlo como premisa.

En el cotejo de entrega con `main` en `2e514ffaf7a617939c7cf4b6c0e5b4791b030ea2`, versiones 100/13/197, coinciden la ficha B-277, su reserva, el relevo de autor y las 21 huellas de antecedentes del manifiesto. Los cambios de catálogo y las otras producciones incorporadas desde la reserva no alteran las premisas de este dictamen.

**Huellas SHA-256.** Las rutas siguientes corresponden a la raíz de la copia revisada.

~~~text
fe03cf316caaf801e385c9e079b7fa97214e423628971af3127818d4a83ab194  docs/research/bottleneck-brief.md
15ed1208927166cd9a2afb3b2ffb5324ec3b85e289c3a78fcffbf38a5c19216e  research/packets/cuadrado_uniforme/informe.md
0f2d5a925d3583732d7738c21ce2bc7794858307307657fa8ed1d2c377193e16  research/packets/cuadrado_uniforme/verificar.py
c71f96d295b544ffb4482a9d7821f7707261fadfdc05e0b172b286c1dfbd4bf2  research/packets/signos_primos/informe.md
c244cfba40ddb662f5581f9a3501d6552afc9f1f316c3e0d0f1f587ddd13bbfe  research/packets/signos_primos/verificar.py
0820026361d28e8ca714aa03eed88da430ff7d7d237a70567af999c9759d2619  research/packets/signos_primos/alcance.md
504c43a8669967f1409c0042c0e5d58396e09545e227875e6046648623c836a6  research/packets/multiplicador_primos/alcance.md
ad215fc288f837c48631e63f23d20718a6be0bee9d68bbcad8be0358abd07ed9  research/packets/multiplicador_primos/informe.md
7e597760faa3edd82ec20c4a232242933ea91050c99dc1c8cc68d8a6f4365ff1  research/packets/multiplicador_primos/verificar.py
ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb  research/packets/energia_breve/informe.md
b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2  research/packets/energia_breve/verificar.py
d3d23c24f6b47c04d9f27c1900d39cb386002404f91c4ca70c4b940c583ca57d  research/packets/espectro_farey/alcance.md
488fca6078fef993845ff0f48a8002e24722447130463dc2123f89d3205c92b2  research/packets/espectro_farey/informe.md
9cbb11c121a12e7e0ee36f9f5475c116a4f9f29d99d73247b2fd36e2d51532db  research/packets/espectro_farey/verificar.py
cca08c0fc65dd11fc288619f20ce4701558764f8eae26e974c5322ed51259553  research/packets/ondas_exactas/informe.md
0c5436f387e7825dac7d218aee05c31cc10acefd05d7d4449bf0a8f0ded56c79  research/packets/ondas_exactas/verificar.py
8b9006a5be1f0138b1df9e48b6120adf4cae45d3d93b02fe21b98fd4d819298a  research/packets/ondas_exactas/alcance.md
58fd197b551095cb2b028ce05c966c1088bb96cfe81a0f9b390638301150e624  research/reviews/lectura_signos/informe.md
1fb5ef6b5df8ca451e7aadb4c762ff77689ee37ef202e90755ad0093ce65c60c  research/reviews/lectura_signos/control.py
b43ea5d5955678ccf9fd5092a3d66d084ab62f835bfad8df039ca8615d49382e  research/reviews/lectura_ondas/informe.md
23fd7688e7508e2821335f0ed6e6ef25cc9149827c538ce7b9a046b681dd26e7  research/reviews/lectura_ondas/control.py
abeeb41752cd2dbad38c479a25510bf8148a639448470e20a30491ff611b54a2  research/reviews/lectura_cuadrado/control.py
~~~

El contraste de §6 se hizo en lectura sobre la referencia facilitada, fuera de la entrega. Las huellas de esa versión son

~~~text
d03dd6156165fc92e488b3fec35a574c8f7c9df55125cec0f3eebdf95d7256e1  green-tao-0404188.pdf
aa4efd53332c38633a7198c025cf4617f4eea860a6c5b6aeb7f9a90cb8d9d7b4  green-tao-0404188.txt
~~~

**Ejecuciones.** Python 3.12.14 y Git 2.56.1. Desde la raíz de la copia, para cada `f` de los seis programas `verificar.py` y los tres `control.py` del manifiesto se ejecutaron los cuatro modos siguientes, con tope de ocho segundos y 2 000 000 000 bytes de espacio de direcciones por proceso.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
~~~

Los 36 procesos devolvieron respectivamente 0, 0, 10 y 10 en cada grupo. Las salidas se compararon byte a byte entre los dos intérpretes de cada par. Las positivas comenzaron por `CONTROL_OK`, las negativas por `VIOLATION:`, sin salida de error. El proceso más largo de la pasada conjunta duró unos tres segundos. La salida del autor coincide con su §9, incluido el rechazo del doble cobro de la misma clase. En el [control independiente](control.py) salieron

~~~text
CONTROL_OK peso 9 simetría (1032, 15, 60) copias (11025, 26324, 484643) máscaras (4758, 9216, 1056) trazas (18, 15774, 210, (588, 128)) patrones (1440, 7) malla (22879, 88) cotas (13660831, 79540915, 54127231)
VIOLATION: peso elegido tras el traslado 5 19600 4900
~~~

* La mutación hace que el peso sea la clase elegida por el propio traslado en 35 sitios. En $p=5$ la suma de cuadrados multiplicada por $p$ es 19 600 frente a 4 900 con el segundo índice independiente. Esta prueba invalida el intercambio de promedios adaptativo. La variante con peso previo cumple la identidad.
* Los recuentos de transporte recorren 15 tablas, 1032 sitios múltiples en total y 60 cortes, en intervalos sin plegar. Se prueban las dos versiones de la desigualdad de transporte y el recorte de (22). El ensayo de copias recorre los 11 025 pares de traslados relativos de tres copias en un período de 105, con 26 324 comprobaciones de disjunción por pareja. Para las máscaras se recorren las señales binarias de signo y todas las asignaciones disjuntas en un período de seis, con identidad exacta de varianza en 4758 sitios contados con su señal.
* Precisión sobre el §9 del autor. Las 82 944 cuádruplas etiquetadas se cotejan en las dos disposiciones de la traza. En su función `trace` las 64 comparaciones de medias completas y las 124 dominaciones agrupadas se calculan para la disposición $(p,q),r$. En el control independiente se hacen 18 comparaciones de grupos completos, 15 774 de intervalos incompletos y 210 identidades entre la traza por filas y por columnas, totales de las **dos** disposiciones. Hay productos interiores negativos en ambas, antes de elevar al cuadrado.
* Para los selectores se emplean polinomios aleatorios de grado menor que dos o tres sobre el cuerpo de cinco elementos. Se verifican 1440 momentos y sus partes centradas, con siete casos en los que la probabilidad de cero simultáneo difiere de la independencia completa. La progresión $137+30i$ para $0\le i<5$ verifica las dos fórmulas de numeradores de §6 y del anexo B. El contraste de malla del anexo recorre 22 879 puntos y 88 puntos en su interior certificado. Las cifras usan sumas racionales dirigidas.
* Se ejecutaron `git diff --check` y `python3 tools/check_public.py` sin incidencias, este último sobre 2588 archivos, 482 módulos, 272 lemas y objetivos, 140 investigaciones y cuatro reservas. También se usó `git diff --no-index --check /dev/null` para cada archivo nuevo, sin diagnóstico de espacios. El código 1 en este último cotejo corresponde a la diferencia de contenido.

Son controles finitos de identidades y márgenes. La prueba asintótica es escrita. No se ejecutó Lean, no se cambió el catálogo y no se decidió ninguna promoción de estado.

## Anexo A · Una mejora independiente del margen de densidad fija

Este anexo propone una variante del apartado de (9a) y explicita cómo influye una separación conocida. No forma parte de las afirmaciones que atribuyo al autor.

### A.1. Reparto simétrico

En cada sitio cubierto $y$, incluidos los múltiples, sorteo una sola de las $D(y)$ etiquetas con probabilidad uniforme. Para $x\in J$ y un primo activo, la pérdida esperada respecto de la clase completa es
$$
 \overline\Delta_p(x)=\sum_{y\in H}
 K_p(x,y)\frac{D(y)-1}{D(y)},\qquad
 K_p(x,y)=pW(x-y)X_p(x)X_p(y).
$$
El núcleo es simétrico y no negativo. Puedo aumentar la suma de transporte a todo $H\times H$. Escribiendo $d=D(x)$ y $e=D(y)$ en este conjunto,
$$
 d\frac{e-1}{e}+e\frac{d-1}{d}=d+e-d/e-e/d\le(d-1)+(e-1).
$$
Al intercambiar $x,y$ en la mitad de la suma resulta
$$
 \begin{split}
 E_{H\cap J}D\sum_p\overline\Delta_p
 &\le\frac1n\sum_{x,y\in H}\sum_p K_p(x,y)(D(y)-1)\\
 &\le (s+o(1))E_H D .
 \end{split}
$$
La última desigualdad extiende solo $y$ a la recta y usa (7) contra los otros primos. En el segundo paso de §2 se puede usar el vector medio de $P_p$ por Jensen, o integrar la minoración lineal de $S^2$ en las pérdidas. El centrado cuesta $o(1)$ uniformemente en todas las realizaciones. Alguna realización disjunta alcanza por tanto
$$
 C_n^{(1)}(|H|/n)\ge s^2+(1-4s)E_H D-o(1). \tag{A1}
$$
Esto ampliaría a $s\le1/4$ el margen a densidad fija para $C_n$ con el mismo $S_k$. El cambio de coeficiente utiliza una asignación de los múltiples. No se reclama (A1) para los indicadores que los suprimen todos.

### A.2. Usar la separación observada

Para cada una de las tres pruebas $X_n$ de la tabla, sean $k$ fijo y $A_X,B_X$ los dos parámetros siguientes.

| $X_n(h)$ | Restricción | $A_X$ | $B_X$ |
|---|---|---:|---:|
| $C_n(h)$ | $s\le1/4$ | $S_k s^2$ | $2S_k(1-4s)$ |
| $B_n(h)$ | Todas las franjas del §1 | $16k(1-s)^{4k}s^2$ | $32k(1-s)^{4k}$ |
| $U_n(1,h)$ | $k=\lceil1/s\rceil$ | $ms^2+(1-ms)^2$ | $2m$ |

Supongo $0<h_0\le1$ y $\limsup_n X_n(h_0)\le L<A_X$. Entonces
$$
 kL>h_0 B_X,\qquad
 w_*\ \ge\ \frac{h_0 A_X}{kL-h_0 B_X}\ >\ \frac{h_0}{k}. \tag{A2}
$$
En consecuencia la fracción central puede reemplazar a $h_0/k$ en el exponente de §5 bajo esta hipótesis.

En efecto, escojo minimizadores de $w$ en tamaños con $w\to w_*$. Para las dos primeras líneas sea $\tau_n=|H|/n$. En la primera uso (A1) y $E_H D\ge2\tau_n$. En la segunda uso $E_{H\cap J}D^2\ge s^2+2\tau_n-o(1)$. La prueba de copias de §3 da en los dos casos una unión de densidad a lo sumo $\min(1,k\tau_n)$ en la que se alcanza $A_X+B_X\tau_n-o(1)$. Si $k\tau_n>1$ solo se usa el tamaño trivial de la unión, manteniendo el mismo recuento en cada copia.

En la tercera línea elijo una ventana completa de las disjuntas iniciales con densidad $\tau_n$ de $H$ a lo sumo $w+o(1)$ por el promedio. En esa ventana cada copia completa aporta el momento factorial $s^2+o(1)$ y además el término lineal $\ge2\tau_n$ sobre $H$. Si $\theta=0$ y fue necesario quitar masa $o(1)$ a la última, el término lineal cae a lo sumo $o(1)$ por (6). Si $\theta>0$ en la copia adicional basta su momento factorial. Como en §5, desplazar por enteros consecutivos pierde $o(1)$ en los bordes. Se obtiene la misma estimación de masa y densidad para la tercera línea ahora con divisor $N$.

Paso a una subsucesión con $\tau_n\to\tau\le w_*$. Si sobran sitios en la unión, tomo los de mayor valor del integrando, que es no negativo. Con divisor de tamaño $J_0=n$ o $N$, los $\lfloor h_0J_0\rfloor$ mejores conservan al menos la fracción $\min(1,\lfloor h_0J_0\rfloor/\#\mathrm{unión})$. Para tamaños grandes la unión no está vacía porque $A_X>0$. Así
$$
 L\ge (A_X+B_X\tau)\min(1,h_0/(k\tau)),
$$
tomando el mínimo igual a uno para $\tau=0$. Como $B_X\ge0$ y $L<A_X$, es forzoso $\tau>h_0/k$. Al despejar se obtiene (A2). La condición que daría el margen sigue siendo una cota superior por demostrar.

## Anexo B · Variante de (16) con la versión cualitativa de densidad relativa

El [teorema 1.2 de Green y Tao, p. 2](https://arxiv.org/pdf/math/0404188v6) afirma que todo subconjunto de los primos de densidad relativa superior positiva contiene infinitas progresiones aritméticas de cada longitud fija. Este enunciado también basta para deducir (16) si se cambian los dos denominadores de las variables del toro.

Para $k\ge3$ fijo, supongo que falta una progresión de $k$ primos en $(n^u,n^v]$ para infinitos tamaños. En cada uno, con $P=n^v$, el intervalo $(P/32,P]$ está íntegramente dentro de la franja para $n$ grande, y contiene $\gg P/\log P$ primos por §1. Lo divido en un número fijo de intervalos de razón a lo sumo $3/2$. Escojo uno con $\gg P/\log P$ primos y paso a una subsucesión en la que el extremo superior de cada elegido sea menor que la cuarta parte del extremo inferior del siguiente. La unión de los primos de los intervalos elegidos tiene densidad relativa superior positiva, evaluando en los extremos $P$ y usando $\pi(P)\ll P/\log P$. Una progresión creciente de al menos tres términos no puede cruzar entre ellos. Si su último intervalo empieza en $L$, el salto desde uno anterior excede $3L/4$, mayor que la anchura del último y que la distancia entre dos términos de los intervalos anteriores. No cabrían dos términos a ninguno de los dos lados de ese salto. Esto contradice el teorema 1.2, por lo que todas las franjas suficientemente grandes admiten una progresión $p_i=q+id$, $0\le i<k$. No se ha exigido que el paso sea grande.

Elijo $A_0 d p_1\equiv1\bmod q$ y $-B_0 d q\equiv1\bmod p_1$. Los inversos existen porque $q,p_1$ son primos distintos y $d=p_1-q$. Pongo
$$
 L_i=\frac{((1-i)A_0p_1+iB_0q)p_i-i(1-i)}{qp_1}.
$$
Reducir el numerador módulo $q$ y $p_1$ da cero en ambos casos. Se obtiene
$$
 (1-i)\frac{A_0}{q}+i\frac{B_0}{p_1}-\frac{L_i}{p_i}
       =\frac{i(1-i)}{qp_1p_i}. \tag{B1}
$$
Para $i=0,1$ los numeradores son los inversos elegidos. Para $i\ge2$ y $n$ grande no se anulan módulo $p_i$ porque $0<|i(1-i)|<p_i$. La discrepancia de fases en $I$ es $O_k(n^{1-3u})=o(1)$. Sobre cada período de $qp_1=o(N)$ se recorre la malla producto exacta en $(A_0x/q,B_0x/p_1)$. La transformación $(z,z')\mapsto(z,z'-z)$ conserva la medida uniforme del toro y da las variables $X,Y$ para $X+iY$. Con (B1) se repite el paso de frontera y de área de §6. Esta vía conserva una entrada externa cualitativa y prescinde del recuento cuantitativo de progresiones. No se modifica la prueba de autor ni se propone como antecedente necesario para el resto del dictamen.
