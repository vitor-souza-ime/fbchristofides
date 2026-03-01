# Benchmark: Força Bruta vs Algoritmo de Christofides no Problema do Caixeiro Viajante (TSP)

## 📌 Descrição

Este repositório apresenta um benchmark computacional comparando duas abordagens para o Problema do Caixeiro Viajante (Traveling Salesman Problem – TSP):

- 🔴 **Força Bruta (Solução Ótima)**
- 🔵 **Algoritmo de Christofides (Heurística 1.5-aproximada)**

O objetivo é analisar:

- Distância total do percurso
- Tempo de execução
- Erro percentual da heurística
- Speedup computacional

Além disso, o script:

- Imprime o caminho percorrido por cada algoritmo
- Plota os grafos lado a lado com o traçado do ciclo Hamiltoniano

---

## 🧠 Problema do Caixeiro Viajante (TSP)

O TSP consiste em encontrar o menor ciclo Hamiltoniano em um conjunto de N cidades, visitando cada cidade exatamente uma vez e retornando ao ponto inicial.

É um problema clássico da otimização combinatória e é classificado como **NP-difícil**.

---

## 🚀 Algoritmos Implementados

### 1️⃣ Força Bruta

- Avalia todas as permutações possíveis
- Complexidade: **O(n!)**
- Garante solução ótima
- Viável apenas para N pequeno (≤ 9 ou 10)

---

### 2️⃣ Algoritmo de Christofides

O algoritmo segue três etapas principais:

1. Construção da Árvore Geradora Mínima (MST)
2. Emparelhamento mínimo dos vértices de grau ímpar
3. Construção de circuito Euleriano e transformação em ciclo Hamiltoniano

Propriedades:

- Complexidade aproximada: **O(n³)**
- Garante solução com custo ≤ 1.5 × ótimo (para grafos métricos)

---

## 📊 Métricas Avaliadas

### 📌 Erro Percentual

\[
Erro(\%) = \frac{D_{Christofides} - D_{Ótimo}}{D_{Ótimo}} \times 100
\]

### ⚡ Speedup

\[
Speedup = \frac{Tempo_{ForçaBruta}}{Tempo_{Christofides}}
\]

---

## 📈 Saídas do Programa

O script gera:

- Caminho detalhado no terminal (com distâncias acumuladas)
- Tempo de execução de cada método
- Erro percentual da heurística
- Speedup
- Plot lado a lado:
  - Força Bruta (Ótimo)
  - Christofides (Heurística)

---

## 🛠️ Tecnologias Utilizadas

- Python 3
- NumPy
- Matplotlib
- NetworkX
- itertools
- time

---

## ▶️ Como Executar

Clone o repositório:

```bash
git clone https://github.com/vitor-souza-ime/fbchristofides.git
cd fbchristofides
````

Instale as dependências:

```bash
pip install numpy matplotlib networkx
```

Execute:

```bash
python tsp_benchmark.py
```

---

## ⚙️ Parâmetro Principal

No código:

```python
N = 9
```

⚠️ Valores acima de 10 tornam a Força Bruta inviável devido ao crescimento fatorial.

---

## 📌 Exemplo de Saída

```text
=== FORÇA BRUTA (ÓTIMO) ===
...
Tempo Força Bruta: 1.234567 s

=== CHRISTOFIDES (HEURÍSTICA) ===
...
Tempo Christofides: 0.002345 s

Erro percentual de Christofides: 2.81%
Speedup (Força Bruta / Christofides): 526.31x
```

---

## 🔬 Análise Teórica

| Método       | Complexidade | Ótimo? | Garantia Teórica |
| ------------ | ------------ | ------ | ---------------- |
| Força Bruta  | O(n!)        | Sim    | Ótimo global     |
| Christofides | O(n³)        | Não    | ≤ 1.5 × ótimo    |

O benchmark demonstra:

* Crescimento fatorial da força bruta
* Crescimento polinomial do Christofides
* Speedup exponencial à medida que N aumenta

---

## 📚 Aplicações

* Pesquisa Operacional
* Otimização Combinatória
* Algoritmos Aproximativos
* Análise de Complexidade
* Ensino de Estruturas de Dados e Algoritmos

---

## 👨‍🏫 Autor

Vitor Amadeu Souza
Professor e Pesquisador
Engenharia de Computação

---

## 📜 Licença

Este projeto possui finalidade educacional e acadêmica.
