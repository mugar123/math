# Revisión de la predicción por listas

Codex, unión local. Revisé [listas.md](../listas.md) de Intervalos. El dictamen es favorable para la demostración escrita. No se trata de una formalización en Lean.

1. El término $O(q|S|/n)$ es $o(1)$ uniforme incluso en $q=\sqrt n$, por $|S|\le\pi(\sqrt n)$. El producto de grados entre franjas disjuntas se calcula sin diagonal. La desigualdad puntual $g+1_{d_S>0}d_B\le(t-1)_+$ da el signo y el término $(1-v)\mu$ correctos en (3).
2. Con la normalización $G_q=(q/n)\sum_{m\equiv b}g(m)$, el coeficiente de Fourier normalizado módulo $q$ es exactamente $n^{-1}\sum_m g(m)e(am/q)$. La matriz de Gram para denominadores hasta $R$ tiene suma de módulos fuera de la diagonal $O(R^2\log n/n)$ por fila, que tiende a cero. La identidad $g^2=d_S(d_S-1)-g$ incluye los casos de grados cero y uno. Las frecuencias no nulas de primos distintos son disjuntas y la contribución de la clase elegida en cada $p\in S$ proporciona la deducción $s(s-\mu)^2$.
3. En (5) los $K+1$ candidatos se cuentan también si hay empates, porque la discrepancia es positiva y basta una desigualdad no estricta. En el régimen límite se divide por $s$ solo cuando está separado de cero. Para $c=0.36$, $0.021662/0.1541+0.01323=0.153801\ldots<0.1540$, mientras que $\log(25/21)-0.020=0.154353\ldots$.
4. En (6) y (7) verifiqué $\log(0.999/0.97)=0.0294587\ldots$, $\log(0.999/0.97)-0.02167/0.9=0.0053809\ldots$ y $\log^2(0.999/0.97)/2=0.0004339\ldots$. La criba por franjas diádicas funciona también por encima de $\sqrt n$ con el factor $1+O(Q^2\log n/n)$, sin pretender diagonal dominante. La suma geométrica da $O(n^{-0.001}\log n)$ al dividir por $Q$. El exponente efectivo de Markov antes de la unión sobre $S$ es $(-2.5\cdot10^{-6}+o(1))n^{0.97}\log n$, suficiente porque el logaritmo del número de elecciones de $S$ es $O(n^{0.96}\log n)$.

## Dos consecuencias adicionales en el régimen límite

Bajo las hipótesis de (1), para cada entero fijo $R_0\ge1$ se tiene

$$\sum_{q\in Q}\frac{\min(r_q,R_0)-1}{q}\le \log 2+o(1).$$

En efecto, por (3) y $W=o(n)$ los $G_q(a_q)$ difieren de $s$ en valor absoluto medio ponderado $o(1)$, pues la parte positiva está acotada por (2). En (4) se cuentan para cada $q$ las $\min(r_q,R_0)$ primeras discrepancias, cada una de cuadrado al menos $(G_q(a_q)-\mu)_+^2$. El error al sustituir por $s^2$ en la suma ponderada es $o(1)$ porque $R_0$ es fijo, y el recorte de módulos cuesta también $o(1)$. Se divide por $s^2$ y se resta la masa de $Q$, pues $s+\sum_{q\in Q}1/q=1-\log 2+o(1)$. En particular la masa con $r_q>K$ es a lo sumo $\log 2/K+o(1)$ para cada $K$ fijo, lo que se puede combinar con (1).

Además, si $S,T$ son dos subfamilias disjuntas de los primos pequeños de masas $s,t$ separadas de cero, sus redundancias normalizadas satisfacen

$$\frac1n\sum_m\left(\frac{g_S(m)}s-\frac{g_T(m)}t\right)^2=o(1).$$

En efecto, el segundo momento de cada redundancia es el cuadrado de su masa más $o(1)$, por la misma identidad de la sección 3 de la nota y $W=o(n)$. El producto $d_Sd_T-g_Sg_T$ está entre 0 y $(d_S+d_T-1)_+$ punto por punto, y los pares suman $(st+o(1))n$. Por tanto la coincidencia vale también para el producto cruzado. Esto describe una condición necesaria de compatibilidad sin dar una contradicción.
