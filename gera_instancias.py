import os
import random
import math

# pasta onde salvar as instancias
PASTA_INSTANCIAS = "instancias_agm"

# tamanhos que o professor sugere
TAMANHOS = [100, 500, 1000, 5000, 10000]

def gerar_arvore_geradora(n):
    # gera uma arvore geradora aleatoria pra garantir que o grafo eh conexo
    # embaralha os vertices e conecta sequencialmente
    vertices = list(range(n))
    random.shuffle(vertices)
    arestas = set()
    for i in range(1, n):
        u = vertices[i - 1]
        v = vertices[i]
        aresta = (min(u, v), max(u, v))
        arestas.add(aresta)
    return arestas

def gerar_esparso_aleatorio(n, seed=42):
    # grafo esparso com pesos aleatorios
    # |E| aprox 2*|V| (arvore geradora + extras)
    random.seed(seed)
    arestas_set = gerar_arvore_geradora(n)
    alvo = 2 * n

    tentativas = 0
    while len(arestas_set) < alvo and tentativas < alvo * 10:
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        if u != v:
            aresta = (min(u, v), max(u, v))
            arestas_set.add(aresta)
        tentativas += 1

    # gera pesos aleatorios entre 1 e 1000
    arestas = []
    for u, v in arestas_set:
        peso = random.randint(1, 1000)
        arestas.append((u, v, peso))

    return arestas

def gerar_denso_aleatorio(n, seed=42):
    # grafo denso com pesos aleatorios
    # |E| aprox |V|^2 / 4 (mas limita pra n <= 5000 senao a memoria explode)
    random.seed(seed)
    arestas_set = gerar_arvore_geradora(n)

    # pra grafos grandes nao da pra fazer n^2 arestas, limita
    if n <= 1000:
        alvo = n * n // 4
    elif n <= 5000:
        alvo = n * n // 8
    else:
        alvo = n * n // 16

    # pra grafos pequenos gera direto
    if n <= 1000:
        # gera todos os pares possiveis e sorteia
        todos_pares = []
        for u in range(n):
            for v in range(u + 1, n):
                if (u, v) not in arestas_set:
                    todos_pares.append((u, v))
        random.shuffle(todos_pares)
        extras = alvo - len(arestas_set)
        for par in todos_pares[:extras]:
            arestas_set.add(par)
    else:
        # pra grafos grandes sorteia arestas aleatorias
        tentativas = 0
        while len(arestas_set) < alvo and tentativas < alvo * 3:
            u = random.randint(0, n - 1)
            v = random.randint(0, n - 1)
            if u != v:
                aresta = (min(u, v), max(u, v))
                arestas_set.add(aresta)
            tentativas += 1

    arestas = []
    for u, v in arestas_set:
        peso = random.randint(1, 1000)
        arestas.append((u, v, peso))

    return arestas

def gerar_pontos_2d(n, limite=10000):
    # gera n pontos aleatorios no plano [0, limite] x [0, limite]
    pontos = []
    for _ in range(n):
        x = random.uniform(0, limite)
        y = random.uniform(0, limite)
        pontos.append((x, y))
    return pontos

def distancia_euclidiana(p1, p2):
    dx = p1[0] - p2[0]
    dy = p1[1] - p2[1]
    return math.sqrt(dx * dx + dy * dy)

def gerar_esparso_geometrico(n, seed=42):
    # grafo esparso com pesos geometricos (distancia euclidiana)
    # conecta cada ponto aos k vizinhos mais proximos
    random.seed(seed)
    pontos = gerar_pontos_2d(n)

    # primeiro a arvore geradora pra garantir conexidade
    arestas_set = gerar_arvore_geradora(n)

    # depois conecta cada vertice a uns vizinhos proximos
    k = min(5, n - 1)
    alvo = 2 * n

    for i in range(n):
        if len(arestas_set) >= alvo:
            break
        # calcula distancia pra todos os outros
        dists = []
        for j in range(n):
            if i != j:
                d = distancia_euclidiana(pontos[i], pontos[j])
                dists.append((d, j))
        dists.sort()
        # conecta aos k mais proximos
        for _, j in dists[:k]:
            aresta = (min(i, j), max(i, j))
            arestas_set.add(aresta)

    arestas = []
    for u, v in arestas_set:
        peso = round(distancia_euclidiana(pontos[u], pontos[v]), 2)
        arestas.append((u, v, peso))

    return arestas

def gerar_denso_geometrico(n, seed=42):
    # grafo denso com pesos geometricos
    # conecta pares com distancia menor que um raio grande
    random.seed(seed)
    pontos = gerar_pontos_2d(n)

    arestas_set = gerar_arvore_geradora(n)

    # calcula um raio que de mais ou menos n^2/4 arestas
    # pra grafos grandes limita o raio pra nao explodir a memoria
    if n <= 1000:
        alvo = n * n // 4
    elif n <= 5000:
        alvo = n * n // 8
    else:
        alvo = n * n // 16

    if n <= 1000:
        # pra grafos pequenos calcula todas as distancias
        todas_dists = []
        for i in range(n):
            for j in range(i + 1, n):
                d = distancia_euclidiana(pontos[i], pontos[j])
                todas_dists.append((d, i, j))
        todas_dists.sort()

        extras = alvo - len(arestas_set)
        for d, i, j in todas_dists[:alvo]:
            arestas_set.add((i, j))
    else:
        # pra grafos grandes sorteia arestas aleatorias e usa distancia como peso
        tentativas = 0
        while len(arestas_set) < alvo and tentativas < alvo * 3:
            u = random.randint(0, n - 1)
            v = random.randint(0, n - 1)
            if u != v:
                aresta = (min(u, v), max(u, v))
                arestas_set.add(aresta)
            tentativas += 1

    arestas = []
    for u, v in arestas_set:
        peso = round(distancia_euclidiana(pontos[u], pontos[v]), 2)
        arestas.append((u, v, peso))

    return arestas

def salvar_instancia(nome, n, arestas, pasta):
    # salva no formato proprio
    caminho = os.path.join(pasta, f"{nome}.graph")
    with open(caminho, "w") as f:
        f.write(f"NAME: {nome}\n")
        f.write("TYPE: GRAPH\n")
        f.write(f"VERTICES: {n}\n")
        f.write(f"EDGES: {len(arestas)}\n")
        f.write("EDGE_LIST_SECTION\n")
        for u, v, peso in arestas:
            f.write(f"{u} {v} {peso}\n")
        f.write("EOF\n")

def gerar_todas():
    # gera todas as instancias pros testes
    os.makedirs(PASTA_INSTANCIAS, exist_ok=True)

    tipos = {
        "esparso_aleatorio": gerar_esparso_aleatorio,
        "denso_aleatorio": gerar_denso_aleatorio,
        "esparso_geometrico": gerar_esparso_geometrico,
        "denso_geometrico": gerar_denso_geometrico,
    }

    total = 0
    for tipo_nome, gerador in tipos.items():
        for n in TAMANHOS:
            nome = f"{tipo_nome}_{n}"
            print(f"gerando {nome}...", end=" ")

            arestas = gerador(n, seed=42)

            salvar_instancia(nome, n, arestas, PASTA_INSTANCIAS)
            print(f"ok ({len(arestas)} arestas)")
            total += 1

    print(f"\n{total} instancias geradas em '{PASTA_INSTANCIAS}/'")

if __name__ == "__main__":
    gerar_todas()
