# B-241 · Alcance de la cuenta de ternas por curvatura

El 27 de diciembre de 2026 UTC el orquestador incorpora (4), (10) y (1) de la [prueba escrita](informe.md) tras el [dictamen independiente de Codex](../../reviews/lectura_curvatura/informe.md). El enunciado se refiere a todos los primos disponibles por encima del corte y a cualquier elección de una sola clase por primo. Se aplica [B-240](../efectivo/alcance.md), §§3–7, en el mismo tamaño y con el mismo primo de frontera. Esta prueba no se ha formalizado en Lean.

## Del recuento finito a la separación

Sea $P=n^F$, donde $F=\varepsilon_n^*$ es el supremo fraccionario para $n^c<p\le n$, $L=\log n\ge1000$ natural, $S=(P,1{,}21P]\cap\mathbb P$, $s=|S|$, $K=\lceil n/P^2\rceil$. Si $x(i)$ cuenta los primos de $S$ cuya clase cubre $i$, para cualquier elección se tiene
$$
 \sum_{1\le i\le n,\ x(i)\le 2\sqrt s} x(i)(x(i)-1)(x(i)-2)
 \le 8s^2\sqrt{sK}.
$$
Se cuentan ternas ordenadas. El recorte superior es esencial. El argumento controla las rectas que son factores de una curva reducida por medio del entero $\mathcal K_G$ de cada punto. Si ese entero vale cero se aparta la fila. Si la curva es lineal en característica cero se usa el cálculo del final del §3. La valoración de los menores se aplica después de retirar las marcas excepcionales y permite bases diferentes para las distintas pendientes.

Con $R=n/P^3$ y $\lambda=0{,}0175/\sqrt{RL}$, el lado derecho es $\le s^3/\lambda$ por $K/s\le50{,}05 RL$ y $0{,}14^2\cdot50{,}05<1$. Vale para cada asignación trasladada. Añadir la condición de un impacto en el segundo grupo y el tope inferior del grado no puede aumentar la suma. El precio por posición es a lo sumo $3{,}05/n$. Esto prueba la hipótesis (21) de B-240 en el rango requerido. El mismo $U=\lambda R$ paga la criba del corte.

Con $\sigma=n^{-(3/e-1)/2}/\sqrt{L}$, para todo $L\ge1000$ se obtiene $F-\varepsilon_n>0{,}000028\sigma$ y más de $0{,}000020 n\sigma$ huecos en todo corte $c\ge F-0{,}000020\sigma$. En particular se dejan más de $n^{0{,}933}$ sitios sin cubrir para todo $c\ge F-n^{-0{,}067}$ y $F-\varepsilon_n>n^{-0{,}067}$.

La [cota asintótica de B-228](../brecha_entera/alcance.md) sigue siendo más fuerte en la constante. El avance es el umbral explícito y una prueba de la potencia sin la estimación de arcos de curvas de grado grande. El recuento anterior no acredita otras conclusiones de B-218. El orden de la separación garantizada sigue tendiendo a cero.

## Verificación y límites

La huella SHA-256 del informe es `a099d78eda8fa4035fe03f360f10eaf70337dac47993683ee3377fc98796d5a6`. Precisión del [control independiente](../../reviews/lectura_curvatura/control.py) sobre el [ensayo de autor](verificar.py). De sus 8.046 ejemplos de fórmulas, **540** tienen reducción idénticamente nula. Para cada $r$ aparecen al tomar $c_0=0$ y o bien $j=0$ o bien $j$ impar con $i=0$. Suman $\sum_r(r^2+r(r-1)/2)=540$. La identidad de derivadas sigue siendo cierta en esos casos. Solo las otras 7.506 reducciones son no nulas. En la prueba la primitividad de $G$ excluye siempre las 540 degeneradas. La cuenta de los controles no interviene en la demostración.

El §7.2 del dictamen prueba con 156 filas de primos por qué es necesario retirar los factores lineales incluso con ambas derivadas nulas módulo el primo. En las 129 filas de rango completo el determinante tiene valoración 64 y la variante sin esa retirada exigiría 4.096. El ejemplo contrasta el paso local de valoración y no se usa como ejemplo del tamaño global.

El siguiente paso de verificación es separar en Lean el recuento sin pesos de su aplicación con dos bandas. Para bajar de $1/e$ se necesitaría una pérdida de orden mayor. Las dos preguntas originales continúan abiertas.
