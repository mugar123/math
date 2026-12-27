# B-299 · Revisión de la mezcla de los planos y del transporte entero

Codex, revisión independiente `lectura_mezcla`, lote 177, 27 de diciembre de 2026 UTC. Base de reserva `96b0455eec9c21eb853e07467af4ba90db8c3d3d`, copia `8d92f94a49684e9c245e193cba114abc61e96ab2` en `r20/lectura_mezcla`, versiones 111/13/228. Examino íntegros el [informe de mezcla_planos](../../packets/mezcla_planos/informe.md) y su [control](../../packets/mezcla_planos/verificar.py).

**Dictamen favorable a (1)–(30) en sus respectivos dominios.** En el paso de Cauchy de (21) se debe tomar la proyección sobre la suma de las imágenes de $F$ y del candidato. Explicito en §3 las dos proyecciones que intervienen. La redacción de la línea 278 puede inducir a usar solo la imagen de $F$ en ambos pasos. No encuentro una fórmula numerada que haya que cambiar.

El modelo realiza la estimación por etiqueta que faltaba en [B-295](../../packets/rango_producto/alcance.md), incluidas las masas múltiples y las parejas en una consulta de la ley principal. El paso común de una pareja sí distingue esos datos abstractos de las progresiones. En el intervalo la imposibilidad de (30) queda abierta. Se mantiene la cota $1/e$ para el #688. Los anexos A–C son resultados adicionales del lector que requieren evaluación aparte.

| Afirmaciones | Alcance que he comprobado |
|---|---|
| (1)–(12) | Una tabla y una asignación de restos por fila. En (10) se eligen inyecciones que eviten cero. El tamaño efectivo de las etiquetas puede ser racional. |
| (13)–(17) | Una sola elección de $U$ y de la lista de primeras coordenadas sirve para ambas leyes. La cota es absoluta por fila y sumable en las etiquetas. |
| (18)–(20) | (18) es uniforme en toda la ley principal. En la completa cambian la tasa y la excepción. (20) vale en media sin retirar ninguna semilla. |
| (21) | Radio euclídeo puntual uno, rango de todas las columnas juntas. Con $\delta/H_i\to1$ el límite es $\sigma/2$. |
| (22)–(23) | Semilla inicial con $\alpha\ne0$. Posición final distinta, común a todas las filas. (23) requiere una elección de biyecciones. |
| (24)–(26) | (24) vale para todos los restos, sin imponer el intervalo. (25) añade concentración por primo y $w\to0$. (26) es exacta para toda fila. |
| (27)–(29) | Las marcas se fijan antes de la consulta. Se pueden elegir después las listas por pareja y las transiciones con las condiciones de desplazamiento y de columna. |
| (30) y criterio final | Se cuenta cada pareja no ordenada con el peso de su sitio. Los multiplicadores son previos al estado inicial y los errores de probabilidad son uniformes. La implicación sobre el corte es condicional. |

**Ensayo de falsación.** Fijé dos curvaturas proporcionales con la misma pareja y proyecté primero las ecuaciones en $Q$. Se pueden obtener exactamente los mismos núcleos. Si continuaban siendo iguales al reponer $X$, la prueba de (22) fallaría. También comparé quitar solo la semilla doblemente nula con condicionar por $\alpha\ne0$, y probé una llegada en que dos caminos con cambios disjuntos suman lo mismo. Mi criterio de cierre fue reconstruir para un único modelo todas las propiedades anunciadas y, por separado, la cadena real hasta el uso del margen, o aislar el primer fallo con su corrección.

## 1. La tabla y el número de grados de libertad

### 1.1. Recuentos de (1)–(6)

Sean $q$ primo creciente, $3\le k\le q$, $k/q\to\sigma\in(0,1)$, $K\subset\mathbb F_q$ de cardinal $k$. En los planos de la fuente hay $v_0=q^7$ etiquetas. Dos etiquetas distintas activas fijan el nivel $\ell$ por la primera letra diferente y fijan el prefijo. Los parámetros respectivos $t,t'$ son distintos. Elegir sus dos preimágenes ordenadas en $K$ fija $d\ne0,b$. Tras elegir $r\in\mathbb F_q^3$, se restan $t^2 C_J,(t')^2 C_J$ en los sufijos y el determinante $t'-t$ fija $U_0,V$. Esto incluye el sufijo vacío. Las dos rectas dan un solo encuentro. Se obtienen $\lambda=k(k-1)q^3$ encuentros por pareja. En niveles desde tres la ecuación en $t$ es cuadrática mónica, de modo que no hay ternas. En los dos niveles iniciales los tres parámetros distintos determinan $U_0,V,C_J$ por interpolación, y con ellos $J$ y el centro. La inyección en vectores no nulos es admisible también en el nivel dos, pues $(q-1)q^4\le q^5-1$. El §7 de B-295 permitía escoger la inyección. Si se hubiera fijado una que tomara el valor cero, (10) no se aplicaría literalmente a ese bloque.

A una etiqueta le corresponden $k(q-1)q^3 q^{7-\ell}$ bloques en ese nivel, dejando libre $V$. La suma da $b_0=kq^3(v_0-1)$ y la fracción de niveles desde tres es $\theta=(q^5-1)/(q^7-1)$. Hay $q b_0=\lambda P_0$ aciertos por etiqueta, con $P_0=q(v_0-1)/(k-1)$. Las posiciones en planos suman $q^2 v_0 b_0/k$, fracción $v_0(k-1)/(k(v_0-1))\le1$ de $\lambda P_0^2$. Así se puede completar con huecos hasta
$$
 n=\left\lceil q^{19}(1-q^{-7})^2 k/(k-1)\right\rceil,\qquad
 \rho=\lambda P_0^2/n=1+O(1/n).
$$
No hace falta una velocidad en la convergencia de $k/q$. El grado es a lo sumo $q<3\sqrt{n^{0{,}369}}$. Condicionado al acierto de la etiqueta, $A=D-1$ vale $k-1$ en un punto de la recta concurrente y cero en los demás. En el otro tipo de plano vale uno en $k-1$ puntos y cero en el resto. Su media es siempre $(k-1)/q$. Por tanto, con $s=v_0/P_0$,
$$
 H_i=\rho(1+\theta(k-2))/q,\qquad
 C_i=\rho\left(\frac{(1-\theta)(k-1)^2+\theta(k-1)}q
                 -\frac{2s(k-1)}q+s^2\right).
$$
Obtenemos (3), $h=sH_i\sim s/q$, $C=s C_i\sim s^3q$, $Ch=s^4+o(1)$ y $w=E(D-1)_+\le h$. La proporción de huecos es $1-\rho s+w$. El modelo deja por tanto una fracción límite $1-\sigma$ sin cubrir.

Con tres coordenadas enteras de dimensión nueve por grupo, habría $O(q^{9{,}48})$ grupos si se usan capas completas salvo el final. Solo podrían activarse $O(q^{11{,}48})$ parejas de orden total $q^{14}$ en una consulta, bajo la regla de un bloque por grupo. En la mezcla de B-299, para cada $(r,z)$ hay $q^{14}-q^7=v_0(v_0-1)$ bloques base. Cabe esa cantidad en $G=\lfloor n/q^5\rfloor$. El reparto de los huecos en tamaños $G,G+1$ tiene exactamente $n-q^5G$ lotes grandes. Cada lote ve $k(k-1)$ activaciones por pareja y $B_1=k(q^7-q^5), B_2=k(q^5-1)$ por etiqueta en los dos tipos de planos. Los $G$ giros de (5) omiten solo la posición de índice $j-1$ antes de la biyección si el lote tiene tamaño $G+1$. La omisión puede ser un hueco. La traslación ulterior puede cambiar de lote, pues $z$ varía.

La subsucesión sin omisiones es legítima. Si $0<a/b<1$, $q\equiv1\bmod ab$ y $k=1+a(q-1)/b$, entonces $(q-1)^2/(k-1)=(q-1)b/a$ es entero. De ahí $q^5\mid n$. Para $m=ab>1$ el argumento con $\Phi_m(L)$ de la fuente elimina los divisores de $L$ por el término independiente uno. Un primo divisor nuevo no divide $m$ y la separabilidad de $X^m-1$ impide que la raíz corresponda a otro divisor de $m$. Su orden es $m$, como se necesita. Se pueden elegir primos crecientes al aproximar $\sigma$ y hacer $k\ge3$.

### 1.2. Filas y ecuaciones de las fibras

En $E_0=\mathbb F_{q^9}$ la forma bilineal $L(ux)$ de la fuente es no degenerada, ya que multiplicar por un elemento no nulo es biyectivo. El cuerpo existe por las $q^9$ raíces distintas de $X^{q^9}-X$, cerradas bajo suma, producto e inversión no nula. Para $\dim U=5$, $W=U^\perp$ tiene dimensión cuatro y $\pi_U$ tiene rango cinco. La variable $Q=(Y,Z)$ tiene dimensión catorce. Con
$$
 H=\lfloor n^{0{,}48}\rfloor,\quad N=H^4,\quad
 M=\lceil N/(Gq^{14})\rceil
$$
se obtiene $N\sim q^{36{,}48}$ y $M\sim q^{8{,}48}=o(q^9)$. Las desigualdades $(M-1)q^{14}\le N_g\le Mq^{14}$ se conservan al tomar el piso o techo de $N/G$. En cada grupo caben al menos $M-1$ capas completas. Un resto (7) fija el grupo y determina $Q$ al dar $X$, de modo que su fibra tiene a lo sumo $M$ filas. Dos filas distintas en ella tienen $\Delta=X'-X\ne0$ y el cociente de las diferencias en $Y$ y $X$ determina la etiqueta. Se distinguen a lo sumo $Gq^{14}\sim q^{28}$ restos por etiqueta, cantidad menor que $P_0^4$ para $q$ grande porque $\sigma<1$.

Abrevio $\mathcal B_c X=(cX,\pi_U(c^q X))$. Si $m=(v,u)$, el coeficiente de $m\mathcal B_c$ es $vc+uc^q$. Una forma útil de comprobar la regla (9) es la identidad
$$
 L_2-t L_1=(m_2-tm_1)\big(Q-\mathcal B_{a_0+ta+t^2B}X\big).
 \tag{R1}
$$
Al expandir aparecen exactamente las condiciones $m_1\mathcal B_B=0$ y $m_2\mathcal B_B=m_1\mathcal B_a$. En los dos niveles iniciales $a$ tiene letra uno en el nivel y $B\ne0$ letra cero. Así $R=a/B\notin\mathbb F_q$ y $d_*=B^q(R^q-R)\ne0$. En (10) los dos últimos coeficientes iguales valen $\alpha d_*$ y el de $m_2\mathcal B_a$ vale $d_*(R\alpha+\tau)$. Sobre la gráfica de la etiqueta se obtiene (11). Si $\alpha\ne0$, restringir a $\mathcal B_B$ distingue $m_1$ de $m_2$ y $m_1\ne0$. Si $\alpha=0,\tau\ne0$, $L_1=L(d_*\tau X)$ es no nula en $X$ y $L_2$ es no nula en $Q$. Si ambos son cero, ambas traslaciones en esos niveles se anulan.

En los demás niveles $B=0,a\ne0$. Se dispone de $q^6$ grafos de aplicaciones de dos a tres coordenadas dentro de $U$, suficientes para $(q-1)q^4$ índices. La independencia de los coeficientes en $Z$ da rango dos en $Q$ aun con $\gamma=0$. En (12) los coeficientes de $m_1\mathcal B_a,m_2\mathcal B_a$ son $0,\gamma$. Resultan (R1) y el desplazamiento $L(\gamma X)$ en la gráfica. El dato de la consulta y el grupo fijan el bloque después de (5), por lo que también se decide la inactividad. Como los desplazamientos no dependen de $z$, cada fila, a semilla fija, permuta todas las posiciones.

## 2. Segundo momento y frecuencias de una consulta

### 2.1. La diagonal y los tres casos fuera de ella

La ley completa elige $\alpha,\tau$ uniformes en $U$ y $\gamma$ uniforme en $E_0$, independientemente. La principal condiciona por $\alpha\ne0$. En ambas $j$ es uniforme e independiente. La diagonal por etiqueta es exactamente $C_i/P_0$ por la permutación. Para contribuir fuera de la diagonal las dos filas necesitan el mismo resto de $i$. Fijada la semilla, $j$ da en la primera fila un punto uniforme en la tabla. Condicionar por un bloque activo y por el primer acierto mantiene la ley de la semilla y da el primer punto uniforme en esa recta. La probabilidad del acierto es $\rho/P_0$ y, dado este, los $b_0$ bloques son equiprobables. La segunda posición está en la misma recta por (R1).

En ella, $A-s$ tiene media $\mu=-1/P_0$ y varianza $V\le q$. Para un desplazamiento uniforme el producto medio es $\mu^2$ y para el desplazamiento idénticamente nulo es $\mu^2+V$. En el caso afín $L(\gamma\Delta)$ es uniforme. En el curvo pongo $w_0=d_*\Delta$, $z_0=Rw_0$. El desplazamiento es $L(\tau w_0+\alpha(z_0+t w_0))$.

* Si $w_0\notin W$, ya es uniforme en $\tau$.
* Si $w_0\in W$ y $z_0\notin W$, se obtiene la uniforme en la completa. En la principal, de las $q^5$ formas se quita una de valor cero. Queda producto medio $\mu^2-V/(q^5-1)$.
* Si ambos están en $W$, se obtiene $\mu^2+V$ en las dos leyes.

Se confirma el signo negativo en la segunda línea. Retirar solo $(\alpha,\tau)=(0,0)$ daría otra ley. Para (15) se toma el valor absoluto antes de sumar los errores. Para cada nivel, $J,V$ de la fuente fijan $a,B$ y, dada la etiqueta, a lo sumo un bloque. Se puede mayorar por todos los $J,V$ independientemente de la etiqueta porque si $w_0\in W$ desaparece el término con $t$. Esto da exactamente el mayorante $R_U$ de (14).

### 2.2. Un $U$ y una lista para todas las fibras

Para $\Delta\ne0$ los dos vectores $w_0,z_0$ son linealmente independientes sobre $\mathbb F_q$. Con $W$ uniforme de dimensión cuatro la probabilidad de contener el primero es $(q^4-1)/(q^9-1)$ y la condicional para el segundo es $(q^4-q)/(q^9-q)$. Los $O(q^{11})$ sumandos, $b_0\asymp q^{11}$ y el factor $q$ dan $\mathbf E_U R_U(\Delta)\ll q^{-9}$. Así se puede fijar $U$ con $\sum_\Delta R_U(\Delta)=O(1)$.

Para cualquier $U$, recupero $R=z_0/w_0$, $B^q=w_0/(\Delta(R^q-R))$ y $a=RB$. El Frobenius es biyectivo. La lectura de $a,B$ recupera $V,J$ por nivel y hay a lo sumo $q^8$ pares en $W^2$ por nivel. El primer término del máximo en (14) cuesta $O(q^{-2})$ y el segundo $O(q^{-4})$.

Al elegir $\mathcal X$ de tamaño $M$ sin reemplazo, la media de un producto de $M$ valores positivos distintos por índice se acota por la potencia $M$ de la media. En el máximo a suma fija, promediar dos entradas desiguales no disminuye la función simétrica elemental y reduce la suma de cuadrados. Esto también vale para los pesos exponenciales con parámetro negativo. Para una traslación de $R_U$, acotada por $B_*=C_0 q^{-2}$, la recta secante de la exponencial y Markov dan a nivel de fallo $q^{-20}$ la cota
$$
 (e-1)(M/q^9)\sum R_U+20B_*\log q=O(q^{-0{,}52}).
$$
Para el indicador de un hiperplano se obtiene el logaritmo del momento centrado $\le (M/q)t^2$ cuando $|t|\le1$. Con $t=\pm\sqrt{20q\log q/M}$ el error es a lo sumo $2\sqrt{20(M/q)\log q}$ salvo probabilidad $2q^{-20}$. La unión cubre los $q^9$ centros y menos de $q^{10}$ hiperplanos afines. En cada fibra un valor $X'$ aparece a lo sumo una vez, incluso con la última capa incompleta. La parte de media cuesta $M/P_0^2=O(q^{-5{,}52})$ dentro de (15). Esto prueba (13) con error $O(q^{-0{,}52}/P_0)$ en cada etiqueta. Sumando en $i$ y usando simetría se obtiene también $O(q^{-0{,}52})$ en norma de operador, menor que los errores admitidos en (9) de B-295.

### 2.3. Capas incompletas y lotes de tamaño desigual

Para $\alpha\ne0$, a $X$ fijo cada punto del plano recibe $q^{12}$ valores de $Q$. De hecho, en cualquier grupo la cuenta de un punto está entre $(M-1)q^{12}$ y $Mq^{12}$, lo que da error relativo $O(1/M)$ en (19). Para $\alpha=0,\tau\ne0$ en un plano curvo, la primera coordenada selecciona $M/q+O(\sqrt{(M/q)\log q})$ capas por (17). En cada una corresponden $q^{13}$ valores de $Q$ a la segunda coordenada, salvo la última que puede perderlos todos. Se paga $O(\sqrt{q\log q/M}+q/M)$ relativo. En el caso afín vale siempre el primer argumento.

Con el peso ideal $q^5/n$ por grupo y $q^{-2}$ por punto se recuperan las referencias de (18). Por ejemplo la masa de una pareja es $k(k-1)q^3/n=\rho/P_0^2$. Sustituir ese peso por $N_g/N$ cuesta $O(G^{-1}+G/N)=O(q^{-14})$ relativo. La comparación de una omisión se hace **antes** de multiplicar por los pesos. Los siguientes números son por etiqueta salvo en la última fila.

| Cantidad | Total en los planos del lote | Pérdida máxima por un bloque |
|---|---:|---:|
| Aciertos | $q(B_1+B_2)\asymp q^9$ | $q$ |
| Simples | $(q-1)B_1+(q-k+1)B_2\asymp q^9$ | $q$ |
| Múltiples | $B_1+(k-1)B_2\asymp q^8$ | $k-1$ |
| Suma de $(A-s)^2$ en los aciertos | $\asymp q^{10}$ | $O(q^2)$ |
| Pareja | $k(k-1)\asymp q^2$ | $1$ |

En la cuarta línea, un plano concurrente aporta $(k-1-s)^2+(q-1)s^2$ y uno afín $(k-1)(1-s)^2+(q-k+1)s^2$. Como todo es no negativo se pueden emplear los errores relativos de cada punto. Si $e_q=1_{q^5\nmid n}$, en la principal incluso se puede poner $O(q^{-8{,}48}+e_q q^{-8})$ para aciertos, simples y $C_{\omega,i}$, $O(q^{-8{,}48}+e_q q^{-7})$ para $H_{\omega,i}$ y $O(q^{-8{,}48}+e_q q^{-2})$ en la pareja. Basta la versión impresa de (18). En la completa el término común pasa a $O(q^{-3{,}74}\sqrt{\log q})$ fuera de $\alpha=\tau=0$.

La excepción de probabilidad $q^{-10}$ importa. En un lote con $z=0$, para una pareja de nivel inicial, cada grupo que la activa en esa semilla da el cruce en todas sus filas. Su masa es del orden de $q^2$ veces la referencia. Para todo $z\ne0$ es cero. A semilla fija la media en $j$ de cada componente no negativa es exactamente su referencia, por la permutación. En consecuencia la excepción cuesta en media de error relativo a lo sumo $2q^{-10}$ por componente. Para los simples se añade $s(1-\rho)+h=O(1/q)$ al sumar la diferencia con $1/P_0$. Queda (20) con las dos leyes. Así se resuelve la objeción del [§1 del dictamen de B-295](../lectura_matriz/informe.md), donde la activación de solo $k$ etiquetas impedía esta conclusión.

## 3. Contraste de (21) con la edición corregida de B-295

Usé la [edición corregida](../../packets/rango_producto/corregido.md) y cotejé la [inicial](../../packets/rango_producto/informe.md) con [la revisión, §§3–5](../lectura_matriz/informe.md). Los datos por etiqueta de §6.1 son $s r_p$ para el producto y $s/(s^2+\delta C_p)$ para el multiplicador del desarrollo del cuadrado. En §6.3 el denominador de (20), llamado (20R) por el revisor, es $\delta+h_*$. En B-299 las letras $H_i$ juegan el papel de $h_*$, mientras que $h=sH_i$ es la masa agregada. Las referencias a las fórmulas corregidas son coherentes.

### Proyección en la prueba inferior

Las normas cuadráticas promedian sobre filas y consultas y suman sobre todas las coordenadas de la etiqueta y del resto. El rango se toma en todas las columnas juntas. El espacio de funciones del resto por etiqueta tiene dimensión $\le Gq^{14}$. Para $r_0=v_0Gq^{14}=O(q^{35})$ se cumple
$$
 \operatorname{rank}F\le r_0,\qquad
 Cr_0/N=o(1),\qquad r_0=o(N/V_n),\qquad
 V_n=n^{0{,}0535}/(\log n)^{5/2}.
$$
Aquí $C\asymp q=o(V_n)$ porque $19\cdot0{,}0535=1{,}0165$. También $\|F\|^2=\rho s$, $\|F-b\|^2=h$ y $E D^2=\rho s+\rho v_0(v_0-1)/P_0^2=O(1)$. Por la traza de (13) la energía de cualquier proyección ortogonal de rango $r$ aplicada a $T$ es $(C+o(1))r/N$, uniformemente.

**Precisión para las líneas 278–283.** Sean $\Pi_F$ la proyección en $\operatorname{im} F$ y $\Pi$ la proyección en $\operatorname{im}F+\operatorname{im}M'$, donde $M'$ es el candidato de rango $\le m$ y norma euclídea puntual $\le1$. La primera da $|\langle T,F\rangle|\le\|\Pi_F T\|\|F\|=o(1)$. En la segunda, $\operatorname{rank}\Pi\le r_0+m$ y $\Pi(F-M')=F-M'$. Esta última igualdad sería injustificada usando solo $\Pi_F$. Es la distinción que hace B-295 en su §4, línea 182. Para $B'=T+sF$,
$$
 |\langle B',M'\rangle|
 \le E1_{D\ge2}\sqrt D\,|A-s|+s\sqrt h
 \ll \sqrt{h E D^2}+s\sqrt h=o(1).
$$
Por ello $\langle B',F-M'\rangle=s^2+o(1)$ y $\|\Pi B'\|^2\le C\delta+s^3+o(1)$, con $\delta=m/N$. Cauchy da el límite inferior de (21) al dividir primero por la raíz del denominador, separado de cero, y usar después $|\|F-M'\|-\|b-M'\||\le\sqrt h$. Este orden conserva el error uniforme cuando $C\delta$ crece.

### Matriz gaussiana común y escala del error

Para $B=F-b$, cada fila de $B_\omega$ tiene a lo sumo $q$ unos, cada columna a lo sumo $M$ y $\|B_\omega\|_{\rm op}^2\le qM\ll n^{0{,}817}$. Hay a lo sumo $nq^{19}$ consultas, incluyendo las excepcionales. En la región $\delta>n^{-0{,}058}$, $k'=m-r_0\gg n^{1{,}862}$, $d=k'/N=\delta(1+o(1))$. El presupuesto sirve para la construcción de B-295 §5.

En detalle, para $L'=UU^{\mathsf T}/k'$ con $U$ gaussiana real estándar independiente de los datos, se fija una fila $g$ de $U$. Con excepción de probabilidad $\le 2\exp(-c k' n^{-1{,}70})$ se tiene $|\|g\|^2/k'-1|\le n^{-0{,}85}$. La parte de $(1-L')B$ producida por las demás filas es normal centrada con covarianza $\|g\|^2/k'^2$ por la suma de sus productos exteriores de filas de $B_\omega$. Si $h_\omega=\|B_\omega\|_{\rm Frob}^2/N$, su traza es $h_\omega/d+O(n^{-0{,}85}P/d+P/k')=h_\omega/d+o(1)$, de orden a lo sumo $n^{0{,}427}$. La norma de operador es $O(n^{-1{,}045})$ y la traza del cuadrado $O(n^{-0{,}618})$. En estas cotas se puede usar $q\le P=n^{0{,}369}$.

Para valores propios $\lambda_i\ge0$ de una covarianza, el logaritmo del momento exponencial del cuadrado centrado es
$\sum_i(-t\lambda_i-\log(1-2t\lambda_i)/2)=O(t^2\sum_i\lambda_i^2)$
si $|t|\max\lambda_i\le1/4$. Aplicando los dos signos con $|t|$ una constante pequeña por $\min(a/\sum\lambda_i^2,1/\max\lambda_i)$ se obtiene la cola usada en la fuente. En covarianza cero no hay desviación. Para $a=n^{-0{,}1}$ el exponente es al menos de orden $n^{0{,}418}$ y para el producto con el vector fijo $b_\omega(x)$ al menos de orden $n^{0{,}845}$ por la cola normal. La contribución propia es de norma $\le n^{-0{,}85}\sqrt P$ y su producto por $1+n^{0{,}427/2}$ sigue siendo $o(1)$. La unión polinómica da una sola $L'$ para todas las filas y consultas.

La matriz $F-L'B$ tiene rango $\le m$. Con $\lambda=h_\omega/d$ el factor por consulta $a=s/(s+\lambda)$ cumple $a^2(1+\lambda)\le1$. Un ajuste escalar común de $1-o(1)$ basta para la bola unidad. Por (20) la masa simple se puede sustituir por $s$ en media absoluta, dando error
$$
 \mathbf E_\omega \big((1-a)^2s+a^2\lambda\big)+o(1)
 =\mathbf E_\omega\frac{s\lambda}{s+\lambda}+o(1)
 \le\frac{sh}{s\delta+h}+o(1).
$$
Se usa concavidad y el hecho de que $t/(1+t)$ tiene derivada en $\log t$ acotada por $1/4$ para $t>0$. Si $\delta\le n^{-0{,}058}$ basta el candidato nulo porque $\delta=o(h)$. Para $\delta>0$ el cociente de los argumentos $\delta C/s^3$ y $s\delta/h$ es $Ch/s^4=1+o(1)$, y en cero ambas cotas principales son $s$. La respuesta uniforme es $sH_i/(\delta+H_i)+o(1)$. Para $\delta/H_i\to1$ da $\sigma/2$, distinto de $\sigma/(1+\sigma)$ que resultaría de la antigua normalización.

## 4. Movimiento de una pareja en el modelo

### 4.1. Cuando dos espacios proyectados coinciden

Trabajo con $\alpha\ne0$, la misma semilla y $j\ne j'$. En cada grupo activo en ambos sitios, las posiciones tras la primera permutación son distintas. Si están en el mismo bloque no pueden ir ambas al punto común. En otro caso los bloques tienen iguales nivel y pendientes $t,t'$, con $J\ne J'$ pues dos etiquetas y $J$ fijan el bloque. En niveles desde tres la proyección de las formas sobre los coeficientes de $Z$ da espacios distintos.

Para los dos primeros niveles, sea $c=a+(t+t')B$ el cociente de la diferencia de etiquetas por $t'-t$. La letra de $c$ en el nivel vale uno. Es común a los dos bloques y $d_*=c^q-c\beta$. Supongamos iguales los espacios completos de las dos formas.

* Para $\alpha,\tau$ independientes, sus proyecciones en $Z$ constituyen la misma base ordenada. La igualdad de espacios identifica las formas una por una. En la parte de $Y$ se leen $\beta$ y $d_1=d_*/B$, que determinan $B$.
* Para $\tau=l\alpha$, proyectando en $Q$ se tiene la base $(-\alpha\beta,\alpha),(\alpha d_1,0)$. Entonces $d'_1=A_1d_1$ y $\beta'-\beta=A_2d_1$ con $A_1\in\mathbb F_q^*, A_2\in\mathbb F_q$. Por $B'd'_1=c^q-c\beta'$ se obtiene $A_1 B'=B-A_2c$. La letra del nivel da $A_2=0$. En particular $m'_1=m_1$. Como este espacio común de dimensión dos se inyectaría al proyectarlo en $Q$, también $L'_1=L_1$. Pero sobre la gráfica de $i(t)$ el coeficiente de su diferencia es
$$
     \alpha d_*(A_1-1)c/B,
$$
pues $R'=A_1 c/B-(t+t')$. Se fuerza $A_1=1$.

En ambos casos se llegaría a $B'=B$, contra la inyección de $J$. Se necesita reponer $X$ en el segundo caso. El control de §7 da ejemplos en que la proyección en $Q$ pierde una o dos dimensiones del sistema conjunto.

Hay así al menos tres ecuaciones independientes. Si ya hay tres en $Q$, por cada $X$ se obtienen a lo sumo $q^{11}$ soluciones. Si hay dos, queda en $X$ al menos una ecuación afín no trivial, o el sistema es incompatible. El hiperplano contiene $O(M/q)$ elementos de la lista por (17), cada uno con a lo sumo $q^{12}$ soluciones. El numerador cuesta $O(Mq^{11})$ por grupo, frente a al menos $(M-1)q^{12}$ filas del primer acierto en cada grupo inicialmente activo. Esto da (22) para cualquier permutación inicial **común al grupo**, independiente de $X,Q$. Se requiere que haya aciertos en el denominador, automático en (5).

### 4.2. Biyecciones de (23) y total de coincidencias

Para una pareja, los índices activos de un lote de tamaño $m$ son un subconjunto uniforme de $k(k-1)$ índices si la biyección es uniforme. Contener $h$ índices distintos prescritos cuesta $\le (k(k-1)/m)^h=O_h(q^{-12h})$. En dos lotes distintos, seis grupos requieren seis índices por lote. Hay $O(q^{52})$ elecciones de pareja y posiciones, luego la unión cuesta $O(q^{52}G^6 q^{-144})=O(q^{-8})$. En un mismo lote se paga solo por la diferencia no nula $d'$ de los índices. Diez aristas dirigidas $z\mapsto z+d'$ con extremos activos tienen cuatro disjuntas, ya que cada selección retira a lo sumo tres aristas, incluida ella misma. Si $2d'=0$ se conservan las dos orientaciones en la cuenta y la cota sigue valiendo. Se obtiene $O(q^{33} m^4 q^{-96})=O(q^{-7})$. La elección simultánea es posible. Bastan nueve grupos, frente a $\asymp q^2$ al inicio. Para otra semilla se acota la intersección por el primer acierto, y para la misma se gana además (22) por grupo. Esto da (23).

La afirmación es puntual en la **segunda posición común**. Para una misma semilla cada fila con acierto inicial tiene exactamente $\lambda-1$ posiciones distintas adicionales con el mismo cruce. Por doble conteo,
$$
 \sum_{j'\ne j}\frac{|S_e(j,\eta)\cap S_e(j',\eta)|}{|S_e(j,\eta)|}
       =\lambda-1.
$$
Así, (23) incluso obliga a que haya al menos del orden de $q^8$ destinos con alguna coincidencia. El detector no permitiría elegir un destino por fila. En el anexo A doy ejemplos de igualdad en orden y delimito lo que falla para la ley completa.

## 5. Frecuencias y movimiento en los enteros

Vuelvo a $I=[1,n]\cap\mathbb Z$ con una clase en cada primo de $(n^u,n^v]$, $u=0{,}368$, $v=0{,}369$, $P=n^v$. Escribo $X_p$ para su indicadora en todos los enteros y $D=\sum X_p$. Las medias $E$ sin subíndices se dividen por $n$. Se tiene $s=\sum 1/p=\log(v/u)+O(1/\log n)$. Bastan las cotas elementales $\pi(x)\ll x/\log x$ y $\sum_{p\le x}(\log p)/p=\log x+O(1)$ por sumación parcial. Para la primera se mayoran las sumas de $\log p$ en intervalos diádicos por el logaritmo de un binomial central, con a lo sumo un extremo adicional. Para la segunda se desarrolla $\log(\lfloor x\rfloor!)$ por divisibilidad. Los redondeos en primos cuestan $O(x)$ por la primera cota y las potencias superiores cuestan $O(x\sum_{j\ge2}\log(j)/(j(j-1)))$.

Aquí $H=\lfloor n^{0{,}48}\rfloor$, $Y=\lfloor n^{0{,}46}\rfloor$, $N=H^4$. Las filas recorren $[0,H)^4\cap\mathbb Z^4$, $j$ es uniforme entre $1-4HY$ y $n+4HY$, y cada coordenada de $y$ es diferencia de dos uniformes de $[0,Y)\cap\mathbb Z$. Los sorteos son independientes y $t=j+x\cdot y$. El factor al recorrer $I$ para cada fila y $y$ es $c_n=n/(n+8HY)$.

### 5.1. Todos los módulos a la vez

Para (24) se excluyen el cero, $\|y\|_\infty<Y/\log n$ y $g=\gcd(y_1,\ldots,y_4)>\log n$. El coste es $O((\log n)^{-3})$ por la cota puntual $1/Y$ y la suma de $(3/d)^4$ para $\log n<d\le Y$. Si hay un vector ortogonal no nulo de norma máxima $\le T_*=Y^{1/3}/\log n$, lo hay primitivo. Para uno primitivo de norma máxima $a$, reservar una coordenada de coeficiente $\pm a$ deja $a^2$ soluciones en clases de las otras tres, por sobreyectividad de la combinación módulo $a$, también para $a=1$. La probabilidad es $\le a^2(3/a)^3/Y$. Al sumar sobre $O(a^3)$ vectores por norma sale $O(T_*^3/Y)$.

Fuera de las excepciones el vector $y_*=y/g$ es primitivo de norma euclídea entre $Y/(\log n)^2$ y $2Y$. El retículo de su núcleo entero tiene covolumen $\|y_*\|_2$ en dimensión tres. En efecto una base del núcleo se completa a una base unimodular añadiendo un vector de producto uno con $y_*$, de altura $1/\|y_*\|_2$. La celda de Voronói contiene la bola de radio $T_*/2$. Por convexidad, para cada punto en la celda de distancia $r$ al origen contiene el cono de altura $r$ sobre el disco perpendicular de ese radio $T_*/2$. El volumen acota $r\ll Y/T_*^2$.

Para $m=p$ o $pp'$ de la banda con $p\ne p'$, $g$ es invertible módulo $m$. El retículo de la congruencia tiene índice $m$ por primitividad. Los hiperplanos admisibles distan $m/\|y_*\|_2$ y cada uno contiene una traslación del núcleo anterior. Por tanto el radio en cuatro dimensiones es $O(m(\log n)^2/Y+Y/T_*^2)$. Al dividir por $H$ se obtiene $O((n^{-0{,}202}+n^{0{,}46/3-0{,}48})(\log n)^2)$. Comparar los volúmenes de la caja ensanchada y contraída con las celdas de volumen $m$ prueba (24) para todos los restos y $j$ sin otra unión. El recuento no incluye $1_I$. Se puede insertarlo simultáneamente en el interior con margen $4HY$.

### 5.2. Normalización y cola en (25)

El recuento de clases simples usa $E_x X_p=s_{\omega,p}+H_{\omega,p}/p$, con el exterior incluido en $H_{\omega,p}$. Su contribución media sumada es $O(HY/n+P/n)$ por las dos piezas exteriores. Dentro de $I$ se usa $\sum_p H_p/p\le2w$. En las consultas malas basta $1+s$ para la suma de errores absolutos de simples. Así $w\to0$ da la primera comparación del §7.2. Para (25) se necesitan además $H_p C_p-s^2\to0$ en medida de pesos $1/p$, con $H_p=p E X_p1_{D\ge2}$, $C_p=p E X_p(A-s)^2$ y $A=(D-1)1_{D\le3\sqrt P}$.

Por el resto chino $pE X_p(D-1)=s+O(n^{-u}+P^2/n)$ uniformemente. En la parte recortada de esa fila sean $J$ sus sitios, $m_r$ las cuentas de los demás primos y $L_p=\sum m_r$. Como dos sitios no comparten tres primos, $L_p^2/P\le\sum m_r^2\le L_p+|J|^2\le L_p+L_p^2/(4P)$. Así $L_p\le4P/3$. Sustituir $D-1$ por $A$ cuesta $O(P^2/n)$. Se deduce
$$
 p E X_p A=s+o(1),\qquad p E X_p A^2=C_p+s^2+o(1).
$$
Cauchy da $H_p C_p\ge s^2(1-H_p)+o(1)$, suficiente cuando $H_p\le1/2$. En otro caso $A^2\ge A$ da $C_p\ge s-s^2+o(1)$. Ambos denominadores son positivos para $n$ grande y $1/H_p\ll C_p$.

Sea $E_p$ la media uniforme en los sitios múltiples de esa fila y $Z_p=H_p A$. Sus dos momentos son $s+o(1)$ y $H_p(C_p+s^2+o(1))$. Como $H_p\to0$ en medida recíproca, las hipótesis de (25) dan $E_p|Z_p-s|^2\to0$ y $1/C_p\to0$ en esa medida. Para $B_{\omega,p}=(p/s)E_x1_I X_p(D-1)$ se tiene $B_{\omega,p}=1+o(1)$ uniformemente en el interior con $y$ bueno por (24), y $\mathbf E_\omega B_{\omega,p}=1+o(1)$ uniformemente por el recorrido de $j$. Por no negatividad la media de $|B_{\omega,p}-1|$ es $o(1)$, usando $B_{\omega,p}-1+2(1-B_{\omega,p})_+$.

Por la desigualdad triangular antes de la media en $x$, el coste de cambiar $B_{\omega,p}$ por $H^I_{\omega,p}/H_p$ es a lo sumo $c_n E_p|1-Z_p/s|+O(P^2/n)$. Cambiar este último por $C_{\omega,p}/C_p$ cuesta a lo sumo
$$
 c_n E_p\left|\frac{Z_p^2}{H_p C_p}-1\right|+O(1/C_p).
$$
El término adicional usa $pE X_p A=O(1)$ al reponer el centrado. Los errores tienden a cero en medida por Cauchy. Se suman porque las medias de las diferencias absolutas están acotadas por las sumas de medias de cocientes no negativos, uniformemente acotadas. Esto no exige un momento uniformemente integrable de $Z_p$ al variar $p$.

Finalmente $\mathbf E_\omega(H_{\omega,p}-H^I_{\omega,p})\ll (HY+P)/n$ y el coste relativo total es $O(n^{-0{,}06}C)$. Rehice la aplicación de [B-253, (1)](../../packets/copias_filas/informe.md), con sus [precisiones](../../packets/copias_filas/alcance.md). En cada intervalo diádico $(Q,2Q]$ hacia abajo, $Q\ge n^u/2$, se tiene $n<Q^3$ y $K_Q=\lceil n/Q^2\rceil\ge3\sqrt P$ eventualmente, ya que $1-2v>v/2$. Para $k_Q\ll Q/\log n$ primos y grado local $d$, se acota
$$
 \sum_{t\in I}d(d-1)\min((d-2)_+,2K_Q)\le24k_Q^2\sqrt{k_Q K_Q}.
$$
No se requiere $k_Q\le K_Q^2$. En esa prueba se retiene una copia por pareja tras agrupar los factores no verticales del máximo común divisor y los índices de las marcas pasan a $t-j$ en la notación de B-253. Desde $d=4$ basta multiplicar el sumando por $8/3$ para dominar $d^2\min(d,3\sqrt P)$, y por debajo basta $27$. Tras dividir por $n$ sale $O(1+(Q/P)^{3/2} V_n)$. La raíz cúbica de la función en $d$ es subaditiva por tener cociente por $d$ decreciente. Como en [B-292, §5](../../packets/entropia_p/informe.md), el triángulo en norma tres y la suma geométrica dan
$$
 E D^2\min(D,3\sqrt P)\ll (\log n+V_n^{1/3})^3\ll V_n.
 \tag{R2}
$$
Esto domina $C$ salvo factor constante. El coste del exterior es $o(1)$ por $0{,}0535<0{,}06$, como requiere (25).

### 5.3. Cuántos pasos coinciden en (26)

A semilla $y$ fija, si una fila da ambos aciertos en $j$, vuelve a darlos en $j'$ **si y solo si** $pp'\mid j'-j$. Es una equivalencia en todos los enteros. Dentro de $[1+4HY,n-4HY]$ hay $n/(pp')+O(1+HY/(pp'))$ posiciones de esa clase, incluido el origen cuando pertenece a ese interior. La cuenta es uniforme y tiende a infinito. En el interior de la fuente con el margen adicional $P^2$ por arriba siempre cabe $j+pp'$. Para $y$ bueno (24) asegura $(1+o(1))N/(pp')$ filas iniciales. La coincidencia total de la pareja en ese paso no requiere (25).

## 6. Del control de traslaciones a los caminos de (30)

### 6.1. El máximo de (27)

Para una marca $f$ soportada en $I$, fijada antes de la consulta, basta probar ambas cotas y sumar después en las parejas. Si $y\ne0$, pongo $A_*=\|y\|_\infty$, $m_*=A_*/g$. Para obtener un valor de $x\cdot y$, se divide por $g$ si es posible y se reserva una coordenada de módulo $m_*$. La congruencia en las otras tres tiene $m_*^2$ soluciones en clases de coste $\le(2/m_*)^3$ cada una porque $m_*\le Y\le H$. La reservada cuesta $1/H$. Así la masa de cada valor es $\le 8/(H m_*)$. Para un radio $R$ se puede mayorar simultáneamente por esa cota puntual multiplicada por la suma de $|f|$ a distancia $\le 4H A_*+R$ de $j$. El coste tras la media en $j$ es
$$
 O\left(\frac{H A_*+R}{H m_*} E|f|\right).
$$
Para $g,m_*$ fijos hay $O(m_*^3)$ vectores, cada uno de probabilidad $\le Y^{-4}$. Por tanto $\mathbf E_y(1_{y\ne0}/m_*)\ll Y^{-4}\sum_{g\le Y}(Y/g)^3\ll1/Y$. La primera línea con $R=HY$ se sigue de $A_*\le Y$ y del coste en $y=0$, a lo sumo $Y^{-4}(1+2HY)E|f|=O(E|f|)$.

Para $g\mid d$ se eligen representantes entre cero y $m_*-1$ en la congruencia anterior y se despeja la coordenada reservada. Se obtiene $z\cdot y=d$ con $\|z\|_\infty\le L_*=\lceil R/A_*+3m_*\rceil$. Si $L_*\le H$, todas las diferencias simétricas de la caja con las trasladadas están en una sola frontera de $O(H^3 L_*)$ puntos. Esto sigue siendo cierto para $2L_*\ge H$ interpretando la caja interior como vacía. La media en $j$ para cada punto de dicha frontera es $\le E|f|$ al prolongar por cero. Si $L_*>H$, como $Y=o(H)$ se tiene $R\gg H A_*$ y basta el coste $O(R/(H m_*)) E|f|$ del argumento anterior, también para el término sin desplazar. Se suma usando $1/A_*\le1/m_*$ y $m_*\le Y$. Para $y=0$ solo se admite $d=0$ en esta segunda línea. La restricción $g\mid d$ evita, entre otros, el caso de una marca de paridad con las cuatro coordenadas pares.

En (28), para $f_e=1_I X_p X_{p'}1_{D\le T}$ se tiene
$$
 \sum_e E f_e= E\binom D2 1_{D\le T}\le Tw/2.
$$
Para $j$ de margen $5HY$ se aplica (26) a cada uno de los destinos $t+bpp'$ con $|bpp'|\le HY$. Un máximo por pareja, multiplicado por el tamaño permitido $J_*$ de la lista, domina todas las selecciones. Su suma tiene esperanza $O(J_*Tw)$. Si esto tiende a cero, Markov y (24) dan salvo $o(1)$ de consultas y peso recíproco $o(1)$ de parejas la cota $o(1)$ para la fracción de sus filas malas. Incluso la excepción en parejas se puede tomar común a todas las listas usando $J_*\max M_{\omega,e}$ antes de elegirlas. La excepción en filas puede variar con la lista. Dos destinos distintos de la misma fila para una pareja no pueden compartir otro primo porque $n^{3u}>n$. Si se quiere aplicar esto también al origen se cuenta $b=0$.

### 6.2. Columnas y estados de (29)

Se usan todos los estados $(t,e)$ de los enteros, con $e$ pareja no ordenada que acierta en $t$. El peso inicial de **cada** pareja es $w_\omega(t)=N^{-1}\#\{x:j+x\cdot y=t\}$. Su masa total en una consulta buena interior es
$$
 Z_\omega=\sum_{p<p'}\frac{1+O(n^{-0{,}202}\log^2 n)}{pp'}
           =s^2/2+o(1),
$$
porque $\sum 1/p^2=o(1)$. Esta cantidad está separada de cero.

En cada columna $(u,f)$ una matriz doblemente estocástica de desplazamiento $\le R$ da una combinación convexa de $w_\omega(u-d)$, $|d|\le R$. Al restar $w_\omega(u)$ también se puede tomar la combinación de las diferencias. Para $1_{\{u\}}$ en (27) se tiene $M_\omega(d)=w_\omega(u-d)$ y $E1_{\{u\}}=1/n$ si $u\in I$. Por tanto el máximo por columna tiene la esperanza exigida en (29) y se puede sumar contra cualquier $|a(u,f)|$ fijado de antemano y soportado sobre $I$. En la segunda línea los desplazamientos efectivos del producto deben ser divisibles por $g$. El máximo se toma incluso dentro de la suma por estado. No se controla por esta prueba una marca que elija sus estados después de ver la consulta.

Trasladar por $bpp'$ en cada progresión completa, con un $b$ por pareja, es biyectivo. Usar solo los estados del intervalo podría romper esta propiedad. El cambio de pareja uniforme entre las disjuntas tiene $\binom{D-2}2$ salidas e igual número de preimágenes por pareja en grado $D\ge4$. En los grados dos y tres se usa la identidad. Toda composición finita conserva las sumas por filas y por columnas, también en el conjunto numerable por no negatividad. La cota por prefijo admite $L_0=\lfloor HY/P^2\rfloor\sim n^{0{,}202}$ pasos de tamaño $pp'$. En el margen $5HY$ los caminos permanecen en $I$.

Para $a(t,e)=1_I(t)1_{D(t)\le T}$ se tiene $\|a\|_1\le Tw/2$. La primera línea de (29) da un único mayorante de esperanza $O(Tw)$ para todos los prefijos admisibles. Bajo $w\to0$, $T\to\infty$ y $Tw\to0$, salvo $o(1)$ de consultas dicho mayorante es $o(1)$. Tras dividir por $Z_\omega$ la esperanza de la fracción de tiempos malos es $o(1)$ para toda dinámica admisible, incluso elegida después de la consulta. Así se puede aplicar Markov sobre las trayectorias para cada dinámica. No se paga la longitud ni se concluye la ausencia total de tiempos malos. Con pasos positivos las posiciones son distintas y dos consecutivas comparten exactamente la pareja transportada.

### 6.3. Recuento de secuencias

Fijada una consulta buena de las anteriores se eligen $L=\lceil\log n\rceil$ multiplicadores **distintos**, enteros entre uno y $n^{0{,}1}$ en cualquier orden, comunes a los caminos. La suma de los tamaños de paso está acotada por $Ln^{0{,}1+2v}=o(HY)$, por lo que todos los prefijos entran en la primera línea de (29). Se sortea el estado inicial con masa $w_\omega(t_0)/Z_\omega$ por pareja. Para toda elección de la lista la probabilidad de tener menos de $L/2$ tiempos altos entre los $L-1$ interiores es $o(1)$. Esto usa que un fracaso exige al menos $L/2-1$ tiempos malos. Salvo probabilidad $o(1)$ en el estado inicial, la probabilidad condicional de éxito es $\ge1/2$. Esta excepción puede depender de la lista.

Para $T\ge4$ entero, cuando $D>T$ hay al menos $\binom{T-1}2\ge T^2/8$ opciones. No se sortea otra pareja en el último sitio. Cada secuencia exitosa tiene probabilidad condicional $\le(8/T^2)^{L/2}$. Se obtiene para algún desplazamiento $d$ un número de secuencias
$$
 \mathcal R_{t_0,e_0,\boldsymbol b}(d,T)
 \ge \frac{(T/\sqrt8)^L}{2n}\ge (T/16)^L,
$$
pues hay a lo sumo $n$ desplazamientos posibles y $(2n)^{1/L}\le2e<16/\sqrt8$. En un sumando $b_i p_i p'_i$, los dos factores primos mayores que $n^u$ son distintos y determinan la pareja. El cociente recupera $b_i$ y con él el índice. Por tanto tampoco coinciden los multiconjuntos de sumandos de dos secuencias distintas. Puede haber pasos con la misma pareja en tiempos sucesivos de grado bajo.

El criterio del final de §7.6 mantiene una fracción positiva de consultas y de estados iniciales, con elección de multiplicadores entre ambas etapas. Si consiguiera el máximo $C_*^L$ para todo $d$ allí, (30) lo contradiría en toda sucesión $w\to0$, aun contando solo las trayectorias con al menos $L/2$ tiempos interiores por encima de un umbral fijo $T_0$. Se toma $T>T_0$ tendiendo a infinito con $Tw\to0$. Esto daría un $\epsilon>0$ con $w\ge\epsilon$ uniformemente para $n$ grande. En el corte $c=\exp(-1-\epsilon/2)$ la banda completa está incluida porque $c<1/e<u$. La capacidad total en $(n^c,n]$ sería $\le(1+\epsilon/2+o(1))n$, contando los extremos con error $O(\pi(n))$. El exceso no disminuye al añadir clases, de modo que habría huecos y $\limsup\varepsilon_n\le c$. Sigue faltando la cota superior para las representaciones.

## 7. Fuentes y reproducción

Leí las instrucciones de agentes, el procedimiento, el estado, el obstáculo, la ficha, los relevos y las fuentes de B-299. Contrasté las versiones de B-295 y su dictamen, la prueba de B-253 y los pasajes pertinentes de su revisión y de B-292. El [modelo de ternas](../../../concentracion/ronda8/campoTernas.md) y [B-70](../../packets/armonicosp/informe.md) se usan como antecedentes, sin importar la estructura afín ni las frecuencias del ciclo. [B-275](../../packets/ondas_exactas/alcance.md) y [B-265](../../packets/cuatro_colores/alcance.md) tienen otros datos de traslación. Revisé parcialmente el diario, los intentos, los programas auxiliares y el catálogo fuera de las dependencias de esta prueba. B-294 trata un paso de consulta primo y B-298 el espectro de desplazamientos. Las fichas de opciones altas y de umbrales de llegada tampoco dan la dinámica de (29). En la actualización de `main` se añadió una ficha sobre grados múltiples constantes y formalización. No uso ninguno de estos trabajos para la deducción.

Comprobé las siete huellas de la ficha y las doce del §8 del informe. Los objetos revisados y las dependencias matemáticas principales tienen las siguientes SHA-256.

~~~text
cb322303081b68f3dc2f761a93f56712cf1e051573a254a7573a2f93a1546e70  research/packets/mezcla_planos/informe.md
b8ad3d18cb07cdaca45d8ab6f8eb58b0e91cba6116e027c343ef90bbf8932615  research/packets/mezcla_planos/verificar.py
0b80f880294edfa271ee4789d2b9e29cf5750a331f916791ea8113363a562cff  research/packets/rango_producto/informe.md
a6d5d69f5da0d25699c3b3b88bbb14c0aef4bde68e9b2e133fc2ca5d9e5a1210  research/packets/rango_producto/corregido.md
85d0a87c0a0d9c2157c8207899c0f1aad6ab96b09650cce212130c2f427a2f2f  research/packets/rango_producto/alcance.md
adaec6bedd809ef83842d762359d3019987edc09f3cc5aafd2ecb699975b51cb  research/reviews/lectura_matriz/informe.md
3299ebb97ee63c4562cd6bf0a30939b13e79bfab8905977741182c35341adec1  research/packets/copias_filas/informe.md
60331115fbe1605207be51b2d45296fedc52e1aab99e961892fb3177a2fdc334  research/reviews/lectura_copias/informe.md
bb12bf634b0bbd592351d5f340e7a928edf2c5b0a84b61e1884edf5a7b802b78  research/packets/entropia_p/informe.md
463c595ba0e2e2dcb38279c8ffddc09a8953cfde9fd7e9f2f905c29b9fc7fa10  research/reviews/lectura_mezcla/control.py
~~~

El crédito por la tabla inicial corresponde a `rango_producto`, por la idea de Frobenius y mezcla al orquestador, y por la construcción y las pruebas (1)–(30) a `mezcla_planos`. La copia coincide con la base salvo la reserva en el catálogo. Git sin remoto, Linux x86_64, Python 3.12.14 y Git 2.56.1. Al iniciar, `main` coincidía con la copia. En un cotejo al cierre era `d8c792d960f4cbdb6e0c64eac9cc78494eba554c`, versiones 112/13/230, sin cambios de las fuentes ni de los controles utilizados.

Órdenes equivalentes desde la raíz de la copia, con escritura de cachés de Python desactivada.

~~~sh
for f in research/packets/{mezcla_planos,rango_producto,armonicosp,ondas_exactas,cuatro_colores,copias_filas}/verificar.py research/reviews/{lectura_matriz,lectura_mezcla}/control.py
do
  python3 "$f"
  python3 -O "$f"
  python3 "$f" --self-test
  python3 -O "$f" --self-test
done
python3 tools/verification/packet_gate.py check --packet-dir research/packets/mezcla_planos --allow-no-receipt --strict-warnings
git diff --check
python3 tools/check_public.py
~~~

Los ocho programas dieron 0, 0, 10 y 10 con los respectivos marcadores, salida idéntica al optimizar y sin diagnósticos en stderr. Se usaron límites de ocho segundos y 2 000 000 000 bytes por ejecución. La salida positiva del autor se reprodujo con SHA-256 `1cde1c74ff40e7a35de6e3b16b8b0949e37656204daab99af633ecdc0b14f14c`. Su mutación da $-159/10$ en lugar de uno al retirar la semilla doblemente nula. Verifiqué el ejemplo de dos trayectorias hasta 38 479. Los productos $47\cdot53$, $2\cdot61\cdot67$, $3\cdot73\cdot127$ y la alternativa con últimos productos $2\cdot59\cdot101$, $3\cdot71\cdot113$ dan el mismo destino empezando en uno. Es una muestra fuera de la franja. La compuerta del paquete pasó sin errores ni avisos. El control público dio 2682 archivos, 482 módulos, 283 lemas y objetivos, 160 investigaciones y 4 reservas. El control de espacios no dio diagnósticos y se comprobaron aparte las rutas nuevas.

En una serie del [programa independiente](control.py) las ejecuciones positivas tardaron 2,248 y 2,469 segundos y el máximo de memoria residente de las cuatro fue de 30 932 KiB. Salidas positiva y negativa.

~~~text
CONTROL_OK ((625, 625, 125, 125, 125), 3130, 3125) ((30000, 6000, 1200), 20) (20, 310000) (((25, 125), 4), ((25, 625), 6), ((125, 625), 4), ((625, 625), 91)) (0, 1042, 0, 0, 707457) (80444, 19942, (-34, -20)) (13024, 13245, 180, 1197, 50, 50, 5)
VIOLATION: filas comunes 3125 != 625 con tau = 1 alpha
~~~

* Sobre $\mathbb F_5[z]/(z^3+z+1)$ uso la traza y $U$ de dimensión uno para una miniatura curva. Enumero 78 125 filas por ensayo con las mismas dos etiquetas de pendientes cero y uno. Las proyecciones en $Q$ tienen los mismos núcleos. Con $X$ se obtienen 625 o 125 filas compartidas de las 3125 iniciales. La mutación suprime el término $m_2\mathcal B_a X$ de $L_1$, con lo que los dos aciertos coinciden en las 3125 filas. Se recorren también 3130 cortes de capa y el caso $\alpha=0,\tau\ne0$.
* Para una etiqueta y sus 300 bloques curvos activos se contrastan las dos leyes en las 124 diferencias no nulas y el mayorante usando los 500 parámetros, incluidos los inactivos. Las tres ramas se presentan 30 000, 6000 y 1200 veces. El control afín es separado, con $U$ de dimensión tres, 20 planos y 310 000 elecciones de datos. No se presenta la suma de estas miniaturas como una construcción única.
* En las dimensiones originales utilizo la extensión cúbica adicional $w^3+w+z$ sin raíces en el cuerpo anterior. Cuento por sumas de rectas la imagen de cuatro ecuaciones de fibras en $\mathbb F_5^4$, primero desde las 14 coordenadas de $Q$ y luego desde las 23 de la fila. En 10 de 105 ensayos la imagen proyectada tiene tamaño 25. Al reponer $X$ se obtienen cuatro de tamaño 125 y seis de tamaño 625. Los otros 95 sistemas completos tienen tamaño de imagen 625.
* Se cotejan las normalizaciones con y sin omisión, los 80 444 grafos de cuatro aristas con diferencia común en ciclos de tamaños 4 a 16 y 19 942 correspondencias entre tamaños consecutivos del anexo A.
* Para $n=8\,000\,000$, $H=1000$, $Y=625$, $j=4\,000\,000$ y 15 primos entre 211 y 307, se mantiene $n<211^3$. La banda, los lados y la longitud tres son de ensayo. El resto chino da 13 024 sitios múltiples y exceso 13 245. Los pesos iniciales se calculan por composiciones acotadas para $y=(a,-a,a,-a)$ con $a=0,1,2,61,97$. Las seis permutaciones de $(1,2,3)$ con el cambio completo y el recorte a dos salidas dan 180 prefijos y 1197 trayectorias en total contando por separado cada consulta, lista y regla. Se verifican las masas, las envolventes por estado y la marca del anexo B. Hay 50 trayectorias con los dos grados interiores mayores que cuatro, todas con la propiedad de no reaparición del anexo C. Se observan cinco repeticiones de destino entre ellas, contando las consultas por separado, con primer salto común y dos posteriores distintos.

Estos ensayos son cálculos finitos. La revisión de (1)–(30) es de prueba escrita, sin ejecución de Lean. Las propuestas que siguen no se atribuyen al informe de autor.

## Anexo A del lector · Grupos compartidos y precisión de los exponentes

### A.1. Se pueden pedir a lo sumo tres grupos comunes en (23)

Se mantienen las biyecciones aleatorias e independientes del §6.3 del autor. Para lotes diferentes de igual tamaño basta contar la diferencia de índices. Para tamaños $G,G+1$ numero primero el pequeño. Si $x=(j+g)\bmod G$ es el índice en él, el índice simultáneo en el otro es
$$
                  x+(j'-j)-1_{x<j}\pmod{G+1}.
$$
Así basta fijar una diferencia y permitir dos opciones por índice. Cuatro grupos comunes darían cuatro índices distintos en cada lote. El coste total por unión es
$$
 O\left(q^{10+14+14}G^4 2^4 q^{-96}\right)=O(q^{-2})
$$
al contar dos lotes, una pareja y una diferencia, y exigir ocho índices activos. Solo se pagan configuraciones con índices distintos en cada lado.

Para el mismo lote fijo la diferencia no nula $d'$. Cuatro aristas dirigidas distintas de paso $d'$ forman caminos y ciclos. Con $c$ componentes y $a$ ciclos tienen $4+c-a$ vértices. La orientación y el paso fijan cada componente al elegir su longitud y un origen. El coste para esa diferencia, pareja y lote es
$$
 O\left(m^c q^{-12(4+c-a)}\right)=O(q^{2c+12a-48}).
$$
Si el orden de $d'$ es al menos cuatro, el exponente es $\le-34$, pues un ciclo tendría que usar las cuatro aristas. Se suman $O(q^{33})$ elecciones. En orden dos o tres el exponente es $\le-20$, incluso con dos ciclos de longitud dos. Hay a lo sumo tres diferencias de estos órdenes por lote, luego solo $O(q^{19})$ elecciones. La unión de todos los fallos tiende a cero. Esto da tres en vez de nueve sin cambiar las potencias de (23).

### A.2. Qué potencias se pueden alcanzar

Fijo una pareja de nivel dos, con pendientes $t,t'$. Hay $\lambda\asymp q^5$ bloques que la activan y solo $(q^5-1)/(q-1)=O(q^4)$ direcciones de curvatura. Existen dos con $B'=\lambda_0 B$, $\lambda_0\in\mathbb F_q^*\setminus\{1\}$. Para la semilla $\alpha\ne0,\ \tau=t\alpha$ se tiene $\beta'=\beta$ y $d'_1=d_1/\lambda_0$. La ecuación (R1) de la primera etiqueta tiene $m_2-tm_1=(\alpha d_1,0)$ en el primer bloque y el múltiplo $1/\lambda_0$ de esa forma en el otro. Las restricciones totales a $Q$ tienen rango dos y el sistema completo, de rango al menos tres por §4, tiene exactamente tres por esa dependencia.

En cualquier grupo se toman las dos posiciones que van a los dos centros tras la permutación inicial. El sistema es homogéneo. Al eliminar $Q$ queda un hiperplano en $X$, con $(1+o(1))M/q$ valores de la lista por (17). Aun descontando una capa quedan $\asymp M q^{11}$ filas comunes. En (5) el denominador total es $\asymp q^2 M q^{12}$. Así se alcanza al menos orden $q^{-3}$ con la misma semilla para **cualquier** elección de las biyecciones. Con semilla final $\alpha'=\tau'=0$, todo el grupo acierta en el segundo centro y se alcanza al menos orden $q^{-2}$. Son los órdenes de (23) para las buenas elecciones y el segundo permite usar la ley completa en destino.

También puede alcanzarse el orden $q^{-1}$ de (22) con (5) sin imponer la selección de (23). En el nivel dos elijo dos valores distintos $r,r'$ y los lotes con $z=0$. Para cada uno de los $k(k-1)$ pares $d,b$ que activan las pendientes dadas asigno a $C_{d,b,r}$ y $C_{d,b,r'}$ dos múltiplos distintos no nulos en una dirección propia. Hay $\asymp q^4$ direcciones, más que suficientes, y la inyección se completa en los vectores no usados. Ordeno las dos biyecciones de modo que los primeros $k(k-1)$ grupos en las posiciones de índice cero reciban esos dos bloques correspondientes, y los restantes ningún bloque activo para la pareja. Se repite en todos los grupos activos la cuenta anterior de rango tres.

Con esas mismas biyecciones, $\alpha=0$ y $\tau\ne0$ desaparece incluso la separación. En los dos bloques correspondientes $L_1=L(d_*\tau X)$ es idéntica, $m_2=(-\tau\beta,\tau)$ es común y $a'_0-a_0=tt'(B'-B)$ es anulado al componer con $m_2\mathcal B$. Así también $L_2$ es idéntica. La fracción de (22) vale **uno** aunque valgan las estimaciones de frecuencias de (18) para esta semilla con la tasa de la completa. Esto explica por qué la condición inicial $\alpha\ne0$ de §6 no se puede suprimir.

### A.3. Si la inyección antigua usara el vector cero

En los niveles uno y dos de una tabla de B-295 ya fijada podría haber un $J$ por nivel con $C_J=0$. Para conservar también esos bloques se puede usar (12) en ellos manteniendo las rectas concurrentes de (1). Sus etiquetas son afines en $t$ y $a\ne0$. Fijada la semilla, se elige para ese único $J$ del nivel un plano dentro de $U$ distinto de $\operatorname{span}(\alpha,\tau)$ si este tiene dimensión dos, o cualquier plano cuando tiene dimensión menor. La elección se fija como función de $\alpha,\tau$, sin usar $\gamma$. Así la proyección en $Z$ lo distingue de todo bloque de curvatura no nula del mismo nivel. Dos bloques con la misma pareja y el mismo $J$ serían idénticos.

En ese caso (R1) y el rango dos en $Q$ siguen siendo válidos. El desplazamiento en la recta es $L(\gamma\Delta)$, uniforme también en la principal. Esos sumandos se omiten de (14) porque no hay término de varianza. Los recuentos en los lotes no cambian. Esto permite la lectura más amplia de «la misma tabla» sin aplicar (10) donde se dividiría por cero. La prueba principal y los ejemplos de A.2 usan la elección explícita de B-299 que evita el vector cero.

## Anexo B del lector · Dos refuerzos para el intervalo

### B.1. Error de las traslaciones que respetan el máximo común divisor

En las segundas líneas de (27) y (29) se puede reemplazar $Y/H$ por $Y^{1/3}/H$. Para $y\ne0$, sea $\lambda_1$ la mínima longitud euclídea no nula en el núcleo entero de $y$. Por el recuento primitivo de §5.1,
$$
 \Pr(y\ne0,\ \lambda_1\le T)\ll T^3/Y \qquad(1\le T\le Y).
$$
Una suma diádica hasta $Y^{1/3}$ y la cota trivial por encima dan $\mathbf E(1_{y\ne0}\lambda_1^{-2})\ll Y^{-2/3}$. El argumento del cono en §5.1, ahora sin excepción y con la bola de radio $\lambda_1/2$, da radio de recubrimiento $\ll Y/\lambda_1^2$ en el núcleo. Si $g\mid d$, el hiperplano $z\cdot y=d$ contiene una traslación de ese retículo. Desde la proyección del origen se llega por tanto a un punto entero con
$$
 \|z\|_\infty\le R/A_*+O(Y/\lambda_1^2).
$$
En §6.1 se puede usar el techo de este mayorante común. El segundo término siempre es $O(Y)=o(H)$ y tiene media $O(Y^{1/3})$. Cuando el techo supera $H$ se vuelve a tener $R\gg HA_*$. El resto de (27) y la aplicación a los átomos en (29) permanecen iguales.

### B.2. Contar ramas con el recíproco del grado

Para la dinámica uniforme original, defino $a(t,e)=1_I(t)/D(t)$ sobre los estados. Se tiene exactamente
$$
 \|a\|_1=\frac1n\sum_{t\in I,\ D(t)\ge2}\binom{D(t)}2\frac1{D(t)}=w/2.
$$
Para todo $0<\eta<1$, salvo probabilidad $\le\eta+o(1)$ de consultas, la primera línea de (29) y la cota inferior de $Z_\omega$ dan, para cada lista de (30), esperanza $\le C_1 w/\eta$ de
$$
                 U=\frac1{L-1}\sum_{i=1}^{L-1}\frac1{D(t_i)}.
$$
Aquí $C_1$ depende solo de la banda. Salvo probabilidad $\le\eta$ de estados iniciales la media condicional es $\le C_1w/\eta^2$. Dado uno de estos estados, con probabilidad $\ge1/2$ se cumple $U\le 2C_1 w/\eta^2$. Si $Tw/\eta^2\to0$, esos caminos tienen una fracción $1-o(1)$ de grados interiores mayores que $T$.

El número de opciones del cambio en grado $D\ge2$ es $b(D)=\max(1,\binom{D-2}2)\ge D^2/16$. Por la desigualdad entre las medias geométrica y aritmética,
$$
             \prod_{i=1}^{L-1}b(D(t_i))^{-1}
                  \le (4U)^{2(L-1)} .
$$
En consecuencia, para algún $d$,
$$
 \mathcal R_{t_0,e_0,\boldsymbol b}(d,T)
 \ \ge\ \frac1{2\min(n,\lfloor P^2\sum_i b_i\rfloor)}
       \left(\frac{\eta^2}{8 C_1 w}\right)^{2(L-1)} .
 \tag{R3}
$$
Se puede tomar $\eta\to0$ suficientemente despacio. Para una tasa casi cuadrática en $1/w$ por tiempo, por ejemplo, se puede escoger $T=\lfloor w^{-1/2}\rfloor$, $\eta=1/\log(1/w)$ en una sucesión $w\to0$. La ley de la pareja y el orden de las elecciones siguen siendo los de la fuente.

## Anexo C del lector · Excluir primeros reencuentros breves conservando muchas representaciones

La propuesta del §8 del autor permite el siguiente avance si se restringen de forma equilibrada las opciones en cada sitio. Mantengo las clases, la banda, los multiplicadores enteros positivos distintos $\le n^{0{,}1}$ y la ley de consultas de B-299. Supongo $w\to0$. Elijo
$$
 T=\left\lfloor\min(\log n,w^{-1/2})\right\rfloor,\quad
 K=\left\lceil T^2/8\right\rceil,\quad
 r=\left\lfloor\frac{0{,}08\log n}{\log K}\right\rfloor,\qquad
 l=\left\lceil\frac{0{,}85\log n}{\log K}\right\rceil .
$$
Eventualmente $w>0$ por el recuento de parejas de la banda. Se tienen $T,K,r,l\to\infty$, $Tw\to0$ y $l\le\lceil\log n\rceil$ para $n$ grande.

**Afirmación.** Se pueden fijar opciones de cambio por sitio y pareja entrante, antes de elegir la consulta y los multiplicadores. Para una proporción $1-o(1)$ de consultas, para una proporción $1-o(1)$ de las listas ordenadas de $l$ multiplicadores distintos y salvo probabilidad $o(1)$ en el estado inicial normalizado, existe un mismo desplazamiento con al menos $n^{0{,}012-o(1)}$ secuencias distintas que usan las opciones fijadas. Cada secuencia tiene las siguientes propiedades.

1. En una fracción $1-o(1)$ de sus tiempos interiores hay grado $>T$.
2. Si $S_j$ es el conjunto de primos incidentes en $t_j$, para $0\le i<l$ se cumple
$$
                     S_{i+1}\cap\bigcup_{h\le i} S_h=e_i .
 \tag{R4}
$$
3. Ningún camino que siga las opciones fijadas y coincida con ella hasta llegar a $t_i$ por la misma historia, pero elija allí $e'_i\ne e_i$, vuelve a coincidir en posición al mismo tiempo en los siguientes $r$ pasos disponibles. La comparación se hace con los mismos multiplicadores. Basta pedir esta propiedad para los caminos con el prefijo común indicado.

### C.1. Elegir las opciones

En grado dos o tres se conserva la pareja. En grado $D\ge4$ tomo dos copias del conjunto de parejas del sitio y conecto dos parejas de copias distintas si son disjuntas. El grafo bipartito es regular de grado $h=\binom{D-2}2$. Se descompone en $h$ emparejamientos perfectos. En efecto, por conteo de aristas cada subconjunto de la primera parte tiene al menos tantos vecinos como vértices. Si un emparejamiento máximo dejase un vértice libre, el conjunto de vértices de la primera parte alcanzables desde él por caminos alternados tendría todos sus vecinos emparejados de vuelta hacia ese conjunto, sin alcanzar al vértice libre como compañero. Esto viola la desigualdad de vecinos. Se retira un emparejamiento perfecto y se repite en el grafo regular restante.

Elijo determinísticamente $\min(h,K)$ emparejamientos de esa descomposición por sitio. Se pueden usar órdenes lexicográficos de las etiquetas. Se elige uniformemente entre las opciones retenidas de cada entrada, con sumas de fila y columna uno. La regla es previa a los multiplicadores y tiene a lo sumo $K$ salidas. En grado $D>T$ hay exactamente $K$, por $\binom{T-1}2\ge T^2/8$. El paso por el producto de la pareja sigue siendo una permutación. Así todos los prefijos cumplen (29) y el margen $5HY$ basta.

### C.2. Grados y etiquetas de los sitios visitados

El control de grado bajo del §6.2 da la primera propiedad con probabilidad $1-o(1)$ para cada lista, uniformemente en consultas buenas. Para la marca $1_I(t)1_{D(t)>n^{0{,}07}}$ sobre los estados, (R2) da norma uno
$$
 O(n^{-0{,}07}V_n)
$$
porque $n^{0{,}07}<3\sqrt P$. Al sumar el mayorante de (29) para los $l+1$ tiempos, incluidos los dos extremos, se obtiene esperanza $o(1)$ aun con esa multiplicación. Por Markov se puede pedir en las mismas consultas buenas, uniformemente para cada lista, que con probabilidad $1-o(1)$ la trayectoria entera tenga grados $\le n^{0{,}07}$.

Ahora se sortea la lista uniformemente sin reemplazo, pudiendo revelar $b_i$ al comenzar su paso. Esto da la misma ley conjunta que el sorteo previo de toda la lista, pues las opciones en cada sitio se fijaron de antemano y solo se usa el prefijo ya revelado. Dada la historia hasta la elección de $e_i$, mientras los grados anteriores y el actual sean $\le n^{0{,}07}$ hay a lo sumo $(i+1)n^{0{,}07}$ etiquetas antiguas ajenas a $e_i$. Para cada una, el acierto en $t_i+b_i p_i p'_i$ exige una clase concreta de $b_i$ módulo ese primo, que es mayor que $n^{0{,}1}$. Queda a lo sumo una elección entre $\lfloor n^{0{,}1}\rfloor-i$ valores. El coste total de violar (R4) antes de superar el tope de grado es $O(l^2 n^{-0{,}03})=o(1)$. Las etiquetas de $e_i$ sí llegan por (26). No se condiciona la ley del próximo multiplicador por el éxito de los tiempos futuros.

### C.3. La primera coincidencia impone divisibilidad

Considérese la primera divergencia en la elección $e_i$, $1\le i<l$, y un primer regreso a la misma posición en $t_{j+1}$, con $j+1-i\le r$. En un solo paso es imposible, porque dos parejas distintas tienen productos distintos. Por tanto $j>i$, $t'_j\ne t_j$ y
$$
             b_j\mid(t'_j-t_j),\qquad 0<|t'_j-t_j|\le n .
 \tag{R5}
$$
Al revelar el camino muestreado y los multiplicadores **hasta antes de sortear $b_j$**, ya se conocen todas las posiciones alternativas $t'_j$ de los caminos retenidos que se separaron en $i$. Son como máximo $K^{j-i}\le n^{0{,}08}$. Para aplicar (R5) no se paga un factor por las elecciones de la última pareja alternativa.

Para $m\le n$ entero positivo el número de divisores es $O_\epsilon(n^\epsilon)$ para todo $\epsilon>0$. En la factorización, para $p\ge2^{1/\epsilon}$ se tiene $a+1\le 2^a\le p^{\epsilon a}$ y los restantes primos cuestan una constante usando el máximo de $(a+1)p^{-\epsilon a}$. Con $\epsilon=0{,}01$, la unión en $i,j$ cuesta
$$
 O\left(\frac{l^2 n^{0{,}08+0{,}01}}{\lfloor n^{0{,}1}\rfloor-l}\right)=o(1).
$$
Esto excluye los regresos breves al camino muestreado, para todas sus alternativas retenidas a la vez. No se ha sumado sobre todas las historias posibles del camino muestreado.

### C.4. Conservar muchas secuencias

Fijada una consulta buena, los fallos anteriores tienen probabilidad conjunta $o(1)$ en lista, estado inicial y camino. Dos aplicaciones de Markov dejan una proporción $1-o(1)$ de listas, y para cada una salvo probabilidad $o(1)$ de estados iniciales la probabilidad condicional de éxito es $\ge1/2$. La primera propiedad puede expresarse con una tolerancia determinista que tienda a cero tomando una raíz del mayorante de la fracción esperada de tiempos malos. Cada secuencia exitosa tiene probabilidad a lo sumo $K^{-(1-o(1))(l-1)}$. Hay entonces al menos
$$
 \tfrac12 K^{(1-o(1))(l-1)}\ge n^{0{,}85-o(1)}
$$
secuencias, y a lo sumo $l n^{0{,}1} P^2\le n^{0{,}838+o(1)}$ desplazamientos. Esto prueba la afirmación por el principio del palomar. La misma supresión de reencuentros breves y de etiquetas antiguas funciona a longitud $\lceil\log n\rceil$ para casi todas las listas, conservando el recuento inferior de (30) con este $T$.

### C.5. Versión uniforme en los estados del intervalo, sin sorteo de consulta

Si se renuncia a escoger los multiplicadores después de ver la consulta, hay una variante más simple que amplía el rango. Elíjase uniformemente un estado $(t,e)$ entre todas las parejas no ordenadas que aciertan en $I$, independientemente de la lista. Su número es
$$
 M_I=\sum_{t\in I}\binom{D(t)}2=(s^2/2+o(1))n
$$
por el resto chino. Para constantes fijas $0{,}07<\xi<1-2v$, $0<\zeta<\xi$ y $\epsilon>0$, se permiten multiplicadores distintos hasta $n^\xi$, con
$$
 r=\left\lfloor\frac{\zeta\log n}{\log K}\right\rfloor,\qquad
 l=\left\lceil\frac{(2v+\xi+\epsilon)\log n}{\log K}\right\rceil .
$$
Para una proporción $1-o(1)$ de listas, salvo $o(n)$ estados iniciales, se puede exigir la conclusión de este anexo con $n^{\epsilon-o(1)}$ secuencias para algún $d$. La elección de $d$ puede depender de la lista y del estado.

En efecto, la masa inicial es a lo sumo $1/M_I$ por estado y todos los productos de matrices doblemente estocásticas conservan ese tope por las columnas. La probabilidad de salir del intervalo es $o(1)$ porque solo los orígenes en sus últimos $R=\lceil l n^\xi P^2\rceil=o(n)$ enteros podrían hacerlo. Allí hay $O(R+P^2)$ estados por la cuenta de parejas incluyendo los redondeos. En el interior de $I$ la probabilidad por tiempo de grado $\le T$ se acota por $nTw/(2M_I)$. La de grado $>n^{0{,}07}$ cuesta $O(n^{-0{,}07}V_n)$ por tiempo por (R2). Se prueban las dos exclusiones de C.2 y C.3 con costes $O(l^2 n^{0{,}07-\xi})$ y $O(l^2 n^{(\zeta-\xi)/2})$ respectivamente, usando en la cota de divisores el exponente $(\xi-\zeta)/2$. Para el regreso se toma la historia desde un origen anterior a los últimos $R$ enteros, así todas las alternativas siguen dentro de $I$. Como $\xi<1-2v<u$, se conserva también la recuperación de los índices por factorización. La división final se hace por a lo sumo $n^{2v+\xi+o(1)}$ desplazamientos, como en C.4.

Por ejemplo, $\xi=0{,}25$, $\zeta=0{,}24$ y $\epsilon=0{,}012$ dan $l=\lceil\log n/\log K\rceil$ y excluyen reencuentros en los primeros $\lfloor0{,}24\log n/\log K\rfloor$ pasos tras una bifurcación. Esta versión no usa la envolvente para elecciones posteriores a la consulta de (29).

**Límite y siguiente ensayo.** El recorte es una restricción de las transiciones originales. En particular la tercera propiedad se exige frente a otras ramas retenidas. La selección de la lista en este anexo tiene una excepción de densidad decreciente. Para deducir una contradicción bastaría, por ejemplo, acotar por $n^{0{,}01}$ las multiplicidades con (R4) y la tercera propiedad en una proporción positiva de consultas, listas y estados iniciales en ese orden. El primer paso pendiente es controlar los primeros regresos entre $r+1$ y $l$ en el grafo recortado. En (R5) ya no basta sumar por todas las posiciones alternativas cuando $K^{j-i}$ supera el número de multiplicadores. Conviene conservar también la restricción de que el cociente de (R5) sea la diferencia de dos productos de parejas **incidentes en los dos sitios previos**. La cota suficiente, en ese rango de longitudes y con las mismas clases, sigue abierta.
