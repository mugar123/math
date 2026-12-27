# C-09. Resultado de la revisión técnica interna

Se revisaron las pruebas escritas de la construcción de dobles. No encontré una contradicción en la dirección constructiva para κ=1,13045 bajo los teoremas externos citados. El mismo archivo de pesos permite llegar a **κ=1,1305137** con la contabilidad original y a **κ=1,130513712** utilizando todos los primos disponibles como reserva. Estas conclusiones asintóticas requieren los insumos de [modelo](modelo.md) y [transferencia](transferencia.md). La comprobación finita no sustituye a esas pruebas.

La revisión es interna, de la misma familia OpenAI. No hubo auditoría entre familias ni formalización en Lean. Se cotejaron la copia local de Teräväinen y las hipótesis de las aplicaciones internas. Se invocan como resultados externos ese preprint, las estimaciones clásicas de Dickman, Hildebrand, Siegel y de primos en progresiones, y el teorema de coloración de Pippenger–Spencer. En particular no se comprobó de primera mano el texto del artículo de Pippenger–Spencer, ausente de las copias locales consultadas. No se usó como premisa ningún resultado anterior de cobertura, incluido el valor de cadenas.

## Qué comprueba la tabla

Sea L=log n e y=n elevado a 1/ρ⁻¹(κ/L). El objetivo es cubrir [1,n] para todo n suficientemente grande, eligiendo una clase por primo en (y,n], la de b=⌈n/2⌉ obligatoria hasta n/6. Para N=120 y K=1,130516 se usan los 766 registros de [dobles120.json](dobles120.json). Los 39 registros de retiro definen probabilidades por celda antes de escalar. Las 727 aristas tipo segmento tienen masa m/N con m igual al entero final dividido por 10¹⁰. Se llaman A_* y B_* las masas de retiro en (1/4,1/2] y (1/6,1/4], respectivamente, y H la masa de los segmentos de activo retirable. Se distinguen del papel de las etiquetas A y B de obligación.

El beneficio G suma la masa de cada segmento por su número de obligaciones, descontando una unidad de beneficio por uso de un primo libre. La reserva R=A_*+B_*−H mide el exceso continuo de retirados sobre la masa de aristas de activo retirable. Se comprueba

* G = <!-- const:G -->1522474957597/1200000000000<!-- /const -->.
* R = <!-- const:reserva -->5087/1200000000000<!-- /const -->.
* El saldo de dobles para κ=1,13045 antes del engrosamiento es <!-- const:margen -->764430653227/27132384000000000<!-- /const -->, mayor que 1/50000.

El [engrosamiento explícito](transferencia.md) acota la pérdida de beneficio por debajo de 1,2·10⁻¹² en ambos esquemas. El valor racional completo, antes del factor κ/K, está en [constants.json](constants.json). Si se considera otro κ fijo con saldo ideal positivo se eligen el radio y la pérdida tan pequeños como haga falta antes de tender n a infinito.

## Mejora manteniendo la contabilidad original

Sea c=κ/K. Las masas y probabilidades se multiplican por c. En unidades de n/L se tiene una demanda κ+c(2A_*+4B_*)+o(1), mientras los libres aportan 1/2+o(1). El emparejamiento de beneficio original al menos cG−η−o(1) deja un saldo de al menos
$$
 1/2-κ C_0-η-o(1),\qquad C_0=(K+2A_*+4B_*-G)/K .
$$
En efecto, una arista retirable no gasta libre y una arista de libre consume un primo ya descontado en su beneficio. Cada libre sin usar atiende una sola obligación restante. Aquí C₀ = <!-- const:base_coste -->600001219397/1356619200000<!-- /const -->. Por tanto sirve todo κ positivo estrictamente menor que <!-- const:base_ideal -->678309600000/600001219397<!-- /const -->. Para κ = <!-- const:base_meta -->11305137/10000000<!-- /const -->, equivalente a 1,1305137, el saldo tras la pérdida explícita y antes del o(1) supera 10⁻⁹.

## Variante con los retirados sobrantes

Se asigna ahora beneficio ℓ−1 a **toda** arista de ℓ obligaciones y se repite el promedio de colores con estos beneficios. La demanda inicial permanece igual, y se añaden c(A_*+B_*)+o(1) retirados a los activos de reserva. Cada arista consume una clase y resuelve ℓ obligaciones distintas. Por ello el beneficio continuo previo al engrosamiento es c(G−H), y el saldo queda acotado inferiormente por
$$
 1/2-κ C_1-η-o(1),\qquad C_1=C_0-R/K .
$$
El desglose no exige que un emparejamiento maximice simultáneamente ambas funciones de beneficio. Una etiqueta de obligación no usa la clase de su primo. Si ese primo fue retirado y no fue activo de una arista elegida, su clase está disponible para cualquier obligación pendiente. No se pierde ninguna de las que ya se cubrieron mediante otras aristas.

Aquí C₁ = <!-- const:total_coste -->20000040477/45220640000<!-- /const -->. Esto da el intervalo abierto hasta <!-- const:total_ideal -->22610320000/20000040477<!-- /const -->. Para κ = <!-- const:total_meta -->70657107/62500000<!-- /const -->, equivalente a 1,130513712, el saldo tras la pérdida explícita y antes del o(1) supera 3·10⁻¹². La positividad fija basta para el límite. Ninguno de estos extremos abiertos afirma optimalidad ni cobertura en la igualdad.

## Reproducción y alcance

En esta carpeta, con Python 3.10 o posterior y biblioteca estándar, ejecutar los dos procesos por separado.

~~~sh
python3 -O verificar.py --self-test
python3 -O verificar.py
~~~

El primer proceso omite el factor local del liso marcado cuando su valor es cero módulo ℓ. Para ℓ=7, m=4 y k=2, la media pasa a 5/4. Debe imprimir VIOLATION: en media_condicionada y salir con 10. Restaurado el factor, el segundo imprime CONTROL_OK y sale con 0. Se pueden regenerar las constantes con --emitir. Los ficheros [mutacion.log](mutacion.log) y [gate0_receipt.json](gate0_receipt.json) registran esas salidas. En la máquina de revisión se puede verificar la identidad de las fuentes mediante `sha256sum --check fuentes.sha256`. El verificador solo necesita la copia local de la tabla y comprueba su huella.

El recálculo incluye las 9.808 cargas positivas separadas por signo, residuo, papel y celda, las fases posibles de cada registro y los límites geométricos de los rectángulos. La enumeración de medias condicionadas comprende las 32 configuraciones distintas de coeficientes y designaciones de forma prima o lisa presentes en el archivo, para ℓ en {7,11,13,17,31}, todo papel y todo valor permitido. Son 13.016 medias. Se incluyen además las siguientes sondas finitas.

* Medias periódicas de caracteres reales primitivos de conductores 1,3,4,5,8,12,20,24,40, con W=30, todos los módulos divisores de 360 y todas las clases. El conductor uno representa la función constante.
* Identidad del primer prefijo decreciente para todos los lisos que alcanzan el umbral en los pares (n,y) iguales a (100,5), (1000,7), (10000,11), (100000,13). La comparación con n^0,4 se hace elevando a la quinta potencia.
* Regularización por copias para r entre 3 y 7, P=11 o 13 y todos los déficits de 0 a P−1.

Los decimales impresos sirven de orientación. El control de la tabla y todos los criterios de aceptación usan enteros o racionales. Las sondas ilustran identidades concretas y no verifican por sí solas la transferencia asintótica.

<details>
<summary>Fracciones exactas del engrosamiento</summary>

* Límite superior de la pérdida de beneficio antes de escalar, <!-- const:perdida -->1426364389040603113226898364971103437973591307/1200000000000000000000000000000000000000000000000000000000<!-- /const -->.
* Límite inferior del saldo original a κ=1,1305137 antes del término asintótico, <!-- const:base_saldo -->4844577455389991561080781133966308558197512515964118647/4522064000000000000000000000000000000000000000000000000000000000<!-- /const -->.
* Límite inferior del saldo con reserva ampliada a κ=1,130513712 antes del término asintótico, <!-- const:total_saldo -->89205349580856159494731308982703897491677365282343717/28262900000000000000000000000000000000000000000000000000000000000<!-- /const -->.

</details>
