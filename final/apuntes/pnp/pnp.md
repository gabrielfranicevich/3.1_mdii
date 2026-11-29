---
fontsize: 11pt
geometry: margin=2cm
linestretch: 1.1
header-includes:
  - \usepackage{graphicx}
---

# P vs NP

## 1. Problemas de decisión

Un **problema de decisión** es un problema cuyas únicas respuestas posibles son "SÍ" o "NO". Algunos de estos problemas tienen "nombre" por ser usados frecuentemente como ejemplo:

* **PRIMO:** Dado un número natural $n$, ¿es $n$ primo?
* **INVERTIBILIDAD:** Dada una matriz $A$ cuadrada (es decir, $n \times n$ para algún $n$), ¿es $A$ invertible?
* **CONECTITUD:** Dado un grafo $G$, ¿es $G$ conexo?
* $v$**-FLUJO:** Dado un *network* $N$ y vértices $s, t$, ¿existe un flujo de $s$ a $t$ con valor $v$?
* $k$**-COLOR:** Dado un grafo $G$, ¿existe un coloreo propio con $k$ colores de $G$?
* $k$**-CLIQUE:** Dado un grafo $G$, ¿existe un subgrafo completo de $G$ con $k$ vértices? (la "clique").

En el caso de $v$-FLUJO, $k$-COLOR y $k$-CLIQUE lo que tenemos es una *familia* de problemas: un problema para cada $k$, o cada $v$.

En general, los problemas de decisión serán de la forma:

> *"Dado* $x \in I$*,  
> ¿tiene* $x$ *la propiedad* $Q$*?"*  
> Los elementos del conjunto $I$ se llaman **instancias** del problema:

* En el caso de PRIMO, una instancia es un número.
* En el caso de INVERTIBILIDAD, una instancia es una matriz.
* En el caso de $k$-COLOR, una instancia es un grafo.

Los problemas de decisión son todos casos particulares de:

> "*Dados conjuntos* $I, S$ *con* $S \subseteq I$*, y dado* $x \in I$,  
> *¿está* $x \in S$*?"*  
> El problema es que, en general, el conjunto $S$ no está "dado" explícitamente, si no, en términos de una propiedad que puede ser difícil de verificar.
> En general se tendrá un algoritmo para, dado $x \in I$, poder verificar si $x \in S$ o no de alguna forma. Y los problemas de decisión se clasifican, como los problemas de cálculo de alguna cantidad, de acuerdo con su complejidad.

---

## 2. La clase P

La clase más obvia es la clase **P** de "polinomial".

> **Definición:** La clase **P** es la clase de problemas de decisión tal que existe un algoritmo que lo resuelve que es polinomial en el tamaño de sus instancias.

**Ejemplos de problemas en P:**

* **INVERSIBILIDAD** está en **P**.
* Dado que BFS y DFS son polinomiales y cualquiera de ellos resuelve **CONECTITUD**, entonces CONECTITUD está en **P**.
* $v$**-FLUJO** está en **P**, por ejemplo usando Edmonds-Karp.
* Dado que **2-COLOR** es el problema de determinar si un grafo es bipartito o no, y como hemos dado un algoritmo polinomial que hace eso, vemos que 2-COLOR está en **P**.

### Sutilezas sobre el tamaño de las instancias

Def. el tamaño de una instancia es la **cantidad de bits necesarios para representar la instancia**, o algo que esté relacionado con eso:

* En un grafo, el número de vértices y el número de lados (juntos) da una idea del tamaño de la instancia, así que "polinomial" es polinomial en $n, m$.
* En una matriz, el número de filas y columnas es el "tamaño".
* Pero en las instancias de **PRIMO**, es decir, un número $n$, ¿cuál es el "tamaño"?
  * Se puede estar tentado de decir que el tamaño de $n$ es $n$,  
  y en ese caso PRIMO sería claramente polinomial,  
  pues el algoritmo de mirar todos los números menores a ver si alguno divide a $n$ es $O(n)$.  
  Pero eso estaría mal salvo que se "guardara" el número $n$ usando $n$ bits.  
  Sabemos que no es así:
    * un número $n$ se representa usando $l = \lg(n)$ bits (donde $\lg$ es el logaritmo en base 2).  
      Así que un algoritmo $O(n)$ es un algoritmo $O(2^l)$, exponencial en el tamaño $l$ con el cual estamos representando a $n$.  
      Por ejemplo, cuando pasamos de números de 30 bits a números de 90 bits, no tenemos que chequear el triple de números:  
      tenemos que chequear $2^{60} \simeq 10^{18} =$ un trillón *de veces* más números.  
      Así que el algoritmo *naive* para PRIMO no es polinomial (luego hablaremos más de este problema).

#### La sutileza en $k$-CLIQUE vs CLIQUE

\mbox{}

Hay otra sutileza con el concepto de polinomial en el tamaño de la entrada, y $k$**-CLIQUE** nos permite explorarla.

Para $k$-CLIQUE podemos buscar todos los subconjuntos de $k$ vértices de $G$ y comprobar si hay lados entre todos ellos.  
Si alguno da que sí, respondemos SÍ; de lo contrario, NO.  
La comprobación para cada uno es $O(k^2)$, y la cantidad de subconjuntos de $k$ vértices de $G$ es $\binom{n}{k}$, que es un polinomio de grado $\min\{k, n-k\}$ en $n$.  
Así que $k$-CLIQUE es polinomial para todo $k$.

Observar que el algoritmo anterior es $O(n^{\min\{k, n-k\}})$, así que si bien $k$-CLIQUE es polinomial para todo $k$, el algoritmo no es muy útil cuando $k$ es grande. Por ejemplo, $10000$-CLIQUE es $O(n^{10000})$ si $n > 20000$, lo cual hace imposible resolverlo para esos $n$.  
Así que no siempre "estar en P" significa que exista un algoritmo "bueno" que lo resuelva.  
Pero desde el punto de vista de teoría de complejidad, $k\text{-CLIQUE} \in \text{P} \ \forall k$. (Esto muestra una vez más que es un error asumir que para demostrar $\chi(G) < k$ basta con probar que no hay ningún subgrafo completo con $k$ vértices, ya que $k\text{-CLIQUE} \in \text{P} \ \forall k$, pero no se sabe ni siquiera si $3\text{-COLOR} \in \text{P}$ o no).

\newpage

Hay un problema similar a $k$-CLIQUE llamado **CLIQUE** (sin la $k$):  

> *"Dado un grafo* $G$ *y un número* $k$*, ¿existe un subgrafo completo de* $G$ *con* $k$ *vértices?"*.  

En CLIQUE, $k$ **es parte de la instancia**. Mientras que $2$-CLIQUE, $3$-CLIQUE, $4$-CLIQUE tienen números fijos independientes de $n$, en CLIQUE el $k$ podría depender de $n$. Podríamos tomar una instancia donde $k = \frac{n}{2}$, y si quisiéramos usar el algoritmo anterior deberíamos revisar todos los $\binom{n}{n/2}$ subconjuntos, lo cual no es polinomial en $n$.  
Más aún, no se conoce ningún algoritmo polinomial que resuelva CLIQUE, se sospecha que no existe ninguno.

## 3. La clase NP

### Introducción

Las siglas son engañosas porque inducen a mucha gente a creer que NP significa "No Polinomial" y esto no es correcto.  
De hecho, lejos de ser clases disjuntas, tenemos que $\text{P} \subseteq \text{NP}$. La "N" es de "No determinístico" y **NP** significa **No determinístico polinomial**.  
Un **algoritmo no determinístico** es un algoritmo que en algunos lados toma decisiones no determinísticas (formalmente se define con máquinas de Turing no determinísticas).

¿Qué querría decir que un algoritmo no determinístico sea polinomial?  
Simplemente que para todo conjunto particular de decisiones no determinísticas que el algoritmo haga, el tiempo total para esa elección sea polinomial en el tamaño de las entradas.  
Si la cantidad de opciones no determinísticas es finita, podemos transformarlo en determinístico recorriendo todas las opciones; pero si la cantidad de elecciones no es polinomial, el algoritmo determinístico asociado no será polinomial, mientras que el no determinístico quizás sí lo sea.

#### ¿Qué significa "resolver" en el caso no determinístico?

\mbox{}

En el caso determinístico, para una instancia $x$, la respuesta será siempre la misma.  
En el caso no determinístico, como puede haber distintas elecciones, la respuesta podría variar.  
Por ejemplo, si corremos un algorítmo greedy para intentar resolver 3-COLOR y decimos "SÍ" si coloreamos el grafo con $\le 3$ colores y "NO" si no, tendremos distintas respuestas si el grafo es 3-coloreable.  
Una respuesta "NO" no garantiza que el grafo no sea 3-coloreable, mientras que un "SÍ" sí garantiza que se colorea con 3 colores. Así que la respuesta "NO" en realidad debería ser **"NO SÉ"**.

Decir que un algoritmo no determinístico **resuelve un problema de decisión para el "SÍ"** es decir que:

1. Sus únicas respuestas posibles son "SÍ" o "NO SÉ".
2. Si la respuesta que da el algoritmo con una instancia $x$ es "SÍ", entonces la respuesta del problema de decisión con instancia $x$ es "SÍ".
3. Si la respuesta del algoritmo es "NO SÉ", no podemos concluir nada.
4. Si la respuesta del problema a la instancia $x$ es "SÍ", entonces existe alguna opción de las elecciones no determinísticas que hacen que la respuesta del algoritmo sea "SÍ".

*(De manera similar se define resolver para el "NO", intercambiando "SÍ" por "NO").*

### Definición y ejemplos de NP y co-NP

> **Definición:** La clase **NP** es la clase de problemas de decisión $\rho$ que pueden ser "resueltos" por algún algoritmo polinomial no determinístico para todas las instancias $x$ de $\rho$ cuya respuesta sea "SÍ".
>
> La clase **co-NP** tiene la misma definición reemplazando "SÍ" por "NO".

Es obvio que $\text{P} \subseteq \text{NP} \cap \text{co-NP}$, pues todo algoritmo determinístico se puede mirar como un algoritmo no determinístico.

* **3-COLOR:** Está en **NP** (elegimos no determinísticamente un coloreo con 3 colores y verificamos polinomialmente si es propio). Nadie sabe si está en P o si está en co-NP.

* **CLIQUE:** Está en **NP** (elegimos no determinísticamente un subconjunto de $k$ vértices y verificamos en $O(k^2)$ si es completo). Tampoco nadie sabe si está en P o en co-NP.

* **PRIMO:** Es fácil ver que $\text{PRIMO} \in \text{co-NP}$: dado $n$, elegimos no determinísticamente un par $1 < a, b < n$ y chequeamos en tiempo polinomial si $n = ab$; si es así, respondemos "NO".
  * En 1975 se probó mediante un algoritmo no obvio que $\text{PRIMO} \in \text{NP}$,  
    por lo tanto $\text{PRIMO} \in \text{NP} \cap \text{co-NP}$.
  * En 2002, se probó que $\text{PRIMO} \in \text{P}$  
  Se desarrolló el **test de primalidad de AKS**, que originalmente tenía complejidad $\tilde{O}(l^{12})$ y luego se redujo a $\tilde{O}(l^6)$, donde $l = \lg(n)$.  
  En la práctica no se usa porque existen métodos probabilísticos mucho más rápidos (y un algoritmo determinístico $O(l^4)$ de los 70s cuya correctitud depende de la hipótesis generalizada de Riemann).

* **FACTORIZACIÓN:** *"Dado* $n$ *y* $k \le n$*, ¿existe* $a$ *con* $1 < a < k$ *y* $a \mid n$*?"*.

  * Claramente está en **NP**: elegimos no determinísticamente un número menor que $k$ y verificamos polinomialmente si divide a $n$.
  * Como PRIMO está en P, también está en **co-NP**:  
  elegimos no determinísticamente $a_1, \dots, a_r \ge k$, verificamos que $n = a_1 \dots a_r$ y verificamos con AKS que cada $a_i$ sea primo. Si todo se cumple, respondemos "NO" (por unicidad de la factorización prima).
  * Entonces $\text{FACTORIZACIÓN} \in \text{NP} \cap \text{co-NP}$. Nadie sabe si está en P. Si lo estuviera con un algoritmo razonable, caería gran parte de la seguridad de internet (transacciones bancarias, contraseñas, etc.).  
  De hecho, ya existe un algoritmo polinomial para FACTORIZACIÓN, el **algoritmo de Shor**, pero corre en computadoras cuánticas (que aún no son lo suficientemente grandes; el número más grande factorizado hasta hace poco era 21).  
  Por precaución, existe una competencia internacional para crear criptografía "inmune" a Shor.

* **ISOMORFISMO DE GRAFOS:**  
  *"Dados grafos* $G$ *y* $H$*, ¿son isomorfos entre sí?"*. Se sabe que está en $\text{NP} \cap \text{co-NP}$, pero no se sabe si está en P.

\newpage

#### Las grandes preguntas abiertas

1. ¿Es $\text{P} = \text{NP} \cap \text{co-NP}$? Nadie sabe.

2. ¿Es $\text{NP} = \text{co-NP}$? Nadie sabe.

3. ¿Es $\text{P} = \text{NP}$? Nadie sabe.  
  Una respuesta positiva implicaría las dos anteriores, significaría que todo problema verificable polinomialmente puede resolverse polinomialmente.

### Certificados

En muchos problemas de decisión tenemos **certificados**: algo que, sin importar cómo lo conseguimos, nos "certifica" una de las respuestas posibles.

* En **INVERTIBILIDAD**, un certificado para el "SÍ" es una matriz $B$ tal que $AB = I$ (se verifica en tiempo polinomial). Un certificado para el "NO" sería un vector columna $X \neq 0$ tal que $AX = 0$.

Para que algo sea un certificado para el "SÍ", debe ocurrir que si la verificación dice que es correcto, entonces la respuesta es "SÍ", y si la respuesta es "SÍ", debe existir un certificado (similar para "NO").

De esto queda claro que **NP es la clase de problemas cuyas instancias de "SÍ" pueden verificarse polinomialmente** (y **co-NP** lo mismo con el "NO"):

* Si un problema está en NP, el certificado es la secuencia concreta de elecciones no determinísticas.
* Si es verificable polinomialmente, un algoritmo no determinístico puede elegir un certificado al azar y verificarlo.

Si $\text{P} = \text{NP}$, como verificar una *password* es polinomial, habría un algoritmo polinomial que encuentra *passwords*.  
Para probar $\text{P} \neq \text{NP}$ habría que dar un problema en NP y probar que no existe ningún algoritmo polinomial que lo resuelva.

\newpage

## 1. NP-completitud

### Reducción Polinomial

La idea básica es definir "Reducción Polinomial" de forma tal que si reducimos polinomialmente un problema de decisión $\tau$ a un problema de decisión $\rho$, entonces si podemos resolver $\rho$, podemos resolver $\tau$ con solo un esfuerzo extra polinomial. Así, $\tau$ es "más fácil" de resolver que $\rho$.

Existen dos nociones principales:

1. **Reducción polinomial de Cook** (o de Cook-Turing): Dado un oráculo que resuelve instancias de $\rho$ en tiempo $O(1)$, podemos construir un programa que tome una instancia de $\tau$ y, haciendo una cantidad polinomial de llamadas al oráculo de $\rho$, pudiendo manipular los resultados, resuelva $\tau$ en tiempo polinomial.

2. **Reducción polinomial de Karp:** Restringe mucho más lo que se puede hacer: solo permite **una** llamada al oráculo y hay que usar directamente el resultado.

**¿Por qué usamos la de Karp?**

* Si un problema se reduce a otro mediante Karp, también se reduce mediante Cook  
  (al revés no se sabe; si fuera cierto implicaría $\text{NP} = \text{co-NP}$).
* Bajo Cook, los conjuntos NP-hard y co-NP-hard son iguales, mientras que bajo Karp son distintos.
* La reducción de Karp es más "granular", permite diferenciar más clases de complejidad y es el estándar en la literatura.

> **Definición (Reducción Polinomial de Karp):** Dados dos problemas de decisión $\rho$ y $\tau$, se dice que $\tau$ es **reducible polinomialmente a** $\rho$ ($\tau \le_P \rho$) si existe un algoritmo $A$ polinomial que, dadas instancias $x$ de $\tau$, produce instancias $A(x)$ de $\rho$, de forma tal que para toda instancia $x$ de $\tau$ se cumple que $\tau(x) = \rho(A(x))$.

#### Estructura de una demostración de reducción de Karp

\mbox{}

Como las respuestas posibles son solo SÍ o NO, para probar $\tau \le_P \rho$ siempre se deben seguir tres pasos:

1. Dar el algoritmo $A$ y mostrar que es polinomial.
2. Probar que $\tau(x) = \text{"SÍ"} \implies \rho(A(x)) = \text{"SÍ"}$.
3. Probar que $\rho(A(x)) = \text{"SÍ"} \implies \tau(x) = \text{"SÍ"}$  
  (o su contrarrecíproco: $\tau(x) = \text{"NO"} \implies \rho(A(x)) = \text{"NO"}$).

*Advertencia:* Es un error lógico grave intentar probar \[2\] sin definir antes el algoritmo $A$, o intentar probar \[3\] asumiendo en el medio que $\tau(x) = \text{"SÍ"}$.

### Problemas NP-hard y NP-completos

> **Definición:**
>
> 1. Un problema de decisión $\rho$ se dice **NP-hard** si $\tau \in \text{NP}$ implica $\tau \le_P \rho$.
> 2. $\rho$ se dice **NP-completo** si es NP-hard y además está en **NP**.

Los problemas NP-completos son los problemas "más difíciles" dentro de NP, y todos son igualmente difíciles entre sí. Se conocen miles de problemas NP-completos.

**Consecuencias clave:**

* Para probar $\text{P} = \text{NP}$ no hace falta dar un algoritmo polinomial para *cada* problema de NP: basta con darlo para **uno cualquiera** de los problemas NP-completos (pues cualquier $\tau \in \text{NP}$ se reduce polinomialmente a él).

* Para probar $\text{P} \neq \text{NP}$, lo lógico es buscar un problema dentro de la lista de NP-completos y demostrar que no está en P.

### Teorema de Cook

> **Teorema (de Cook, 1971):** **(CNF-)SAT es NP-completo.**

Cook lo probó usando su reducción y luego Karp probó que también valía para la suya. El matemático ruso Leonid Levin probó independientemente un teorema similar, por lo que a veces se llama **Teorema de Cook-Levin**.

#### SAT (Satisfacibilidad Booleana)

\mbox{}

**Definiciones:**

* Una **variable booleana** solo toma los valores $1$ (*True*) o $0$ (*False*).
* Una **expresión booleana** es una función en variables booleanas.
* Dadas variables $x_1, \dots, x_n$, un **literal** es una variable $x_i$ o su negación $\overline{x}_i$.
* La **disyunción** de expresiones es $B_1 \lor \dots \lor B_k$; la **conjunción** es $B_1 \land \dots \land B_m$.
* Una expresión booleana está en **Forma Conjuntiva Normal (CNF)** si es una conjunción de disyunciones de literales. Por ejemplo:
  * $(x_1 \lor \overline{x}_2) \land (\overline{x}_1 \lor x_3 \lor x_4) \land (x_2 \lor \overline{x}_3) \land (\overline{x}_1 \lor \overline{x}_2 \lor \overline{x}_4)$
  * También existen la forma disyuntiva normal DNF y la forma algebraica normal ANF, pero aquí nos interesa la CNF

> **Definición (SAT):** Dada una expresión booleana $B$, ¿existe un asignamiento de valores a las variables de $B$ que la vuelvan verdadera?

Por ejemplo, para la expresión $B$ anterior, asignar $x_i = 1$ para todo $i \neq 2$ y $x_2 = 0$ da $B(1,0,1,1) = 1$, así que la respuesta es SÍ. Si $B$ está en DNF o ANF es muy fácil resolver SAT, pero en **CNF** nadie sabe cómo hacerlo en tiempo polinomial.

El problema **CNF-SAT** es SAT restringido a expresiones en CNF (de ahora en más, **SAT** significará CNF-SAT).  
Claramente está en **NP**: elegimos no determinísticamente una asignación de valores a las variables y verificamos polinomialmente si satisface a $B$.

\newpage

## 2. Teoremas de Karp

Karp probó que otros 21 problemas clásicos eran NP-completos usando la **transitividad** de la reducción polinomial ($\le_P$): si $\sigma$ es NP-completo y $\sigma \le_P \rho$ (con $\rho \in \text{NP}$), entonces para todo $\tau \in \text{NP}$ tenemos $\tau \le_P \sigma \le_P \rho$, por lo que $\rho$ también es NP-completo.

Hoy en día se conocen miles de problemas NP-completos en teoría de grafos, programación, biología computacional (*protein folding*), e incluso versiones generalizadas de juegos como Sudoku, Buscaminas, Tetris y *Magic: The Gathering*.

### Teorema 1: 3SAT es NP-completo

> **Definición:** El problema **3SAT** es como CNF-SAT, excepto que se requiere además que cada disyunción (cláusula) sea disyunción de **exactamente tres literales**.
>
> **Teorema (Karp):** **3SAT es NP-completo.**

#### Demostración

Claramente $3\text{SAT} \in \text{NP}$ (es un caso particular de SAT).  

Para probar que es NP-hard, probaremos que $\text{SAT} \le_P 3\text{SAT}$.

**1. Construcción polinomial del algoritmo** $A$**:**

Sea $B = D_1 \land \dots \land D_m$ una instancia de CNF-SAT con variables $x_1, \dots, x_n$, donde cada $D_j$ es una disyunción de literales. Construiremos polinomialmente una expresión $\tilde{B} = E_1 \land \dots \land E_m$ en 3-CNF introduciendo nuevas variables auxiliares que llamaremos $y$.

Analizamos cada cláusula $D_j$ según su cantidad de literales:

* **Caso 3 literales:** Si $D_j$ ya tiene exactamente 3 literales, tomamos $E_j = D_j$.
* **Caso 2 literales:** Si $D_j = l_{1,j} \lor l_{2,j}$, agregamos una variable nueva $y_j$ y definimos:
  $$
  E_j = (l_{1,j} \lor l_{2,j} \lor y_j) \land (l_{1,j} \lor l_{2,j} \lor \overline{y}_j)
  $$
* **Caso 1 literal:** Si $D_j = l_j$, agregamos dos variables nuevas $y_{1,j}, y_{2,j}$ y definimos:
  $$
  E_j = (l_j \lor y_{1,j} \lor y_{2,j}) \land (l_j \lor \overline{y}_{1,j} \lor y_{2,j}) \land (l_j \lor y_{1,j} \lor \overline{y}_{2,j}) \land (l_j \lor \overline{y}_{1,j} \lor \overline{y}_{2,j})
  $$
* **Caso** $k \ge 4$ **literales:** Si $D_j = l_{1,j} \lor \dots \lor l_{k,j}$ con $k \ge 4$, introducimos $k-3$ variables nuevas $y_{1,j}, \dots, y_{k-3,j}$ y definimos:
  $$
  E_j = F_{0,j} \land F_{1,j} \land \dots \land F_{k-3,j}
  $$
  donde:
  * $F_{0,j} = l_{1,j} \lor l_{2,j} \lor y_{1,j}$
  * $F_{i,j} = \overline{y}_{i,j} \lor y_{i+1,j} \lor l_{i+2,j} \quad \text{para } 1 \le i < k-3$
  * $F_{k-3,j} = \overline{y}_{k-3,j} \lor l_{k-1,j} \lor l_{k,j}$  
    *(Nota: Si* $k=4$*, no hay términos intermedios* $F_{i,j}$*, solo* $F_{0,j}$ *y* $F_{1,j} = \overline{y}_{1,j} \lor l_{3,j} \lor l_{4,j}$*).*

La construcción $B \mapsto A(B) = \tilde{B}$ es claramente polinomial (de hecho, lineal), pues solo agregamos un número lineal de nuevas variables y cláusulas de tamaño 3.

\newpage

**2. Prueba de que** $B \text{ satisfacible} \implies \tilde{B} \text{ satisfacible}$**:**

Si $B$ es satisfacible, existe una asignación de valores a $x_1, \dots, x_n$ que vuelve verdadera a $B$ (y por ende a cada $D_j$). Damos esa misma asignación a las variables $x_i$ en $\tilde{B}$ y elegimos valores para las variables nuevas $y$ en cada $E_j$:

* Si $D_j$ tiene 3 literales, $E_j = D_j$ ya es verdadero.
* Si $D_j$ tiene 1 o 2 literales, como el literal o disyunción original ya es verdadero, $E_j$ será verdadero sin importar qué valores les demos a las variables $y$.
* Si $D_j$ tiene $k \ge 4$ literales, como $D_j$ es verdadero, al menos uno de sus literales $l_{r,j}$ debe ser verdadero. Elegimos un $r$ tal que $l_{r,j} = 1$, y asignamos a las variables $y$:
  $$
  y_{i,j} = \begin{cases} \text{Verdadero} & \text{si } i \le r - 2 \\ \text{Falso} & \text{si } i \ge r - 1 \end{cases}
  $$
  Analizando el caso general $3 \le r \le k - 2$ (los casos borde $r \in \{1, 2, k-1, k\}$ quedan como ejercicio):
  * Como $r \ge 3$, $1 \le r - 2$, por lo que $y_{1,j}$ es verdadero y hace verdadero a $F_{0,j} = l_{1,j} \lor l_{2,j} \lor y_{1,j}$.
  * Para $1 \le i \le r - 3$, $i+1 \le r-2$, así que $y_{i+1,j}$ es verdadero y hace verdadero a $F_{i,j} = \overline{y}_{i,j} \lor y_{i+1,j} \lor l_{i+2,j}$.
  * Para $i \ge r - 1$, la variable $y_{i,j}$ es falsa, por lo que su negación $\overline{y}_{i,j}$ es verdadera, haciendo verdaderos a todos los $F_{i,j}$ con $i \ge r - 1$ (incluyendo a $F_{k-3,j}$ ya que $r \le k-2 \implies k-3 \ge r-1$).
  * Solo resta verificar $i = r - 2$: la cláusula es $F_{r-2,j} = \overline{y}_{r-2,j} \lor y_{r-1,j} \lor l_{r,j}$, la cual es verdadera porque $l_{r,j}$ es verdadero.
    Así, todos los $F_{i,j}$ son verdaderos y $E_j$ es verdadero. Por lo tanto, $\tilde{B}$ es satisfacible.

**3. Prueba de que** $\tilde{B} \text{ satisfacible} \implies B \text{ satisfacible}$**:**

Supongamos que existe una asignación de valores a las variables de $\tilde{B}$ (las $x$ y las $y$) que hace verdadera a $\tilde{B}$. Asignamos a las variables de $B$ los mismos valores que tienen las $x$ en $\tilde{B}$.

Supongamos que $B$ no es verdadera con esta asignación. Entonces alguna cláusula $D_j$ debe evaluar a $0$. Es fácil ver que $D_j$ no puede ser una cláusula de 3 o menos literales.

Por lo tanto, $D_j$ debe tener $k \ge 4$ literales, y todos ellos evalúan a $0$: $l_{1,j} = l_{2,j} = \dots = l_{k,j} = 0$.
Como $\tilde{B}$ es verdadera, $E_j$ debe ser verdadera, lo que implica que todas las cláusulas $F_{0,j}, F_{1,j}, \dots, F_{k-3,j}$ evalúan a verdadero. Reemplazando los literales $l_{r,j}$ por $0$ en cada cláusula obtenemos:

* $F_{0,j} = 0 \lor 0 \lor y_{1,j} \equiv y_{1,j}$
* Para $1 \le i < k - 3$: $F_{i,j} = \overline{y}_{i,j} \lor y_{i+1,j} \lor 0 \equiv (\overline{y}_{i,j} \lor y_{i+1,j}) \equiv (y_{i,j} \implies y_{i+1,j})$
* $F_{k-3,j} = \overline{y}_{k-3,j} \lor 0 \lor 0 \equiv \overline{y}_{k-3,j}$

Como $F_{0,j}$ es verdadera, $y_{1,j}$ debe ser verdadera. Como todas las implicaciones $y_{i,j} \implies y_{i+1,j}$ son verdaderas para $1 \le i < k - 3$, por transitividad se deduce que todas las variables $y_{i,j}$ evalúan a verdadero; en particular, $y_{k-3,j}$ es verdadera.

Pero esto es un absurdo, porque $F_{k-3,j} = \overline{y}_{k-3,j}$ también debía evaluar a verdadero, lo que exige que $y_{k-3,j}$ sea falsa.

Concluimos que ningún $D_j$ puede ser falso, por lo que $B$ es satisfacible. $\blacksquare$

---

### Teorema 2: 3COLOR es NP-completo

Sabemos que $3\text{-COLOR} \in \text{NP}$ y que $3\text{SAT}$ es NP-completo. Demostraremos que $3\text{SAT} \le_P 3\text{-COLOR}$.

Sea $B = D_1 \land D_2 \land \dots \land D_m$ una instancia de 3SAT con:

* $n$ variables $x_1, \dots, x_n$
* $m$ cláusulas de la forma $D_j = l_{j1} \lor l_{j2} \lor l_{j3}$.

#### 1. Construcción polinomial del grafo $G$:

\mbox{}

*(Obs. $G$ debe construirse en tiempo polinomial a partir de $B$. No podemos decir "si $B$ es satisfacible tomo un triángulo y si no un $K_4$", porque decidir si $B$ es satisfacible no es polinomial).*

**Vértices de $G$:**

* Dos vértices especiales: $s$ y $t$.
* Vértices $v_i$ para cada $i = 1, 2, \dots, 2n$ (el doble del número de variables de $B$).
* Para cada cláusula $j = 1, \dots, m$, $6$ vértices: $a_{j1}, a_{j2}, a_{j3}, q_{j1}, q_{j2}, q_{j3}$.

**Lados de $G$:**

1. El lado $st$.
2. Lados $tv_i$ para todo $i = 1, \dots, 2n$.
3. Lados $v_iv_{i+n}$ para todo $i = 1, \dots, n$.
4. Triángulos $\{a_{j1}a_{j2}, a_{j2}a_{j3}, a_{j1}a_{j3}\}$ para cada $j = 1, \dots, m$.
5. Unir bases de los triángulos con extremos: $a_{jk}q_{jk}$ para $j = 1, \dots, m$ y $k = 1, 2, 3$  
  *(los triángulos anteriores más estos lados se llaman las **"garras"** porque al dibujarlos parecen garras)*.
6. Lados $sq_{jk}$ para $j = 1, \dots, m$ y $k = 1, 2, 3$.
7. Un conjunto $F$ de lados que conecta las garras con los literales correspondientes. Para ello, definimos la función $\Psi : \{x_1, \dots, x_n, \overline{x}_1, \dots, \overline{x}_n\} \mapsto \{v_i : i = 1, \dots, 2n\}$ dada por:
   $$\Psi(x_i) = v_i \quad \text{y} \quad \Psi(\overline{x}_i) = v_{i+n}$$
   Definimos $F = \{q_{jk}\Psi(l_{jk}) : j = 1, \dots, m, \; k = 1, 2, 3\}$. *(Estos son los únicos lados que dependen concretamente de qué literales aparecen en cada $D_j$)*.

La construcción es claramente polinomial en $n$ y $m$. Como $G$ contiene triángulos, sabemos que $\chi(G) \ge 3$, por lo que debemos probar que $B$ es satisfacible si y solo si $\chi(G) = 3$.

\newpage

#### 2. Prueba de que $\chi(G) = 3 \implies B \text{ es satisfacible}$:

\mbox{}

Sea $c$ un coloreo propio con 3 colores de $G$. Como $st$ es un lado, $c(s) \neq c(t)$, así que los 3 colores disponibles son $c(s)$, $c(t)$ y algún "tercer" color distinto de ambos.

Definimos un vector de bits $\vec{b} \in \{0, 1\}^n$ como:
$$b_i = \begin{cases} 1 & \text{si } c(v_i) = c(s) \\ 0 & \text{si no} \end{cases} \quad \text{para } i = 1, \dots, n$$

Fijemos un $j \in \{1, \dots, m\}$ para probar que $D_j(\vec{b}) = 1$:
1. Como $\{a_{j1}, a_{j2}, a_{j3}\}$ es un triángulo y $c$ es propio con 3 colores, los 3 colores deben aparecer en sus vértices. Por lo tanto, existe $k_j \in \{1, 2, 3\}$ tal que $c(a_{jk_j}) = c(t)$.
2. Como $a_{jk_j}q_{jk_j}$ es un lado, $c(q_{jk_j}) \neq c(a_{jk_j}) = c(t)$.
3. Como $sq_{jk_j}$ es un lado, $c(q_{jk_j}) \neq c(s)$.
4. De \[2\] y \[3\] se deduce que $c(q_{jk_j})$ debe ser el "tercer" color.
5. Como $q_{jk_j}\Psi(l_{jk_j}) \in F$ es un lado, $c(\Psi(l_{jk_j})) \neq c(q_{jk_j})$, por lo que $\Psi(l_{jk_j})$ **no tiene** el tercer color.
6. Como $t\Psi(l_{jk_j})$ es un lado, $c(\Psi(l_{jk_j})) \neq c(t)$.
7. De \[5\] y \[6\] concluimos que $c(\Psi(l_{jk_j})) = c(s)$.

Analizamos ahora qué tipo de literal es $l_{jk_j}$:
* **Caso 1:** $l_{jk_j}$ es una variable, es decir, $l_{jk_j} = x_i$ para algún $i \in \{1, \dots, n\}$. Entonces $\Psi(l_{jk_j}) = v_i$. Por \[7\], $c(v_i) = c(s)$, lo que por definición implica $b_i = 1$. Así, $l_{jk_j}(\vec{b}) = x_i(\vec{b}) = b_i = 1$, por lo que $D_j(\vec{b}) = 1$.
* **Caso 2:** $l_{jk_j}$ es la negación de una variable, es decir, $l_{jk_j} = \overline{x}_i$. Entonces $\Psi(l_{jk_j}) = v_{i+n}$. Por \[7\], $c(v_{i+n}) = c(s)$. Como $v_iv_{i+n}$ es un lado, $c(v_i) \neq c(v_{i+n}) = c(s)$, lo que implica $b_i = 0$. Así, $l_{jk_j}(\vec{b}) = \overline{x}_i(\vec{b}) = 1 - b_i = 1 - 0 = 1$, por lo que $D_j(\vec{b}) = 1$.

Como esto vale para todo $j$, tenemos $B(\vec{b}) = 1$ y $B$ es satisfacible.

#### 3. Prueba de que $B \text{ es satisfacible} \implies \chi(G) = 3$:

\mbox{}

Como $B$ es satisfacible, existe $\vec{b} \in \{0, 1\}^n$ tal que $B(\vec{b}) = 1$. Definimos un coloreo $c$ de $G$ usando los colores $\{0, 1, 2\}$:
* Asignamos $c(s) = 1$ y $c(t) = 2$ (el lado $st$ es propio).
* Para los vértices de variables, definimos:
  $$c(v_i) = b_i \quad \text{si } i \le n, \qquad c(v_i) = 1 - b_i \quad \text{si } i \ge n + 1$$
  Como $c(v_i) \in \{0, 1\}$ y $c(t) = 2$, los lados $tv_i$ son propios. Además, como $b_i \neq 1 - b_i$, los vértices $v_i$ y $v_{i+n}$ tienen distinto color, por lo que los lados $v_iv_{i+n}$ son propios.

Como $B(\vec{b}) = 1$, para cada cláusula $j \in \{1, \dots, m\}$ existe al menos un índice $k_j \in \{1, 2, 3\}$ tal que $l_{jk_j}(\vec{b}) = 1$ (elegimos uno). Coloreamos las garras de cada cláusula $j$:
* En el triángulo: asignamos $c(a_{jk_j}) = 2$, y a los otros dos vértices $a_{jr}$ ($r \neq k_j$) les asignamos uno el color $1$ y el otro el color $0$. Así cada triángulo usa los 3 colores $\{0, 1, 2\}$.
* En los extremos: asignamos $c(q_{jk_j}) = 0$, y para $r \neq k_j$ asignamos $c(q_{jr}) = 2$.

Verificamos los lados restantes:
* **Lados $a_{jr}q_{jr}$:** Para $r = k_j$, los extremos tienen colores $2$ y $0$. Para $r \neq k_j$, los extremos tienen colores ($0$ o $1$) y $2$. Todos son propios.
* **Lados $sq_{jr}$:** Como $c(s) = 1$ y $c(q_{jr}) \in \{0, 2\}$, todos son propios.
* **Lados de $F$ para $r \neq k_j$:** El lado es $q_{jr}\Psi(l_{jr})$. Aquí $c(q_{jr}) = 2$, mientras que $\Psi(l_{jr})$ es algún $v_i$ cuyo color es $0$ o $1$. Todos son propios.
* **Lados de $F$ para $r = k_j$ (el paso clave):** El lado es $q_{jk_j}\Psi(l_{jk_j})$. Sabemos que $c(q_{jk_j}) = 0$, así que debemos probar que $c(\Psi(l_{jk_j})) = 1$:
  1. Si $l_{jk_j} = x_i$ ($i \le n$), entonces $\Psi(l_{jk_j}) = v_i$. Como $1 = l_{jk_j}(\vec{b}) = x_i(\vec{b}) = b_i$, tenemos $c(\Psi(l_{jk_j})) = c(v_i) = b_i = 1$.
  2. Si $l_{jk_j} = \overline{x}_i$, entonces $\Psi(l_{jk_j}) = v_{i+n}$. Como $1 = l_{jk_j}(\vec{b}) = \overline{x}_i(\vec{b}) = 1 - b_i$, tenemos $c(\Psi(l_{jk_j})) = c(v_{i+n}) = 1 - b_i = 1$.

Por lo tanto, todos los lados del grafo tienen extremos de distinto color, $c$ es un coloreo propio de 3 colores y $\chi(G) = 3$. $\blacksquare$

---

### Teorema 3: Casamiento trisexual (3D-Matching) es NP-completo

#### Definiciones previas

\mbox{}

* Un **hipergrafo** es un par $(V, E)$ donde $V$ es un conjunto de vértices y $E \subseteq \mathcal{P}(V)$. Un **$r$-hipergrafo** es aquel donde cada lado $e \in E$ tiene cardinalidad $r$ (un grafo común es un $2$-hipergrafo).
* Un $3$-hipergrafo es **tripartito** si existen conjuntos disjuntos dos a dos $X_1, X_2, X_3$ tales que $V = X_1 \cup X_2 \cup X_3$ y todo lado en $E$ es de la forma $\{x_1, x_2, x_3\}$ con $x_i \in X_i$ para $i = 1, 2, 3$.
* Un **matching** es un subconjunto de lados disjuntos dos a dos. Un matching es **perfecto** (cubre a todos los vértices) si cada vértice de $V$ pertenece a exactamente un lado del matching.

> **Problema (Casamiento "trisexual"):** Dado un $3$-hipergrafo tripartito con partes $X_1, X_2, X_3$ de igual cardinalidad, ¿existe un matching que cubra todos los vértices?
>
> *(Nota: El nombre proviene de una sociedad de ciencia ficción —como en la segunda parte de "Los propios dioses" de Isaac Asimov— con tres sexos donde cada matrimonio requiere un miembro de cada sexo compatible entre sí. En términos prácticos equivale a formar equipos de 3 personas con roles complementarios y compatibles).*

> **Teorema:** **Casamiento "trisexual" es NP-completo.**

#### Demostración:

\mbox{}

Claramente pertenece a **NP** (dado un conjunto de lados, se verifica polinomialmente si son disjuntos y cubren $V$). Probaremos que $3\text{SAT} \le_P \text{Casamiento trisexual}$.

Sea $B = D_1 \land D_2 \land \dots \land D_m$ una instancia de 3SAT con variables $x_1, \dots, x_n$ y cláusulas $D_j = l_{j1} \lor l_{j2} \lor l_{j3}$. Denotaremos $[t] = \{1, 2, \dots, t\}$.

#### 1. Construcción polinomial del $3$-hipergrafo tripartito $H$:

\mbox{}

**Vértices de $H$:**
* Para $t = 1, 2, 3, 4$, definimos $A_t = \{a_{ij}^t : i \in [n], \; j \in [m]\}$ (cada $A_t$ tiene cardinalidad $nm$).
* Para $t = 1, 2$, definimos $S_t = \{s_j^t : j \in [m]\}$ (cardinalidad $m$) y $G_t = \{g_k^t : k \in [m(n-1)]\}$ (cardinalidad $m(n-1)$).

El conjunto de vértices es $V = A_1 \cup A_2 \cup A_3 \cup A_4 \cup S_1 \cup S_2 \cup G_1 \cup G_2$, particionado en tres conjuntos:
$$X_1 = A_1 \cup S_1 \cup G_1, \qquad X_2 = A_2 \cup S_2 \cup G_2, \qquad X_3 = A_3 \cup A_4$$
Notemos que todas las partes tienen la misma cardinalidad: $|X_1| = |X_2| = nm + m + m(n-1) = 2nm$, y $|X_3| = nm + nm = 2nm$ (en total $|V| = 6nm$).

**Lados de $H$:** Escribiremos $\{a, b, c\}$ como $abc$. Definimos $E = E_0 \cup E_1 \cup E_2 \cup E_3$:
* $E_0 = \{a_{ij}^1 a_{ij}^2 a_{ij}^3 : i \in [n], \; j \in [m]\}$
* $E_1 = \{a_{ij}^1 a_{i(j+1)}^2 a_{ij}^4 : i \in [n], \; j \in [m]\}$ *(donde $m+1$ se entiende módulo $m$, es decir, $1$)*.
* $E_2 = \{g_k^1 g_k^2 z : z \in X_3 \land k \in [m(n-1)]\}$ *(los vértices "basura" $g_k^1, g_k^2$ pueden emparejarse con cualquier vértice de $X_3$)*.
* Para los literales $l_{jr}$ ($r \in [3]$), definimos $v_{jr} = a_{ij}^3$ si $l_{jr} = x_i$, y $v_{jr} = a_{ij}^4$ si $l_{jr} = \overline{x}_i$. Definimos:
  $$E_3 = \{s_j^1 s_j^2 v_{jr} : j \in [m], \; r \in [3]\}$$

La construcción de $H$ es claramente polinomial en el tamaño de $B$.

#### 2. Prueba de que $H \text{ tiene un matching perfecto} \implies B \text{ es satisfacible}$:

\mbox{}

Sea $M$ un matching perfecto de $H$ (tiene $2nm$ lados).
Observemos que los vértices $a_{ij}^1$ y $a_{ij}^2$ solo aparecen en lados de $E_0$ o $E_1$. Fijemos un $i \in [n]$ y un $j \in [m]$:
* Supongamos que $a_{ij}^1$ está cubierto en $M$ por el lado $a_{ij}^1 a_{ij}^2 a_{ij}^3 \in E_0$. Como $M$ es matching, $a_{ij}^1$ no puede estar en ningún otro lado de $M$, en particular no está en $a_{ij}^1 a_{i(j+1)}^2 a_{ij}^4 \in E_1$.
* Pero $a_{i(j+1)}^2$ debe estar cubierto por algún lado de $M$; al descartarse el lado anterior de $E_1$, su única opción restante es $a_{i(j+1)}^1 a_{i(j+1)}^2 a_{i(j+1)}^3 \in E_0$.
* Por inducción cíclica sobre $j$, si para un $i$ dado algún $a_{ij}^1$ está en un lado de $E_0$, entonces **todos** los $a_{ij}^1$ (para todo $j \in [m]$) están cubiertos por lados de $E_0$ (**Caso 0 para $i$**).
* Análogamente, si algún $a_{ij}^1$ está en un lado de $E_1$, **todos** los $a_{ij}^1$ para ese $i$ están cubiertos por lados de $E_1$ (**Caso 1 para $i$**).

Definimos el vector $\vec{b} \in \{0, 1\}^n$ poniendo $b_i = 0$ si se da el Caso 0 para $i$, y $b_i = 1$ si se da el Caso 1 para $i$.

Veamos que $B(\vec{b}) = 1$: para cada cláusula $j \in [m]$, los vértices $s_j^1, s_j^2$ solo aparecen en lados de $E_3$, así que existe un único $r_j \in \{1, 2, 3\}$ tal que el lado $s_j^1 s_j^2 v_{jr_j}$ está en $M$. Por definición, $v_{jr_j} = a_{ij}^t$ para algún $i \in [n]$ y $t \in \{3, 4\}$:
* **Si $v_{jr_j} = a_{ij}^3$:** Entonces el lado $a_{ij}^1 a_{ij}^2 a_{ij}^3 \in E_0$ **no** puede estar en $M$ (porque $a_{ij}^3$ ya está usado en $E_3$). Esto descarta el Caso 0 para $i$, por lo que se da el Caso 1 y $b_i = 1$. Además, $v_{jr_j} = a_{ij}^3$ significa que $l_{jr_j} = x_i$. Luego $l_{jr_j}(\vec{b}) = x_i(\vec{b}) = b_i = 1$, y $D_j(\vec{b}) = 1$.
* **Si $v_{jr_j} = a_{ij}^4$:** Entonces el lado $a_{ij}^1 a_{i(j+1)}^2 a_{ij}^4 \in E_1$ **no** puede estar en $M$. Esto descarta el Caso 1 para $i$, por lo que se da el Caso 0 y $b_i = 0$. Además, $v_{jr_j} = a_{ij}^4$ significa que $l_{jr_j} = \overline{x}_i$. Luego $l_{jr_j}(\vec{b}) = \overline{x}_i(\vec{b}) = 1 - b_i = 1$, y $D_j(\vec{b}) = 1$.

Como $D_j(\vec{b}) = 1$ para todo $j$, $B$ es satisfacible.

#### 3. Prueba de que $B \text{ es satisfacible} \implies H \text{ tiene un matching perfecto}$:

\mbox{}

Sea $\vec{b} \in \{0, 1\}^n$ tal que $B(\vec{b}) = 1$. Para cada $j \in [m]$, elegimos un $r_j \in \{1, 2, 3\}$ tal que $l_{jr_j}(\vec{b}) = 1$. Construiremos $M = F_0 \cup F_1 \cup F_2 \cup F_3$ (con $F_u \subseteq E_u$):

* $F_0 = \{a_{ij}^1 a_{ij}^2 a_{ij}^3 \in E_0 : b_i = 0, \; j \in [m]\}$
* $F_1 = \{a_{ij}^1 a_{i(j+1)}^2 a_{ij}^4 \in E_1 : b_i = 1, \; j \in [m]\}$
* $F_3 = \{s_j^1 s_j^2 v_{jr_j} \in E_3 : j \in [m]\}$

**Disjunción de $F_0, F_1, F_3$:**
* Los lados de $F_0$ y $F_1$ son disjuntos entre sí porque $b_i$ no puede ser $0$ y $1$ a la vez.
* Son disjuntos con $F_3$: si no lo fueran, algún $v_{jr_j}$ aparecería en $F_0 \cup F_1$.
  * Si $l_{jr_j} = x_i$, entonces $b_i = l_{jr_j}(\vec{b}) = 1$ y $v_{jr_j} = a_{ij}^3$. Como los vértices $a_{**}^3$ solo aparecen en $E_0$, $a_{ij}^3$ debería estar en $F_0$, lo que exigiría $b_i = 0$, ¡contradicción!
  * Si $l_{jr_j} = \overline{x}_i$, entonces $1 - b_i = l_{jr_j}(\vec{b}) = 1 \implies b_i = 0$, y $v_{jr_j} = a_{ij}^4$. Como los $a_{**}^4$ solo aparecen en $E_1$, debería estar en $F_1$, lo que exigiría $b_i = 1$, ¡absurdo!

Hasta aquí tenemos un matching parcial que cubre todos los vértices de $A_1, A_2, S_1, S_2$ y algunos de $X_3$. Sea $N \subseteq X_3$ el conjunto de vértices de $X_3$ que **no** están cubiertos por $F_0 \cup F_1 \cup F_3$.

Calculemos $|N|$: supongamos que hay $p$ índices con $b_i = 0$ y $q$ índices con $b_i = 1$ ($p + q = n$).
* En $F_0$ se cubren $pm$ vértices de $A_3$, y en $F_1$ se cubren $qm$ vértices de $A_4$. Entre ambos cubren $pm + qm = nm$ vértices de $X_3$.
* En $F_3$ se cubren $m$ vértices distintos más de $X_3$ (uno por cada cláusula $j \in [m]$).
* En total, $F_0 \cup F_1 \cup F_3$ cubre $nm + m$ vértices de $X_3$. Por lo tanto:
  $$|N| = |X_3| - (nm + m) = 2nm - nm - m = m(n-1)$$

Como $|N| = m(n-1)$, existe una biyección $f : [m(n-1)] \mapsto N$. Definimos finalmente:
$$F_2 = \{g_k^1 g_k^2 f(k) : k \in [m(n-1)]\}$$

Por definición de $N$ y al ser $f$ biyectiva, los lados de $F_2$ son disjuntos entre sí y disjuntos de $F_0 \cup F_1 \cup F_3$ (ya que los $g_k^1, g_k^2$ solo aparecen en $E_2$).

Así, $M = F_0 \cup F_1 \cup F_2 \cup F_3$ es un matching. Además, su cantidad total de lados es:
$$|M| = |F_0| + |F_1| + |F_2| + |F_3| = pm + qm + m(n-1) + m = nm + mn - m + m = 2nm$$
Como cada lado tiene 3 vértices y son disjuntos, $M$ cubre $3 \times (2nm) = 6nm = |V|$ vértices. Por lo tanto, $M$ es un matching perfecto. $\blacksquare$