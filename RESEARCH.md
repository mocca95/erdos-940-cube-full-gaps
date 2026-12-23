# Investigación de Erdős 940

## Preguntas y estado inicial · 23 de diciembre de 2026

Para un entero r ≥ 3 sea F_r el conjunto de enteros positivos n para los que p | n implica p^r | n para cada primo p. Se incluye el 1. Sea S_r la unión de las sumas de uno hasta r elementos de F_r, permitiendo repeticiones. ¿Es infinito el complemento de S_r en los enteros positivos? ¿Tiene S_r densidad natural cero? Se pide el resultado para cada r ≥ 3. Admitir ceros como relleno no cambia estas preguntas.

Leí el [enunciado de Bloom](https://www.erdosproblems.com/940) con sus dos partes (Erdős, 1976, p. 33, y libro de Oberwolfach, Erdős e Ivić). La [ficha de Erdős Problem a Day](https://erdosproblemaday.com/problem/940) destaca la segunda. La [entrada de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml) dice open. No encontré una solución general convincente.

- [Beyer de Ryke](https://arxiv.org/abs/2609.35772) da clases reducidas con densidad relativa superior arbitrariamente pequeña para r = 3.
- [Plasma AI](https://github.com/plasma-ai/erdos-940) formaliza densidad inferior positiva del complemento para r = 3 y 4. Sus [notas](https://github.com/plasma-ai/erdos/tree/main/wiki/research/erdos_940) contienen además una cota inferior uniforme positiva para la media de representaciones en progresiones cuando r ≥ 5, superior a uno incluso sin ordenar en r = 5.
- [Wang](https://arxiv.org/abs/2108.03398), teorema 1.3, obtiene densidad inferior positiva para sumas de tres cubos bajo conjeturas. No se suponen aquí.
- [Ghidelli](https://doi.org/10.1112/jlms.12312) obtiene huecos cuantitativos para una forma cúbica diagonal fija. Eso no excluye la unión infinita asociada a F_3.

## Primeros intentos

El conteo en progresiones para r ≥ 5 tropieza con la convergencia de las desviaciones locales incluso en la clase cero. Para la segunda pregunta, descomponer cada sumando como d x^r, con exponentes de d entre r+1 y 2r−1 en su soporte, deja pesos sumables d^(−1/r). Una refutación por densidad positiva superior para un r dado requiere que ya una forma diagonal fija tenga esa propiedad. No se puede deducir del conteo de tuplas.

Siguiente paso. Para r = 3 buscar huecos simultáneos para todas las formas. Explorar una selección ponderada de primos con objetivo cero y controlar el crecimiento en la cola de coeficientes.

## Estrategia en desarrollo

1. Imponer el objetivo cero módulo p para un desplazamiento, levantado con valoración uno módulo p². El término de orden p^(−1/2) puede tener signo favorable. Para los demás desplazamientos el error es O(1/p). Hacer que todos los coeficientes pequeños sean cubos a la vez mediante descomposición completa funciona para una escala fija, pero el campo crece muy deprisa.
2. En su lugar ponderar los primos por el cuadrado de un polinomio en el carácter de Jacobi y los caracteres cúbicos de las clases pequeñas. La ortogonalidad produce simultáneamente una señal de orden 1/√N en cada una de N clases. El término cuadrático tiene tipo infinito distinto de cero al multiplicarlo por la traza, de modo que no crea una deriva positiva para las demás clases.
3. Elegir independientemente el destino de cada primo. Acotar la esperanza de la suma total de los productos locales. Los coeficientes intermedios necesitan el teorema de los ideales primos con conductor variable. Para los grandes sirve un mayorante absoluto y la convergencia con un momento extra.
4. Objetivo adicional. Insertar en el hueco grupos de primos de diámetro acotado. Reservar sus desplazamientos para una congruencia fija de tipo Beyer de Ryke, y cribar las representaciones con las mismas restricciones de factores primos pequeños que en la demostración de Maynard.

Siguiente paso. Verificar signos y normalizaciones por conteo exacto, y demostrar la uniformidad de los dos argumentos de criba.

## Resultado parcial y bloqueo

El [manuscrito](output/pdf/gaps.pdf) prueba para cada ε entre 0 y 2/3 y cada m fijo un número de centros de al menos X exp(−C (log X)^(1/4)) en [X,2X], con radio ⌊(log log X)^(2/3−ε)⌋ libre de S₃ y al menos m primos en [n,n+C_m]. Para cada radio fijo se obtiene además una proporción inferior positiva entre los centros primos. Para cada longitud fija, los inicios de intervalos vacíos tienen densidad inferior positiva. La afirmación no exige que el intervalo sea maximal.

El peso cuadrático da una correlación de 2/√N en cada clase seleccionada. Con Y = (log X)^(1/4), u = log Y y R = u^(2−ε), se toman las clases libres de cubos de radical ≤ R. Su cantidad es a lo sumo R(1+log R). El coste L = 20√N log u deja exp(200L) dentro de la zona uniforme del teorema de ideales primos. Los productos de coeficientes más grandes se controlan por el momento de orden 1/16. Para insertar primos se conserva la serie singular al aplicar [Maynard, proposición 6.1](https://arxiv.org/pdf/1405.2593), junto con [la cota de Vaughan, teorema 1.1 en Ferrari](https://arxiv.org/pdf/2005.09543). Los detalles, las referencias clásicas y el orden de los parámetros están en [gaps.tex](gaps.tex).

La proporción de centros garantizada a radio creciente tiende a cero. Concentrar las restricciones en una progresión no da una cota o(X) para el conjunto representable. Sigue sin haber una cota logarítmica media o de segundo momento suficientemente fuerte para la multiplicidad de una forma diagonal fija. Para r ≥ 5 tampoco hay una fuente de ahorro local acumulado análoga. No se resuelve ninguna de esas preguntas. Las búsquedas adicionales por «three cube-full», «cubefull», «long gaps», «prime clusters», «940» y «Ghidelli» no localizaron este teorema, lo cual no certifica prioridad.

## Pruebas numéricas y revisión

Se ejecutó [check.py](check.py) y se reprodujo [checks.txt](checks.txt) con make check. Se comprobaron 54 756 objetivos unidad y 17 280 levantamientos, incluidos primos divisores de coeficientes. El producto formal se comprobó en 81 perfiles. La muestra en 745 primos es descriptiva. En 100 001 a 1 000 000, inclusive, hay 131 106 enteros y 4 412 primos sin representación. Estas cantidades finitas no intervienen en el teorema.

Un agente de Codex (GPT-6) sin acceso al dictamen del primer agente revisó el texto, las hipótesis citadas y las estimaciones, e hizo sus propios recuentos locales. Se añadió una demostración de la región libre de ceros sobre el cuerpo de Eisenstein usando que el cuadrado del carácter no es principal, se precisó la interpretación de los intervalos y se explicitaron los parámetros de Maynard. El revisor volvió a leer el manuscrito y no encontró objeciones matemáticas pendientes. Se incorporó su sugerencia editorial de decir «al menos m» en el resumen. No hay revisión humana ni verificación formal de este trabajo.

## Publicación y revisión externa

El [repositorio público](https://github.com/mocca95/erdos-940-cube-full-gaps) se creó el 23 de diciembre de 2026. La [versión enviada](https://github.com/mocca95/erdos-940-cube-full-gaps/tree/8d6b0b047a5633bccc27ffc31b5d412063433c1e) incluye la prueba, la fuente, el código y los resultados. El PDF obtenido desde el repositorio público coincidió byte a byte con el local.

El [formulario de Erdős Problem a Day](https://erdosproblemaday.com/submit) confirmó la recepción del envío **EGSKAC** para el #940, firmado por Tony Montero Canete en la categoría de resultado parcial. Se enviaron el enlace al repositorio, el enlace al PDF de esa versión, un resumen, las limitaciones y la declaración de uso de IA. Se autorizó la publicación en el sitio. El envío está en cola, sin veredicto. Si se publica, el sitio indicó [esta dirección](https://erdosproblemaday.com/submission/egskac).

## Siguiente paso

Revisar el dictamen externo cuando llegue. Para avanzar en la segunda pregunta, estudiar la distribución de las fibras enteras de x³+2y³+4z³ en cajas de lado B. Bastaría acotar por O(B³) el número de pares de ternas con el mismo valor. Multiplicar los valores por 8 convierte los coeficientes en 8, 16 y 32, todos 3-potentes. El problema concreto es controlar las diferencias primitivas de tamaño comparable a B, donde las cotas para cada cuádrica por separado pierden demasiado.
