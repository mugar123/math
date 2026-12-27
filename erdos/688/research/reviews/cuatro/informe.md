# Revisión ciega R87 · B-87 «Cruces obligatorios después de una permutación afín por tramos»

Revisor: worker Orca `a33f475e`, familia Claude (Opus 5.5). Fecha: 2026-12-26. Tiempo: unos 40 minutos.

**Digest revisado:** `SHA256SUMS` = `c77b917f94e81e75e1343c6b34b3b169a226e30c5dab8a463f7be26ae4e2e8be` (coincide con el encargo). `sha256sum -c SHA256SUMS`: los nueve ficheros dan OK. No modifiqué nada de `.jobs/revision_cuatro/`.

Ficheros leídos: guía `.agents/skills/blind-review/SKILL.md`; `enunciado.txt`, `paquete/informe.md`, `paquete/verificar.py`, `paquete/gate0_receipt.json` y, después de escribir el veredicto inicial, una lectura breve de `688.md`, `688_estado.txt`, `688_map.tsv`, `195-serial.log` y `revision-2350.md` (todos están en el manifiesto). No leí Kanvas, el chat ni B-77.

Veredicto inicial (2026-12-26T02:46:28Z, `veredicto_inicial.md`): sin objeción matemática a (1) y (2) dentro de la hipótesis declarada. Solo hay observaciones menores de redacción y de alcance.

## 1. Enunciado y alcance

- **Hipótesis.** La hipótesis es que n^{c_n} < p ≤ n con c_n → 1/e y que una clase por primo cubre todo X={0,…,n−1} salvo o(n) puntos. Como Σ_{n^c<p≤n}1/p = log(1/c)+o(1) y #{x∈X : x≡a_p} ≤ n/p+1, se obtiene E D_todos ≤ 1+o(1)+π(n)/n y E U_todos ≥ 1−o(1), es decir w_todos=o(1). Además g_P ≤ g_todos punto a punto (si D_P≥1, D_P−1 ≤ D_todos−1). Esto da w=o(1). El argumento del informe es correcto, aunque la frase «Se resta la proporción cubierta» lo resume demasiado.
- **No vacuidad.** Existe T admisible: x↦dx+u mod n con (d,n)=1 tiene a lo sumo d+1 ≤ n^{1/75} tramos de pendiente d≥2. Las pendientes negativas también se admiten y siguen siendo monótonas.
- **Constantes.** s=1+log(12/25)=0.26603…. El cálculo 1+3/4+9/32+27/384=2.1016>25/12 da s>1/4, y log 2>2/3 da s<1/3. La cota (1) vale ≈0.0241 y la cota (2) ≈0.0803. Lo recomprobé numéricamente.
- **Alcance.** El resultado es **condicional al régimen casi extremal c_n→1/e** (el límite superior limsup ε_n ≤ 1/e figura en el mapa como `A`). No dice nada sobre ε_n acotado lejos de 1/e ni de 0, que es lo que pide (ii). El informe lo reconoce («no mejoro la cota general», «Las dos preguntas originales siguen abiertas») y no traslada la cota a errores sobre la asignación original. No hay exceso de afirmación. Ver hallazgo 1.

## 2. Recuentos locales y alineación (comprobado línea a línea)

- Con p>n^{c}≫n^{1/25} cada pendiente es invertible mod p, de modo que cada clase en F_i x se convierte en una clase de x. Por CRT, cada par p≠q da una progresión de paso pq, con error ±1 por par, es decir ≤L²/n en total. La diagonal Σ_{p∈A}1/p² ≤ t/p_* se absorbe en R_I. Las sumas dan r = t/p_* + M L²/n = o(1) con M≤n^{1/25} y L=O(n^{12/25}/log n). Las dos cotas son ajustadas: 2·12/25+1/25=1, y solo el factor 1/log²n de Chebyshev da o(1). Es correcto pero no deja margen.
- La identidad g_A²=D_A(D_A−1)−g_A es correcta para D_A=0 y para D_A≥1, y 0≤g_A≤g da la cota con R_I+w_i(I).
- Para la segunda desigualdad, g_A g = D_A(D−1) − U_A g ≥ D_A(D−1) − g. Basta un solo w_i(I), así que el 2w_i del informe es holgado.
- Al desarrollar el cuadrado con t≥a≥η se obtiene R_I(1/a+1/t)²+4w_i/(at) ≤ 4(R_I+w_i)/η². Además Σ_I w_i(I)=E g(F_i x)=w porque F_i es una permutación. Que los grupos varíen por tramo no afecta, porque la cota es uniforme en A.

## 3. El mismo primo en dos observaciones (paso que carga el peso)

- Para p∉S las dos clases de x mod p son distintas, así que las coincidencias del mismo primo son exactamente k(x)=D_S(F_i x).
- Cada p∈S divide F_i x−F_j x, que es un polinomio afín no nulo porque las expresiones son distintas. Tiene a lo sumo una raíz entera y fuera de ella 1≤|dif|≤n−1. Como c→1/e>1/3, p_*³>n y por tanto k≤2. Cuando k=2 se cumple g(F_i x)≥1, de modo que k(k−1)≤2g(F_i x). En la raíz, k(k−1)≤L². Esto da ∫_I k(k−1) ≤ 2w_i(I)+L²/n.
- La cota inferior |I|u_I²/n−R_I sale del CRT dentro de S. Es válida aunque S dependa del tramo, porque S es fijo en cada tramo.
- Por Cauchy con Σ|I|/n=1 y ∫_I k ≤ |I|u_I/n+L/n se llega a la cota sqrt(r+2w+ML²/n)+ML/n=o(1). Correcto.

## 4. Coste, distancia y suma de cuatro observaciones

- E[D_A(F_i)D_B(F_j)]/(ab')=1+o(1) uniformemente para η fijo, con la diagonal acotada por k. También D_A U_B = D_A D_B − D_A g_B y E[U_A g_B] ≤ w. La alineación da C_ij = 1−⟨f_i,f_j⟩+o(1) y ‖f_i‖²=1+o(1), luego ‖f_i−f_j‖² = 2C_ij+o(1). Correcto.
- El paso «por positividad» usa dos hechos: D_i≥U_i≥0 da ⟨ΣD,ΣU⟩ ≥ ‖ΣU‖², y Cauchy–Schwarz da ‖ΣU‖² ≥ (EΣU)². Con ellos ‖ΣD−ΣU‖² ≤ ‖ΣD‖²−(EΣU)². Los momentos son 4(t+t²)+12t² y (4t)², con diferencia 4t+o(1). La identidad Σ_{i<j}‖f_i−f_j‖² = 4Σ‖f_i‖² − ‖Σf_i‖² da 16−4/s−o(1), y de ahí (2). Correcto.
- **Paso a T, T², T³.** Los itinerarios (tramo de x, de Tx, de T²x) son intervalos enteros porque cada rama es afín y monótona, y hay ≤K³ ≤ n^{1/25} de ellos. Las pendientes |d₁|<|d₁d₂|<|d₁d₂d₃| ≤ n^{1/25} son distintas y mayores que 1, así que las cuatro expresiones son distintas como polinomios. Las distancias consecutivas son iguales porque T preserva la medida uniforme. La desigualdad triangular da 3δ²+2·4δ²+9δ² = 20δ², luego δ² ≥ (4−1/s)/5 y C_01 ≥ (4−1/s)/10. Los grupos que son constantes en los tramos de T también lo son en el refinamiento. Correcto.

## 5. Ejemplo límite (lápiz en F_q²)

- La multiplicación por un elemento de orden proyectivo q+1 permuta cíclicamente las q+1 direcciones, y basta ese orden proyectivo, no hace falta un generador. Con q≡2 (mod 3), la potencia (q+1)/3 tiene orden 3. Hay infinitos primos q≡2 (mod 3) por el argumento 3∏−1, que es correcto.
- En los pasos 1 y 2 las imágenes caen en la misma órbita pero son direcciones distintas de todas las de P, así que todo par se corta solo en el origen y el coste normalizado es 1/m→0. En el paso 3, cada etiqueta frente a sí misma da q puntos.
- Lo recomprobé con m=⌊sq⌋ para q=17 (m=4) y q=23 (m=6). En los pasos 1 y 2 el coste es m y la misma etiqueta da 1. En el paso 3 la misma etiqueta da q. El ejemplo cumple su función: con tres observaciones la identidad exigiría s>1/3, y la cuarta es la que obliga a controlar la diagonal. El informe dice expresamente que no modela clases primas ni permutaciones enteras.

## 6. Controles

| Control | Resultado |
|---|---|
| `verificar.py --self-test` | código 10, `VIOLATION: divisores 101 0 0 1 2 (0, 0)` (como declara el informe) |
| `verificar.py` (y con `python -O`) | código 0, `CONTROL_OK casos 108 intervalos 653 lapiz 3`. El script usa `check()` y no `assert`, así que `-O` no lo desactiva |
| `packet_gate.py run --timeout 10 --mem 2G` → `recibo_revisor.json` | PASS. `stdout_sha256` 61f426e3…dfa6 y `script_sha256` 51db3d8e…2390 **coinciden** con el recibo congelado |
| `packet_gate.py check --packet-dir paquete --strict-warnings` | PASS (0 errores, 0 avisos). La parte de constantes se omitió porque el paquete no las incluye |
| Control propio `control_revisor.py` | OK. Usa n∈{211,331,337}, P={7,11,13} (p_*³>n), T=dx+u mod n con d∈{±2,±3}, iteraciones reales T,T²,T³, grupos aleatorios y comprobaciones de momentos, alineación, raíz única, k≤2 y diagonal: 968 tramos. Incluye el lápiz q=17 y q=23. Sus `assert` sí se desactivan con `-O`, así que solo vale ejecutado sin `-O` |

## Hallazgos

1. **[wording / alcance]** «Resultado», primera frase: «Obtengo una condición necesaria adicional» no dice en la misma frase que todo depende de c_n→1/e con o(n) huecos. Reparación: poner esa hipótesis en la primera línea y en cualquier resumen, por ejemplo en la tarjeta FA del mapa. (Comprobado: el resto del texto ya es coherente con esa lectura.)
2. **[cosmetic]** En la deducción de w=o(1), la frase «Se resta la proporción cubierta» omite dos pasos: la cota n/p+1 y g_P≤g_todos. Reparación: el argumento de la §1, que he comprobado.
3. **[cosmetic]** El informe pide un «generador», pero basta un elemento de orden proyectivo q+1, que es lo que comprueba el verificador. El texto elige m=⌊sq⌋ y el verificador toma q//3 líneas para q=11 (3 en lugar de ⌊0.266·11⌋=2). Ninguna de las dos diferencias afecta al argumento, y comprobé la versión del texto para q=17 y q=23.
4. **[cosmetic]** En la segunda desigualdad de alineación basta un solo w_i(I), y el paso «por positividad» usa D_i≥U_i y Cauchy–Schwarz. Conviene escribir ambos pasos.
5. **[control, no objeción]** El autotest solo planta un fallo en `divisores`, y además lo hace probando una versión reforzada (k≤1). Las comprobaciones de momentos, CRT, alineación y coste no tienen un fallo plantado. El verificador usa mapas independientes y no iteraciones de T, y no puede comprobar (1) asintóticamente. Mi control cubre las iteraciones y las pendientes negativas a escala pequeña.
6. **[observación]** El margen en M L²/n es exactamente de 1/log²n. Cualquier variante que suba 12/25 o 1/75 rompe r=o(1).

## Veredicto final

**Sin objeción** a las afirmaciones (1) y (2) ni al ejemplo límite, dentro de la hipótesis c_n→1/e con o(n) huecos. Los hallazgos son de redacción o cosméticos. «Sin objeción» no significa «correcto».

Por separado:
- Auditoría del proyecto: no la hice.
- lean_gate: no aplica, porque no existe ninguna declaración en Lean de B-87.
- Revisión entre familias: esta revisión es de la familia Claude, y la convergencia requiere otras familias sobre este mismo digest.
- Problema original: (i) y (ii) siguen abiertos. B-87 no los toca.

## Qué no comprobé

- Las constantes exactas de Mertens y Chebyshev: solo usé las formas asintóticas estándar.
- B-77 §1, que no leí. El informe incluye la deducción completa y comprobé esa.
- Si (1) se traslada a errores sobre la asignación original. El propio informe dice que no lo sabe.
- La formalización en Lean, que no existe.
- La validez de las otras entradas del mapa.
