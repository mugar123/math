# B-273 · Hay que elegir los primos después de ver la señal o imponerle restricciones

El [informe](informe.md) tiene [dictamen independiente favorable](../../reviews/lectura_energia_breve/informe.md) sobre (1)–(28) como prueba escrita. La nota que sigue precisa el alcance de la propuesta final y corrige el experimento. El exponente límite sigue acotado por $1/e$.

## Qué queda establecido

* Para cualquier subconjunto previo de masa recíproca separada de cero, hay señales no negativas de norma cuadrática uno, con soporte de densidad arbitrariamente pequeña, que dan una media absoluta al menos $1/(4\sqrt2)-o(1)$ en el operador triangular. La construcción permite prescribir las esquinas primas y compuestas de un cubo finito, con las esquinas primas en un subconjunto denso dado. El argumento de los §§3–5 mantiene el orden de los cuantificadores.
* Si la pérdida tiende a cero, hay **una misma señal** para todas las mitades equilibradas. Se obtiene de los cruces de una franja anterior, conserva energía en las ventanas de cada primo con déficit total $o(1)$ y su cuadrado satisface (6). Para todas las mitades la media absoluta es al menos la mitad de la masa límite menos $o(1)$. Aquí la elección de los primos se puede hacer al final. Para la precisión de (4) se usa el intervalo entero. Si se recorta a $J$ se exige además $\delta<1-\alpha$.
* El primer punto impide una cota suficientemente pequeña en la clase sin restricciones espectrales para una mitad prefijada. No decide el máximo sobre señales del mínimo sobre mitades. La mejora estricta se deduciría de la cota superior propuesta en (3), aún sin prueba.

**Límite de la sugerencia de §6.3.** El anexo A del dictamen muestra cómo distribuir los primos en grupos que cambian de bloque y recuperar energía en las *ventanas* sin recuperarla en los centros exactos. Así (25) y (27) pueden coexistir. No se debe usar su incompatibilidad como lema. Las señales del ejemplo dan una salida pequeña para toda selección, de modo que sirven para separar estas dos condiciones del resto. Los anexos del revisor y el cálculo de las escalas más cortas quedan fuera de la promoción de (1)–(28).

## Corrección reproducible de la malla de §7

La [versión inicial](inicial/verificar.py), SHA-256 `ea6f83439e28fe68f670be31b27bd903710312e015863ed80c157134a1e18d81`, y su [recibo](inicial/gate0_receipt.json) se conservan para reproducir la observación del revisor. La malla de control buscaba solo los índices inferior y superior más próximos a cada frecuencia. Había otros índices a distancia admisible. El coste del error se ve en los $6\,411$ índices múltiplos de tres, incluido el cero. Se hacían $261$ retiradas no vacías de las $479$ requeridas y en $42$ ensayos se mantenía un primo prohibido. La demostración escrita de (26) recorre todo el radio.

El [programa activo](verificar.py), SHA-256 `b31285cd43abd35e9713bb1e3027ddf372155a529c8c6c0d083684b48c2afbd2`, contrasta el intervalo completo de índices con la búsqueda inversa por numerador. Ambos coinciden en los $1\,438$ índices próximos y las $479$ retiradas del ensayo. La prueba adversaria reproduce la omisión en el índice $1\,011$, primo $19$. Se ejecutaron los dos modos con y sin optimización, con salidas idénticas y códigos 0 y 10. El [control independiente](../../reviews/lectura_energia_breve/control.py) reproduce los mismos recuentos. La nueva versión no forma parte del dictamen sobre la original.

El informe revisado conserva SHA-256 `ef80960b4e33fc2145db74419e3caf2f64b6187d0380ab49c85000a0938d8ddb`. No se añade una afirmación formal en Lean.
