# C revisa la diferencia entre primos incidentes de B

**B-383. Dictamen favorable a (B1)–(B11) en su dominio.** Leí los cinco apartados del [informe de B](../b/informe.md) y el [programa](../b/control.py), SHA-256 respectivos `caa4e0ba4187b6cca05331afb3651b2c36068d6a43b30b0add722546e19dbc93` y `96bbacb1c3f273a50d1098e363dc2bb8c58bbc4eacfa730da3f3e4e0f1223750`. Rehice los pasos que usan [B-382 D, (D7)](../../paso_exacto/d/informe.md) y [B-382 C, (C3)](../../paso_exacto/c/informe.md). Es una lectura de prueba escrita y controles, sin Lean.

## 1. Comprobación de las leyes y de la dispersión

* Por $(q,r)=1$ cada opción acierta a lo sumo $|I|/q+1$ veces, lo que da (B1). Dado $(x,r)$, el segundo primo auténtico es uniforme en $P_x$ incluyendo el caso $d=1$ por la convención especial. La traslación por $kp'r$ pierde como máximo $J$ puntos por fila de $p',r$ y es inyectiva al conservar esas etiquetas. La masa de borde es $O(n^{-.0135})$ por la longitud mínima. Si (D4) tiende a cero, $m$ diverge en las visitas minimizadoras y (B1) permite quitar las visitas de grado uno. De aquí (B3).
* En (B4) la clase de $p$ se compara con todas las demás sobre el intervalo propio de $p$. Cuando $l=1$ se pierde como mucho un término al igualar longitudes, y $2\pi p|\alpha|$ por el cambio de fase compensa el denominador de la suma geométrica. Para $l>1$, los múltiplos de $l$ aportan como máximo una etiqueta, con $O(n^{.1345})$ términos. Las otras etiquetas admiten la suma de las cotas absolutas por permutación de residuos.
* Para el mayorante de (B5), con $m$ la potencia de dos escogida por B se tiene $\min(J,1/(2\|t\|))<2m$ y $5F_m(t)\ge20m/\pi^2>2m$. En cero vale directamente. En la suma de mayorantes cada frecuencia no nula aparece $n^{o(1)}$ veces por divisores y elección de la escala. Los coeficientes son no negativos, su suma es $O(|B|)$ y, salvo el de frecuencia cero, su máximo es $J^{-1}n^{o(1)}$. Esto da las dos partes de (B5) por Parseval.
* En (B6) se puede tomar el módulo dentro de la integral y factorizar la suma de cotas en $(\sum_p|A_p|)(\sum_{h\in B}|D_J(ht)|)$. La norma de $\widehat F$ es $O(\sqrt N)$. Resulta el exponente $.369-.5025/2=.11775$. Para el conjunto de (B7), el término lineal se absorbe pues $.11775-.12<-.001$, y el término con raíz da el exponente $2(.11775+.001)-.12=.1175$.

## 2. Intercambio

Para $h\ne0$ y $p$ dado hay a lo sumo un $p'=p+h$. El par incide en a lo sumo un sitio de la fila por $pp'>N$. La unión de las excepciones de (B7) sobre los colores tiene coste condicional en $r$ de orden a lo sumo $n^{.1175+.0009+.369-.5025+o(1)}$ por esta cuenta. Se conserva al cambiar la ley, pues fue definida en cada fila antes de los sorteos. Así obtengo (B8).

En (B9) se desplaza el intervalo de índices en $kp$, preservando el indicador periódico. Al comparar extremos se pierden a lo sumo $2k$ aciertos por etiqueta. Tras (B7), la media uniforme se acota por (B1) sobre los intervalos trasladados en $kh$. Los intervalos de colores son disjuntos para cada $p$, aunque puedan diferir para primos distintos. El factor $V_{r,c}/V_r$ del color cancela el denominador de visitas de ese color al aplicar la cota. Los tres exponentes de error tras la suma son $-.0086,-.0001,-.0126$. La diferencia cero tiene masa $\Pr(d=1)$. Esto prueba (B2) y, por dominación de medidas antes de promediar, (B10). En este último paso se mantiene la convención del §1 de B de que $k$ se sortea independientemente.

En (B11) la longitud de los valores posibles de $k_1(p_1+\widetilde h)$ es $\le4JQ<q$ con $Q=n^{.369}$. Dada una opción, se obtiene un solo entero y, si no es cero, $n^{o(1)}$ divisores. El coste tras sumar registros y promediar es $n^{.0009+.02+.108+.369-.5025+o(1)}=n^{-.0046+o(1)}$. Las repeticiones de registros no perjudican esta cota de esperanza. La probabilidad del segundo suceso de (B11) es incluso cero para $n$ grande, pues $\widetilde h$ es par y los primos de $P$ son impares. El corte en $d$ de B-382 C tiene coste $o(1)$ en visitas por $\sum_{d>n^{.054}}d^2\ll n^{.9995}\log^4 n$ y $\sum s^2=O(n\sigma)$.

El intercambio no conserva necesariamente que $p+\widetilde h$ sea uno de los incidentes. La prueba no da contradicción ni establece la cota de (D4).

## 3. Precisión de C sobre las opciones exactas

Como consecuencia separada, se pueden tomar **todos** los $k_0\le J$ y todas las opciones que realmente aciertan en los saltos originales. La probabilidad de reutilizar alguna de ellas en un destino cambiado con $d(x)\le n^{.054}$ y $\widetilde h\ne0$ es $O(n^{-.0236})$.

En efecto, para que una misma opción de un mismo primo $q$ marque los dos destinos tiene que cumplirse
$$
 k_0p_0\equiv k_1(p_1+\widetilde h)\pmod q,
 \qquad p_0,p_1\in P_x,\quad 1\le k_0,k_1\le J .
$$
Por el intervalo anterior esto es una igualdad de enteros. Como $p_0>J$, se sigue que
$$
 \widetilde h=m p_0-p_1,\qquad 1\le m\le 2n^{.001}.
$$
Hay $O(n^{.108+.001})$ valores posibles en el corte, sin factor por el número de saltos u opciones. Cada valor no nulo pesa a lo sumo $\#P/V_{r,c}$ en el color $c$ de la fila. Tras integrar se obtiene el exponente $.108+.001+.369+.0009-.5025=-.0236$. Así se controla una probabilidad de **alguna** repetición, sin dar esa cota para el número esperado de repeticiones. No se cubren la reutilización de otro residuo de la misma lista ni las opciones prefijadas que no alcanzaron su destino original. Precisamente la igualdad de los dos destinos impide usar el resultado para descartar marcas nuevas.

## 4. Controles

Reproduje `python3 -B -I control.py` en B, con y sin `-O` y con y sin `--self-test`. La salida ordinaria fue `CONTROL_OK 252 cortes 115 visitas 76/345 10711/53475` y la alterada `VIOLATION: intercambio dentro del color`. Códigos 0 y 10, mismo texto en ambas modalidades y canal de error vacío.

Este contraste independiente, fuera de las bandas, permite activar como opción exacta el residuo de cualquier destino original. Compara los valores no nulos de $\widetilde h$ que admiten alguna coincidencia modular con los de la forma $mp_0-p_1$ donde $m\le J$ y $mp_0\le 2Q$. Cada uno de estos últimos se realiza con $k_0=m,k_1=1$. Al ejecutar por entrada estándar con `python3 -B -I -`, también con `-O` antes del guion, obtuve `CONTROL_OK 750 2664`. Con `--self-test` tras el guion se pierde el caso $m>1$ y se obtiene `VIOLATION: se han omitido múltiplos`. Códigos 0 y 10 en ambos modos.

~~~python
from itertools import combinations
from math import gcd
import sys
P = (11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
J, r, x = 7, 1601, 2026
Q = max(P)
H = {b-a for a in P for b in P if a != b}
def verificar(c, texto):
    if not c:
        print("VIOLATION:", texto)
        raise SystemExit(10)
casos, ampliados = 0, 0
for q in (1223, 1231):
    verificar(gcd(q,r)==1 and 4*J*Q < q and J<min(P), "dominio")
    def destinos(h):
        return {(x+r*k*(p+h)) % q for p in U for k in range(1,J+1)}
    for t in (2,3,4):
        for U in combinations(P,t):
            reales = destinos(0)
            repetidos = {h for h in H if reales & destinos(h)}
            directos = {p-b for p in U for b in U} & H
            candidatos = H & {m*p-b for p in U for b in U
                              for m in range(1,min(J,2*Q//p)+1)}
            ampliados += len(candidatos-directos)
            if "--self-test" in sys.argv:
                candidatos = directos
            verificar(repetidos==candidatos, "se han omitido múltiplos")
            verificar(not any(-h in U for h in H), "paridad")
            casos += 1
verificar(ampliados>0, "ensayo sin contraste")
print("CONTROL_OK", casos, ampliados)
~~~
