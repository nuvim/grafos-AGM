import sys
import heapq
import time
import os

def ler_grafo():
    # le o grafo da entrada padrao, suporta formato proprio e tambem tsplib-like
    nome = "desconhecido"
    n_vertices = 0
    arestas = []
    adj = {}

    linhas = sys.stdin.read().splitlines()
    lendo_arestas = False

    for linha in linhas:
        linha = linha.strip()
        if not linha or linha == "EOF":
            continue

        if linha.startswith("NAME"):
            partes = linha.split(":")
            if len(partes) > 1:
                nome = partes[1].strip()
        elif linha.startswith("VERTICES"):
            partes = linha.split(":")
            if len(partes) > 1:
                n_vertices = int(partes[1].strip())
        elif linha.startswith("EDGE_LIST_SECTION"):
            lendo_arestas = True
            continue

        if lendo_arestas:
            p = linha.split()
            if len(p) >= 3:
                u = int(p[0])
                v = int(p[1])
                peso = float(p[2])
                arestas.append((u, v, peso))

    # monta lista de adjacencia pros dois lados (grafo nao direcionado)
    for i in range(n_vertices):
        adj[i] = []

    for u, v, peso in arestas:
        adj[u].append((v, peso))
        adj[v].append((u, peso))

    return nome, n_vertices, arestas, adj

def prim(adj, n):
    # prim com heap de prioridade - cresce a arvore a partir do vertice 0
    # complexidade: O((V+E) log V)
    visitado = [False] * n
    # (peso, vertice, pai) - pai pra saber qual aresta foi usada
    heap = [(0, 0, -1)]
    peso_total = 0
    arestas_agm = []
    vertices_visitados = 0

    while heap and vertices_visitados < n:
        peso, u, pai = heapq.heappop(heap)

        if visitado[u]:
            # lazy deletion - ignora entradas velhas do heap
            continue

        visitado[u] = True
        vertices_visitados += 1
        peso_total += peso

        if pai >= 0:
            arestas_agm.append((pai, u, peso))

        # coloca as arestas do novo vertice na heap
        for v, w in adj[u]:
            if not visitado[v]:
                heapq.heappush(heap, (w, v, u))

    return peso_total, arestas_agm

# union-find com path compression e union by rank
# quase O(1) por operacao (amortizado)
pai_uf = []
rank_uf = []

def inicializa_uf(n):
    global pai_uf, rank_uf
    pai_uf = list(range(n))
    rank_uf = [0] * n

def find(x):
    # path compression por halving - achata a arvore
    while pai_uf[x] != x:
        pai_uf[x] = pai_uf[pai_uf[x]]
        x = pai_uf[x]
    return x

def union(a, b):
    # junta dois conjuntos, menor embaixo do maior (rank)
    ra, rb = find(a), find(b)
    if ra == rb:
        return False
    if rank_uf[ra] < rank_uf[rb]:
        ra, rb = rb, ra
    pai_uf[rb] = ra
    if rank_uf[ra] == rank_uf[rb]:
        rank_uf[ra] += 1
    return True

def kruskal(arestas, n):
    # kruskal: ordena arestas por peso, vai adicionando sem criar ciclo
    # complexidade: O(E log E) pra ordenar + O(E * alpha(V)) pro union-find
    inicializa_uf(n)

    # ordena por peso (terceiro elemento da tupla)
    arestas_ord = sorted(arestas, key=lambda x: x[2])

    peso_total = 0
    arestas_agm = []

    for u, v, peso in arestas_ord:
        if find(u) != find(v):
            union(u, v)
            peso_total += peso
            arestas_agm.append((u, v, peso))
            # para quando ja tem n-1 arestas (arvore completa)
            if len(arestas_agm) == n - 1:
                break

    return peso_total, arestas_agm

def formata_saida(nome, n, peso, arestas_agm, algoritmo, tempo_leitura, tempo_exec):
    # formato de saida padrao
    print(f"NAME: {nome}")
    print(f"COMMENT: Luiz Gusttavo Macedo Magalhaes - {algoritmo}")
    print("TYPE: MST")
    print(f"VERTICES: {n}")
    print(f"EDGES_IN_MST: {len(arestas_agm)}")
    print(f"TOTAL_WEIGHT: {peso}")
    print(f"TIME_READ_S: {tempo_leitura}")
    print(f"TIME_EXEC_S: {tempo_exec}")
    print("MST_SECTION")
    for u, v, p in arestas_agm:
        print(f"{u} {v} {p}")
    print("EOF")

if __name__ == "__main__":
    # escolhe o algoritmo pelo argumento de linha de comando
    algoritmo = "prim"
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            if arg.startswith("--algorithm"):
                # suporta --algorithm=kruskal e --algorithm kruskal
                if "=" in arg:
                    algoritmo = arg.split("=")[1].strip().lower()
            elif arg.lower() in ("prim", "kruskal"):
                algoritmo = arg.lower()

    # trata o caso de --algorithm ser separado do valor
    if "--algorithm" in sys.argv:
        idx = sys.argv.index("--algorithm")
        if idx + 1 < len(sys.argv):
            algoritmo = sys.argv[idx + 1].strip().lower()

    t_inicio_leitura = time.perf_counter()
    nome, n, arestas, adj = ler_grafo()
    t_fim_leitura = time.perf_counter()
    tempo_leitura = t_fim_leitura - t_inicio_leitura

    if n > 0:
        if algoritmo == "kruskal":
            t_inicio_exec = time.perf_counter()
            peso, agm = kruskal(arestas, n)
            t_fim_exec = time.perf_counter()
            tempo_exec = t_fim_exec - t_inicio_exec
            formata_saida(nome, n, peso, agm, "Kruskal", tempo_leitura, tempo_exec)
        else:
            t_inicio_exec = time.perf_counter()
            peso, agm = prim(adj, n)
            t_fim_exec = time.perf_counter()
            tempo_exec = t_fim_exec - t_inicio_exec
            formata_saida(nome, n, peso, agm, "Prim", tempo_leitura, tempo_exec)
