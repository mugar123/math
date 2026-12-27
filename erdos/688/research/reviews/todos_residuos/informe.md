# B-201 · Todos los residuos de las dos bandas

Codex, revisión matemática independiente de `todos_residuos`, 26 de diciembre de 2026. Reviso [§7 de lectura_choque](../choque/informe.md), propuesto al examinar [B-196 de choque_entre_bandas](../../packets/choque_entre_bandas/informe.md). Las fórmulas (1)–(15) remiten a B-196 y (16)–(22) son locales. (R1) y (R2) remiten al dictamen de lectura_choque.

## 1. Pregunta, hipótesis y fuentes

Encargo de revisión B-201, rama local `r20/todos_residuos`, estado, prioridades y catálogo **41/6/70**, base `90679d4ac0cc3c09d71a9785dd9f960bf407d118`, copia `252a925c9b65fa2376d1908dae9ee03a03cd9f8d`. Solo difieren por la reserva, con clave `66cc5cf740a7c98624762fefcbffb17e23b61e34529e295c4c225f6d1801d8a1`. No hay remoto. En la primera consulta de la referencia local, `main` era `a4f83f45c86d7e21dcf1be97a9df68cc711533fa`.

Mi ensayo inicial fue reconstruir el descuento de todas las frecuencias inferiores, intentar romper el margen con el borde de una sola fila y verificar el exponente de la masa en cada error de (10a). El criterio de parada era confirmar o refutar §7, incluyendo ambos márgenes y las listas vacías o muy pequeñas, y precisar qué excluye para la tercera clase. Separo cualquier propuesta nueva al final de la parte matemática.

En $I=[1,n]\cap\mathbb Z$ escribo $E=n^{-1}\sum_I$. Las bandas de primos son
$$
 A=(n^u,n^a],\qquad T=(n^a,n^v],\qquad 1/e<u<a<v<1/2
$$
con exponentes fijos. Pongo $s=\sum_A1/p$, $b=\sum_T1/q$, $\rho=n^{2v-1}+n^{-u}$. Hay una clase elegida por cada primo inferior. Escribo $X_{p,z}$ para el indicador de la clase $z$, $X_p$ para el de la elegida, $D$ para un grado de incidencias, $U=1_{D>0}$, $g=D-U$, $w=E g_A$ y $\mu=E U_A$. Empleo $w_J=E g_J$ en otras familias. Las listas con varias clases de un mismo primo son auxiliares. La asignación del problema sigue teniendo una sola clase por primo.

Para $p\in A\cup T$ pongo $u_{p,z}=p E X_{p,z}U_A$. Para cada $q\in T$ se ordenan de menor a mayor los $q$ residuos, distintos aun en los empates. Escribo
$$
 U_j=\sum_{q\in T}u_{q,(j)}/q,\qquad M_0=U_1.
$$
La suma no se vuelve a dividir por $b$. Todos los errores son uniformes en el perfil inferior y en las elecciones permitidas después de observarlo.

**Dictamen favorable con dos precisiones.** (R1) es finita con el término de borde. (R2) da las dos cifras de §7.1, la segunda bajo la hipótesis de que $M_0\to0$. En §7.2 se conserva la energía incluso con masa de lista tendiendo a cero. Hay que distinguir la estimación de $w_A$ al mismo orden de la mera convergencia de $w_A$ a cero. La tercera clase no queda resuelta por este presupuesto. Las mejoras propias de §6 de esta revisión se someten por separado a lectura independiente.

Los valores límite de $s,b$ son $s_0=\log(a/u)$ y $b_0=\log(v/a)$, con error $O(1/\log n)$. Comprobé la cuenta de [B-72 §1](../../packets/adversaria/informe.md). Con $\Lambda_0(p^j)=\log p$ y cero fuera, cada potencia en $(m,2m]$ aporta al menos una vez su peso a $\log\binom{2m}m$. Las demás contribuciones son no negativas. La cota $2m\log2$ y la suma diádica dan $\sum_{d\le x}\Lambda_0(d)=O(x)$. En la identidad para $\log(\lfloor x\rfloor!)=\sum_{d\le x}\Lambda_0(d)\lfloor x/d\rfloor$ los pisos cuestan $O(x)$. Integrar el logaritmo y retirar tras dividir por $x$ las potencias superiores, de peso $O(\sum_{j\ge2}\log(j)/(j(j-1)))$, da $\sum_{p\le x}(\log p)/p=\log x+O(1)$. La sumación parcial contra $1/\log x$ en cada banda da las dos expresiones. Conservo las masas finitas en los errores de potencia.

## 2. Reconstrucción de (R1)

Supongo $A\cup T$ no vacío, $H=\max(A\cup T)^2$, $\Lambda=\{0\}\cup\{j/p:p\in A\cup T,\ 1\le j<p\}$, $e(t)=\exp(2\pi i t)$. Estas fracciones son reducidas. La distancia circular de dos de ellas es al menos $1/H$ al llevarlas al denominador producto, también para la distancia por el origen. El mayorante
$$
 K(x)=H^{-1}\sum_{d=0}^{H-1}1_{[1,n+H-1]}(x+d)
$$
es no negativo y vale uno en $I$, incluidos $1,n$. Su suma es $n+H-1$. Su transformada se factoriza en una suma geométrica de $n+H-1$ términos y otra de $H$ con signo opuesto en la fase, divididas por $H$. Para $t\notin\mathbb Z$ cada suma está acotada por $1/(2\|t\|)$ usando $|\sin(\pi t)|\ge 2\|t\|$. Fuera de la diagonal el producto dividido por $H$ cuesta $\le1/(4H\|t\|^2)$. Desde una fracción dada, en cada semicircunferencia la distancia de la $j$-ésima fracción es al menos $j/H$. Un eventual antípoda se asigna a un solo lado. La suma de módulos en esa fila fuera de la diagonal es $\le (H/2)(1+\int_1^\infty t^{-2}dt)=H$.

Desarrollar con peso $K$ el cuadrado de $\sum_\lambda a_\lambda e(\lambda x)$ y acotar cada producto por la semisuma de los cuadrados da, sobre $I$ sin normalizar, la cota $(n+2H-1)\sum|a_\lambda|^2$. Para evitar dudas de escala, úsense como $a_\lambda$ los coeficientes $EU_Ae(-\lambda x)$. El producto escalar con $U_A$ en la media es $\sum |a_\lambda|^2$. Por Cauchy, ya que $EU_A^2=\mu$, sale
$$
 \sum_{\lambda\in\Lambda}|a_\lambda|^2\le (1+2H/n)\mu.
$$
Esta prueba usa la separación de [B-171 §2](../../packets/ofertas_fijas/informe.md) y la agrupación de [B-75 (4)](../../packets/universales/informe.md). La frecuencia cero global aparece una vez y cuesta $\mu^2$. Para un solo $p$, $\sum_z u_{p,z}=p\mu$ y las frecuencias $j/p$ no nulas cuestan
$$
 p^{-1}\sum_z u_{p,z}^2-\mu^2=p^{-1}\sum_z(u_{p,z}-\mu)^2
$$
por ortogonalidad finita. En $A$, $u_{p,b_p}=pEX_p$. Las otras $p-1$ desviaciones suman la opuesta de esa desviación. Su suma de cuadrados cuesta al menos el cuadrado de ella dividido por $p-1$. Al agrupar el residuo distinguido y dividir por $p$ resulta
$$
 E_T+\sum_{p\in A}\frac{(pEX_p-\mu)^2}{p-1}\le\mu(1-\mu)+2H\mu/n,
 \qquad E_T=\sum_{q\in T}\frac1q\sum_z(u_{q,z}-\mu)^2. \tag{R1}
$$
La corrección no se puede descartar en una afirmación finita. Además del ejemplo de $n=506$ del revisor, en $n=539$ con los exponentes centrales de §3 sale $A=\{11\}$, $T=\{13,17,19,23\}$. Con $b_{11}=1$ la fila tiene 49 puntos, $\mu=1/11$, y el descuento inferior ya vale $\mu(1-\mu)$. La progresión recorre ciclos completos en cada $q$ más $r_q=49\bmod q$ puntos distintos. Por ello $n^2 E_T=\sum_q r_q(q-r_q)=208>0$.

Como $|pEX_p-1|\le p/n$, pasar al descuento $s(1-\mu)^2$ cuesta $O(|A|/n+\sum_A p^{-2})=O(\rho)$. En realidad $1/(p-1)\ge1/p$, favorable al sustituir el denominador para obtener una cota por arriba de $E_T$. Escribo $m=s-w$. Tenemos $\mu=m+O(|A|/n)$, de modo que únicamente en el lado derecho escalar de la estimación,
$$
 E_T\le m(1-m)-s(1-m)^2+O(\rho)
       = V-sm^2+O(\rho),\qquad V=s^2-w-w^2 .
$$
Al contar pares de primos distintos, el resto chino da $E D_A(D_A-1)=s^2+O(\rho)$, pues cada pareja ordenada redondea a lo sumo en $1/n$ y $\sum_Ap^{-2}\le s n^{-u}$. Así $w\le s^2/2+O(\rho)$ por $2g_A\le D_A(D_A-1)$. Como $0<s_0<1-\log 2<1/2$, eventualmente $V\ge s^2/2-s^4/4-O(\rho)$ está separado de cero.

## 3. La cuarta clase y el coste de la primera

Tomo las cuatro primeras clases de cada $q$, con pesos $0\le d_{q,z}\le1$ nulos fuera de la selección. Escribo
$$
 \ell=s+\sum d_{q,z}/q,\quad t=s+\sum d_{q,z}^2/q,\quad C'=\sum d_{q,z}u_{q,z}/q.
$$
La cuenta exacta del producto escalar es
$$
 m\ell-C'-(m-\mu)(\ell-s)
 = sm+\sum_{q,z}\frac{d_{q,z}(\mu-u_{q,z})}{q}
 \le\sqrt{t(sm^2+E_T)} .
$$
Se añade una coordenada $\sqrt s\,m$ contra $\sqrt s$. La sustitución de la media cuesta como máximo $4b|A|/n$ en la expresión lineal. Es importante que la suma de pesos esté acotada en este paso. En la energía anterior se ha mantenido la media exacta de cada partición.

Para $t=1$, aplico directamente $\sqrt{V+E}\le s+(V+E-s^2)/(2s)$ al mayorante no negativo con $E=O(\rho)$. Resulta
$$
 C'\ge s(\ell-1)+(1/(2s)-\ell)w+w^2/(2s)-O(\rho).
$$
En $(u,a,v)=(0{,}368,0{,}390,0{,}499)$ se tiene eventualmente $s+4b>1$, $s+b<1$ y $2s(s+4b)<1$. Para $j=0,1$ pongo $k=4-j$, doy peso uno a las primeras $j$ clases y peso $\lambda=\sqrt{(1-s-jb)/(kb)}$ a las $k$ restantes. Se tiene $0<\lambda<1$, $t=1$, $\ell-t=kb\lambda(1-\lambda)$. La pendiente de $w$ es positiva. Como $C'\le j M_0+k\lambda U_4$ y $\lambda$ tiene límite positivo, queda
$$
 U_4\ge sb(1-\lambda)-\frac{j M_0}{k\lambda}-O(\rho). \tag{R2}
$$

Para verificar las cifras sin usar los truncamientos del revisor, tomé $y=1-1/x$ y acoté $\log x$ por $\sum_{i=1}^{40}y^i/i$ más un resto entre cero y $y^{41}/(41(1-y))$ para $x=390/368,499/390,2$. El extremo $1/e<0{,}368$ sale de la serie de $e$ hasta grado siete. Con los intervalos racionales de $s_0,b_0$ comprobé $2s_0<b_0$, $4b_0<1<s_0+4b_0<1{,}044$ y la pendiente. El [control](control.py) encierra las raíces por cuadrados consecutivos en la malla de paso $10^{-22}$. Para $\lambda_0$ evaluada en las masas límite da
$$
\begin{array}{c|c}
 j & s_0 b_0(1-\lambda_0)\\ \hline
 0 & (0{,}00032226261660,\ 0{,}00032226261661)\\
 1 & (0{,}00043134622175,\ 0{,}00043134622176).
\end{array}
$$
La primera desigualdad implica $U_4>0{,}00032226$ para todo $n$ suficientemente grande y todo perfil. La segunda implica $U_4>0{,}00043134$ eventualmente en cada sucesión con $M_0\to0$. No se deduce esta segunda cifra sin pagar $M_0/(3\lambda)$ o sin otra prueba. Si se fija un umbral $\theta s$ y una masa $\tau$ de primos carece de opción, entonces $M_0\ge \theta s\tau$. La presencia de una opción en cada primo para un único $\theta>0$ fijo solo asegura $M_0\le\theta sb$. Para obtener $M_0\to0$ basta que $\theta\to0$ y la masa vacía tienda a cero, pues el mínimo por primo es $\le\mu$. En sentido inverso, con $M_0\to0$ vale tomar $\theta=\sqrt{M_0+\rho}$ y aplicar la desigualdad para $\tau$.

## 4. Listas escasas y energía

Conservo $a<2/5$ en este apartado. Pongo $B_q=\{z:u_{q,z}\le\theta s\}$, $0<\theta\le1/2$ incluso variable, $k_q=|B_q|$, $B$ la familia de todas esas clases, $\beta=\sum_q k_q/q$, $d=\sum_q(k_q/q)^2$, $r=\beta/s$. Son $b',d,r'$ del §7.2. El propio (R1) acota $\beta$ sin la hipótesis de (10a). En efecto $\mu\ge s-s^2/2-O(\rho)$, así que cada opción paga en $E_T$ al menos $(\mu-s/2)^2/q\gg 1/q$. Por tanto $\beta=O(1)$ para todos los umbrales a la vez. Esto también permite recuperar la acotación usada en §5.2 del dictamen sin invocar (2).

### 4.1. La diagonal y el cuadrado de la masa

Para cualquier familia $B$ de clases distintas de los primos altos, defino
$$
 F=g_{A\cup B}-g_A,\quad h=EU_AU_B,\quad M_B=EU_AD_B,\quad
 C(J)=ED_J(D_J-1).
$$
Donde $D_A>0$ vale $F=D_B$, fuera vale $F=g_B$. Luego $EF=w_B+h$, $EF^2=C(B)-w_B+2M_B-h$ y $E Fg_A=E D_A D_B-M_B$. Por $E g_A^2=C(A)-w$, para cualquier $\alpha\ge0$,
$$
 \|F-\alpha g_A\|_2^2+w_B+\alpha^2w+h
 =2(1+\alpha)M_B+R_\alpha,\quad
 R_\alpha=C(B)+\alpha^2 C(A)-2\alpha E D_AD_B .                 \tag{16}
$$
La disjunción en un mismo primo descuenta de $\beta^2$ **todas** las parejas ordenadas de ese primo, incluso las que repiten un residuo. Pongo $d_A=\sum_{p\in A}p^{-2}$, $N_A=|A|$, $N_B=\sum k_q$. Contando las demás por el resto chino sale la cota finita
$$
 \left|R_\alpha-(\beta-\alpha s)^2+d+\alpha^2 d_A\right|
 \le (N_B+\alpha N_A)^2/n.                                    \tag{17}
$$
En particular $N_B\le n^v\beta$, $N_A\le n^a s$. Para $\alpha=r$ el error es $\le(n^v+n^a)^2\beta^2/n$, incluso cuando $\beta$ se compone de una única opción. El signo de $d_A$ es favorable. En las listas del umbral $M_B\le\theta s\beta$. Escribo $Y=\|F-rg_A\|_2^2$. Entonces
$$
 Y+w_B+r^2 w+h+d+r^2d_A\le L,\qquad
 L=2(1+r)\theta s\beta+(n^v+n^a)^2\beta^2/n .                 \tag{18}
$$
Esto prueba la primera cota de §7.2 e incluso conserva $r^2d_A$. La sustitución de $N_B$ por $O(n^v)$ demasiado pronto perdería la potencia $\beta^2$. El cociente $r$ puede ser grande si la banda de abajo es estrecha. Aquí $r=O_{u,a,v}(1)$ y se conserva $1+r$ en la fórmula finita.

### 4.2. Qué exige la cancelación aritmética

En la fila $x=b_p+p j_p$ con $1\le b_p\le p$ se permite una función $\phi_p(j)$ de módulo $\le1$, combinación finita de términos $\chi(j-z)e(P(j))$ con suma de módulos de coeficientes $\le n^\eta$. Aquí $z$ es entero, $P$ real de grado $\le D$ fijo, $\chi$ multiplicativo no principal módulo $p$, extendido por cero, de orden $\le n^\eta$. Pongo $\zeta=2-5a$, $L_0=1+D(D+1)/2$, $k=\lceil 2aL_0/\zeta\rceil$, $\eta=\zeta/(64k)$. Estos son los requisitos de (5) y (6). Revisé de nuevo la demostración de §4 de B-196 y la reconstrucción en §4 del dictamen. Indico las comprobaciones que sustentan el uso de (6).

* En (11), para un orden local $m_1\ge2$ y $h_1=(p-1)/m_1$, el carácter factoriza en $y^{h_1}$ sobre las unidades por ciclicidad. Esta última se obtiene realizando el exponente del grupo abeliano mediante productos de órdenes coprimos y contando raíces de la unidad. Para $f$ con raíz simple $\gamma$ y grado $d_f\le km_1$, tómense $A_0=\lfloor p/(2m_1)\rfloor$, $B_0=\lfloor\sqrt p/(16km_1^2)\rfloor$ y $R_0=m_1B_0-1$. El cambio de $X^{i+jp}$ a $(X-\gamma)^{i+jp}$ es triangular en el rectángulo $i<A_0,j<B_0$ por Frobenius. Con el factor $f^{h_1 c}$ los órdenes son $i+jp+h_1c$, todos distintos pues $A_0<h_1$ y $0\le c<m_1$. La raíz simple es necesaria en esta comprobación.
* Para cada raíz $\xi$ de orden divisor de $m_1$ se imponen los ceros de las derivadas de órdenes $\ell<R_0$ en $f^{h_1}=\xi$. Al multiplicar por $f^\ell$ y retirar $f^{h_1 c}$ la recurrencia de derivación es $Q_{\ell+1}=f Q'_\ell+(h_1 c-\ell)f' Q_\ell$, con $Q_0=X^i$. Por $\deg Q_\ell\le i+\ell(d_f-1)$ y $x^{jp}=x^j$ en el cuerpo bastan $R_0(A_0+B_0)+d_fR_0^2/2$ ecuaciones. Sobran al menos $A_0-R_0B_0-d_fR_0^2/2>0$ incógnitas, usando $R_0B_0\le p/(256k^2m_1^3)$ y $d_fR_0^2/2\le p/(512km_1)$. Uniformemente $B_0\to\infty$ por $2\eta<u/2$ y $1\le R_0<p$. Las derivadas nulas implican multiplicidad al menos $R_0$ porque los factoriales correspondientes son unidades. La cota de grado da a lo sumo $(B_0p+A_0+d_fp)/R_0=p/m_1+O_k(m_1^2\sqrt p)$ puntos por $\xi$. Como el déficit total frente a $p$ es $\le d_f$, la suma de desviaciones absolutas es $O_k(m_1^3\sqrt p)$. El término medio se anula con el carácter.
* Para dos primos distintos $p,h$ escribo $m_0=ph$, $B_*=\lfloor m_0^{1/(2k)}\rfloor$. En el momento completo de orden $2k$ de (12), las tuplas sin entrada simple cuestan $O_k(m_0 B_*^k)$. En las otras se puede conjugar el producto para dejar una entrada simple en la primera mitad. Las entradas distintas siguen distintas en ambos cuerpos porque $B_*\le n^{a/k}<n^u$. Los exponentes $1,m_1-1$ realizan ambas mitades en cada factor, incluidos los ceros, con raíz simple y grado $km_1$. La factorización da la cota $O_k(n^{6\eta} B_*^{2k}\sqrt{m_0})$ del momento incluso con pesos de módulo $\le1$.
* Para un intervalo de $N=n/m_0+O(1)$ puntos el promedio de traslaciones $tj$, $t\le H_*=\lfloor N n^{-8\eta}/B_*\rfloor$, $j\le B_*$, cuesta $\le2H_*B_*$ en los extremos. Por $a>1/e>4/11$ (la serie de $e$ hasta grado seis y una cola $\le8/(7\cdot7!)$ dan $e<11/4$), $k\ge4L_0$, $1-2a-8\eta-a/k>0$, $H_*<N<\min(p,h)$ y $2NH_*<m_0$ eventualmente. Para $\nu(y)$ que cuenta representaciones $xt^{-1}=y\bmod m_0$, cada par $t_1,t_2$ fija a lo sumo un múltiplo de $m_0$ en $x_1t_2-x_2t_1$, sin exigir que sea cero. Por tanto hay $\le1+N\gcd(t_1,t_2)/\max(t_1,t_2)$ soluciones. Para cada máximo $t$ la suma de los cocientes es a lo sumo dos veces su número de divisores, agrupando por el máximo común divisor. Sale $\sum\nu^2\ll NH_*\log(2H_*)$ al sumar sobre los divisores.
* Se aproxima el coeficiente de $j^\ell$ en la fase trasladada con malla de paso $\le n^{-8\eta}/B_*^\ell$, retirando la constante. El error unitario es $O_D(n^{-8\eta})$. Para el máximo $Z$ de las sumas internas se pagan $\ll_D n^{8D\eta}B_*^{L_0-1}$ momentos. Hölder sobre $\nu^{1-1/k}\nu^{1/k}Z$, con exponentes $k/(k-1),2k,2k$, da
$$
 \left(\frac{\sum\nu Z}{NH_*B_*}\right)^{2k}
 \ll \log(2n)n^{(8D+14)\eta}B_*^{L_0}\sqrt{m_0}/N^2
 \ll n^{-\zeta/4}.
$$
En efecto $\sqrt{m_0}/N^2\ll n^{-\zeta}$, $B_*^{L_0}\le n^{\zeta/2}$ y $8D+14<16k$. La raíz da $n^{-8\eta}$. En cada intersección las dos variables de las filas son afines de pendientes $h,p$ en un índice común. Se extrae $\chi_p(h)\overline{\chi_h(p)}$ y se trasladan los orígenes simultáneamente por resto chino. Esto conserva el grado de la fase. Las combinaciones cuestan $n^{2\eta}$ y la suma de $1/(ph)$ es $\le s^2$, lo que verifica (6). No se pone una marca libre dentro de las sumas por pareja.

### 4.3. División por una masa posiblemente pequeña

Sea $S=\sum_A X_p\phi_p(j_p)$, con $|S|^2/D_A=0$ si $D_A=0$. En $Q=E1_{\{D_A\ge2\}}|S|^2$ la diagonal cuesta $\le2w$ y los términos cruzados no cambian al quitar la indicadora. Por (6), $Q\le 2w+O(n^{-6\eta})$. Donde $D_A\le1$ la energía contra $D_B$ cuesta $\le M_B$. En los grados mayores $F=D_B$, $g_A/D_A\le1$ y $|S|^2/D_A\le |S|$. Así
$$
 \mathcal E_B=E D_B\frac{|S|^2}{D_A}\le M_B+rQ+\sqrt{YQ}.
$$
Si $\beta>0$, aplico $\sqrt{YQ}\le Y/(2r)+rQ/2$ y (18). Resulta
$$
 \mathcal E_B\le M_B+3L/r+O(r n^{-6\eta})
       \ll \theta+\beta(\rho+n^{-6\eta}).
$$
En efecto $L/r=2(1+r)\theta s^2+(n^v+n^a)^2s\beta/n$. Si $\beta=0$ la energía es cero sin dividir. Es una cota absoluta simultánea para cualquier elección admisible de las pruebas, una por fila común a todas las opciones. Dividir por la masa de los cruces $E D_A D_B=s\beta+O(n^{a+v-1}s\beta)$ puede introducir $\theta/\beta$.

De (18) se infiere, cuando $\beta>0$, $w\ll\theta/\beta+\rho$. Con $\beta\ge b/2$ se recupera el orden de (10a). La precisión a la última frase de §7.2 es que cualquier cota inferior fija positiva para $\beta$ basta, y que para concluir solo $w=o(1)$ basta incluso $\theta=o(\beta)$ con $\beta>0$. Una cota uniforme $w\ll\theta+\rho$ para listas arbitrariamente pequeñas no se desprende de dividir (18). En el extremo vacío hay un contraejemplo en los enteros. Elíjanse todas las filas de $A$ por cero. Como $3u>1$ no hay tres aciertos en $I$, luego $w=C(A)/2\to s_0^2/2>0$. Para toda opción alta,
$$
 u_{q,z}\ge qEX_{q,z}D_A/2\ge s/2-q|A|/(2n).
$$
Por tanto las listas quedan vacías para cualquier $\theta\to0$. Esto no decide si existe otra cota para masas positivas que tiendan a cero con $\theta$ comparable o mayor.

## 5. Qué no excluyen los segundos momentos

### 5.1. Tres opciones baratas por primo

En todo el dominio permitido,
$$
 s_0+3b_0<3\log(v/u)<3(1-\log2)<0{,}92056.
$$
Para los exponentes de §3 incluso $s_0+3b_0<0{,}79745$. Esto explica por qué al sustituir cuatro por tres no se puede normalizar $t=1$ con pesos en $[0,1]$. Para descartar que el solo uso de las demás coordenadas de (R1) cierre la brecha, construyo particiones abstractas con las cardinalidades de residuos de todos los primos y con independencia exacta por parejas.

Distingo una etiqueta activa por $p\in A$ y tres por $q\in T$. Cada etiqueta $e$ de primo $p(e)$ ha de tener masa $h_e=1/p(e)$. Elijo $\epsilon=n^{-(3u-1)/2}$. Reservo un suceso de probabilidad $\epsilon^2$. Dentro de él, cada primo elige una de sus etiquetas activas con probabilidad condicional $h_e/\epsilon$ **por etiqueta**, o ninguna con la probabilidad restante. Las elecciones de primos distintos son independientes en ese suceso. Hay capacidad porque $3n^{-u}/\epsilon\to0$. Fuera, asigno probabilidad absoluta $(1-\epsilon)h_e$ al resultado con la única etiqueta $e$ activa. Dejo sin activación la masa sobrante, positiva porque $\epsilon^2+(1-\epsilon)(s+3b)<1$ eventualmente.

Las marginales de cada etiqueta son $h_e$, las coincidencias de dos etiquetas de primos distintos son $h_e h_f$ y en el mismo primo son imposibles. Si un primo no activa ninguna de sus etiquetas, elijo uniformemente entre sus demás residuos, con aleatoriedad independiente nueva por primo. Los estados de activación de cualquier par de primos ya eran independientes, por suma y complemento, de modo que así quedan dos particiones uniformes independientes para cada par. Las funciones de media cero de primos distintos son ortogonales. Por ello (R1) vale incluso sin el término de borde, para cualquier unión inferior. En particular se respetan todas las medias por primo, además de los segundos momentos de los grados.

La unión inferior en el suceso reservado tiene probabilidad condicional $P=1-\prod_{p\in A}(1-1/(p\epsilon))$. Cada opción alta activa cuesta $\epsilon P$, porque fuera del suceso reservado no coincide con ninguna etiqueta inferior. Así $U_1\le U_3\le b\epsilon\to0$ y $\mu=s(1-\epsilon)+\epsilon^2 P$. Por tanto ni siquiera con $M_0\to0$ hay una contradicción en estas premisas abstractas. Incluso se respeta la mera desigualdad de masa $\le1/n$ para la coincidencia de tres residuos de primos distintos. Tres activos solo coinciden en el suceso reservado, con probabilidad total $\le n^{-3u}/\epsilon=o(1/n)$. Si hay a lo sumo dos activos, su probabilidad conjunta es el producto y cada inactivo cuesta, condicionado al estado de activación, a lo sumo $1/(p-3)\le2/p$. El total es $\le8n^{-3u}$. Esto **no** realiza la dicotomía aritmética de masa exactamente $0$ o $1/n$ ni la parametrización conjunta de los índices en $[1,n]$.

### 5.2. Una sola opción y pérdida inferior positiva en el modelo

Tomo un primo $q\in T$ con $q>n^{(a+v)/2}$, que existe eventualmente por la cuenta de masas. Distingo una etiqueta suya de probabilidad $1/q$. Dentro de ella, con un mismo $Y$ uniforme en $[0,1]$, activo la etiqueta elegida de $p\in A$ si $Y\le1/p$. Fuera, pongo como resultados con exactamente dos etiquetas inferiores activas los pares $p<h$ con masas absolutas
$$
 m_{ph}=1/(ph)-1/(qh)=(1-p/q)/(ph).
$$
A cada etiqueta inferior le queda para su resultado individual $(1-1/q)/p-\sum_{h\ne p}m_{\min(p,h),\max(p,h)}>0$ pues $s<1-1/q$. Todo cabe por $1/q+s<1$. Completo el vacío, los residuos inactivos y los demás primos altos con las mismas reglas de uniformidad. Cada par de etiquetas inferiores tiene probabilidad conjunta $1/(ph)$ y cada inferior con la alta destacada tiene $1/(pq)$. Así se mantiene la independencia por parejas de las particiones completas.

La etiqueta destacada cuesta $1/\min A$. Las demás de $q$ cuestan $(q\mu-1/\min A)/(q-1)$ y en los otros primos altos todas cuestan $\mu$. Como $\mu\ge s-s^2/2$, con $\theta=1/(s\min A)\to0$ la lista se reduce a esa etiqueta y $\beta=1/q$. Sin embargo $w\ge\sum_{p<h}m_{ph}\to s_0^2/2$, por $\max A/q\to0$. Es otra limitación de los segundos momentos. En los enteros, el contraejemplo de §4.3 solo trata la lista vacía.

## 6. Propuesta adicional de todos_residuos, pendiente de otra revisión

Este apartado es independiente de mi decisión sobre (R1), (R2) y §7.2. Se puede sacar partido de la integralidad a la vez que del segundo momento. En las mismas dos bandas de §3 propongo las cotas eventuales
$$
 U_4>0{,}00062328,\qquad
 U_4>0{,}00083104\quad\text{si }M_0\to0.                           \tag{19}
$$

### 6.1. Una penalización por grado entero

En (16)–(17) elijo cualquier familia $B$ con a lo sumo cuatro clases por primo. Escribo $c=s+\beta$, $\delta=c-1$. Para todo $\alpha\ge0$ se tiene puntualmente
$$
 (F-\alpha g_A)^2\ \ge\ F-(\alpha+1/4)g_A.                        \tag{20}
$$
Si $g_A=0$ es $F^2\ge F$ por ser $F$ entero no negativo. Si $g_A\ge1$, la diferencia entre ambos miembros es $(F-\alpha g_A-1/2)^2+(g_A-1)/4$. Además
$$
 EF=w_{A\cup B}-w\ge E D_A+E D_B-1-w\ge\delta-w-O(n^{v-1}).
$$
La última desigualdad usa $N_B\le4|T|$. Al insertar (20) en (16), $EF$ aparece **dos veces**, la segunda en $w_B+h$. Para $\alpha$ acotado y con (17),
$$
 2(1+\alpha)M_B
 \ge 2\delta+(\alpha^2-\alpha-9/4)w-(\beta-\alpha s)^2-O(\rho).     \tag{21}
$$
Los términos $d+\alpha^2d_A$ descartados en el lado derecho tienen signo positivo. Pongo $H_c=\sqrt{1+\delta^2}$ y $x=1+\alpha=H_c/s$. Eventualmente $\alpha\ge1/s-1>3$ y está acotado para estas bandas, así que se puede retirar también el término de $w$. Queda
$$
 M_B\ge sc-\tfrac12(xs^2+H_c^2/x)-O(\rho)
       =s(c-H_c)-O(\rho).                                       \tag{22}
$$
La identidad usa $c^2-2\delta=H_c^2$. La cota es positiva en el límite si $c$ tiene límite mayor que uno. Para tres clases por primo $s+3b<1$ eventualmente.

Tómense las cuatro primeras clases de cada primo. Entonces $\beta=4b$, $M_B=\sum_{i=1}^4 U_i\le jM_0+(4-j)U_4$ para $j=0,1$. El control encierra $s_0(c_0-H_{c_0})/(4-j)$, con $c_0=s_0+4b_0$, en
$$
 (0{,}00062328634241,\ 0{,}00062328634242),\qquad
 (0{,}00083104845655,\ 0{,}00083104845656)
$$
respectivamente. Esto demuestra la propuesta (19) con las mismas distinciones de uniformidad de §3.

### 6.2. Masa de primos con menos de cuatro opciones

Sea $x$ la suma de $1/q$ en los primos con al menos cuatro opciones de coste $\le s/100$. Para $j=0$ tomo allí las cuatro primeras y en los demás ninguna. Para $j=1$ tomo además la primera de cada primo ajeno a ese conjunto. Con $k=4-j$ resulta $\beta=jb+kx$ y $M_B\le j M_0+ksx/100$. Por (22), cuando $j=0$ o bien $j=1$ y $M_0\to0$,
$$
 f_j(x)=s+jb+kx-\sqrt{1+(s+jb+kx-1)^2}-kx/100\le o(1).
$$
La función crece en $[0,b]$, pues su derivada dividida por $k$ es $0{,}99-(c-1)/H_c>0$ con $c=s+jb+kx\le s+4b<1{,}044$ eventualmente. Tomo $\tau_0=0{,}00858513$ y $\tau_1=0{,}01228370$. Con las masas límite, $f_j(b_0-\tau_j)>0$ en ambos casos por los intervalos racionales del control. Por continuidad se deduce $b-x>\tau_j$ eventualmente, con margen fijo. En el caso $j=1$, los primos con lista vacía pesan $\le 100M_0/s=o(1)$, así que incluso los de **una a tres** opciones pesan más que $\tau_1$ eventualmente.

### 6.3. Alcance de (19) en el modelo de particiones

Las constantes límite de §6.1 son alcanzables asintóticamente si solo se imponen particiones uniformes con independencia por parejas. Vuelvo al modelo de §5.1 con **cuatro** etiquetas altas por primo y ahora $c=s+4b$. Doy tasa $\lambda_e=1$ a las inferiores y a las primeras $j$ altas por primo, $j=0$ o $1$. A las restantes doy la tasa común
$$
 \lambda=\frac{H_c-s-jb}{(4-j)b}.
$$
Así $\sum_e h_e=c$ y $\sum_e\lambda_e h_e=H_c$. Eventualmente $0{,}9<\lambda<1$, pues $1<c<1{,}044$, $H_c\ge1$, $H_c<c$ y $(4-j)b$ tiene límite mayor que $0{,}7$.

En el suceso de probabilidad $\epsilon^2$, $\epsilon=n^{-(3u-1)/2}$, la probabilidad condicional de la etiqueta $e$ es $\lambda_e h_e/\epsilon$, con disjunción en el mismo primo e independencia entre primos. Fuera doy a cada resultado de exactamente dos etiquetas $e,f$ de primos distintos probabilidad absoluta
$$
 h_e h_f(1-\lambda_e\lambda_f).
$$
Cada etiqueta $e$ recibe como resultado individual la probabilidad $h_e(1-\epsilon\lambda_e)$ menos todas las parejas a las que pertenece. Esta cantidad es al menos $h_e[1-c+\lambda_e(H_c-\epsilon)]>0$, al descontar incluso las parejas del mismo primo. La probabilidad total de los resultados de dos etiquetas es
$$
 \tfrac12(c^2-H_c^2-D_0)=\delta-D_0/2,\quad
 D_0=\sum_p\left[\left(\sum_{p(e)=p}h_e\right)^2-
                \left(\sum_{p(e)=p}\lambda_e h_e\right)^2\right]=O(n^{-u}).
$$
En efecto, cada primo tiene a lo sumo cuatro etiquetas y $\sum h_e=O(1)$. Por tanto la masa conjunta de la zona reservada, los resultados individuales y los de dos etiquetas es
$$
 \epsilon^2+c-\epsilon H_c-(\delta-D_0/2)=1-\epsilon H_c+\epsilon^2+D_0/2<1.
$$
Se completa el vacío y los residuos inactivos como en §5.1. Las marginales y los productos entre primos distintos son exactos por construcción. Como $0<(3u-1)/2<u$, tanto la capacidad de las activaciones como la absorción de $D_0/2$ son válidas. Las ternas cumplen las mismas cotas de masa de §5.1 usando $p-4$ en los residuos inactivos.

Cada etiqueta alta activa tiene coste $s(1-\lambda_e)+\epsilon\lambda_e P$, con $P$ como en §5.1. Son efectivamente las primeras cuatro, pues $\mu\to s_0$ y las inactivas de cada primo, equiprobables y con esa media de partición, cuestan más que todas las activas eventualmente. Las tasas mayores dan costes menores. Para $j=1$ se tiene $M_0=b\epsilon P\to0$. Para ambos $j$,
$$
 U_4=b[s(1-\lambda)+\epsilon\lambda P]
     =\frac{s(c-H_c)}{4-j}+o(1).
$$
Esto prueba optimalidad solo dentro de ese modelo de particiones, para los dos problemas de la cuarta clase por separado. El modelo no limita lo que se podría probar con propiedades adicionales de los enteros.

## 7. Comprobaciones y relevo único

Leí íntegros `AGENTS.md`, `autoresearch.md`, el procedimiento, el estado y el obstáculo de esta copia, las cuatro fuentes de B-201, el programa del productor de B-196 y su recibo. Cotejé la ficha y reserva de B-201 y los dos relevos de B-196. La consulta del resto del catálogo, el diario, los intentos y los antecedentes fue selectiva. De los informes bajo `research/packets` consulté además las líneas 1–82 de `adversaria`, 29–83 de `celda`, 1–87 de `ofertas_fijas` y 1–92 de `universales` para cotejar los recuentos y la separación de frecuencias. No se usa un teorema externo de caracteres sin demostración. Las ideas de Stepanov y Burgess se acreditan como en B-196. No revisé las publicaciones originales ni los insumos externos de otras vías.

Al cotejar `main` local `a4c0c3495ad7dc93fa323e291001d5e78e48337c`, versiones **42/6/73**, seguían idénticos la ficha y reserva B-201, los dos relevos B-196, las fuentes y evidencias de ambas lecturas y los cuatro informes auxiliares citados. Se conservó la copia **41/6/70**. Estas son las huellas SHA-256 de las entradas y del control independiente.

~~~text
a29ad08200d171443f63cb1d7c504eb645e8d0f51de5a7a7f3e2510c7c745011  docs/STATE.md
dc325077c3e8e82b56c141840c29a6e606c15decbab6bb1dfaa047e02a3e7a7b  docs/research/priority-state.json
5a172873b0d3a2c77c879d2857e23fdc808b3b1a85cf3c555c2f4c9b9b5a333d  research/packets/choque_entre_bandas/alcance.md
76d422178e34b0c84fe03f46f1ede73e64c11367b5b966dea977df199db12a59  research/packets/choque_entre_bandas/informe.md
25152754e7a7128370dc3824890bf58c7b48f07282d67b994e0f503d10892f77  research/packets/choque_entre_bandas/verificar.py
d33a2738429a722bf08f1ad4665bbe397fcae491785ee63214d7ba5efce2b41b  research/packets/choque_entre_bandas/gate0_receipt.json
08e086997a758272e7f88f880a99e0f2fc4bddbc32a5c08715cf11c75bc4ec2c  research/reviews/choque/informe.md
c26bd3356351aa2c416bda662f619ae87ea91cb7c5e6e30a34f8342d94ae8d31  research/reviews/choque/control.py
ff527dd13036cfd8669c1f8b04b97a4ec82c4f1ff68c9972d0781e1f480b32f1  research/packets/adversaria/informe.md
fd64ac59745224ce4933bf19c892d485482f90b14ab300244dc242b8d03acda8  research/packets/celda/informe.md
aa341f9e54b10aefa3317aa7ae920a99c8ca25916202732a0789234c2e9f5515  research/packets/ofertas_fijas/informe.md
b358516a0e6cc2201b08345abf5568a495cc6158fa62519ef20eef7cef39bef9  research/packets/universales/informe.md
2c3d22e2a91355019cabc9e519e82174ae2df14658a850de23a58df20ddb8111  research/reviews/todos_residuos/control.py
~~~

Con Python 3.12.14 ejecuté estos cuatro modos para cada `f` de las rutas `research/packets/choque_entre_bandas/verificar.py`, `research/reviews/choque/control.py` y `research/reviews/todos_residuos/control.py`.

~~~sh
python3 -B "$f"
python3 -B -O "$f"
python3 -B "$f" --self-test
python3 -B -O "$f" --self-test
~~~

Los tres programas dieron códigos 0 y 0 con `CONTROL_OK` en los modos normales y 10 y 10 con `VIOLATION` en las falsaciones. Las salidas de cada par de modos coincidieron byte por byte y la salida de errores quedó vacía.

* El productor reprodujo los 1156 perfiles y el recibo de 173 bytes con SHA-256 `04006afd691268eedcde0d5064e01fc8d9b466f99e99a73f661028936e769b52`. Detectó la omisión de los factores de cambio de variable en $x=77$.
* El primer revisor reprodujo el exceso $95/128018$, las 2431 asignaciones de $n=372$ y los 404 márgenes. La salida de 275 bytes tuvo SHA-256 `5f4fc2fd945b8286ed8e06e2ebe422bfea5f72d3c467c6b72ee4eb8761d74907`. Omitir los pares de residuos distintos de $19$ en la diagonal dejó $2/361$ en lugar de cero.
* La salida propia de 265 bytes tuvo SHA-256 `8c7b18095aae5bb86f1cd79f31c56c3859a4cdcedd9246f55732376ee384341e`. Las dos respuestas distintas fueron

~~~text
CONTROL_OK frecuencias 79 exceso 208/290521 cotas [('0.00032226261660', '0.00062328634241', '0.00858513'), ('0.00043134622175', '0.00083104845655', '0.01228370')] costes 8 listas 9 razón 8194888366823/207249866301241 parejas [7143, 12486, 12486] escasa 1/283 1/67
VIOLATION: borde de R1 539 exceso 208/290521 margen 0
~~~

En $n=539$ se cotejan la separación, la suma por fila, el mayorante y la energía por el núcleo de los residuos. La mutación elimina el error de borde. Para $n=10392,81922$ con los exponentes de §3 se comprueban los cuatro costes y las dos tangentes con el error de centrar y el redondeo de $\lambda$ conservados. Las listas de cuatro en la prueba de (16)–(21) son ensayos algebraicos, con razón máxima superior a 30. No se exige que todas estén por debajo del umbral. La señal de Legendre se ensaya con la energía observada, sin atribuir al cálculo una cota asintótica de cancelación.

Un caso real escaso usa $n=64800$, $(u,a,v)=(0{,}368,0{,}399,0{,}499)$, $A=(59,61,67,71,73,79,83)$ en orden y representantes $(50,39,17,3,22,55,33)$. Lo localicé ensayando residuos en el índice de una progresión de paso 251 y lo contrasté con todas las clases de todos los primos altos. Para $\theta=1/3$ la lista es vacía. Para $\theta=1/2$ solo entra el residuo cero de 251 con 13 puntos de la unión, $\beta=1/251$, $r<1/25$. Los cortes se evalúan por potencias enteras. Para los modelos abstractos se toman los primos de $n=81922$, con $\epsilon=1/3$ en §§5.1 y 6.3, una raíz redondeada hacia abajo en §6.3 y verificación directa de que la masa restante es positiva. En §5.2 se comprueban capas anidadas en la etiqueta de masa $1/283$ y coste $1/67$.

Ejecuté también, desde la raíz de la copia,

~~~sh
python3 -B tools/verification/packet_gate.py check --packet-dir research/packets/choque_entre_bandas --require-receipt --strict-warnings
python3 -B tools/verification/packet_gate.py lint-verifier --strict-warnings research/reviews/todos_residuos/control.py
git diff --check
git diff --no-index --check /dev/null research/reviews/todos_residuos/control.py
git diff --no-index --check /dev/null research/reviews/todos_residuos/informe.md
python3 -B tools/check_public.py
~~~

Las dos inspecciones estáticas dieron cero errores y cero avisos. `git diff --check` terminó sin incidencias. Las dos comparaciones directas de archivos nuevos dieron 1 por diferencia sin diagnósticos de espacios en la versión final. El control local dio «1906 archivos, 370 módulos, 186 lemas y objetivos, 59 investigaciones y 5 reservas. Control local OK.». Sin ejecución de Lean ni de la auditoría global, sin tocar las fuentes, la reserva o el catálogo. Las verificaciones finitas son contrastes de las pruebas escritas.

**Relevo.** Considero correctos (R1), (R2) y la energía de §7.2 con las precisiones anteriores. Una cota uniforme positiva de $M_0$ para toda elección inferior obligaría a una pérdida positiva porque $M_0\le E U_A D_T\le w_{A\cup T}$. La cuarta clase no da esa cota. Siguen abiertas la tercera, la primera y las dos preguntas del #688. La siguiente revisión debe aislar (20)–(22), las cifras de §6 y el modelo de optimalidad, especialmente la no negatividad de las probabilidades después de descontar las parejas del mismo primo. Para ir hacia la tercera, un ensayo que discrimina §5.1 es imponer a las ternas la dicotomía exacta $0,1/n$ y la compatibilidad de sus posiciones en cada intersección de dos progresiones. Una mera cota superior $1/n$ por terna ya la admite el modelo.
