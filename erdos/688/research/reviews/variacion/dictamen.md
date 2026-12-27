# Dictamen B-193 · Revisión independiente de §§7–8 de la lectura de segmentos (B-185)

Revisor B-193. Copia de trabajo 30374d51f4d8af89f3c7a8798166497108518248, base 71fb6afe50e23fcf97253bb75ed958884be9640a, versiones 34/6/56.

**Objeto.** Las ampliaciones de research/reviews/segmentos/informe.md con huella declarada 39d13f2c…3a3f:

- la cifra $0{,}0011533$ de §7;
- las afirmaciones (A)–(F) de §8, la variante con altura creciente y la igualdad ponderada;
- su control research/reviews/segmentos/control.py, con huella declarada 23234667…6e1.

**Cómo se hizo la revisión.** No he ejecutado ningún programa ni recalculado ninguna huella. Las huellas son las que transmite el orquestador. Leí íntegramente AGENTS, autoresearch, el procedimiento, el alcance de B-163 y B-167, el informe y el alcance de B-180, el informe y el alcance de B-185, el dictamen de segmentos y su control.

**Lectura parcial de premisas.** No dispuse de los textos originales de B-163, B-170 ni B-79. Tomo como premisas aceptadas la criba global (4) de B-163, la ley del átomo cero y la cota de listas. Las tomo tal como figuran en el alcance aceptado y en las reconstrucciones de B-180 §3 y del dictamen §§2–3. No las he cotejado con sus fuentes.

## 1. Veredicto

Mi dictamen es **favorable, como prueba escrita**, para §7 y para (A)–(F), incluida la altura creciente, en los dominios declarados.

- No encuentro ninguna implicación inválida.
- Señalo precisiones de redacción y una observación sobre lo que falta para obtener el factor exponencial (§8 de este informe).
- Nada de esto acota el exponente de Erdős. La cota general $1/e$ y las dos preguntas siguen como estaban.
- Todas las conclusiones dependen del modelo de ofertas (1), que excluye ofrecer todas las clases.

## 2. El umbral $0{,}0011533$ (§7)

**Planteamiento.** Se usan todos los primos de $(n^{9/25},n]$, y $H$ ocupa $(n^{9/25},\sqrt n]$.

- Las cotas de partida son $E1_{Y_0}\ge\kappa-o(1)$ con $\kappa=1-\log(25/18)$, y $s_B=\log2-T+o(1)$.
- La masa de $B\cup C$ en $(\sqrt n,n^{3/4}]$ es $\log(3/2)+o(1)$.
- La masa de $C$ allí es $T-x$, así que la de $B$ es exactamente $m=\log(3/2)-T+x+o(1)$. El autor había usado la minoración $0{,}383$.

**Deducción.** En (2) se mayora $b_q\le 1/q+1/n$, lo cual es lícito porque $d_T\ge0$. Se usa $d_T(r(q))\le d_T(T)=1/(1+T)$ para todas las filas, y $d_T(r(q))\le d_T(T-x)$ si $q\le n^{3/4}$, porque $r(q)\le T-x$ y $d_T$ es creciente. Resulta $h/n\ge\Phi(T,x)-o_{\mathbb P}(1)$ con
$$
\Phi(T,x)=f(T)+m\,\delta(T,x).
$$

**Monotonía.**

- $\partial_x\Phi=\delta+m\,\partial_x\delta\ge0$, pues $\delta\ge0$ y $\partial_x\delta\ge0$.
- $\partial_T\Phi=f'-\delta+m\,\partial_T\delta\ge f'-\delta$, usando $\partial_T\delta\ge0$, ya probado en B-185.
- $f'(T)=(1+\log2)/(1+T)^2-\kappa e^{-T}$. Con $\kappa e^{-T}\le1$ se obtiene $f'>1{,}69/1{,}022^2-1>0{,}6$. El valor real ronda $0{,}9646$.
- $\delta\le1-e^{-T}\le T\le 0{,}022$.

Por B-180, con probabilidad tendente a uno se tiene $T<0{,}021829366$. Así, $T\ge0{,}02182$ y $x\ge0{,}0011533$ implican
$$
\Phi(T,x)\ge\Phi(T;0{,}0011533)\ge\Phi(0{,}02182;0{,}0011533),
$$
y el punto intermedio sigue en el triángulo $0\le x\le T\le0{,}022$.

**Aritmética: código de control.** Revisé la orientación de cada cota en `constants()`.

- `log_bounds` encierra $\log r=\sum x^j/j$ con $x=1-1/r$ y cola $x^{151}/(151(1-x))$. Es correcto.
- `exp_minus` invierte la serie de $e^t$ con cola $t^{21}/(21!(1-t/22))$. Es correcto.
- En `new` se usan la minoración de $f$, la minoración de $\log(3/2)$ y $\delta$ con la exponencial sustraída mayorada. Los tres factores son positivos y comprobados.
- En `reverse` se usan las orientaciones opuestas, con $\delta>0$ comprobado.

El cruce queda así certificado entre $0{,}0011532998$ y $0{,}0011533$, siempre que el programa se ejecute como afirma el orquestador.

**Aritmética: contraste a mano.** Mi estimación independiente, a mano, coincide con la certificada dentro de mi error de redondeo (unos $10^{-11}$ en $\Phi$, es decir $\sim10^{-9}$ en $x$):

- $f'(0{,}02182)\approx0{,}964606$, lo que da $f(0{,}02182)\approx z_0-9{,}0344\cdot10^{-6}$ a partir del margen de B-180;
- Simpson sobre $d_T'$ da $\delta\approx2{,}34776\cdot10^{-5}$;
- $m\,\delta\approx9{,}0342\cdot10^{-6}$.

Además, la suma de los dos márgenes, $1{,}52\cdot10^{-12}$, coincide con $\partial_x\Phi\cdot2\cdot10^{-10}\approx0{,}00765\cdot2\cdot10^{-10}$. Esto indica coherencia interna.

**Precisión.** El margen de $8{,}2\cdot10^{-13}$ es fijo, así que basta para la conclusión en probabilidad, pero es muy estrecho. En los resúmenes solo debe redondearse **hacia arriba**, por ejemplo a $0{,}001154$, nunca hacia abajo. La cifra delimita el cruce de esta función; no es óptima aritméticamente.

## 3. Las estimaciones auxiliares (C) y (D)

**(C).**

- Se usa la minoración $G_i'(d)\ge(1-\epsilon_n)\min(d,K)$, que vale tanto para $d\le K$ como para $d>K$ con $\lceil K\rceil$ sumandos.
- $\epsilon_n=\lceil K\rceil n^{b-1}V_n\to0$.
- La función común tiene media $\le2$ y segundo momento $\le2K$. El coste de la criba es $\beta_ne^\ell K/(\ell\eta^2)\le\sqrt{\beta_n}K/\ell\to0$.
- Al ser una sola función, soportada en los supervivientes finales, queda bajo la consulta en todos los bloques.
- La primera carga cuesta $G'\le D_{\mathcal A}$ y las demás $\le2\eta ED_{\mathcal A}$.

Es correcta.

**(D), paso central.** Reconstruí la prueba completa. Los puntos que la sostienen son:

1. **Separación.** $B_0\subseteq(n^a,n^u]$ y las consultas se hacen solo para $p\in(n^u,n^w]$. Por tanto ningún primo consultado tiene segmentos propios y no hay excepción propia. Conviene escribirlo.
2. **Codificación de $\rho_0$.** Para $P_i\ge n^uL^2$ la palabra registra todas las filas del perfil inferior y de $B_0$, con coste $O(n^uL)\le P_i/L$. Así $\rho_0$ es computable, y por eso basta muestrear los segmentos de $\mathcal A$.
3. **Por qué $\rho_j$ y no $\rho$.** El $\rho$ global no sería computable si hay filas de $B$ por encima de $n^u$. Por eso la iteración usa $\rho_j$ y después pasa a $\rho\le\rho_j$.
4. **Estimador lineal.** $U_x=\rho_0N_x/\omega'$ con $N_x\le D_{\mathcal A}(x)\le D_{B_0}(x)$. Da $0\le U_x\le K/\omega'$, $\mathbb EU_x=R_{\mathcal A}(x)$ y $U_x^2\le(K/\omega')U_x$.
5. **Independencia por posiciones.** Cada fila $q\le n^u$ corta $X_{p,z}$ en a lo sumo un punto, pues $pq>n$. Las monedas de $B_0$ y las de las tres muestras de $C_0$ son independientes. Bernstein vale con el factor $K$ absorbido por $V_n^{-1/2}$.
6. **Dominación.** $T_{p,z}(1_{Y'}R_{\mathcal A})\le T_{p,z}(1_YR_{\mathcal A}k_{d_p})$, porque en $Y'$ todo $d_p$ es nulo y $k_0\ge1$. Una sola función común sirve para todos los bloques y la criba se aplica una vez.
7. **Bloques iniciales.** Los bloques $P_i<n^uL^2$ cuestan $O(\log L/L)$ en masa.
8. **Uniformidad.** Las palabras cubren cualquier perfil inferior, partición, $\mathcal A$, $C_0$ y $P$. Solo se usan pares $(u,w)$ en número finito.

(D) se sostiene. El argumento usa de forma esencial que $B_0$ preceda a $C_0$, y no se extiende a $B_0$ posterior.

## 4. Iteración, selección por prefijos y (A)

**Comprobaciones paso a paso.**

- Para $k>j$, (D) se aplica con perfil inferior $H\cup C_{<k}$, $B_0=B_j$, $C_0=C_k$ y $u$ igual al extremo inferior del tramo $k$. Como los tramos son semiabiertos, $B_j\subseteq(n^a,n^u]$.
- $E1_{F(C_k)}\rho_jD_j'=U_{j,k-1}-U_{j,k}$, porque los primeros aciertos relativos a $Y^{(k-1)}$ son los globales.
- La iteración hacia atrás hasta $k=j$ solo usa (D) con índices $>j$. Los errores se multiplican por $\alpha_k\le e^T$, en $m$ pasos con $m$ fijo.
- $U_{j,m}\ge\sum_{\sigma\in\mathcal A_j}\bar a_\sigma$, porque $\rho\le\rho_j$.
- Para $k\le j$, (C) se aplica al subperfil formado por $B_j$ y el prefijo $C_{\le k}$. Los $F(p)$ de etiquetas del prefijo coinciden con los globales, porque $d_p$ solo cuenta primos menores.
- La partición $Y^{(k)}=Y^{(j)}\sqcup\bigsqcup_{k<l\le j}F(C_l)$ y las dominaciones $\min(D_j',K)\ge\rho_jD_j'\ge\rho D_j'$ dan el término de cargos.

Dos detalles de la comparación con $w_q(P)$ y $L_\sigma(P)$:

- **Sentido de la comparación.** $\alpha_k\ge\exp(T-r_k^+-\tfrac12\sum t_l^2)$, porque $\log(1+t)\ge t-t^2/2$. Además $e^{T-r(\max(p,q))}-e^{T-r_k^+}\le e^Tt_k$. El coeficiente obtenido es menor que $w_q(P)$ en $O_a(1/m)$, que es la dirección que importa. Conviene escribir esta minoración explícitamente.
- **Cargos.** Se omiten los pares $p<r'$ del mismo tramo, con coste $\le\max_kt_k\cdot ED$ por la disjunción de los $F(r')$ y $\rho\le1$. Se descartan los $r'>q$ del tramo $j$, que es un término no negativo.

**Simultaneidad.** $Z_\sigma$, $l_\sigma$, $\bar a_\sigma$ y $\bar l_\sigma$ no dependen de $\mathcal A$. Por tanto puede tomarse $\mathcal A$ como el conjunto de diferencias positivas para cada $P$ común. La elección de $P$ por segmento sigue refutada por la falsación 2 de §6, y (A) respeta esa restricción.

**Paso a la franja completa.** Las etiquetas de $C$ hasta $n^a$ se trasladan a $H$ con sus clases reales. Así $\bar a_\sigma$ y $\bar l_\sigma$ solo aumentan, $l_\sigma(P)\ge l_\sigma(P_{\rm ret})$ y $T-r$ cambia en $O(\epsilon)$. Los segmentos de filas retiradas cuestan $O(\epsilon)$. Es correcto.

## 5. (B) y (E)

- La suma de Riemann $w_q(C)=d_q^{-1}-1+o(1)$ tiene error $\le e^T\sum p^{-2}$, uniforme en $q$.
- $x_\sigma(P)$ es aditiva en $P$ y $c_q=d_q\in[0,1]$.
- La identidad $\sum_{\sigma\text{ de }q}(a_\sigma+l_\sigma(C))=b_q$ da (B).
- Como $\sum\bar a_\sigma\ge v$ y la llave es no negativa, (B) contiene a (2). No hay regresión.
- En (E) se sustituye bien $\sum\bar a=v+\Delta-\Delta_K$.
- $(1+T)\Delta-(T+u)\Delta_K\ge(1-u)\Delta$, porque $\Delta_K\le\Delta$. Por tanto (E) refuerza (19), y con $K=1$ la reproduce.

**Precisión.** Sin una minoración de $L_\sigma$ o de $|x_\sigma|$, (B) no cambia ninguna cifra. Ni el umbral de B-180 ni el de §7 mejoran con (B) por sí sola.

## 6. Altura creciente

Comprobé los dos costes nuevos con $\ell'=\ell/2$ y $e^{\ell'}\le\beta_n^{-1/4}$:

- en la criba, $\beta_ne^{\ell'}K_n/\ell'\le\beta_n^{1/4}/\ell'$;
- en la concentración, $\log K_n\le\log L=o(L/\ell^{1/4})$ y $L/\sqrt{\ell'}=o(L/\ell^{1/4})$.

También $\epsilon_n\to0$, y la longitud de las palabras sigue siendo $o(\ell'P_i/L)$ porque $V_n\gg L^2$.

La afirmación cubre (A)–(E), **no (F)**, y lo correcto es que no la cubra. En (F) las excepciones superiores cuestan $2K(1+2\eta)$ por unidad de masa, cosa que solo es admisible para $K$ fijo. En la franja completa, el tope $K_n\le\min(L,\beta_n(a,b)^{-1/2})$ en cada banda de la sucesión de recortes es una hipótesis escrita.

## 7. Igualdad ponderada (F)

- **Cota superior de la consulta.** $y\le T(1_{Y_i}R_{\mathcal A})+4K\eta$ es correcta porque $k_d\le1_{d=0}+2\eta$, ya que $k_0=1+\eta\theta$ y $q_d^2\le\eta$, y porque $T_{p,z}1_I\le2$. Conviene citar esa desigualdad.
- **Umbral de marca.** Con $\eta<1/10$, el umbral $m_i'+(6K+8)\eta$ excluye las marcas si $y\le m_i'+(4K+2)\eta$. Una marca obliga a una discrepancia mayor que $\eta$ para el **primer** representante, porque $b_i$ es decreciente.
- **Cota inferior.** Usa el último representante de las medias $b_{i+1}$.
- **Bloques iniciales.** Su contribución se acota por $E1_{F(C_i)}R_{\mathcal A}\le K(t_i+|C_i|/n)$. Este paso no está escrito y debe añadirse; es inmediato.
- **Conclusión.** $\sum_i|b_i-(1+t_i)b_{i+1}|=o(1)$ y la iteración da $b_{i+1}=e^{T-r(p)}b_{m+1}+o(1)$, con $b_{m+1}=\sum_{\mathcal A}\bar a_\sigma$. La separación por signos da (F), simultánea en $P$, con $w_q(P)$ igual para todas las filas.

Es correcta, con separación estricta $a<u<b$ en banda fija y $K$ fijo. No se afirma, y no se sigue, ni para la franja completa ni con $C$ antes de $B$.

## 8. Ejemplos, contrastes y una observación

**Centro común** de §5, con $C$ antes de $B$ y $v\approx s_Be^{-T}$. En el modelo independiente, $l_\sigma(r')\approx a_\sigma e^{T-r(r')}/r'$, lo que da $\sum L_\sigma(C)\approx(e^T-1-T)v$. Con $d_q=1/(1+T)$, el miembro izquierdo de (B) vale $ve^T/(1+T)=s_B/(1+T)$. Así **(A) y (B) son ajustadas en ese ejemplo**, sin contradicción.

**Modelo de masas de §3.3.** $\rho\approx K/D_0$ en los aciertos únicos y $L\approx0$. (A), (B) y (E) se cumplen con $G=0$. Este modelo no es refutado por las nuevas desigualdades, como admite el texto.

**Observación nueva**, consecuencia algebraica directa de (B) que no requiere otra prueba. Si $C$ precede a $B$ y se tuviera
$$
\sum_\sigma L_\sigma(C)\ge(e^T-1-T)\sum_\sigma\bar a_\sigma-o_{\mathbb P}(1),
$$
entonces (B) daría $v\le e^{-T}s_B+o_{\mathbb P}(1)$, es decir la cota (5) de B-180. Por tanto, el hueco entre la racional y el exponencial en ese orden equivale a minorar los pagos de los aciertos posteriores ponderados por $\rho$. (F) prueba esa clase de igualdad cuando $B$ precede a $C$.

**control.py.** En `later_pressure` los índices de `keep[1:]` corresponden a $Y^{(k)}$ incluyendo el tramo propio. Los pesos `weights` usan $\alpha_{\max(j,k)}$, y los cargos son la versión por tramos anterior a la integral. El programa verifica la contabilidad discreta a partir de los defectos medidos de (C) y (D), con $n=121$ y todos los productos de módulos de $B$ y $C$ mayores que $n$. No verifica las estimaciones asintóticas ni (F). No lo he ejecutado.

## 9. Hipótesis escritas frente a consecuencias abiertas

**Hipótesis escritas.**

- (1) con cota determinista en cada banda interior.
- Una clase por primo, elección posterior a las ofertas, y $B$ libre que puede usar clases ofrecidas.
- Segmentos con $|\mathcal D|\le|B|+n^{1-\kappa}$, o (21) en banda fija.
- $P$ común y $K$ fijo, o $K_n$ bajo el tope.
- Para (F): $B\le n^u<C$ en banda fija.
- En §7, todos los primos del corte y $T\ge0{,}02182$.

**Consecuencias abiertas.**

- El factor exponencial con solo (1).
- Los grados intermedios de (17) con $C$ antes de $B$.
- La minoración de $L_\sigma$ indicada en §8.
- La obligación de que las clases libres usen ofertas.
- Cualquier efecto sobre el exponente.

**Regresiones.** No encuentro ninguna. (B) contiene a (2), (E) contiene a (19) y §7 refuerza (4) con las mismas hipótesis.

## 10. Precisiones de redacción recomendadas

1. En (D): decir que $Y$ solo depende del perfil inferior, que no hay excepción propia, que hay una única función común y cómo se tratan los bloques iniciales.
2. En §8: escribir la minoración de $\alpha_k$ y el sentido del error en $w_q$.
3. En (F): citar $k_d\le1_{d=0}+2\eta$ y añadir la cota de los bloques iniciales.
4. Evitar las colisiones de notación: $L$ como logaritmo y como $L_\sigma$; $Z$ como núcleo y como $Z_\sigma$; $P$ como conjunto y en $P_i$; $m$ como número de tramos y como último índice.
5. Indicar que (B) no mejora ninguna cifra sin una minoración adicional.

## 11. Si algo fallara y paso siguiente

**Dependencias entre partes.**

- §7 es independiente de §8: depende solo de (2) y de B-180.
- (A), (B) y (E) dependen de (C) y (D). Si (D) fallara, se conservarían (C), el caso $k\le j$ de la iteración y (19)–(20) ya aceptadas.
- (F) depende solo de (D) y es independiente de la altura creciente.

**Primer paso siguiente.** En banda fija con $C$ por entero antes que $B$, intentar probar la minoración agregada de $\sum_\sigma L_\sigma(C)$ de §8. Alternativamente, aislar en el régimen intermedio de (17) un perfil aritmético con progresiones que la viole respetando (A) y (19).
