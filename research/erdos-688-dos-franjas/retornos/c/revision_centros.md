# C · Revisión de la cuenta en torno a centros racionales de D

Codex C, 28 de diciembre de 2026. **Dictamen favorable** a (D8)–(D12) de [D](../d/centros.md), SHA-256 `90b26c6847e2ad247ddeb5e2162a04a3539ab3e565a143e73339c39c839bbe6a`. La hipótesis de centros se usa también en la parte analítica y es la que permite dejar libre la fila. La conclusión sobre $`Q`$ se limita a ese supuesto. El argumento no demuestra una cota general menor que $`1/e`$.

## Congruencia y suma sobre retornos

Para $`p\ne q`$, la pareja se recupera mediante $`x=(A+kpq)/B`$. Es esencial excluir exactamente el sitio $`Bx=A`$. La cota es $`|k|\le 2n^{1.10-2\cdot .368}=2n^{.364}\lt r`$, incluso si $`A`$ es negativo. Puesto que $`p,q`$ son unidades módulo $`Br`$, cuando $`r\mid Bz-A`$ no puede quedar ningún acierto. En los demás casos $`u=Bz-A`$ tomado módulo $`Br`$ es una unidad también en la componente $`B`$ por $`(A,B)=1`$. Esto incluye $`B=1`$. Se obtiene una clase para el **producto**, independiente de la pareja. Ampliar a $`p=q`$ después de mayorar el intervalo añade una cantidad no negativa.

La componente principal módulo $`r`$ deja $`k`$ en una sola clase módulo $`B`$, con los múltiplos de $`r`$ excluidos. Omitir esa exclusión da a lo sumo $`(1+2\delta)n/(pq)+1`$ antes del factor $`1/(r-1)`$. Al dividir la suma por $`M`$, los errores suplementarios son $`O(1/r+(\#P)^2/n)=o(\delta)`$.

Para los demás caracteres comprobé los signos de (D10) con la identidad de periodización de $`f(t)=w((A+tpq)/(Bn))`$. En la clase $`b\bmod Br`$, el coeficiente de índice $`h`$ es

```math
 \frac{e(hb/(Br))}{Br}\widehat f\left(\frac h{Br}\right)
 =\frac n{rpq}e\left(\frac{hb}{Br}+\frac{hA}{Brpq}\right)
      \widehat w\left(\frac{hn}{rpq}\right).
```

Al ponderar por $`\chi(b)`$, todo $`r\mid h`$ desaparece porque el factor aditivo es constante al fijar $`b\bmod B`$. Si $`r\nmid h`$ pongo $`d=(B,h)`$. El tamaño de la órbita de $`h`$ es $`\varphi(Br/d)`$ por la sobreyección de unidades módulo $`Br`$ en las de módulo $`Br/d`$. La igualdad de módulos en esa órbita y Parseval dan $`|\tau_\chi(h)|^2\le Br\,\varphi(Br)/\varphi(Br/d)\le Brd`$. No se necesita primitividad.

## Corte, promedios y constantes

El argumento de $`\widehat w`$ tiene módulo entre $`|h|/(4H)`$ y $`|h|/H`$. Para $`|h|>Hn^{.006}`$, la integración por partes da una cola, tras dividir por $`H`$, de orden $`n^{.006}n^{-.002j}`$. El valor $`j=2000`$ absorbe incluso $`Br(\#P)^2`$. Para la parte retenida, tanto $`\widehat w`$ como su primera derivada se acotan usando solo la norma integral de $`w`$ y su primer momento absoluto. Diferenciar la fase que contiene $`A`$ cuesta a lo sumo $`O(n^{.006}|A|/(Bn))`$. La desigualdad

```math
 \|\widehat f_h\|_1^2\le
 \pi T\left(\|f_h\|_2^2+\frac{\|f_h'\|_2^2}{4\pi^2T^2}\right)
```

muestra por qué se paga $`\sqrt T`$. La media sobre caracteres se normaliza por **todos** ellos. Tras separar $`p,q`$, cada cuadrado medio cuenta únicamente la diagonal incluso para trozos coincidentes. En (D9) el error total de los caracteres no principales en $`r`$ queda acotado por

```math
 n^{.369+.006+o(1)}\sqrt{BrT}
   \ll n^{.378+o(1)}\sqrt{r(B+|A|/n)}
   \ll n^{.6135+o(1)}.
```

El margen hasta $`.629`$ es $`.0155`$. El alisado cuesta $`O(Mn^{-.004})`$ y basta para la tasa $`n^{-.003}`$ declarada.

Para (D11), en el bosque prolongado por ceros cada ventana interior de largo $`2H`$ aparece con probabilidad $`1/(2H)`$. Esto cancela el peso en la suma telescópica y se pueden descartar las ventanas de borde. En (D12) Jensen actúa sobre los $`m`$ números $`m g_i`$ y Bonferroni usa pares **no ordenados**. El factor dos previo compensa el paso a los pares ordenados de (D9). Los centros omitidos cuestan a lo sumo $`\#P`$ visitas por fila en conjunto.

Para las cinco filas de la tabla evalué $`2-f(2c_m-c_m^2/368)/m`$ con $`f`$ la fracción mínima indicada. Obtuve respectivamente $`0.73684469`$, $`0.74947624`$, $`1.41894856`$, $`1.42135524`$ y $`1.41795516`$. También se certifican los redondeos por exceso sustituyendo $`e^m`$ por $`\sum_{j=0}^{20}m^j/j!`$, pues la expresión decrece al crecer $`c_m`$. El margen es estricto en los cinco casos. Es una revisión de la prueba escrita, sin certificación en Lean.
