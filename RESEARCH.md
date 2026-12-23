# Investigación de Erdős 940

**Estado actual.** Resultados parciales del #940 preparados para revisión externa. La pregunta de densidad y el complemento para r ≥ 5 siguen abiertos. [Resultados y límites de la tercera etapa](#resultados-de-la-tercera-etapa) · [Manuscrito de multiplicidades](output/pdf/energy.pdf) · [Cuatro notas](output/pdf/notes.pdf) · [Código y reproducción](README.md). El envío EGSKAC corresponde exclusivamente a la primera etapa.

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

## Siguiente paso registrado al cerrar la primera etapa

Revisar el dictamen externo cuando llegue. Para avanzar en la segunda pregunta, estudiar la distribución de las fibras enteras de x³+2y³+4z³ en cajas de lado B. Bastaría acotar por O(B³) el número de pares de ternas con el mismo valor. Multiplicar los valores por 8 convierte los coeficientes en 8, 16 y 32, todos 3-potentes. El problema concreto es controlar las diferencias primitivas de tamaño comparable a B, donde las cotas para cada cuádrica por separado pierden demasiado.

## Segunda etapa local · 23 de diciembre de 2026

En esta etapa se trabajó en local. Ninguno de los borradores de esta etapa forma parte del envío EGSKAC.

[Davidson y Wooley, versión 2](https://hexagonmath.org/pdf/2612.01182v2) deducen la hipótesis K* para potencias perfectas de Bombieri–Lang débil sobre Q. Su proposición 2.1 proporciona uniformidad en un abierto de una familia de tipo general. Remiten al [teorema C de una prepublicación reciente](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026). Trato esta dependencia de forma explícita. [Chow y Dietmann](https://hexagonmath.org/pdf/2612.01280v3) abordan otra clase de polinomios. Aplicar directamente la cota para potencias a cada combinación de coeficientes pierde demasiado al sumar los errores.

Objetivo intermedio. Demostrar K* para todo F_r y sus subconjuntos, de modo que la pérdida sea X^ε en el momento crítico. En una parametrización por productos, el divisor del infinito tiene singularidades que impiden aplicar automáticamente la prueba para potencias. Intentaré construir formas pluricanónicas con ceros prescritos y hacer descender el conjunto excepcional a las coordenadas de los sumandos mediante reescalado racional. Después comprobaré si la cota se puede convertir en una estimación sin pérdida en la pregunta de densidad.

## Del momento crítico a una ley de multiplicidades

El primer revisor de la segunda etapa comprobó el argumento de la versión inicial bajo BL y propuso incluir los coeficientes en la base de parámetros. Esto permite tomar todos los grados de los factores iguales, eliminar los denominadores y homogeneizar la excepción en los productos. La [proposición 2.2 de Davidson y Wooley](https://hexagonmath.org/pdf/2612.01183v1) da el mismo abierto sobre un cuerpo de números fijo.

Para tres sumandos, la excepción homogénea se proyecta en una unión fija de curvas planas. Una parametrización racional con un solo polo deja polinomios cuya suma vale uno. Dos raíces distintas de multiplicidad menor que tres permiten aplicar la cota binaria sobre un cuerpo de descomposición. Con una o ninguna de esas raíces, el denominador del parámetro debe entrar con potencia alta en n. La identidad 16q^6 = 16t^6 + 8(q²+qt−t²)^3 + 8(q²−qt−t²)^3 sugiere el máximo n^(1/6). Objetivo inmediato. Obtener cotas superior e inferior coincidentes para el número de n con al menos T representaciones cuando T crece como una potencia arbitrariamente pequeña de X. Revisar por separado los grados bajos, las curvas de dos polos y la suma sobre denominadores.

## Resultados de la segunda etapa

Todos los teoremas superiores nuevos se presentan como implicaciones de **BL**, la no densidad de puntos racionales en variedades suaves, proyectivas, geométricamente íntegras, de tipo general y dimensión positiva sobre Q. [Davidson y Wooley, teorema 1.1](https://hexagonmath.org/pdf/2612.01182v2#page=2) la deducen del [teorema C de OpenAI](https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026). No he auditado la demostración de ese teorema. La comprobación de las hipótesis de las dos proposiciones de uniformidad figura en [el manuscrito](energy.tex). Las cotas inferiores por identidades polinómicas no usan BL.

Para R(n), número de ternas ordenadas de enteros positivos 3-potentes de suma n, y N(X,T), número de n ≤ X con R(n) ≥ T, se obtiene lo siguiente.

- El teorema 1 da N(X,T) de orden X^(1/3)/T para X^δ ≤ T ≤ c X^(1/6), para cada 0 < δ < 1/6 fijo. Por encima del umbral X^δ la masa total de representaciones es de orden X^(1/3) log X. Para cada k ≥ 1 fijo, el exponente del momento de orden k es max(1,(k+1)/6) salvo o(1).
- El teorema 9 identifica una familia que explica todas las representaciones salvo O(n^(1/7)). Con τ = (√5−1)/2 y la función explícita M(n) de la sección 7, resulta R(n) = 6⌊τ M(n)⌋ + O(n^(1/7)). El límite superior de R(n)/n^(1/6) es 6τ/16^(1/6) y se alcanza asintóticamente en n = 16q^6. La sección 9 prueba que tanto la fórmula del teorema 9 como las cotas para N(X,T) siguen siendo válidas contando todas las representaciones con uno, dos o tres sumandos. Los sumandos individuales y los pares contribuyen O_ε(n^ε) por el corolario 6.
- Para cubos perfectos positivos los teoremas 10 y 11 dan una cola de orden X^(1/3)/T³ en el intervalo X^δ ≤ T ≤ c′ X^(1/12), para 0 < δ < 1/12 fijo. La familia de [Mahler](https://carmamaths.org/resources/mahler/docs/040.pdf) explica todas las ternas salvo O(n^(1/15)). El límite superior normalizado por n^(1/12) es 6/3^(1/6). [Maynard, sección 1](https://doi.org/10.1112/jlms.70554) expone el problema clásico y la identidad de Mahler.
- Para todo r ≥ 2 el teorema 2 acota el momento crítico con pesos arbitrarios sobre F_r(X) por X^ε veces la potencia r de la suma de cuadrados de los pesos, salvo una constante. El teorema 3 da una estimación puntual de orden X^ε fuera de un conjunto algebraico homogéneo fijo, uniforme incluso en coeficientes racionales no nulos. La cota |S_r ∩ [1,X]| ≫ X^(1−ε) por sí sola ya se deduce de Davidson y Wooley para potencias perfectas. La versión con todos los sumandos y pesos es la extensión aquí estudiada. El corolario 6 trata dos sumandos en cuerpos de números. Un [trabajo reciente sobre el #943](https://hexagonmath.org/2612.01710v1) trata la suma binaria sobre Q mediante Vojta truncada.

### Qué falló y qué permitió avanzar

Sumar las estimaciones para potencias puras sobre todos los factores residuales pierde uniformidad. Aplicar adjunción sin compensar las singularidades del infinito tampoco justifica la extensión de las formas diferenciales. La sección 2 introduce el factor ∏ Z_ij^j y obtiene el orden inferior r(v(w)−1)+∑ A_i−r min A_i en cada divisor pertinente. El coste de la traslación en la sección 3 es X^(2[K:Q]/d), con d arbitrariamente grande pero fijo. No se puede tomar d dependiente de X en esta estimación sin controlar las constantes y los grados de los conjuntos excepcionales.

Descartar todas las ternas excepcionales por dimensión pierde demasiada información para un n fijo. La homogeneidad permite normalizar sus curvas. En género cero, dos polos llevan a un problema de divisores de ideales. Un polo lleva a una identidad polinómica. Dos raíces distintas de multiplicidad insuficiente llevan a la cota binaria. En el caso restante la positividad excluye grados pequeños. El segundo momento sobre pares de denominadores con un mismo n evita perder factores logarítmicos en la cola. La clasificación algebraica de los casos extremos de grado 6 para 3-potentes y grado 4 para raíces de cubos ordinarios da las constantes exactas.

### Verificaciones y alcance

- Para reproducir las cuentas ejecutar `make check-energy` en este directorio. Usa Python 3.10 o posterior, sin dependencias externas. El comando `make energy` compila el PDF con dos pasadas de pdfLaTeX. Las comprobaciones de la primera etapa siguen disponibles con `make check`.
- [Código](energy_check.py) y [salida exacta](energy_checks.txt). Se comprobaron 416 500 identidades con positividad y 5 368 pares de denominadores. Se contrastó la parametrización de Mahler para 50 000 valores de W con n = W³. La curva de grado seis dio exactamente 498 ternas repartidas entre 60 objetivos hasta 2 000 000. En el mismo intervalo completo hubo 41 198 552 ternas ordenadas de 3-potentes y 1 720 048 valores distintos. El máximo finito de 703 ternas en 1 944 000 ilustra por qué el término de error y su constante importan a estas escalas. Estas pruebas finitas no verifican por sí solas las afirmaciones asintóticas.
- Tres agentes participaron en la revisión adversarial de esta segunda etapa. Ninguno recibió un veredicto previo. Dos examinaron las pruebas y sus sucesivas ampliaciones. El primero propuso incluir los coeficientes en la base, simplificar la eliminación de las excepciones y analizar las identidades extremas. El segundo comprobó las clasificaciones, las constantes, la cola y la aritmética de las parametrizaciones. Ambos detectaron una deficiencia en la elección de una constante común. El cubo del producto de las constantes podía dejar exponente dos al dividir por una de ellas. Se sustituyó por la cuarta potencia y se explicitó la elección local de C. El tercero leyó el manuscrito completo, reprodujo la salida de Python y contrastó los recuentos por convolución. Se diferenciaron las constantes en la sección 9 y se añadió una comprobación explícita de ausencia de duplicados en la familia de Mahler. La última revisión de cada argumento no dejó objeciones matemáticas pendientes. No hay revisión humana, prueba formal ni certificación de prioridad. Las búsquedas de trabajos anteriores no localizaron las dos clasificaciones con estas conclusiones.
- No se ha actualizado ningún repositorio remoto ni se ha enviado este manuscrito por el formulario.

### Siguiente paso concreto

Para la densidad, toda la masa por encima de X^δ, con δ fijo entre 0 y 1/6, es o(X) por la nueva estimación. La masa de orden X puede seguir concentrada en multiplicidades que tiendan a infinito más despacio que toda potencia. Bastaría para refutar la densidad cero en r = 3 exhibir una constante K y una sucesión de cajas de lado B donde una proporción positiva de las ternas de x³+2y³+4z³ dé valores con a lo sumo K representaciones dentro de la caja. En efecto, multiplicando por 8 se obtendría una proporción positiva de valores distintos de S₃ hasta 56 B³. El teorema 10 da O_ε(B^ε) para todas las fibras de esta forma por su obstrucción 2-ádica en el nivel cero.

El recuento finito en la caja de lado 160 da 3 067 018 ternas con valor único sobre 4 096 000, con energía 5 328 188. La siguiente prueba a intentar es acotar la contribución de las colisiones no triviales con las seis raíces primitivas y diferencias grandes mediante una media sobre los vectores de diferencias. Para cada vector h, la identidad 4((x+h)³−x³) = 3h(2x+h)²+h³ produce una cuádrica diagonal con congruencias de paridad. Se necesita un control medio de orden B³ o un argumento de descarte que conserve una proporción fija de las ternas. El coste B^ε impide obtenerlo por la cota puntual actual. Tampoco se ha probado la infinitud del complemento para r ≥ 5.

## Tercera etapa local · 23 de diciembre de 2026

Antes del cierre se trabajó en local. Releí la [ficha de #940](https://erdosproblemaday.com/problem/940) y las notas de [Plasma AI](https://github.com/plasma-ai/erdos/tree/main/wiki/research/erdos_940). No apareció una solución general en las búsquedas sobre cubos positivos, la hipótesis K*, la conjetura de Manin y sumas de potentes. [Wang, teorema 1.3](https://arxiv.org/pdf/2108.03398#page=3) sigue necesitando conjeturas adicionales.

Un primer intento para r ≥ 5 fue exigir representaciones simultáneas de múltiples escalados. Al multiplicar un objetivo coprimo con p por p^(r+1), las representaciones que proceden de levantar m y pm son disjuntas, pero las medias de esos dos conjuntos también se suman. Más abajo registraré la obstrucción precisa. Para la vía cúbica, fijar un par de raíces de diferencia pequeña deja cuatro cubos con nivel no nulo. Hay una extensión a todas las secciones por hiperplanos afines de la ecuación de colisión, en estudio en [slices.md](slices.md).

La búsqueda de colisiones se ha orientado a las ternas mixtas. Cuando el número de colisiones crece más rápido que B³, un descarte iterado obliga a encontrar una subfamilia en la que ninguna de las veinte proyecciones a tres raíces tenga una fibra ocupada pequeña. El experimento para B hasta 220 no encontró esa subfamilia ni siquiera con mínimo dos en ocho de las proyecciones. Esa observación es estrictamente finita.

## Resultados de la tercera etapa

Se interrumpió la búsqueda de nuevas vías por petición del usuario. Se cerraron las pruebas y las comprobaciones para publicar y enviar juntos los resultados de las etapas segunda y tercera. La primera etapa ya se envió por separado. Todo lo que sigue usa BL débil sobre Q en las cotas superiores, con el mismo alcance y las mismas reservas que el manuscrito de multiplicidades.

### Distribución y coste de eliminación

En [la nota 1](profile.md) se cuenta R(n) con uno, dos o tres sumandos, ordenados y con repeticiones. La función M(n) de la sección 7 de [energy.tex](energy.tex) distingue una familia de R*(n) = 6⌊τ M(n)⌋ representaciones, con τ = (√5−1)/2. Una vez retirada esa familia, la masa de E(n) = R(n)−R*(n) sobre los niveles n ≤ X con E(n) ≥ T es Oδ(X^(1/3)/T). En particular solo hay Oδ(X^(1/3)/T²) niveles así. El rango es T ≥ X^δ para cada δ fijo entre 0 y 1/6.

Se obtiene un perfil explícito para N(X,T) con error Oδ(X^(1/3) T^(−4/3)). Si además T = o(X^(1/6)), resulta N(X,T) ∼ C X^(1/3)/T con la constante de la fórmula (3) de la nota. El factor 2^(−7/3) se cuenta dos veces por la rama de M semientero. En el rango X^δ ≤ T ≤ c X^(1/6), el coste mínimo de retirar sumandos para que **cada entero** n ≤ X tenga menos de T representaciones tiene orden X^(1/3)/T. La cota inferior es incondicional y usa una familia de identidades y el recuento de normas en Q(√5).

Para cada K fijo positivo se puede elegir un mismo conjunto para todas las escalas X y todos los exponentes ε. Se pueden retirar O_K(X^(1/3)/(log(2X))^K) sumandos hasta X y dejar todas las multiplicidades acotadas por O_{K,ε}(n^ε) para cada ε positivo. Se pierden como máximo O_K(X/(log(2X))^K) valores distintos. La pregunta de densidad persiste tras esa eliminación.

Los obstáculos iniciales fueron los grados bajos y las pérdidas al sumar sobre divisores. En los grados cuatro y cinco las relaciones entre coeficientes o bien exigen raíces irracionales, o bien fuerzan restricciones en el denominador. En siete y ocho se normalizan los coeficientes alrededor de tres centros. La coincidencia de centros se trata a mano. Para centros distintos se descarta cada sistema por una base de Gröbner sobre Q. En el tercer momento se agrupan tres denominadores por su mínimo común múltiplo y se promedia el coste de los primos excepcionales. El ahorro del denominador evita una pérdida logarítmica.

### Secciones de las colisiones

[La nota 2](slices.md) prueba O_ε(B^(2+ε)) para pares distintos de ternas en [1,B]³ con F(x)−F(y)=m dentro de cualquier hiperplano afín racional, uniformemente en el hiperplano y el entero m, para F(x)=x₁³+2x₂³+4x₃³. El exponente 2 es óptimo salvo ε. Se descartan así las diferencias pequeñas y la unión de O(B^(1−δ)) hiperplanos para δ positivo fijo. El paso a niveles desplazados permite trasladar la estimación a los dos modelos de comparación.

La proyección inicial del conjunto excepcional no justificaba recurrir a la cota en codimensión arbitraria. Se sustituyó por una proyección birracional explícita y se descartaron cilindros mediante el mapa de Gauss, usando solo el caso de hipersuperficies de [Vermeulen, teorema 1.2](https://arxiv.org/pdf/2311.05433#page=20). El caso cónico usa [Huang y Liu, teorema 1.1](https://arxiv.org/pdf/2612.12301#page=3). La primera versión del corolario de diferencias necesitaba excluir la diagonal y acotar δ por 1. La identidad 11³+2·4³=1+2·9³ sirve para controlar esos límites.

En [sections.cpp](sections.cpp) se enumeran pares ordenados y se eliminan los que comparten una coordenada correspondiente. Después se borran iterativamente las fibras ocupadas de tamaño menor que k. Para B=220 hubo 3 228 884 colisiones fuera de la diagonal y quedaron 2 825 844 al eliminar las compartidas. Las ocho proyecciones que eligen una raíz de cada pareja eliminaron todas con k=2, en las siete cajas probadas. El revisor reprodujo independientemente las 83 líneas con otra enumeración y con las proyecciones en orden inverso. La [salida](sections.txt) ilustra la diferencia entre las dos, ocho y veinte proyecciones. La ausencia de una familia superviviente solo está comprobada para estos tamaños. La cota general requiere controlar las colisiones que no están confinadas a pocas secciones.

### Dos sucesiones de comparación y un obstáculo preciso

[La nota 3](obstruction.md) construye una perturbación creciente que puede estar por debajo de cualquier tolerancia no decreciente que diverja. Conserva cada congruencia fija a partir de cierto punto y conmuta con cada multiplicador 3-potente fijo salvo en una fracción que tiende a cero. La idea de concentrar valores mediante congruencias procede de [Plasma AI](https://github.com/plasma-ai/erdos/blob/main/wiki/research/erdos_940/metric_coefficients.md). La construcción aquí actúa sobre todos los 3-potentes y conserva además el perfil principal, el máximo normalizado, el orden óptimo de eliminación y las cotas con pesos y de secciones. Sus sumas tienen densidad cero. Para los enteros genuinos la nota da un conjunto explícito de sumandos de densidad relativa cero que concentra las grandes multiplicidades en el sentido preciso de su sección 6.

[La nota 4](positive.md) obtiene las mismas propiedades enumeradas en su teorema, con densidad superior positiva para las sumas. Ambas perturbaciones son o(a^(2/3)). La segunda usa intervalos muy separados, ternas primitivas, colores aleatorios para los cofactores, un recuento en intervalos y una condición de separación de niveles. Sumar sin más las representaciones desplazadas en bloques diádicos perdía un logaritmo. Se cuenta cuántas de una misma familia llegan a un destino, separando el número de cofactores móviles diferentes. Las dos construcciones pueden sacar sumandos del conjunto de 3-potentes. Ninguna decide la pregunta para el conjunto verdadero.

Para r ≥ 5 se examinó también el levantamiento simultáneo de representaciones. Si m es coprimo con un producto finito de primos y r ≤ e_p < 2r, cada representación de m∏p^b_p, con 0 ≤ b_p ≤ e_p−r, se levanta multiplicando todos los sumandos por ∏p^(e_p−b_p). La mínima valoración en p de los sumandos originales es cero, pues b_p < r. Las familias levantadas son disjuntas por sus mínimas valoraciones. Las aportaciones a la media se acumulan también y este conteo no proporcionó contradicción. El intento no prueba la infinitud del complemento.

### Revisión y reproducción de la tercera etapa

- Un revisor examinó las secciones y volvió a comprobar la proyección, la ampliación a todo m y el corolario corregido. Otro revisó las dos versiones de la construcción de densidad cero y comprobó el alcance de las eliminaciones y de la protección aritmética. Se corrigió asimismo un paso de divisibilidad en la prueba de que los múltiplos de cuartas potencias grandes son escasos.
- Dos revisores examinaron la distribución y la eliminación. Ambos reprodujeron los doce ideales unitarios. Uno repitió la eliminación con el tercer centro en cero, otra normalización del segundo coeficiente y una expansión directa de los polinomios. El cálculo de [classify.py](classify.py) forma parte de la prueba. El resto de los recuentos numéricos es ilustrativo.
- En la nota de densidad superior positiva se corrigieron dos errores de la sección 2 detectados por el revisor. El intervalo de anchura cB² admite una cota de orden cB⁵ por el volumen de seis variables, antes de multiplicar por una probabilidad de orden B^(−2). Para e=1,2 el factor imprimitivo normalizado es p^(e−6). El revisor comprobó las correcciones y se precisaron los cofactores del grupo de la fórmula (3a). Los revisores no encontraron objeciones de fondo pendientes bajo las hipótesis citadas. Son revisiones con agentes de IA, sin dictamen humano ni verificación en un asistente de pruebas.
- Se ejecutó `make check-all` con SymPy 1.14.0 disponible para el cálculo exacto y C++17 para las colisiones. Las cuatro salidas coincidieron con los archivos del proyecto. `make energy notes` recompila el [manuscrito de multiplicidades](output/pdf/energy.pdf) y las [cuatro notas](output/pdf/notes.pdf). Los PDF tienen 14 y 22 páginas. Las instrucciones completas figuran en [README.md](README.md).

### Próximo paso si se reanuda el trabajo

Contrastar el dictamen externo con el texto exacto presentado. El paso matemático pendiente para intentar refutar densidad cero en r=3 es demostrar que una proporción fija de las ternas de F cae en fibras de tamaño acotado a lo largo de una sucesión de escalas. Los dos modelos muestran que haría falta una propiedad adicional de los cubos genuinos para deducirlo de estas estimaciones. Para r ≥ 5 sigue pendiente una obstrucción a la cobertura que sobreviva al sumar las familias de coeficientes. No se afirma un bloqueo absoluto de otras estrategias.
