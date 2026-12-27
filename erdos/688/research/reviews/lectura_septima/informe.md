# B-336 · Revisión de la condición de una séptima parte

**Dictamen favorable como prueba escrita de (1)–(19)** con una precisión sobre el extremo inferior en la descripción finita de parejas del §4.1. Allí doy un ejemplo donde importa y pruebo que su efecto tiende a cero. La implicación central conserva margen incluso al bajar el corte a $0{,}35999$. Su premisa, $f(2/3)\ge1/7$, sigue abierta. La cota general del #688 permanece en $1/e$.

El apéndice A contiene una propuesta adicional de este lector, pendiente de otra revisión. Para la regla (11) obtengo el óptimo entre **todos los órdenes** cerca del umbral. El dato crítico en $2/3$ quedaría entre $0{,}14200757$ y $0{,}14200759$. También calculo el umbral relativo permitiendo elegir una franja. El apéndice B da un ensayo para la hipótesis auxiliar mediante ciclos de hasta ocho saltos. El dictamen sobre el trabajo del autor es independiente de ambos apéndices.

Revisión matemática de Codex, agente `lectura_septima`, lote 229 del 27 de diciembre de 2026 UTC. Leí íntegros el [informe de autor](../../packets/umbral_filas/informe.md) y su [control](../../packets/umbral_filas/verificar.py), del orquestador de Codex en `umbral_filas`, lote 227. Los SHA-256 respectivos son

~~~text
acfedb44d9558369af6b5dbe625607e4b51ab238c137ab8a00a5c37f6ce8f756
9b32d61182e53175648eddafa9f5519bf52704c7b187b46a3a6fd787876e2692
~~~

Mi primer ensayo fue buscar una pérdida de uniformidad en la longitud real de las filas y un orden que cobrase dos veces una pareja al activar primos altos. El criterio de parada era reconstruir todas las implicaciones o aislar el primer fallo y determinar las conclusiones que sobrevivieran. Para distinguir las conclusiones probé el borde de una fila, la retirada del coste alto en (16), una tabla con las longitudes verdaderas y dos sistemas de átomos en que se pueden optimizar todos los órdenes.

## 1. Del intervalo auxiliar al supremo estricto

### 1.1. Entradas y cuantificadores

Para $n>1$ hay una clase por cada primo $n^c<p\le n$, con todas las elecciones enteras permitidas. En $I=[1,n]\cap\mathbb Z$ escribo $D$ para el número de aciertos, $W=\sum_I(D-1)_+$ y $h$ para el número de huecos. En un entero auxiliar $M$, $f_M(a)$ es el mínimo de la fracción de $[1,M]$ ocupada por una clase de cada primo de $(M^a,M]$. Se toma $f(a)=\liminf_M f_M(a)$ y se prolonga por $f_M(1)=f(1)=0$. Un dato $f(a)\ge d$ da, para cada $\epsilon>0$, un solo $M_0$ válido para **todo** $M\ge M_0$ y **todas** las clases. El mínimo finito existe.

Rehice (3). La divisibilidad de $\binom{2m}m$ por los primos de $(m,2m]$ y la cota $4^m$ dan $\sum_{p\le x}\log p\ll x$ sumando en potencias de dos hasta la siguiente de $x$. Separar en $\sqrt x$ da $\pi(x)\ll x/\log x$. En la factorización de $\lfloor x\rfloor!$ se pierde $O(x)$ al quitar los pisos de la primera potencia, y a lo sumo $x\sum_{j\ge2}\log(j)/(j(j-1))=O(x)$ al retirar las demás. Comparar la suma de logaritmos con su integral da $A(x)=\sum_{p\le x}\log(p)/p=\log x+O(1)$. Si $2\le X\le Y$, la contribución del resto de $A$ al sumar contra $1/\log t$ es $O(1/\log X)$ por los dos extremos y la variación total. El principal es $\log(\log Y/\log X)$. En el logaritmo del producto complementario el error adicional es $O(\sum_{j>X}j^{-2})=O(1/X)$. Con $X\ge n^\alpha$ para $\alpha>0$ fijo esto prueba las tres entradas, incluso cuando $X,Y$ se aproximan. Cada clase contribuye $n/p+O(1)$ sitios. Así, con $H_c=-1-\log c$,

$$
        h/n=1-\sum_I D/n+W/n=W/n-H_c+O_c(1/\log n)
$$

uniformemente. Para integrar una función continua del exponente $t=\log p/\log n$ con peso $1/p$, las masas de los intervalos convergen a las de $dt/t$ y la masa total está acotada. Basta aproximar por escalones.

### 1.2. La séptima parte y los dos tramos de (2)

Con primeros sitios $r_p\in[1,p]$ los puntos de la fila son $r_p+(i-1)p$, $1\le i\le M=1+\lfloor(n-r_p)/p\rfloor$. La clase $a_q$ de $q\ne p$ induce exactamente los índices $i\equiv1+(a_q-r_p)p^{-1}\pmod q$. En cualquier orden cada sitio ocupado aporta una unidad a la suma de los descuentos por cada fila que lo acierta salvo la primera. El descuento por fila cuenta la **unión** de los aciertos anteriores.

Supongamos $a=2/3$, $d=1/7$ y $f(a)\ge d$. En orden decreciente, entre $c=9/25$ y $7/16$ se tiene $M=n^{1-t}+O(1)$ con mínimo tendente a infinito y $p<M$ eventualmente. De $(M^a,M]$ solo faltan los $q\le p$. Si $u$ es la fracción cubierta por el resto de esa franja y $P$ el producto de $1-1/q$ en los que faltan, se cumple

$$
                 (1-u)P\le1-f_M(a).
$$

En efecto, el lado izquierdo es la fracción media sin cubrir tras completar las clases faltantes uniformemente e independientemente. Se puede completar incluso $q=p$ en esta prueba sobre índices. Ningún $q$ presente cambia de clase ni se transfieren las nuevas elecciones a otra fila.

Por (3), $P=\min(1,a(1-t)/t)+o(1)$ uniformemente, separado de cero. El uso del mínimo incluye el posible redondeo en $t=2/5$. Por ejemplo, con $n=57,p=5$ hay filas de 11 y de 12 sitios, $11^2<5^3<12^2$ y $5^5<57^2$. El propio primo falta en el primer tamaño y cae fuera de la franja en el segundo. La cota inferior de $u$ es $d-o(1)$ hasta $2/5$ y $1-9t/(7(1-t))-o(1)$ hasta $7/16$. El error al cambiar $M/n$ por $1/p$ cuesta en total $O(\pi(n)/n)$. Integrar los dos tramos da

$$
 B=\tfrac17\log(10/9)+\log(35/32)+\tfrac97\log(15/16),\qquad
 0.021685562321<B<0.021685562322.
$$

Obtengo $B-H_c>0.00003431478$ y $B-H_{0.35999}>0.000006536$. Para una elección en el corte más pequeño se restringe a los primos antiguos. Añadir los restantes solo aumenta $W$. De ahí $h/n\ge B-H_{0.35999}-o(1)$ para toda elección. Si hubiese cobertura en algún corte superior se extendería a este eligiendo las clases adicionales arbitrariamente. Por tanto $\varepsilon_n\le0.35999$ eventualmente, aunque el supremo finito no se alcance. Más generalmente, cualquier $B>H_c$ obtenido con esas filas da $\limsup\varepsilon_n\le\exp(-1-B)$ probando cada corte fijo entre $\exp(-1-B)$ y $c$.

Para un dato $f(2/3)\ge d>0$ basta conservar $1/e<t\le2/5$, de masa límite $\log(2e/5)>0$ por la serie de $e$. En el corte $\exp(-1-d\log(2e/5)/2)$ el margen límite en huecos es al menos $d\log(2e/5)/2$.

### 1.3. Grado de cada cruce en (4)

En un sitio de la fila de $p\le\sqrt n$ sea $B_p$ el número de aciertos de $p<q\le n/p$. La indicadora de $B_p>0$ cobra a lo sumo una unidad de $W$ en esa fila. Al contar $B_p$ entero, cada pareja aporta $n/(pq)+O(1)$ por el resto chino y la suma de los errores es $\ll_c(n/\log n)\sum_{n^c<p\le\sqrt n}1/p=O_c(n/\log n)$. Por (3) el límite normalizado es $U_c=\int_c^{1/2}\log((1-t)/t)\,dt/t$. En [B-332 §1](../../packets/reciprocidad_cruces/informe.md) también cuenta la otra orientación de las parejas bajas, de masa $\int_c^{1/2}\log(t/c)\,dt/t=C^2/2$, $C=\log(1/(2c))$. Esto da exactamente $J_c-U_c$.

En $c=9/25$ compruebo $0.098376869711<U_c<0.098376869712$, $0.22008473735<H_c/U_c<0.22008473736$ y $0.221U_c-H_c>0.0000900$. La cuota suficiente es global en los cruces con multiplicidad. Pedirla solo en toda hipotética sucesión de coberturas en el corte dado sirve para excluir esas coberturas por contradicción. El margen uniforme para elecciones con huecos requiere la hipótesis correspondiente sobre esas elecciones.

## 2. Del mínimo por longitud al óptimo de una franja

### 2.1. Uniformidad de (5) y (6)

Escribo $F_M(v)=f_M(e^{-v})$, $F(v)=\liminf_M F_M(v)$ y $L=-\log(1-F)$. Para $0\le v\le z$ se parte de un mínimo a $v$ y se completa aleatoriamente hasta $z$. Por (3),

$$
 F_M(v)\le F_M(z)
 \le 1-e^{v-z}(1-F_M(v))+o(1).
$$

La función afín de la derecha es creciente y continua, por lo que su límite inferior es su valor en $F(v)$. Tomar $v=0$ da $F(z)\le1-e^{-z}$. Resultan $0\le L(z)-L(v)\le z-v$ y la misma cota para los incrementos de $F$.

En orden decreciente, para $1/3<c<1/2$ fijo y $c<t\le1/2$, se pueden usar $p<q\le M$. Si $b=t/(1-t)$, se tiene $0<b\le1$ y $|(n/p)^b-M^b|\le1$ por el teorema del valor medio para bases al menos uno. Como $(n/p)^b=p$, apenas hay que completar a lo sumo un primo de $(M^b,M]$ con coste relativo $o(1)$ uniforme. Esto cubre $p=\sqrt n$ y $b=1$.

Sea $Z_c=\log((1-c)/c)$. En una partición fija de $[0,Z_c]$ de paso $\le\epsilon$ se tiene simultáneamente $F_M(v_j)\ge F(v_j)-\epsilon$ para todos los extremos y todo $M$ suficientemente grande. Para $v_j\le v\le v_{j+1}$ el extremo izquierdo da $F_M(v)\ge F(v)-2\epsilon$ por monotonía y (5). Como $\min M\ge\sqrt n-1$, se puede sumar con $v=g(t)=\log((1-t)/t)$ antes de enviar $\epsilon$ a cero. Usando $dt/t=-dv/(1+e^{-v})$ se obtiene (6). Se usa una cota inferior uniforme de los mínimos. Ningún paso necesita una subsucesión que alcance todos los límites inferiores.

### 2.2. Envolvente, integral y maximización de (7)–(10)

Para $c/(1-c)\le a<1$, $0\le d\le1-a$, defino $z=-\log a$, $\nu=1-d$, $\tau=z+\log\nu$, $t_0=a/(1+a)$ y $s=a/(a+\nu)$. El menor $L(v)$ admisible por (5) y $F(z)\ge d$ es $(\min(v,z)-\tau)_+$. Satisface las restricciones y la desigualdad contraria se deduce de la pendiente máxima uno a la izquierda y monotonía a la derecha. Se recupera (7). La integral de (6) sobre $[c,t_0]$ da $d\log(t_0/c)$, sobre $[t_0,s]$ se integra $1/t-\nu/(a(1-t))$ y más allá se anula. Esto da (8) incluidos $d=0$ y $d=1-a$. La minimalidad se refiere a las desigualdades del perfil.

En $c=9/25$ se verifican las cuatro filas de la tabla y, en $a=2/3$, la raíz de $B_c(a,d)=H_c$ está entre $0.14268735$ y $0.14268736$. La contribución del tramo inicial crece estrictamente y las demás nunca decrecen.

Para la comparación relativa se impone $a\in[9/16,1]$, $d=\theta z$, $0<\theta\le0.36$. Se tiene $d\le1-a$ porque $1-e^{-z}\ge ze^{-z}$. Escribo $w(z)=-\log(c(1+e^z))$, $h_0(z)=-w'(z)=1/(1+e^{-z})$. Para $K=B_c(e^{-z},\theta z)$,

$$
 K=d\,w(z)+\int_\tau^z (1-e^{\tau-v})h_0(v)\,dv .
$$

Al derivar se anula el término del extremo inferior y el del superior cancela $d\,w'$. Queda $K'=\theta w-(\nu-\theta)J$, donde

$$
 J=\frac1a\int_\tau^z\frac{dv}{1+e^v}
 =\frac1a\log\frac{a+\nu}{(1+a)\nu}
 =\int_0^d\frac{dr}{(1-r)(1+a-r)}.
$$

Aumentan el dominio y el integrando. Como $d<0.21$, se tiene $J\le0.21/(0.79(1+9/16-0.21))<0.2$. Así $K''\le-0.3\theta$ y $K'$ cambia de positivo a negativo entre $0$ y $Z_c$. Hay un único máximo interior que crece estrictamente con $\theta$ por el primer tramo de ese máximo y varía continuamente por compacidad. En los dos valores ensayados cerca de (10), $K''<-0.1$. Por tanto $\max K\le K(z_0)+5K'(z_0)^2$ en cualquier punto interior $z_0$, completando un cuadrado. Con $e^{-z_0}=0.69129063$ el control separa $0.34925079<\theta_*<0.34925081$. Para $z\in[Z_c,1]$ también se verifica $\tau'=1-\theta/(1-d)>0$. Se conserva el dominio de optimización declarado. El cociente de (4) usa todas las franjas de sus filas.

## 3. Órdenes variables y reordenación de (11)–(12)

En $c=9/25$ y $c<t\le1-c$, sea $m_p$ la masa recíproca de los anteriores presentes en $(M^a,M]$. La masa que falta es $z-m_p+o(1)$, también cuando faltan primos no admitidos en $[1,n]$ o el propio $p$. El producto complementario correspondiente vale $\exp(m_p-z)+o(1)$ porque $\sum_{j>M^a}j^{-2}=o(1)$ y $\min M\ge n^c-1$. El argumento de §1.2 da $G(m_p)=(1-\nu e^{z-m_p})_+$ como cota inferior con error uniforme $o(1)$. Cambiar los extremos a $n^{a(1-t)}$ y $n^{1-t}$ altera cada uno en a lo sumo uno. La masa de los índices admitidos afectados es $O(n^{-c})$ y $G$ es 1-Lipschitz. Esto acredita (11), incluso para órdenes dependientes de las clases, tras el mismo redondeo que en §1.

En la familia del §3.1 del autor van antes los altos $t>1/2$, que dan cero con esos extremos. Los de $c<t\le t_0$ van al final en orden decreciente y reciben $d+o(1)$, porque $a(1-t)\ge t$. En el grupo intermedio $(t_0,1/2]$ cada primo admite a los demás. Elegir un conjunto de activos y sumar en él $1-\nu e^{z-m_p}$ equivale a tomar partes positivas si se maximiza también sobre el conjunto. Poner primero los inactivos del grupo solo aumenta las contribuciones elegidas. Con masa activa $m$, y $r$ la de los activos precedentes, la masa disponible es

$$
       \log((1-t)/t_0)-m+r+o(1).
$$

Se resta toda la masa activa, **incluido** el propio primo, antes de añadir la de los anteriores. Fijado $m$, hay que minimizar la suma de $e^{-r}/(1-t)$ en masa recíproca. Sustituir cada átomo por un segmento de su longitud cuesta $O(\sum_p1/p^2)$ al integrar la exponencial. Intercambiar dos trozos iguales en inversión ahorra el producto de las diferencias entre los factores ordenados. Se puede también integrar por niveles de $(1-t)^{-1}$, pues para cada conjunto de nivel de longitud dada el peso $e^{-r}$ se minimiza en el extremo derecho. Así se ordena $t$ de menor a mayor incluso con pesos desiguales.

Para el cuantil creciente $t(r)$ la masa activa hasta $t(r)$ domina $r$ y a su vez está dominada por $\log(t(r)/t_0)+o(1)$ uniformemente por (3). Resulta $t(r)\ge t_0 e^r-o(1)$. La franja inicial $(t_0,x]$, $x=t_0e^m$, logra el límite por ambos lados. Para masas variables se pasa a una subsucesión convergente y se usa continuidad. La parte de coste es

$$
 \frac{\nu}{a}x\int_0^m\frac{e^{-r}}{1-t_0e^r}\,dr
 =\frac{\nu}{a}t_0x\int_{t_0}^x\frac{dt}{t^2(1-t)}=Y(x)
$$

porque una primitiva del último integrando es $\log(t/(1-t))-1/t$. En la construcción se puede usar la suma sin recorte como cota inferior. La cota superior ya optimizó también el conjunto activo. Esto justifica el máximo de (12) sin presuponer los signos después del cambio de orden.

Se obtiene $dY/d\log x=Y+\nu t_0/(a(1-x))$, creciente. Para $d>0$ las activas del orden decreciente en el grupo eran $(t_0,s)$ salvo bordes sin masa. Invertirlas mejora estrictamente la suma para $x=s$, por la estricta monotonía de ambos factores y la longitud positiva. Se incluye $d=1-a>0$. Para $d=0$ el máximo da cero. En $a=2/3$, $x=7/16$, el margen para $1/7$ empieza en $0.000114224719$ y el de $0.1423$ es positivo.

## 4. Certificado lineal para todos los órdenes

### 4.1. El extremo inferior y el paso al continuo

Fijo $c=9/25$, $9/16\le a<1$, $0\le\kappa\le z$. Para $(m_p-\kappa)_+$ se vuelve a maximizar sobre conjuntos activos, cobrando la expresión sin recorte y poniendo primero los inactivos. En una pareja $x<y$ de exponentes, $x+y\le1$, la fila de $x$ puede cobrarla si $y>a(1-x)$ y la de $y$ si $x>a(1-y)$. La segunda condición implica la primera porque la diferencia de las dos holguras es $(1-a)(y-x)>0$. Entre los activos basta el orden decreciente. Con un solo extremo activo, el inactivo ya va antes. Así se cobra una vez cada pareja cobrable, con peso producto. La penalización es $\kappa$ por unidad de masa activa.

**Precisión finita en la línea 201 del informe.** Las dos comparaciones inferiores escritas con $\ge$ han de ser estrictas si se mantienen literalmente los extremos de (11). Con $n=1020$, exponentes de $13<17$ y $a=\log13/\log60$, los primos son admisibles, $13\cdot17<n$, $9/16<a<1$ y la fila de 17 tiene longitud exacta 60. Si solo se activa 17, la lectura cerrada añade indebidamente el peso $1/(13\cdot17)$, ya que $60^a=13$. Para cada fila hay a lo sumo un primo en ese borde, de peso a lo sumo $n^{-c}$ entre los admitidos. El error total es $O_c(n^{-c})$ uniformemente. La lectura cerrada da el mismo límite. En los valores del ensayo finito de autor tampoco se produce la igualdad.

Con $d\lambda(x)=dx/x$ en $[c,1-c]$, parto el dominio en intervalos de ancho $\le\epsilon$ antes de tomar $n$ grande. En cada intervalo represento las masas activas por una parte medible de igual masa, truncando al total disponible. Por (3) suman un error $o(1)$ para la partición fija. En rectángulos que no tocan fronteras basta conocer las masas de activos e inactivos en cada intervalo, pues la regla de cobro es constante para cada par de estados. Las celdas que tocan $x=y$, $x+y=1$, $x=a(1-y)$, $y=a(1-x)$ o el corte central están en franjas de medida producto $O(\epsilon)$. Lo mismo vale para los primos salvo $o(1)$ por (3) en un número fijo de celdas. La diagonal de átomos cuesta $\sum p^{-2}=o(1)$. Esta aproximación utiliza el **mismo** conjunto en ambas coordenadas y controla el máximo aun cuando los activos cambien con $n$.

### 4.2. Pérdidas y rescates en (14)–(15)

Con todos los bajos de $[c,1/2]$ activos y todos los altos inactivos, la masa sin recorte en cada bajo es $\min(z,g(x))-\kappa$. Cualquier otra decisión desactiva un conjunto de bajos $I_0$ y puede activar altos. Solo se pueden perder parejas cuyo menor extremo $x$ esté en $I_0$. Con

$$
 D_0(x)=\max(x,a(1-x)),\quad A(x)=\max(x,1-x/a),\qquad
 r(x)=\lambda(I_0\cap[x,1/2]),
$$

se tiene $x\le D_0\le A\le1-x$. Para $x<t_0$ la diferencia $A-D_0$ es $(1-a)(1-(1+a)x/a)$ y para $x\ge t_0$ se anula. En $[D_0,A]$ se pierde toda la masa $\log(A/D_0)$, salvo extremos nulos. En $[A,1/2]$ se pierde al menos $(r-\log(A/x))_+$ por los bajos inactivos. Si $A>1/2$ esta expresión es cero.

Un alto $1-y$ puede rescatar los $x\in I_0\cap[ay,y]$. Puesto que no hay parejas alto-alto, para cada alto se paga al menos el menor de esa masa y $\kappa$. Esto da (15), con medida $dy/(1-y)$ por el cambio de variable, y el mínimo es realizable eligiendo por separado en cada alto. Se reparte entre los $x$ mayores hasta la masa indicada usando $\lambda(I_0\cap[x,y])\le\kappa$. La medida en $I_0$ es difusa, por lo que un empate en el nivel del acumulado tiene masa nula en esa medida para cada $y$. Por Tonelli los cargos $H(x)$ integran (15). Para $r\le\kappa$ entra todo $x\le y\le\min(1/2,x/a)$ y para $r>\kappa$ entra al menos hasta $\min(1/2,xe^\kappa)$, pues $e^\kappa\le1/a$. No se vuelve a cobrar la parte de los altos situada por debajo de $A(x)$.

### 4.3. Comprobación de (16) y necesidad de su hipótesis

Escribo $R=e^r$, $T=e^\kappa$, $b=z-\kappa$, $r_*=\log((1+T)/2)$ y $R_*=(1+T)/2$. Se tiene $xR\le1/2$ y $b\ge r_*$ equivale a $aT(1+T)\le2$. Tras exponenciar la cota de los tres cargos en (16), basta probar

$$
 \frac{\max(A,xR)}{D_0}\frac{1-x}{1-u}\ge\min(T,2R-1),\qquad
 u=\begin{cases}\min(1/2,x/a)&R\le T,\\
                 \min(1/2,xT)&R>T.\end{cases}
$$

* Si $x\ge t_0$ se tiene $A=D_0=x$. Para $R>T$ basta el primer factor. Para $R\le T$, $u=1/2$ y $2R(1-x)\ge2R-1$.
* Para $x<t_0$, $R\le T$, $x\le a/2$, el producto es al menos $1/a\ge T$. Si $x>a/2$ se obtiene $2\max(1-x/a,xR)/a\ge 2R/(1+aR)$ por la intersección de las dos rectas. Para $R\le R_*$ basta $aR(2R-1)\le aR_*T\le1$. Desde $R_*$ se usa la monotonía de $2R/(1+aR)$.
* Para $x<t_0$, $R>T$, $x\le a/(1+aT)$, vale $u=xT$ y
  $A-aT(1-xT)=(1-aT)(1-(1+aT)x/a)\ge0$. En el resto $x\ge a/(1+aT)$ y basta $x\ge a(1-u)$. Si $u=xT$ es precisamente la hipótesis sobre $x$. Si $u=1/2$, resulta de $x\ge a/(1+aT)\ge a/2$.

**Prueba adversa.** Con $a=2/3$, $T=7/5$, $I_0=[9/25,9/20]$ y $x=3/8$ se da $R=6/5=R_*$. El producto de la izquierda, con el cargo alto exacto, vale $27/20<7/5$. La violación persiste en un entorno de $x$ por continuidad. Aquí $b=\log(15/14)<r_*$. Por eso no se puede prolongar esta parte de la prueba sin una condición de régimen.

### 4.4. Conclusión de (13) y barrera de §4.4 del autor

Bajo $1_{I_0}d\lambda$, el dato $r(x)$ tiene medida imagen igual a la longitud en $[0,\lambda(I_0)]$, por continuidad del acumulado inverso. La ventaja sobre la referencia queda acotada por

$$
 \int_0^{r_*}\big(\kappa-\log(2e^r-1)\big)\,dr .
$$

En orden decreciente se recorta precisamente la cola $x>1/(1+T)$. Esta empieza por encima de $t_0$ o en él, porque $\kappa\le z$. Allí $r=\log(1/(2x))$ recorre $[0,r_*]$ y $g(x)=\log(2e^r-1)$. Se alcanza la cota en el límite. Por capas, la integral de $(\min(z,g)-\kappa)_+$ es $\int_\kappa^z w(u)\,du$, incluida la cola vacía cuando $\kappa=0$. Esto da (13).

Si $b<r_*$ se aumenta $b$ hasta $b=\log((1+e^{z-b})/2)$, raíz única por continuidad y monotonía en $[0,z]$. Disminuye $\kappa$ y el certificado solo puede aumentar. En la raíz $w(\kappa)=C-b$ y $w'\le-1/2$. Integrar da $bC-5b^2/4\le C^2/5<0.021584<H_c$. Así queda justificado el segundo régimen sin usar (16) fuera de su dominio.

Para $a=2/3,d=0.1416,\alpha=0.89$, la tangente en $m=\tau-\log\alpha$ de la función **antes** de recortar por cero da $G(m)\le\alpha(m-\kappa)_+$ con $b=1/\alpha-1-\log(\nu/\alpha)$. Se obtiene $0.15974<b<0.15975$ y $r_*\le\kappa/2+\kappa^2/8<0.131$ por la segunda derivada a lo sumo $1/4$ de $\log((1+e^u)/2)$. Es aplicable (13). Como $w''\le-6/25$ hasta $z=\log(3/2)$, el techo de la suma de (11) es

$$
 \alpha\left(b\log(10/9)+3b^2/10-b^3/25\right)
 <0.021649<H_c.
$$

La suma es no decreciente en $d$ y uniformemente Lipschitz, porque $G$ lo es con constante $1/a$ y la masa total está acotada. Junto al margen para $0.1423$ en (12), esto separa el valor crítico de ambos extremos. Es un límite del certificado y no decide el mínimo de la unión aritmética.

## 5. Cubos, retirada de sitios y núcleo

### 5.1. Tamaños y cuantificadores en (17)

Para $m_j$ estrictamente crecientes con $\log m_{j+1}/\log m_j\to1$, tomo $m_j\le M/\log M<m_{j+1}$. Entonces $m=m_j=o(M)$ y $\log m\sim\log M$. Para todo $0<a<1$ fijo se tiene eventualmente $m^a\le M^a<m$. En cada bloque completo de longitud $m$ se restan a los residuos los desplazamientos de su origen, conservando las clases disponibles de $(M^a,m]$. Las clases de $(m^a,M^a]$ necesarias para compararlo con $f_m(a)$ cuestan, por unidad de longitud, a lo sumo

$$
 \sum_{m^a<q\le M^a}\frac1q+\frac{\pi(m)}m
      =\log\frac{\log M}{\log m}+o(1)=o(1).
$$

Un único error uniforme sirve para todos los bloques porque la cota es independiente de los residuos. Sumando y despreciando menos de $m$ sitios se obtiene $f_M(a)\ge f_m(a)-o(1)$. La desigualdad inversa de límites inferiores es la restricción a una subsucesión. Tanto $m_j=2^{3j}$ como $(j!)^3$ cumplen la condición, en el segundo caso porque las últimas $\lfloor j/2\rfloor$ contribuciones a $\log(j!)$ ya son $\gg j\log j$. No se puede mantener fijo un único tamaño base. Si $f(2/3)<1/7$, en cualquiera de esas familias hay una subsucesión de cubos y un mismo $\eta>0$ con unión $\le (1/7-\eta)M$.

### 5.2. (18), (19) y el segundo momento

Con $M=N^3$, una clase por primo $N^2<q\le M$ aporta en conjunto $(s+o(1))M$ incidencias, $s=\log(3/2)$. Un centro común en $[1,M]$ concentra a lo sumo $\pi(M)=o(M)$ aciertos en él. Fuera de él dos primos no dividen la misma diferencia de tamaño menor que $N^4$. Con dos centros en $[-M,M]$ se toma el grupo de mayor masa, al menos $s/2-o(1)>1/7$, usando $2M<N^4$ eventualmente.

Con unión $U$ de tamaño $\le (1/7-\eta)M$, se tiene $\sum (D-2)_+\ge\sum D-2|U|$, que da (18). Retirar incidencias de masa $o(M)$ cuesta a lo sumo esa masa. La advertencia del autor sobre retirar $o(M)$ sitios se entiende como requisito para esta cuenta. No da un ejemplo de concentración en progresiones enteras. Para $q\le M^{9/10}$ la masa cambia a $s'=\log(27/20)$. En la eliminación repetida cada sitio retirado cuesta a lo sumo dos incidencias vivas y cada etiqueta retirada menos de una vigesimoquinta parte de su longitud **inicial**. Se termina por finitud y cada incidencia desaparece a lo sumo una vez. Los sitios que ya no tienen aciertos se excluyen del soporte. Quedan las cuotas de (19), incluida la intersección de a lo sumo un sitio por pareja, pues $q q'>M$ para primos distintos. Comprobé los tres márgenes $s-2/7>0.11975$, $s'-2/7>0.01438$ y $24s'/25-2/7>0.00238$.

La expectativa para clases uniformes da $1/3+o(1)$ de unión en la franja completa. El ensayo por Cauchy pediría controlar $\sum D^2/M$ por $7s^2+o(1)$. Con centro común basta un sitio para que ese cociente diverja. En efecto $\binom{2m}m\ge4^m/(2m+1)$ y cada primo contribuye a su logaritmo a lo sumo $\log(2m)$ por las diferencias de pisos en cada potencia. Así $\pi(M)\gg M/\log M$ y los primos hasta $N^2$ son despreciables frente a este número.

### 5.3. Discriminante independiente para (19)

Las longitudes exactas, la unicidad de intersección de dos etiquetas y la poda permiten incluso soporte $O(M^{2/3})$ si se omite la progresión entera. Para verlo, ordeno las etiquetas por longitudes decrecientes $l_q=\lfloor M/q\rfloor$, las longitudes verdaderas de las clases cero. Elijo un primo $P$ entre $N$ y $K N$ para una constante absoluta grande $K$, posible por las dos cotas elementales de $\pi$. Parto las etiquetas consecutivamente en grupos de $P^2$, salvo el último. En cada grupo $b$ asigno pares distintos $(u_q,v_q)$ en $\mathbb F_P^2$. Doy a $q$ los sitios

$$
        (b,j,u_q+jv_q),\qquad 1\le j\le l_q\le N,
$$

con la última coordenada en el cuerpo. Dos etiquetas del grupo tienen como máximo un sitio común porque los índices no se repiten módulo $P$. Distintos grupos usan sitios disjuntos. El primer grupo ocupa a lo sumo $PN$ sitios. En cada grupo posterior, $P$ veces la longitud máxima es a lo sumo la suma de longitudes del grupo anterior dividida por $P$. Por tanto la unión tiene a lo sumo $PN+\sum l_q/P=O(M^{2/3})$ sitios. En la banda corta quedan tras la poda al menos $(24s'/25-o(1))M$ incidencias por la misma cuenta.

En el control con $P=N=43$, $M=79507$, hay 7506 etiquetas, 2027 sitios y 28839 incidencias. De las 22457 de la franja corta sobreviven 21820. Numerando los sitios consecutivamente no puede tener la primera fila su paso primo real, pues la unión ocupa menos de $2N^2$ lugares y la fila tiene más de dos términos. La construcción aísla un límite del recuento por parejas. No es una familia de clases del #688.

### 5.4. Antecedentes y siguiente ensayo

La primera parte de la transferencia coincide con el descuento de [B-324 §1](../../packets/descuento_general/informe.md). Allí la minoración positiva en las franjas superiores necesita la masa explicada y el presupuesto de sus listas. Sus hipótesis no se obtienen de contar incidencias en (19). [B-238](../../packets/opus_superior/alcance.md) y B-332 motivan (4). Las condiciones de varias filas de [B-330](../../packets/vecinos_fijos/informe.md) y las cuotas de [B-331](../../packets/dos_aciertos/informe.md) no entran en la cadena lógica. La lectura del contexto histórico y de esos trabajos fue dirigida, sin una revisión completa de ellos. No encontré una deducción de la hipótesis libre a partir de las entradas conocidas.

El siguiente ensayo aritmético sería imponer en el núcleo de (19) los **índices enteros de cada cruce**. En un ciclo de filas $q_i$ con sitios consecutivos $x_{i-1},x_i$ en la fila $q_i$, distintos entre sí, debe cumplirse $\sum_i h_iq_i=0$ con $h_i=(x_i-x_{i-1})/q_i\in\mathbb Z$, $0<|h_i|\le l_{q_i}^{\rm real}-1$. Los índices de todos los ciclos deben provenir de los mismos sitios y del mismo orden en cada fila. El apéndice B cuantifica cuántos ciclos cortos se pueden exigir en una franja interior. Una ecuación por ciclo sin la compatibilidad común no basta para realizar las progresiones.

## 6. Procedencia, auditoría de los programas y reproducción

La base de la reserva es `5e287e30f5655fd148d19e58f19a92b05cb65998`. La copia de lectura en `r20/lectura_septima` es `cdddf318a05d9fef0e390fabb3dccdb76c51f25a`, versiones de estado, prioridad y catálogo 136/15/287. Entre ambos puntos solo cambió el catálogo. La rama `main` coincidía con la copia al principio. En el cotejo posterior con `39f6bc3b860b315594b4aa76bfba43865f31b494`, versiones 137/15/288, permanecían idénticos la ficha, la reserva, el relevo de autor, sus dos ficheros y los seis antecedentes de la ficha. Sin remoto configurado. Leí las instrucciones de entrada, el procedimiento, el estado, el obstáculo y los relevos pertinentes. No modifiqué las fuentes, el catálogo ni el estado. Es una revisión de prueba escrita y de cálculos finitos, sin ejecución de Lean.

**Programa de autor.** La serie de logaritmos usa $r=(x-1)/(x+1)$ hasta exponente 79, con resto absoluto acotado por $2|r|^{81}/(81(1-r^2))$ y redondeo hacia fuera. La de $\mathrm{Li}_2(t)$ queda encerrada con resto $t^{66}/(66^2(1-t))$. La fórmula del programa para $U_c$ se obtiene integrando $\log(1-t)/t-\log(t)/t$. Las restas en los márgenes invierten los extremos correctos. En la derivada de (9) ambos factores sustraídos son positivos y el programa combina mínimos y máximos por separado. Su tope con $Z_c|K'|$ cubre cualquier distancia al punto de tangencia. La comparación para $r_*$ acota por debajo dos exponenciales positivas con sus cuatro primeros términos. Para la cota cúbica se usa el extremo inferior en el término restado. Revisé también la enumeración de los complementos y los índices desde cero, las $7!$ permutaciones frente a las $2^7$ activaciones, la malla de (16) y las ocho mutaciones. Los casos finitos ilustran las identidades. El argumento de los límites y la optimalidad es escrito.

**[Control de esta revisión](control.py).** Su SHA-256 es `69f7bf08aa6ada8b833090eb0f47c9dbb92303b1abcc6ec6daf03de175bd4f86`. Usa solo biblioteca estándar. Para $y=1-\min(x,1/x)$ calcula $\sum_{j=1}^{160} y^j/j$ redondeando cada operación hacia fuera en unidades de $10^{-32}$ y suma al techo $y^{161}/(161(1-y))$. Para (4) tomo $v=1-2c$ y desarrollo $\log((1+y)/(1-y))/(1-y)$ entre cero y $v$. El coeficiente de $y^k$ es $2\sum_{j\le k,\ j\ {\rm impar}}1/j\le2k$. Tras integrar hasta el término de índice 50 queda a lo sumo $2v^{52}/(1-v)$.

El control contrasta la fila real de 29 en 2222, de 76 sitios, con 17 incidencias y 13 índices distintos antes de completar 19, 23 y 29. Las formas de completar la fila dejan en conjunto 698544 huecos. En 36 compara la traslación de un segundo bloque de 17 para los 2431 vectores de restos. Evalúa 6631 casos de (16), el fallo fuera del régimen y las construcciones de §5.3 y el apéndice B.

Para órdenes uso programación dinámica sobre todos los subconjuntos, eligiendo el último elemento. En los dos sistemas de 14 y 13 exponentes en milésimas se comprueba la igualdad entre el máximo lineal y la cuenta directa por activaciones. Para (11) cada peso es un múltiplo entero de $\log(500/499)$. Se divide la suma por esta unidad y se limpia el denominador $7\cdot500^{\sum k_i}$, donde $k_i$ son los pesos enteros. En ambos sistemas la intercalación supera el mejor orden de la familia de (12), hallado también por enumeración. En el primero alcanza el máximo libre y en el segundo queda estrictamente por debajo. Esto distingue (A2) de una afirmación finita para átomos arbitrarios.

Ejecuté desde la raíz con Python 3.12.14, para cada fichero `p` de la lista, los siguientes comandos equivalentes a las llamadas del control de tiempos y memoria.

~~~sh
for p in research/packets/umbral_filas/verificar.py research/reviews/lectura_septima/control.py research/packets/reciprocidad_cruces/verificar.py research/packets/descuento_general/verificar.py
do
    python3 "$p"
    python3 -O "$p"
    python3 "$p" --self-test
    python3 -O "$p" --self-test
done
git diff --check
git diff --no-index --check /dev/null research/reviews/lectura_septima/informe.md
git diff --no-index --check /dev/null research/reviews/lectura_septima/control.py
PYTHONDONTWRITEBYTECODE=1 python3 tools/check_public.py
~~~

Con y sin `-O` las salidas fueron idénticas byte a byte, código 0 y `CONTROL_OK` en el modo ordinario, código 10 y `VIOLATION:` en la salida estándar de cada prueba negativa. Se aplicaron 7 segundos y 2 000 000 000 bytes de espacio de direcciones por llamada a los cuatro programas. En la repetición final de autor y lector el máximo medido fue 0,771 s y el mayor pico de memoria residente de los hijos fue 52 856 KiB. La salida ordinaria del autor coincide con su recibo. Las dos salidas ordinarias y el diagnóstico negativo propio fueron

~~~text
CONTROL_OK (98376869711, 21685562321, 114224719) (-7773, 21648047880) 30800 (33, 37, 33) 113 4
CONTROL_OK (21685562321, 6536625, 98376869711, 114224719) 21648047880 (76, 17, 13, 698544, 2431) 6631 (7506, 2027, 28839, 22457, 21820) (80, 6, 5) [(5540, 10263257568, 10265114252, 10302193342, 10302193342), (5693, 10555291491, 10557144462, 10574112675, 10584110390)] (174114593, 587790, 204921)
VIOLATION: se detectaron 11 mutaciones
~~~

Sin errores de espacios. Los dos `diff --no-index` contra el fichero vacío dan 1 por contenido diferente y ningún diagnóstico. El control local de publicación dio `2989 archivos, 515 módulos, 308 lemas y objetivos, 195 investigaciones y 3 reservas. Control local OK.` El trabajo queda sin añadir al índice y sin confirmar.

## Apéndice A. Propuesta del lector sobre el óptimo no lineal

**Pendiente de revisión independiente.** Optimizo únicamente la suma de (11) de autor. Se conserva un solo dato $f(a)\ge d$ con $9/16\le a\le1$. Este cálculo mide cuánto se le puede pedir al dato de entrada. La elección de las clases que pudiera lograr una unión tan pequeña sigue siendo una pregunta distinta.

### A.1. Resultado

Mantengo $c=9/25$, $z=-\log a$, $t_0=a/(1+a)$, $\nu=1-d$. Sea $S_n(a,d)$ el máximo entre todos los órdenes de

$$
 \sum_{n^c<p\le n^{1-c}}\frac{(1-\nu e^{z-m_p})_+}{p},
$$

con los extremos en exponentes de (11). Esta notación del apéndice usa dos argumentos para distinguirla del certificado lineal. Para
$$
 \begin{split}
 &a=2/3,\quad 0.14\le d\le1/7,\qquad\text{o bien}\\
 &2/3\le a\le0.71,\quad d=\theta z,\quad
      0.34795753\le\theta\le0.34795754
 \end{split}                                                    \tag{A1}
$$
obtengo
$$
 \lim_n S_n(a,d)=\max_{0.42\le x\le0.455} T(a,d,x),
 \qquad
 T(a,d,x)=d\log(x/c)+\nu\left[(1-x)\log\frac{x}{a(1-x)}
                                 -\frac{x}{t_0}+1\right].        \tag{A2}
$$

Un orden asintóticamente óptimo intercala las filas de exponentes $\ell\le t_0$ con las activas del intervalo $(t_0,x]$. La clave de $\ell$ es $1-\ell/a$. Así se da a cada intermedia la posibilidad de cobrar todos los bajos que admite. El precio que pagan los bajos por adelantarse se acota en A.3.

En particular, definiendo los umbrales por el ínfimo de los datos para los que el certificado supera $H_c$ con margen fijo, se obtiene
$$
 \begin{array}{ll}
 0.14200757<d_*<0.14200759
     & (a=2/3),\\
 0.34795753<\theta_*^{\rm libre}<0.34795754
     & (d=\theta\log(1/a),\ 9/16\le a\le1).
 \end{array}                                                    \tag{A3}
$$
El segundo intervalo utiliza también la exclusión de las demás franjas de A.5. Como aplicación condicional con el dato original,
$$
 f(2/3)\ge1/7\quad\Longrightarrow\quad
 \limsup_n\varepsilon_n<0.35993733.                              \tag{A4}
$$

### A.2. Retirar los altos activos

Identifico un primo con su exponente $y$ y escribo $w_y=1/p$ para su masa. Cada intervalo de exponentes tiene masa $\lambda+o(1)$ uniformemente, con $d\lambda=dy/y$, y $\rho_n=\max_y w_y=o(1)$. Un primo es activo cuando $1-\nu e^{z-m_p}>0$. Dentro de (A1), $0.857<\nu<0.881$, $a\le2c$ y $a(1-c)<1/2$.

Sea $L$ la masa activa con exponente hasta $1/2$ y $g=1-2c\nu/a>0$. Si $y>1/2$, solo le sirven filas de exponente $\le1-y$. Su cobro es a lo sumo $(1-c\nu/(a(1-y)))_++o(1)$. Integrando, la contribución de todos los altos es a lo sumo
$$
 \int_{1/2}^{(1+g)/2}\left(1-\frac{1-g}{2(1-y)}\right)\frac{dy}{y}+o(1)
 =\frac{(1+g)\log(1+g)+(1-g)\log(1-g)}2+o(1)
 \le\frac{g^2}{2(1-g^2)}+o(1).
$$
La última desigualdad se obtiene integrando dos veces $1/(1-u^2)$ desde cero. Si $L<g/\nu$, la suma completa está por debajo de
$$
             d g/\nu+g^2/(2(1-g^2))+o(1)<0.0203+o(1),             \tag{A5}
$$
porque $m_p\le z+o(1)$ en toda fila. Para $a=2/3$ fijo basta evaluar en $d=1/7$. En el segundo rango de (A1) crece la cota con $\theta$ y, para $\theta$ fijo, decrece con $z$. En efecto $g'= -2ce^z(\nu-\theta)<0$ y
$$
 (d g/\nu)'=\theta\left(\nu^{-2}-2c(1+z)e^z\right)<0.
$$
Para el signo basta $(1-0.34795754\log(3/2))^{-2}<2c(1+\log(100/71))/0.71$. Se evalúa entonces (A5) en $a=0.71$ y el extremo superior de $\theta$.

Supongamos $L\ge g/\nu$. En un alto activo $y$ sea $v_y$ la masa de los anteriores activos bajos que puede usar. Su masa disponible es a lo sumo $C-L+v_y+o(1)$ con $C=\log(1/(2c))$. Por $e^{L-v_y}\ge1+L-v_y$ y $2c/a\ge1$ su contribución por unidad de masa es a lo sumo
$$
       1-\nu(2c/a)e^{L-v_y}+o(1)
             \le g-\nu L+\nu v_y+o(1)\le\nu v_y+o(1).
$$
Al adelantar todos los altos al principio, cada bajo activo contado en $v_y$ pasa a disponer de $y$, por la regla de las parejas del §4.1. En un bajo ya activo la derivada del cobro en toda la ampliación es $\nu e^{z-m}\ge\nu-o(1)$. La ganancia total en los bajos es por tanto al menos $\nu\sum_{y\ {\rm alto\ activo}}w_y v_y-o(1)$ y paga todo el cobro perdido. El error se suma uniformemente porque la masa de todas las filas es acotada. Basta así optimizar con los altos al principio, salvo el techo (A5).

### A.3. Un cargo por cada fila que se retrasa

Con los altos al principio, sean $P$ las activas $\ell\le t_0$ y $E$ las activas $t_0<y\le1/2$, de masa total $m$ estas últimas. En este apartado $\mu$ denota masa discreta. Para $y\in E$ sea $u_y$ la masa de $E$ posterior a $y$. Toda pareja de $E$ es admisible en ambos sentidos. Para $\ell\in P$ defino

$$
 \beta_\ell=1-\ell/a,\qquad E_\ell=\{y\in E:y>\beta_\ell\},\qquad
 \sigma_\ell=\mu(E_\ell),\qquad r_\ell=\mu(\{y\in E_\ell:\ell\prec y\}).
$$

Los miembros de $E_\ell$ y $\ell$ pueden cobrarse mutuamente. La fila $\ell$ deja de tener al menos $r_\ell$ de la masa completa por el orden. Para $y\in E$, falta al menos $u_y+v_y$ donde $v_y=\sum_{\ell\in P:y\in E_\ell,\ y\prec\ell}w_\ell$. Son dos conjuntos disjuntos de posteriores. La suma que se resta, antes de multiplicar por $\nu$, es por tanto al menos

$$
 \sum_{\ell\in P}w_\ell e^{r_\ell}
       +\sum_{y\in E} w_y e^{u_y}(1+v_y)-o(1).                   \tag{A6}
$$

En efecto $z-m_p$ domina el faltante indicado salvo $o(1)$ por (3), y $e^{v_y}\ge1+v_y$. Para justificar el cálculo de las sumas siguientes, si una lista de masa $s$ tiene masas posteriores $u_i$, los intervalos $[u_i,u_i+w_i]$ particionan $[0,s]$ salvo fronteras. Así $\sum_i w_i e^{u_i}=e^s-1+O(\rho_n)$ por la cota de la derivada en un compacto.

En la parte con $v_y$ de (A6) se invierte la suma. Para cada $\ell$, si $y\in E_\ell$ va antes de $\ell$, la masa $u_y$ incluye $r_\ell$ y a todos los posteriores de la lista $E_\ell$ anterior a $\ell$. Por la misma partición,

$$
        \sum_{y\in E_\ell,\ y\prec\ell} w_y e^{u_y}
        \ge e^{r_\ell}(e^{\sigma_\ell-r_\ell}-1)-O(\rho_n).
$$

Esta es la compensación decisiva. Sumada con peso $w_\ell$, eleva el primer término de (A6) a por lo menos $\sum_{\ell\in P}w_\ell e^{\sigma_\ell}-o(1)$. A su vez la suma con $1$ en (A6) es $e^m-1+o(1)$. Como $\beta_\ell\ge t_0$, hasta $\beta_\ell$ caben a lo sumo $\log(\beta_\ell/t_0)+o(1)$ de masa activa intermedia. Poniendo $x=t_0e^m$ se tiene $\sigma_\ell\ge(\log(x/\beta_\ell))_+-o(1)$.

Al optimizar la suma de los bajos $\ell$ se pueden descartar los sumandos negativos del mayorante y extenderlo a toda su franja. Se obtiene la cota superior $Q(m)+o(1)$ con
$$
 Q(m)=m-\nu(e^m-1)+
 \int_c^{t_0}
       \left(1-\nu\exp\left((\log(x/(1-\ell/a)))_+\right)\right)_+
                   \frac{d\ell}{\ell}.                          \tag{A7}
$$
El dominio límite es $0\le m\le\log(1/(2t_0))$. El paso de la suma a la integral es uniforme porque el integrando es continuo, con parámetros en compactos y $1-\ell/a\ge t_0$. También se puede extraer una subsucesión convergente de las masas.

### A.4. Maximizar (A7) y realizar la cota

Para $m\ge-\log\nu$ la primera parte de (A7) decrece y la integral no aumenta. Hasta ese punto el recorte exterior sobra. La función es estrictamente cóncava en $m$ allí, pues cada coste en la integral es la exponencial de un máximo de dos funciones afines y el primer coste contiene $\nu e^m$. Si además $x\le1-c/a$, el cambio de fórmula en la integral ocurre en $\ell=a(1-x)\in[c,t_0]$. La integral vale

$$
 d\log\frac{a(1-x)}c+\log\frac{t_0}{a(1-x)}
              -\nu x\log\frac{x}{a(1-x)}.
$$
En efecto, para el último término basta integrar $1/(\ell(1-\ell/a))$. Añadiendo $m-\nu(e^m-1)$ resulta $T(a,d,x)$ de (A2). Su derivada es
$$
 T_x=1/x-\nu(1/t_0+B),\qquad B=\log\frac{x}{a(1-x)}.             \tag{A8}
$$

Es estrictamente decreciente. Con $2/3\le a\le0.71$, $0.857<\nu<0.881$, da signo positivo en $0.42$ y negativo en $0.455$ por sustitución de los extremos más desfavorables. Su cero está por encima de $t_0$ y por debajo de $1-c/a\ge0.46$. En el cero $B>0$, luego (A8) da también $x<t_0/\nu$. Por tanto ese punto pertenece al tramo de (A7) usado en la integración y es máximo global por la concavidad y el tramo final decreciente.

Para realizarlo coloco primero los altos y después las intermedias $y>x$. Conservo como intermedias para el cobro solo $E=(t_0,x]$, aunque alguna otra diese un valor positivo. Ordeno luego conjuntamente por clave creciente las intermedias $t_0<y\le x$ con clave $y$ y todos los bajos $\ell\le t_0$ con clave $\beta_\ell$, poniendo antes a la intermedia en caso de empate. En las filas de estos dos grupos finales se dispone potencialmente de masa $z+o(1)$ porque $a(1-x)>c$. Para una intermedia están ya todos los bajos admisibles, pues $\ell>a(1-y)$ equivale a $\beta_\ell<y$. Solo faltan las intermedias posteriores y, a lo sumo, la propia etiqueta. Para $\ell$ no hay otros primos $\le t_0$ admisibles. Las intermedias posteriores son exactamente las de $E_\ell$, que sí son admisibles por la implicación de parejas. Así los dos costes son en el límite $e^m-1$ y la integral de $\exp((\log(x/\beta_\ell))_+)$ sobre los bajos. La suma sin recorte basta como cota inferior. La regla realiza (A7) en el máximo.

La alternativa (A5) no mejora este valor. Para $x=0.443$ se tiene $T>0.021$ en ambos rangos de (A1). Para comprobarlo, $T$ crece con $d$ porque el corchete en (A2) se anula en $t_0$ y decrece para $x>t_0$. En el segundo rango basta además evaluar los extremos de $a$ por la concavidad en $z$ verificada a continuación. Esto prueba (A2).

### A.5. Certificados de los umbrales y exclusión de franjas exteriores

Fijando $a=2/3$ se tiene $T_{xx}=-1/x^2-\nu/(x(1-x))\le-4$ en el intervalo de (A2). Para $x=0.43847409$ se verifica que $T+T_x^2/8<H_c$ en $d=0.14200757$ y $T>H_c$ en $d=0.14200759$. De ahí la primera línea de (A3). Con $d=1/7$, $x=0.43873$ se obtiene $T-H_c>0.000174114>\log(c/0.35993733)$, que da (A4) por §1.2.

En el segundo rango de (A1) pongo $\mathcal T(z,x)=T(e^{-z},\theta z,x)$ y denoto por $P_0$ el corchete en (A2). Además de (A8),

$$
 \begin{aligned}
 \mathcal T_z&=\theta(\log(x/c)-P_0)+\nu(1-x/t_0),\\
 \mathcal T_{zz}&=2\theta(x/t_0-1)-\nu x/a,\\
 \mathcal T_{zx}&=\theta B-(\nu-\theta)/t_0.
 \end{aligned}
$$

En todo el rectángulo de (A2) y $z\in[\log(100/71),\log(3/2)]$ se tiene
$-\mathcal T_{zz}>0.4$, $-\mathcal T_{xx}>8$, $|\mathcal T_{zx}|<1.34$, usando $0<B<0.23$. Como $0.3\cdot7.9>1.34^2$, el negativo del hessiano domina $0.1$ veces la identidad. El máximo está acotado por $\mathcal T+5(\mathcal T_z^2+\mathcal T_x^2)$ en cualquier punto del rectángulo. Con $a=0.68976821$, $x=0.44301842$, este techo queda más de $5.87\cdot10^{-10}$ por debajo de $H_c$ para $\theta=0.34795753$. Para $\theta=0.34795754$, el valor en el mismo punto supera $H_c$ por más de $2.04\cdot10^{-10}$.

Queda excluir las franjas exteriores a $\theta=0.34795753$, que fijo en lo que sigue. Con $a\ge0.9$ basta $d Z_c\le\theta\log(10/9)Z_c<H_c$ porque el coste por fila es $\le d+o(1)$. Para $\log(10/9)\le z\le Z_c$ empleo la tangente de §4.4 con $\alpha=9/10$,
$$
 b(z)=1/\alpha-1-\log(\nu/\alpha),\quad
 \kappa=z-b,\quad I(z)=\int_{\kappa}^z w(u)\,du.
$$
Se cumple $b>0$, $b'=\theta/\nu<1$ y $\kappa>0$ en el extremo izquierdo, luego $0<\kappa<z$ en todo el intervalo. El lema lineal de autor da un techo $\alpha I(z)$ o, en el régimen $b<r_*$, $\alpha C^2/5<H_c$. La expresión $I$ es estrictamente cóncava incluso donde no se necesita. En efecto
$$
 I'=w(z)-(1-b')w(\kappa),\qquad
 I''=-h_0(z)+(1-b')^2h_0(\kappa)+(b')^2w(\kappa)<0
$$
porque $b''=(b')^2$, $h_0(\kappa)\le h_0(z)$ y $w(\kappa)\le C<1/2$. Se acota $w(\kappa)-w(z)$ entre $b/2$ y $b h_0(z)$. Con ello el control da $I'>0$ en $a=0.71$ e $I'<0$ en $a=2/3$. En ambos extremos,
$$
 \alpha I(z)\le\alpha\left(bw(z)+\frac{b^2}{2(1+a)}
                    -\frac{a b^3}{6(1+a)^2}\right)<H_c
$$
por $w''(u)\le-a/(1+a)^2$ en $[0,z]$. Por concavidad se excluyen todos los $z$ exteriores al intervalo central. Esto completa la segunda línea de (A3).

Las comparaciones son estables al paso al supremo. Además de la monotonía y continuidad en $d$, cambiar $z$ en $\delta$ modifica las masas disponibles en a lo sumo $|\delta|+O(1/\log n)$ por (3) incluso para subconjuntos de anteriores, pues los umbrales están anidados. Los factores $\nu e^{z-m_p}$ son uniformemente Lipschitz en los tres parámetros en estos compactos. Al extraer una subsucesión convergente de los $z$ se obtienen los mismos techos si se elige la franja después del orden. Esto concierne al certificado. Para la aplicación aritmética basta el dato $f(a)\ge d$ en la franja fija de la minoración.

## Apéndice B. Una consecuencia de las longitudes y la cintura del grafo

**Propuesta del lector, pendiente de revisión.** El ensayo de §5.4 admite una escala corta concreta. Supongo $|U|\le (1/7-\eta)M$ para la franja de $2/3$ y conservo solo $M^{2/3}<q\le M^{4/5}$. Obtengo las siguientes dos exigencias de ciclos, por separado, para $M$ suficientemente grande.

* Hay más de $0.00246M$ ciclos de tres a ocho primos distintos dentro de cada ciclo.
* Hay más de $0.00132M$ ciclos de tres a ocho pasos, cada salto de la forma $h_iq_i$ con $0<|h_i|<5M^{1/5}$. Se permite repetir un primo en bloques distintos, pero al menos un primo aparece una sola vez en cada ciclo.

En cada familia los ciclos son disjuntos en incidencias $(q,x)$ y **ninguna pareja no ordenada de etiquetas vecinas en los ciclos se repite**. Pueden compartir sitios o etiquetas. Cada ciclo tiene sitios $x_0,\dots,x_{k-1}$ distintos, $x_k=x_0$ y $x_i-x_{i-1}=h_i q_i$. Así da una relación $\sum_{i=1}^k h_i q_i=0$. En los dos casos los términos de todas las relaciones usan índices distintos en cada fila común, con los mismos residuos verdaderos.

**Prueba.** La masa de incidencias es $(s_0+o(1))M$ con $s_0=\log(6/5)$. Uso el grafo bipartito de las filas y los sitios de su unión. Para la segunda versión parto antes cada fila en bloques consecutivos de $K=\lceil5 M^{1/5}\rceil$ índices salvo el posible último resto y doy un vértice a cada bloque. Si $B$ es el número de vértices del lado de las filas o bloques, se tiene en el primer caso $B\le\pi(M^{4/5})=o(M^{4/5})$ y en el segundo
$$
 B\le \pi(M^{4/5})+(s_0+o(1))M/K
 \le (s_0/5+o(1))M^{4/5}.
$$

Sean $d_0=M^{1/5}/2$, $e$ el número de aristas y $v$ el número de vértices del lado de los sitios. El potencial $e-v-d_0 B$ es inicialmente mayor que $16\cdot0.00246M$ y $16\cdot0.00132M$, respectivamente, pues
$$
        s_0-1/7>0.03936,\qquad 0.9s_0-1/7>0.02112.
$$
Se eliminan sitios de grado menor que dos y filas o bloques de grado menor que $d_0$. El potencial nunca disminuye en estas operaciones.

Mientras sea positivo, queda un grafo no vacío después de esa eliminación. Si no tuviera ningún ciclo simple de longitud hasta 16, los recorridos sin retroceso inmediato de ocho aristas desde una misma fila o bloque acabarían en vértices distintos. Una repetición en un recorrido sin retroceso o dos caminos distintos al mismo extremo producirían un ciclo de longitud a lo sumo 16. Hay al menos $d_0(d_0-1)^3=(1/16+o(1))M^{4/5}$ caminos por los dos grados mínimos. Esto supera $B$ en ambos casos porque $s_0/5<1/16$. Se obtiene un ciclo simple de a lo sumo 16 aristas. Se quitan sus aristas, con pérdida de potencial de a lo sumo 16, y se repite. Las cotas iniciales de potencial dan las dos cantidades de ciclos.

Dos etiquetas originales se encuentran a lo sumo en un sitio y dos bloques de la misma etiqueta son disjuntos. De aquí el mínimo de tres pasos por ciclo y la no repetición de parejas consecutivas, incluso entre ciclos. En bloques $|h_i|\le K-1<5 M^{1/5}$. Si todos los primos aparecieran al menos dos veces en un ciclo de $k\le8$ pasos, habría $r\le4$ etiquetas con $2r\le k\le r(r-1)/2$, imposible. La relación entera no puede anularse formalmente agrupando etiquetas iguales.

**Frontera de la prueba.** Con $N=101$, $M=N^3$ y $K=80$, tómense
$$
 (q_i)=(11003,10733,11273,11003,11393,10613),\qquad
 (h_i)=(1,40,40,-1,-40,-40).
$$
Partiendo de 1 se visitan $11004,440324,891244,880241,424521$ y se vuelve a 1. Se elige para cada primo la clase de su punto de salida y se completa el resto libremente. Cada salto ocurre en un mismo bloque y el 11003 interviene en dos bloques distintos de la misma fila. El control comprueba primalidad, extremos, sitios y bloques. Por tanto pedir primos distintos en la segunda versión exigiría una selección adicional.

Este argumento usa la cuenta elemental de caminos de la cota de Moore. Se puede ensayar ahora una cota para **familias simultáneas** de las relaciones cortas con índices disjuntos y con las parejas vecinas sin repetición. La cuenta de los ciclos obliga a relacionar un número lineal de saltos, pero sigue faltando su exclusión aritmética. Los ciclos por sí solos no construyen una unión pequeña.
