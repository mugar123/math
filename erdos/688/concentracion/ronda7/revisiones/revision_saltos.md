# Revisión de separaciones y espectro de los saltos

Dictamen favorable para [saltos](../saltos.md) y [espectroSaltos](../espectroSaltos.md), incluidas las excepciones dependientes de la fila y el signo de las diferencias. Los exponentes decimales que figuran al aproximar $1/e$ se entienden en el régimen indicado de franjas fijas suficientemente estrechas, con tolerancias fijas o decrecientes suficientemente despacio.

## 1. Máscaras de saltos

En saltos §1 usé la expansión del centrado de cada clase en $k/q$, $k\ne0$. Si se permiten pesos $w_{j,q}$ de módulo a lo sumo uno que dependen también del salto, la contribución al cuadrado de los coeficientes de ese primo es exactamente
$$
 \frac1{q M^2}\sum_{b\bmod q}\left|\sum_{j\in J,\ j\equiv b\ (q)}w_{j,q}\right|^2
 -\frac1{q^2 M^2}\left|\sum_{j\in J}w_{j,q}\right|^2.
$$
Basta omitir la resta antes de tomar módulos. La diagonal da $O(1/M)$ por Mertens y los demás términos $O(1/R)$ por divisores de diferencias no nulas de módulo $O(L)$. Las frecuencias son reducidas, distintas también entre primos, y se separan circularmente por $P^{-2}$. La gran criba dual sobre $I$ de longitud $O(L)$ con divisor de normalización $L$ aporta $O(1+P^2/L)=O(D)$. La media a restar con pesos variables es la de los términos con esos mismos pesos.

Para (2) las franjas se pueden cortar entre $\sqrt L$ y $L^{0,65}$, ya que el exponente relativo está entre $u/(1-u)>1/2$ y $v/(1-v)<0,65$, con márgenes fijos. El segundo momento recortado y su suma de norma uno dan las dos cotas, usando $D\gg1$. El conjunto de $M$ índices trasladados tiene diferencias menores que $R^2$, por lo que la cota $N^2/P\le N+M^2$ se obtiene sin pérdidas. Cauchy en la parte buena da $D^{1/4}(D/M+D/R)^{1/2}$ y la parte alta cuesta $O((P/L)(1+P/M+\sqrt P))$. Son los términos de (3). En particular $D\ll n^{3v-1}$, $3(3v-1)/2<u$ y $5v/2<1$.

## 2. Bordes y conservación de los recortes

La diferencia de las correlaciones recortadas y originales es no negativa en el orden original menos recortada. Por ello se puede acotar en el primer factor sin recortar el segundo, a costa de extender periódicamente su grado. En el segundo se usa $-J$ y se intercambian los factores. Es importante que la masa perdida se multiplique solo por la media acotada del otro grado, quedando a cargo de (3) la desviación. Al separar signos del error en (4) conviene dejar holgura en los exponentes para repetir el argumento de partición, como permite reemplazar $\epsilon$ sucesivamente por $\epsilon/2$ y $\epsilon/4$. Un grupo pequeño completado no tiene por qué mantener el signo de los errores, pero la suma de las correlaciones sin centrar es no negativa, y su término principal por salto es acotado. Esto justifica el coste despreciable de ese grupo.

En §3 se aplica (1) sobre un intervalo de tamaño $O(L)$ que contiene el soporte trasladado. Para cada tramo del conjunto de saltos hay dos bandas de transición de longitud $O(L/B+1)$ donde el corte no actúa simultáneamente sobre todos los sumandos. Sobre ellas se usa el grado positivo completo dominado por la media constante más un error de norma dos $o(1)$. La suma por desigualdad triangular de los términos $O(B^{-1/2})$ no tiene un factor $B$ porque los tramos se promedian con pesos que suman uno. El paso al recorte $Z$ se deduce de la desigualdad de interpolación escrita en el documento. La correlación resultante en (5) es con signo, tal como se especifica.

En §4 la masa total de pares retirados es $o(n)$. Para convertirla a un error $o(L)$ uniforme fuera de un conjunto de filas de masa recíproca $o(1)$ basta normalizar por $L_r\asymp n/r$ y aplicar Markov con umbral tendiendo lentamente a cero. La unión de un número fijo de malas familias sigue siendo admisible. Así el exponente de excepción tiende a $3(3/e-1)/2$ para una máscara y a $3/e-1$ en el criterio sobre dos listas. El factor $1-|j|/L$ da la positividad requerida en la zona central.

## 3. Cuarto momento matricial

Para [espectroSaltos §2](../espectroSaltos.md), la normalización unitaria de la transformada compensa el tamaño del ciclo al expandir la correlación. Los dos factores por entrada dan cuatro frecuencias y ocho coeficientes en la traza de cuarto orden. Se puede ignorar la cola tras elegir el número de diferencias suficientemente alto en función de $\delta$, ya que hay un número polinómico de sumandos. La frecuencia correspondiente a un primo tiene a lo sumo un aproximante por la separación $1/p$, salvo cambios de representante. El promedio en $j$ impone la relación modular, y la elección real $\alpha=\beta-\gamma+\zeta$ permite aproximantes fuera de $[0,1)$ sin alterar los enteros $A,B,C,E$ ni su cota.

Con las letras del documento recalculé
$$
 h=(a-b)r+(e-e')p,\qquad
 g=(a-b)qs+c'ps-d'pq,
 \qquad k=dq-cs+c's-d'q.
$$
Para estimar $h,k$ se usan las identidades $h=(t-Cp)/q$ y $k=(g-Aq+Bs)/p$, no los tamaños triviales de las expresiones anteriores. De $|t|\le4PHL^{2\delta}$ y $P/R\le L^\delta$ salen $|h|\ll HL^{3\delta}$, $|g|\ll PH L^{3\delta}$, $|k|\ll H L^{4\delta}$. La identidad de $k$ se mantiene cuando $p=r$, sin cancelar un factor no invertible. El mismo recuento cubre $q=s$. Las hipótesis de disjunción sí garantizan los cuatro coeficientes $A,B,C,E$ no nulos, también en esas diagonales.

Al multiplicar se obtiene
$$
 (Br+V)(Bs-U)=B^2rs-BrU+BsV-UV=-BEpq-UV
$$
con $U=Aq+kp$, $V=Cp+hq$. Si el lado derecho no es cero, los divisores enteros con signo dan $L^{O(\delta)}$ posibilidades para los dos factores, que fijan $r,s$ por $B\ne0$. Si es cero, reducir por $p,q$ fuerza $h=k=0$ porque $A,C$ son no nulos de módulo menor que $R$ y esos primos son distintos. Queda $AC+BE=0$. El primer factor cero implica $r=p$, $B=-C$, $E=A$. El segundo implica $s=q$, $B=A$, $E=-C$. Al menos una opción ocurre. Se conservan a lo sumo tres primos y dos enteros libres. Fijados estos datos, las cuatro frecuencias pertenecen cada una a un arco de $O(L^{2\delta})$ elementos, por reducción de los numeradores en las parejas adyacentes. El peso total es por tanto
$$
 \ll L^{O(\delta)} R^{-4}(P^2 H^6+ P^3 H^2)
 \ll L^{O(\delta)}(P^{10}/L^6+P^3/L^2).
$$

## 4. Retirar el corte y pasar a las filas

Los suavizados inferior y superior se aplican antes de quitar el centrado para calcular la traza, y el encajonamiento se usa solamente después de añadir las medias. El soporte cabe sin retorno cíclico para $|j|\le L$. El coste lineal por entrada se obtiene por sumación parcial con la discrepancia $O(1)$ de una clase y la variación $O(1)$ del producto de suavizados trasladados. La norma de Frobenius lo absorbe pues $P<L^{3/5}$. El error del término constante se controla con las dos masas recíprocas acotadas. El encajonamiento basta para la norma de operador usando vectores reales y separando sus signos, ya que el operador es real. La norma del cuarto momento solo domina el cuarto poder de la norma de operador y eso es exactamente lo que se usa en Markov. El factor adicional $L^{4\delta}$ se absorbe al escoger $\delta$ en función de $\epsilon$.

En el límite de exponentes, el número de excepciones es de exponente arbitrariamente cercano por arriba a
$$ (1-1/e)+\max(16/e-6,5/e-2)=15/e-5.$$
Para las familias adaptadas después de observar $j$, la pérdida de recorte se domina por la de las dos familias completas por positividad. La nota invoca (4) de saltos con y sin recorte y se limita a error absoluto $o(L)$, sin extender la conclusión de norma de operador a correcciones arbitrarias de masa pequeña. Esta distinción es necesaria y está bien recogida.
