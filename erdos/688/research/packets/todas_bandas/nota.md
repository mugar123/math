# B-220 · Qué se conserva del argumento de redondeo

Orquestador, revisión de integración sobre el informe de Opus. Se solicitó 5.6 y el [registro](registro.json) de la interfaz indica también 5.5 y 5. El [original](informe.md) se conserva como evidencia de autor. **Contiene igualdades y afirmaciones de novedad que no adopto.** Esta nota especifica la formulación enviada al segundo lector. Quedan fuera de la propuesta las sugerencias del §7 del original.

## 1. Identidad exacta y clases asignadas

Para $I=[1,n]\cap\mathbb Z$, $P$ un conjunto finito de primos, $q_p=\lfloor n/p\rfloor$, $r_p=n-pq_p$ y las clases tomadas en $0,\ldots,p-1$, la clase elegida recorre $q_p+\eta_p$ puntos, $\eta_p=1_{1\le a_p\le r_p}$. Si $p\mid n$ no hay clase larga. Sean $W=\sum(D-1)_+$, $V=\#\{D=0\}$, $N=\sum\eta_p$. Se tienen las **igualdades**
$$
   B_P:=n-\sum_{p\in P}q_p=N-W+V,\qquad
   W-V=n\left(\sum_{p\in P}1/p-1\right)+
          \sum_{p\in P}(\eta_p-r_p/p).                       \tag{1}
$$
La segunda no autoriza a eliminar el primer término al corte $1/e$. La suma recíproca de cualquier conjunto no vacío de primos distintos no es un entero. Basta multiplicar por el producto y reducir módulo cualquiera de ellos.

Algo más útil que contar clases largas es contar **clases enteramente asignadas**. Asignemos cada punto cubierto a uno solo de sus primos, de forma arbitraria, y sean $E_p$ las fibras disjuntas resultantes. Entonces
$$
 \#\{p:|E_p|=q_p+1\}
   = B_P-V+\sum_p(q_p-|E_p|)_+.                              \tag{2}
$$
En efecto $\sum_p(|E_p|-q_p)=B_P-V$ y los sumandos positivos valen uno. La clase entera asignada no tiene por qué ser exclusiva antes del reparto. Para cualquier conjunto $Z\subseteq I$, la suma de las clases que pasan por $Z$ y son enteramente asignadas en el sentido de (2) es como máximo $|Z|$, por disjunción. Si se escribe $T=\{p\in P:p>\sqrt n\}$, por tanto,
$$
 \#\{p\in T:1\le a_p\le r_p,\ (a_p+p\mathbb Z)\cap Z=\varnothing,
                 |E_p|=q_p+1\}\ \ge B_P-V-|Z|-|P\setminus T|. \tag{3}
$$
Esto admite mezclar clases cero, centros en el intervalo y elecciones sin esas restricciones. El conjunto $Z$ se puede elegir al final. Para las pérdidas se tiene exactamente $W=W_A+W_T+|U_A\cap U_T|$ si $A=P\setminus T$ y $U$ denota el soporte sin multiplicidad. El coste $M$ de [B-210](../primera_lean/informe.md) se controla mediante $M+W_A\le W$. No se identifica $M$ con el cardinal de la intersección.

## 2. Constantes y escalas

Fijado $\xi\in\mathbb R$, sea $P=(e^\xi n^{1/e},n]\cap\mathbb P$, $L=\log n$, $Q=n/L$. Es la convención del [§1 de B-109](../huecosaltos/informe.md), diferente del parámetro aditivo de exponente en [B-106](../perfil/informe.md). Entonces
$$
  B_P=(1-\gamma+e\xi)Q+O_\xi(Q/L),\quad
  W-V\le(\gamma-e\xi)Q+O_\xi(Q/L).                          \tag{4}
$$
En efecto el teorema de los números primos con resto clásico y suma parcial dan $n\sum_P1/p=n-e\xi Q+O_\xi(Q/L)$. El cálculo del §2 del original da $\sum_P\{n/p\}=(1-\gamma)Q+O(Q/L)$, sustituyendo el error relativo en el bloque $k$ por $O(\log(k+1)/L)$, incluido $k=1$. Los sumandos del término principal son positivos de orden $1/k^2$. Primero se suma hasta $\lfloor L\rfloor$ y la cola discreta se acota por $\pi(n/\lfloor L\rfloor)=O(Q/L)$. En la suma de las longitudes máximas se omite el indicador en los primos que dividen a $n$. El número de esos primos es $O(\log n)$, absorbido en el resto. El caso $k=1$, aportación de los primos mayores que $n/2$ al máximo del término de redondeo, tiene coeficiente $1-\log 2$.

Para $\xi=0$ y $V=o(Q)$, (3) con $Z=\varnothing$ fuerza al menos $(1-\gamma-o(1))Q$ clases de $T$ enteramente asignadas, en **cualquier** reparto. Son algo más del 42,27 % en el límite inferior, sin implicar mayoría. Con $Z$ de tamaño $o(Q)$ se conserva el coeficiente. Cuando toda clase de $T$ es corta o pasa por $Z$, (3) implica $V\ge(1-\gamma)Q-|Z|-O(Q/L)$ en ese corte. En particular vale para el caso cero en todos los primos de $T$, y para cualquier unión de elecciones con pocos centros dentro del intervalo, mezcladas con las clases cero. Para $j$ centros se sabe solo $W_T\ge |T|-j$ si todas las clases pasan por ellos. No cabe sustituir la desigualdad por igualdad en general.

## 3. Qué no se concluye

La contribución $\gamma$ de los techos era conocida, véanse [ronda 5](../../../concentracion/ronda5/capacidad_geometrica.md) y [B-109](../huecosaltos/alcance.md). La cuenta (2) aplica el mismo principio de elección de testigos al presupuesto completo. El punto útil para este proyecto es su combinación con las clases cortas y con centros elegidos después de conocer las clases. Esta estimación, por sí sola, no obliga a obtener dos testigos de un mismo primo **por encima de $n/2$**. Ya hay del orden de $Q/2$ primos entre $\sqrt n$ y $n/2$, más que el umbral en (3).

En la ficha general se permitían $V=o(n)$ y cortes $c_n\to1/e$ sin ninguna velocidad. La escala de (4) exige hipótesis adicionales. Si solo se sabe $V=o(n)$, (3) puede ser vacua. Un margen lineal de pérdida sería incompatible con una cobertura crítica, pero también basta allí una pérdida mayor que $(\gamma+\epsilon)Q$. No se conoce ninguna de esas dos desigualdades uniformes. La comparación de términos principales del §6 del original no proporciona umbrales efectivos en $n$, ni corrige o invalida los enunciados asintóticos de B-210.

## 4. Prueba de falsación

El [verificador](verificar.py) reconstruye recuentos, restos, multiplicidades y propietarios de los puntos sin aritmética flotante. Comprueba los dos órdenes del reparto. Incluye $p\mid n$, clases cero, cortes antes y después del punto medio, varios centros y el caso de una clase con extremo $r_p$. La mutación cambia un extremo cerrado por uno abierto. Para el coeficiente de (4) comprueba también cotas racionales elementales de la constante de Euler a partir de sumas armónicas y la serie del logaritmo. El programa no demuestra el teorema de los números primos ni el paso al límite.
