# B-257 · Dictamen sobre los giros comunes

Codex, revisión independiente `lectura_giros`, lote 121, 27 de diciembre de 2026 UTC. He leído íntegros el [informe de giros_comunes](../../packets/giros_comunes/informe.md), el [verificador](../../packets/giros_comunes/verificar.py) y el [recibo](../../packets/giros_comunes/gate0_receipt.json). Los números entre paréntesis remiten al informe. La prueba adicional del anexo es mía y queda pendiente de otra revisión.

**Dictamen favorable como prueba escrita en los dominios del informe.** No encontré un error que invalide sus resultados. El primer paso que falla al intentar extenderlos es olvidar el origen de las llegadas en (8). Incluso restringiendo a orígenes múltiples, la existencia de una segunda fila con puntuación apreciable sería una hipótesis adicional. La construcción del autor separa las llegadas simples de las de grado comparable. La variante del anexo aborda las salidas de grado dos planteadas en su relevo.

| Resultado | Alcance que considero justificado |
|---|---|
| (1)–(7) | Se admite $Kw^2\to0$ para la comparación recortada. En (7) hace falta también $\max t_h\to0$. La medida de partida cuenta parejas ordenadas. |
| (8) y §2.3 | Para saltos $o(n)$ se identifica el resto de la clase entera, incluidos los sitios simples. El enlace con el primer coste de B-196 y la deducción condicional de un margen son correctos. |
| (9)–(11a) | Se acotan representantes de cada residuo y luego el número total ponderado, fuera de las excepciones indicadas. Dos listas breves apenas pueden compartir alternativas mediante enteros distintos. |
| (11b)–(11c) y §3.5 | La media de la suma de las tres mayores entradas es estrictamente menor que $2{,}361012$ en límite superior. Se conservan el repertorio de las clases, la distinción de los dos tipos, la banda y el peso $1/(sp)$. |
| (11d) | Con el tope de llegada, la masa que admite algún compañero de puntuación fija es despreciable en el régimen indicado. No hay aquí una afirmación de existencia de tales compañeros. |
| (12)–(18) | El ejemplo de particiones cumple las cuotas, los dos regímenes de saltos y la cota agregada de errores declarados. La suma de las tres mejores entradas llega a tres en ese modelo. |
| Problema 688 | Sigue faltando excluir $w\to0$ en una banda o demostrar otra condición suficiente. No cambia la cota general $1/e$. |

**Ensayo y regla de parada.** Ataqué primero el posible factor perdido al sumar los errores de llegadas sobre $K$ grupos y luego el doble cobro de una alternativa. Busqué salidas simples, orígenes de grado dos, representantes distintos del mismo residuo, desplazamientos con vuelta y alteraciones del núcleo en la reparación. El criterio fue reconstruir las estimaciones uniformes o exhibir el primer paso inválido, y discriminar qué hipótesis faltaría para volver de las particiones a los primos.

## 1. La comparación que permite $Kw^2\to0$

Trabajo con exponentes fijos $1/e<u<a<3/8$, $a<v<1/2$. Se usa una clase $b_p$ por cada primo de $P=(n^u,n^v]$ y $A=(n^u,n^a]$ en primos. Todas las medias $E$ pesan $1/n$ en $[1,n]$. Fuera de ese intervalo prolongo por cero salvo cuando indico expresamente el ciclo. Escribo $s_J=\sum_{p\in J}1/p$, $X_p=1_{x\equiv b_p\bmod p}$, $D_J=\sum_J X_p$, $U_J=1_{D_J>0}$, $g_J=D_J-U_J$, $f_J=g_J/s_J$ cuando $s_J>0$. Omito el subíndice para $P$. Distingo siempre $f_A$ de $f(x+0)$, que en el informe pueden recibir ambos el símbolo $f_0$. Sean $B=\{D\ge2\}$, $w=Eg$, $\rho=n^{2v-1}+n^{-u}$, $\epsilon=w+\rho$.

Las masas de bandas fijas $(b,c]$ de exponentes positivos hasta 1 son $\log(c/b)+O_b(1/\log n)$. En efecto, cada potencia $p^j$ en $(m,2m]$ aporta $\log p$ a $\log\binom{2m}m$, sin términos negativos de las demás potencias. Sumando en escalas diádicas resulta $\sum_{d\le X}\Lambda(d)=O(X)$, luego $\pi(X)=O(X/\log X)$ al separar en $\sqrt X$. En $\log(\lfloor X\rfloor!)$ quitar los pisos de las contribuciones de $\Lambda$ cuesta $O(X)$. Dividiendo por $X$, integrando $\log t$ y descontando $\sum_{p,j\ge2}\log(p)/p^j<\infty$ se obtiene $\sum_{p\le X}(\log p)/p=\log X+O(1)$. La suma por partes con $1/\log t$ da la afirmación con $s_A,s$ separados de cero.

El resto chino y un redondeo por pareja distinta dan $ED=s+O(n^{v-1})$, $ED(D-1)=s^2+O(\rho)$, pues la diagonal omitida vale a lo sumo $n^{-u}s$. Como $g^2+g=D(D-1)$ y $1_B D\le2g$, resultan (2), $\|f\|_2=O(1)$ y $E1_B\le w$. Todos los recuentos se mantienen con clases libres.

### 1.1. Centrar las etiquetas antes del recorte

Doy una prueba directa que evita multiplicar el error de redondeo por $\sqrt K$. Para $J\subseteq P$, sea $t=s_J$, $b_J=E1_BD_J$, $v_p=1_{p\in J}-t/s$. Entonces $\sum v_p/p=0$, $\sum|v_p|\le 2tn^v$. En el cuadrado de $\sum v_pX_p$ restringido a $B$, los términos cruzados ya están soportados en $B$. Su término principal es $-\sum v_p^2/p^2$ y el error es a lo sumo $4t^2 n^{2v-1}$. Para la diagonal uso $v_p^2\le2(1_{p\in J}+t^2/s^2)$. En $B$, $D_J-tf=\sum v_pX_p+t/s$. Se deduce
$$
 \|R_J\|_2\ll\sqrt{b_J}+t\sqrt\epsilon,\qquad
 R_J=1_B(D_J-tf).
 \tag{R}
$$
También $g_J-tf=R_J-1_B U_J$. Para recuperar con precisión (3), uso $E D_Jg=E D_J(D-1)$, $EU_Jg\le w$ y la cota superior $E g_J^2\le t^2+|J|^2/n$. Al desarrollar el cuadrado resulta
$$
 \|g_J-tf\|_2^2\le (|J|+t|P|/s)^2/n+2(t/s)(w+t n^{-u}).
$$
En particular $\|f_A-f\|_2\ll\sqrt\epsilon$. La ventaja de (R) es $\sum_h b_{J_h}\le2w$ para cualesquiera grupos disjuntos.

La franja auxiliar es importante. Si $d=D_A$, una terna de primos distintos da a lo sumo un sitio ya que $3u>1$. Por tanto
$$
 (E d(d-1))^2\le w E d^2(d-1)_+
 \le w(n^{3a-1}+2E d(d-1)).
$$
El primer miembro está separado de cero. Así $w\gg n^{1-3a}$. En $\rho_0=n^{2a-1}+n^{-u}$ los exponentes tras dividir por esta cota al cuadrado son $8a-3<0$ y $6a-2-u<0$. Esto da (4) aun si $\rho$ es mucho mayor que $w^2$. No extendería sin argumento esta elección de $A$ a una banda con $u\ge3/8$.

### 1.2. El núcleo de la estimación

Cada primo seleccionado tiene **un** entero $h_p$ en un conjunto común $\mathcal H\subseteq[1-n,n-1]$ de tamaño $K$. Sean $J_h=\{p:h_p=h\}$, $t_h=s_{J_h}$, $t=\sum t_h$, $t_*=\max t_h$, $f_h(x)=f(x+h)$ y $C_h=E ff_h$.

Centro las copias cíclicas de $D_A$ en $s_A$. Su matriz de productos tiene entradas $O(\rho_0)$ fuera de las coincidencias módulo $n$. Al elegir un origen común hay dos tramos, cada uno con un redondeo por pareja de primos distintos. Una diagonal superviviente exige que el primo divida el entero de ese tramo, no nulo y de módulo menor que $n$. Hay a lo sumo dos por tramo. Los representantes repetidos de un residuo cíclico son a lo sumo dos y su contribución cuesta $O(\sum b_h^2)$ para pesos $b_h$. Por Cauchy, para $b_h\ge0$,
$$
 \sum b_h E f(x) f_A(x+h)
 \ll (w+\sqrt{\rho_0})\sum b_h+\|b\|_2.
$$
Aquí la copia cíclica del grado solo mayora la copia sin vuelta del exceso. Con (4) se obtiene (5). Los pesos $t_h$ tienen suma acotada y suma de cuadrados $\le t t_*$. Sustituir $f_A$ por $f$ cuesta $O(\sqrt\epsilon)$ después de ponderar, lo que prueba (6).

Para $m_h=\min(f_A(x+h),Lf)$, $L\ge1$, se tiene $\|m_h\|_2\ll1$ y $\sum\|m_h\|_2^2\le L\sum E f(x)f_A(x+h)\ll L(\sqrt K+Kw)$. Multiplico (R) por $\|m_h\|_2$, aplicando Cauchy en $h$ solo al sumando de $\sqrt{b_{J_h}}$. El resultado es
$$
 \sum E m_h |D_{J_h}-t_hf|
 \ll \sqrt{Lw(\sqrt K+Kw)}+\sqrt\epsilon .
$$
Al cambiar $f_A$ dentro del mínimo, el coste con $t_hf$ es $O(\sqrt\epsilon)$. Para el coste con los grados observo en $y\in[1,n]$ que
$$
 \sum_h D_{J_h}(y-h)\le \sum_{p\ \mathrm{seleccionado}}1_{y\equiv b_p+h_p\bmod p}.
$$
El mayorante tiene norma dos acotada por el mismo recuento de clases. Se paga una vez $\|f-f_A\|_2$. La última sustitución en el término de referencia cuesta $\sum t_h E f(f_h-Lf)_+\le \sum t_h E f_h^2/L\ll1/L$. Esto da las dos formas de (1), con valor absoluto antes de la media. En (1a) es legítimo maximizar por primo y separar los dos signos **de las medias de fila**. La variación de (1) deja marcar cada par $(x,h)$ pero no da variación individual por etiqueta dentro de ese par.

Para $T(x)=(a'x+b')/c'$ en el ciclo se fijan finitísimos pares $(a',c')$ invertibles con $a'\ne0,c'>0$. Dentro de cada par, dos constantes distintas producen una traslación relativa no nula. Sumando las normas de los bloques se pierde solo una constante fija. A la llegada, $c'y=a'x+b'+jn$ da un número acotado de posibles $j$. Cada uno determina un residuo de $y\bmod p$ pues eventualmente $p>c'$. Esto reemplaza la mayoración anterior por un número acotado de grados. No se usa (8) para esas permutaciones.

### 1.3. Intervalos elegidos después de ambos extremos

En cada nivel de una partición diádica del orden de $P$, (R) da $\sum_J\|R_J\|_2^2\ll\epsilon$. Parto $[0,s)$ por masa y asigno los primos por sus extremos izquierdos. Detengo al primer nivel de longitud $\le\epsilon$. La masa de cada parte final es $\le\epsilon+n^{-u}$. Un intervalo se obtiene con hasta dos partes completas por nivel y dos trozos finales. Para un trozo $I\subset J$ basta $|R_I|\le |R_J|+2s_J f$. La suma de las normas dos de los máximos por nivel da
$$
 \left\|\sup_{I\ \mathrm{intervalo}}|R_I|\right\|_2\ll\sqrt\epsilon\log(2/\epsilon).
$$
Omitir $p$ divide un intervalo en a lo sumo dos. Como $1_B U_I$ está dominado por $1_B$, el máximo de $|f_I-f|$ para $s_I\ge\mu$ cuesta en norma dos $O(\sqrt\epsilon\log(2/\epsilon)/\mu)$. Es un máximo **común en el destino** antes de aplicar Cauchy al grado de llegada. Esto justifica §1.4 hasta la elección por incidencia. Para una sola subfamilia común de masa separada de cero basta (3).

## 2. Qué detecta una pareja y qué registra la clase

Sea $w\to0$, $Kw^2\to0$. Entonces $z=w\sqrt K+Kw^2\to0$ y $L=z^{-1/3}$ deja error $O(z^{1/3}+\sqrt\epsilon)$ en (1). Si además $t_*\to0$, (6) anula la suma de las referencias. Para $c>0$ fijo y $L\ge c$,
$$
 c f\,1_{f_h\ge cf}\le\min(f_h,Lf).
$$
Multiplicando por $D_{J_h}$ resulta (7). El denominador de la probabilidad es $E D(D-1)\sim s^2$, y $s f D=D(D-1)$. Si se autoriza el cero en todos los primos y se suprime la dispersión, la probabilidad para $c=1$ vale uno. Permitir variar $h_p$ por sitio también invalidaría el argumento de la llegada.

Para aislar el primer fallo de una lectura sin recorte defino tres contribuciones con la misma suma $\sum_h E D_{J_h}$ aplicada a cada integrando. Son
$$
 \underbrace{\min(f_h,Lf)}_{\text{recorte}},\qquad
 \underbrace{1_{D=1}f_h}_{\text{simple}},\qquad
 \underbrace{1_{D\ge2}(f_h-Lf)_+}_{\text{aumento grande}}.
$$
Suman $f_h$ donde $D_{J_h}>0$. En particular, el segundo término queda entero en el resto incluso para $L$ arbitrariamente grande.

Para una fila $p$ y $z_p=b_p+h_p\bmod p$, en esa clase de llegada se tiene
$$
 g=D_{P\setminus\{p\}}-1_{z_p\ne b_p}U_{P\setminus\{p\}}.
$$
La suma de los grados sin $p$ en la clase completa, multiplicada por $p/n$, vale $s-1/p+O(p|P|/n)$. La franja excluida al volver a $x=y-h_p$ cuesta a lo sumo $s|h_p|/n+p|P|/n$ en esa escala. Se excluye al principio si $h_p>0$ y al final si $h_p<0$. Bajo $\max |h_p|=o(n)$ resulta
$$
 \sum_h E D_{J_h} f_h=t-M'/s+o(1),\qquad
 M'=\sum_{p:\ z_p\ne b_p} E X_{p,z_p}U_{P\setminus\{p\}},
$$
con la suma solo sobre seleccionados. Restar (1) prueba (8). Si $M'=o(1)$ y $t_*=o(1)$, **la suma de simple y aumento grande es $t+o(1)$**. Ni una de esas dos cantidades por sí sola ni la proporción ordinaria de sitios quedan determinadas. En el modelo original de §4.1, (13) coloca asintóticamente todo el peso de los primeros saltos en la segunda contribución de la descomposición.

### 2.1. Deducción exacta para Erdős 688

Para $T=P\setminus A$, $M=E U_A D_T$, $r=s_T/s_A$, $F=g-g_A$, la identidad puntual
$$
 (F-rg_A)^2+F+r^2g_A
 =2(1+r)U_A D_T+D_T(D_T-1)+r^2D_A(D_A-1)-2rD_A D_T
$$
se verifica en $D_A=0$ y $D_A>0$ por separado. El promedio de los tres últimos términos es $(s_T-rs_A)^2+O(\rho)$. Esto recupera [B-196 (1)](../../packets/choque_entre_bandas/informe.md) y da $M\le w\ll M+\rho$, ya que $r$ tiende a un valor positivo finito. Las clases superiores minimizan $M$ una a una con las inferiores fijas.

Si se forzara una violación uniforme de (7) en cualquier sucesión con $w\to0$, se obtendría $w\ge b>0$ eventualmente para toda elección por negación secuencial. Para cada corte fijo $\exp(-1-b)<\xi<u$ hay capacidad $(-\log \xi+o(1))n$, incluido el redondeo $O(\pi(n))$. Una cobertura necesitaría $(1+b)n$ porque añadir clases no disminuye el exceso. La monotonía en el corte, seguida de $\xi\downarrow\exp(-1-b)$, da $\limsup\varepsilon_n\le \exp(-1-b)$ sin suponer alcanzado el supremo. También una sucesión de cortes tendentes a $1/e$ con $o(n)$ huecos exigiría $w\to0$, comparando primero con la capacidad de cada corte fijo menor. Ninguna de las cotas revisadas obliga a violar (7) ni a disponer siquiera de dos alternativas baratas.

## 3. Cuántos enteros sirven y cuándo interviene otro primo

Escribo $Y_p(h)=pE X_p1_B f_h$ y $\theta_p=pE X_p1_B$. La suma ponderada de los máximos por fila del error al pasar a $f_A$ es $O(\sqrt\epsilon)$ por la mayoración en la llegada de §1.2 de este dictamen, eligiendo un solo maximizador por primo. Se puede explorar así todo $[1-n,n-1]$. Para un umbral fijo $\gamma>0$ retiro los errores mayores que $\gamma/2$ y las $\theta_p>\sqrt w$, con coste de masa $O_\gamma(\sqrt\epsilon)$ por $\sum_p\theta_p/p\le2w$.

En una fila restante escribo $x=b+pi$ con $1\le b\le p$ y $0\le i<N=n/p+O(1)$. Para $h=c+pj$ de residuo fijo, el mayorante de $s_A f_A(x+h)$ es un grado en $i+j$ de clases de $A\setminus\{p\}$, extendidas por congruencia. Esta extensión solo aumenta la suma al salir del intervalo. Extraer $p$ es válido aun si $p\in A$ pues $g_A\le D_{A\setminus\{p\}}$.

Para $M$ valores distintos de $j$ con $Y_p(h)\ge\gamma$ promedio esos grados. Tras centrar, la suma de los cuadrados de sus coeficientes en frecuencias $k/r$ está acotada por
$$
 M^{-2}\sum_{j,j'}\sum_{r\in A\setminus\{p\},\ r\mid j-j'}1/r
 \ll M^{-1}+n^{-u}.
$$
Se ha reincorporado la frecuencia cero por período solo para mayorar la energía. Una diferencia no nula tiene módulo $<2n$ y a lo sumo dos divisores admitidos eventualmente. La separación circular es $\ge n^{-2a}$. Integrar el cuadrado de un polinomio de $N$ términos sobre arcos disjuntos de esa longitud, más su variación en cada arco, cuesta a lo sumo $(n^{2a}+4\pi N)$ por la suma de cuadrados de los coeficientes. Esto se sigue de Parseval y $\|G'\|_2\le2\pi N\|G\|_2$. La traspuesta conjugada tiene la misma norma. Como $N\ll n^{1-u}\ll n^{2a}$, al dividir por $n/p$ se obtiene (10). Es la parte de [saltos, §1](../../../concentracion/ronda7/saltos.md) que requiere verificar de nuevo la longitud.

Cauchy sobre los índices de $B$ deja la cota inferior $\gamma s_A/2$ frente a $s_{A\setminus\{p\}}\theta_p+O(\sqrt{\theta_p\,p n^{2a-1}(M^{-1}+n^{-u})})$. Se absorben el primer término y la parte de $n^{-u}$, pues $2a+v-1-u<0$. Sale (9) por residuo.

Para contar residuos pongo $A_p(h)=pE X_{p,b_p+h}f$, también para un representante no centrado. Si $k_p$ cuenta los residuos con puntuación $\ge\gamma$ y $m$ suma sus indicadores, $y=\sum k_p/p$ satisface
$$
 \gamma y\le E mf,\qquad
 Em=y+O(n^{v-1}y),\qquad
 \operatorname{Var}m\le y+O(\rho y^2+n^{v-1}y).
$$
En la última desigualdad se descuenta la diagonal del mismo primo y se usa $\sum k_p\le n^v y$. Cauchy tras centrar y $Ef=w/s$ dan $y=O_\gamma(1)$ aun antes de acotar cada $k_p$. Por $Y_p(h)\le A_p(h)$ y $\theta_p\le\sqrt w$ fuera de la excepción, resulta (11). El denominador $p n^{-0{,}262}$ corresponde específicamente al ejemplo $a=0{,}369$.

Para listas $H_1,H_2$, las coincidencias por **enteros distintos** cuestan a lo sumo $2n^{-u}|H_1||H_2|$ en masa recíproca. Basta contar divisores de cada diferencia no nula, de módulo $<2n$. Como $8u<3$, hay $u<b<\min(a,(3+u)/9)$. La prueba de (4) en $(u,b]$ da $n^{-u} w^{-3}\ll n^{9b-3-u}=o(1)$. Queda (11a), con el cero incorporable a cualquiera de las listas.

### 3.1. El sentido de (11d)

Sea $V_h=\{q:A_q(h)\ge\gamma\}$. Conservando por cada $(q,z)$ un solo representante de $z=b_q+h\bmod q$ se gasta a lo sumo $t_*y$ en $\sum_h t_h s_{V_h}$. Para cada $h$ fijo, la masa eliminada está en los divisores de los otros $K-1$ saltos menos $h$. Por (11a),
$$
 \sum_h t_h s_{V_h}\le t_*y+2 n^{-u}(K-1)t.
$$
En $D(x+h)\le R/w$ se tiene $f_h\le R/(s w)$. Sustituir la existencia del compañero por la suma de sus incidencias y contar solo los pares **distintos** da un factor a lo sumo $(1+n^{2v-1})t_hs_{V_h}$ en cada grupo. De aquí (11d), también para el compañero elegido después de los dos sitios. Si el primer primo estuviera incluido como su propio compañero aparecería una diagonal sin esa cota.

Con $R,\gamma>0$ fijos, $K=O(w^{-2})$ y $t_*=o(w)$ se pierde $o(1)$. Por tanto, si el peso de las llegadas desde múltiples hasta ese tope es positivo en límite inferior, casi todo ese peso tiene **todos** los compañeros por debajo de cada umbral fijo. Para el máximo vacío en salidas simples no se necesita (11d). Falta averiguar si tal peso positivo puede darse en los primos. Tampoco se elimina la cola $D(x+h)>R/w$ mediante $Ef^2\sim1$. Por ejemplo, para $0<s<1$ fijo y $H\to\infty$ entero, doy a $D=2$ probabilidad $H^{-1/2}$ y a $D=H+1$ probabilidad $(s^2-2H^{-1/2})/(H(H+1))$. Completo con $D=0,1$ hasta $ED=s$, posible para $H$ grande. Se cumple $E D(D-1)=s^2$ exactamente y $w\sim H^{-1/2}$, pero casi toda la energía de $f$ queda en $D>R/w$ para cada $R$ fijo. Es una ley de grados que prueba la insuficiencia de esos dos momentos aislados.

## 4. Las tres consultas y el redondeo

Aquí $(u,a,v)=(0{,}368,0{,}369,0{,}499)$, $s\to s_*=\log(499/368)>3/10$. El extremo inferior supera $1/e$ porque $\sum_{j=0}^6 1/j!>125/46$. Cada fila admite $A_p(h)$ para $h$ de un repertorio común $H$, $|H|w^2\to0$, solo cuando $A_p(h)\ge19/20$. También admite $Z_{p,L}(k)=pE X_p\min(f_k,Lf)$ para todos los $k$ centrados no nulos, con $L=1$ o $L\ge1$ tal que $Lw(\sqrt{|H|}+|H|w)\to0$. Ambos tipos usan al inicio representantes $0<|h|,|k|\le(p-1)/2$. Se escogen hasta un número fijo de entradas por primo, sin repetir una entrada. Sea $y$ su masa con peso $1/p$ y $T$ su puntuación ponderada.

### 4.1. El coste real del duplicado

Para un salto $h\ne0$, $|h|=o(n)$, las cuatro copias cíclicas separadas por $h$ son distintas. Su grado total tiene segundo momento $\le16s^2+4s+o(1)$ por el recuento en dos trozos ahora con $P$. La suma de indicadores de unión tiene media $4s+o(1)$. Por positividad,
$$
 s^2 E\left(\sum_{i=0}^3 f^{[ih]}\right)^2\le4s+o(1).
$$
Por otra parte las distancias cuadráticas de las copias $i,j$ están acotadas por $2(i-j)^2(Ef^2-C^{\rm cic}_h)$. La suma de $(i-j)^2$ en las 16 parejas ordenadas es 40. Desarrollar el cuadrado da cota inferior $16-40(1-C^{\rm cic}_h)+o(1)$ antes de multiplicar por $s^2$. Sale $C_h\le C_h^{\rm cic}\le14/15+o(1)$, suficiente sin emplear el umbral más fino de [B-211](../../packets/ecos_traslados/alcance.md).

Para cualquier grupo $J$ de filas de ese $h$, $\sum_{p\in J} A_p(h)/p=s_J C_h+o(1)$ uniformemente, contando la tira como en (8) y usando (3) y $E U_J f_h\le w/s$. La diferencia $19/20-14/15=1/60$ fuerza masa $o(1)$ por salto ofrecido en el primer tipo. Todo duplicado de residuo se produce con $h=k$. Separo los duplicados elegidos en un número acotado de tandas con uno a lo sumo por primo. Por la forma de (1) **sin** $L^{-1}$, su suma de $Z_{p,L}$ en cada tanda se mayora por $\sum t_h C_h+o(1)=o(1)$ aplicando (6). Es lo que permite cobrar ambas entradas inicialmente incluso con $L=1$.

En la variante de listas no centradas del final de §3.4, $|H|=O(1/w)$ con saltos $o(n)$, $|H_2|=O(1/w^2)$, se excluye el cero y hay a lo sumo una entrada del segundo tipo por fila. Uso (11a) para las listas $H\cup\{0\}$ y $H\cup H_2\cup\{0\}$. Esto cubre las colisiones con la propia y entre alternativas de los tipos considerados. Se retiran las filas excepcionales a coste $o(1)$, pues cada entrada es $O(1)$ por el recuento del grado sin $p$. El caso de dos representantes iguales se resuelve como antes.

### 4.2. Una prueba por el grado total

Tras retirar los segundos cobros, las clases son distintas por primo y distintas de la propia. Cada entrada restante cuesta a lo sumo $pE X_{p,b_p+k}f$ por cambio de variable, incluidos los bordes. Sea $m$ la suma de esas clases, de masa $r\le y$, $N=D+m$, $d=s+r$. Los redondeos y las diagonales omitidas cuestan $o(1)$ por la multiplicidad acotada. Por tanto
$$
 E N=d+o(1),\qquad E N(N-1)=d^2+o(1),\qquad
 E N f=s+E m f+o(1)\ge s+T-o(1).
$$
El término propio usa $Dg=D(D-1)$. Además $E1_B N=O(\sqrt w)$ por Cauchy. En $B^c$ uso únicamente la integralidad $N(N-1)\ge \max(0,2N-2)$. De ahí
$$
 \begin{aligned}
 (E N f)^2
 &\le E f^2\,E1_B N^2\\
 &\le d^2-\max(0,2d-2)+o(1).
 \end{aligned}
$$
La raíz no negativa de esta última función principal es la función creciente $F(d)$ del autor. Como $r\le y$ resulta (11b). Esta demostración recupera la desigualdad sin optimizar el cuadrado del incremento del exceso.

Para tres entradas $y\le3s$. La media con pesos $1/(sp)$ tiene por techo límite
$$
 \frac{\sqrt{1+(4s_*-1)^2}}{s_*}-1.
$$
Para verificarlo por otra serie tomé $x=131/368$ y $l=\sum_{j=1}^{24}(-1)^{j+1}x^j/j$. Entonces $3/10<l<s_*<l+x^{25}/25<1/2$. El cuadrado de la razón antes de restar uno es $16-8/s_*+2/s_*^2$, decreciente ahí. Comparando racionales en los dos extremos se obtiene un número final entre $2{,}3610118$ y $2{,}361012$. Con dos alternativas distintas en $H$ de precio relativo a lo sumo $1/100$ salvo masa $o(1)$, (8) da dos entradas de al menos $0{,}99-o(1)$ y queda menos de $0{,}381012$ en límite superior para la media del mejor $Z_{p,1}$. No es una cota por fila.

### 4.3. El cambio de consulta

En [B-225 §2](../lectura_global/nota.md) se interrogan intervalos disjuntos $I,J$ de $P\setminus\{p\}$ de masas $\ge\mu$, $0<\mu\le s/4$, $\sqrt\epsilon\log(2/\epsilon)=o(\mu)$. La masa de cada átomo es $o(1)$, así que hay pares admisibles. En $B$ se tiene
$$
 \frac{D_I D_J}{s_I(1+D_J)}-f
 =\frac{R_I D_J}{s_I(1+D_J)}
 -\frac{D_J-R_J}{s_J(1+D_J)} .
$$
En $B^c$ el miembro izquierdo vale cero por disjunción y hay que restringir el derecho a $B$. En el segundo término, el sumando con $D_J$ cuesta en norma dos $\le\sqrt w/\mu$ por ese recorte. El resto se controla por §1.3 de este dictamen. Para el término lineal $pE X_{p,z}D_I/s_I$ el error respecto a uno es $\le p|I|/(n s_I)\le n^{2v-1}$, pues se ha omitido $p$. Formando el máximo puntual de los errores no lineales **antes** de multiplicar por el grado de las clases elegidas, de norma dos acotada, se obtiene
$$
 \sum_{(p,h)\ \mathrm{elegidos}} |A'_p(h)-A_p(h)|/p=o(1)
$$
para las primeras entradas. El mínimo del precio puede variar por entrada. Con $A'_p(h)\ge99/100$ se descartan los $A_p(h)<19/20$ a coste $o(1)$ y se aplica §4.2. El repertorio corto sigue siendo necesario para este argumento con duplicados.

## 5. Reconstrucción del contraejemplo del autor

### 5.1. Ecuaciones y cuotas

Sea $q$ primo impar que crece, $N=q^{20}$, $Q=q^8$, $0<\sigma<1/3$, $m=\lfloor\sigma q\rfloor$, $M=(q-1)m q^6$, $s=M/Q$. Los sitios tienen variables $U\in\langle e_3,e_4,e_5,e_6\rangle$, $V,W\in\mathbb F_q^7$, $Y,Z\in\mathbb F_q$. Para las formas de (14), $\Phi$ empareja las coordenadas $(1,2),(3,4),(5,6)$ y $\Psi(X,W)=X_7W_1-X_1W_7$. El radical de $B_t=\Phi+t^{-1}\Psi$ es exactamente $\langle v_t\rangle$, $v_t=e_7+t^{-1}e_2$. Escribo
$$
 L_0=Y-\Phi(U,W)-\Psi(V,W),\qquad L_1=Z-\Phi(V,W).
$$
En el bloque de $t$ la primera ecuación de (14) determina $c=b_1$ antes del término $r_{t,c}(W_2+W_3)v_t$ y luego determina $b$. La segunda se reduce a $L_0+tL_1=0$. El núcleo $\mathcal C=\{L_0=L_1=0\}$ tiene $q^{18}$ sitios y fuera hay a lo sumo una clase potencial. La clase individual tiene $q^{12}$ sitios, de los que $q^{11}$ están en el núcleo, por libertad allí de $U,W$.

Para $t\ne r$ fijo $l=W_2+W_3$. Si $b^*,c^*$ son los dos lados derechos vectoriales, entonces
$$
 V=(c^*-b^*)/(r-t)-(r+t)W,\qquad
 U=b^*-t(c^*-b^*)/(r-t)+trW.
$$
Primero se fijan $W_1,W_2,W_7$, luego $W_3=l-W_2$. Quedan libres $W_4,W_5,W_6$. Las dos ecuaciones escalares fijan $Y,Z$. Esto da exactamente $q^4$ sitios, todos en $\mathcal C$. Para tres parámetros distintos los coeficientes cuadráticos de $b_3$ y $b_2-b_7/t$ determinan $W_3$ y $W_2$ porque $U_2=U_7=0$. Ya con $l$ fijado se recuperan todos los vectores por interpolación. Dos etiquetas distintas de un mismo parámetro son disjuntas.

En una traslación vectorial de componentes $(\alpha,\beta,\gamma,\eta,\zeta)$, las diferencias de $L_0,L_1$ sobre $\mathcal C$ son afines. Si la parte lineal de la segunda se anula, $\beta,\gamma\in\langle e_7\rangle$. La primera, en $V$, fuerza $\gamma=0$, y en $W$ fuerza $\beta=0$ y $\alpha=0$ por los soportes disjuntos de los términos restantes. Para una traslación no nula queda una ecuación imposible o una condición lineal de rango al menos uno sobre 18 variables. Esto prueba (15), incluido el papel de $\Psi$.

Por cada $t$ hay $q^6$ rectas paralelas a $v_t$. El paso $t\lambda_t v_t\ne0$ recorre la recta y $3m<q$. Agrupar tres etiquetas por fila deja $m q^6$ filas en el bloque y $m q^5$ de cada $c$. Con origen uniforme independiente por recta, en un sitio de $\mathcal C$ la probabilidad de clase propia es $m/q$ por bloque. Para cualquier intervalo de bloques completos las variables son independientes. Integrando la cota $1/4$ de la segunda derivada del logaritmo del momento exponencial se obtiene la cola $2\exp(-2z^2/q)$. Con $z=5\sqrt{q\log q}$ y menos de $q^{20}$ pruebas se puede fijar una elección común. Dos bloques partidos y omitir una fila cuestan $O(1)$, lo que prueba (16).

### 5.2. Realización de las particiones

Las carencias iniciales son las parejas entre activas de filas distintas del mismo parámetro. Añadir $q^4$ sitios exclusivos a cada una ocupa $9(q-1)\binom{m q^6}{2}q^4=O(N/q)$. Hay margen por $3s<1$ eventualmente con holgura fija. Al elegir cada sitio se evitan las traslaciones indicadas de $\mathcal C$ de las dos filas implicadas, solo $O(q^{18})$ prohibiciones adicionales. Se retiran $3(mq^6-1)q^4=O(q^{11})$ sitios simples por activa. La restricción suplementaria sobre los borrados de las propias se comprueba en §5.4. Las parejas nuevas no crean ternas. Contar $M q^{11}-q^{18}$ unidades de exceso en el núcleo y $(q-1)\binom{m q^6}{2}q^4$ fuera da (17), en particular $qw\to\sigma+\sigma^2/2$.

Para completar una fila, dos sitios múltiples sin activa de ella son incompatibles si comparten al menos dos activas. El grado del grafo es $\le\binom q2 q^4=o(Q)$ eventualmente. Al sortear secuencialmente los colores permitidos, uno fijo tiene probabilidad condicional $\le2/Q$. Cada activa ajena tiene $O(q^{11})$ sitios múltiples, así que el momento exponencial a parámetro uno acota su recuento en un color por $O(q^3)$ con fallo exponencial en $-q^3$ al tomar una constante suficiente. Se suman solo polinómicamente muchas probabilidades. Para cada activa ajena, la suma de los déficits hasta $q^4$ por color inactivo coincide con el número de sitios individuales que le quedan, descontadas las tres cuotas de las activas de la fila. Esos sitios individuales no compiten entre activas. Cada color usa a lo sumo $3(M-1)q^4<q^{12}$ posiciones. Los vacíos completan los tamaños y el grafo impide ternas repetidas con dos activas.

Con $\sqrt{\log q/q}=o(\mu)$, (16) da en $\mathcal C$ la cota $O(1/\mu)$ para $D_I/[s_I(1+D_J)]$. Cada activa está en el núcleo en fracción $1/q$, y fuera solo aportan sus sitios de pareja en fracción $O(1/q)$. En cada inactiva hay $q^4-O(q^3)$ sitios individuales por propia ajena. Allí la otra tabla es cero si la propia pertenece a $I$. Se obtienen respectivamente precios $o(1)$ y $\ge1-O(1/q)$ uniformemente, también para el precio contra la unión de las otras propias. Esto da exactamente tres opciones para la tolerancia fija.

### 5.3. Numeración y errores agregados

Elijo primero los escalares que dependen solo de la acción en el subespacio $H$ de $V_2,V_7,W_2,Z$, identificado en ese orden con las cuatro cifras bajas. La intersección de las direcciones de dos clases potenciales de parámetros distintos tiene dimensión cuatro por el cálculo de las parejas. Dentro de $H$ imponer además $\Delta W_2=0$ anula $\Delta W$, después $\Delta V$ y $\Delta Z$. Hay por tanto tres vectores independientes módulo $H$. Para una extensión lineal uniforme de la acción prescrita, un carácter no trivial los anula con probabilidad $O(q^{-3})$. Si el carácter es no trivial en $H$ hay tres elecciones independientes en las cifras bajas. Si es trivial allí, al revelar las imágenes independientes en el cociente, las tres probabilidades son a lo sumo $q^{15}/(q^{16}-q^i)$ para $i=0,1,2$.

La transformada normalizada de un intervalo en frecuencia centrada $k\ne0$ tiene módulo $\le1/(2|k|)$ por la suma geométrica. En una caja de cifras los coeficientes se multiplican. Solo los caracteres del anulador sobreviven al promediar en una dirección trasladada. Sale (18) uniformemente en todas las cajas y traslados, y la esperanza de su suma con pesos $Q^{-2}$ sobre las menos de $Q^2$ parejas es $O(q^{-3}\log^{20}(2q))$. Esto evita una unión de probabilidades por salto. Además, para $\mathcal C\cap R_{t,b}^{(d)}$ con coeficiente arbitrario $d$, la proyección en $U,W$ es completa. Al pasar al cociente solo se pierde $W_2$ de esas once coordenadas. El mismo cálculo con diez vectores acota la probabilidad de alguna cifra constante por $O(20qQ q^{-10})=o(1)$. Por Markov se satisfacen conjuntamente las dos condiciones. No hay dependencia circular de la extensión y los escalares.

Cada salto cíclico no idéntico da a lo sumo $2^{20}$ patrones de acarreo, cajas de cifras con traslaciones vectoriales no nulas. Las ecuaciones de dos clases de parámetros distintos tienen rango conjunto 16, así que también para cualquier traslación de una de ellas el tamaño es $q^4$ antes de recortar por la caja. Al sumar las proporciones de las cajas el principal es $Q^{-2}$ por pareja. El coste agregado anterior es $o(1/q)$.

Para un mismo parámetro $t$ mayoré primero por la masa total de encuentros de sus clases potenciales. Su unión es $L_0+tL_1=0$, independiente de la reetiquetación. Sin ella, en un traslado vectorial se sustituye $b$ por $b+\lambda$ con $\lambda=\alpha+t\beta+t^2\gamma$. La condición escalar cuesta un factor $1/q$ al variar $W$ si $\lambda$ no está en el radical, o al variar $b$ si $\gamma$ no lo está. En ambos casos la masa es $\le q^{-2}$. La excepción exige $\lambda,\gamma\in\langle v_t\rangle$ y $\eta+t\zeta=0$. Si se cumple para dos $t$ distintos, $\gamma=0$, $\alpha,\beta\in\langle e_2,e_7\rangle$, luego $\alpha=0$ por el dominio de $U$, $\beta=0$ por los dos radicales y $\eta=\zeta=0$. Por tanto a lo sumo un parámetro cuesta $1/q$. Los principales $Q^{-2}$ de estas parejas suman también $O(1/q)$.

La reparación modifica en promedio $O(1/q)$ activas por sitio y puntualmente a lo sumo dos. Al comparar productos antes y después, el grado del otro extremo es $\le2+q1_{\mathcal C}$. Su segundo término cuesta a lo sumo $2q|\mathcal C|/N=2/q$ por extremo. Para $ff_h$, fuera del núcleo en algún extremo basta $Eg=O(1/q)$ y $g\le1$ allí. Con ambos dentro se usa (15) por patrón y el coste es $O(q^2q^{17}/N)=O(1/q)$. Queda (12), con menor precisión que la exigida por los pasos primos o por (22) de B-211.

### 5.4. Las dos clases de salto

Por palomar en dos cifras, la dirección $(1/t,1)$ admite un múltiplo no nulo $\lambda_t$ con cifras firmadas $O(\sqrt q)$. Se elige el signo para que el entero $h_t$ sea positivo. En tres cifras se aplica lo mismo a $(-t,1,c/t)$ y se intercala un cero para obtener $k_{t,c}$ con multiplicador $\mu_{t,c}$ y cifras de módulo $O(q^{2/3})$. Las cajas se toman en número estrictamente menor que $q$ porque $q$ es primo. Las cifras firmadas, aun dobladas, quedan en $(-q/2,q/2)$ para $q$ grande. La unicidad por reducción sucesiva módulo $q$, la distinción de direcciones y la tercera cifra no nula de $k$ prueban todas las distinciones pedidas. Son saltos $o(Q)$.

En el espacio vectorial, $h_t$ suma $\lambda_t v_t$ a $V$. La clase cambia a $b+t\lambda_t v_t$ y la condición escalar no cambia por el radical. Un salto $k_{t,c}$ suma $-t\mu_{t,c}e_2$ a $V$, $\mu_{t,c}e_2$ a $W$ y $\mu_{t,c}c/t$ a $Z$. Con $r_{t,c}=-t\lambda_t/\mu_{t,c}$ da la misma nueva etiqueta. El incremento de la ecuación escalar en ambos lados es $\mu_{t,c}c$. Además $L_0$ no cambia y el incremento de $\Phi(V,W)$ es $\mu_{t,c}(V_1+tW_1)=\mu_{t,c}c/t$, de modo que se preserva el núcleo **en esa clase**. En cambio, con el primer salto, desde el núcleo se vuelve a él exactamente cuando $W_1=0$. Las fórmulas valen también con los incrementos dobles.

Para pasar a enteros, una cifra no constante en $\mathcal C\cap R_{t,b}^{(d)}$ es un polinomio de grado a lo sumo dos en $U,W$. Una ecuación de grado total $d'$ no idéntica en $l$ variables tiene a lo sumo $d'q^{l-1}$ ceros por inducción en la última variable, descontando el grado de su coeficiente principal. Cada valor de una cifra ocupa así a lo sumo $2/q$. En la clase afín completa la cifra es uniforme por no ser constante en ese subconjunto. Las tiras donde la suma o resta firmada sale de las cifras cuestan fracciones $O(q^{-1/2})$ para $h$ y $O(q^{-1/3})$ para $k$. Sin esos fallos no hay envolvimiento.

Es crucial contar las tiras **también en las llegadas**. En cada patrón la primera ecuación de la clase trasladada se mantiene con el mismo $d$ y con nuevo término $b'=b+\alpha+t\beta+t^2\gamma-d(\gamma_2+\gamma_3)v_t$. Sobre el núcleo eso basta para estar en $R_{t,b'}^{(d)}$. Se puede haber cambiado $b'_1$, de ahí la elección simultánea para todos los $d$. La tira mala de origen se traslada en la cifra correspondiente a un conjunto del mismo tamaño. Así las llegadas malas al núcleo tienen las fracciones anteriores respecto de $q^{11}$. Por este recuento, incluso omitiendo el ahorro de las tiras, cada propia tiene solo $O(q^{11})$ sitios que podrían llegar al núcleo bajo sus cuatro saltos. Se pueden excluir del borrado entre los $q^{12}-q^{11}$ sitios exteriores. Los añadidos ya se eligieron sin tales llegadas.

Para $j=1,2$, en $\mathcal C\cap R_{e,j}$ cada propia de otro parámetro suma $q^4$ y las del mismo bloque suman cero. El bloque omitido pesa $m/q^2$, y restar la unión cuesta a lo sumo $q^{11}$ incidencias. Luego $QE1_{\mathcal C\cap R_{e,j}}f_S=1+O(1/q)$ para toda $s_S$ separada de cero. Las tiras anteriores cuestan $o(1)$ aun con $f_S=O(q)$ allí. Fuera del núcleo $f_S=O(1)$, la alternativa tiene solo $O(q^{11})$ sitios múltiples y la diferencia simétrica de clases tras el salto es $o(q^{12})$. Esto da la puntuación completa en (13).

Con $h_t$ la intersección de núcleo con núcleo sin acarreos en la fila de origen cuesta $q^{10}$ sitios por $W_1=0$. Los añadidos no llegan al núcleo. Por tanto la parte de orígenes múltiples es $o(1)$. Con $k_{t,c}$, la preimagen sin acarreos de una llegada al núcleo está en él y ambas puntuaciones tienden a uno. Por (16) los excesos en esos dos extremos son $q s+O(\sqrt{q\log q})$. Las tiras pierden $O(q^{-1/3})$ de la masa de parejas al sumar los $O(q^{11-1/3})$ sitios por fila con grado $O(q)$ y dividir por $N$. El exterior pierde $O(1/q)$. Así la probabilidad análoga a la de (7) tiende a uno con $K=q(q-1)$, $Kw^2$ separado de cero.

Por último, con índices $0,h_t,2h_t$ para las activas, las dos entradas de clase tienden a uno y $k_{t,c}$ aporta conservación cercana a uno. Toda conservación con $L=1$ está acotada por $QE X_e f=(M-1)/M$ por las parejas exactas. Se alcanza tres en el límite. **El ejemplo incumple la identificación modular** que para los primos obliga a $Z_p(k)\le A_p(k)$ y a (11a). La igualdad aproximada del conjunto de llegada no identifica el índice $k_{t,c}$ con $h_t\bmod Q$. Tampoco se utiliza la precisión por pareja del resto chino. Por eso el ejemplo no refuta (11c) para los primos ni prueba que la escala de (7) sea óptima en ellos.

## 6. Relevo para el problema aritmético

El primer punto que sigue abierto es la suma $\sum_{p\ \mathrm{seleccionado}}Y_p(h_p)/p$ con $D(x+h_p)\le R/w$, $K\asymp w^{-3/2}$ y $t_h=O(1/K)$. En ella se puede empezar por $D(x)=2$ y por $D(x+h_p)\ge \delta/w$, $\delta>0$ fijo. Si $q\ne p$ es el único compañero de $x$, el origen recorre una progresión $x_0+pq i$ de longitud $n/(pq)+O(1)$. Un tercer primo $r\notin\{p,q\}$ de llegada exige
$$
 i\equiv (b_r-h_p-x_0)(pq)^{-1}\pmod r.
$$
El primer ensayo que propongo es acotar, sumando en $p,q$, el número de estos índices que no tienen más aciertos de origen, reciben al menos $\delta/w$ aciertos de llegada y satisfacen $A_q(h_p)<\gamma$. Se debe conservar el **mismo** $h_p$ para todos los $q$ y el mismo $b_r$ para todos los pares. En ese segmento, para anular la puntuación basta $o(nw)$ índices con multiplicidad de la primera etiqueta. (11d) retira los $A_q(h_p)\ge\gamma$ pero deja justamente ese recuento. El anexo explica por qué las cuotas y las medias agregadas de (12) aún permiten orden $nw$. Quedarían las demás escalas de grado y las salidas simples, incluso resolviendo el segmento.

## Anexo · Salidas de grado dos sin otro eco de tamaño fijo

**Extensión del revisor, separada del dictamen.** Respondo al ensayo del §7 del autor en el modelo de particiones sin paso primo. La construcción usa sus formas y cambia los grupos y la reparación. En particular reemplaza la segunda igualdad de (13) para los saltos elegidos. Los saltos prescritos del modelo original tienen peso despreciable con partida de grado dos.

Conservo $q,N,Q,m,M,s,\sigma$ y las tres activas por fila del §5. Para una fila $e$ escribo $X_e$ para el indicador de la propia final con índice 0 y $X_{e,h}$ para la clase final de índice $h\bmod Q$. Divido los $q-1$ parámetros en dos mitades $\mathcal A,\mathcal B$ y uso las mismas letras para las filas correspondientes. Elijo saltos positivos $h_e$ en las filas de $\mathcal A$, de un repertorio $H$ de tamaño $K\asymp q^{3/2}$. Las traslaciones de las puntuaciones siguientes se cortan en los extremos.

Se conservan las cuotas exactas de parejas con alguna activa, la unicidad de ternas con dos activas, las tres opciones por fila y (12). Se obtiene $qw\to\sigma+\sigma^2$, $K\asymp w^{-3/2}$ y $t_*=\max_h\#\{e\in\mathcal A:h_e=h\}/Q=O(1/K)$. Hay conjuntos de sitios $T_e$ disjuntos, con $X_e=1$, $D(x)=2$ y un único compañero en $\mathcal B$, tales que
$$
 \sum_{e\in\mathcal A} E1_{T_e}(x) f(x+h_e)
 =\sigma^2/4+o(1),\qquad
 wD(x+h_e)=\sigma(\sigma+\sigma^2)+o(1)<1\quad (x\in T_e).
 \tag{A1}
$$
Para todos los posibles compañeros se cumple, incluso usando el desplazamiento físico de la fila completa,
$$
 \max_{e'\in\mathcal B,\ h\in H}
 \left(QE X_{e',h} f+ QE X_{e'}(x) f(x+h)\right)=o(1).
 \tag{A2}
$$
El primer término es el análogo de la consulta que define $V_h$. La distinción del segundo importa porque el modelo no identifica la traslación con el índice. Estas fórmulas dan una masa positiva de la puntuación desde múltiples con tope $R=1$ y ningún compañero en $V_h$ para cualquier $\gamma>0$ fijo eventualmente. En (7) la medida de partida de estos sitios es solo $O(1/q)$.

### A.1. Más de un salto por parámetro

Para cada $t$ tomo $L=\lfloor\sqrt q\rfloor$ enteros $a+qb>0$ con $b=ta\bmod q$, $|a|,|b|\le Cq^{3/4}$. Puedo hacerlos distintos incluso incluyendo sus dobles. En efecto, entre las $q$ parejas de restos de $(\lambda/t,\lambda)$ reparto cada eje en $\lfloor q^{1/4}/2\rfloor$ intervalos casi iguales. Una caja contiene al menos $4\sqrt q$ parejas. Resto la de menor entero y omito el vector nulo. Entre las diferencias positivas basta escoger sin relaciones de doble, pues cada entero excluye a lo sumo dos vecinos. Entre parámetros distintos se usan direcciones distintas y las cifras dobladas tienen módulo $<q/2$ eventualmente. Asigno los $q$ valores de $c=b_1$ de (14) a esos $L$ saltos en grupos de tamaños que difieren a lo sumo en uno.

En cada recta de $v_t$ uso así un paso $t\lambda_{t,c} v_t$, donde $\lambda_{t,c}$ es el segundo dígito firmado $b\bmod q$ del salto asignado. El valor $c$ es constante en la recta. La probabilidad $m/q$ por bloque y (16) no cambian. Puedo mantener los $\mu_{t,c}$ del autor con $r_{t,c}=-t\lambda_{t,c}/\mu_{t,c}$, pues las pruebas de las parejas y la numeración son uniformes en esos coeficientes una vez fijados. También bastaría usar $r_{t,c}=0$ si se omite la comparación con $k_{t,c}$. Fijo la extensión lineal y los orígenes como en §5. Los saltos de $\mathcal A$ forman $H$ y cada uno toca $O((q/L)m q^5)=O(q^{13/2})$ filas. De aquí el recuento de $K$ y $t_*$.

### A.2. Abrir plazas exactas entre parámetros distintos

Retiro todas las activas en $\mathcal C_0=\mathcal C\cap\{W_4=0\}$, dejando $\Gamma=\mathcal C\setminus\mathcal C_0$. Cada activa pierde $q^{10}$ sitios. **Cada pareja de parámetros distintos pierde exactamente $q^3$**, porque $W_4$ era libre después de fijar $l$ en §5.1. Con $W_1$ este paso sería falso. Las parejas del mismo parámetro siguen necesitando $q^4$ sitios.

Para cada propia $e\in\mathcal A$ busco salidas $x=y-h_e$ con $y\in\Gamma\cap R_{e,1}$, $W_1(y)\ne0$. Exijo que las dos cifras bajas de $y$ disten más de $4Cq^{3/4}$ de los bordes. Hay $(1-o(1))q^{11}$ posibilidades por la estimación de tiras y por libertad de $W_1,W_4$ en la clase del núcleo. La convención de margen permite sumar o restar en $x$ cualquiera de los saltos de $H$ sin acarreos. En $x$ incide la propia de $e$ y ninguna otra activa, ya que el cambio de $V$ ha sacado a $x$ de $\mathcal C$ por $W_1\ne0$. Por ello las posibilidades son disjuntas entre primeras filas.

Para cada propia $e'\in\mathcal B$ elijo $q^3$ de esos sitios de $e$, todos distintos, y añado solo la propia $e'$ en ellos. Hay espacio pues $|\mathcal B|q^3=(\sigma/2+o(1))q^{11}$. La unión de las elecciones para $e$ es $T_e$. Esto cubre las plazas de las parejas de propias de mitades diferentes. No se crea ninguna terna.

Completo todas las demás plazas de parejas con sitios distintos, inicialmente vacíos de activas y fuera de $\mathcal C$. Denoto esos sitios por $J$. En total se requieren $O(q^{19})$ sitios. Prohíbo $\mathcal C-h$ para **todos** los $h\in H$, lo que cuesta $O(q^{39/2})=o(N)$. Se pueden prohibir además los traslados por los saltos propios y sus dobles de las dos filas implicadas, como en la reparación del autor. Queda una fracción positiva fija de $N$ en cada paso por $3\sigma<1$.

Puedo imponer simultáneamente
$$
 |J\cap (R_{e',0}+h)|=O(q^{11})\quad(e'\in\mathcal B,\ h\in H)
 \tag{A3}
$$
usando las clases iniciales. Elijo secuencialmente al azar un sitio uniforme entre los admisibles. Para un par fijo $(e',h)$ la probabilidad condicional es $O(q^{12}/N)$. El momento exponencial a parámetro uno de la cuenta en $O(q^{19})$ sorteos es $\le\exp(C' q^{11})$ por iteración. Con una constante mayor en (A3) el fallo es exponencialmente pequeño y hay un número polinómico de pares.

Cada activa gana $O(q^{11})$ sitios y al menos $3(mq^6-1)q^4>q^{10}$ solo por las parejas de su parámetro para $q$ grande. Restauro su tamaño quitando el exceso de sus sitios simples exteriores, sin tocar los $T_e$. Es posible conservar además las exclusiones de preimágenes de núcleo de §5.4. Las cuotas y ternas se mantienen. El coloreado de §5.2 se aplica sin cambio, ya que la cota de grado y los $O(q^{11})$ sitios múltiples por activa persisten. Sobre $\Gamma$ sigue valiendo (16) y fuera solo hay grados a lo sumo dos. Las mismas razones de §5.2 dan las tres opciones. Elijo sus índices $0,h_e,2h_e$ por fila, también con los saltos propios de la segunda mitad. Para $e'\in\mathcal B$ y $h\in H$ el índice $h$ es inactivo. Por los sitios individuales de cada propia ajena en dicha inactiva, $QE X_{e',h}U\ge (M-1)(1-O(1/q))/Q$ y $QE X_{e',h}D=(M-1)/Q$. Esto prueba la parte de índice de (A2).

La supresión de $\mathcal C_0$ cambia hasta $q$ activas en una fracción $q^{-3}$, con coste de productos $O(q^2q^{-3})=O(1/q)$ frente a cualquier permutación. Los otros cambios cumplen las cotas de §5.3 y $\Gamma\subseteq\mathcal C$. Así se mantiene (12). El exceso total ahora es
$$
 Nw=M(q^{11}-q^{10})-(q^{18}-q^{17})
 +(q-1)\binom{mq^6}{2}q^4+\binom{q-1}{2}(mq^6)^2 q^3.
$$
Los dos últimos sumandos cuentan exclusivamente las parejas de propias fuera de $\Gamma$. Resulta $qw\to\sigma+\sigma^2$. En los $|\mathcal A||\mathcal B|q^3$ sitios designados la llegada tiene $f=q+O(\sqrt{q\log q})$ y $D=qs+O(\sqrt{q\log q})$ por (16), lo que da (A1).

### A.3. Comprobar la fila entera del compañero

Fijo una fila $e'\in\mathcal B$ de parámetro $r$ y $h=a+qb\in H$ de parámetro distinto. Sin acarreos, el cambio de $(L_0,L_1)$ es $(-bW_1,aW_1)$. En los sitios iniciales de $e'$ vale $L_0+rL_1=0$. Para llegar a $\Gamma$ se necesita $(b-ra)W_1=0$, por tanto $W_1=0$. Hay a lo sumo $q^{10}$ de esas llegadas, por la primera ecuación trasladada y el núcleo. Con acarreos hay $O(q^{11-1/4})$ llegadas al núcleo por la prueba de tiras de §5.4 con anchura $O(q^{3/4})$. Multiplicando por $O(q)$ y por $Q/N=q^{-12}$, ambas partes cuestan $O(q^{-1/4})$.

Desde esos mismos sitios iniciales, una llegada exterior con puntuación positiva estará en $J$ o en algún $T_e$. El primer caso cuesta $O(1/q)$ por (A3) y $f=O(1)$ fuera. Para el segundo, sea $g=c+qd$ el salto asociado al sitio de $T_e$. El margen en sus cifras permite restar $h$ y sumar $g$ sin acarreos. Como desde ese sitio se alcanza el núcleo por $g$ y allí $W_1\ne0$, se necesita
$$
 b+d=r(a+c)\pmod q .
$$
Por cada $c$ hay a lo sumo un $d$ en los rangos firmados. Así hay $O(q^{3/4})$ enteros $g$ posibles, aunque $|H|\asymp q^{3/2}$. Para cada uno, trasladar la primera ecuación de $e'$ por la suma vectorial y pedir pertenencia al núcleo deja a lo sumo $q^{11}$ sitios. El coste exterior en estos $T_e$ es pues $O(q^{-1/4})$ después de normalizar.

Quedan los sitios **añadidos** a $e'$, a lo sumo $O(q^{11})$. Su contribución exterior es $O(1/q)$. Desde $J$ no llegan al núcleo por la prohibición común. Desde un $T_e$ pueden llegar al núcleo por $h$ solo cuando $h=h_e$, porque $W_1\ne0$ exige igualdad de las dos cifras con signo. Hay $O(q^{13/2})$ primeras filas de ese grupo y $q^3$ sitios por pareja con $e'$. Aun con $f=O(q)$ en destino esto cuesta $O(q^{-3/2})$. Se obtiene (A2) uniformemente.

El peso de (A1) escapa, por tanto, a cualquier umbral fijo positivo del segundo primo en este modelo. Las plazas liberadas se han repuesto eligiendo sus posiciones libremente. En los enteros una pareja de clases de primos distintos fija toda una progresión. Esa libertad es precisamente lo que debe ponerse a prueba en §6.

## 7. Procedencia y reproducción

**Versión.** Producción `giros_comunes`, base `1763456d7ac9d6ebb4321264523d1ebaf5b90473`, versiones 82/13/143. Mi reserva en `docs/research/priority-state.json` y el relevo de autor coinciden en la clave `80c017a1ed212a1f186818ca19c229e0f05f53a2ec2ac298f20248a2031ab2b7`. Base de revisión `3c11a53a0b762c62765b2b3a83e4e515d3bcf921`, copia `512c34e9d6e6556ebf3f6c7b57e2a8e4129dfe68`, versiones 86/13/152. La diferencia es la reserva. Copia inicialmente limpia, sin remoto. Al inicio la referencia local `main` estaba en `6fb510b7b62686b39a7514d36808580f7ec75dea`. En el cotejo con `1189d0449c5939ce92a6314930ef86492d28cad7` (87/13/158) seguían idénticos la ficha, la reserva, el relevo de producción y las doce huellas de las nueve fuentes de la ficha y los tres archivos revisados. Verifiqué estas doce también en la base y en la copia mediante `git show` y SHA-256. El cambio de estado por B-259 no modifica las premisas usadas.

**Lectura.** Seguí `AGENTS.md`, `autoresearch.md`, el [procedimiento](../../../docs/research/agent-procedure.md), el [estado](../../../docs/STATE.md) y el [obstáculo](../../../docs/research/bottleneck-brief.md). Consulté la ficha, reservas y relevos, y selectivamente el diario y los intentos pertinentes. Leí las nueve fuentes de la ficha, en particular [B-211](../../packets/ecos_traslados/informe.md), la [nota de B-225](../lectura_global/nota.md) y [B-70](../../packets/armonicosp/informe.md). Para las fuentes complementarias revisé las partes usadas de [B-196 §1](../../packets/choque_entre_bandas/informe.md), [lectura_global §§3–4](../lectura_global/informe.md), [lectura de B-211 §5](../ecos_traslados/informe.md) y [saltos §1](../../../concentracion/ronda7/saltos.md). Los alcances de B-227 y B-237 son de contexto. No usé sus pruebas de energía ni de flujo. Para las cifras y estimaciones empleadas aquí he dado pruebas independientes.

Las diecisiete líneas de huellas del informe de autor dieron `OK` con `sed -n '583,599p' research/packets/giros_comunes/informe.md | sha256sum --check`. Conservo además los SHA-256 de los archivos principales de esta lectura y su control.

~~~text
6c3ca1ab437746442a062136b7c31311886c3a45f5877bada6d8e10a963cb45b  research/packets/giros_comunes/informe.md
8718ebd3c274d6fe11c5b2674e7617f910a1b9b9ad943b36aba97cf618504419  research/packets/giros_comunes/verificar.py
f36b36f0b832c4259e8522743850254f3f24304b2f2c8301d4fbf7769e94cc56  research/packets/giros_comunes/gate0_receipt.json
3bf19e06c917c5409205e9d0f566ba8302cca075a633bf24a23e60912b5c7182  research/reviews/lectura_giros/control.py
5bf6f387c1f07210f5f0effa808ecea695bedfe29182a473de7bd32ed7c268a8  docs/research/priority-state.json
a346536d9521bc4523881ff61cbc83ad32c9854577bc46b0e6c138a0bd09dfa1  docs/STATE.md
894feadc7b5b3e30ff6cef93ce304a91f48ddea58f5eae9fa53acb15218c3fad  scripts/test_reviews.py
~~~

**Ejecuciones.** Python 3.12.14 desde la raíz de la copia. Repetí mediante `subprocess.run` los comandos siguientes, comprobando códigos, ausencia de errores en stderr, igualdad de stdout sin y con optimización, y los bytes del recibo. Ejecuté también la función `run` focalizada sin editar el registro de revisiones.

~~~sh
a=research/packets/giros_comunes
r=research/reviews/lectura_giros
for f in "$a/verificar.py" "$r/control.py"
do
    python3 -B "$f"
    python3 -B -O "$f"
    python3 -B "$f" --self-test
    python3 -B -O "$f" --self-test
done
python3 -B tools/verification/packet_gate.py check --packet-dir "$a" --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings "$r/control.py"
python3 -B - <<'PY'
from scripts.test_reviews import run
run("lectura_giros/control.py", [], 0, "CONTROL_OK")
run("lectura_giros/control.py", ["--self-test"], 10, "VIOLATION:")
PY
git diff --check
git diff --no-index --check /dev/null "$r/informe.md"
git diff --no-index --check /dev/null "$r/control.py"
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

| Programa y modo | Código | Bytes stdout | SHA-256 de stdout |
|---|---:|---:|---|
| Autor, normal | 0 | 302 | `8cbbe46083fb865c6f31378c26992e6335982cad6f1c1ebbe01d56894fb25f08` |
| Autor, mutante | 10 | 74 | `f638747b4d2fdfbf497199afcddd16fb2f3e512d96d5af6e25b4a9fd0269735a` |
| Revisor, normal | 0 | 223 | `fafe5bae83f99af6cb987894d2a8d0ddd7d0b23a906b2e9365f078d6d6e8a354` |
| Revisor, mutante | 10 | 50 | `abc8f8074bf5c9cfdf13af751c8ca71c98fd23793c00749c6c1d0a2e083c58ec` |

El resultado ordinario de autor coincide byte a byte con la salida completa del recibo. La ejecución repetida tardó 4,359 y 4,378 s, frente a los 4,446 s registrados. La mutación de autor borra $\Psi$ y da `VIOLATION: rango de la restricción de traslaciones (15) 3 16 esperado 18`. La programación de las comprobaciones de autor cubre recortes, signos, máscaras, costes y miniejemplos. No comprueba por sí sola el límite de (11d) ni la elección simultánea del coloreado y la extensión.

El [control independiente](control.py) tardó 3,265 s en ambos modos ordinarios de esta repetición. Sus dos salidas, reproducidas también por `run`, fueron

~~~text
CONTROL_OK primos (48, 4221, 552, 1202, 1, 1, 421, 466, 395) umbral 2.3610118..2.361012 fibras (20, 22068, 3612) preimágenes (6416, 2864, 3208, 25320) compañeros (3072, 33792, 16) miniatura (48, 15, '3/8', '1/2', '3/80')
VIOLATION: plazas por pareja 3 1 2 0 esperadas 27
~~~

* Primos reales en los cuatro tamaños $79,196,665,1051$, con los extremos de banda comprobados por potencias enteras. Hay 48 perfiles y 4221 grupos, 552 bordes de peso positivo y 1202 grupos de puntuación positiva procedente enteramente de sitios simples. El ensayo suplementario de doble cobro usa $n=44$ fuera de banda. En coordenadas desde cero, $p=31$, $b_p=10$, $h=-14$ lleva 41 a 27, ambos de grado dos. El cobro de la conservación duplica el único exceso de la clase. Se registran 421 repeticiones de representante en los recuentos de $V_h$, 466 elecciones con algún eco y 395 con alguna salida de grado dos sin eco, con $\gamma=R=1/2$.
* Sobre 20 fibras de (14) se recorren 22 068 encuentros y 3612 plazas retiradas. La mutación usa $W_1$ en vez de $W_4$ en A.2. Se prueban 6416 preimágenes, de ellas 2864 simples para el primer salto y 3208 con conservación para el segundo. Hay 25 320 contrastes de otros parámetros. En 3072 salidas centrales se excluyen 33 792 regresos por otro vector y se comprueba la unicidad del segundo dígito incluso en 16 soluciones de la condición de A.3.
* La miniatura usa $q=5$, $N=q^{11}$, $Q=q^5$, coordenadas $1,2,7$ y una cuarta coordenada libre con $U_4,V_4,W_4$, sin la reetiquetación. Hay 16 filas y 48 activas. Se comprueban tamaños, parejas y ternas de activas tras completar las cuotas, añadiendo también sitios individuales por el tamaño pequeño. Para el salto entero seis hay 15 salidas de grado dos a grado tres, de puntuación conjunta $3/8$ en la normalización de la primera fila. El total de esa fila es $1/2$ y el máximo de los compañeros $3/80$. No incluye los colores inactivos ni pretende reproducir las constantes límite.

Ambos controles estáticos pasaron sin errores ni avisos. `git diff --check` dio 0. Las dos comparaciones finales contra el archivo vacío devolvieron 1 por diferencia sin diagnósticos de espacios. El control público indicó «2469 archivos, 482 módulos, 258 lemas y objetivos, 120 investigaciones y 7 reservas. Control local OK.». Sin ejecución de Lean ni cambios de estado o de las fuentes revisadas.
