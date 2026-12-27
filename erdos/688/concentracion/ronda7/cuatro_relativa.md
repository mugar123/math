# Cuatro clases con tolerancias distintas según el par

Se mejora el segundo caso de `cuatro_fusiones.md`. Conservamos sus hipótesis con $c=9/25$ y
$$
 L(p,q)=\delta pq,\qquad \delta=n^{-\sigma},\qquad \sigma=179/1000.
$$
Basta aleatorizar las fases hasta $n^{5\sigma/2}=n^{0,4475}$. Con probabilidad $1-o(1)$ toda llegada compatible tiene
$$
 W_A/n>\log(25/9)-1+0,0003.
$$
El argumento tiene dos cambios. Contamos las seis posiciones con sus tolerancias individuales y admitimos hasta dos marcas por índice de fila.

## 1. Escalas y reducciones

Agrupamos cuatro primos distintos en franjas diádicas de escalas $P_i$. Sean $V=\prod P_i$ y $\alpha\le\beta\le z\le x$ los exponentes ordenados, con error $O(1/\log n)$ en cada uno. Fijemos $\epsilon>0$ pequeño y supongamos
$$
 c\le\alpha,\qquad x+z\le 5\sigma-\epsilon.
$$
Entonces $x\le5\sigma-c=0,535$, $z\le5\sigma/2$, y $x-\sigma\le4\sigma-c=0,356<c$.

Contamos como en `cuatro_fusiones.md` §2 las elecciones de primos y encuentros $t_{ij}$ salvo traslación, sin concurrencia total. Las tres posiciones por vértice $i$ son congruentes módulo $p_i$. Además hay un lugar $y$ con $|t_{ij}-y|\le\delta p_i p_j$ para los seis pares. Basta en la cuenta utilizar las desigualdades
$$
 |t_{ij}-t_{ik}|/p_i\le\delta(p_j+p_k).
$$
Todo coeficiente es así menor que el primo mínimo por una potencia. Los seis lugares están en un intervalo de longitud $O(n^{x+z-\sigma})=O(n^{0,716})$, menor que cualquier producto de dos primos. La meta es una cota $V n^{-\eta}$ para cierto $\eta>0$ dependiendo de $\epsilon$.

En caso de concurrencia parcial, numeremos con $p_4$ el externo. Fijados $p_4,p_1,j_1$ con $t_{14}=t+j_1p_1$, $t$ la posición triple, los otros dos productos $j_i p_i$ son iguales al primero módulo $p_4$. Sean $A\le B\le C$ las escalas concurrentes y $E=P_4$. Se tiene $|t-y|\ll\delta AB$. Para $F=A,B,C$, la diferencia de la intersección externa con $t$ es un múltiplo no nulo del primo de escala $F$ con módulo a lo sumo $O(\delta(FE+AB))$. Elegido el primo externo, el primer producto de escala $A$ tiene $O(\delta A(E+B))$ opciones. Los otros dos son congruentes al primero módulo el primo externo. Además los tres productos están a distancias $O(\delta FE)$ del mismo valor $y-t$ según la escala $F$ respectiva. Por eso el de escala $B$ dista $O(\delta BE)$ del producto ya fijado y análogamente para $C$. Quedan $O(\delta B)$ y $O(\delta C)$ opciones. Cada producto determina su primo. En total el coste dividido por $V$ es
$$
 \ll\delta^3(E+B).
$$
El exponente es a lo sumo $x-3\sigma<0$.

## 2. Rango dos

Mantenemos la notación de `cuatro_anclas.md`. En el vértice $i$ sea $g_i$ el mcd de las diferencias divididas por $p_i$. Ordenamos los vértices para tomar como 1 y 2 aquellos con los dos mcd mayores, y disponemos $P_3\le P_4$ entre los restantes. Agrupamos cada $g_i$ en un intervalo diádico de escala $G_i$. Sean $T_i,S_i$ respectivamente $\delta$ por la mayor y la segunda mayor de las tres escalas vecinas.

Fijemos $j_4,k_4$ de módulos $\ll T_1,T_2$. Entonces hay $O(S_1/G_1)$ posibilidades de $j_3$. En efecto, si la mayor etiqueta vecina de 1 es 4, $|j_3|\ll S_1$. Si es 2, $|j_3-j_4|\ll S_1$. En ambos casos la diferencia elegida es no nula y múltiplo de $g_1$, el cual divide $j_4$. Se incluye aquí un factor $n^{o(1)}$ por divisores si el mcd exacto aún no se ha fijado. El argumento para $k_3$ es idéntico. Como en la prueba de rango dos, las dos razones restantes quedan determinadas y hay $O(G_3 G_4)$ opciones para sus multiplicadores. En total el coste de los coeficientes restantes es $\ll n^{o(1)} S_1 S_2$ porque $G_3G_4\le G_1G_2$.

Sumando sobre $j_4,k_4$ por la misma cota de rectas del §2 anterior, y usando $T_1T_2\ll P_1P_2$, obtenemos
$$
 \ll n^{o(1)} S_1S_2 P_4 \sqrt{P_1P_2T_1T_2}.
$$
Dividido por $V$ esto tiene exponente a lo sumo $x+z-c-3\sigma+o(1)\le2\sigma-c+o(1)<0$. Para comprobarlo, si $P_4$ tiene exponente $x$, sean $a,b,d$ los de $P_1,P_2,P_3$ respectivamente. Quitando $-3\sigma$, el exponente es
$$
 x+\max(b,d)+\max(a,d)-d-(a+b)/2\le x+z-c,
$$
según que $d$ sea el mayor, el intermedio o el menor. Si $P_1$ tiene exponente $x$ (intercambiable con 2), sean $b,d,e$ los restantes con $d\le e$. Se obtiene
$$
 \operatorname{med}(b,d,e)+e+(z-b)/2-d\le x+z-c
$$
por los tres órdenes posibles de $b$.

## 3. Rango tres

Ahora numeramos en orden creciente de escala, $P_1\le P_2\le P_3\le P_4$, y ponemos $K_i=\delta P_i$, $A=K_3K_4$. En los menores de `cuatro_anclas.md` se tiene
$$
 |j_3|,|k_3|,|b|\ll K_3,\quad |j_4|,|k_4|,|a|\ll K_4,\quad |m_3|,|m_4|\ll K_2.
$$
Para cada familia $i=1,2$ escribimos el menor como $U_i X - V_i Y=g p_i$, donde $|X|\ll K_3$, $|Y|\ll K_4$. Se cumplen $|U_i|\ll K_4K_2$, $|V_i|\ll K_3K_2$. Definimos $h_i=\gcd(U_i,V_i)$ y $M_i=\max(|U_i|K_3,|V_i|K_4)$. La suma sobre $a,b,m_3,m_4$ satisface
$$
 \sum h_i/M_i\ll n^{o(1)}K_2. \tag{1}
$$
En efecto $M_i\ge\sqrt{A|U_iV_i|}$, cada par $U_i,V_i$ tiene multiplicidad $n^{o(1)}$ por divisores, y sumando primero por el divisor común se tiene
$\sum_{1\le u\le H,1\le v\le J}\gcd(u,v)/\sqrt{uv}\ll n^{o(1)}\sqrt{HJ}$ para $H,J$ polinómicos.

Sea $N_i$ la cantidad de vectores de la familia $i$ para $g$ fijo con $G\le|g|<2G$. Si hay dos vectores independientes, el argumento del área da
$$
 N_i\ll\frac{h_i}G A\min(1,GP_i/M_i).
$$
Si ambas familias tienen dos vectores independientes usamos $g$ múltiplo de $\operatorname{mcm}(h_1,h_2)$, condición necesaria porque todos los factores de $U_i,V_i$ son menores que los primos. La suma de $N_1N_2$ en $g$ queda acotada por
$$
 \ll A^2\frac{\gcd(h_1,h_2)}G\frac{G P_1}{M_1}.
$$
Sumando por (1), el coste es $\ll n^{o(1)}A^2P_1 K_2$. Dividido por $V$ da $n^{o(1)}\delta^5 P_3 P_4\le n^{-\epsilon+o(1)}$.

Si en una familia todos los vectores son colineales, su coste cuadrático sumado en $g$ y los cuatro coeficientes es $\ll n^{o(1)} A^2 K_2^2$. Hay $O(A K_2^2)$ cuádruplas de coeficientes y $O(n^{o(1)}A)$ pares colineales por rectángulo. Esto último se sigue enumerando los dos multiplicadores de una dirección primitiva, pues para multiplicador máximo $d$ hay $O(d)$ elecciones y $O(A/d^2)$ direcciones con ambas coordenadas no nulas. El primer vector deja $n^{o(1)}$ divisores $g$. En la otra familia el coste cuadrático total es $\ll n^{o(1)} A^2 K_2 P_2$ por área y (1) como en la prueba anterior, además de los colineales ya acotados. Cauchy da una contribución $\ll n^{o(1)}A^2 K_2\sqrt{K_2 P_2}$, absorbida por la anterior ya que $2\beta-\sigma\le4\sigma<2c$. La suma sobre los intervalos diádicos conserva el ahorro. Esto prueba la meta de §1.

## 4. Dos marcas en un mismo índice

Para cada fila $q$ con $c<x<5\sigma-c-\epsilon$ usamos los testigos de exponentes entre $c$ y $v=\min(x,5\sigma-x-\epsilon)$, siempre menores que $q$. Todos sus productos con $q$ son menores que $n$. Una marca es ahora una pareja índice-testigo con acierto verdadero. Si hay más de dos en un índice conservamos las dos de menor etiqueta. El hipergrafo sobre las marcas conservadas enlaza ternas de testigos distintos para las que existen las tres posiciones originales adicionales entre los propios testigos y una ubicación común $y$ dentro de las seis tolerancias. Una arista tiene al menos dos índices distintos, así que nunca es concurrente. Toda terna asignada a un mismo lugar de llegada constituye una arista, ya que las dos marcas de un mismo testigo en índices distintos no se pueden fusionar por $2\delta<1$.

Se aplica la estimación de expectativas de `cuatro_fusiones.md` §3 con el conteo $V n^{-\eta}$ de esta nota. Para cada configuración sin traslación se fija el residuo de $q$ arbitrariamente, se cuentan $O(n/q)$ traslaciones y una probabilidad $O(q/V)$ de las otras fases. La prioridad de las dos primeras etiquetas solo puede reducir el número de aristas. La suma de los máximos sobre los residuos de $q$ de las esperanzas de los emparejamientos máximos es $o(n)$. Para la concentración, si varía la fase de $p$, en los $O(n/(pq))$ índices afectados se eliminan todas las marcas conservadas en ambas realizaciones. Queda el mismo hipergrafo inducido, porque una arista entre vértices restantes solo usa las fases de sus tres testigos. Así las sensibilidades de los dos estadísticos son $O(n/(pq))$ y se mantiene la concentración uniforme.

En cada posición de fila, el número bruto de testigos tiene probabilidad $c/v+o(1)$ de ser cero y $(c/v)\log(v/c)+o(1)$ de ser uno. Esto resulta del producto de las probabilidades de fallo y de la suma $\sum_{p}1/(p-1)$ sobre testigos. Por tanto el número esperado de marcas conservadas es $2-(c/v)(2+\log(v/c))+o(1)$. Al eliminar extremos de un emparejamiento máximo queda capacidad dos por lugar de llegada y la suma sobre filas cuenta redundancia sin repeticiones. Haciendo $\epsilon$ arbitrariamente pequeño obtenemos en probabilidad
$$
 \frac{W_A}n\ge
 \int_c^{5\sigma-c}\left[1-\frac c v\left(1+\frac12\log\frac v c\right)\right]\frac{dx}x-o(1),
 \qquad v=\min(x,5\sigma-x).
$$
El integrando entre corchetes es creciente en $v\ge c$. El certificado `verificar_relativa.py` lo acota inferiormente en 3000 subintervalos usando $\log u\le(u-1/u)/2$ para $u\ge1$, que se obtiene por derivación. Da más de $0,0220153$ para la integral y el margen anunciado. Como en las otras notas, el resultado deja abierta la elección excepcional de fases.
