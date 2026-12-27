# Un residuo de los cruces que sobrevive a pocos octaedros

27 de diciembre de 2026. Ejemplo para evaluar la [reducción por las dos proyecciones](proyecciones.md). La tabla construida **no** es arcoíris. Prueba que en la rama con $O(n^4)$ octaedros ordinarios no se puede sustituir sin más cada cruce por la densidad de su soporte, incluso con un soporte que converge en norma de corte a una constante y con cuarta traza acotada.

## 1. Construcción

Fijamos $p=7$ y $S=\{0,1,3\}\subset\mathbb F_p$. Se tiene $s+h,s-h\in S$ para $s\in S$ únicamente cuando $h=0$. Escribimos $\rho=|S|/p=3/7$. Tomamos $F=\mathbb F_{Q}$ para $Q=p^m$, con $m\ge3$ impar creciendo, y $\operatorname{Tr}:F\to\mathbb F_p$ la traza absoluta. Filas y columnas tienen cardinalidad $n=Q-Q/p$. Las filas son los $x\in F$ con $t=\operatorname{Tr}(x)\ne0$ y las columnas son cualesquiera $n$ elementos de $F\setminus\mathbb F_p$. Se marca exactamente la posición $(x,y)$ cuando

$$
                        \operatorname{Tr}(xy)\in S.
$$

Para $z\in F^\times$ definimos

$$
                 L_z x=z x^p-(zx)^{p^{m-1}}.
$$

Es lineal sobre $\mathbb F_p$ y antiautoadjunta para el emparejamiento $\operatorname{Tr}(xu)$, ya que

$$
       \operatorname{Tr}(u L_z x)=\operatorname{Tr}(z(ux^p-xu^p)).
$$

Para $x\ne0$, el núcleo en la variable $z$ está dado por $z\in\mathbb F_p x^{-(p+1)}$, elevando $L_z x$ a $p$. Por tanto la aplicación de $z$ en $L_zx$ tiene como imagen todo el hiperplano $\operatorname{Tr}(xy)=0$, pues el emparejamiento es no degenerado. Para $z\ne0$, el núcleo en la variable $x$ tiene tamaño $p$ al ser $m$ impar. Basta notar que $x\mapsto x^{p^2-1}$ tiene núcleo multiplicativo de tamaño $p-1$ y la ecuación no nula pide $x^{p^2-1}=z^{1-p}$, que pertenece a la imagen.

En cada posición marcada, sea $s=\operatorname{Tr}(xy)$. Elegimos arbitrariamente $z$ tal que

$$
                        y=L_z x+s/t.
$$

Existe porque $\operatorname{Tr}(x(y-s/t))=0$, y es no nulo al haber excluido $\mathbb F_p$ de las columnas. Para cada $z\ne0$ elegimos una forma lineal $\psi_z:F\to\mathbb F_p$ no nula en la recta $\ker L_z$. Usamos como color

$$
                         (t,s,z,\psi_z(x)).
$$

Esto da a lo sumo $(p-1)|S|(Q-1)p\le p^2|S|n$ colores. Para un color fijo, $x$ determina $y$ y la igualdad de $y$ para dos filas obligaría a que la diferencia perteneciese a $\ker L_z\cap\ker\psi_z=\{0\}$. La tabla es propia.

## 2. Predicción de mezcla y valor real

La matriz de ocupación $A$ verifica $\|A-\rho\mathbf 1\|_{\mathrm{op}}=O_p(\sqrt n)$ con norma de operador euclídea. En efecto, por inversión de Fourier en $\mathbb F_p$, la matriz centrada es combinación de $p-1$ restricciones de matrices de caracteres de la forma $e^{2\pi i a\operatorname{Tr}(xy)/p}$ con $a\ne0$. Por no degeneración de la traza, sobre el cuerpo entero tienen norma $\sqrt Q$. En particular, la densidad es $\rho+O_p(n^{-1/2})$ y la desviación respecto de la constante en norma de corte normalizada es $O_p(n^{-1/2})$.

Para un color $i=(t,s,z,j)$ escribimos $D_i$ para su dominio de filas. Si $x,u\in D_i$, las trazas de las dos posiciones cruzadas son

$$
     s+\operatorname{Tr}(x L_z u),\qquad s-\operatorname{Tr}(x L_z u).
$$

Se marcan ambas si y sólo si $\operatorname{Tr}(x L_z u)=0$. Para cualquier subconjunto $D$ de filas se cumple, uniformemente en $z\ne0$,

$$
   \#\{x,u\in D:\operatorname{Tr}(x L_z u)=0\}
                =|D|^2/p+O_p(\sqrt Q\, |D|).
$$

Se usa de nuevo Fourier, ahora para la forma bilineal $\operatorname{Tr}(xL_z u)$. Cada matriz de un carácter no trivial de esta forma tiene norma $\sqrt{pQ}$, pues su producto con la adjunta vale $Q$ cuando la diferencia de índices está en $\ker L_z$ y cero en otro caso.

Al sumar en $i$, el error es $O_p(n^{5/2})$. Se tiene $\sum_i |D_i|^2=\Theta_p(n^3)$ por Cauchy–Schwarz y el tamaño de la paleta. Excluir las parejas $x=u$ cuesta $O(n^2)$. Por tanto la proporción real de parejas distintas de un mismo color con ambos cruces marcados es

$$
                        1/7+O(n^{-1/2})
$$

en vez del valor de mezcla $\rho^2=9/49$. Hay un déficit de $2/49+o(1)$. Un cruce individual sí tiene proporción $3/7+O(n^{-1/2})$, por la misma prueba de Fourier con las tres trazas admisibles. Estas estimaciones valen para toda elección inicial de los representantes $z$.

## 3. Pocos octaedros ordinarios

Para cuatro colores fijos, sean $a,b,d,e$ sus parámetros no nulos $z$, en la disposición

$$
                \begin{pmatrix}a&d\\b&e\end{pmatrix}.
$$

Las dos filas $x,u$ determinan las dos columnas del rectángulo. La igualdad de cada columna impone $L_a x-L_b u=\alpha$ y $L_d x-L_e u=\beta$, con $\alpha,\beta$ fijos por los colores. Elevando a $p$ resulta

$$
 \begin{aligned}
    a^p x^{p^2}-b^p u^{p^2}-ax+bu&=\alpha^p,\\
    d^p x^{p^2}-e^p u^{p^2}-dx+eu&=\beta^p.
 \end{aligned}
$$

Si $ae\ne bd$, se pueden despejar $x^{p^2},u^{p^2}$ como expresiones afines en $x,u$. Si en la primera aparece $u$, se despeja $u$ como polinomio de grado $p^2$ en $x$ y se sustituye en la segunda, de grado $p^4$ y término principal no nulo. Si no aparece, la primera ya limita $x$ a $p^2$ valores y la segunda permite para cada uno a lo sumo $p^2$ valores de $u$. En ambos casos hay $O_p(1)$ rectángulos con esa lista de colores.

Si $ae=bd$, sean $d=\lambda a,e=\lambda b$. Al restar $\lambda^p$ veces la primera ecuación de la segunda, resulta $(\lambda^p-\lambda)(ax-bu)=\beta^p-\lambda^p\alpha^p$. Cuando $\lambda\notin\mathbb F_p$, podemos despejar $u=(a/b)x+\gamma$. El coeficiente de $x^{p^2}$ en la primera ecuación queda $a^p-b^p(a/b)^{p^2}$, que no se anula salvo si $a/b\in\mathbb F_p$, pues $(a/b)^p=(a/b)^{p^2}$ implica que $a/b$ es fijo por Frobenius.

Sólo quedan las excepciones con $ae=bd$ y, además, $\lambda\in\mathbb F_p$ o $a/b\in\mathbb F_p$. Son $O_p(n^2)$ cuádruplas de colores, incluyendo la elección acotada de los otros parámetros. Para cada una hay a lo sumo $n$ rectángulos por ser propia la tabla. Sumando los cuadrados de los recuentos se obtiene $O_p(n^4)$ octaedros ordinarios.

La [fórmula de la cuarta traza](latentes.md) da entonces $\operatorname{tr}(T^4)=O_p(1)$ para el operador de cruces. Por el apartado 2 de [proyecciones.md](proyecciones.md), el máximo de la masa capturada por dos gráficos es $o(n^3)$. Así persiste un residuo de orden constante incluso con estas dos cotas. El mecanismo es una inversión del signo en una etiqueta común de las dos posiciones, con centro dependiente del color de la diagonal. El ejemplo deja $\Theta(n^3)$ rectángulos de color repetido y por tanto no impide una posible cota inferior positiva más débil que la de mezcla.

## Comprobación finita

El programa determinista [verifica_desfase.py](verifica_desfase.py) toma $m=3$ y el cuerpo $\mathbb F_7[t]/(t^3-2)$, y en cada posición usa el primer $z$ permitido según la numeración de sus coeficientes. Verifica los dominios de los colores y la relación de las dos trazas en todas las parejas de cada color. La [salida](verificacion_desfase.txt) se obtiene con `python3 -B verifica_desfase.py` y NumPy. Este único orden comprueba las identidades de la construcción. Las cotas asintóticas se han justificado por separado.
