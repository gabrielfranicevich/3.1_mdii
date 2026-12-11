# 3-color

> **Teorema (Karp):*- 3-color es NP-completo.

## Prueba y Construcción de 𝐺

Veremos que: 3-SAT ≤ₚ 3-color

Para ello, dada una instancia 𝐵 de 3-SAT
(una expresión booleana en CNF con exactamente 3 literales en cada disyunción),
crearemos polinomialmente una instancia 𝐴(𝐵) = 𝐺 de 3-color,
(un grafo 𝐺 tal que 𝐵 sea satisfacible si y sólo si 𝜒(𝐺) ≤ 3).

*Nota:- Lo de **polinomial*- es clave, pues si no sería trivial:
definiríamos 𝐺 como un triángulo si 𝐵 es satisfacible y como 𝐾₄ si no.
Pero eso requiere primero *decidir- si 𝐵 es o no satisfacible,
que es justo lo que no sabemos hacer en tiempo polinomial.

Supongamos que las variables de 𝐵 son 𝑥₁, …, 𝑥ₙ y que 𝐵 = 𝐷₁ ∧ … ∧ 𝐷ₘ,
con las disyunciones: 𝐷ⱼ = ℓ₁ⱼ ∨ ℓ₂ⱼ ∨ ℓ₃ⱼ
donde los ℓₖⱼ son literales.

Construiremos el grafo 𝐺 dando sus vértices y sus lados.

### Vértices de 𝐺

Los vértices son:

1. 2𝑛 vértices 𝑣ₗ, uno por cada literal ℓ
  (es decir, por cada variable 𝑥ᵢ hay dos vértices 𝑣ₓᵢ y 𝑣ₓ̅ᵢ).

2. **6𝑚 vértices**:
   {𝑒ₖⱼ}ₖ₌₁,₂,₃; ⱼ₌₁,…,ₘ ∪ {𝑎ₖⱼ}ₖ₌₁,₂,₃; ⱼ₌₁,…,ₘ
   Es decir, para cada 𝑗 = 1, 2, …, 𝑚, seis vértices: 𝑒₁ⱼ, 𝑒₂ⱼ, 𝑒₃ⱼ, 𝑎₁ⱼ, 𝑎₂ⱼ, 𝑎₃ⱼ.

3. **Dos vértices especiales**, 𝑠 y 𝑡.

Observar que los vértices se construyen en tiempo polinomial, porque simplemente los listamos siguiendo los nombres de las variables y el número de las disyunciones, y en total son 2 + 2𝑛 + 6𝑚.

### Lados de 𝐺

Los lados son tales que construyen dos estructuras disjuntas,
más algunos lados extras que las unen.  
Una estructura es un **abanico de triángulos*- todos con un vértice en común.  
La otra es una serie de **"garras" disjuntas**.  
Estas estructuras se unirán por medio del vértice 𝑠 y
con lados directos entre los extremos de las garras y algunos extremos del abanico.

Formamos los lados de la siguiente manera:

1. **3𝑚 lados*- 𝑎₁ⱼ𝑎₂ⱼ, 𝑎₁ⱼ𝑎₃ⱼ, 𝑎₃ⱼ𝑎₂ⱼ (𝑗 = 1, 2, …, 𝑚). Es decir, para cada 𝑗 tenemos un triángulo con los vértices 𝑎₁ⱼ, 𝑎₂ⱼ, 𝑎₃ⱼ.

2. **3𝑚 lados*- 𝑒ₖⱼ𝑎ₖⱼ (𝑘 = 1, 2, 3; 𝑗 = 1, 2, …, 𝑚). Por lo tanto los 𝑒 son como "uñas" que salen de los 𝑎. Para cada 𝑗, los 𝑎 y los 𝑒 forman una especie de "garra".

3. **2𝑛 lados*- 𝑡𝑣ₗ, uno por cada literal ℓ.

4. **𝑛 lados*- 𝑣ₓ𝑣ₓ̅, uno por cada variable 𝑥. Es decir, para cada variable 𝑥 tenemos un triángulo con los vértices 𝑡, 𝑣ₓ, 𝑣ₓ̅.

5. **El lado*- 𝑠𝑡.

6. **3𝑚 lados*- 𝑠𝑒ₖⱼ (𝑘 = 1, 2, 3; 𝑗 = 1, 2, …, 𝑚).

7. **3𝑚 lados*- 𝑒ₖⱼ𝑣ₗₖⱼ (𝑘 = 1, 2, 3; 𝑗 = 1, 2, …, 𝑚).

Los hemos construido simplemente leyendo las variables y los literales de cada disyunción, y son 1 + 3𝑛 + 12𝑚 lados, así que la construcción de 𝐺 es **polinomial*- (aunque el número fuese polinomial en 𝑛, 𝑚, si para decidir dónde va cada lado tuviera que hacer un cálculo no polinomial, la construcción no sería polinomial, pero acá está especificado en forma simple dónde va cada uno).

---

## Ejemplo de la Construcción de 𝐺

Para que se entienda un poco más cómo es la construcción, damos un ejemplo. Supongamos que:
𝐵 = (𝑥₁ ∨ 𝑥₂ ∨ 𝑥̅₄) ∧ (𝑥̅₁ ∨ 𝑥₃ ∨ 𝑥₄) ∧ (𝑥̅₂ ∨ 𝑥̅₃ ∨ 𝑥̅₄)

Entonces tenemos 𝑛 = 4 variables y 𝑚 = 3 disyunciones, cada una, como corresponde, con 3 literales. Construimos las 𝑚 = 3 garras y el abanico correspondiente a las 𝑛 = 4 variables.

Primero, las 𝑚 = 3 garras:

![𝑚 = 3 garras](imagenes3color/1.jpg)

> 6 vértices por cláusula, {𝑒ₖⱼ} ∪ {𝑎ₖⱼ}; ₖ₌₁,₂,₃ ⱼ₌₁,…,ₘ
> 𝑎₁ⱼ𝑎₂ⱼ, 𝑎₁ⱼ𝑎₃ⱼ, 𝑎₃ⱼ𝑎₂ⱼ los triangulos de abajo
> 𝑒ₖⱼ𝑎ₖⱼ con 𝑒 los vértices salientes

Y el abanico correspondiente a las 𝑛 = 4 variables:

![𝑛 = 4 variables](imagenes3color/2.jpg)

> 𝑡𝑣ₗ  
> 𝑣ₓ𝑣ₓ̅  

unimos 𝑡 con 𝑠

![t con s](imagenes3color/3.jpg)

Y 𝑠 con todos los extremos de las garras:

![𝑠 con todos los extremos de las garras](imagenes3color/4.jpg)

> 𝑠𝑒ₖⱼ

Ahora debemos dibujar todos los lados 𝑒ₖⱼ𝑣ₗₖⱼ:

Veamos primero 𝐷₁ = 𝑥₁ ∨ 𝑥₂ ∨ 𝑥̅₄

![𝐷₁ = 𝑥₁ ∨ 𝑥₂ ∨ 𝑥̅₄](imagenes3color/5.jpg)

> 𝑒ₖⱼ𝑣ₗₖⱼ (𝑘 = 1, 2, 3; 𝑗 = 1, 2, 3; 𝑙𝑘𝑗 ∈ {𝑥ᵢ, ¬𝑥ᵢ} con 𝑖 ∈ {1, …, 𝑛})
> en este caso:  
>
> - 𝑒₁₁𝑣ₓ₁ (porque 𝑙₁₁ = 𝑥₁)
> - 𝑒₂₁𝑣ₓ₂ (porque 𝑙₂₁ = 𝑥₂)
> - 𝑒₃₁𝑣ₓ̅₄ (porque 𝑙₃₁ = 𝑥̅₄)

Luego agregamos los correspondientes a 𝐷₂ = 𝑥̅₁ ∨ 𝑥₃ ∨ 𝑥₄:

![𝐷₂ = 𝑥̅₁ ∨ 𝑥₃ ∨ 𝑥₄](imagenes3color/6.jpg)

> 𝑒ₖⱼ𝑣ₗₖⱼ (𝑘 = 1, 2, 3; 𝑗 = 1, 2, 3; 𝑙𝑘𝑗 ∈ {𝑥ᵢ, ¬𝑥ᵢ} con 𝑖 ∈ {1, …, 𝑛})
> en este caso:  
>
> - 𝑒₁₂𝑣ₓ̅₁
> - 𝑒₂₂𝑣ₓ₃
> - 𝑒₃₂𝑣ₓ₄

Finalmente, agregamos los correspondientes a 𝐷₃ = 𝑥̅₂ ∨ 𝑥̅₃ ∨ 𝑥̅₄:

![𝐷₃ = 𝑥̅₂ ∨ 𝑥̅₃ ∨ 𝑥̅₄](imagenes3color/7.jpg)

> 𝑒ₖⱼ𝑣ₗₖⱼ (𝑘 = 1, 2, 3; 𝑗 = 1, 2, 3; 𝑙𝑘𝑗 ∈ {𝑥ᵢ, ¬𝑥ᵢ} con 𝑖 ∈ {1, …, 𝑛})
> en este caso:  
>
> - 𝑒₁₃𝑣ₓ̅₂
> - 𝑒₂₃𝑣ₓ̅₃
> - 𝑒₃₃𝑣ₓ̅₄

---

## Planteo General de la Equivalencia

Volviendo a la prueba general, como 𝐺 tiene triángulos, entonces 𝜒(𝐺) ≥ 3. Así que 𝜒(𝐺) ≤ 3 si y sólo si 𝜒(𝐺) = 3. Entonces lo que hay que probar es que:
𝐵 es satisfacible ⇔ 𝜒(𝐺) = 3

Vamos a necesitar distinguir entre las variables y los asignamientos de valores a las variables. Un asignamiento de valores, dado que las variables son booleanas, es darle valor 1 o 0 a cada variable. Por lo tanto, un asignamiento de valores es un vector de bits en {0, 1}ⁿ, así que lo denotaremos por 𝑏⃗.

- 𝑥(𝑏⃗) es el valor que asume la variable 𝑥 en ese asignamiento. Por ejemplo, si 𝑛 = 4, 𝑥₂(1, 0, 1, 1) = 0, pero 𝑥₄(1, 0, 1, 1) = 1.

- Similarmente, denotaremos por ℓ(𝑏⃗) el valor que asume el literal ℓ. Así por ejemplo:
  𝑥̅₃(1, 0, 1, 1) = 1 − 𝑥₃(1, 0, 1, 1) = 1 − 1 = 0

- 𝐷ⱼ(𝑏⃗) es el valor que asume toda la disyunción y 𝐵(𝑏⃗) el valor que asume toda la expresión booleana.

Veamos primero la implicación 𝐵 satisfacible ⇒ 𝜒(𝐺) = 3.

---

## Implicación: 𝐵 satisfacible ⇒ 𝜒(𝐺) = 3

Esta es fácil pero engorrosa: debemos dar un coloreo propio con 3 colores de 𝐺, así que debemos colorear todos los vértices de 𝐺, uno por uno.

Tenemos que usar que hay un asignamiento de valores a las variables de 𝐵 que la vuelve verdadera. Es decir, existe un 𝑏⃗ ∈ {0, 1}ⁿ tal que 𝐵(𝑏⃗) = 1.

Usaremos los colores {0, 1, 2}. Al ir coloreando los vértices, iremos chequeando que el coloreo sea propio; es decir, chequearemos que en cada lado donde los dos vértices ya hayan sido coloreados, los extremos tengan colores distintos. Al chequearlo, diremos que el lado **"no crea problemas"**.

1. **Vértices 𝑣ₗ:*- Coloreamos los vértices 𝑣ₗ por medio de:
   𝑐(𝑣ₗ) = ℓ(𝑏⃗)
   Ya tenemos coloreados los vértices 𝑣ₗ, y 𝑣ₓ𝑣ₓ̅ forman lado, así que tenemos que chequearlos. Pero:
   𝑐(𝑣ₓ̅) = 𝑥̅(𝑏⃗) = 1 − 𝑥(𝑏⃗) ≠ 𝑥(𝑏⃗) = 𝑐(𝑣ₓ)
   así que 𝑣ₓ𝑣ₓ̅ no crea problemas.

2. **Vértices 𝑠 y 𝑡:*- Coloreamos ahora:
   𝑐(𝑠) = 1   y   𝑐(𝑡) = 2

    - Como 𝑐(𝑠) ≠ 𝑐(𝑡), entonces 𝑠𝑡 no crea problemas.
    - Como 𝑐(𝑡) = 2 y 𝑐(𝑣ₗ) ∈ {0, 1}, entonces 𝑡𝑣ₗ no crea problemas.

3. **Las garras (vértices 𝑎 y 𝑒):*- Ahora debemos colorear las garras, es decir, los 𝑒 y 𝑎. Acá tenemos que usar que 𝐵(𝑏⃗) = 1 (hasta ahora no lo hicimos).
   Como 𝐵(𝑏⃗) = 1 y 𝐵 = 𝐷₁ ∧ … ∧ 𝐷ₘ, entonces 𝐷ⱼ(𝑏⃗) = 1 para todo 𝑗. Como 𝐷ⱼ = ℓ₁ⱼ ∨ ℓ₂ⱼ ∨ ℓ₃ⱼ, entonces para todo 𝑗 existe al menos un 𝑘ⱼ tal que:
   ℓₖⱼⱼ(𝑏⃗) = 1       (‡)
   Si hay más de un tal 𝑘ⱼ, elegimos uno solo, por ejemplo el primero.

    - **Coloreo de los 𝑎ᵣⱼ:*- Para cada 𝑗:
      𝑐(𝑎ₖⱼⱼ) = 2
      Para los 𝑎ᵣⱼ con 𝑟 ≠ 𝑘ⱼ, que son los dos que quedan, coloreamos uno de ellos con 1 y el otro con 0. Esto significa que el triángulo formado por los 𝑎ₖⱼ tiene los tres vértices de distinto color, por lo tanto no crea problemas.

    - **Coloreo de los 𝑒ᵣⱼ:*- Quedan los 𝑒, que están unidos con 𝑠, algunos 𝑣ₗ y los 𝑎. Coloreamos, para cada 𝑗:
      𝑐(𝑒ᵣⱼ) = 2   para los dos 𝑟 ≠ 𝑘ⱼ
      𝑐(𝑒ₖⱼⱼ) = 0

    - Como para 𝑟 ≠ 𝑘ⱼ tenemos 𝑐(𝑒ᵣⱼ) = 2 y 𝑐(𝑎ᵣⱼ) ∈ {0, 1}, entonces 𝑒ᵣⱼ𝑎ᵣⱼ no crea problemas para esos 𝑟.

    - Como 𝑐(𝑒ₖⱼⱼ) = 0 y 𝑐(𝑎ₖⱼⱼ) = 2, entonces 𝑒ₖⱼⱼ𝑎ₖⱼⱼ no crea problemas.
      Por lo tanto, las "garras" están coloreadas de forma tal de no tener problemas internos.

4. **Lados que conectan las garras con el resto del grafo:**

    - Primero, veamos 𝑠, que está conectado con todos los 𝑒: el lado 𝑠𝑒ᵢⱼ no crea problemas pues 𝑐(𝑠) = 1 y 𝑐(𝑒ᵢⱼ) ∈ {2, 0}.

    - Sólo nos queda ver los lados 𝑒ᵣⱼ𝑣ₗᵣⱼ:

      - El caso 𝑟 ≠ 𝑘ⱼ es fácil: tenemos 𝑐(𝑒ᵣⱼ) = 2 y 𝑐(𝑣ₗᵣⱼ) ∈ {0, 1}, así que 𝑒ᵣⱼ𝑣ₗᵣⱼ no crea problemas para esos 𝑟.

      - Queda el caso 𝑟 = 𝑘ⱼ. Tenemos 𝑐(𝑣ₗₖⱼⱼ) = ℓₖⱼⱼ(𝑏⃗) = 1 por (‡). Por lo tanto, como 𝑐(𝑒ₖⱼⱼ) = 0 y 𝑐(𝑣ₗₖⱼⱼ) = 1, entonces 𝑒ₖⱼⱼ𝑣ₗₖⱼⱼ no crea problemas.

Hemos terminado de colorear todos los vértices con 3 colores y chequeado que el coloreo es propio. Por lo tanto, hemos completado la implicación 𝐵 satisfacible ⇒ 𝜒(𝐺) = 3. Veamos la vuelta.

---

## Implicación: 𝜒(𝐺) = 3 ⇒ 𝐵 satisfacible

Suponemos entonces que existe un coloreo propio 𝑐 de 𝐺 con tres colores. A partir de 𝑐 debemos definir un 𝑏⃗ ∈ {0, 1}ⁿ tal que 𝐵(𝑏⃗) = 1.

*Otra vez: si nunca lo definen, o no usan el coloreo 𝑐, la prueba de esta parte no vale nada.*

Definimos 𝑏⃗ usando el coloreo 𝑐 de la siguiente forma, con la notación de corchetes de Iverson [·] que vimos en la parte de flujos:
𝑏ᵢ = [𝑐(𝑣ₓᵢ) = 𝑐(𝑠)]
Es decir, 𝑏ᵢ = 1 si 𝑐(𝑣ₓᵢ) = 𝑐(𝑠), y 𝑏ᵢ = 0 si 𝑐(𝑣ₓᵢ) ≠ 𝑐(𝑠).

**Lema auxiliar:*- Sea ℓ un literal cualquiera tal que 𝑐(𝑣ₗ) = 𝑐(𝑠). Entonces ℓ(𝑏⃗) = 1.

- *Si ℓ es una variable:- ∃𝑖 con ℓ = 𝑥ᵢ. Entonces decir 𝑐(𝑣ₗ) = 𝑐(𝑠) es lo mismo que decir 𝑐(𝑣ₓᵢ) = 𝑐(𝑠). Por la definición de 𝑏⃗, esto implica que 𝑏ᵢ = 1, con lo que ℓ(𝑏⃗) = 𝑥ᵢ(𝑏⃗) = 𝑏ᵢ = 1.

- *Si ℓ es negación de una variable:- ∃𝑖 con ℓ = 𝑥̅ᵢ.

  1. Entonces decir 𝑐(𝑣ₗ) = 𝑐(𝑠) es lo mismo que 𝑐(𝑣ₓ̅ᵢ) = 𝑐(𝑠).

  2. Como 𝑣ₓᵢ𝑣ₓ̅ᵢ ∈ 𝐸, entonces 𝑐(𝑣ₓᵢ) ≠ 𝑐(𝑣ₓ̅ᵢ).

  3. Juntando [1] y [2] concluimos que 𝑐(𝑣ₓᵢ) ≠ 𝑐(𝑠).

  4. El punto [3] implica que 𝑏ᵢ = 0.

  5. Entonces ℓ(𝑏⃗) = 𝑥̅ᵢ(𝑏⃗) = 1 − 𝑥ᵢ(𝑏⃗) = 1 − 𝑏ᵢ = 1 − 0 = 1.

En cualquiera de los casos hemos probado que:
𝑐(𝑣ₗ) = 𝑐(𝑠) ⇒ ℓ(𝑏⃗) = 1

Ahora, sea 𝑗 ∈ {1, 2, …, 𝑚}. Como los 𝑎ₖⱼ forman un triángulo y 𝑐 colorea 𝐺 con tres colores, entonces los tres colores deben estar representados en ese triángulo. En particular, existe un 𝑞 tal que:
𝑐(𝑎_qⱼ) = 𝑐(𝑡)

Analicemos el color posible del 𝑒_qⱼ asociado a 𝑎_qⱼ:

1. 𝑒_qⱼ𝑎_qⱼ ∈ 𝐸 ⇒ 𝑐(𝑒_qⱼ) ≠ 𝑐(𝑎_qⱼ) = 𝑐(𝑡).

2. 𝑒_qⱼ𝑠 ∈ 𝐸 ⇒ 𝑐(𝑒_qⱼ) ≠ 𝑐(𝑠).

Por lo tanto, 𝑒_qⱼ debe tener el **"tercer" color**, es decir, el color que no es el color de 𝑠 ni el color de 𝑡 (como 𝑠𝑡 ∈ 𝐸, necesariamente 𝑐(𝑠) ≠ 𝑐(𝑡), así que efectivamente sólo queda un color libre para 𝑒_qⱼ).

Ahora analicemos el vértice 𝑣ₗ_qⱼ:

1. 𝑣ₗ_qⱼ𝑒_qⱼ ∈ 𝐸 ⇒ 𝑐(𝑣ₗ_qⱼ) ≠ 𝑐(𝑒_qⱼ).

2. 𝑣ₗ_qⱼ𝑡 ∈ 𝐸 ⇒ 𝑐(𝑣ₗ_qⱼ) ≠ 𝑐(𝑡).

Como 𝑒_qⱼ tiene el tercer color, los dos puntos anteriores implican que 𝑣ₗ_qⱼ no puede tener ni el tercer color ni el color de 𝑡. Pero si 𝑣ₗ_qⱼ no tiene ni el color de 𝑡 ni el tercer color, sólo le queda tener el color de 𝑠:
𝑐(𝑣ₗ_qⱼ) = 𝑐(𝑠)
pues sólo hay 3 colores disponibles.

Probamos antes que eso implica que ℓ_qⱼ(𝑏⃗) = 1. Como 𝐷ⱼ = ℓ₁ⱼ ∨ ℓ₂ⱼ ∨ ℓ₃ⱼ, entonces ℓ_qⱼ(𝑏⃗) = 1 implica que 𝐷ⱼ(𝑏⃗) = 1.

El 𝑗 era cualquiera en {1, 2, …, 𝑚}, es decir, hemos probado que 𝐷ⱼ(𝑏⃗) = 1 para todo 𝑗. Como 𝐵 = 𝐷₁ ∧ … ∧ 𝐷ₘ, lo anterior implica que 𝐵(𝑏⃗) = 1, así que 𝐵 es satisfacible y hemos concluido la prueba.