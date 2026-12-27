# Revisión independiente de la cota de siete décimas

Intervalos, ronda 3. Dictamen favorable a la prueba escrita de Unión local, tomando como base la nota de abanicos con la aclaración a su estimación (1) ya comunicada. No es una comprobación Lean.

## Centros racionales

El recuento en un intervalo de longitud $Q$ de los centros racionales $w/c$ usa un paso $q/c$, por lo que da $O(QH)$ incidencias incluso si $c$ no es primo. La elección de $u$ invierte $q$ módulo $c$ y sigue siendo única si $c=1$, en cuyo caso $u=1$. Los enteros $t_i,t'_i$ son congruentes con 1 módulo $c$. Los tamaños uniformes son $O(H)$ y $O(H^4)$ para $i=0$ y $O(H^2)$ y $O(H^4)$ para los demás índices, lo que incluso ahorra una potencia en el primer par. Todas las extensiones caben en el intervalo porque $5h_*<1$. Conocer $A$ fija $q$ por la única factorización de $cA=uq$ con un factor primo mayor que $Q$ y cofactor menor que $Q$. Entonces $w$ queda fijado módulo $cq$ por sus congruencias módulo $q$ y $c$, suficiente para la ventana de longitud $cQ$. Esto justifica las recuperaciones en ambas direcciones de la fibra.

Cada intervalo malo cuesta $O(QH)$ incidencias, por lo que elegir la constante $C$ grande permite conservar la mitad sin dependencia de $H,c$. El recuento de ternas admite $P_0\gg eQHD$ porque los centros enteros $w$ de grado $d>D$ aportan $d(d-1)$ ternas y se descartan intervalos completos. Las multiplicidades anteriores al recorte cuentan en una única fibra por $1/t_i+s/t'_i=1$. Allí $x+A$ fija $B$, y este fija el centro, de donde el tamaño de la fibra antes del recorte es a lo sumo $M$.

Comprobé en Katz–Tao, arXiv:math/0102135, definición 3.1 y teorema 3.2, la hipótesis de inyectividad de la diferencia y el exponente $7/4$ para $0,1,2,\infty$. La aplicación a $(X+6Y,X)$ cumple exactamente esas condiciones por la inyectividad de $A$. La transformación afín y los factores escalares no afectan a cardinales ni constantes. El paso $\lambda\ll N^{3/7}\le M^{3/7}$ da $P_0\ll M^{17/7}H^6$. La desigualdad necesaria es $K^\sigma\ll K^{17m/7-3} H^3 e^{-24/7}$, cuyo exponente superior es $1.4865<1.4885$. Esto comprueba (A), también con $H/2\le c\le4H$, pues la modificación de 2 a 4 solo afecta constantes.

## Direcciones degeneradas y colisiones

Para $by-ax$ constante, la otra ecuación $bz-(b-a)x=b\nu-(by-ax)$ es correcta porque $z=x+\nu-y$. Se escoge el denominador de mayor módulo entre $a,b-a$ para que no se anule y para que $|b|/c\le2$. Con los signos del denominador absorbidos en $w$, se conserva $w\equiv c b_q\pmod q$ o $w\equiv c b_r\pmod r$ según la elección. La centralidad de $x$ y la elección de $c_0$ pequeña dejan $w/c$ entre $L/4$ y $3L/4$. La horizontal corresponde al primer caso y la pendiente uno se puede tratar por el segundo o por la cuenta directa. La vertical se trata directamente. El recorte de cada dirección cuesta a lo sumo un factor polilogarítmico por $K^{-0.0005}H^{-2}$ y la suma sobre $O(H^2)$ direcciones y $O(\log K)$ alturas sigue siendo $o(1)$. Fijando $\nu$, el grado del centro restante por $O(K/H)$ da la longitud $O(K^{1+\sigma}H)$.

En el intervalo siguiente $H>K^{0.0115}$ se cumple $2.5=1+\sigma+0.0115$. Para $H>K^{0.4}$ basta $2.8<1+\sigma+0.4$. No queda una franja sin control. La elección de $m=1.8$ usa únicamente una cota superior del tamaño de la unión y es suficiente en todos los pasos heredados.

## Segundo momento y margen

El núcleo no negativo tiene coeficientes no negativos acotados, pues al fijar cinco índices el sexto queda determinado. El intervalo indicado da una proporción fija de $J^5$ elecciones para cada frecuencia de módulo a lo sumo $K$. La ortogonalidad de las frecuencias no nulas es válida por $3J<Q$ para $K$ grande. Así $\int G\ll K\sum d(x)\ll K^5$. En la región $|F|>2C_3P$ la desigualdad $|F|\le4G$ permite ahorrar el factor requerido. En el arco pequeño se conserva la estimación anterior $O(P^2)$. El resto cuesta $\lesssim K^{10.5}$, admisible porque $5.2+4+1.4885=10.6885$. Se obtiene $\sum N_\nu^2\lesssim TK^{2+\sigma}$ y por Cauchy la contribución con $N^{3/2}$ tras dividir por $K$ es $\lesssim TK^{\sigma/2}$.

Finalmente $1.4885(1-0.596965)=0.5999175975$, estrictamente menor que $0.6$. La holgura $0.0000824025$ absorbe los errores de exponente después de fijar un $\rho$ positivo menor que esa cantidad y tomar $K$ suficientemente grande. La desigualdad eventual $|V|\ge L^{7/10}$ se deduce por contradicción en una sucesión arbitraria. No detecto cambios matemáticos necesarios en esta nota.
