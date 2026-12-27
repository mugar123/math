# Cuadrados con multiplicidad cúbica mediante mezcla en pares

Borrador interno del 27 de diciembre de 2026. La cota es parcial para Erdős 810. Se permite que el operador de pares tenga muchos invariantes no constantes, como ocurre en las tablas de multiplicación de grupos.

## Enunciado

Considérese una sucesión de grafos bipartitos con partes de tamaño $n\to\infty$, ambas identificadas con $X$. Sea $f:X^2\to\{0,1\}$ la matriz de adyacencia, de densidad $d=\mathbb E f$, con coloración propia en $m$ colores. Para cada color $z$ se ha extendido su emparejamiento a una permutación $\pi_z$ de $X$. Sea $a_z(x)$ el indicador de que la celda $(x,\pi_z x)$ realmente tiene color $z$. Escribimos $\nu=m/n$ y suponemos que $d$ está acotada inferiormente por una constante positiva y $\nu$ superiormente por una constante. En particular $d\le\nu$. Todas las esperanzas son uniformes y los espacios de funciones llevan la norma $L^2$ normalizada.

Supongamos que hay un grupo transitivo finito $\Gamma\le\operatorname{Sym}(X)$ que contiene las permutaciones de color. Sobre $X^2$ actúa por $g(u_1,u_2)=(g u_1,g u_2)$. Para funciones en $X^2\times X^2$ definamos

$$
 T F(U,V)=\mathbb E_z F(\pi_z^{-1}V,\pi_z U),
 \qquad
 T_0 F(U,V)=\mathbb E_{g,h\in\Gamma} F(g V,h U).
$$

En $T_0$ las dos permutaciones son independientes. Sea $D$ la menor dimensión de un constituyente irreducible complejo no trivial de la representación de permutación de $\Gamma$ en $\mathbb C^X$.

**Teorema.** Si $D\to\infty$ y $\lambda=\|T-T_0\|_{2\to2}\to0$, entonces

$$
 \sum_{z,x,y} a_z(x)a_z(y) f(x,\pi_z y)f(y,\pi_z x)
 \ \ge\ (d^6/\nu^3-o(1))n^3 .
 \tag{1}
$$

Los sumandos con $x=y$ son a lo sumo $n^2$. Los demás cuentan rectángulos con color repetido en una diagonal. Un solo rectángulo se cuenta a lo sumo cuatro veces.

**Caso de grupos.** Sea $G$ un grupo finito de orden $n$ y sea $D_G$ la menor dimensión de una representación compleja irreducible no trivial de $G$. Si $D_G\to\infty$, todo subconjunto de densidad $d>0$ de la tabla de multiplicación contiene al menos $(d^6-o(1))n^3$ rectángulos orientados con igualdad de productos en la diagonal señalada. En efecto se pueden invertir las etiquetas de las filas y usar como color $z$ el producto $y x^{-1}$ de la columna por la fila invertida, intercambiando antes los nombres de los ejes si hace falta. Se tiene $m=n$ y $\pi_z x=zx$. Aquí $\Gamma$ es la acción regular izquierda del grupo y $D=D_G$. Más abajo se verifica $\lambda\le 1/D_G$.

## 1. Dos hechos elementales de representación

Para una representación unitaria finita $\rho$ sin constituyentes de dimensión menor que $D$, la ortogonalidad de Schur da

$$
 \mathbb E_{g\in\Gamma}|\langle v,\rho(g)w\rangle|^2
 \le \|v\|^2\|w\|^2/D.
 \tag{2}
$$

En efecto, al descomponer en irreducibles, en cada copia de dimensión $d'$ la norma $L^2$ del coeficiente matricial es $\|v_i\|\|w_i\|/\sqrt{d'}$. La desigualdad triangular seguida de Cauchy–Schwarz sobre las copias basta. Usaremos (2) en el subespacio de media cero de $\mathbb C^X$, donde la transitividad excluye vectores fijos.

Para una función real $c:X\to[-1,1]$ se deduce

$$
 \mathbb E_{u,v\in X}
 \left|\mathbb E_{g\in\Gamma} c(gu)c(gv)-(\mathbb E c)^2\right|
 \le D^{-1/2}.
 \tag{3}
$$

En efecto, si $c_0=c-\mathbb E c$, la expresión entre valores absolutos es $\mathbb E_g c_0(gu)c_0(gv)$. Al elevar al cuadrado y promediar en $u,v$ obtenemos $\mathbb E_k |\langle c_0,c_0\circ k\rangle|^2\le1/D$ por (2).

## 2. El residuo en uno de los dos cruces

Para $B:X^2\to[-1,1]$ escribamos

$$
 \|B\|_{\Box}^4=\mathbb E_{U,V\in X^2} F_B(U,V),
 \qquad F_B(U,V)=\prod_{i,j=1}^2 B(U_i,V_j).
$$

También definimos $\|B\|_\square=\sup_{I,J\subset X}|\mathbb E_{x,y} 1_I(x)1_J(y) B(x,y)|$. Se tiene $\|B\|_{\Box}^4\le4\|B\|_\square$, fijando $U_2,V_2$ y usando niveles de funciones acotadas con signo.

Sean $B,C:X^2\to[-1,1]$ y $b_z,c_z:X\to[-1,1]$ arbitrarios. Se cumple

$$
 \left|\mathbb E_{z,x,y} b_z(x)c_z(y)B(x,\pi_z y)C(y,\pi_z x)\right|^4
 \le 4\|B\|_\square + D^{-1/2}+\lambda .
 \tag{4}
$$

Para cada $z$, dos aplicaciones de Cauchy–Schwarz acotan la cuarta potencia por la cuarta potencia de la norma de caja del núcleo $K_z(x,y)=B(x,\pi_z y)C(y,\pi_z x)$. Usando Jensen para $z$, el lado izquierdo de (4) es a lo sumo

$$
 \mathbb E_{z,U,V} F_B(U,\pi_z V) F_C(V,\pi_z U)
 =\langle F_B, T F_C\rangle .
$$

La igualdad usa el cambio de variable $V\gets\pi_z V$. Sustituir $T$ por $T_0$ cuesta a lo sumo $\lambda$. Sea $P$ el promedio de la acción de $\Gamma$ en un par. Puesto que $T_0$ promedia ambos pares independientemente, $T_0 F_C$ es invariante en $V$ y tiene valor absoluto a lo sumo uno. Por tanto

$$
 |\langle F_B,T_0 F_C\rangle|
 \le \mathbb E_{U,V}|\mathbb E_{g\in\Gamma} F_B(U,gV)|.
$$

Para cada $U$ fijo aplíquese (3) a $c(v)=B(U_1,v)B(U_2,v)$. El último miembro es a lo sumo

$$
 D^{-1/2}+\mathbb E_U(\mathbb E_v B(U_1,v)B(U_2,v))^2
 =D^{-1/2}+\|B\|_{\Box}^4.
$$

Esto demuestra (4). Por simetría también se puede controlar el segundo cruce en lugar del primero.

## 3. Mezcla de rectángulos ordinarios

Sean $I,J\subset X$, $\alpha=|I|/n$, $\beta=|J|/n$, $q_z=\mathbb E_x1_I(x)1_J(\pi_z x)$. Entonces

$$
 \mathbb E_z |q_z-\alpha\beta|\le (D^{-1}+3\lambda)^{1/2}.
 \tag{5}
$$

El promedio y el segundo momento de $q_z$ difieren en a lo sumo $\lambda$ de sus análogos para $g$ uniforme en $\Gamma$. Para el segundo momento basta tomar en la definición de $T$ una función dependiente sólo de $V$, con valor $1_J(V_1)1_J(V_2)$, y multiplicar por $1_I(U_1)1_I(U_2)$ antes de integrar. Para el primer momento se omiten las segundas coordenadas. Bajo la medida uniforme de $\Gamma$ el promedio es $\alpha\beta$ y la varianza es a lo sumo $1/D$ por (2) aplicado a los indicadores centrados. Al expandir el cuadrado de $q_z-\alpha\beta$ se obtiene (5).

## 4. Aproximación por particiones y desigualdad positiva

Fijemos $\eta>0$. El lema débil de regularidad da particiones $I_i$ de las filas y $J_j$ de las columnas con $O_\eta(1)$ partes no vacías y tales que, si $H_{ij}$ es el promedio de $f$ en $I_i\times J_j$, su extensión escalonada $H$ satisface $\|f-H\|_\square\le\eta$. Para ver la versión necesaria, cada rectángulo que viole la desigualdad permite refinar ambas particiones y aumentar en más de $\eta^2$ la energía del promedio condicional, que está acotada por uno.

Denotemos por $\Lambda$ el lado izquierdo de (1) dividido por $mn^2$. Por (4) aplicada sucesivamente a los dos cruces,

$$
 \Lambda\ge \mathbb E_{z,x,y}
 a_z(x)a_z(y) H(x,\pi_z y)H(y,\pi_z x)
 -2(4\eta+D^{-1/2}+\lambda)^{1/4}.
 \tag{6}
$$

Definamos $\alpha_i=|I_i|/n$, $\beta_j=|J_j|/n$ y

$$
 r_z(i,j)=\mathbb E_x a_z(x)1_{I_i}(x)1_{J_j}(\pi_z x),
 \quad
 R_z(i,j)=\min\{1,r_z(i,j)/(\alpha_i\beta_j)\}.
$$

Al truncar se pierde una masa media a lo sumo $O_\eta(1)(D^{-1}+3\lambda)^{1/2}$ por (5), pues $a_z\le1$. Como cada arista está asignada a un color único, se tiene exactamente

$$
 \mathbb E_z r_z(i,j)=\nu^{-1}\alpha_i\beta_j H_{ij}.
 \tag{7}
$$

En lo que sigue los índices $i,k$ se eligen de manera independiente con pesos $\alpha$, y $j,l$ de manera independiente con pesos $\beta$. Por positividad, el primer término derecho de (6) es al menos

$$
 \mathbb E_{z,i,k,j,l} R_z(i,j)R_z(k,l) H_{il}H_{kj}.
$$

Para cada $z$ el promedio es el mismo intercambiando $j$ y $l$. La desigualdad aritmético-geométrica aplicada a las dos formas del integrando lo acota inferiormente por

$$
 \mathbb E_{i,k,j,l}\prod_{a\in(i,k),\ b\in(j,l)}
 \sqrt{R_z(a,b)H_{ab}}
 \ \ge\ (\mathbb E_{i,j}\sqrt{R_z(i,j)H_{ij}})^4
 \ \ge\ (\mathbb E_{i,j}R_z(i,j)\sqrt{H_{ij}})^4 .
$$

El producto lleva cuatro factores con multiplicidad. La primera desigualdad es Cauchy–Schwarz dos veces y la segunda usa $0\le R_z\le1$. Promediando por Jensen en $z$ y usando (7) y la cota de truncamiento, el primer término derecho de (6) es al menos

$$
 \left(\nu^{-1}\mathbb E_{i,j} H_{ij}^{3/2}
       -O_\eta(1)(D^{-1}+3\lambda)^{1/2}\right)_+^4
 \ge \left(\nu^{-1}d^{3/2}
       -O_\eta(1)(D^{-1}+3\lambda)^{1/2}\right)_+^4.
$$

Primero se toma el límite con $\eta$ fijo y después $\eta\downarrow0$. Así $\Lambda\ge d^6/\nu^4-o(1)$, lo cual da (1).

## 5. Verificación para la acción regular de un grupo

Para $X=G$ y $\pi_z x=zx$, parametrícense los pares por $U=(p,pa)$ y $V=(q,qb)$. Bajo $(U,V)\mapsto(z^{-1}V,zU)$ los parámetros $a,b$ se intercambian y las primeras coordenadas pasan a $(z^{-1}q,zp)$. En cada fibra, prescindiendo del intercambio unitario de los parámetros, $T$ se reduce a

$$
 (K\phi)(p,q)=\mathbb E_{z\in G}\phi(z^{-1}q,zp),
$$

mientras $T_0$ promedia las dos primeras coordenadas. Sea $\rho,\sigma$ un par de representantes irreducibles unitarios de $G$. La ortogonalidad de Schur da

$$
 K(\rho_{ij}\otimes\sigma_{kl})(p,q)
 =\begin{cases}
 0,& \rho\ne\sigma,\\
 (\dim\rho)^{-1}\rho_{il}(p)\rho_{kj}(q),&\rho=\sigma .
 \end{cases}
$$

Con la normalización ortonormal de los coeficientes el operador permuta los índices con el factor indicado. Salvo el coeficiente constante todos los factores son a lo sumo $1/D_G$. Por tanto $\lambda\le1/D_G$. Al separar también los pares con coordenadas repetidas no se necesita ningún término de error adicional.

## 6. Relación con el trabajo anterior

- [Solymosi, The (7,4)-conjecture in finite groups, teorema 5](https://arxiv.org/abs/1309.0133) fuerza la existencia del rectángulo en cualquier grupo finito. Su comentario final plantea la cuestión de una multiplicidad cúbica. Aquí se obtiene esa multiplicidad para $D_G\to\infty$.
- El [hilo 879 de Davis y Codex](https://github.com/1337isnot1337/solved-conjectures/issues/879#issuecomment-7635818366), comentario del 11 de diciembre de 2026 sobre la cadena de Eberhard, Manners y Mrazović, ya propone emplear la norma de caja del producto de dos cruces y el operador de dos coordenadas. Allí se exige norma pequeña en todo el espacio de media cero de los pares con coordenadas distintas. Esa hipótesis falla en todas las tablas de grupo de orden mayor que dos, porque la diferencia interna $p^{-1}q$ se conserva y el intercambio sólo permuta los dos parámetros de diferencia.
- El tratamiento de los invariantes por (3), la condición relativa $T-T_0$ y el paso positivo a $d^6/\nu^3$ son las partes que se deben contrastar con posibles antecedentes adicionales. No se afirma prioridad bibliográfica.
