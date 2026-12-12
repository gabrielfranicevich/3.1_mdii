<!-- markdownlint-disable MD060 -->
<!-- markdownlint-disable MD051 -->
<!-- markdownlint-disable MD013 -->
<!-- markdownlint-disable MD041 -->

# teórico

## Contents

1. [Grafos y coloración](<#grafos-y-coloración>)
    - [Baby Brooks (08)](<#baby-brooks>)
2. [Network flows](<#network-flows>)
    - [Ford-Fulkerson](<#ford-fulkerson>)
    - [Max flow Min cut (07)](<#max-flow-min-cut>)
      - [ƒ flujo maximal ⇒ ∃corte minimal 𝑆 : 𝓋(ƒ) = Cap(𝑆) (07)](<#max-flow-proof-final>)
    - [Edmonds-Karp (01, 02, 03)](<#edmonds-karp>)
      - [Lema de las Distancias (02, 03)](<#lema-de-las-distancias>)
        - [$𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥) (03)](<#distance-monotonicity>)
        - [$𝑏_𝑘$(𝑥) ≤ $𝑏_{𝑘+1}$(𝑥) (02)](<#backward-distance-monotonicity>)
      - [Complejidad de Edmonds-Karp (01)](<#complejidad-de-edmonds-karp>)
    - [Dinitz (04, 06)](<#dinitz>)
      - [Complejidad de Dinitz (04)](<#complejidad-de-dinitz>)
      - [Distancia en NAs (06)](<#distancia-en-nas>)
    - [Wave (Tarjan) (05)](#wave-tarjan)
      - [Complejidad de Wave (05)](<#complejidad-de-wave>)
3. [Bipartitos y matchings](<#bipartitos-y-matchings>)
    - [Reducción a flujo](<#reducción-a-flujo>)
    - [Representación matricial y caminos alternados](<#representación-matricial-y-caminos-alternados>)
    - [Teorema de Hall (09)](<#teorema-de-hall>)
    - [Matrimonio de Kőnig (10)](<#matrimonio-de-kőnig>)
    - [Teorema de Kőnig sobre coloreo de lados](<#teorema-de-kőnig-sobre-coloreo-de-lados>)
    - [Matchings pesados](<#matchings-pesados>)
    - [Algoritmo Húngaro (11)](<#algoritmo-húngaro>)
      - [Complejidad del algoritmo Húngaro (11)](<#complejidad-del-algoritmo-húngaro>)
        - [𝑂(𝑛⁴): Implementación Estándar](#hungaro-estandar)
        - [𝑂(𝑛⁴): Implementación Optimizada](#hungaro-optimizado)
4. [Complejidad Computacional (15, 16)](<#complejidad-computacional>)
    - [3-color (15)](<#three-color-np-complete>)
    - [Matrimonio 3D (16)](<#matrimonio-3d>)
5. [Códigos](<#códigos>)
    - [Cota de Hamming (12)](<#cota-de-hamming>)
    - [Distancia Mínima y Matriz de Chequeo (13)](<#teorema-de-la-distancia-mínima-y-la-matriz-de-chequeo>)
    - [Cíclicos (14)](<#códigos-cíclicos>)
      - [Polinomio Generador (14)](<#polinomio-generador>)

---

\newpage

## Listas de Temas

- A:
  - [01. Complejidad de Edmonds-Karp](<#complejidad-de-edmonds-karp>)
  - [02. $𝑏_𝑘$(𝑥) ≤ $𝑏_{𝑘+1}$(𝑥)](<#backward-distance-monotonicity>)
  - [03. $𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥)](<#distance-monotonicity>)
  - [04. Complejidad de Dinitz](<#complejidad-de-dinitz>)
  - [05. Complejidad de Wave](<#complejidad-de-wave>)
  - [06. Distancia en NAs](<#distancia-en-nas>)
- B:
  - [15. 3-color](<#three-color-np-complete>)
  - [16. Matrimonio 3D](<#matrimonio-3d>)
- C:
  - [07. Max flow Min cut](<#max-flow-proof-final>)
  - [08. Baby Brooks](<#baby-brooks>)
  - [09. Teorema de Hall](<#teorema-de-hall>)
  - [10. Matrimonio de König](<#matrimonio-de-kőnig>)
  - [11. Complejidad del Húngaro](<#complejidad-del-algoritmo-húngaro>)
  - [12. Cota de Hamming](<#cota-de-hamming>)
  - [13. Distancia Mínima y Matriz de Chequeo](<#teorema-de-la-distancia-mínima-y-la-matriz-de-chequeo>)
  - [14. Polinomio Generador](<#polinomio-generador>)

---

\newpage

## Grafos y Coloración

### Grafos

Def. 1 Un grafo es un par 𝐺 = (𝑉, 𝐸) con  
  𝑉 (vértices) un conjunto cualquiera  
  𝐸 (aristas) ⊆ {𝐴 ⊆ 𝑉 : |𝐴| = 2} = {{u,v} : u,v ∈ 𝑉}

Def. 2 El vecindario de un vértice 𝑣 en un grafo 𝐺 = (𝑉, 𝐸) es el conjunto  
  Γ(𝑣) ≝ {𝑢 ∈ 𝑉 : {𝑣, 𝑢} ∈ 𝐸}.  
  → si 𝑢 ∈ Γ(𝑣), entonces 𝑢 es vecino de 𝑣.

Def. 3 El grado de un vértice (𝑑(𝑣)) es su cantidad de vecinos.  
  𝑑(𝑣) ≝ |{𝑢 ∈ 𝑉 : {𝑣,𝑢} ∈ 𝐸}| = |{𝑒 ∈ 𝐸 : 𝑣 ∈ 𝑒}|

Def. 4 Sea 𝐺 = (𝑉, 𝐸) un grafo, su grado mínimo/máximo es el grado del
vértice con menor/mayor grado.  
  Δ(𝐺) ≝ max{𝑑(𝑣) : 𝑣 ∈ 𝑉}  
  δ(𝐺) ≝ min{𝑑(𝑣) : 𝑣 ∈ 𝑉}

Def. 5 Un grafo 𝐺 es regular sii δ(𝐺) = Δ(𝐺).

Def. 6 Un camino entre 𝑢 y 𝑣 es una secuencia de vértices  
𝑧₀ … 𝑧ₜ : 𝑧₀ = 𝑢, 𝑧ₜ = 𝑣, 𝑧ᵢ 𝑧₊₁ ∈ 𝑉 ∀i ∈ {i ∈ ℕ₀ : i < 𝓉}

𝑢 ~ 𝑣 ≡ ∃ camino entre 𝑢 y 𝑣
  → relación de equivalencia (cumple reflexividad, transitividad, simetría)

Def. 7 Una componente conexa (𝐶) de un grafo 𝐺 = (𝑉, 𝐸)
es el subgrafo inducido por una clase de equivalencia de 𝑉 bajo la relación ~.

([𝑣] = {𝑢 ∈ 𝑉 : 𝑢 ~ 𝑣})
  → 𝐶 = [𝑣] (∃𝑣 ∈ 𝑉) ⊆ 𝑉

Def. 8 Un grafo 𝐺 = (𝑉, 𝐸) es conexo si tiene una sola componente conexa.
  → (𝐶 = 𝑉 = [𝑣] ∀𝑣 ∈ 𝑉)

### Coloración

Def. 9 Un coloreo propio de 𝐺 = (𝑉, 𝐸) con 𝑘 colores es una función
𝐶 : 𝑉 ↦ 𝐴 (|𝐴| = 𝑘)  
𝑢𝑣 ∈ 𝐸 ⇒ 𝐶(𝑢) ≠ 𝐶(𝑣).

Def. 10 El número cromático de un grafo 𝐺 = (𝑉, 𝐸) es  
𝛸(𝐺) ≝ min{𝑘 : 𝐺 tiene un coloreo propio con 𝑘 colores}

Alg. 1 Greedy para Colorear un Grafo

- Funcionamiento:
  - Dado un orden de los vértices de 𝐺 ($𝑣_{1}$, …, $𝑣_{𝑛}$)
    1. 𝐶($𝑣_{1}$) = 1.
    2. Para 𝑖 : (2 ≤ 𝑖 ≤ 𝑛)
      𝐶($𝑣_{𝑖}$) = min{𝑘 ∈ ℕ : 𝐶($𝑣_{𝑗}$) ≠ 𝑘 (∀𝑗 < 𝑖 : $𝑣_{𝑗}$ ∈ Γ($𝑣_{𝑖}$))}
- Complejidad
  - Σ(𝑑(𝑣)) → para cada vértice 𝑣, se miran sus vecinos
  - Σ(𝑑(𝑣)) = 2𝑚 → por apreton de manos, las aristas se cuentan dos veces
  - 𝑂(𝑚) = 𝑂(𝐸)
  - En no conexos: 𝑂(𝑛 + 𝑚)
    porque se cuentan vertices aunque no haya aristas, domina el mayor

\newpage

#### Baby Brooks

Teo. 1 Si G = (𝑉, 𝐸) es un grafo conexo no regular, entonces χ(G) ≤ ∆(G).

Prueba:  
Como 𝐺 no es regular, sabemos que el grado mínimo es estrictamente menor que el
grado máximo (𝛿(𝐺) < Δ(𝐺)).  
Elegimos un vértice 𝑣 tal que su grado sea mínimo: 𝑑(𝑣) = 𝛿(𝐺).

1. Construcción del orden de coloreo
    - Hacemos BFS partiendo desde 𝑣
    - como 𝐺 es conexo, alcanzamos todos los vértices del grafo
    - En un árbol BFS, cada vértice es "descubierto" por un padre.
2. Hacemos Greedy
    - Usamos el orden inverso al orden en que
    los vértices fueron incorporados al árbol de búsqueda
    - el vértice raíz 𝑣 será el último en ser coloreado ($𝑣_{𝑛}$ = 𝑣)
    - cuando vayamos a colorear un vértice cualquiera (excepto 𝑣),
    su "padre" en el árbol BFS todavía no estará coloreado
3. Tomemos un vértice 𝑢 distinto de 𝑣
    - Cuando el algoritmo llega a 𝑢, su "padre" todavía no fue coloreado
    - De sus vecinos, a lo sumo 𝑑(𝑢) - 1 tienen color
    - Como su grado máximo es Δ(𝐺), a lo sumo le roban Δ(𝐺) - 1 colores
    - Hay al menos un color disponible en el conjunto de Δ(𝐺) colores
4. LLegamos a 𝑣
    - Es el último, todos sus vecinos están coloreados
    - le podrían robar hasta 𝑑(𝑣) colores
    - Como 𝑑(𝑣) = 𝛿(𝐺) y sabemos que 𝛿(𝐺) < Δ(𝐺)
    - Sus vecinos le roban estrictamente menos de Δ(𝐺) colores
    - Sobra al menos un color para colorear a 𝑣
5. Conclusión
    - Encontramos un coloreo propio del grafo usando como máximo Δ(𝐺) colores
    - lo que demuestra que χ(G) ≤ ∆(G) ■

---

\newpage

## Network flows

Def. 11 Un grafo 𝐺 = (𝑉, 𝐸) con 𝑉 un conjunto y 𝐸 ⊆ 𝑉 × 𝑉 se llama dirigido.
Usaremos $\overrightarrow{𝑣𝑢}$ para denotar (𝑣, 𝑢) donde (𝑣, 𝑢) ∈ 𝐸.
Observe que $\overrightarrow{𝑣𝑢}$ ≠ $\overrightarrow{𝑢𝑣}$.

Def. 12 Un network es una 3-upla (𝑉, 𝐸, 𝑐) donde:
(𝑉, 𝐸) es un grafo dirigido
𝑐 : 𝐸 → ℝ⁺ es una función que denota la capacidad de cada uno de los lados.

Def. 13 (Vecinos)  
  Γ⁺(𝑣) ≝ {𝑢 : $\overrightarrow{𝑣𝑢}$ ∈ 𝐸}  
  Γ⁻(𝑣) ≝ {𝑢 : $\overrightarrow{𝑢𝑣}$ ∈ 𝐸}

Def. 14 Sea ƒ : 𝐸 → ℝ⁺, 𝑣 ∈ 𝑉  
outƒ(𝑣) ≝ $∑_{𝑢∈Γ⁺(𝑣)}$ ƒ($\overrightarrow{𝑣𝑢}$)  
inƒ(𝑣) ≝ $∑_{𝑢∈Γ⁻(𝑣)}$ ƒ($\overrightarrow{𝑢𝑣}$)

Def. 15 Dada 𝑁 = (𝑉, 𝐸, 𝑐) una network y 𝓈, 𝓉 ∈ 𝑉,
una función ƒ : 𝐸 → ℝ es un flujo sii

1. 0 ≤ ƒ($\overrightarrow{𝑣𝑢}$) ≤ 𝑐($\overrightarrow{𝑣𝑢}$) ∀$\overrightarrow{𝑣𝑢}$ ∈ 𝐸 (feasability)
2. inƒ(𝑣) = outƒ(𝑣) ∀𝑣 ∈ 𝑉 − {𝓈, 𝓉} (conservación)
3. outƒ(𝓈) ≥ inƒ(𝓈) (𝓈 de source) (inƒ(𝓈) = 0)
4. inƒ(𝓉) ≥ outƒ(𝓉) (𝓉 de target) (outƒ(𝓉) = 0)

Prop. 1 Sean 𝑁 = (𝑉, 𝐸, 𝑐) una network y ƒ un flujo en 𝑁 de 𝓈 a 𝓉.
  outƒ(𝓈) = inƒ(𝓉)

Def. 16 Sean 𝑁 = (𝑉, 𝐸, 𝑐) una network y ƒ un flujo en 𝑁 de 𝓈 a 𝓉.
el valor de ƒ es:  
  𝓋(ƒ) = outƒ(𝓈) - inƒ(𝓈) = inƒ(𝓉) - outƒ(𝓉)

Teo. 2 Sean 𝑁 = (𝑉, 𝐸, 𝑐) una network y ƒ un flujo en 𝑁.  
Luego 𝓋(ƒ) = inƒ(𝓉) - outƒ(𝓉)

Def. 17 Sea 𝑁 = (𝑉, 𝐸, 𝑐) una network y ƒ un flujo en N de 𝓈 a 𝓉.
ƒ se dice maximal sii  
𝓋(ƒ) ≥ 𝓋(𝑔) ∀𝑔 flujo en 𝑁 de 𝓈 a 𝓉.

Def. cmp. (Corchete de Iverson) Sea 𝜁 una expresión booleana.
[𝜁] devuelve 1 si la condición es verdadera y 0 si es falsa.

Def. 18 Sean ƒ : 𝐸 → ℝ y 𝐴, 𝐵 ⊆ 𝑉. Definimos  
ƒ(𝐴, 𝐵) ≝ $∑_{\overrightarrow{𝑣𝑢}∈𝐸}$[𝑣 ∈ 𝐴] [𝑢 ∈ 𝐵]ƒ($\overrightarrow{𝑣𝑢}$

Lema 1 Sean ƒ, 𝑔 funciones sobre los lados
con ƒ($\overrightarrow{𝑣𝑢}$) ≤ 𝑔($\overrightarrow{𝑣𝑢}$) ∀$\overrightarrow{𝑣𝑢}$ ∈ 𝐸.  
Entonces ƒ(𝐴, 𝐵) ≤ 𝑔(𝐴, 𝐵) ∀𝐴, 𝐵 ⊆ 𝑉.

Def. 𝑁 = (𝑉, 𝐸, 𝑐) una network y 𝐴, 𝐵 ⊆ 𝑉. Definimos  
𝑐(𝐴, 𝐵) ≝ $∑_{\overrightarrow{𝑣𝑢}∈𝐸}$[𝑣 ∈ 𝐴] [𝑢 ∈ 𝐵]𝑐($\overrightarrow{𝑣𝑢}$)

Teo. 3 (Probar que flujo es maximal)
Sea ƒ un flujo sobre 𝑁 = (𝐺, 𝐸, 𝑐) de 𝓈 a 𝓉.  
Entonces 𝓋(ƒ) = 𝑐({𝓈} , 𝑉) ⇒ ƒ es maximal.

Alg. 2 Greedy para flujos

- Funcionamiento
  1. Inicializa el flujo en ƒ($\overrightarrow{𝑥𝑦}$) = 0 ∀$\overrightarrow{𝑥𝑦}$ ∈ 𝐸.
  2. Encuentra un camino no saturado de 𝓈 a 𝓉
      - es decir, un camino con flujo menor a la capacidad en cada lado.
      - Si el camino no existe, termina.
  3. Suma al flujo de cada lado en el camino el valor máximo que puede
    sumarse sin sobrepasar la capacidad de ningún lado.
  4. Regresa a 2.
- Propiedades:
  - Siempre devuelve un flujo
  - Su complejidad 𝑂(𝑚²), hace 𝑂(𝑚) iteraciones y cada iteración es 𝑂(𝑚).
  - No siempre devuelve flujo maximal.

\newpage

### Ford-Fulkerson

Def. 19 Un ƒ-camino aumentante es una sucesión de vertices $𝑣_{0}$, …, $𝑣_{𝑟}$  
tq $𝑣_{0}$ = 𝓈, $𝑣_{𝑟}$ = 𝓉, ∀𝑖 ∈ [0, 𝑟 − 1] y se cumple una de 2:

- $\overrightarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$ ∈ 𝐸 y ƒ($\overrightarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$) < 𝑐($\overrightarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$)
- $\overleftarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$ ∈ 𝐸 y ƒ($\overleftarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$) > 0

Teo. 4 Si ƒ es un flujo, 𝓋(ƒ) = 𝚟 y aumentamos ƒ con un ƒ-camino aumentante
con 𝜀, entonces lo que queda sigue siendo un flujo y su valor es 𝚟 + 𝜀.

Alg. 3 Ford-Fulkerson

- Funcionamiento
  1. Inicializa ƒ($\overrightarrow{𝑣𝑢}$) = 0 ∀$\overrightarrow{𝑣𝑢}$ ∈ 𝐸.
  2. Mientras exista un ƒ-camino aumentante desde 𝓈 hasta 𝓉:
      1. Encuentra ese camino $𝑣_{0}$…$𝑣_{𝑟}$ (con $𝑣_{0}$ = 𝓈, $𝑣_{𝑟}$ = 𝓉).
      2. Calcula el incremento para cada arista en el camino ($𝜀_{𝑖}$)
          - si se usa un lado forward, el margen es lo que falta para saturarlo
            - 𝑐($\overrightarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$) - ƒ($\overrightarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$)
          - si se usa un lado backward, el margen es lo que se ha usado
            - ƒ($\overleftarrow{𝑣_{𝑖}𝑣_{𝑖+1}}$)
      3. Determina el cuello de botella 𝜀 = min{$𝜀_{𝑖}$ ∀𝑖 : 0 < 𝑖 < 𝑟}.
      4. Actualiza ƒ sumando 𝜀 a cada arista en el camino.
  3. Si no existe un ƒ-camino aumentante, el flujo actual es el máximo posible.
- Propiedades
  - no siempre termina
  - si termina devuelve un flujo maximal

Def. 20 Sea 𝑁 = (𝑉, 𝐸, 𝑐) una network. Un corte es un conjunto 𝑆 ⊆ 𝑉
tal que 𝓈 ∈ 𝑆 y 𝓉 ∉ 𝑆.

Lema 3 Sea ƒ un flujo sobre una network 𝑁 con un corte 𝑆
entonces  
𝓋(ƒ) = ƒ(𝑆, 𝑆ᶜ) - ƒ(𝑆ᶜ, 𝑆)  
𝑆ᶜ = 𝑉 - 𝑆

Def. 21 La capacidad de un corte 𝑆 se define como Cap(𝑆) = 𝑐(𝑆, 𝑆ᶜ)
la suma de las capacidades de los vértices que van desde el corte hacia fuera.

Def. 22 Un corte 𝑆 es minimal si Cap(𝑆) ≤ Cap(𝑆') ∀𝑆' ∈ 𝑉.

### Max Flow, Min Cut

Teo. 5 Sea 𝑆 un corte sobre una network 𝑁 = (𝑉, 𝐸, 𝑐) con flujo ƒ.
Entonces:

- 𝓋(ƒ) ≤ Cap(𝑆).
- ƒ es maximal sii existe un corte minimal 𝑆 tal que 𝓋(ƒ) = Cap(𝑆)

#### Prueba Max Flow Min Cut

Lo vamos a hacer en 3 partes:

##### 𝓋(ƒ) ≤ Cap(𝑆)

Sabemos que 𝓋(ƒ) = ƒ(𝑆, 𝑆ᶜ) - ƒ(𝑆ᶜ, 𝑆)

ƒ(𝑆ᶜ, 𝑆) = $∑_{\overrightarrow{𝑣𝑢} ∈ 𝐸}$[𝑣 ∈ 𝑆ᶜ] [𝑢 ∈ 𝑆] ƒ($\overrightarrow{𝑣𝑢}$)

∵ ƒ($\overrightarrow{𝑣𝑢}$) ≥ 0 ∀$\overrightarrow{𝑣𝑢}$ ∈ 𝐸
  ⇒ ƒ(𝑆ᶜ, 𝑆) ≥ 0

⇒ 𝓋(ƒ) = ƒ(𝑆, 𝑆ᶜ) - ƒ(𝑆ᶜ, 𝑆) ≤ ƒ(𝑆, 𝑆ᶜ) ≤ 𝑐(𝑆, 𝑆ᶜ) = Cap(𝑆) ■

##### ∃ corte minimal 𝑆 : 𝓋(ƒ) = Cap(𝑆) ⇒ ƒ es maximal

Sean ƒ un flujo y 𝑆 un corte con 𝓋(ƒ) = Cap(𝑆)
Sea 𝑔 un flujo cualquiera

∵ 𝓋(𝑔) ≤ Cap(𝑆) y 𝓋(ƒ) = Cap(𝑆)  
⇒ 𝓋(𝑔) ≤ 𝓋(ƒ)

como 𝑔 un flujo cualquiera ⇒ 𝓋(𝑔) ≤ 𝓋(ƒ) ∀flujo 𝑔
⇒ ƒ es maximal ■

De regalo: 𝑆 es minimal  
Sea 𝑇 un corte cualquiera,  
∵ Cap(𝑇) ≥ 𝓋(ƒ) = Cap(𝑆)  
⇒ Cap(𝑇) ≥ Cap(𝑆) ∀corte 𝑇  
⇒ 𝑆 es minimal ■

##### ƒ flujo maximal ⇒ ∃corte minimal 𝑆 : 𝓋(ƒ) = Cap(𝑆) (de final) {#max-flow-proof-final}

Sea ƒ un flujo maximal

1. construyamos un corte 𝑆 en base a ƒ
    - 𝑆 = 𝓈 ∪ {𝑣 ∈ 𝑉 : ∃ƒ-camino aumentante entre 𝓈 y 𝑣}
      - 𝓉 ∉ 𝑆
        - ∵ ∃ƒ-camino aumentante entre 𝓈 y 𝑣
        - ⇒ (𝓉 ∈ 𝑆 ⇒ ∃ƒ-camino aumentante entre 𝓈 y 𝓉)
        - ⇒ (𝓉 ∈ 𝑆 ⇒ se puede aumentar el flujo ƒ)
        - ⇒ 𝓉 ∈ 𝑆 contradice ƒ maximal
        - ⇒ 𝓉 ∉ 𝑆
    - ∵ 𝓉 ∉ 𝑆 y 𝓈 ∈ 𝑆 ⇒ 𝑆 es un corte

2. ∵ 𝑆 es un corte ⇒ 𝓋(ƒ) = ƒ(𝑆, 𝑆ᶜ) - ƒ(𝑆ᶜ, 𝑆)
    1. Considerando el primer termino (Aristas que salen de 𝑆):
        - ƒ(𝑆, 𝑆ᶜ) = $∑_{\overrightarrow{𝑣𝑢} ∈ 𝐸}$[𝑣 ∈ 𝑆] [𝑢 ∉ 𝑆] ƒ($\overrightarrow{𝑣𝑢}$)
          - sea $\overrightarrow{𝑣𝑢}$ ∈ 𝐸 con 𝑣 ∈ 𝑆 y 𝑢 ∉ 𝑆
            - ∵ 𝑣 ∈ 𝑆 ⇒ ∃ƒ-camino aumentante entre 𝓈 y 𝑣
            - ∵ 𝑢 ∉ 𝑆 ⇒ ¬∃ƒ-camino aumentante entre 𝓈 y 𝑢
            - ∵ ∃$\overrightarrow{𝑣𝑢}$
              - ƒ($\overrightarrow{𝑣𝑢}$) < 𝑐($\overrightarrow{𝑣𝑢}$) ⇒ ∃ƒ-camino aumentante de 𝓈 a 𝑢 con 𝓈…𝑣𝑢
              - ∵ sabemos que ¬∃ƒ-camino aumentante de 𝓈 a 𝑢 con 𝓈…𝑣𝑢
                - ⇒ ƒ($\overrightarrow{𝑣𝑢}$) ≮ 𝑐($\overrightarrow{𝑣𝑢}$) ⇒ ƒ($\overrightarrow{𝑣𝑢}$) = 𝑐($\overrightarrow{𝑣𝑢}$)
                - ⇒ ƒ($\overrightarrow{𝑣𝑢}$) = 𝑐($\overrightarrow{𝑣𝑢}$) (∀$\overrightarrow{𝑣𝑢}$ ∈ 𝐸, 𝑣 ∈ 𝑆 𝑢 ∉ 𝑆)
        - ƒ(𝑆, 𝑆ᶜ) = $∑_{\overrightarrow{𝑣𝑢} ∈ 𝐸}$[𝑣 ∈ 𝑆] [𝑢 ∉ 𝑆] ƒ($\overrightarrow{𝑣𝑢}$)
          = $∑_{\overrightarrow{𝑣𝑢} ∈ 𝐸}$[𝑣 ∈ 𝑆] [𝑢 ∉ 𝑆] 𝑐($\overrightarrow{𝑣𝑢}$) = Cap(𝑆)
          - ƒ(𝑆, 𝑆ᶜ) = Cap(𝑆)
    2. Considerando el segundo termino (Aristas que entran a 𝑆):
        - ƒ(𝑆ᶜ, 𝑆) = $∑_{\overrightarrow{𝑣𝑢} ∈ 𝐸}$[𝑣 ∉ 𝑆] [𝑢 ∈ 𝑆] ƒ($\overrightarrow{𝑣𝑢}$)
          - Sea $\overrightarrow{𝑢𝑣}$ ∈ 𝐸 con 𝑣 ∉ 𝑆 y 𝑢 ∈ 𝑆
            - ∵ 𝑣 ∉ 𝑆 ⇒ ¬∃ƒ-camino aumentante entre 𝓈 y 𝑣
            - ∵ 𝑢 ∈ 𝑆 ⇒ ∃ƒ-camino aumentante entre 𝓈 y 𝑢
            - ∵ ∃$\overleftarrow{𝑣𝑢}$
              - ƒ($\overrightarrow{𝑢𝑣}$) > 0 ⇒ ∃ƒ-camino aumentante de 𝓈 a 𝑢 con 𝓈…($\overleftarrow{𝑣𝑢}$)
                - ∵ sabemos que ¬∃ƒ-camino aumentante de 𝓈 a 𝑢
                  - ⇒ ƒ($\overrightarrow{𝑢𝑣}$) ≯ 0 ⇒ ƒ($\overrightarrow{𝑢𝑣}$) = 0
                  - ⇒ ƒ($\overrightarrow{𝑢𝑣}$) = 0 (∀$\overrightarrow{𝑢𝑣}$ ∈ 𝐸, 𝑢 ∈ 𝑆 𝑣 ∉ 𝑆)
        - ƒ(𝑆ᶜ, 𝑆) = $∑_{\overrightarrow{𝑣𝑢} ∈ 𝐸}$[𝑣 ∉ 𝑆] [𝑢 ∈ 𝑆] ƒ($\overrightarrow{𝑣𝑢}$) = 0
          - ƒ(𝑆ᶜ, 𝑆) = 0
    3. ∵ ƒ(𝑆, 𝑆ᶜ) = Cap(𝑆), ƒ(𝑆ᶜ, 𝑆) = 0 y 𝓋(ƒ) = ƒ(𝑆, 𝑆ᶜ) - ƒ(𝑆ᶜ, 𝑆)
    ⇒ 𝓋(ƒ) = Cap(𝑆) - 0 = Cap(𝑆) ■

\newpage

### Edmonds-Karp

Def. 23 Un lado es (o se vuelve) crítico en un paso dado de Edmonds-Karp si
es usado para actualizar el flujo y satisface una de estas:

1. se usa en modo forward y se satura
2. se usa en modo backward y se vacía.

Cuando un lado se vuelve crítico, no puede volver a usarse (en esa dirección)
en el próximo paso;
si se satura, no puede enviarse más flujo forward;
si se vacía, no puede enviarse más flujo backward.

Def. 24 Dados 𝑣, 𝑢 ∈ 𝑉 en una network con flujo ƒ,
definimos $𝑑_{ƒ}$(𝑣, 𝑢) la distancia entre esos vértices relativa al flujo ƒ
como sigue:

$𝑑_{ƒ}$(𝑣, 𝑢) = 0 si 𝑢 = 𝑣  
$𝑑_{ƒ}$(𝑣, 𝑢) = ∞ si no existe ƒ-c.a. de 𝑣 a 𝑢  
$𝑑_{ƒ}$(𝑣, 𝑢) = min {longitudes de los ƒ-c.a. de 𝑣 a 𝑢}

#### Lema de las Distancias

Def. 25 Sea $ƒ_𝑘$ el flujo obtenido en la iteración 𝑘 de Edmonds-Karp.

Def. 26 $𝑑_𝑘$(𝑥) = $𝑑_{ƒ_𝑘}$(𝓈, 𝑥), $𝑏_𝑘$(𝑥) = $𝑑_{ƒ_𝑘}$(𝑥, 𝓉)

Teo. 6 Para todo 𝑥 ∈ 𝑉,

1) $𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥)
2) $𝑏_𝑘$(𝑥) ≤ $𝑏_{𝑘+1}$(𝑥)

Es decir, la longitud de los ƒ-c.a. que se obtienen
iterativamente con Edmonds-Karp nunca decrece.

Prueba:

\newpage

##### $𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥) {#distance-monotonicity}

Sea 𝐴 = {𝑥 ∈ 𝑉 : $𝑑_{𝑘+1}$(𝑥) < $𝑑_𝑘$(𝑥)}. Sup. 𝐴 ≠ ∅.  

Tomo 𝑥 ∈ 𝐴 : $𝑑_{𝑘+1}$(𝑥) = min{$𝑑_{𝑘+1}$(𝑦) : 𝑦 ∈ 𝐴}
(el elemento de 𝐴 con menor $𝑑_{𝑘+1}$)

∵ $𝑑_{𝑘+1}$(𝑥) < $𝑑_𝑘$(𝑥) ≤ ∞ y $𝑑_{𝑘+1}$(𝓈) = $𝑑_𝑘$(𝓈) = 0  
⇒ $𝑑_{𝑘+1}$(𝑥) < ∞ (≠∞) y 𝓈 ∉ 𝐴  
⇒ ∃$ƒ_{𝑘+1}$-c.a. entre 𝓈 y 𝑥,
y 𝑥 tiene un elemento inmediatamente anterior

Sea $𝑝_{𝑘+1}$ el menor $ƒ_{𝑘+1}$-c.a. entre 𝓈 y 𝑥, de longitud $𝑑_{𝑘+1}$(𝑥)
formando un camino $𝑝_{𝑘+1}$, de la forma 𝓈…𝑧𝑥,
con 𝑧 el elemento inmediatamente anterior de 𝑥

∵ $𝑝_{𝑘+1}$ es el camino de longitud mínima entre 𝓈 y 𝑥  
⇒ también es el camino de longitud mínima entre 𝓈 y todos los vertices intermedios  
⇒ $𝑑_{𝑘+1}$(𝑥) = $𝑑_{𝑘+1}$(𝑧) + 1 ⇒ $𝑑_{𝑘+1}$(𝑧) < $𝑑_{𝑘+1}$(𝑥)

∵ $𝑑_{𝑘+1}$(𝑧) < $𝑑_{𝑘+1}$(𝑥) y 𝑥 es el elemento de 𝐴 con menor $𝑑_{𝑘+1}$  
⇒ 𝑧 ∉ 𝐴 ⇒ $𝑑_𝑘$(𝑧) ≤ $𝑑_{𝑘+1}$(𝑧)

∵ $𝑑_𝑘$(𝑧) ≤ $𝑑_{𝑘+1}$(𝑧) < $𝑑_{𝑘+1}$(𝑥) < ∞  
⇒ $𝑑_𝑘$(𝑧) < ∞
⇒ ∃$ƒ_𝑘$-c.a. $𝑝_𝑘$ de longitud mínima entre 𝓈 y 𝑧 de la forma 𝓈…𝑧

En el paso 𝑘+1 está disponible el arco residual 𝑧𝑥,
veamos si lo está en el paso 𝑘  
hay 2 casos:

- si $\overrightarrow{𝑧𝑥}$ es un lado:
  - En principio, podríamos poner 𝑥 al final de $𝑝_𝑘$, pero si hago eso queda:
    - $𝑑_𝑘$(𝑥) ≤ $𝑑_𝑘$(𝑧) + 1 ≤ $𝑑_{𝑘+1}$(𝑧) + 1 = $𝑑_{𝑘+1}$(𝑥) ⇒ $𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥)
    - lo que es absurdo porque 𝑥 ∈ 𝐴
    - ⇒ no se puede poner 𝑥 al final de $𝑝_𝑘$ ⇒ $ƒ_𝑘$($\overrightarrow{𝑧𝑥}$) = 𝑐($\overrightarrow{𝑧𝑥}$)
  - Pero en $𝑝_{𝑘+1}$ está disponible el lado $\overrightarrow{𝑧𝑥}$
    - ∵ no lo puedo usar ahora ⇒
    - debió haberse desocupado en este paso (𝑘)
    - ⇒ para pasar de $ƒ_𝑘$ a $ƒ_{𝑘+1}$ lo usé backwards
    - ∵ no se puede recorrer el mismo vértice 2 veces, 𝑥 va antes que 𝑧
    - ⇒ $𝑝_𝑘$ es de la forma 𝓈…$\overleftarrow{𝑥𝑧}$…𝓉
    - ∵ en EK el uso de un vértice 𝑦 y en un paso 𝑗 siempre es en $𝑑_𝑗$(𝑦)
    - ⇒ $𝑑_𝑘$(𝑧) = $𝑑_𝑘$(𝑥) + 1
    - ∵ $𝑑_𝑘$(𝑧) = $𝑑_𝑘$(𝑥) + 1 > $𝑑_{𝑘+1}$(𝑥) + 1 = $𝑑_{𝑘+1}$(𝑧) + 2 ≥ $𝑑_𝑘$(𝑧) + 2
    - ⇒ $𝑑_𝑘$(𝑧) > $𝑑_𝑘$(𝑧) + 2 (ABSURDO)
- si $\overrightarrow{𝑥𝑧}$ es un lado:
  - En principio, podríamos poner 𝑥 al final de $𝑝_𝑘$, pero si hago eso queda:
    - $𝑑_𝑘$(𝑥) ≤ $𝑑_𝑘$(𝑧) + 1 ≤ $𝑑_{𝑘+1}$(𝑧) + 1 = $𝑑_{𝑘+1}$(𝑥) ⇒ $𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥)
    - lo que es absurdo porque 𝑥 ∈ 𝐴
    - ⇒ no se puede poner 𝑥 al final de $𝑝_𝑘$ ⇒ $ƒ_𝑘$($\overrightarrow{𝑥𝑧}$) = 0
  - Pero en $𝑝_{𝑘+1}$ está el lado $\overleftarrow{𝑧𝑥}$
    - ∵ no lo puedo usar ahora
    - ⇒ debió haber recibido flujo en este paso (𝑘)
    - ⇒ para pasar de $ƒ_𝑘$ a $ƒ_{𝑘+1}$ lo usé forwards
    - ∵ no se puede recorrer el mismo vértice 2 veces, 𝑥 va antes que 𝑧
    - ⇒ $𝑝_𝑘$ es de la forma 𝓈…𝑥𝑧…𝓉
    - ∵ en EK el uso de un vértice 𝑦 y en un paso 𝑗 siempre es en $𝑑_𝑗$(𝑦)
    - ⇒ $𝑑_𝑘$(𝑧) = $𝑑_𝑘$(𝑥) + 1
    - ∵ $𝑑_𝑘$(𝑧) = $𝑑_𝑘$(𝑥) + 1 > $𝑑_{𝑘+1}$(𝑥) + 1 = $𝑑_{𝑘+1}$(𝑧) + 2 ≥ $𝑑_𝑘$(𝑧) + 2
    - ⇒ $𝑑_𝑘$(𝑧) > $𝑑_𝑘$(𝑧) + 2 (ABSURDO)

En ambos casos llego a un absurdo que viene de suponer que 𝐴 ≠ ∅  
⇒ 𝐴 = ∅ y finalmente $𝑑_𝑘$(𝑥) ≤ $𝑑_{𝑘+1}$(𝑥)

##### $𝑏_𝑘$(𝑥) ≤ $𝑏_{𝑘+1}$(𝑥) {#backward-distance-monotonicity}

Sea 𝐴 = {𝑦 ∈ 𝑉 ∶ $𝑏_{𝑘+1}$(𝑦) < $𝑏_𝑘$(𝑦)} },

Por el absurdo, sup. 𝐴 ≠ ∅.

tomo 𝑥 ∈ 𝐴 : $𝑏_{𝑘+1}$(𝑥) = min{$𝑏_{𝑘+1}$(𝑦) : 𝑦 ∈ 𝐴}
(𝑥 es el elemento de 𝐴 con menor $𝑏_{𝑘+1}$)

∵ $𝑏_𝑘$(𝓉) = $𝑏_{𝑘+1}$(𝓉) = 0  
  ⇒ 𝓉 ∉ 𝐴
  ⇒ 𝑥 ≠ 𝓉  
∵ 𝑥 ∈ 𝐴
  ⇒ $𝑏_{𝑘+1}$(𝑥) < $𝑏_𝑘$(𝑥) ≤ ∞
  ⇒ ∃$ƒ_{𝑘+1}$-c.a. entre 𝑥 y 𝓉

Sea $𝑝_{𝑘+1}$ un $ƒ_{𝑘+1}$-c.a. de longitud mínima desde 𝑥 hasta 𝓉,  
𝑧 vértice inmediatamente posterior a 𝑥 en dicho camino ($𝑝_{𝑘+1}$ ∶ 𝑥𝑧…𝓉).

∵ $𝑝_{𝑘+1}$ es un $ƒ_{𝑘+1}$-c.a. de longitud mínima
  ⇒ $𝑏_{𝑘+1}$(𝑧) = $𝑏_{𝑘+1}$(𝑥) − 1.

∵ $𝑏_{𝑘+1}$(𝑧) < $𝑏_{𝑘+1}$(𝑥) y 𝑥 es el mínimo en 𝐴  
  ⇒ 𝑧 ∉ 𝐴.  
  ⇒ su distancia no disminuyó entre los pasos 𝑘 y 𝑘 + 1:  
    $𝑏_𝑘$(𝑧) ≤ $𝑏_{𝑘+1}$(𝑧).

Por hipótesis: (𝑥 ∈ 𝐴) $𝑏_𝑘$(𝑥) > $𝑏_{𝑘+1}$(𝑥)  
∵ $𝑏_{𝑘+1}$(𝑧) = $𝑏_{𝑘+1}$(𝑥) − 1  
  ⇒ $𝑏_𝑘$(𝑥) > $𝑏_{𝑘+1}$(𝑧) + 1  
∵ (𝑧 ∉ 𝐴) $𝑏_𝑘$(𝑧) ≤ $𝑏_{𝑘+1}$(𝑧)  
  ⇒ $𝑏_𝑘$(𝑥) > $𝑏_{𝑘+1}$(𝑧) + 1 ≥ $𝑏_𝑘$(𝑧) + 1  
  ⇒ $𝑏_𝑘$(𝑥) > $𝑏_𝑘$(𝑧) + 1

∵ $𝑏_𝑘$(𝑥) > $𝑏_𝑘$(𝑧) + 1  
  ⇒ $\overrightarrow{𝑥𝑧}$ no estaba disponible en el paso 𝑘, de lo contrario,  
    la distancia mínima $𝑏_𝑘$(𝑥) sería a lo sumo $𝑏_𝑘$(𝑧) + 1.

Pero, $\overrightarrow{𝑥𝑧}$ sí está disponible en paso 𝑘+1 (pues 𝑧 es el sucesor de 𝑥 en $𝑝_{𝑘+1}$).  
∵ no estuvo disponible en el paso 𝑘 y sí en el 𝑘 + 1  
⇒ el flujo fue en la dirección opuesta ($\overrightarrow{𝑧𝑥}$) durante el aumento de flujo de $ƒ_𝑘$ a $ƒ_{𝑘+1}$.

∵ EK usa siempre el camino aumentante de longitud mínima (BFS)  
⇒ el camino que se usó en el paso 𝑘 para ir de 𝓈 a 𝓉 y que contenía a $\overrightarrow{𝑧𝑥}$
era un camino de distancia mínima.  
⇒ en es camino, 𝑧 estaba a una unidad más de distancia de 𝓉 que 𝑥: $𝑏_𝑘$(𝑧) = $𝑏_𝑘$(𝑥) + 1.

$𝑏_𝑘$(𝑥) > $𝑏_𝑘$(𝑧) + 1 = ($𝑏_𝑘$(𝑥) + 1) + 1 = $𝑏_𝑘$(𝑥) + 2  
Esto nos lleva a la contradicción 0 > 2.  
⇒ el conjunto 𝐴 no es vacío es falsa.  
⇒ $𝑏_𝑘$(𝑥) ≤ $𝑏_{𝑘+1}$(𝑥) para todo vértice 𝑥 ■

\newpage

#### Complejidad de Edmonds-Karp

Teo. 7 Edmonds-Karp siempre termina y opera con complejidad 𝑂(𝑛𝑚²).

$𝑛 = |𝑉|, 𝑚 = |𝐸|$

Prueba:

EK encuentra un camino aumentante de 𝓈 a 𝓉 y
aumenta el flujo a lo largo de este,
esto lo hace hasta que no encuentra más caminos aumentantes.

Por lo tanto, su complejidad viene dada por:  
$$cmp(EK) = (cmp(encontrar\ ca) + cmp(aumentar\ flujo)) \times \# ca$$

$cmp(encontrar\ ca) = cmp(BFS) = 𝑂(𝑚)$

∵ BFS solo añade a la cola vértices no descubiertos  
⇒ el camino tiene a lo sumo 𝑛 vértices  
∵ hay que recorrerlo 1 o 2 veces dependiendo de implementación  
⇒ $cmp(aumentar\ flujo) = 𝑂(𝑛)$

⇒ $cmp(EK) = (𝑂(𝑛) + 𝑂(𝑚)) \times \# ca$

∵ solo en una componente conexa de 𝓈 ~ 𝓉 se puede transportar flujo  
  ⇒ 𝑛 - 1 ≤ 𝑚 (con 𝑛 - 1 = 𝑚 solo si Δ(𝑁) = 2)
  ⇒ 𝑂(𝑛) ≤ 𝑂(𝑚)

⇒ $cmp(EK) = 𝑂(𝑚) \times \# ca$

Cantidad de caminos aumentantes:  

∵ 𝜀 es la capacidad mínima residual de todos las aristas en un camino aumentante

⇒ en cada camino aumentante hay al menos una arista que se vuelve crítica  
⇒ cantidad de ca ≈ 𝑚 * veces que una arista puede volverse crítica (≤)

\newpage

Vamos a ver como se puede volver crítica una arista  

- El lado 𝑥𝑧 se satura en el paso 𝑘  
  - ⇒ para pasar de $ƒ_𝑘$ a $ƒ_{𝑘+1}$ usé un $ƒ_𝑘$-c.a. de la forma 𝓈…𝑥𝑧…𝓉
  - ∵ EK
    - ⇒ es el camino de menor longitud
    - ⇒ también es el camino de menor longitud entre 𝓈, 𝑥 y 𝑧
    - ⇒ $𝑑_𝑘(𝑧) = 𝑑_𝑘(𝑥) + 1$
  - Veamos como puede volver 𝑥𝑧 a ser crítica en un paso 𝑗 > 𝑘
    - se usa backwards en 𝑗 y se vacía
    - se usa backwards en 𝑖 entre 𝑘 y 𝑗 para volver a saturarse en 𝑗
      - ⇒ tiene que usarse backwards en un paso posterior a 𝑘  
        ⇒ ∃𝑖 : 𝑘 < 𝑖 ≤ 𝑗 tq 𝑥𝑧 se usa backwards en 𝑖
        - para pasar de $ƒ_𝑖$ a $ƒ_{𝑖+1}$ uso un $ƒ_𝑖$-c.a. de la forma 𝓈…$\overleftarrow{𝑧𝑥}$…𝓉
          - ⇒ $𝑑_𝑖$(𝑥) = $𝑑_𝑖$(𝑧) + 1
            - ∵ $𝑑_𝑘$(𝑥) ≤ $𝑑_𝑖$(𝑥), $𝑑_𝑘$(𝑧) ≤ $𝑑_𝑖$(𝑧), (por [Lema de Distancias](<#theorem-6>))
              - $𝑑_𝑘$(𝑥) + 1 = $𝑑_𝑘$(𝑧), $𝑑_𝑖$(𝑧) + 1 = $𝑑_𝑖$(𝑥)
              - ⇒ $𝑑_𝑘$(𝑥) + 1 = $𝑑_𝑘$(𝑧) ≤ $𝑑_𝑖$(𝑧) = $𝑑_𝑖$(𝑥) - 1
              - ⇒ $𝑑_𝑘$(𝑥) + 1 ≤ $𝑑_𝑖$(𝑥) - 1
              - ⇒ $𝑑_𝑘$(𝑥) + 2 ≤ $𝑑_𝑖$(𝑥)
            - ∵ $𝑑_𝑗$(𝓉) ≥ $𝑑_𝑖$(𝓉), $𝑏_𝑖$(𝑥) ≥ $𝑏_𝑘$(𝑥) (por [lema de distancias](<#theorem-6>))
            - $𝑑_𝑗$(𝓉) ≥ $𝑑_𝑖$(𝓉) = $𝑑_𝑖$(𝑥) + $𝑏_𝑖$(𝑥) ≥ $𝑑_𝑘$(𝑥) + 2 + $𝑏_𝑖$(𝑥)
              ≥ $𝑑_𝑘$(𝑥) + 2 + $𝑏_𝑘$(𝑥) = $𝑑_𝑘$(𝓉) + 2
            - ⇒ $𝑑_𝑗$(𝓉) ≥ $𝑑_𝑘$(𝓉) + 2
- El lado 𝑥𝑧 se vacía en el paso 𝑘
  - ⇒ para pasar de $ƒ_𝑘$ a $ƒ_{𝑘+1}$ usé un $ƒ_𝑘$-ca de la forma 𝓈…$\overleftarrow{𝑧𝑥}$…𝓉
  - ∵ EK
    - ⇒ es el camino de menor longitud
    - ⇒ también es el camino de menor longitud entre 𝓈, 𝑥 y 𝑧
    - ⇒ $𝑑_𝑘(𝑥) = 𝑑_𝑘(𝑧) + 1$
  - Veamos como puede volver 𝑥𝑧 a ser crítica en un paso 𝑗 > 𝑘
    - se usa forwards en 𝑗 y se satura
    - se usa forwards en 𝑖 entre 𝑘 y 𝑗 para volver a vaciarse en 𝑗
      - ⇒ ∃𝑖 : 𝑘 < 𝑖 ≤ 𝑗 tq 𝑥𝑧 se usa forwards en 𝑖
        - para pasar de $ƒ_𝑖$ a $ƒ_{𝑖+1}$ uso un $ƒ_𝑖$-ca de la forma 𝓈…𝑥𝑧…𝓉
        - ⇒ $𝑑_𝑖$(𝑧) = $𝑑_𝑖$(𝑥) + 1
          - ∵ $𝑑_𝑘$(𝑥) ≤ $𝑑_𝑖$(𝑥), $𝑑_𝑘$(𝑧) ≤ $𝑑_𝑖$(𝑧), (por [Lema de Distancias](<#theorem-6>))
          - $𝑑_𝑘$(𝑧) + 1 = $𝑑_𝑘$(𝑥), $𝑑_𝑖$(𝑥) = $𝑑_𝑖$(𝑧) - 1
          - ⇒ $𝑑_𝑘$(𝑥) ≤ $𝑑_𝑖$(𝑥)
          - ⇒ $𝑑_𝑘$(𝑧) + 1 ≤ $𝑑_𝑖$(𝑧) - 1
          - ⇒ $𝑑_𝑘$(𝑧) + 2 ≤ $𝑑_𝑖$(𝑧)
          - ∵ $𝑑_𝑗$(𝓉) ≥ $𝑑_𝑖$(𝓉), $𝑏_𝑖$(𝑧) ≥ $𝑏_𝑘$(𝑧) (por [lema de distancias](<#theorem-6>))
            - $𝑑_𝑗$(𝓉) ≥ $𝑑_𝑖$(𝓉) = $𝑑_𝑖$(𝑧) + $𝑏_𝑖$(𝑧) ≥ $𝑑_𝑘$(𝑧) + 2 + $𝑏_𝑖$(𝑧)
            ≥ $𝑑_𝑘$(𝑧) + 2 + $𝑏_𝑘$(𝑧) = $𝑑_𝑘$(𝓉) + 2
- En ambos casos llego a que para que una arista pueda volver a hacerse crítica,
  la distancia entre 𝓈 y 𝓉 debe aumentar al menos en $2$
  - ∵ esta distancia está siempre entre $1$ y 𝑛  
    ⇒ esto puede pasar a lo sumo $\frac{𝑛}{2}$ veces (𝑂(𝑛))  
    ⇒ $\# ca ≈ \frac{𝑚𝑛}{2} = 𝑂(𝑛𝑚)$

$\because cmp(EK) = 𝑂(𝑚) \times \# ca$  
$\implies cmp(EK) = 𝑂(𝑚) \times 𝑂(𝑛𝑚)$  
$cmp(EK) = 𝑂(𝑛𝑚²)$ ■

\newpage

### Dinitz

Def. 27 Un network por niveles es un network con $𝑉_𝑖$ ⊆ 𝑉, 0 ≤ 𝑖 ≤ 𝑟, tales que:

- $𝑉_𝑖$ ∩ $𝑉_𝑗$ = ∅
- 𝑉 = $∪^{𝑟}_{𝑖=0}$ $𝑉_𝑖$
- 𝐸 ⊆ $∪^{𝑟−1}_{𝑖=0}$ ($𝑉_𝑖$ × $𝑉_{𝑖+1}$)

Def. 28 Dado un flujo ƒ sobre un network 𝑁 = (𝑉, 𝐸, 𝑐),
definimos el network auxiliar (relativo a ƒ) como el network por niveles dado por:

- 𝑟 = $𝑑_ƒ$(𝓈, 𝓉)
- $𝑉_0$ = {𝓈}
- $𝑉_𝑟$ = {𝓉}
- $𝑉_𝑖$ = {𝑥 : $𝑑_ƒ$(𝓈, 𝑥) = 𝑖} donde 0 < 𝑖 < 𝑟.
- $𝐸_{aux} = \{(𝑥, 𝑦) : ∃𝑖 : 𝑥∈𝑉_𝑖, 𝑦∈𝑉_{𝑖+1} ∧ ((\overrightarrow{𝑥𝑦} ∈ 𝐸 ∧ ƒ(\overrightarrow{𝑥𝑦}) < 𝑐(\overrightarrow{𝑥𝑦})) ∨ (\overrightarrow{𝑦𝑥} ∈ 𝐸 ∧ ƒ(\overrightarrow{𝑦𝑥}) > 0))\}$

Def. 29 Un flujo en un network 𝑁 = (𝑉, 𝐸, 𝑐) se dice bloqueante si,
al querer correr greedy a partir de ese flujo, el flujo no puede aumentarse.

#### Distancia en NAs

Teo. 8 La distancia entre 𝓈 y 𝓉 aumenta entre networks auxiliares consecutivos.

Es decir, salvo en el último network auxiliar, donde no llegamos a 𝓉 y la
distancia entre 𝓈 y 𝓉 es infinita, la cantidad de niveles de un network
auxiliar es menor que la cantidad de niveles de cualquier network auxiliar
posterior.

Prueba:

Sean 𝑁𝐴 y 𝑁𝐴' dos networks auxiliares consecutivos.  
Sea ƒ el flujo inmediatamente anterior a construir 𝑁𝐴
y ƒ' el flujo inmediatamente anterior a 𝑁𝐴'.  
Es decir, 𝑁𝐴 se construye usando ƒ y 𝑁𝐴' usando ƒ'.

Definimos 𝑑(𝑥) = $𝑑_ƒ$(𝓈, 𝑥) y 𝑑'(𝑥) = $𝑑_{ƒ}'$(𝓈, 𝑥).  
Por Edmonds-Karp, 𝑑(𝑥) ≤ 𝑑'(𝑥) para todo 𝑥.  
Queremos probar que 𝑑(𝓉) < 𝑑'(𝓉).

Si 𝓉 no está en 𝑁𝐴', entonces 𝑑'(𝓉) = ∞ > 𝑑(𝓉) y terminamos.

Sup. entonces que 𝓉 ∈ 𝑁𝐴'.  
⇒ Existe un camino dirigido 𝑥₀𝑥₁…𝑥ᵣ entre 𝓈 y 𝓉 en 𝑁𝐴'.

Este camino no puede estar en 𝑁𝐴:  
si estuviera, al pasar de ƒ a ƒ' habríamos saturado al menos uno de sus lados,
porque para terminar de construir 𝑁𝐴 se saturan todos sus caminos.
(al pasar de ƒ a ƒ' mediante un flujo bloqueante en 𝑁𝐴,
todo camino de 𝓈 a 𝓉 en 𝑁𝐴 debe tener al menos un lado saturado)  
Ese lado ya no podría estar en 𝑁𝐴'.

Entonces ocurre uno de estos casos:

1. Algún vértice 𝑥ᵢ no está en 𝑁𝐴.
2. Todos los vértices 𝑥ᵢ están en 𝑁𝐴, pero falta algún lado
   $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$.

\newpage

##### Caso 1: algún vértice 𝑥ᵢ no está en 𝑁𝐴

∵ 𝓉 está en 𝑁𝐴 ⇒ 𝑥ᵢ ≠ 𝓉.  

En la construcción de 𝑁𝐴 por BFS,
se incluyen todos los vértices distintos de 𝓉 cuya distancia es menor que 𝑑(𝓉).

∵ 𝑥ᵢ no está en 𝑁𝐴 ⇒ 𝑑(𝓉) ≤ 𝑑(𝑥ᵢ).  
Además, por [Lema de las Distancias](<#theorem-6>), 𝑑(𝑥ᵢ) ≤ 𝑑'(𝑥ᵢ).

Sea 𝑥₀…𝑥ᵢ…𝓉 un camino en 𝑁𝐴' (por niveles)

∵ 𝑥ᵢ ≠ 𝓉 ⇒ 𝑑'(𝑥ᵢ) < 𝑑'(𝓉).  
⇒ 𝑑(𝓉) ≤ 𝑑(𝑥ᵢ) ≤ 𝑑'(𝑥ᵢ) < 𝑑'(𝓉)

Así, 𝑑(𝓉) < 𝑑'(𝓉).

##### Caso 2: todos los vértices están en 𝑁𝐴, pero falta un lado

Sea 𝑖 el primer índice para el cual falta $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$.  
Sean 𝑏(𝑥) = $𝑑_ƒ$(𝑥, 𝓉) y 𝑏'(𝑥) = $𝑑_{ƒ}'$(𝑥, 𝓉).  
Por [Lema de las Distancias](<#theorem-6>), 𝑑(𝑥ᵢ₊₁) ≤ 𝑑'(𝑥ᵢ₊₁) y 𝑏(𝑥) ≤ 𝑏'(𝑥).

∵ 𝑥₀…𝑥ᵢ es un camino tanto en 𝑁𝐴 como en 𝑁𝐴'  
⇒ el nivel de 𝑥ᵢ es el mismo en ambos ⇒ 𝑑(𝑥ᵢ) = 𝑑'(𝑥ᵢ)

###### Subcaso A

Sup. 𝑑(𝑥ᵢ₊₁) < 𝑑'(𝑥ᵢ₊₁)

∵ 𝑥ᵢ₊₁ está en un camino de 𝓈 a 𝓉 en tanto en 𝑁𝐴 como en 𝑁𝐴',
⇒ 𝑑(𝓉) ≤ 𝑑(𝑥ᵢ₊₁) + 𝑏(𝑥ᵢ₊₁) (análogamente para 𝑑' y 𝑏').  
⇒ 𝑑(𝓉) ≤ 𝑑(𝑥ᵢ₊₁) + 𝑏(𝑥ᵢ₊₁)
       ≤ 𝑑(𝑥ᵢ₊₁) + 𝑏'(𝑥ᵢ₊₁)
       < 𝑑'(𝑥ᵢ₊₁) + 𝑏'(𝑥ᵢ₊₁)
       = 𝑑'(𝓉)

⇒ 𝑑(𝓉) < 𝑑'(𝓉).

###### Subcaso B

Sup. 𝑑(𝑥ᵢ₊₁) = 𝑑'(𝑥ᵢ₊₁)

La porción inicial 𝑥₀…𝑥ᵢ sí está en 𝑁𝐴.  
∵ 𝑁𝐴 es un network por niveles, digamos que 𝑥ᵢ está en el nivel 𝑖
⇒ 𝑑(𝑥ᵢ) = 𝑖.  
∵ en 𝑁𝐴 está $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$ ⇒ 𝑑(𝑥ᵢ₊₁) = 𝑑'(𝑥ᵢ₊₁) = 𝑖 + 1
Así, 𝑥ᵢ está en el nivel 𝑖 y 𝑥ᵢ₊₁ en el nivel 𝑖 + 1.

El lado opuesto $\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$ no puede estar en 𝑁𝐴,
porque iría de un nivel mayor a uno menor.

Como los niveles permiten el lado $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$
pero este no está en 𝑁𝐴, ocurre una de estas situaciones:

1. $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$ pertenece al network original y está saturado bajo ƒ.

    ∵ $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$ está en 𝑁𝐴'
    ⇒ tuvo que haber sido desaturado al pasar de ƒ a ƒ'  
    ⇒ hubo que usar el lado backwards  
    ⇒ eso requiere que $\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$ estuviera en 𝑁𝐴, contradicción.

2. $\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$ pertenece al network original y está vacío bajo ƒ.

    ∵ $\overrightarrow{𝑥ᵢ𝑥ᵢ₊₁}$ está en 𝑁𝐴'  
    ⇒ ƒ($\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$) = 0 y ƒ'($\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$) > 0  
    ⇒ al pasar de ƒ a ƒ', se tiene que haber enviado flujo por $\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$  
    ⇒ $\overrightarrow{𝑥ᵢ₊₁𝑥ᵢ}$ tendría que estar en 𝑁𝐴, contradicción.  

El subcaso B es imposible.  
En todos los casos posibles resulta 𝑑(𝓉) < 𝑑'(𝓉). ■

\newpage

#### Complejidad de Dinitz

Teo. 9 La complejidad de Dinitz, tanto en su versión original como occidental es 𝑂(𝑛²𝑚)

Prueba:

$$
cmp(Dinitz) = cmp(Even) = (cmp(hallar\ blocking\ flow) + cmp(construir\ 𝑁𝐴\ con\ BFS)) \times \#𝑁𝐴s
$$

∵ el nivel de 𝓉 aumenta en 𝑁𝐴s sucesivos
⇒ hay a lo sumo 𝑂(𝑛) 𝑁𝐴s

$$
cmp(Dinitz) = cmp(Even) = (cmp(hallar\ blocking\ flow) + 𝑂(𝑚)) \times 𝑂(𝑛)
$$

Complejidad de hallar blocking flow:

##### Dinitz OG

En esta versión, se hace PODAR, que asegura que la 𝑁𝐴
tenga la propiedad de que para todo vértice haya al menos un lado saliente
hacia el siguiente nivel.  
⇒ el DFS encuentra un camino de 𝓈 a 𝓉 sin hacer backtracking (retrocesos).

- PODAR:
  - funcionamiento de PODAR:
    - va revisando los vertices desde los niveles superiores para abajo:
      - si el vertice tiene aristas salientes no hace nada
      - si no tiene aristas salientes, borra el vértice y sus aristas entrantes
  - Complejidad de PODAR:
    - Borrar un vértice y sus lados
      - Se hace a lo sumo una vez por vértice
      - Su complejidad es 𝑂(𝑑(𝑥)).
      - Para todos los vertices = $Σ_{𝑥∈𝑉}$ 𝑑(𝑥) = 𝑂(𝑚)
- Caminos:
  - Encontrar y aumentar caminos:
    - ∵ hay a lo sumo 𝑛 niveles
    - ∵ para aumentar el flujo se recorre el camino 2 veces.
      (encontrar camino y aumentar flujo)
      - ⇒ aumentar el flujo en un camino es 𝑂(𝑛)
  - Caminos aumentantes por fase:
    - ∵ cada camino aumentante satura (al menos) una arista
    - ∵ cada 𝑁𝐴 tiene a lo sumo 𝑚 aristas
      - ⇒ se puede saturar como máximo 𝑚 aristas antes de quedarse sin red.
    - ⇒ tendré 𝑂(𝑚) caminos aumentantes por fase.
  - Complejidad de aumentar todos los flujos: 𝑂(𝑛 × 𝑚).
- Complejidad de encontrar blocking flow:
  - $cmp(PODAR) + cmp(caminos) = 𝑂(𝑚) + 𝑂(𝑛𝑚) = 𝑂(𝑛𝑚)$

$\because cmp(Dinitz) = (𝑂(𝑚) + cmp(hallar\ blocking\ flow)) \times 𝑂(𝑛)$  
$\implies cmp(Dinitz) = (𝑂(𝑚)+ 𝑂(𝑛𝑚)) × 𝑂(𝑛)$  
$cmp(Dinitz) = 𝑂(𝑛𝑚) × 𝑂(𝑛)$  
$cmp(Dinitz) = 𝑂(𝑛²𝑚)$

\newpage

##### Dinitz-Even

La versión de Even simplifica el proceso al no realizar la poda proactiva,
permitiendo que el DFS realice backtracking, pero eliminando el lado (o vértice)
inmediatamente después de retroceder por él para "guardar" esa información.

```ada
-- s = source, t = target
g:=0
STOPFLAG:=1         -- para saber cuando parar
WHILE (STOPFLAG)    -- while externo
  p := [s], x := s  -- Inicialización inicial de x y del camino p
  WHILE (x != t)    -- while interno
    IF Γ+(x) != ∅ THEN AVANZAR(x)
    ELSE IF (x != s) THEN RETROCEDER(x)
    ELSE STOPFLAG=0
  IF (x == t) THEN INCREMENTAR
RETURN(g)
```

- Análisis por Palabras (𝐴, 𝑅, 𝐼):
  - La ejecución se modela como una sucesión de operaciones:
    - Avanzar (𝐴)
      - Elegimos un vecino y de $Γ^+(x)$, agregamos $\vec{xy}$ al camino y cambiamos $x = y$.
        - Sólo si $Γ^+(x)$ no es vacio.
    - Retroceder (𝑅):
      - Tomamos $z$ el vértice anterior a $x$ en la pila,
        borramos $\vec{zx}$ del camino y del network auxiliar, y hacemos $x = z$.
      - borra un lado porque si retrocediste ⇒ llegaste a un vértice sin vecinos
    - Incrementar flujo (𝐼):
      - Una vez construido el camino, calculamos cuanto se puede mandar por el,
        mandamos eso y borramos del network cualquier lado que haya sido saturado.
    - Se analizan subpalabras de la forma 𝐴…𝐴𝑋, donde 𝑋 es 𝑅 o 𝐼.
- Análisis del Flujo Bloqueante (𝑂(𝑛𝑚)):
  1. Cantidad de palabras:
      Cada palabra termina en una operación (𝑅 o 𝐼)
      que borra permanentemente al menos un lado del 𝑁𝐴.
      Por lo tanto, hay a lo sumo 𝑂(𝑚) palabras.
  2. Complejidad de cada palabra:
      - Cada operación 𝐴 y 𝑅 es 𝑂(1).
      - La operación 𝐼 recorre el camino para aumentar flujo y borrar lados,
        lo cual es 𝑂(𝑛).
      - Como cada palabra puede tener a lo sumo 𝑛 avances (niveles del 𝑁𝐴)
        antes de un 𝑅 o 𝐼, la complejidad de cada palabra es 𝑂(𝑛).
- Conclusión:  
  $cmp(hallar\ blocking\ flow) = 𝑂(\# palabras) \times cmp(palabra)$  
  $cmp(hallar\ blocking\ flow) = 𝑂(𝑚) \times 𝑂(𝑛) = 𝑂(𝑛𝑚)$  
  $cmp(hallar\ blocking\ flow) = 𝑂(𝑛𝑚)$

$\because cmp(Even) = (𝑂(𝑚) + cmp(hallar\ blocking\ flow)) \times 𝑂(𝑛)$  
$\implies cmp(Even) = (𝑂(𝑚)+ 𝑂(𝑛𝑚)) × 𝑂(𝑛)$  
$cmp(Dinitz) = 𝑂(𝑛𝑚) × 𝑂(𝑛)$  
$cmp(Dinitz) = 𝑂(𝑛²𝑚)$
■

\newpage

### Wave (Tarjan)

En Dinitz, el invariante de las funciones parciales 𝑔 obtenidas
durante la construcción del flujo bloqueante en un 𝑁𝐴 era "ser flujo",
y el algoritmo se detenía cuando 𝑔 era bloqueante.

En Wave, es al revés:  
el invariante es que 𝑔 sea bloqueante y nos detenemos cuando 𝑔 sea un flujo.

Def. 30 (Operación push) hacer push en un vértice 𝑥,
  consiste en empujar cierta cantidad de flujo desde 𝑥
  hacia todos sus vecinos de Γ⁺(𝑥).

Def. 31 (Operación pull) hacer pull en un vértice 𝑥
  consiste en enviar flujo desde todos los vecinos de Γ⁻(𝑥) hacia 𝑥.

#### Funcionamiento mediante "olas"

1. **Inicialización:**
  Consiste en incrementar el valor de 𝑔 bloqueándolo inmediatamente.
  Esto se hace mandando desde 𝓈 hacia cada uno de sus vecinos
  todo el flujo que permitan las capacidades de los lados correspondientes.
  Esto bloquea a 𝑔, pero lo que queda no es un flujo:
  todos los vecinos de 𝓈 (los vértices del nivel 1) quedan con
  flujo entrante y nada saliente (están desbalanceados).

2. **Balanceo forward (FB):**
  Intentamos balancear los vértices desbalanceados
  haciendo push en cada uno de ellos y en sus vecinos sucesivamente hacia 𝓉.
  A esta operación Tarjan la llama forward balance (FB).
  Como empezamos desde 𝓈 y no desde el vértice de menor capacidad,
  puede ocurrir que no podamos balancear un vértice porque
  sus lados salientes se saturen. A estos vértices
  que no pueden enviar más flujo hacia adelante los marcamos como
  "bloqueados" (𝑩(𝑥) = 1).

3. **Balanceo backward (BB):**
  ¿Qué hacemos con los vértices bloqueados y desbalanceados?
  Lo único posible es devolver flujo a uno o más de los vértices
  que les enviaron flujo originalmente. A esta operación Tarjan la denomina
  backward balance (BB).
  Esta operación siempre tiene éxito para balancear el vértice,
  ya que en el peor de los casos devuelve todo el flujo recibido.

#### El problema de devolver flujo y la solución en olas

Si el vértice bloqueado está en el nivel 1,
le devuelve flujo a 𝓈 sin problemas. Pero si está en un nivel superior,
al devolver flujo a sus predecesores,
estos (que ya estaban balanceados) volverán a quedar desbalanceados.

Si esos predecesores devolvieran inmediatamente el flujo hacia atrás hasta 𝓈,
se cometería un **error**,
pues se rompería la propiedad de que 𝑔 sea bloqueante.
Lo correcto es que esos vértices intenten primero redirigir
las unidades devueltas hacia otros vértices disponibles hacia adelante.
Solo si un vértice no puede enviar más flujo hacia adelante, es decir,
si está **bloqueado**, tiene permitido ejecutar BB(𝑥).

Para coordinar esto sin saber de antemano
si un vértice que recibe flujo devuelto podrá redirigirlo o no,
Tarjan diseña el algoritmo para operar en **olas** (waves):

- **Ola hacia adelante:**
  Recorre los vértices en orden BFS desde 𝓈 hacia 𝓉,
  mandando flujo hacia los niveles siguientes e
  intentando balancear los vértices mediante FB(𝑥).
  Si no logra balancear un vértice, lo marca como bloqueado (𝑩(𝑥) = 1).

- **Ola hacia atrás:**
  Recorre los vértices en orden BFS inverso desde 𝓉 hacia 𝓈,
  devolviendo flujo mediante BB(𝑥) **únicamente** desde
  los vértices que están bloqueados y desbalanceados.

Los vértices que quedan desbalanceados tras recibir flujo devuelto,
pero que **no están bloqueados**, simplemente esperan a la
**siguiente ola hacia adelante** para intentar redirigir ese exceso de flujo.
Wave alterna ciclos de ola hacia adelante y ola hacia atrás
hasta que todos los vértices intermedios queden balanceados.

\newpage

#### Pseudocódigo de Wave

Al igual que en Dinic, Γ⁺(𝑥) y las capacidades 𝑐
hacen referencia al 𝑁𝐴. Además, necesitaremos:

- 𝐷(𝑥) = in(𝑥) − out(𝑥): el desbalanceo del vértice 𝑥.
- 𝘉(𝑥): vale 1 si el vértice 𝑥 está bloqueado, y 0 en caso contrario.
- 𝑀(𝑥): conjunto que registra los vértices que le han mandado flujo a 𝑥.

##### Inicialización

```python
g = 0
for x in V:
  D(x) = 0
  B(x) = 0

for x in Γ+(s):
  g(sx) = c(sx)   # se envía a todos los vecinos de 𝓈 toda su capacidad
  D(x) += c(sx)   # el desbalance de esa aristo por lado de x queda como la entrada
  D(s) -= c(sx)   #   y de 𝓈 como la -salida
  M(x) = {s}      # se anota que s mandóo flujo a x
```

##### Operación Forward Balance: FB(𝑥)

```python
def FB(x):
  # siempre que x tenga desbalanceo positivo y vecinos disponibles
  while (D(x) > 0) and (Γ+(x) ≠ ∅):
    Tomar y ∈ Γ+(x)
    if (B(y) == 1):
      Γ+(x) = Γ+(x) - {y}  # Si y está bloqueado, no tiene sentido mandarle flujo
    else:
      # a enviar, el minimo entre lo que le queda a xy y el desbalanceo de x
      A = min( D(x), c(xy) - g(xy) ) 
      g(xy) += A  # se envía flujo
      D(x) -= A   # se ajustan desbalanceos
      D(y) += A
      M(y) = M(y) ∪ {x}     # x envió flujo a y
      if (g(xy) == c(xy)):
        Γ+(x) = Γ+(x) - {y} # si se satura xy entonces y ya no está disponible
  
  if (D(x) > 0):
    B(x) = 1  # si todavía queda flujo, se bloquea x
```

##### Operación Backward Balance: BB(𝑥)

```python
def BB(x):
  while (D(x) > 0):           # Siempre tiene éxito
    Tomar y ∈ M(x)
    # a devolver,
    # el minimo entre el desbalanceo de x y lo que se envió por esa arista
    A = min( D(x), g(yx) )
    g(yx) -= A  # se devuelve flujo
    D(x) -= A   # se ajustan desbalanceos
    D(y) += A
    if (g(yx) == 0):
      M(x) = M(x) - {y}
```

\newpage

##### Ciclo principal de las olas (Paso bloqueante)

Para evitar recorrer todos los vértices verificando si 𝐷(𝑥) = 0 en cada ciclo,
aprovechamos que la suma de todos los 𝐷(𝑥) en el grafo siempre es cero
(cada envío de 𝑎 unidades resta 𝑎 a un vértice y suma 𝑎 a otro).
Como 𝓈 es el único vértice con desbalanceo negativo,
todos los vértices intermedios estarán balanceados
(𝐷(𝑥) = 0 para todo 𝑥 ≠ 𝓈, 𝓉) si y solo si 𝐷(𝓈) + 𝐷(𝓉) = 0.

Notamos como «𝓈+1» al primer vértice en el orden BFS posterior a 𝓈,
y como «𝓉−1» al último vértice en el orden BFS anterior a 𝓉.

```python
while (D(s) + D(t) ≠ 0):
  # Ola hacia adelante (orden BFS)
  for x in range(s + 1, t):
    if (D(x) > 0):
      FB(x)

  # Ola hacia atrás (orden BFS inverso)
  for x in range(t - 1, s + 1):
    if (B(x) == 1) and (D(x) > 0):
      BB(x)

return g
```

#### Complejidad de Wave

Teo. 9 La complejidad de Wave es 𝑂(𝑛³).

Prueba:

Wave es de tipo Dinic.  
∵ la distancia 𝑑(𝓉) aumenta en los 𝑁𝐴s sucesivos  
⇒ la distancia no puede superar 𝑛−1:  
⇒ hay 𝑂(𝑛) 𝑁𝐴

En cada 𝑁𝐴, construir los niveles con BFS cuesta 𝑂(𝑚).  
Entonces tendremos:

cmp(Wave) = #niveles × (cmp(construir nivel) + cmp(hallar flujo bloqueante))  
cmp(Wave) = 𝑂(𝑛) × (𝑂(𝑚) + cmp(hallar flujo bloqueante))  

⇒ Basta con demostrar que encontrar un flujo bloqueante en un 𝑁𝐴 es 𝑂(𝑛²).

Veamos que hallar el flujo bloqueante cuesta 𝑂(𝑛²):

El proceso de flujo bloqueante consta de olas hacia adelante y atrás:

- En una ola hacia adelante, un vértice 𝑥 envía flujo a 𝑧;
  - el lado puede saturarse (caso 𝑆) o no (caso 𝑃).
- En un balanceo hacia atrás, 𝑥 devuelve flujo a 𝑣;
  - el lado puede vaciarse (caso 𝑉) o no (caso 𝑄).

\newpage

- **Caso 𝑆:** 𝑥 envía flujo a 𝑧 y 𝑥𝑧 se satura  

  Cuando un lado 𝑥𝑧 se satura, se elimina de Γ⁺(𝑥).  
  Para volver a usarse, primero debería des-saturarse  
  (que 𝑧 le devuelva flujo a 𝑥), lo cual solo ocurre si y se bloquea.  
  Pero si 𝑧 está bloqueado, 𝑥 nunca volverá a mandarle flujo.  
  Por ende, cada lado se satura a lo sumo una vez:  
    ⇒ 𝑆 ≤ 𝑚  
    ⇒ el costo total es 𝑂(𝑚)  

- **Caso 𝑉:** 𝑧 devuelve flujo a 𝑥 y 𝑧𝑥 se vacía  

  Un lado 𝑧𝑥 solo puede vaciarse si 𝑥 está bloqueado.  
  Pero una vez que 𝑥 está bloqueado, 𝑧 nunca más podrá enviarle flujo,  
  Por lo que 𝑧𝑥 no vuelve ni a llenarse ni a vaciarse  
  Cada lado se vacía a lo sumo una vez:  
    ⇒ 𝑉 ≤ 𝑚  
    ⇒ el costo total es 𝑂(𝑚)  

- **Caso 𝑃:** no se satura  

  En cada ola hacia adelante, en cada vértice puede haber a lo sumo  
  un lado por el que se envía flujo sin saturarlo;  
  todos los anteriores se saturan. Ese envío cuesta 𝑂(1),  
  Por otro lado, cada ola hacia adelante hace a lo sumo 𝑛 − 2 forward balances  
    ∵ 𝑃 ≤ (𝑛 − 2)  
    ⇒ 𝑃 cuesta 𝑂(𝑛) por ola.  
  Además, en cada ola hacia adelante (salvo la última), al menos un  
  vértice queda bloqueado.  
  Como los vértices nunca se desbloquean, hay a lo sumo 𝑛 olas hacia adelante.  
    ⇒ 𝑂(𝑛) ⋅ 𝑛 = O(𝑛²)  

- **Caso 𝑄:**  

  Análogamente, en cada ola atrás hay a lo sumo un lado por vértice que no se vacía;  
  cada ola atrás hace a lo sumo 𝑛 − 2 backward balances  
  el costo de 𝑄 también es 𝑂(𝑛) por ola.  
  La cantidad de olas hacia adelante y atrás es la misma.  
  ⇒ hay a lo sumo 𝑛 olas atrás,  
  ⇒ 𝑄 cuesta 𝑂(𝑛) ⋅ 𝑛 = O(𝑛²)  
  
⇒ hallar un flujo bloqueante cuesta 𝑂(𝑚) + 𝑂(𝑚) + 𝑂(𝑛²) + 𝑂(𝑛²) = 𝑂(𝑛²).  
Con 𝑂(𝑛) 𝑁𝐴, cada uno con construcción de niveles en 𝑂(𝑚),

⇒ cmp(Wave) = 𝑂(𝑛) × (𝑂(𝑚) + 𝑂(𝑛²))  
∵ 𝑚 ≤ 𝑛(𝑛−1)/2 = 𝑂(𝑛²)  
  ⇒ cmp(Wave) = 𝑂(𝑛³)

la complejidad total es 𝑂(𝑛³). ■

---

\newpage

## Bipartitos y Matchings

Def. 32 Un grafo 𝐺 = (𝑉, 𝐸) es bipartito si 𝑉 existe una partición de 𝑉
en dos conjuntos ($𝑉_{1}$, $𝑉_{2}$) tales que ($𝑉_{1}$ ∪ $𝑉_{2}$ = 𝑉) y ($𝑉_{1}$ ∩ $𝑉_{2}$ = ∅),
y para toda arista {𝑢, 𝑣} ∈ 𝐸, se cumple que
𝑢 está en $𝑉_{1}$ sii 𝑣 está en $𝑉_{2}$.
(∀𝑣1 ∈ $𝑉_{1}$, : Γ(𝑣1) ⊆ $𝑉_{2}$, ∧ ∀𝑣2 ∈ $𝑉_{2}$, : Γ(𝑣2) ⊆ $𝑉_{1}$)

Def. 33 Sea 𝐺 = (𝑉, 𝐸) un grafo no dirigido.
Un matching en 𝐺 es un subgrafo 𝑀 ⊆ 𝐺 tal que $𝑑_{𝑀}$(𝑣) = 1 para todo 𝑣 ∈ 𝑀.
𝛿(𝑀) = Δ(𝑀) = 1

Def. 34 Sean 𝐺 = (𝑉, 𝐸) un grafo y 𝑀 ⊆ 𝐺 un matching.
Decimos que 𝑀 es maximal si |𝐸(𝑀)| ≥ |𝐸(𝑀′)| para todo matching 𝑀′ ⊆ 𝐺.

Def. 35 Un matching es perfecto si cubre todos los vértices de 𝐺.
En un grafo bipartito con partes 𝑋 e 𝑌,
para que exista un matching perfecto se necesita |𝑋| = |𝑌|.

Def. 36 Un matching es completo sobre 𝑋 (o de 𝑋 a 𝑌)
si cubre todos los vértices de 𝑋; esto requiere |𝑋| ≤ |𝑌|.
Si |𝑋| = |𝑌|, todo matching completo sobre 𝑋 es perfecto.

### Reducción a flujo

Def. 37 Sea 𝐺 bipartito con partes 𝑋 e 𝑌.
La network asociada 𝑁 se construye agregando
una fuente 𝓈 y un resumidero 𝓉, y orientando sus lados así:

- 𝓈 → 𝑥 para todo 𝑥 ∈ 𝑋.
- 𝑥 → 𝑦 por cada lado 𝑥𝑦 ∈ 𝐸(𝐺), con 𝑥 ∈ 𝑋 e 𝑦 ∈ 𝑌.
- 𝑦 → 𝓉 para todo 𝑦 ∈ 𝑌.
- Todos los lados tienen capacidad 1.

Teo. 10 Si 𝑓 es un flujo entero en 𝑁, los lados 𝑥𝑦 con 𝑓(𝑥 → 𝑦) = 1
forman un matching y su tamaño es 𝓋(𝑓).

Prueba:
Como las capacidades valen 1 y 𝑓 es entero, cada lado lleva 0 o 1 unidad.
A cada 𝑥 ∈ 𝑋 le entra flujo solo desde 𝓈; por conservación,
si sale flujo de 𝑥, sale una unidad por un único lado 𝑥 → 𝑦.
Análogamente, a cada 𝑦 ∈ 𝑌 le puede llegar flujo desde a lo sumo un 𝑥.
Entonces los lados con flujo 1 forman un matching.
Su tamaño es el flujo que sale de 𝓈, es decir, 𝓋(𝑓). ■

Teo. 11 Dado un matching 𝑀, existe un flujo entero 𝑓 en 𝑁 cuyo valor es |𝐸(𝑀)|.

Prueba:
Definimos 𝑓(𝓈 → 𝑥) = 1 si 𝑥 está cubierto por 𝑀;
𝑓(𝑥 → 𝑦) = 1 si 𝑥𝑦 ∈ 𝑀; y 𝑓(𝑦 → 𝓉) = 1 si 𝑦 está cubierto por 𝑀.
El resto de los lados lleva 0.
Este flujo es la unión de caminos 𝓈 → 𝑥 → 𝑦 → 𝓉,
uno por cada lado 𝑥𝑦 ∈ 𝑀, y su valor es |𝐸(𝑀)|. ■

∵ los matchings de tamaño máximo se corresponden con los flujos enteros maximales.

Alg. 4 Para hallar un matching de tamaño máximo:

1. Construir la network asociada.
2. Hallar un flujo entero maximal, por ejemplo con Edmonds-Karp o Dinitz.
3. Tomar los lados 𝑥𝑦 con 𝑓(𝑥 → 𝑦) = 1.

Obs. En el primer network auxiliar de Dinitz,
los caminos aumentantes tienen la forma 𝓈 → 𝑥 → 𝑦 → 𝓉.
Aumentar el flujo por uno agrega el lado 𝑥𝑦 al matching.

### Representación matricial y caminos alternados

Def. 38 La matriz bipartita 𝐴 de un grafo con partes 𝑋 e 𝑌
tiene una fila por cada vértice de 𝑋 y una columna por cada vértice de 𝑌.
En un grafo sin pesos, 𝐴ᵢⱼ = 1 si existe el lado y 0 si no.
La matriz de adyacencia completa, ordenando primero 𝑋 y luego 𝑌,
tiene la forma por bloques:
⎡ 0   A ⎤
⎣ Aᵀ  0 ⎦

En una matriz de costos, la entrada es el costo del lado;
se puede usar ∞ para indicar que el lado no existe.

\newpage

Prop. 2 Todo camino aumentante en un grafo bipartito alterna lados
que no están en el matching y lados que sí están:
𝓈 → 𝑥ᵢ₁ → 𝑦ᵢ₁ ← 𝑥ᵢ₂ → 𝑦ᵢ₂ ← ⋯ ← 𝑥ᵢᵣ → 𝑦ᵢᵣ → 𝓉.

Prueba:
Al invertir el camino se agregan 𝑟 lados y se eliminan 𝑟−1;
por tanto, el tamaño del matching aumenta exactamente en 1. ■

Alg. 5 Búsqueda matricial de un camino aumentante

1. Etiquetar desde 𝓈 todas las filas libres.
2. Para cada fila etiquetada,
  etiquetar sus columnas vecinas que todavía no estén etiquetadas.
3. Si una columna etiquetada está emparejada, etiquetar también su fila pareja.
4. Repetir los pasos 2 y 3 mientras aparezcan nuevas etiquetas.
5. Si se alcanza una columna libre,
  reconstruir el camino alternante siguiendo las etiquetas e
  invertir el estado de sus lados.

\newpage

### Teorema de Hall

Teo. 12 Sea 𝐺 = (𝑉, 𝐸) bipartito con partes 𝑋 e 𝑌.
Existe un matching completo de 𝑋 a 𝑌 sii
todo subconjunto de 𝑋 tiene al menos la misma cantidad de vecinoS que de vértices.  
∃matching 𝑀 ⊆ 𝐺 : |𝐸(𝑀)| = |𝑋| ⇔ |Γ(𝑆)| ≥ |𝑆| ∀𝑆 ⊆ 𝑋

Prueba:

- ⇒
  - Sup. existe un matching completo 𝑀 de 𝑋 a 𝑌
  - ⇒ 𝑀 induce una función inyectiva ƒ : 𝑋 → 𝑌 | ƒ(𝑥) ∈ Γ(𝑥) ∀𝑥 ∈ 𝑋
  - ∵ ƒ es inyectiva ⇒ |ƒ(𝑆)| = |𝑆| ∀𝑆 ⊆ 𝑋  
    ⇒ ƒ(𝑆) ⊆ Γ(𝑆)  
    ⇒ |𝑆| ≤ |Γ(𝑆)|
- ⇐
  - Sup que:
    1. se cumple que |Γ(𝑆)| ≥ |𝑆| ∀𝑆 ⊆ 𝑋 (la condición de Hall)
    2. corriendo algoritmo para hallar un matching maximal llego a
    un matching maximal  
    𝑀 : |𝐸(𝑀)| < |𝑋|
  - Construiremos un 𝑆 ⊆ 𝑋 : |Γ(𝑆)| < |𝑆| (violando Hall y llegando a un absurdo)
    - Corramos el algoritmo de extensión de matching sobre el matching 𝑀
    - ∵ 𝑀 no cubre a 𝑋 ⇒ existen filas sin matchear
    - Sea 𝑆 el conjunto de filas etiquetadas
      - y 𝑆0 ⊆ 𝑆 el conjunto de filas estiquetadas con "∗"
        (que no forman parte del matching)
        - ∵ 𝑀 no es completo ⇒ 𝑆0 ≠ ∅.
    - Sea 𝑇 el conjunto de columnas etiquetadas
      - y 𝑇1 ⊆ 𝑇 el conjunto de columnas estiquetadas por 𝑆0
    - Definimos:
      - 𝑇𝑖+1 las columnas etiquetadas por 𝑆𝑖
      - 𝑆𝑗 las filas etiquetadas por 𝑇𝑗
    - 𝑆 = 𝑆0∪𝑆1∪… con uniones disjuntas
    - 𝑇 = 𝑇1∪𝑇2∪… con uniones disjuntas
    - Revisemos una columna de 𝑇 cuando se pasa de un 𝑇𝑗 a un 𝑆𝑗
      - o está libre y el matching se extiende (no puede pasar porque 𝑀 es maximal)
      - o encuentra una fila matcheada de esa columna y la etiqueta
      - ⇒ el algoritmo nunca se detiene cuando se pasa de un 𝑇𝑗 a un 𝑆𝑗  
        solo lo hace al pasar de un 𝑆𝑘 a un 𝑇𝑘+1 que es vacío  
        (cuando al revisar un conjunto de vecinos para una fila,
        no hay vecinos libres)
        - ∵ cada columna etiqueta solo a la fila con la que está matcheada,  
          𝑇𝑗 crea a 𝑆𝑗 y el algoritmo nunca se detiene en 𝑇
          - ⇒ |𝑇𝑗| = |𝑆𝑗|
    - |𝑆| = |𝑆0| + … + |𝑆𝑘| = |𝑆0| + |𝑇1| + … + |𝑇𝑘|
    = |𝑆0| + |𝑇|
    - ∵ 𝑆0 ≠ ∅ ⇒ |𝑆| > |𝑇|
    - ⇒ Si demostráramos que 𝑇 = Γ(𝑆), la prueba concluiría.
      - 𝑇 ⊆ Γ(𝑆)
        - 𝑇 son las columnas etiquetadas por filas de 𝑆.
        - una fila solo etiqueta columnas vecinas.
          - ⇒ 𝑇 ⊆ Γ(𝑆).
      - Γ(𝑆) ⊆ 𝑇
        - Probemos que 𝑦 ∈ Γ(𝑆) ⇒ 𝑦 ∈ 𝑇
        - ∵ 𝑦 ∈ Γ(𝑆) ⇒ ∃𝑥 ∈ 𝑆 : 𝑦 ∈ Γ(𝑥)
        - ∵ 𝑥 ∈ 𝑆 ⇒ 𝑥 es encontrado por el algoritmo
          - cuando 𝑥 es encontrado 𝑥 etiqueta a 𝑦
        - ∵ 𝑦 está etiquetado
          - ⇒ 𝑦 ∈ 𝑇 ■

### Matrimonio de Kőnig

Teo. 13 Sea 𝐺 = (𝑉, 𝐸) grafo regular bipartito
  (𝜒(𝐺) = 2 y δ(𝐺) = Δ(𝐺) > 0) ⇒ 𝐺 tiene matching perfecto.

Prueba:

Dado 𝑊 ⊆ 𝑉, definimos
  $𝐸_{𝑊}$ = {𝑤𝑢 : 𝑤𝑢 ∈ 𝐸 y 𝑤 ∈ 𝑊}

Sean 𝑋 e 𝑌 las partes de 𝐺

Sean 𝑆 ⊆ 𝑋, 𝑒 ∈ $𝐸_{𝑆}$

⇒ ∃𝑥 ∈ 𝑆, 𝑦 ∈ 𝑌 : 𝑒 = 𝑥𝑦 = 𝑦𝑥  
  ⇒ 𝑦 ∈ Γ(𝑥)  
∵ 𝑥 ∈ 𝑆  
  ⇒ 𝑦 ∈ Γ(𝑆)  
⇒ 𝑒 ∈ $𝐸_{Γ}$(𝑆)

∵ (𝑒 ∈ $𝐸_{𝑆}$ ⇒ 𝑒 ∈ $𝐸_{Γ}$(𝑆))  
  ⇒ $𝐸_{𝑆}$ ⊆ $𝐸_{Γ}$(𝑆)  
  ⇒ |$𝐸_{𝑆}$| ≤ |$𝐸_{Γ}$(𝑆)|  

Calculemos |$𝐸_{𝑊}$| para 𝑊 ⊆ 𝑋 o 𝑊 ⊆ 𝑌

sea 𝑤𝑢 ∈ $𝐸_{𝑊}$, 𝑤 ∈ 𝑊 ⇒ u ∉ 𝑊

⇒ $𝐸_{𝑊}$ = $∪_{𝑤∈𝑊}$ {𝑤𝑣 : 𝑣 ∈ Γ(𝑤)}

⇒ |$𝐸_{𝑊}$| = $∑_{𝑤∈𝑊}$ |{𝑤𝑣 : 𝑣 ∈ Γ(𝑤)}| = $∑_{𝑤∈𝑊}$ 𝑑(𝑤)

∵ 𝐺 es regular y 𝑊 ⊆ 𝑉
  ⇒ (∀𝑤∈𝑊) 𝑑(𝑤) = Δ(𝐺)

⇒ $∑_{𝑤∈𝑊}$ 𝑑(𝑤) = $∑_{𝑤∈𝑊}$ Δ(𝐺) = |𝑊| × Δ(𝐺)

⇒ |$𝐸_{𝑆}$| ≤ |$𝐸_{Γ}$(𝑆)| ⇔ |𝑆| × Δ(𝐺) ≤ |Γ(𝑆)| × Δ(𝐺)
⇔ |𝑆| ≤ |Γ(𝑆)|

∵ |𝑆| ≤ |Γ(𝑆)| y 𝑆 ⊆ 𝑋  
⇒ por [teorema de Hall](<#theorem-12>) hay matching completo de 𝑋 a 𝑌

∵ No se asumió ninguna particularidad de 𝑋 o 𝑌  
⇒ se puede hacer analogamente para 𝑆 ⊆ 𝑌 por simetría  
⇒ hay matching completo de 𝑌 a 𝑋  

∵ ∃matching completo de 𝑋 a 𝑌  
⇒ |𝑋| ≤ |𝑌|.

∵ la elección de 𝑋 sobre 𝑌 en la prueba fue arbitraria.  
⇒ Por simetría también vale para 𝑌.  
⇒ |𝑋| = |𝑌|.  
⇒ hay matching perfecto

otra forma de verlo:  
∵ 𝑋 e 𝑌 son las partes de 𝐺 ⇒ $𝐸_{𝑋}$ = $𝐸_{𝑌}$  
⇒ |$𝐸_{𝑋}$| = |$𝐸_{𝑌}$|  
⇒ |𝑋| × Δ(𝐺) = |𝑌| × Δ(𝐺) (por lo visto antes)  
⇒ |𝑋| = |𝑌|

∵ hay matching completo de 𝑋 a 𝑌 y |𝑋| = |𝑌|  
⇒ hay matching perfecto ■

\newpage

### Teorema de Kőnig sobre coloreo de lados

Teo. 14 (Vizing) Para todo grafo 𝐺, Δ(𝐺) ≤ χ(𝐺) ≤ Δ(𝐺)+1.

Teo. 15 (Kőnig) Si 𝐺 es bipartito, entonces χ(𝐺) = Δ(𝐺).

Prueba:

1. si 𝐺 es regular, hacemos inducción en Δ.
    - Para Δ = 1, los lados son disjuntos y basta un color.
    - Si Δ > 1, por el [teorema del matrimonio](<#theorem-13>) existe un matching perfecto.
    - Al quitarlo, queda un grafo bipartito (Δ−1)-regular.
    - Por hipótesis inductiva se colorea con Δ−1 colores;
    - asignando un color nuevo al matching perfecto obtenemos un coloreo con Δ colores.

2. Para el caso general, se puede completar 𝐺 a un grafo bipartito Δ-regular 𝐻,
agregando copias de las partes y lados hasta completar los grados.
Al restringir a 𝐺 un coloreo de 𝐻 se obtiene χ(𝐺) ≤ χ(𝐻) = Δ(𝐻) = Δ(𝐺).
Junto con la cota inferior Δ(𝐺) ≤ χ(𝐺), concluimos la igualdad. ■

### Matchings pesados

Def. 39 Un matching pesado tiene un peso asociado a cada lado.

#### Minimizar el máximo

Alg. 6 (Gross)

1. Ordenar los pesos distintos de los lados.
2. Elegir un umbral μ y eliminar los lados de peso mayor que μ.
3. Comprobar si el grafo restante tiene un matching perfecto.
   - Si lo tiene, el óptimo es ≤ μ.
   - Si no lo tiene, μ es demasiado bajo.
4. Hacer búsqueda binaria sobre los pesos ordenados hasta hallar el menor umbral
  que permite un matching perfecto.

Para una matriz 𝑛 × 𝑛 hay a lo sumo 𝑛² pesos distintos y,
por tanto, 𝑂(log 𝑛) comprobaciones.

Prop. 3 En el peor caso, el grafo es completo y tiene 𝑛² lados.
Ordenar los pesos cuesta 𝑂(𝑛² log 𝑛).
Edmonds-Karp encuentra un matching en 𝑂(𝑚𝑛),
porque cada aumento incrementa el flujo en 1 y el valor está acotado por 𝑛.
Para esta network bipartita, Dinic tiene complejidad 𝑂(𝑚√𝑛).
Con búsqueda binaria, el costo dominante es 𝑂(𝑛³ log 𝑛) con Edmonds-Karp
y 𝑂(𝑛²√𝑛 log 𝑛) con Dinic.

### Algoritmo Húngaro

Dada una matriz de costos 𝐶 de tamaño 𝑛 × 𝑛,
buscamos una permutación σ de {1,…,𝑛} que minimice la suma de $𝐶_{𝑖,σ(𝑖)}$.
El algoritmo Húngaro resuelve este problema de matching perfecto de costo mínimo.

Prop. 4 El algoritmo usa las siguientes propiedades obvias:

1. Si todas las entradas son no negativas y hay un matching perfecto de ceros,
  ese matching tiene costo 0 y es óptimo.
2. Restar una constante a una fila o columna desplaza el costo de
  todos los matchings perfectos por la misma cantidad;
  por eso no cambia cuál es óptimo.

\newpage

Alg. 7 (Húngaro)

1. Restar el mínimo de cada fila a todas las entradas de esa fila.
2. Restar el mínimo de cada columna a todas las entradas de esa columna.
3. Buscar un matching de ceros
    - Si es perfecto, terminar.
    - Si no es perfecto:
        1. buscar caminos alternados desde una fila libre
        2. obtener el conjunto 𝑆 de filas etiquetadas
        3. obtener el conjunto Γ(𝑆) de columnas etiquetadas, con |𝑆| > |Γ(𝑆)|.
        4. Hallar 𝑚 (mínimo en filas de 𝑆 y columnas fuera de Γ(𝑆))
        5. Restar 𝑚 a cada fila de 𝑆 y sumar 𝑚 a cada columna de Γ(𝑆).
        6. Volver al paso 3.

El cambio hace aparecer un cero nuevo sin volver negativas las entradas y
conserva los ceros del matching actual.

#### Mecánica de Búsqueda y Cambio de Matriz

Sea 𝑀 un matching parcial compuesto exclusivamente por aristas de costo cero
($𝐶_{𝑥, 𝑦}$ = 0):

- 𝑆 ⊆ 𝑋: Conjunto de filas etiquetadas, al comienzo de cada fase elegimos una
  fila libre $𝑥_{0}$ como raíz y empezamos con 𝑆 = {$𝑥_{0}$}.
  El matching y los potenciales persisten entre fases; las etiquetas de
  búsqueda se reinician.
- Γ(𝑆) ⊆ 𝑌 : Conjunto de columnas alcanzables desde S
  mediante aristas de costo cero; es decir,
  columnas etiquetadas durante la búsqueda.
- 𝑆ᶜ = 𝑋 - 𝑆 y Γ(𝑆)ᶜ = 𝑌 - Γ(𝑆): Sus respectivos complementos.

Una fase de extensión partiendo de un matching parcial 𝑀
y una fila libre fija $𝑥_{0}$:

1. Búsqueda en el subgrafo de ceros:
    - Inicializamos 𝑆 = {$𝑥_{0}$} y Γ(𝑆) = ∅.
    - Mientras existan filas en 𝑆 sin escanear:
      - Tomamos una fila 𝑥 ∈ 𝑆 y revisamos sus columnas buscando ceros
        ($𝐶_{𝑥, 𝑦}$ = 0) con 𝑦 ∉ Γ(𝑆).
      - Cada vez que alcanzamos una columna 𝑦 ∉ Γ(𝑆),
        la etiquetamos y la agregamos a Γ(𝑆):
        - Si 𝑦 está libre, hallamos un camino aumentante desde $𝑥_{0}$ hasta 𝑦,
          invertimos sus aristas para incrementar |𝑀| en 1 y cerramos la fase.
        - Si 𝑦 está emparejada en 𝑀 con una fila 𝑧,
          etiquetamos 𝑧 y la agregamos a 𝑆 para explorarla.

2. Cambio de matriz (cuando la búsqueda se bloquea):
    - Si todas las filas de 𝑆 fueron escaneadas
      sin hallar una columna libre en Γ(𝑆), entonces:
      - Cada columna de Γ(𝑆) está emparejada con una fila distinta de 𝑆 - {$𝑥_{0}$},
        y recíprocamente toda fila de 𝑆 - {$𝑥_{0}$} ingresó desde
        su columna emparejada en Γ(𝑆). Por tanto, |𝑆| = |Γ(𝑆)| + 1,
        de donde |𝑆| > |Γ(𝑆)| y |Γ(𝑆)| ≤ n - 1, garantizando que Γ(𝑆)ᶜ $\neq$ ∅.
      - Como ya se examinaron todos los ceros desde 𝑆 y no se alcanzó
        ninguna columna fuera de Γ(𝑆),
        no existen ceros en la submatriz 𝑆 × Γ(𝑆)ᶜ.
        Dado que los costos son finitos y no negativos:
          0 < 𝑚 = min{ $𝐶_{𝑥, 𝑦}$ : 𝑥 ∈ 𝑆, 𝑦 ∈ Γ(𝑆)ᶜ } < +∞
      - Actualizamos la matriz de costos 𝐶 a 𝐶' realizando:
        - Restar 𝑚 a todas las filas 𝑥 ∈ 𝑆.
        - Sumar 𝑚 a todas las columnas 𝑦 ∈ Γ(𝑆).

(Nota: Esta operación equivale a restar 𝑚 en 𝑆 × Γ(𝑆)ᶜ,
sumar 𝑚 en 𝑆ᶜ × Γ(𝑆), y dejar intactos los cuadrantes
𝑆 × Γ(𝑆) y 𝑆ᶜ × Γ(𝑆)ᶜ).

\newpage

#### Lema de Invarianza y Progreso (Acotación de cambios de matriz) {#lemma-invariance-progress}

> Lema. Tras un cambio de matriz, todas las entradas de 𝐶'
  siguen siendo no negativas,
  las aristas del matching 𝑀 y del árbol alternante actual conservan costo cero,
  y al continuar la búsqueda sin reiniciar, o bien se extiende el matching 𝑀,
  o bien el conjunto 𝑆 crece estrictamente (|$𝑆_{\text{nuevo}}$| > |𝑆|).

Prueba:

- No negatividad:
  En 𝑆 × Γ(𝑆)ᶜ, toda entrada es al menos 𝑚, por lo que tras restar 𝑚 resulta
  𝐶$'_{𝑥, 𝑦}$ ≥ 0. En 𝑆ᶜ × Γ(𝑆) las entradas aumentan en 𝑚;
  en 𝑆 × Γ(𝑆) se resta 𝑚 por fila y se suma 𝑚 por columna (quedando invariantes);
  y en 𝑆ᶜ × Γ(𝑆)ᶜ no se modifican.
  Así, 𝐶$'_{𝑥, 𝑦}$ ≥ 0 para todo (𝑥, 𝑦).
- Preservación de ceros actuales:
  Los únicos elementos cuyo valor aumenta están en 𝑆ᶜ × Γ(𝑆).
  Sin embargo, toda columna 𝑦 ∈ Γ(𝑆) ya fue revisada;
  si estuviera emparejada en 𝑀 con alguna fila 𝑥,
  dicha fila 𝑥 habría sido agregada a 𝑆. Por lo tanto,
  no existe ninguna arista de 𝑀 ni arista explorada
  del árbol alternante en 𝑆ᶜ × Γ(𝑆). Ningún cero relevante se pierde.
- Progreso estricto:
  Por definición de 𝑚, aparece al menos un nuevo cero
  en algún par (𝑥, 𝑦) ∈ 𝑆 × Γ(𝑆)ᶜ.
  Como 𝑥 ∈ 𝑆 y 𝑦 ∉ Γ(𝑆), la columna 𝑦 recibe una etiqueta desde 𝑥
  y entra en Γ(𝑆). Al revisar 𝑦:
  - Si 𝑦 está libre, se completa un camino aumentante y |𝑀| aumenta en 1.
  - Si 𝑦 está emparejada con una fila 𝑧, entonces 𝑧 ∉ 𝑆
    (ya que toda fila no raíz de 𝑆 entró por su columna emparejada,
    que ya pertenece a Γ(𝑆), y la raíz $𝑥_{0}$ es libre).
    Se etiqueta 𝑧 y se agrega a 𝑆, logrando |$𝑆_{\text{nuevo}}$| ≥ |S| + 1. ■

\newpage

#### Complejidad del algoritmo Húngaro

Teo. 16 dependiendo de cómo se gestionen las búsquedas de caminos aumentantes y
las actualizaciones de la matriz de costos,
el algoritmo presenta tres complejidades:

- 𝑂(𝑛⁵)
  - Implementación ingenua (naif)
  - descartando el matching parcial y recalculando desde cero
    tras cada cambio de matriz.
- 𝑂(𝑛⁴)
  - Implementación estándar (de lápiz y papel)
  - preservando el matching parcial y el árbol alternante tras actualizar la matriz.
- 𝑂(𝑛³)
  - Implementación optimizada en computadora mediante potenciales duales y mantenimiento
    dinámico de mínimos por columna.

Prueba:

Paso 0:

1. Restar el mínimo de cada fila a todos los elementos de esa fila,
  y luego el mínimo de cada columna a todos los elementos de esa columna.
  Esto toma O(𝑛²).
    - Para cada una de las 𝑛 filas/columnas, se recorren las 𝑛 columnas/filas
      para hallar el mínimo (2 · 𝑛 · 𝑛 = 2𝑛² comparaciones)
    - Se vuelven a recorrer para restar (2𝑛² restas). Total: 4𝑛² = 𝑂(𝑛²).
2. Construir un matching inicial greedy $𝑀_{0}$ tomando ceros independientes.
  Esto también toma 𝑂(𝑛²).
    - Se recorren las n × n celdas de la matriz en 𝑂(𝑛²).
    - Si hay un 0 en 𝑥, 𝑦 y 𝑥 e 𝑦 no están usadas, se agrega 𝑥𝑦 a $𝑀_{0}$ y
      se marcan 𝑥 e 𝑦 en 𝑂(1).
    - En total: 𝑂(𝑛²).

Entonces, el costo del paso 0 es: 𝑂(𝑛²) + 𝑂(𝑛²) = 𝑂(𝑛²).

Como 1 ≤ |𝑆| ≤ 𝑛, el [Lema de Invarianza y Progreso](<#lemma-invariance-progress>) garantiza que en cada
fase ocurren a lo sumo 𝑛 cambios de matriz antes de que la búsqueda encuentre
una columna libre y extienda |𝑀| en 1.
Dado que |𝑀| ≤ 𝑛, necesitaremos a lo sumo 𝑂(𝑛) fases de extensión
para alcanzar un matching perfecto (|𝑀| = 𝑛).

Dejando el costo como:

> $𝑇_{\text{total}}$ = 𝑂(𝑛²) + 𝑂(𝑛) · $𝑇_{\text{ext}}$
>
> - Dónde $𝑇_{\text{ext}}$ es el costo de incrementar |𝑀| en 1

\newpage

##### 𝑂(𝑛⁴): Implementación Estándar {#hungaro-estandar}

Teo. 17 La complejidad del algoritmo "minimizar la suma",
también llamado "algoritmo húngaro",
tal como fue dado en clase haciéndolo a mano, es 𝑂(𝑛⁴)

Prueba:

- Costo de una extensión:
  - Para extender 𝑀 ejecutamos una búsqueda de camino aumentante (tipo BFS/Edmonds-Karp)
    sobre el subgrafo de ceros:
      1. Costo de exploración del grafo de ceros:
          - Cada vez que una fila 𝑥 entra en 𝑆,
            recorremos sus 𝑛 columnas buscando ceros (𝑂(𝑛)).
            Como una fila entra en 𝑆 a lo sumo una vez por fase de extensión,
            el escaneo total de filas es 𝑂(𝑛²).
          - Cada vez que una columna 𝑦 entra en Γ(𝑆), verificamos en 𝑂(1)
            si está libre (en cuyo caso encontramos un camino aumentante)
            o si está matcheada con alguna fila 𝑧
            (en cuyo caso etiquetamos 𝑧 y la agregamos a 𝑆).
      2. Costo de cada cambio de matriz (ω):
          - Calcular 𝑚 = min{ $𝐶_{𝑥, 𝑦}$ : 𝑥 ∈ 𝑆, 𝑦 ∈ Γ(𝑆)ᶜ}
            recorre a lo sumo 𝑛² entradas (𝑂(𝑛²)).
          - Restar 𝑚 a las filas de 𝑆 y sumarlo a las columnas de Γ(𝑆)
            modifica a lo sumo 𝑛 filas y 𝑛 columnas de longitud 𝑛 (𝑂(𝑛²)).
            En ese mismo recorrido sobre 𝑆 × Γ(𝑆)ᶜ se identifican los ceros nuevos
            y se etiquetan las columnas recién alcanzadas sin necesidad de reescanear
            las filas ya procesadas de 𝑆.
          - Por tanto, cada cambio de matriz toma tiempo ω = 𝑂(𝑛²).
  - Cambios de matriz (ϕ):
    - Dado que 1 ≤ |S| ≤ 𝑛, por el [Lema de Invarianza y Progreso](<#lemma-invariance-progress>)
      pueden ocurrir a lo sumo ϕ ≤ 𝑛 = 𝑂(𝑛) cambios de matriz
      antes de que el matching se extienda.
  - Así, el costo de una fase de extensión es:
    - $𝑇_{\text{ext}}$ = exploración BFS + ϕ cambios · ω actualización
    - $𝑇_{\text{ext}}$ = 𝑂(𝑛²) + 𝑂(𝑛) · 𝑂(𝑛²) = 𝑂(𝑛³)

Sustituyendo en la complejidad total:

$𝑇_{\text{total}}$ = 𝑂(𝑛²) + 𝑂(𝑛) · 𝑂(𝑛³) = 𝑂(𝑛⁴)

\newpage

##### 𝑂(𝑛³): Implementación Optimizada {#hungaro-optimizado}

Teo. 18 El algoritmo húngaro se puede codificar con complejidad 𝑂(𝑛³).

Prueba:
Para pasar de 𝑂(𝑛⁴) a 𝑂(𝑛³),
reducimos el costo de cada cambio de matriz de 𝑂(𝑛²) a 𝑂(𝑛) dentro de una fase.  
Suponemos que las operaciones aritméticas y las comparaciones cuestan 𝑂(1).

- Persistencia entre fases:
  - Estructuras globales:
    - Los potenciales RF y SC se inicializan en cero una sola vez
      después de las reducciones iniciales de filas y columnas,
      y se conservan hasta el final.
    - Estructuras por fase:  
      Al iniciar cada fase se reinician la raíz, 𝑆, Γ(𝑆), la cola, pred y mS.
  - Invariante del matching:  
    Al aumentar el matching, los lados que se agregan
    pertenecen al camino aumentante y tienen costo reducido cero.  
    El matching actualizado sigue compuesto por ceros efectivos de C̃.

- Truco 1: Actualización implícita mediante potenciales

  - En vez de modificar las 𝑛² entradas de 𝐶,
  mantenemos dos arreglos de tamaño 𝑛:

    - RF[𝑥] acumula lo restado a la fila 𝑥.
    - SC[𝑦] acumula lo sumado a la columna 𝑦.

  - El costo reducido de una entrada se calcula en 𝑂(1):
    - C̃[𝑥, 𝑦] = 𝐶[𝑥, 𝑦] − RF[𝑥] + SC[𝑦].

  - Cuando ocurre un cambio de matriz con mínimo 𝑚:

      1. Para cada 𝑥 ∈ 𝑆, actualizar RF[𝑥] ← RF[𝑥] + 𝑚.
      2. Para cada 𝑦 ∈ Γ(𝑆), actualizar SC[𝑦] ← SC[𝑦] + 𝑚.

    - Actualizar ambos arreglos cuesta 𝑂(𝑛), en vez de 𝑂(𝑛²).
      - El signo de SC es positivo porque el costo reducido es
        - 𝐶[𝑥, 𝑦] − RF[𝑥] + SC[𝑦].

- Truco 2: Mínimos incrementales por columna

  - Obs. 𝑚 = $\min_{𝑦 ∈ Γ(𝑆)ᶜ}$ ($\min_{𝑥 ∈ 𝑆}$ ($\widetilde{C}_{𝑥, 𝑦}$))

  - Para cada columna no etiquetada 𝑦, mantenemos dos arreglos auxiliares:

      1. mS[𝑦] (holgura): el menor costo reducido observado
        desde las filas ya exploradas $𝑆_{esc}$ ⊆ 𝑆:
          mS[𝑦] = min{𝐶[𝑥, 𝑦] − RF[𝑥] + SC[𝑦] : 𝑥 ∈ $𝑆_{\text{esc}}$}.
      2. pred[𝑦]: la fila de $𝑆_{\text{esc}}$ que alcanza ese mínimo;
        permite reconstruir el camino aumentante en 𝑂(1) por lado.

    - Invariante de holgura:

      - Para cada columna no etiquetada, mS[𝑦] es el mínimo
      - reducido entre las filas ya exploradas y
      - pred[𝑦] señala una fila que alcanza el mínimo.
      - Si todavía no se exploró ninguna fila, mS[𝑦] = ∞.
      - Cuando la cola queda vacía, $𝑆_{\text{esc}}$ = 𝑆 y 𝑚 = min{mS[𝑦] : 𝑦 ∉ Γ(𝑆)}.

\newpage

- Ciclo de vida de mS[𝑦]

    1. Inicialización, 𝑂(𝑛):  
      Al comenzar una fase:  
        asignar mS[𝑦] = ∞ y pred[𝑦] = −1 para cada columna 𝑦

    2. Al agregar una fila 𝑥 a 𝑆:  
      Recorrer solo las columnas no etiquetadas 𝑦 ∉ Γ(𝑆) y calcular C̃[𝑥, 𝑦].  
      Esta condición evita sobrescribir predecesores y
      previene ciclos al reconstruir el camino.

        - Si C̃[𝑥, 𝑦] = 0, etiquetar 𝑦 con predecesor 𝑥.

          - Si 𝑦 está libre, completar el camino aumentante.
          - Si 𝑦 está emparejada con una fila 𝑧, agregar 𝑧 a 𝑆 y a la cola.

        - Si C̃[𝑥, 𝑦] > 0 y es menor que mS[𝑦],
            actualizar mS[𝑦] ← C̃[𝑥, 𝑦] y pred[𝑦] ← 𝑥.

        - Cada fila se agrega a 𝑆 a lo sumo una vez,
            por lo que explorar filas y actualizar holguras cuesta 𝑂(𝑛²) por fase.

    3. Cuando la cola queda vacía:  

        Hallar 𝑚 = min{mS[𝑦] : 𝑦 ∉ Γ(𝑆)}.  
        Como |𝑆| > |Γ(𝑆)| y la matriz es completa, hay columnas pendientes y
        0 < 𝑚 < ∞. Hallar el mínimo cuesta 𝑂(𝑛).

    4. Actualizar potenciales y holguras:  

        Actualizar RF y SC como se indicó antes y, para cada columna pendiente 𝑦,
        actualizar mS[𝑦] ← mS[𝑦] − 𝑚.  
        El mínimo y los potenciales se actualizan en 𝑂(𝑛),
        sin volver a recorrer la matriz.

    5. Procesar los nuevos ceros:

        Cada columna pendiente cuya holgura llegó a cero tiene un cero efectivo
        con predecesor pred[𝑦]. Etiquetarla y:

        - si está libre, completar el camino aumentante;
        - si está emparejada con una fila 𝑧 ∉ 𝑆, agregar 𝑧 a 𝑆 y a la cola.

    6. Continuar la búsqueda antes de calcular otro mínimo global.

        Repetir desde el paso 2 hasta aumentar el matching;
        luego iniciar una nueva fase desde otra fila libre.

Restar 𝑚 a las holguras pendientes conserva el invariante:  
todas las candidatas de una columna bajan en la misma cantidad,
de modo que el mínimo disminuye en 𝑚 y pred[𝑦] no cambia.

Al procesar una fila nueva,
su costo reducido se compara con el mínimo actualizado.  
En cada cambio, al menos una columna alcanza holgura cero;
si está emparejada, su fila pareja aún no pertenece a 𝑆 y se agrega.  
Por tanto, hay a lo sumo 𝑛 cambios por fase.

- Cálculo de la complejidad
  - En cada una de las 𝑂(𝑛) fases se realizan estas operaciones:

    <!-- markdownlint-disable MD013 -->
    | Operación            | Detalle                                          | Costo |
    | -------------------- | ------------------------------------------------ | ----- |
    | Exploración de filas | Escanear las filas agregadas a 𝑆 y actualizar mS | 𝑂(𝑛²) |
    | Cambios de matriz    | A lo sumo 𝑂(𝑛) cambios, cada uno de 𝑂(𝑛)         | 𝑂(𝑛²) |
    | Total por fase       | Exploración y cambios                            | 𝑂(𝑛²) |
    <!-- markdownlint-enable MD013 -->

  - El costo total, incluidas las reducciones iniciales, es:
    - $𝑇_{\text{total}}$ = 𝑂(𝑛²) + 𝑂(𝑛) · 𝑂(𝑛²) = 𝑂(𝑛³).
■

###### Alcance del modelo aritmético

- Costos reales:  
  En el modelo RAM real se supone que
    la suma, la resta y la comparación exactas cuestan 𝑂(1).

- Costos enteros:  
  El número de operaciones es 𝑂(𝑛³), independiente de la magnitud de los costos.
  Si 𝑈 es el costo máximo después de la reducción inicial,
  el costo óptimo es a lo sumo 𝑛𝑈.  
  En cada cambio,
  el objetivo dual $∑_{𝑥}$ RF[𝑥] − $∑_{𝑦}$ SC[𝑦] aumenta en 𝑚,
  pues |𝑆| − |Γ(𝑆)| = 1, y no supera el costo óptimo.  
  Así, cada potencial queda acotado por 𝑛𝑈 y su longitud binaria es
  𝑂(log 𝑛 + log 𝑈).

- Costos racionales:  
  Se pueden eliminar denominadores multiplicando la matriz por su producto
  y aplicar el mismo argumento, con una cota fuertemente polinomial.

- Punto flotante:  
  Las comparaciones exactas con cero no son confiables por el redondeo y
  pueden ocultar ceros o generar falsos ceros;
  se necesita una tolerancia numérica para garantizar terminación y corrección.

##### Nota sobre la variante 𝑂(𝑛⁵)

Si después de cada actualización de la matriz se descartan tanto las etiquetas
como el matching 𝑀 y se inician las búsquedas desde todas las filas libres,
el algoritmo debe recalcular desde cero un matching máximo en el grafo de ceros:

- Costo por recálculo — 𝑂(𝑛³):
  - Se requieren a lo sumo 𝑛 aumentos y cada búsqueda de camino aumentante toma
    𝑂(𝑛²) mediante BFS o DFS.

- Cantidad de recálculos — 𝑂(𝑛²):  
  Por la descomposición de Dulmage–Mendelsohn,
  mientras el tamaño del matching máximo no cambie,
  el conjunto de filas alcanzables es independiente del matching elegido.
  Cada nuevo cero habilita una columna antes inalcanzable:  
    si está emparejada, añade su fila asociada al conjunto de alcanzables;  
    si está libre, el matching crece y arranca una nueva fase.  
    Esto acota el proceso a 𝑂(𝑛) actualizaciones por fase y 𝑂(𝑛) fases en total.

- Complejidad total: 𝑂(𝑛²) · 𝑂(𝑛³) = 𝑂(𝑛⁵)

---

\newpage

## Complejidad Computacional

### 3-color es NP-completo {#three-color-np-complete}

Problema: Dado un grafo 𝐺 = (𝑉, 𝐸),
decidir si existe una función de coloreo propio 𝐶 : 𝑉 ↦ {0, 1, 2}
tal que para toda arista {𝑢, 𝑣} ∈ 𝐸, se cumple que 𝐶(𝑢) $\neq$ 𝐶(𝑣).

Teo. 19 3-color es NP-completo.

Prueba:

Hay que probar que 3-color ∈ NP y que 3-color ∈ NP-hard

#### 3-color ∈ NP

- Certificado: Dada una instancia 𝐺 = (𝑉, 𝐸) con |𝑉| = 𝑛 y |𝐸| = 𝑚,
  un certificado es una asignación de colores 𝐶 : 𝑉 → {0, 1, 2},
  codificada como una lista de 𝑛 valores en {0, 1, 2}.
- Tamaño del certificado: El tamaño del certificado es $𝑂(𝑛 \log 3) = 𝑂(𝑛)$,
  el cual está acotado polinomialmente respecto al tamaño de la entrada 𝐺.
- Algoritmo verificador:
    1. Se comprueba que a cada vértice 𝑣 ∈ 𝑉 se le haya asignado
      un color válido dentro del conjunto {0, 1, 2}. Esto toma tiempo 𝑂(𝑛).
    2. Se recorren todas las aristas {𝑢, 𝑣} ∈ 𝐸 y
      se verifica que 𝐶(𝑢) ≠ 𝐶(𝑣).
      Asumiendo acceso en tiempo constante (o logarítmico)
      al color de cada vértice, verificar las 𝑚 aristas toma tiempo 𝑂(𝑚).
- Complejidad temporal: El tiempo total de verificación es 𝑂(𝑛 + 𝑚),
  que es polinomial en el tamaño de la entrada.
- Por lo tanto, 3-color ∈ NP.

#### 3-color es NP-hard

Se hace con:

- Reducción Karp de un NP-hard τ a 3-color (τ $≤_{P}$ 3-color).
  - Construimos un grafo 𝐺 en tiempo polinomial tal que:
    - dada una instancia 𝐵 de τ, 𝐵 es satisfacible sii 𝐺 lo es

Vamos a ver que 3-SAT ≤ₚ 3-color

Para ello, dada una instancia 𝐵 de 3-SAT
(una expresión booleana en CNF con exactamente 3 literales en cada disyunción),
crearemos polinomialmente una instancia 𝐴(𝐵) = 𝐺 de 3-color,
(un grafo 𝐺 tal que 𝐵 sea satisfacible si y sólo si 𝜒(𝐺) ≤ 3).

Sea 𝐵 = 𝐷₁ ∧ 𝐷₂ ∧ ⋯ ∧ 𝐷ₘ una fórmula booleana en 3-CNF, instancia de 3-SAT,
sobre un conjunto de 𝑛 variables 𝑋 = {𝑥₁, …, 𝑥ₙ} y 𝑚 cláusulas,
donde cada cláusula o disyunción tiene tres literales:

𝐷ⱼ = (ℓⱼ₁ ∨ ℓⱼ₂ ∨ ℓⱼ₃) para 1 ≤ 𝑗 ≤ 𝑚

con 2𝑛 literales ℓⱼᵣ ∈ {𝑥ᵢ, 𝑥̅ᵢ} para algún 𝑖 ∈ {1, …, 𝑛} y 𝑟 ∈ {1, 2, 3}.

\newpage

Construimos a partir de 𝐵 un grafo 𝐺 = (𝑉, 𝐸) dando sus vértices y sus lados:

- Vértices:
  - Vértices especiales: 𝑠 y 𝑡.
  - Para cada variable 𝑥ᵢ: 𝑣ₓᵢ y 𝑣ₓ̅ᵢ ($2𝑛$ vértices $𝑣_ℓ$).
  - Para cada clausula 𝐷ⱼ: 𝑒₁ⱼ, 𝑒₂ⱼ, 𝑒₃ⱼ, 𝑎₁ⱼ, 𝑎₂ⱼ, 𝑎₃ⱼ ($6𝑚$ vértices)
    - $\{𝑒ₖⱼ\} ∪ \{𝑎ₖⱼ\}; k=1,2,3\ j=1,...,m$
- Lados:  
  construyen dos estructuras disjuntas, más algunos lados extras que las unen
  - Abanico de triángulos (comparten el vértice 𝑡)
    - $2𝑛$ lados $𝑡𝑣_ℓ$
      uno por cada literal ℓ.
    - 𝑛 lados 𝑣ₓ𝑣ₓ̅
      uno por variable 𝑥, para cada una tenemos un triángulo 𝑡, 𝑣ₓ, 𝑣ₓ̅.
  - Garras (una por cláusula)
    - $3𝑚$ lados 𝑎₁ⱼ𝑎₂ⱼ, 𝑎₁ⱼ𝑎₃ⱼ, 𝑎₃ⱼ𝑎₂ⱼ ($𝑗 = 1, 2, …, 𝑚$)  
        Para cada 𝑗 tenemos un triángulo con los vértices 𝑎₁ⱼ, 𝑎₂ⱼ, 𝑎₃ⱼ
    - $3𝑚$ lados 𝑒ₖⱼ𝑎ₖⱼ ($𝑘 = 1, 2, 3; 𝑗 = 1, 2, …, 𝑚$)  
        los 𝑒 son como "uñas" que salen de los 𝑎.
        Para cada 𝑗, los 𝑎 y los 𝑒 forman una especie de "garra".
  - Uniones
    - lado 𝑠𝑡
    - $3𝑚$ lados 𝑠𝑒ₖⱼ ($𝑘 = 1, 2, 3;\ 𝑗 = 1, 2, …, 𝑚$)
    - $3𝑚$ lados $𝑒_{kj}𝑣_{ℓ_{kj}}$ ($𝑘 = 1, 2, 3;\ 𝑗 = 1, 2, …, 𝑚$)  
        $𝑣_{ℓ_{kj}}$ es el vértice del literal que ocupa la posición 𝑘 en 𝐷ⱼ.

La construcción tiene tamaño polinomial:

- vertices:
  - listados siguiendo los nombres de las variables y el número de las cláusulas,  
    en total son $2 + 2𝑛 + 6𝑚$
- lados:
  - siguiendo las variables y los literales de cada cláusula,  
    son $1 + 3𝑛 + 12𝑚$ lados
  - se especifica dónde va cada uno de fotma simple

##### Mostramos que 𝐵 es satisfacible sii 𝐺 es 3-colorable

Como 𝐺 tiene triángulos, entonces 𝜒(𝐺) ≥ 3. Así que 𝜒(𝐺) ≤ 3 sii 𝜒(𝐺) = 3.

Entonces lo que hay que probar es que: 𝐵 es satisfacible ⇔ 𝜒(𝐺) = 3

Distingamos entre variables y asignamientos de valores a las variables.  
Un asignamiento de valores, es darle valor 1 o 0 a cada variable.  
Por lo tanto, un asignamiento de valores es un vector de bits en {0, 1}ⁿ,  
así que lo denotaremos por $\vec{b}$.

- 𝑥($\vec{b}$) es el valor que asume la variable 𝑥 en ese asignamiento.  
  Por ejemplo, si $𝑛 = 4$, $𝑥₂(1, 0, 1, 1) = 0$, pero $𝑥₄(1, 0, 1, 1) = 1$.
- ℓ($\vec{b}$) el valor que asume el literal ℓ.  
  Por ejemplo: $\overline{x}₃(1, 0, 1, 1) = 0$, $𝑥₃(1, 0, 1, 1) = 1$
- 𝐷ⱼ($\vec{b}$) es el valor que asume toda la disyunción  
- 𝐵($\vec{b}$) el valor que asume toda la expresión booleana.

\newpage

1. (⇒) 𝐵 satisfacible ⇒ 𝜒(𝐺) = 3

    Un coloreo propio de 𝐺 con 3 colores.

    Hay un asignamiento de valores a las variables de 𝐵 que la vuelve verdadera.  
    Es decir, existe un $\vec{b} ∈ {0, 1}ⁿ$ tal que $𝐵(\vec{b}) = 1$.

    Usaremos los colores {0, 1, 2}.  
    Al ir coloreando los vértices, iremos chequeando que el coloreo sea propio;
    es decir, que en cada lado donde los dos vértices ya hayan sido coloreados,
    los extremos tengan colores distintos.  

    1. Vértices $𝑣_ℓ$:  
        coloreamos $𝑐(𝑣_ℓ) = ℓ(\vec{b}$)  
        Ahora 𝑣ₓ𝑣ₓ̅ forman lado, así que tenemos que chequearlos:  
          $𝑐(𝑣_{\overline{x}}) = \overline{x}(\vec{b}) = 1 − 𝑥(\vec{b}) ≠ 𝑥(\vec{b}) = 𝑐(𝑣ₓ)$  
          𝑣ₓ𝑣ₓ̅ no crea problemas.  

    2. Vértices 𝑠 y 𝑡:  
        $𝑐(𝑠) = 1\ y\ 𝑐(𝑡) = 2$  
        - Como $𝑐(𝑠) ≠ 𝑐(𝑡)$, entonces 𝑠𝑡 no crea problemas.
        - Como $𝑐(𝑡) = 2$ y $𝑐(𝑣_ℓ) ∈ {0, 1}$, entonces $𝑡𝑣_ℓ$ no crea problemas.

    3. Las garras (vértices 𝑎 y 𝑒):  
        Como $𝐵(\vec{b}) = 1\ y\ 𝐵 = 𝐷₁ ∧ … ∧ 𝐷ₘ, ⇒ 𝐷ⱼ(\vec{b}) = 1$ para todo 𝑗.  
        Como $𝐷ⱼ = ℓ₁ⱼ ∨ ℓ₂ⱼ ∨ ℓ₃$ⱼ,  
          ⇒ para todo 𝑗 existe al menos un 𝑘 tal que:  
            $ℓₖⱼ(\vec{b}) = 1$       (‡)  
        Si hay más de un 𝑘 para un 𝑗, elegimos uno solo,
        por ejemplo el primero.  
        - Coloreo de los 𝑎ᵣⱼ:  
            Para cada 𝑗:  
              $𝑐(𝑎ₖⱼ) = 2$  
            Para los 𝑎ᵣⱼ con $𝑟 ≠ 𝑘$ (los otros 2), uno con 1 y otro con 0.  
            ⇒ todos los vértices del triángulo de los 𝑎ᵣⱼ son de distinto color,
              no crea problemas.
        - Coloreo de los 𝑒ᵣⱼ:  
          Están unidos con 𝑠, algunos $𝑣_ℓ$ y los 𝑎.  
          Coloreamos, para cada 𝑗:  
            $𝑐(𝑒ᵣⱼ) = 2$ para los dos 𝑟 ≠ 𝑘ⱼ  
            $𝑐(𝑒ₖⱼ) = 0$  
          - Para 𝑟 ≠ 𝑘 tenemos $𝑐(𝑒ᵣⱼ) = 2$ y $𝑐(𝑎ᵣⱼ) ∈ {0, 1}$,  
            ⇒ 𝑒ᵣⱼ𝑎ᵣⱼ no crea problemas para esos 𝑟.
          - Como 𝑐(𝑒ₖⱼ) = 0 y 𝑐(𝑎ₖⱼ) = 2 ⇒ 𝑒ₖⱼ𝑎ₖⱼ no crea problemas.  
          ⇒ Las "garras" están coloreadas de forma tal de no tener problemas internos.

    4. Lados que conectan las garras con el resto del grafo:
        - Veamos 𝑠, está conectado con todos los 𝑒:  
            el lado 𝑠𝑒ᵢⱼ no crea problemas pues $𝑐(𝑠) = 1$ y $𝑐(𝑒ᵢⱼ) ∈ {2, 0}$.
        - Sólo nos queda ver los lados $𝑒_{rj}𝑣_{ℓ_{rj}}$:  
          - Para 𝑟 ≠ 𝑘:  
            - $𝑐(𝑒_{rj}) = 2\ y\ 𝑐(𝑣_{ℓ_{rj}}) ∈ {0, 1} \implies 𝑒_{rj}𝑣_{ℓ_{rj}}$ no crea problemas.
          - Para 𝑟 = 𝑘:  
            - 𝑐($𝑣_{ℓ_{kj}}$) = ℓₖⱼ($\vec{b}$) = 1 por (‡).
            - Como 𝑐(𝑒ₖⱼ) = 0 y 𝑐($𝑣_{ℓ_{kj}}$) = 1 ⇒ 𝑒ₖⱼ$𝑣_{ℓ_{kj}}$ no crea problemas.

    lo pudimos colorear y chequear ⇒ 𝐵 satisfacible ⇒ 𝜒(𝐺) = 3.

2. (⇐) 𝜒(𝐺) = 3 ⇒ 𝐵 satisfacible

    Sup. existe un coloreo propio 𝑐 de 𝐺 con tres colores.  
    A partir de 𝑐 debemos definir un $\vec{b}$ ∈ {0, 1}ⁿ tal que 𝐵($\vec{b}$) = 1.

    Definimos $\vec{b}$ usando el coloreo 𝑐 de la siguiente forma,
    con la notación de corchetes de Iverson [·]:  
      𝑏ᵢ = [𝑐(𝑣ₓᵢ) = 𝑐(𝑠)]  
    Es decir, 𝑏ᵢ = 1 si 𝑐(𝑣ₓᵢ) = 𝑐(𝑠), y 𝑏ᵢ = 0 si 𝑐(𝑣ₓᵢ) ≠ 𝑐(𝑠).

    Lema. Sea ℓ un literal con 𝑐($𝑣_ℓ$) = 𝑐(𝑠) ⇒ ℓ($\vec{b}$) = 1.

    - Si ℓ es una variable:  
      - ∃𝑖 con ℓ = 𝑥ᵢ.  
        Entonces decir 𝑐($𝑣_ℓ$) = 𝑐(𝑠) es lo mismo que decir 𝑐(𝑣ₓᵢ) = 𝑐(𝑠).  
        Por la definición de $\vec{b}$, esto implica que 𝑏ᵢ = 1,
        con lo que ℓ($\vec{b}$) = 𝑥ᵢ($\vec{b}$) = 𝑏ᵢ = 1.
    - Si ℓ es negación de una variable:
      - ∃𝑖 con ℓ = 𝑥̅ᵢ.
          1. Entonces decir 𝑐($𝑣_ℓ$) = 𝑐(𝑠) es lo mismo que 𝑐(𝑣ₓ̅ᵢ) = 𝑐(𝑠).
          2. Como 𝑣ₓᵢ𝑣ₓ̅ᵢ ∈ 𝐸, entonces 𝑐(𝑣ₓᵢ) ≠ 𝑐(𝑣ₓ̅ᵢ).
          3. Juntando [1] y [2] concluimos que 𝑐(𝑣ₓᵢ) ≠ 𝑐(𝑠).
          4. El punto [3] implica que 𝑏ᵢ = 0.
          5. Entonces ℓ($\vec{b}$) = 𝑥̅ᵢ($\vec{b}$) = 1 − 𝑥ᵢ($\vec{b}$) = 1 − 𝑏ᵢ = 1 − 0 = 1.
    - En cualquiera de los casos hemos probado que:  
      ($𝑣_ℓ$) = 𝑐(𝑠) ⇒ ℓ($\vec{b}$) = 1

    Ahora, sea 𝑗 ∈ {1, 2, …, 𝑚}.  
    Como los 𝑎ₖⱼ forman un triángulo y 𝑐 colorea 𝐺 con tres colores,
    entonces los tres colores deben estar representados en ese triángulo.  
    En particular, existe un 𝑞 tal que: 𝑐($𝑎_{𝑞𝑗}$) = 𝑐(𝑡)

    Analicemos el color posible del $𝑒_{𝑞𝑗}$ asociado a $𝑎_{𝑞𝑗}$:

    1. $𝑒_{𝑞𝑗}𝑎_{𝑞𝑗} ∈ 𝐸 ⇒ 𝑐(𝑒_{𝑞𝑗}) ≠ 𝑐(𝑎_{𝑞𝑗}) = 𝑐(𝑡)$.
    2. $𝑒_{𝑞𝑗}𝑠 ∈ 𝐸 ⇒ 𝑐(𝑒_{𝑞𝑗}) ≠ 𝑐(𝑠)$.

    ⇒ $𝑒_{𝑞𝑗}$ tiene el tercer color,
    diferente a 𝑠 y 𝑡 (𝑠𝑡 ∈ 𝐸 ⇒ 𝑐(𝑠) ≠ 𝑐(𝑡)).

    Ahora analicemos el vértice $𝑣_{ℓ_{𝑞𝑗}}$:

    1. $𝑣_{ℓ_{𝑞𝑗}}𝑒_{𝑞𝑗} ∈ 𝐸 ⇒ 𝑐(𝑣_{ℓ_{𝑞𝑗}}) ≠ 𝑐(𝑒_{𝑞𝑗})$.
    2. $𝑣_{ℓ_{𝑞𝑗}}𝑡 ∈ 𝐸 ⇒ 𝑐(𝑣_{ℓ_{𝑞𝑗}}) ≠ 𝑐(𝑡)$.

    Como $𝑒_{𝑞𝑗}$ tiene el tercer color ⇒ $𝑣_{ℓ_{𝑞𝑗}}$ tiene el color de 𝑠:  
      𝑐($𝑣_{ℓ_{𝑞𝑗}}$) = 𝑐(𝑠)  
    pues sólo hay 3 colores disponibles.

    Probamos antes que eso implica que $ℓ_{𝑞𝑗}$($\vec{b}$) = 1.  
    Como 𝐷ⱼ = ℓ₁ⱼ ∨ ℓ₂ⱼ ∨ ℓ₃ⱼ ⇒ $ℓ_{𝑞𝑗}$($\vec{b}$) = 1 implica que 𝐷ⱼ($\vec{b}$) = 1.

    Como 𝑗 era cualquiera en {1, 2, …, 𝑚} ⇒ 𝐷ⱼ($\vec{b}$) = 1 para todo 𝑗.  
    Como 𝐵 = 𝐷₁ ∧ … ∧ 𝐷ₘ, lo anterior implica que 𝐵($\vec{b}$) = 1,
    así que 𝐵 es satisfacible y hemos concluido la prueba.■

\newpage

### Matrimonio 3D

Def. Un hipergrafo es un par (𝑉, 𝐸), donde 𝑉 es un conjunto de vértices y
𝐸 ⊆ 𝒫(𝑉) es una familia de subconjuntos de 𝑉, llamados lados.

Def. Un 𝑟-hipergrafo es un par (𝑉, 𝐸) donde cada lado tiene cardinalidad 𝑟;  
es decir, 𝐸 ⊆ {𝐴 ⊆ 𝑉 : |𝐴| = 𝑟}.  
Un grafo es un 2-hipergrafo.

Def. Un 𝑟-hipergrafo es 𝑘-partito si 𝑉 se puede dividir en 𝑘 partes disjuntas
de forma que cada lado contiene a lo sumo un vértice de cada parte.

Def. Un 3-hipergrafo es tripartito si existen conjuntos 𝑋₁, 𝑋₂, 𝑋₃,
disjuntos dos a dos,  
tales que 𝑉 = 𝑋₁ ∪ 𝑋₂ ∪ 𝑋₃ y todo lado es de la forma {𝑥₁, 𝑥₂, 𝑥₃},
con 𝑥ᵢ ∈ 𝑋ᵢ para 𝑖 = 1, 2, 3.

Def. Un matching en un hipergrafo es una familia de lados disjuntos dos a dos.
Un matching cubre todos los vértices si cada vértice pertenece a uno de sus
lados; al ser disjuntos, ese lado es único.

Problema (Matrimonio 3D): dado un 3-hipergrafo tripartito con partes 𝑋₁, 𝑋₂,
𝑋₃ de igual cardinalidad, ¿existe un matching que cubra todos los vértices?

\newpage

#### Matrimonio 3D es NP-completo

Teo. Matrimonio 3D es NP-completo.

Prueba:

1. Matrimonio 3D ∈ NP
    - Dado un matching, se verifica en tiempo polinomial que sus ternas son
      disjuntas y cubren todos los vértices.
2. Matrimonio 3D es NP-hard
    - Reducimos 3-SAT a Matrimonio 3D.

Sea 𝐵 = 𝐷₁ ∧ ⋯ ∧ 𝐷ₘ una instancia de 3-SAT
con variables 𝑥₁,…,𝑥ₙ y cláusulas 𝐷ⱼ = ℓⱼ₁ ∨ ℓⱼ₂ ∨ ℓⱼ₃.

Sea [𝑞] = {1,…,𝑞}

- Para 𝑡 ∈ {1,2,3,4}
  - Sea 𝐴ₜ = {𝑎ᵢⱼᵗ : 𝑖 ∈ [𝑛], 𝑗 ∈ [𝑚]}  
    - Son cuatro conjuntos de vértices por variable y cláusula  
    - Cada 𝐴ₜ tiene 𝑛𝑚 vértices, uno por par variable-cláusula.

- Para 𝑡 ∈ {1,2}
  - Sea 𝐒ₜ = {𝑠ⱼᵗ : 𝑗 ∈ [𝑚]}
    - Los 𝐒ₜ son dos conjuntos de vértices por cláusula
    - Cada 𝐒ₜ tiene 𝑚 vértices, uno por cada cláusula de 𝐵
  - Sea 𝐆ₜ = {𝑔ₖᵗ : 𝑘 ∈ [𝑚(𝑛−1)]}
    - Los 𝐆ₜ son 2𝑚(𝑛 − 1) conjuntos de vértices de relleno
    - Cada 𝐆ₜ tiene 𝑚(𝑛 − 1) vértices

Construimos un 3-hipergrafo tripartito 𝐻 = (𝑉, 𝐸), con

- 𝑉 = 𝐴₁ ∪ 𝐴₂ ∪ 𝐴₃ ∪ 𝐴₄ ∪ 𝐒₁ ∪ 𝐒₂ ∪ 𝐆₁ ∪ 𝐆₂;
- partes:
  - 𝑋ₜ = 𝐴ₜ ∪ 𝐒ₜ ∪ 𝐆ₜ para 𝑡 ∈ {1,2}
    - 𝑋₁ = 𝐴₁ ∪ 𝐒₁ ∪ 𝐆₁
    - 𝑋₂ = 𝐴₂ ∪ 𝐒₂ ∪ 𝐆₂
  - 𝑋₃ = 𝐴₃ ∪ 𝐴₄

Cada parte tiene tamaño 2𝑛𝑚.  
Para abreviar, escribimos 𝑎𝑏𝑐 por la terna {𝑎, 𝑏, 𝑐}.

Definimos 𝐸 = 𝐸₀ ∪ 𝐸₁ ∪ 𝐸₂ ∪ 𝐸₃:

- 𝐸₀ = {𝑎ᵢⱼ¹𝑎ᵢⱼ²𝑎ᵢⱼ³ : 𝑖 ∈ [𝑛], 𝑗 ∈ [𝑚]};
- 𝐸₁ = {𝑎ᵢⱼ¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ⁴ : 𝑖 ∈ [𝑛], 𝑗 ∈ [𝑚]},  
  tomando 𝑗 + 1 = 1 cuando 𝑗 = 𝑚;
- 𝐸₂ = {𝑔ₖ¹𝑔ₖ²𝑧 : 𝑧 ∈ 𝑋₃, 𝑘 ∈ [𝑚(𝑛 − 1)]};
- para cada literal ℓⱼᵣ, definimos:
  - 𝑣ⱼᵣ = 𝑎ᵢⱼ³ si ℓⱼᵣ = 𝑥ᵢ,
  - 𝑣ⱼᵣ = 𝑎ᵢⱼ⁴ si ℓⱼᵣ = ¬𝑥ᵢ
  - luego 𝐸₃ = {𝑠ⱼ¹𝑠ⱼ²𝑣ⱼᵣ : 𝑗 ∈ [𝑚], 𝑟 ∈ [3]}.

La construcción tiene tamaño polinomial.  
Mostramos que 𝐻 tiene un matching perfecto sii 𝐵 es satisfacible.

\newpage

##### (⇒) 𝐻 tiene un matching perfecto ⇒ 𝐵 es satisfacible

Sea 𝑀 un matching perfecto de 𝐻
(con 2𝑛𝑚 lados, pues 𝐻 tiene 6𝑛𝑚 vértices)  

Veamos que 𝑎ᵢⱼʳ para 𝑟 = 1 o 2, no forman parte de 𝐸₂ o 𝐸₃  
⇒ deben estar en los lados de 𝑀 que pertencen a 𝐸₀ o 𝐸₁.

Fijemos 𝑖 y 𝑗:

- por lo anterior, 𝑎ᵢⱼ¹ debe estar en algún lado de 𝑀 que esté en 𝐸₀ o 𝐸₁
  - Sup que está en un lado de 𝑀 que está en 𝐸₀ (en un lado de 𝐸(𝑀) ∩ 𝐸₀)
    - ⇒ solo puede estar en el lado 𝑎ᵢⱼ¹𝑎ᵢⱼ²𝑎ᵢⱼ³
      - ⇒ 𝑎ᵢⱼ¹𝑎ᵢⱼ²𝑎ᵢⱼ³ es un lado de 𝑀
        - ⇒ 𝑎ᵢⱼ¹ no puede estar en ningún otro lado de 𝑀
    - 𝑎ᵢⱼ¹ está en el lado 𝑎ᵢⱼ¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ⁴
      - ⇒ 𝑎ᵢⱼ¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ⁴ no es un lado de 𝑀
        - ∵ 𝑀 es matching completo
            ⇒ el vértice 𝑎ᵢⱼ₊₁² debe estar en algún lado de 𝑀
        - ∵ 𝑎ᵢⱼ¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ⁴ no es lado de 𝑀
            ⇒ el único lado que le queda es el lado 𝑎ᵢⱼ₊₁¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ₊₁³ de 𝐸₀.
            ⇒ el vértice 𝑎ᵢⱼ₊₁¹ también está en algun lado de 𝐸(𝑀) ∩ 𝐸₀.
    - Dado 𝑎ᵢⱼ¹ en 𝐸(𝑀) ∩ 𝐸₀ ⇒ 𝑎ᵢⱼ₊₁¹ en 𝐸(𝑀) ∩ 𝐸₀.
      - si para algun 𝑗 genérico 𝑎ᵢⱼ¹ está en 𝐸(𝑀) ∩ 𝐸₀
        ⇒ para todo los 𝑗 y ese 𝑖, 𝑎ᵢⱼ¹ está en 𝐸(𝑀) ∩ 𝐸₀.
  - Análogamente, si 𝑎ᵢⱼ¹ está cubierto por una terna de 𝐸₁,
    la cobertura fuerza las ternas de 𝐸₁ para todos los índices 𝑗.

Así, para cada 𝑖 se da exactamente uno de estos casos:

1. todas las ternas asociadas a 𝑖 se toman de 𝐸₀
2. todas se toman de 𝐸₁.

Definimos a partir del matching, un vector $\vec{b}$ ∈ {0,1}ⁿ con

- 𝑏ᵢ = 0 para los 𝑖 en los que se cumple el caso 1
- 𝑏ᵢ = 1 para los que se cumple el caso 2

Veamos que esto satisface a 𝐵:

- Para todo 𝑗 ∈ [𝑚]
  - los vertices 𝑠ⱼ¹, 𝑠ⱼ² deben estar en algun lado de 𝑀.  
    los únicos lados que los tienen son los lados de 𝐸₃, que son de la forma 𝑠ⱼ¹𝑠ⱼ²𝑣ⱼᵣ
    - ⇒ para todo 𝑗 debe existir un 𝑟ⱼ ∈ {1, 2, 3}
      tal que 𝑠ⱼ¹𝑠ⱼ²𝑣_{𝑗𝑟ⱼ} es un lado de 𝑀.
      (y como 𝑀 es matching el 𝑟ⱼ es único)
    - Por definición de 𝑣_{𝑗𝑟ⱼ} existe un 𝑖 ∈ [n] y 𝑡 ∈ {3, 4}
      tal que 𝑣_{𝑗𝑟ⱼ} = 𝑎ᵢⱼᵗ.
      - ∵ ese vertice 𝑎ᵢⱼᵗ está en el lado 𝑠ⱼ¹𝑠ⱼ²𝑣_{𝑗𝑟ⱼ} de 𝑀,
        ⇒ no puede estar en ningún otro lado de 𝑀.
      - Sup. 𝑣_{𝑗𝑟ⱼ} = 𝑎ᵢⱼ³
        - ⇒ por lo anterior, el lado 𝑎ᵢⱼ¹𝑎ᵢⱼ²𝑎ᵢⱼ³ de 𝐸₀ no puede estar en 𝑀,
          pues 𝑣_{𝑗𝑟ⱼ} = 𝑎ᵢⱼ³ es uno de sus vértices.
          - ⇒ no se da el caso 0 para 𝑖 ⇒ se da el caso 1.  
            ⇒ 𝑏ᵢ = 1
            - ⇒ 𝑣_{𝑗𝑟ⱼ} = 𝑎ᵢⱼ³ sólo puede ocurrir si ℓ_{𝑗𝑟ⱼ} = 𝑥ᵢ
              - ⇒ ℓ_{𝑗𝑟ⱼ} ($\vec{b}$) = 𝑥ᵢ ($\vec{b}$) = 𝑏ᵢ = 1
              - ⇒ 𝐷ⱼ($\vec{b}$) = 1 en este caso
      - Sup. 𝑣_{𝑗𝑟ⱼ} = 𝑎ᵢⱼ⁴
        - ⇒ 𝑎ᵢⱼ¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ⁴ no está en 𝑀
          - ⇒ No se da el caso 1 para 𝑖 ⇒ se da el caso 0.  
            ⇒ 𝑏ᵢ = 0
            - ⇒ 𝑣_{𝑗𝑟ⱼ} = 𝑎ᵢⱼ⁴ sólo puede ocurrir si ℓⱼᵣ = 𝑥̅ᵢ
              - ⇒ ℓ_{𝑗𝑟ⱼ}($\vec{b}$) = (𝑥̅ᵢ)($\vec{b}$) = 1 − 𝑏ᵢ = 1 − 0 = 1
                - ⇒ 𝐷ⱼ(𝑏) = 1 también en este caso.
      - ∵ 𝐷ⱼ(𝑏) = 1 para todo 𝑗, concluimos que B(𝑏) = 1.

\newpage

##### (⇐) 𝐵 es satisfacible ⇒ 𝐻 tiene un matching perfecto

Sea $\vec{b}$ ∈ {0,1}ⁿ tal que 𝐵($\vec{b}$) = 1.  
𝐵($\vec{b}$) = 1 ⇒ 𝐷ⱼ($\vec{b}$) = 1 para todo 𝑗  
⇒ Para todo 𝑗 existe 𝑟ⱼ tal que ℓ_{𝑗𝑟ⱼ}($\vec{b}$) = 1
(si hay mas de uno, elejimos uno).

Ahora definamos el matching 𝑀  
sus lados van a ser 𝐹₀ ∪ 𝐹₁ ∪ 𝐹₂ ∪ 𝐹₃ con Fᵢ ⊆ 𝐸ᵢ

donde:

- 𝐹₀ = {𝑎ᵢⱼ¹𝑎ᵢⱼ²𝑎ᵢⱼ³ : 𝑗 ∈ [𝑚], 𝑖 ∈ [n] tq 𝑏ᵢ = 0}
- 𝐹₁ = {𝑎ᵢⱼ¹𝑎ᵢⱼ₊₁²𝑎ᵢⱼ⁴ : 𝑗 ∈ [𝑚], 𝑖 ∈ [n] tq 𝑏ᵢ = 1}
- 𝐹₃ = {𝑠ⱼ¹𝑠ⱼ²𝑣ⱼᵣⱼ : 𝑗 ∈ [𝑚]}  
- 𝐹₀ y 𝐹₁ son disjuntas entre sí,
  pues para cada variable se elige un solo caso.
- Ambos 𝐹₀ y 𝐹₁ son disjuntos de 𝐹₃
  - si no fuera asi, existiría 𝑗 tal que
    𝑣ⱼᵣⱼ aparece en algun lado de 𝑀 en 𝐹₀ y 𝐹₁.  
    - Supongamos existe
      - Sup. ℓⱼᵣⱼ = 𝑥ᵢ para algún 𝑖
        - por definición de 𝑟ⱼ tenemos ℓ_{𝑗𝑟ⱼ}($\vec{b}$) = 1  
          ⇒ 1 = ℓ_{𝑗𝑟ⱼ}($\vec{b}$) = 𝑥ᵢ($\vec{b}$) = 𝑏ᵢ
        - ∵ ℓⱼᵣⱼ = 𝑥ᵢ ⇒ 𝑣ⱼᵣⱼ = 𝑎ᵢⱼ³
          - ∵ los 𝑎³ no están en 𝐸₁  
            ⇒ debe aparecer en 𝐹₀
            - pero por defininción de 𝐹₀, 𝑏ᵢ = 0
              - vimos que no lo es, contradicción
      - Sup. ℓⱼᵣⱼ = 𝑥̅ᵢ para algún 𝑖
        - ℓ_{𝑗𝑟ⱼ}($\vec{b}$) = 1 = 𝑥̅ᵢ($\vec{b}$) = 1 - 𝑏ᵢ  
          ⇒ 𝑏ᵢ = 0
        - ∵ ℓⱼᵣⱼ = 𝑥̅ᵢ ⇒ 𝑣ⱼᵣⱼ = 𝑎ᵢⱼ⁴
          - ∵ los 𝑎⁴ no están en 𝐸₀  
            ⇒ debe aparecer en 𝐹₁
            - pero por defininción de 𝐹₁, 𝑏ᵢ = 1
              - vimos que no lo es, contradicción

Sea 𝑁 = {𝑥 ∈ 𝑋₃ vértices no cubiertos por 𝐹₀ ∪ 𝐹₁ ∪ 𝐹₃}  
Sea 𝑋₃ - 𝑁 = {𝑥 ∈ 𝑋₃ vértices cubiertos por 𝐹₀ ∪ 𝐹₁ ∪ 𝐹₃}  

Digamos que hay 𝑝 índices 𝑖 con 𝑏ᵢ = 0 y 𝑞 índices 𝑖 con 𝑏ᵢ = 1
(𝑝 + 𝑞 = 𝑛)  
⇒ en los lados de 𝐹₀ hay 𝑝𝑚 𝑎ᵢⱼ³s y en los de 𝐹₁ hay 𝑞𝑚 𝑎ᵢⱼ⁴s  
⇒ el total de 𝑎ᵢⱼᵗs (con 𝑡 ∈ {3, 4})
  que aparecen en 𝐹₀ o 𝐹₁ es 𝑝𝑚 + 𝑞𝑚 = 𝑛𝑚  

Para cada 𝑗 ∈ [𝑚], para 𝐹₃ tenemos el lado 𝑠ⱼ¹𝑠ⱼ²𝑣ⱼᵣⱼ
y 𝑣ⱼᵣⱼ es un 𝑎ᵢⱼᵗ para algún 𝑖 ∈ [n], 𝑡 ∈ {3, 4}  
son 𝑚 vértices más

Entonces el total de vértices de 𝑋₃ que aparecen en que aparecen en
𝐹₀ ∪ 𝐹₁ ∪ 𝐹₃ es 𝑛𝑚 + 𝑚

⇒ |𝑁| = |𝑋₃| − |𝑋₃ - 𝑁| = 2𝑛𝑚 - (𝑛𝑚 + 𝑚) = 𝑚(𝑛 - 1)  
⇒ hay biyección entre 𝑁 y el conjunto [𝑚(𝑛−1)]

Sea ƒ : [𝑚(𝑛−1)] → 𝑁 una biyección  
Sea 𝐹₂ = {𝑔ₖ¹𝑔ₖ²ƒ(𝑘) : 𝑘 ∈ [𝑚(𝑛−1)]}.  
∵ ƒ(𝑘) ∈ 𝑁 y 𝑔ₖ¹ y 𝑔ₖ² solo aparecen en 𝐸₂  
⇒ 𝐹₂ es disjunto de 𝐹₀, 𝐹₁ y 𝐹₃
∵ ƒ es inyectiva
⇒ los lados de 𝐹₂ son disjuntas entre sí

∵ todas las aristas son disjuntas dos a dos
⇒ 𝑀 es un matching

∵ |𝐹₀| + |𝐹₁| + |𝐹₂| + |𝐹₃| = 2𝑛𝑚  
⇒ cubren 3 × 2𝑛𝑚 = 6𝑛𝑚 vértices, el total de vértices de 𝐻.  

⇒ 𝑀 es perfecto. ■

---

\newpage

## Códigos

### Corrección de errores

Def. 40 La distancia de Hamming entre dos palabras 𝛼, 𝛾 ∈ {0, 1}∗ es  
𝑑𝐻 = #{𝑖 : 𝛼𝑖 ≠ 𝛾𝑖 }.

Def. 41 El disco de radios alrededor de 𝛼 ∈ $\{0, 1\}^{𝑛}$ es  
$𝐷_{𝑟}$(𝛼) = {𝛾 ∈ $\{0, 1\}^{𝑛}$ : 𝑑𝐻 (𝛼, 𝛾) ≤ 𝑟}

Def. 42 Un código 𝐶 ⊆ $\{0, 1\}^{𝑛}$ detecta (hasta) 𝑟 errores si  
∀𝛼 ∈ 𝐶 : 𝐷𝑟 (𝛼) ∩ 𝐶 = {𝛼}

Def. 43 Un código 𝐶 ⊆ $\{0, 1\}^{𝑛}$ corrige hasta 𝑡 errores si  
∀𝛼, 𝛾 ∈ 𝐶 : 𝛼 ≠ 𝛾 : 𝐷𝑡(𝛼) ∩ 𝐷𝑡(𝛾) = ∅

Def. 44 Dado 𝐶 ⊆ $\{0, 1\}^{𝑛}$, definimos  
𝛿(𝐶) = min{𝑑𝐻 (𝛼, 𝛾) : 𝛼, 𝛾 ∈ 𝐶 ∧ 𝛼 ≠ 𝛾}

Teo. 21 Sea 𝐶 ⊆ $\{0, 1\}^{𝑛}$ y 𝛿 = 𝛿(𝐶). Entonces:

1) 𝐶 detecta 𝛿 − 1 errores, pero no detecta 𝛿;
2) Si 𝑡 = floor((𝛿−1)/2), entonces 𝐶 corrige 𝑡 errores pero no 𝑡 + 1.

#### Cota de Hamming

Sean 𝐶 ⊆ $\{0, 1\}^{𝑛}$; 𝛿 = 𝛿(𝑐) y 𝑡 = floor((𝛿−1)/2)  
Entonces:  
$$\vert{}C\vert{} \le \frac{2^n}{\sum_{k=0}^{t} \binom{n}{k}} = \frac{2^n}{1 + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{t}}$$

Prueba:

Sea 𝐴 = $∪_{𝑣 ∈ 𝐶}$ 𝐷𝑡(𝑣).  
∵ 𝑡 = floor((𝛿−1)/2),
  ⇒ 𝐶 corrige 𝑡 errores  
  ∀𝑣, 𝑤 ∈ 𝐶 : 𝑣 ≠ 𝑤 : 𝐷𝑡(𝑣) ∩ 𝐷𝑡(𝑤) = ∅
    (la unión 𝐴 es disjunta)

  ⇒ |𝐴| = $∑_{𝑣 ∈ 𝐶}$ |𝐷𝑡(𝑣)|

Sean 𝑆𝑟(𝑣) = {𝑤 ∈ $\{0, 1\}^{𝑛}$ : 𝑑𝐻(𝑣, 𝑤) = 𝑟}  
⇒ 𝐷𝑡(𝑣) = $∪_{𝑟 = 0}^{𝑡}$ 𝑆𝑟(𝑣) (unión obviamente disjunta)

|𝐷𝑡(𝑣)| = $∑_{𝑟 = 0}^{𝑡}$ |𝑆𝑟(𝑣)|

veamos cuanto vale |𝑆𝑟(𝑣)|:

𝑤 ∈ 𝑆𝑟(𝑣) ⇔ 𝑑𝐻(𝑣, 𝑤) = 𝑟
⇔ 𝑤 difiere en exactamente 𝑟 bits de 𝑣

⇒  hay un subconjunto de los 𝑛 bits de las palabras que tiene 𝑟 elementos tq
𝑤 difiere de 𝑣 en esos 𝑟 bits.

- dado 𝑤 ∈ 𝑆𝑟(𝑣) puedo obtener 𝑟 bits de en los que 𝑤 difiere de 𝑣
- dado un conjunto de 𝑟 bits puedo obtener un 𝑤 tal que 𝑑𝐻(𝑣, 𝑤) = 𝑟

⇒ hay biyección entre 𝑆𝑟(𝑣) y el conjunto de subconjuntos de 𝑟 bits

⇒ la cardinalidad de estos 2 es la misma:  
|𝑆𝑟(𝑣)| = 𝑛𝐶𝑟 ⇒ |𝐷𝑡(𝑣)| = $∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟

|𝐴| = $∑_{𝑣 ∈ 𝐶}$ |𝐷𝑡(𝑣)| = $∑_{𝑣 ∈ 𝐶}$ $∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟

$∑_{𝑣 ∈ 𝐶}$ $∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟 es |𝐶| veces lo mismo ($∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟)

⇒ |𝐴| = |𝐶| $∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟

⇒ |𝐶| = |𝐴| / $∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟

∵ 𝐴 ⊆ $\{0, 1\}^{𝑛}$ ⇒ |𝐴| ≤ $2^{𝑛}$  
⇒ |𝐶| ≤ $2^{𝑛}$ / $∑_{𝑟 = 0}^{𝑡}$ 𝑛𝐶𝑟

### Teorema de la Distancia Mínima y la Matriz de Chequeo

Teo. 22 Sea 𝐶 ≠ {0} un código lineal con matriz de chequeo 𝐻.
  Entonces 𝛿(𝐶) es el mínimo número de columnas LD de 𝐻

Prueba:

Sea $𝐻^{(𝑗)}$ la columna 𝑗-ésima de 𝐻.

1. Tomemos un conjunto de 𝑠 columnas linealmente dependientes  
  $𝐻^{(𝑗₁)}$, …, $𝐻^{(𝑗ₛ)}$, con 𝑗₁, …, 𝑗ₛ distintos.  
    - ⇒ Existen escalares 𝑐₁, …, 𝑐ₛ, no todos nulos,
      tales que ∑ᵣ 𝑐ᵣ$𝐻^{(𝑗ᵣ)}$ = 0.
2. Definimos 𝑤 = ∑ᵣ 𝑐ᵣ𝑒ⱼᵣ,  
  donde 𝑒ⱼ es el vector que tiene un 1 en la coordenada 𝑗 y ceros en las demás.

    - ⇒ 𝐻𝑤ᵀ = ∑ᵣ 𝑐ᵣ$𝐻^{(𝑗ᵣ)}$ = 0,
    - así que 𝑤 ∈ 𝐶 = Nu(𝐻).
    - Como los índices son distintos y no todos los coeficientes son nulos,
      - 𝑤 ≠ 0;
      - además, su peso es a lo sumo 𝑠.
    - Por definición:  
      𝛿(𝐶) = min{wt(𝑢) : 𝑢 ∈ 𝐶 - {0}} = $wt_{\min}(𝐶)$.  
      Como 𝑤 ∈ 𝐶 y 𝑤 ≠ 0, 𝛿(𝐶) ≤ wt(𝑤) ≤ 𝑠.  
      Para todo conjunto de columnas LD
      - ⇒ 𝛿(𝐶) ≤ 𝑚  
        donde 𝑚 es el mínimo número de columnas LD de 𝐻.

Para la otra desigualdad, sea 𝑣 ∈ 𝐶 de peso 𝛿(𝐶).  
Como el código es binario,  
  ⇒ 𝑣 = $∑_{𝑟=1}^{𝛿(𝐶)}$ 𝑒ᵢᵣ para los índices distintos donde 𝑣 tiene un 1.  
Como 𝐻𝑣ᵀ = 0, resulta ∑ᵣ $𝐻^{(𝑖ᵣ)}$ = 0.  
⇒ esas 𝛿(𝐶) columnas son linealmente dependientes y 𝑚 ≤ 𝛿(𝐶).

Con ambas desigualdades, 𝛿(𝐶) = 𝑚. ■

\newpage

### Códigos cíclicos

#### Polinomio Generador

Sea 𝐶 cíclico y 𝑔(𝑥) su polinomio generador. Entonces

1. 𝐶 = {𝑝(𝑥) : 𝑔𝑟(𝑝(𝑥)) < 𝑛 ∧ 𝑔(𝑥) | 𝑝(𝑥)};  
  es decir, los códigos son los múltiplos de 𝑔(𝑥) con grado < 𝑛.
2. 𝐶 = {𝑔(𝑥) ◦ 𝑣(𝑥) : 𝑣 es un polinomio arbitrario}
    - 𝐶 = {𝑣(𝑥) ⊙ 𝑔(𝑥) : 𝑣 es un polinomio cualquiera}
3. 𝑔𝑟(𝑔(𝑥)) = 𝑛 − 𝑘 con 𝑘 = dim𝐶
4. 𝑔(𝑥) | 1 + $𝑥^{𝑛}$
5. Si 𝑔(𝑥) = 𝑔0 + 𝑔1𝑥 + … , entonces 𝑔0 = 1

Prueba:

Asumimos 𝐶 ≠ {0}; así, 𝑔 es un polinomio no nulo de grado menor que 𝑛.

##### Partes 1 y 2

Sea 𝐶₁ = {𝑝(𝑥) : gr(𝑝) < 𝑛 y 𝑔(𝑥) | 𝑝(𝑥)} y
𝐶₂ = {𝑣(𝑥) ⊙ 𝑔(𝑥) : 𝑣 es un polinomio cualquiera}.  
Como 𝑔(𝑥) ∈ 𝐶 y 𝐶 es un ideal
del anillo de polinomios módulo 1 + 𝑥ⁿ, 𝑣 ⊙ 𝑔 ∈ 𝐶 para todo 𝑣,
pues en el cociente 𝑣 representa su clase módulo 1 + 𝑥ⁿ;
equivalentemente,  
𝑣 ⊙ 𝑔 = (𝑣 mod (1 + 𝑥ⁿ)) ⊙ 𝑔.  
Por lo tanto, 𝐶₂ ⊆ 𝐶.

Tomemos 𝑝 ∈ 𝐶 y dividámoslo por 𝑔: 𝑝 = 𝑞𝑔 + 𝑟, con gr(𝑟) < gr(𝑔).  
En aritmética sobre {0,1}, 𝑟 = 𝑝 + 𝑞𝑔.  
Como gr(𝑟) < gr(𝑔) < 𝑛, reducir módulo 1 + 𝑥ⁿ no cambia 𝑟 ni 𝑝,
y obtenemos 𝑟 = 𝑝 + (𝑞 ⊙ 𝑔).  
Ambos términos pertenecen a 𝐶, así que 𝑟 ∈ 𝐶.

Pero 𝑔 es el polinomio no nulo de menor grado de 𝐶 y gr(𝑟) < gr(𝑔);  
por lo tanto, 𝑟 = 0. Así, 𝑝 = 𝑞𝑔 y 𝑝 ∈ 𝐶₁.  
Luego 𝐶 ⊆ 𝐶₁.

Finalmente, si 𝑝 ∈ 𝐶₁, existe 𝑞 tal que 𝑝 = 𝑞𝑔.  
Como gr(𝑝) < 𝑛, 𝑝 = 𝑝 mod (1 + 𝑥ⁿ) = 𝑞 ⊙ 𝑔,
de modo que 𝑝 ∈ 𝐶₂.  
Así, 𝐶₁ ⊆ 𝐶₂ ⊆ 𝐶 y 𝐶 = 𝐶₁ = 𝐶₂.
■

##### Parte 3

Sea 𝑡 = gr(𝑔).  
Por las partes anteriores,
los elementos de 𝐶 son los múltiplos 𝑞𝑔 de grado menor que 𝑛.  
Esto equivale a pedir gr(𝑞) < 𝑛 − 𝑡.  
Hay $2^{(𝑛−𝑡)}$ polinomios binarios 𝑞 con esa condición, incluido 𝑞 = 0.  
La aplicación 𝑞 ↦ 𝑞𝑔 es inyectiva porque 𝔽₂[𝑥] es un dominio de
integridad y 𝑔 ≠ 0.  
Entonces |𝐶| = $2^{(𝑛−𝑡)}$. Como dim(𝐶) = 𝑘, también |𝐶| = $2^{𝑘}$;
por lo tanto, 𝑘 = 𝑛 − 𝑡 y gr(𝑔) = 𝑛 − 𝑘. ■

##### Parte 4

Dividimos 1 + 𝑥ⁿ por 𝑔 y escribimos 1 + 𝑥ⁿ = 𝑞𝑔 + 𝑟,
con gr(𝑟) < gr(𝑔) < 𝑛. Al reducir módulo 1 + 𝑥ⁿ,
el lado izquierdo se anula y 𝑟 no cambia, así que 0 = (𝑞 ⊙ 𝑔) + 𝑟.  
Como estamos en característica 2, queda 𝑟 = 𝑞 ⊙ 𝑔 ∈ 𝐶.  
Por la minimalidad del grado de 𝑔, necesariamente 𝑟 = 0.  
Por lo tanto, 𝑔(𝑥) | (1 + 𝑥ⁿ). ■

##### Parte 5

Falta.
