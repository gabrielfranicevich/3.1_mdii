# P vs NP

---

## Tabla de Contenidos

1. **NP-completitud**
   - Reducción Polinomial
   - NP-completo
   - Teorema de Cook
2. **Teoremas de Karp**
   - 3SAT
     - Construcción
     - $B\text{ sat} \Rightarrow \tilde{B}\text{ sat}$
     - $\tilde{B}\text{ sat} \Rightarrow B\text{ sat}$
   - 3-color
     - Construcción de $G$
     - $B\text{ sat} \Rightarrow \chi(G) = 3$
     - $\chi(G) = 3 \Rightarrow B\text{ sat}$

---

## 1. NP-completitud

La clase pasada dimos la definición y ejemplos de problemas en $\text{NP}$ (y $\text{co-NP}$). En esta clase introduciremos las nociones de **NP-hard** y **NP-completo**, y similar para $\text{co-NP}$.

Estos conceptos saldrán de una herramienta que se usa para "comparar" problemas de decisión. Es decir, dados dos problemas de decisión queremos poder decir cuál de los dos es "más fácil" de resolver.

### Reducción Polinomial

Obviamente, si supiéramos cuál es la mejor complejidad de algoritmos que resuelven cada uno de ellos, ya estaría; pero como vimos, no se conoce la complejidad de muchos problemas en $\text{NP}$, ni siquiera si son o no polinomiales.

El concepto clave para comparar problemas es el de **Reducción Polinomial**:

- La idea básica es definir *reducción polinomial* de forma tal que si reducimos polinomialmente un problema de decisión $\tau$ a un problema de decisión $\rho$, entonces si podemos resolver $\rho$, podamos resolver $\tau$ con sólo un esfuerzo extra polinomial.

De esa forma, si podemos reducir polinomialmente un problema de decisión $\tau$ a un problema de decisión $\rho$, entonces $\tau$ es "más fácil" de resolver que $\rho$, porque si pudiéramos resolver $\rho$, entonces automáticamente podríamos resolver $\tau$ usando la forma de resolver $\rho$ más un esfuerzo extra polinomial para "transformar" $\tau$ en $\rho$.

Ahora bien, hay varios conceptos distintos de reducción polinomial en la literatura.

#### Reducción Polinomial de Cook y de Karp

Las dos más conocidas son:

1. La **reducción polinomial de Cook** (también llamada reducción de Cook-Turing o a veces reducción polinomial de Turing).
2. La **reducción polinomial de Karp** (el mismo de Edmonds-Karp).

Si bien la primera fue la de Cook, la que casi todo el mundo usa es la de Karp.

#### Razones para usar la reducción de Karp

Hay varios motivos para eso:

- Si un problema se reduce a otro por medio de una reducción de Karp, entonces también se reduce por medio de una reducción de Cook. Al revés no se sabe si siempre es cierto (se sospecha que no, pero no se sabe; de hecho, si fuera cierto entonces $\text{NP} = \text{co-NP}$).
- Ambas nociones dan origen a distintos conjuntos $\text{NP-hard}$ y $\text{co-NP-hard}$, y en realidad bajo reducción de Karp esos dos conjuntos son distintos, pero bajo Cook son iguales.
- Como la reducción de Karp es más "granular" y permite diferenciar más clases de complejidad, es la que más se usa.
- Aún si les gusta más la de Cook, si les enseñara todo usando reducciones de Cook después no entenderían mucha parte de la literatura de esta área, que usa Karp.

Así que daremos una idea de ambas, pero luego daremos la definición formal y todas las pruebas usando la de Karp.

#### Reducción Polinomial de Cook vs. Karp

En ambas, la idea es que si reducimos polinomialmente $\tau$ a $\rho$, deberíamos poder resolver $\tau$ con sólo esfuerzo polinomial extra sabiendo resolver $\rho$.

- **Cook** (basándose en una noción similar de Turing, pero donde no requería la parte "polinomial") define que $\tau$ se reduce polinomialmente a $\rho$ si: dado un oráculo que resuelve instancias de $\rho$ en tiempo $O(1)$, podemos construir un programa que tome una instancia de $\tau$ y, haciendo una cantidad polinomial de llamadas al oráculo de $\rho$, resuelva $\tau$ en tiempo polinomial.
- Entonces, en la reducción de Cook podemos resolver muchas veces (mientras sea una cantidad polinomial de veces) distintas instancias de $\rho$ para resolver una instancia de $\tau$. También tiene el "poder" de que aunque se llame al oráculo una sola vez, luego se pueden hacer "cosas" con el resultado del oráculo.
- **Karp** restringe mucho más lo que se puede hacer: sólo permite **una llamada** al oráculo y además hay que **usar directamente** el resultado.

#### Definición Formal: Reducción Polinomial de Karp

> **Definición (Reducción Polinomial de Karp):**
> Dados dos problemas de decisión $\rho$ y $\tau$, se dice que $\tau$ es *reducible polinomialmente* a $\rho$ ($\tau \le_P \rho$) si existe un algoritmo $A$ polinomial que, dadas instancias $x$ de $\tau$, produce instancias $A(x)$ de $\rho$, de forma tal que para toda instancia $x$ de $\tau$ se cumple que:
> $$\tau(x) = \rho(A(x))$$

Como estamos hablando de problemas de decisión, las respuestas posibles son sólo $\text{SÍ}$ o $\text{NO}$, así que la forma general de los teoremas que prueban reducción de Karp es:

1. Se da el algoritmo $A$ y se muestra que es polinomial.
2. Se prueba que $\tau(x) = \text{"SÍ"} \Rightarrow \rho(A(x)) = \text{"SÍ"}$.
3. Se prueba que $\rho(A(x)) = \text{"SÍ"} \Rightarrow \tau(x) = \text{"SÍ"}$ (o bien su equivalente lógico, por ejemplo, probar $\tau(x) = \text{"NO"} \Rightarrow \rho(A(x)) = \text{"NO"}$).

> **Advertencia importante sobre errores lógicos en exámenes:**
> Muchos alumnos cometen serios errores lógicos; por ejemplo, intentar probar [2] sin dar antes el algoritmo $A$. O peor, intentar probar $[\rho(A(x)) = \text{"SÍ"} \Rightarrow \tau(x) = \text{"SÍ"}]$ usando en el medio de la prueba... que $\tau(x) = \text{"SÍ"}$.
> Esto suele pasar porque memorizan sin entender las partes [2] y [3] y en el medio de la prueba de [3] ponen un fragmento de la prueba de [2].
> Veremos algunas pruebas de reducción y en todo examen final se requerirá una de estas pruebas. Por más que tengan el 90% de la prueba "bien", si cometen un error lógico grave como los indicados arriba el descuento de puntos será masivo.

---

### NP-completo

> **Definición:**
>
> 1. Un problema de decisión $\rho$ se dice **NP-hard** si $\tau \in \text{NP}$ implica $\tau \le_P \rho$.
> 2. $\rho$ se dice **NP-completo** si es $\text{NP-hard}$ y está en $\text{NP}$.

Es decir, los problemas $\text{NP-hard}$ son problemas que son "más difíciles" que cualquier problema en $\text{NP}$. No es extraño pensar que existan problemas así, pero para el caso de $\text{NP-completo}$, pedimos que además el problema también esté en $\text{NP}$.

En principio podría suceder que no exista ningún problema $\text{NP-completo}$, sino que tuviéramos dentro de $\text{NP}$ problemas cada vez más difíciles, o problemas incomparables entre sí; pero de hecho se conocen miles de problemas $\text{NP-completos}$. Son todos "igualmente" difíciles entre sí, y todos ellos son los más difíciles de los problemas $\text{NP}$.

#### Implicancias para $\text{P}$ vs $\text{NP}$

- Para probar $\text{P} = \text{NP}$ no hace falta dar un algoritmo polinomial **para cada** problema $\text{NP}$. Basta darlo para **uno cualquiera** de los problemas $\text{NP-completos}$. Pues si $\rho$ es $\text{NP-completo}$ y se prueba que $\rho \in \text{P}$, entonces dado cualquier otro problema $\tau \in \text{NP}$ podemos probar que $\tau \in \text{P}$ reduciéndolo a $\rho$, como se explicó antes.
- Por otro lado, si se quiere probar $\text{P} \ne \text{NP}$, entonces en vez de buscar algún problema cualquiera, lo lógico es buscar uno de entre la lista de problemas $\text{NP-completos}$, ya que siendo los más difíciles, si algún problema $\text{NP}$ no está en $\text{P}$, ellos tampoco lo estarán.

Veamos cuál fue el primer problema que se demostró que era $\text{NP-completo}$.

---

### Teorema de Cook

> **Teorema (de Cook, 1971):**
> $\text{(CNF-)SAT}$ es $\text{NP-completo}$.

- Cook probó este teorema usando su reducción y luego Karp probó que también valía para la suya.
- El ruso Levin probó en forma independiente un teorema similar pero no era sobre problemas de decisión, así que a veces es llamado el **teorema de Cook-Levin**.

#### Demostración del teorema de Cook

**Prueba:** No la daremos. En general requiere estar familiarizado con máquinas de Turing, aunque sospecho que debe haber alguna prueba más informal dando vuelta.

Esencialmente hay que ver que se puede codificar cualquier máquina de Turing no determinística como una expresión booleana en CNF. Algunas veces la han dado en 4to año, pero por lo que me comentaron la prueba les ha llevado de 2 a 4 clases, y entiendo que no la dan más.

---

## 2. Teoremas de Karp

Karp probó no sólo que el teorema de Cook valía para su noción de reducción polinomial, sino que probó que **otros 21 problemas** eran $\text{NP-completos}$ (según *su* noción de reducibilidad, y por lo tanto, también para la de Cook).

Para probar esto, lo que usaba Karp era reducción **de** $\text{SAT}$ (o de algún otro de los problemas que ya habían sido probados $\text{NP-completos}$) **a** ese problema.

Esto es así pues si $\sigma$ es $\text{NP-completo}$ y $\sigma \le_P \rho$, entonces $\rho$ también es $\text{NP-completo}$, pues dado $\tau \in \text{NP}$ tenemos:
$$\tau \le_P \sigma \le_P \rho$$
y es fácil ver que $\le_P$ es transitiva, así que $\tau \le_P \rho$.

Por ejemplo, Karp tomó un problema $\rho_1$ y probó que $\text{SAT} \le_P \rho_1$, y luego vio que $\rho_1 \le_P \rho_2$, y luego que $\rho_2 \le_P \rho_3$, etc., lo cual prueba que $\rho_1, \rho_2, \rho_3, \dots$ son todos $\text{NP-completos}$.

A la lista inicial de Karp se le han agregado miles de problemas de todo tipo, y pocas personas creen que pueda ser que todos ellos sean polinomiales, así que esta es otra razón por la que se cree que $\text{P} \ne \text{NP}$, aunque nadie lo ha podido probar.

- Muchos de esos problemas tienen que ver con problemas sobre grafos, otros sobre otras partes de la matemática, varios sobre áreas de programación, incluso problemas de biología computacional como algunos casos de *protein folding*.
- Algunos juegos, por ejemplo **Sudoku**, **Buscaminas**, **Tetris** y **Magic: The Gathering** son $\text{NP-completos}$ (hay que buscar la definición técnica de qué significa que esos juegos sean $\text{NP-completos}$, es decir, cuál es el problema de decisión asociado a cada uno de esos juegos).

Veamos algunos de los 21 problemas originales de Karp.

---

### 3SAT

> **Definición:**
> El problema **3SAT** es como $\text{CNF-SAT}$, excepto que se requiere además que cada disyunción sea disyunción de **exactamente tres literales**.

> **Teorema (Karp):**
> $\text{3SAT}$ es $\text{NP-completo}$.

#### Prueba y Construcción de $\tilde{B}$

La idea, como dije, es probar que:
$$\text{(CNF-)SAT} \le_P \text{3SAT}$$

Sea $B = D_1 \wedge \dots \wedge D_m$ una expresión booleana instancia de $\text{(CNF-)SAT}$, es decir, una expresión booleana en CNF con variables $x_1, \dots, x_n$, y cada $D_j$ una disyunción de literales.

Tenemos que construir polinomialmente una $\tilde{B}$ que sea instancia de $\text{3SAT}$ y tal que $B$ sea satisfacible si y sólo si $\tilde{B}$ lo es.

*Nota:* Lo de **polinomial** es clave, porque si no podríamos simplemente definir $\tilde{B}$ como $1$ si $B$ es satisfacible y $0$ si no; pero para *hacer* la construcción, deberíamos primero resolver si $B$ es o no satisfacible, y eso no se sabe cómo hacerlo en tiempo polinomial.

La idea de Karp es construir:
$$A(B) = \tilde{B} = E_1 \wedge \dots \wedge E_m$$
donde cada $E_j$ se construye a partir de cada $D_j$ y es tal que es conjunción de disyunciones de 3 literales.

- **Caso 1 ($D_j$ tiene exactamente 3 literales):** Se toma $E_j = D_j$.
- **Caso 2 ($D_j$ tiene menos de 3 literales):** Se agregan variables extras que básicamente no hacen nada más que "rellenar espacio" para completar los 3 literales. Para distinguir las variables nuevas de las originales $x_i$, usaremos las letras "$y$".
  - Si $D_j$ tiene **dos literales**, $D_j = l_{1,j} \vee l_{2,j}$, tomamos:
    $$E_j = (l_{1,j} \vee l_{2,j} \vee y_j) \wedge (l_{1,j} \vee l_{2,j} \vee \overline{y}_j)$$
    donde $y_j$ es una variable nueva.
  - Si $D_j$ tiene **un solo literal**, $D_j = l_j$, se toma:
    $$E_j = (l_j \vee y_{1,j} \vee y_{2,j}) \wedge (l_j \vee \overline{y}_{1,j} \vee y_{2,j}) \wedge (l_j \vee y_{1,j} \vee \overline{y}_{2,j}) \wedge (l_j \vee \overline{y}_{1,j} \vee \overline{y}_{2,j})$$
    con $y_{1,j}, y_{2,j}$ las variables nuevas.
- **Caso 3 ($D_j$ tiene más de 3 literales):** Aquí está la dificultad. Supongamos $D_j = l_{1,j} \vee \dots \vee l_{k,j}$ con $k \ge 4$. Definimos $E_j$ de la siguiente forma, introduciendo nuevas variables $y_{1,j}, \dots, y_{k-3,j}$:
  $$E_j = F_{0,j} \wedge F_{1,j} \wedge \dots \wedge F_{k-3,j}$$
  donde los $F_{i,j}$ son disyunciones de 3 literales, definidos por:
  $$F_{0,j} = l_{1,j} \vee l_{2,j} \vee y_{1,j}$$
  $$F_{i,j} = \overline{y}_{i,j} \vee y_{i+1,j} \vee l_{i+2,j} \quad \text{si } 1 \le i < k-3$$
  $$F_{k-3,j} = \overline{y}_{k-3,j} \vee l_{k-1,j} \vee l_{k,j}$$

*(Observar que si $k = 4$, entonces la condición $1 \le i < k-3$ nunca se cumple; es decir, para $k = 4$ sólo tenemos $F_{0,j}$ y $F_{1,j} = \overline{y}_{1,j} \vee l_{3,j} \vee l_{4,j}$.)*

La construcción $B \mapsto A(B) = \tilde{B}$ es claramente **polinomial**, de hecho **lineal**, pues sólo agregamos un número lineal de nuevas variables y nuevas disyunciones.

Tenemos que probar ahora que $\text{SAT}(B) = \text{3SAT}(\tilde{B})$, es decir, que $B$ es satisfacible si y sólo si $\tilde{B}$ lo es. Recalquemos que $\tilde{B}$ tiene las mismas variables de $B$ más otras variables extras, así que hay que ser cuidadoso. Hagamos cada implicación por separado empezando por $B\text{ satisfacible} \Rightarrow \tilde{B}\text{ satisfacible}$.

---

#### Implicación: $B\text{ satisfacible} \Rightarrow \tilde{B}\text{ satisfacible}$

Si $B$ es satisfacible, entonces existe un asignamiento de valores a las variables de $B$ (es decir, a $x_1, x_2, \dots, x_n$) que la vuelve verdadera.

Entre las variables de $\tilde{B}$ también están las $x_i$, así que les damos este mismo asignamiento a ellas. Pero $\tilde{B}$ tiene además varias variables extras "$y$" a las cuales tenemos que darle un valor. Estas variables extras aparecen asociadas a cada $D_j$ dependiendo de cuántos literales tenga, así que analicemos cada caso por separado.

- Como el asignamiento hace verdadera a $B$, entonces hace verdadero a todos los $D_j$, pues $B$ es conjunción de los $D_j$.
- Lo que queremos ver es que cada $E_j$ se puede volver verdadero con el asignamiento que vuelve verdadero a $D_j$, más valores adecuadamente elegidos para las variables extras que aparecen en $E_j$ pero no en $D_j$.
1. **Si $D_j$ tiene exactamente 3 literales:** No tiene asociada ninguna variable extra, así que no hay que hacer nada ($E_j = D_j$ es verdadero).

2. **Si $D_j$ tiene 1 o 2 literales:** Le podemos dar los valores que queramos a las variables extras "$y$": con cualquiera de ellos $E_j$ se volverá verdadero *(ejercicio)*.

3. **Si $D_j$ tiene 4 o más literales:** Como el asignamiento de valores a las $x$ lo vuelve verdadero y es una disyunción de literales, entonces al menos uno de sus literales debe haberse vuelto verdadero.
   Sea $r$ tal que $l_{r,j}$ es verdadero con el asignamiento de valores dado (si hay más de uno, tomo alguno).
   Demos valores a las $y$ que hagan que:

   - $y_{i,j}$ sea **verdadera** para $i \le r - 2$,
   - $y_{i,j}$ sea **falsa** para $i \ge r - 1$.

   Analicemos los distintos $F_{i,j}$ suponiendo primero que $3 \le r \le k - 2$:

   - En particular $1 \le r - 2$, y como estamos especificando que $y_{i,j}$ es verdadera para $i \le r - 2$, tenemos que $y_{1,j}$ es verdadera. Así que:
     $$F_{0,j} = l_{1,j} \vee l_{2,j} \vee y_{1,j} \text{ es verdadero.}$$
   - Para $1 \le i < k - 3$, como $F_{i,j} = \overline{y}_{i,j} \vee y_{i+1,j} \vee l_{i+2,j}$ tiene la variable $y_{i+1,j}$, entonces $F_{i,j}$ es verdadero mientras $i + 1 \le r - 2$, es decir, para $i \le r - 3$.
   - Por otro lado, como $F_{i,j}$ tiene el literal $\overline{y}_{i,j}$ y la variable $y_{i,j}$ es **falsa** si $i \ge r - 1$, con lo cual el literal $\overline{y}_{i,j}$ es verdadero en ese caso, tenemos que $F_{i,j}$ también es verdadero si $i \ge r - 1$.
   - Esto también vale para $i = k - 3$, pues $F_{k-3,j} = \overline{y}_{k-3,j} \vee l_{k-1,j} \vee l_{k,j}$ tiene el literal $\overline{y}_{k-3,j}$ que está evaluado a verdadero, pues $k - 3 \ge r - 1$ dado que estamos suponiendo que $r \le k - 2$.
   - Concluimos que $F_{i,j}$ es verdadero para $i \le r - 3$ y para $i \ge r - 1$, así que queda por ver el caso $i = r - 2$.
   - Pero:
     $$F_{r-2,j} = \overline{y}_{r-2,j} \vee y_{r-1,j} \vee l_{r,j}$$
     y $l_{r,j}$ es verdadero, así que $F_{r-2,j}$ es verdadero.

   Como todos los $F_{i,j}$ son verdaderos y $E_j = F_{0,j} \wedge F_{1,j} \wedge \dots \wedge F_{k-3,j}$, concluimos que $E_j$ es verdadero en el caso $3 \le r \le k - 2$. Quedan entonces los casos $r = 1, 2, k-1, k$ que dejamos como ejercicio.

Veamos ahora la vuelta, es decir, $\tilde{B}\text{ satisfacible} \Rightarrow B\text{ satisfacible}$.

---

#### Implicación: $\tilde{B}\text{ satisfacible} \Rightarrow B\text{ satisfacible}$

Supongamos que $\tilde{B}$ es satisfacible. Entonces hay un asignamiento de valores a las variables de $\tilde{B}$ que hace que $\tilde{B}$ sea verdadera.

Las variables de $\tilde{B}$ incluyen a las $x$ que son las variables de $B$, así que les asignamos a esas variables los valores que se les asignan para que $\tilde{B}$ sea verdadera.

Queremos ver que con ese asignamiento, $B$ es verdadera; así que supongamos que no (reducción al absurdo). Entonces algún $D_j$ no es verdadero, pues $B = D_1 \wedge \dots \wedge D_m$. Es fácil ver que no puede ser uno de los que tiene 3 o menos literales *(ejercicio)*.

Sea entonces $j$ tal que $D_j$ tiene 4 o más literales y $D_j$ no evalúa a verdadero con ese asignamiento. Esto significa que el asignamiento de valores a las variables vuelve a todos los $l_{r,j}$ ($r = 1, 2, \dots, k$) igual a $0$, pues $D_j$ es la disyunción de ellos.

Pero estamos suponiendo que $\tilde{B}$ evalúa a verdadero, con lo cual $E_j$ debe evaluar a verdadero. Como $E_j$ es la conjunción de los $F_{i,j}$, concluimos que todos los $F_{i,j}$ evalúan a verdadero.

Pero si evaluamos $F_{i,j}$ teniendo en cuenta que todos los $l_{r,j}$ evalúan a $0$, obtenemos:

1. Para $F_{0,j}$:
   $$F_{0,j} = l_{1,j} \vee l_{2,j} \vee y_{1,j} = 0 \vee 0 \vee y_{1,j} = y_{1,j}$$
2. Para $1 \le i < k - 3$:
   $$F_{i,j} = \overline{y}_{i,j} \vee y_{i+1,j} \vee l_{i+2,j} = \overline{y}_{i,j} \vee y_{i+1,j} \vee 0 = \overline{y}_{i,j} \vee y_{i+1,j} = (y_{i,j} \Rightarrow y_{i+1,j})$$
3. Para $F_{k-3,j}$:
   $$F_{k-3,j} = \overline{y}_{k-3,j} \vee l_{k-1,j} \vee l_{k,j} = \overline{y}_{k-3,j} \vee 0 \vee 0 = \overline{y}_{k-3,j}$$

En definitiva, como $y_{i,j} \Rightarrow y_{i+1,j}$ es verdad para $1 \le i < k - 3$ y la primera $y_{1,j} = F_{0,j}$ es verdadera, entonces todas las $y_{i,j}$ evalúan a verdadera. Esto es un absurdo, pues $\overline{y}_{k-3,j} = F_{k-3,j}$ también evalúa como verdadera. **Fin.**

---

### 3-color

> **Teorema (Karp):**
> $\text{3-color}$ es $\text{NP-completo}$.

#### Prueba y Construcción de $G$

Veremos que:
$$\text{3-SAT} \le_P \text{3-COLOR}$$

Para ello, dada una instancia $B$ de $\text{3-SAT}$, i.e., una expresión booleana en CNF con exactamente 3 literales en cada disyunción, crearemos polinomialmente una instancia $A(B) = G$ de $\text{3-COLOR}$, i.e., un grafo $G$ tal que $B$ sea satisfacible si y sólo si $\chi(G) \le 3$.

*Nota:* Lo de **polinomial** es clave, pues si no sería trivial: definiríamos $G$ como un triángulo si $B$ es satisfacible y como $K_4$ si no. Pero eso requiere primero *decidir* si $B$ es o no satisfacible, que es justo lo que no sabemos hacer en tiempo polinomial.

Supongamos que las variables de $B$ son $x_1, \dots, x_n$ y que $B = D_1 \wedge \dots \wedge D_m$, con las disyunciones:
$$D_j = l_{1,j} \vee l_{2,j} \vee l_{3,j}$$
donde los $l_{k,j}$ son literales. Construiremos el grafo $G$ dando sus vértices y sus lados.

##### Vértices de $G$

Los vértices son:

1. **$2n$ vértices** $v_l$, uno por cada literal $l$ (es decir, por cada variable $x_i$ hay dos vértices $v_{x_i}$ y $v_{\overline{x}_i}$).
2. **$6m$ vértices**:
   $$\{e_{k,j}\}_{k=1,2,3;\; j=1,\dots,m} \cup \{a_{k,j}\}_{k=1,2,3;\; j=1,\dots,m}$$
   Es decir, para cada $j = 1, 2, \dots, m$, seis vértices: $e_{1,j}, e_{2,j}, e_{3,j}, a_{1,j}, a_{2,j}, a_{3,j}$.
3. **Dos vértices especiales**, $s$ y $t$.

Observar que los vértices se construyen en tiempo polinomial, porque simplemente los listamos siguiendo los nombres de las variables y el número de las disyunciones, y en total son $2 + 2n + 6m$.

##### Lados de $G$

Los lados son tales que construyen dos estructuras disjuntas, más algunos lados extras que las unen. Una estructura es un **abanico de triángulos** todos con un vértice en común. La otra es una serie de **"garras" disjuntas**. Estas estructuras se unirán por medio del vértice $s$ y con lados directos entre los extremos de las garras y algunos extremos del abanico.

Formamos los lados de la siguiente manera:

1. **$3m$ lados** $a_{1,j}a_{2,j}$, $a_{1,j}a_{3,j}$, $a_{3,j}a_{2,j}$ ($j = 1, 2, \dots, m$). Es decir, para cada $j$ tenemos un triángulo con los vértices $a_{1,j}, a_{2,j}, a_{3,j}$.
2. **$3m$ lados** $e_{k,j}a_{k,j}$ ($k = 1, 2, 3;\; j = 1, 2, \dots, m$). Por lo tanto los $e$ son como "uñas" que salen de los $a$. Para cada $j$, los $a$ y los $e$ forman una especie de "garra".
3. **$2n$ lados** $tv_l$, uno por cada literal $l$.
4. **$n$ lados** $v_x v_{\overline{x}}$, uno por cada variable $x$. Es decir, para cada variable $x$ tenemos un triángulo con los vértices $t, v_x, v_{\overline{x}}$.
5. **El lado** $st$.
6. **$3m$ lados** $se_{k,j}$ ($k = 1, 2, 3;\; j = 1, 2, \dots, m$).
7. **$3m$ lados** $e_{k,j}v_{l_{k,j}}$ ($k = 1, 2, 3;\; j = 1, 2, \dots, m$).

Los hemos construido simplemente leyendo las variables y los literales de cada disyunción, y son $1 + 3n + 12m$ lados, así que la construcción de $G$ es **polinomial** (aunque el número fuese polinomial en $n, m$, si para decidir dónde va cada lado tuviera que hacer un cálculo no polinomial, la construcción no sería polinomial, pero acá está especificado en forma simple dónde va cada uno).

---

#### Ejemplo de la Construcción de $G$

Para que se entienda un poco más cómo es la construcción, damos un ejemplo. Supongamos que:
$$B = (x_1 \vee x_2 \vee \overline{x}_4) \wedge (\overline{x}_1 \vee x_3 \vee x_4) \wedge (\overline{x}_2 \vee \overline{x}_3 \vee \overline{x}_4)$$

Entonces tenemos $n = 4$ variables y $m = 3$ disyunciones, cada una, como corresponde, con 3 literales. Construimos las $m = 3$ garras y el abanico correspondiente a las $n = 4$ variables.

Primero, unimos $t$ con $s$:

![Unimos t con s](imagenes3-color/1.jpg)

Luego, unimos $s$ con todos los extremos de las garras:

![Unimos s con todos los extremos de las garras](imagenes3-color/2)

Ahora debemos dibujar todos los lados $e_{k,j}v_{l_{k,j}}$:

![Grafo base antes de dibujar los lados e_{k,j} v_{l_{k,j}}](imagenes3-color/3)

Veamos primero $D_1 = x_1 \vee x_2 \vee \overline{x}_4$:

![Lados correspondientes a D_1 = x_1 ∨ x_2 ∨ ¬x_4](imagenes3-color/4)

Luego agregamos los correspondientes a $D_2 = \overline{x}_1 \vee x_3 \vee x_4$:

![Lados correspondientes a D_2 = ¬x_1 ∨ x_3 ∨ x_4](imagenes3-color/5)

Finalmente, agregamos los correspondientes a $D_3 = \overline{x}_2 \vee \overline{x}_3 \vee \overline{x}_4$:

![Lados correspondientes a D_3 = ¬x_2 ∨ ¬x_3 ∨ ¬x_4](imagenes3-color/6)

---

#### Planteo General de la Equivalencia

Volviendo a la prueba general, como $G$ tiene triángulos, entonces $\chi(G) \ge 3$. Así que $\chi(G) \le 3$ si y sólo si $\chi(G) = 3$. Entonces lo que hay que probar es que:
$$B\text{ es satisfacible} \iff \chi(G) = 3$$

Vamos a necesitar distinguir entre las variables y los asignamientos de valores a las variables. Un asignamiento de valores, dado que las variables son booleanas, es darle valor $1$ o $0$ a cada variable. Por lo tanto, un asignamiento de valores es un vector de bits en $\{0, 1\}^n$, así que lo denotaremos por $\vec{b}$.

- $x(\vec{b})$ es el valor que asume la variable $x$ en ese asignamiento. Por ejemplo, si $n = 4$, $x_2(1, 0, 1, 1) = 0$, pero $x_4(1, 0, 1, 1) = 1$.
- Similarmente, denotaremos por $l(\vec{b})$ el valor que asume el literal $l$. Así por ejemplo:
  $$\overline{x}_3(1, 0, 1, 1) = 1 - x_3(1, 0, 1, 1) = 1 - 1 = 0$$
- $D_j(\vec{b})$ es el valor que asume toda la disyunción y $B(\vec{b})$ el valor que asume toda la expresión booleana.

Veamos primero la implicación $B\text{ satisfacible} \Rightarrow \chi(G) = 3$.

---

#### Implicación: $B\text{ satisfacible} \Rightarrow \chi(G) = 3$

Esta es fácil pero engorrosa: debemos dar un coloreo propio con 3 colores de $G$, así que debemos colorear todos los vértices de $G$, uno por uno.

Tenemos que usar que hay un asignamiento de valores a las variables de $B$ que la vuelve verdadera. Es decir, existe un $\vec{b} \in \{0, 1\}^n$ tal que $B(\vec{b}) = 1$.

> **Importante:** Por algún motivo, posiblemente por memorizar sin entender, muchos en el final hacen todo el coloreo sin usar nunca que existe un $\vec{b} \in \{0, 1\}^n$ tal que $B(\vec{b}) = 1$. Una prueba de ese tipo, aunque ocupe muchas líneas, está mal y no suma puntos.

Usaremos los colores $\{0, 1, 2\}$. Al ir coloreando los vértices, iremos chequeando que el coloreo sea propio; es decir, chequearemos que en cada lado donde los dos vértices ya hayan sido coloreados, los extremos tengan colores distintos. Al chequearlo, diremos que el lado **"no crea problemas"**.

1. **Vértices $v_l$:** Coloreamos los vértices $v_l$ por medio de:
   $$c(v_l) = l(\vec{b})$$
   Ya tenemos coloreados los vértices $v_l$, y $v_x v_{\overline{x}}$ forman lado, así que tenemos que chequearlos. Pero:
   $$c(v_{\overline{x}}) = \overline{x}(\vec{b}) = 1 - x(\vec{b}) \ne x(\vec{b}) = c(v_x)$$
   así que $v_x v_{\overline{x}}$ no crea problemas.

2. **Vértices $s$ y $t$:** Coloreamos ahora:
   $$c(s) = 1 \quad \text{y} \quad c(t) = 2$$

   - Como $c(s) \ne c(t)$, entonces $st$ no crea problemas.
   - Como $c(t) = 2$ y $c(v_l) \in \{0, 1\}$, entonces $tv_l$ no crea problemas.

3. **Las garras (vértices $a$ y $e$):** Ahora debemos colorear las garras, es decir, los $e$ y $a$. Acá tenemos que usar que $B(\vec{b}) = 1$ (hasta ahora no lo hicimos).
   Como $B(\vec{b}) = 1$ y $B = D_1 \wedge \dots \wedge D_m$, entonces $D_j(\vec{b}) = 1$ para todo $j$. Como $D_j = l_{1,j} \vee l_{2,j} \vee l_{3,j}$, entonces para todo $j$ existe al menos un $k_j$ tal que:
   $$l_{k_j, j}(\vec{b}) = 1 \qquad (\ddagger)$$
   Si hay más de un tal $k_j$, elegimos uno solo, por ejemplo el primero.

   - **Coloreo de los $a_{r,j}$:** Para cada $j$:
     $$c(a_{k_j, j}) = 2$$
     Para los $a_{r,j}$ con $r \ne k_j$, que son los dos que quedan, coloreamos uno de ellos con $1$ y el otro con $0$. Esto significa que el triángulo formado por los $a_{k,j}$ tiene los tres vértices de distinto color, por lo tanto no crea problemas.

   - **Coloreo de los $e_{r,j}$:** Quedan los $e$, que están unidos con $s$, algunos $v_l$ y los $a$. Coloreamos, para cada $j$:
     $$c(e_{r,j}) = 2 \quad \text{para los dos } r \ne k_j$$
     $$c(e_{k_j, j}) = 0$$

     - Como para $r \ne k_j$ tenemos $c(e_{r,j}) = 2$ y $c(a_{r,j}) \in \{0, 1\}$, entonces $e_{r,j}a_{r,j}$ no crea problemas para esos $r$.
     - Como $c(e_{k_j, j}) = 0$ y $c(a_{k_j, j}) = 2$, entonces $e_{k_j, j}a_{k_j, j}$ no crea problemas.
       Por lo tanto, las "garras" están coloreadas de forma tal de no tener problemas internos.

4. **Lados que conectan las garras con el resto del grafo:**

   - Primero, veamos $s$, que está conectado con todos los $e$: el lado $se_{i,j}$ no crea problemas pues $c(s) = 1$ y $c(e_{i,j}) \in \{2, 0\}$.
   - Sólo nos queda ver los lados $e_{r,j}v_{l_{r,j}}$:
     - El caso $r \ne k_j$ es fácil: tenemos $c(e_{r,j}) = 2$ y $c(v_{l_{r,j}}) \in \{0, 1\}$, así que $e_{r,j}v_{l_{r,j}}$ no crea problemas para esos $r$.
     - Queda el caso $r = k_j$. Tenemos $c(v_{l_{k_j, j}}) = l_{k_j, j}(\vec{b}) = 1$ por $(\ddagger)$. Por lo tanto, como $c(e_{k_j, j}) = 0$ y $c(v_{l_{k_j, j}}) = 1$, entonces $e_{k_j, j}v_{l_{k_j, j}}$ no crea problemas.

Hemos terminado de colorear todos los vértices con 3 colores y chequeado que el coloreo es propio. Por lo tanto, hemos completado la implicación $B\text{ satisfacible} \Rightarrow \chi(G) = 3$. Veamos la vuelta.

---

#### Implicación: $\chi(G) = 3 \Rightarrow B\text{ satisfacible}$

Suponemos entonces que existe un coloreo propio $c$ de $G$ con tres colores. A partir de $c$ debemos definir un $\vec{b} \in \{0, 1\}^n$ tal que $B(\vec{b}) = 1$.

*Otra vez: si nunca lo definen, o no usan el coloreo $c$, la prueba de esta parte no vale nada.*

Definimos $\vec{b}$ usando el coloreo $c$ de la siguiente forma, con la notación de corchetes de Iverson $[\cdot]$ que vimos en la parte de flujos:
$$b_i = [c(v_{x_i}) = c(s)]$$
Es decir, $b_i = 1$ si $c(v_{x_i}) = c(s)$, y $b_i = 0$ si $c(v_{x_i}) \ne c(s)$.

**Lema auxiliar:** Sea $l$ un literal cualquiera tal que $c(v_l) = c(s)$. Entonces $l(\vec{b}) = 1$.

- *Si $l$ es una variable:* $\exists i$ con $l = x_i$. Entonces decir $c(v_l) = c(s)$ es lo mismo que decir $c(v_{x_i}) = c(s)$. Por la definición de $\vec{b}$, esto implica que $b_i = 1$, con lo que $l(\vec{b}) = x_i(\vec{b}) = b_i = 1$.
- *Si $l$ es negación de una variable:* $\exists i$ con $l = \overline{x}_i$.
  1. Entonces decir $c(v_l) = c(s)$ es lo mismo que $c(v_{\overline{x}_i}) = c(s)$.
  2. Como $v_{x_i}v_{\overline{x}_i} \in E$, entonces $c(v_{x_i}) \ne c(v_{\overline{x}_i})$.
  3. Juntando [1] y [2] concluimos que $c(v_{x_i}) \ne c(s)$.
  4. El punto [3] implica que $b_i = 0$.
  5. Entonces $l(\vec{b}) = \overline{x}_i(\vec{b}) = 1 - x_i(\vec{b}) = 1 - b_i = 1 - 0 = 1$.

En cualquiera de los casos hemos probado que:
$$c(v_l) = c(s) \Rightarrow l(\vec{b}) = 1$$

Ahora, sea $j \in \{1, 2, \dots, m\}$. Como los $a_{k,j}$ forman un triángulo y $c$ colorea $G$ con tres colores, entonces los tres colores deben estar representados en ese triángulo. En particular, existe un $q$ tal que:
$$c(a_{q,j}) = c(t)$$

Analicemos el color posible del $e_{q,j}$ asociado a $a_{q,j}$:

1. $e_{q,j}a_{q,j} \in E \Rightarrow c(e_{q,j}) \ne c(a_{q,j}) = c(t)$.
2. $e_{q,j}s \in E \Rightarrow c(e_{q,j}) \ne c(s)$.

Por lo tanto, $e_{q,j}$ debe tener el **"tercer" color**, es decir, el color que no es el color de $s$ ni el color de $t$ (como $st \in E$, necesariamente $c(s) \ne c(t)$, así que efectivamente sólo queda un color libre para $e_{q,j}$).

Ahora analicemos el vértice $v_{l_{q,j}}$:

1. $v_{l_{q,j}}e_{q,j} \in E \Rightarrow c(v_{l_{q,j}}) \ne c(e_{q,j})$.
2. $v_{l_{q,j}}t \in E \Rightarrow c(v_{l_{q,j}}) \ne c(t)$.

Como $e_{q,j}$ tiene el tercer color, los dos puntos anteriores implican que $v_{l_{q,j}}$ no puede tener ni el tercer color ni el color de $t$. Pero si $v_{l_{q,j}}$ no tiene ni el color de $t$ ni el tercer color, sólo le queda tener el color de $s$:
$$c(v_{l_{q,j}}) = c(s)$$
pues sólo hay 3 colores disponibles.

Probamos antes que eso implica que $l_{q,j}(\vec{b}) = 1$. Como $D_j = l_{1,j} \vee l_{2,j} \vee l_{3,j}$, entonces $l_{q,j}(\vec{b}) = 1$ implica que $D_j(\vec{b}) = 1$.

El $j$ era cualquiera en $\{1, 2, \dots, m\}$, es decir, hemos probado que $D_j(\vec{b}) = 1$ para todo $j$. Como $B = D_1 \wedge \dots \wedge D_m$, lo anterior implica que $B(\vec{b}) = 1$, así que $B$ es satisfacible y hemos concluido la prueba.
