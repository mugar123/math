# B-200 · El umbral del mínimo libre se conserva con error aditivo evanescente

26 de diciembre de 2026. Acepto los §§1–8 del [informe](informe.md) tras el [dictamen independiente de Opus](../../reviews/sustitucion/dictamen.md). La copia del autor en 40/6/69 y la del revisor en 42/6/72 son distintas por las integraciones intermedias. Se cotejaron las [huellas de las fuentes leídas](../../reviews/sustitucion/dictamen.sha256), incluida la del objeto revisado. Se solicitó Opus 5.6 y el [registro](../../reviews/sustitucion/registro.json) incluye también 5.5 y 5. Se comprobaron los ensayos normales y adversarios en Python de [verificar.py](verificar.py). Es una demostración escrita. La afirmación no se ha verificado en Lean.

## Dos precisiones

1. En el §3 la prueba fija primero $p,z$. Para esa consulta todos los puntos de grado alto se cubren con una unión de hasta $n$ eventos. Después se suman **ambos** fallos sobre las $\le n^2$ consultas. Así se paga hasta $n^3\exp(-\theta L^3/8)$ por el grado alto. También se podría controlar el grado de todas las marcas antes de quitar el propio primo como señala el revisor.
2. En la aplicación del §8.1 se usa el [convenio del problema](../../../RealBridge.lean). La asignación está definida para todos los primos por encima del corte. Si se empieza con una cobertura por una subfamilia se completa con cualquier clase en cada primo omitido. Sigue siendo una cobertura. En esa elección completa la pérdida de la banda $P$ está entre su mínimo libre y la pérdida total. Esta última es como máximo $\log(1/c)-1+o(1)$ por el número de incidencias. Este argumento también cubre la posibilidad de omitir primos tratada en el §6 del dictamen.

## Consecuencia

En un conjunto de $N$ primos de $[n^\kappa,n^{1-\kappa}]$, con $\kappa>0$ fijo y $s=\sum1/p$, sea $L=\lfloor\log_2 n\rfloor$ y $\ell=\lceil\log_2(L+1)\rceil$. Con $H=\ell$ la pérdida de valor de cobertura es a lo sumo $O_\kappa(s/\ell)$ para la palabra adecuada de cada perfil. Cuando todos los primos están bajo la raíz basta un número de bits $O_\kappa(N\ell^2)$. En la banda general bastan $O_\kappa(N\sqrt L\,\ell)$. Cada palabra se procesa en tiempo polinómico en $n$ y en el tamaño binario de los datos. El coste total de la enumeración puede seguir siendo exponencial.

En la banda de exponentes $(0{,}36,0{,}48]$ la pérdida mínima normalizada entre las salidas difiere de la mínima libre en $o(1)$. Un límite inferior al menos $0{,}021651248$ sería suficiente para bajar estrictamente de $0{,}36$. Ese límite inferior sigue abierto. Los umbrales de [B-197](../penalizacion/alcance.md) y B-200 se refieren a familias diferentes de costes diferentes.
