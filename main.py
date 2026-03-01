import numpy as np
import matplotlib.pyplot as plt
import itertools
import time
import networkx as nx

# ==============================
# 1. Geração do Grafo
# ==============================

def gerar_grafo(N, seed=42):
    np.random.seed(seed)
    pontos = np.random.rand(N, 2) * 100
    return pontos

def distancia(a, b):
    return np.linalg.norm(a - b)

def matriz_distancias(pontos):
    N = len(pontos)
    D = np.zeros((N, N))
    for i in range(N):
        for j in range(N):
            D[i][j] = distancia(pontos[i], pontos[j])
    return D

# ==============================
# 2. Impressão do Caminho
# ==============================

def imprimir_caminho(nome, caminho, D):
    print(f"\n=== {nome} ===")
    total = 0
    for i in range(len(caminho)-1):
        a = caminho[i]
        b = caminho[i+1]
        d = D[a][b]
        total += d
        print(f"{a} -> {b} | dist = {d:.2f} | acumulado = {total:.2f}")
    print(f"Distância Total = {total:.2f}")

# ==============================
# 3. Força Bruta
# ==============================

def tsp_forca_bruta(D):
    N = len(D)
    melhor_caminho = None
    menor_dist = float('inf')
    
    for perm in itertools.permutations(range(1, N)):
        caminho = (0,) + perm + (0,)
        dist = sum(D[caminho[i]][caminho[i+1]] for i in range(N))
        if dist < menor_dist:
            menor_dist = dist
            melhor_caminho = caminho
            
    return melhor_caminho, menor_dist

# ==============================
# 4. Christofides
# ==============================

def tsp_christofides(pontos):
    N = len(pontos)
    G = nx.complete_graph(N)
    
    for i in range(N):
        for j in range(N):
            if i != j:
                G[i][j]['weight'] = distancia(pontos[i], pontos[j])
    
    # MST
    T = nx.minimum_spanning_tree(G, weight='weight')
    
    # Nós de grau ímpar
    odd_nodes = [v for v in T.nodes if T.degree(v) % 2 == 1]
    
    # Subgrafo induzido
    odd_subgraph = G.subgraph(odd_nodes)
    
    # Emparelhamento mínimo
    matching = nx.algorithms.matching.min_weight_matching(
        odd_subgraph, weight='weight'
    )
    
    # Multigrafo
    multigraph = nx.MultiGraph(T)
    multigraph.add_edges_from(matching)
    
    # Caminho Euleriano
    eulerian_circuit = list(nx.eulerian_circuit(multigraph))
    
    # Converter para Hamiltoniano
    visited = set()
    caminho = []
    
    for u, v in eulerian_circuit:
        if u not in visited:
            visited.add(u)
            caminho.append(u)
    
    caminho.append(caminho[0])
    
    return caminho

def calcular_distancia_total(caminho, D):
    return sum(D[caminho[i]][caminho[i+1]] for i in range(len(caminho)-1))

# ==============================
# 5. Plotagem
# ==============================

def plotar_lado_a_lado(pontos, caminho1, caminho2, titulo1, titulo2):
    fig, axs = plt.subplots(1, 2, figsize=(12, 5))
    x = pontos[:,0]
    y = pontos[:,1]

    # Força Bruta
    axs[0].scatter(x, y)
    for i in range(len(caminho1)-1):
        p1 = pontos[caminho1[i]]
        p2 = pontos[caminho1[i+1]]
        axs[0].plot([p1[0], p2[0]], [p1[1], p2[1]])
    for i,(xi,yi) in enumerate(pontos):
        axs[0].text(xi+1, yi+1, str(i))
    axs[0].set_title(titulo1)

    # Christofides
    axs[1].scatter(x, y)
    for i in range(len(caminho2)-1):
        p1 = pontos[caminho2[i]]
        p2 = pontos[caminho2[i+1]]
        axs[1].plot([p1[0], p2[0]], [p1[1], p2[1]])
    for i,(xi,yi) in enumerate(pontos):
        axs[1].text(xi+1, yi+1, str(i))
    axs[1].set_title(titulo2)

    plt.tight_layout()
    plt.show()

# ==============================
# 6. Execução
# ==============================

N = 9  # use <= 10 para força bruta

pontos = gerar_grafo(N)
D = matriz_distancias(pontos)

# ----- Força Bruta
inicio = time.time()
caminho_fb, dist_fb = tsp_forca_bruta(D)
tempo_fb = time.time() - inicio

# ----- Christofides
inicio = time.time()
caminho_ch = tsp_christofides(pontos)
tempo_ch = time.time() - inicio
dist_ch = calcular_distancia_total(caminho_ch, D)

# ==============================
# 7. Resultados
# ==============================

imprimir_caminho("FORÇA BRUTA (ÓTIMO)", caminho_fb, D)
print(f"Tempo Força Bruta: {tempo_fb:.6f} s")

imprimir_caminho("CHRISTOFIDES (HEURÍSTICA)", caminho_ch, D)
print(f"Tempo Christofides: {tempo_ch:.6f} s")

erro = ((dist_ch - dist_fb) / dist_fb) * 100
speedup = tempo_fb / tempo_ch

print(f"\nErro percentual de Christofides: {erro:.2f}%")
print(f"Speedup (Força Bruta / Christofides): {speedup:.2f}x")

# ==============================
# 8. Plot
# ==============================

plotar_lado_a_lado(
    pontos,
    caminho_fb,
    caminho_ch,
    "Força Bruta (Ótimo)",
    "Christofides"
)
