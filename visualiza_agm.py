import os
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# pastas
PASTA_RESULTADOS = "resultados_agm.csv"
PASTA_GRAFICOS = "graficos"

def ler_resultados(caminho_csv):
    # le o csv gerado pelo testa_agm.py
    resultados = []
    with open(caminho_csv, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["vertices"] = int(row["vertices"])
            row["tempo_exec_medio_s"] = float(row["tempo_exec_medio_s"])
            row["desvio_exec_s"] = float(row["desvio_exec_s"])
            resultados.append(row)
    return resultados

def plotar_por_tipo(resultados, tipo_grafo, pasta_saida):
    # gera grafico tempo x tamanho pra um tipo de grafo
    # linhas separadas pra prim e kruskal
    dados_prim = [(r["vertices"], r["tempo_exec_medio_s"], r["desvio_exec_s"])
                  for r in resultados
                  if r["tipo"] == tipo_grafo and r["algoritmo"] == "prim"]
    dados_kruskal = [(r["vertices"], r["tempo_exec_medio_s"], r["desvio_exec_s"])
                     for r in resultados
                     if r["tipo"] == tipo_grafo and r["algoritmo"] == "kruskal"]

    if not dados_prim and not dados_kruskal:
        print(f"  sem dados para {tipo_grafo}, pulando...")
        return

    # ordena por numero de vertices
    dados_prim.sort(key=lambda x: x[0])
    dados_kruskal.sort(key=lambda x: x[0])

    fig, ax = plt.subplots(figsize=(10, 6))

    # titulo mais bonito
    titulos = {
        "esparso_aleatorio": "Grafo Esparso com Pesos Aleatórios",
        "denso_aleatorio": "Grafo Denso com Pesos Aleatórios",
        "esparso_geometrico": "Grafo Esparso com Pesos Geométricos",
        "denso_geometrico": "Grafo Denso com Pesos Geométricos",
    }
    titulo = titulos.get(tipo_grafo, tipo_grafo)

    if dados_prim:
        xs = [d[0] for d in dados_prim]
        ys = [d[1] for d in dados_prim]
        errs = [d[2] for d in dados_prim]
        ax.errorbar(xs, ys, yerr=errs, marker='o', capsize=5, linewidth=2,
                   color='#e74c3c', label='Prim (heapq)', markersize=8)

    if dados_kruskal:
        xs = [d[0] for d in dados_kruskal]
        ys = [d[1] for d in dados_kruskal]
        errs = [d[2] for d in dados_kruskal]
        ax.errorbar(xs, ys, yerr=errs, marker='s', capsize=5, linewidth=2,
                   color='#2980b9', label='Kruskal (Union-Find)', markersize=8)

    ax.set_title(titulo, fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel("Número de Vértices (|V|)", fontsize=12)
    ax.set_ylabel("Tempo de Execução (s)", fontsize=12)
    ax.legend(fontsize=11, loc='upper left')
    ax.grid(True, alpha=0.3)

    # escala do eixo x
    ax.set_xscale('log')
    ax.set_xticks([100, 500, 1000, 5000, 10000])
    ax.get_xaxis().set_major_formatter(plt.ScalarFormatter())

    plt.tight_layout()

    os.makedirs(pasta_saida, exist_ok=True)
    caminho_img = os.path.join(pasta_saida, f"agm_{tipo_grafo}.png")
    plt.savefig(caminho_img, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"  salvo em {caminho_img}")

def plotar_comparativo_geral(resultados, pasta_saida):
    # grafico comparativo com todos os tipos num so plot (2x2)
    tipos = ["esparso_aleatorio", "denso_aleatorio", "esparso_geometrico", "denso_geometrico"]
    titulos = {
        "esparso_aleatorio": "Esparso Aleatório",
        "denso_aleatorio": "Denso Aleatório",
        "esparso_geometrico": "Esparso Geométrico",
        "denso_geometrico": "Denso Geométrico",
    }

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    fig.suptitle("Comparação: Prim vs Kruskal — Todos os Cenários",
                fontsize=16, fontweight='bold', y=0.98)

    for idx, tipo in enumerate(tipos):
        ax = axes[idx // 2][idx % 2]

        dados_prim = [(r["vertices"], r["tempo_exec_medio_s"], r["desvio_exec_s"])
                      for r in resultados
                      if r["tipo"] == tipo and r["algoritmo"] == "prim"]
        dados_kruskal = [(r["vertices"], r["tempo_exec_medio_s"], r["desvio_exec_s"])
                         for r in resultados
                         if r["tipo"] == tipo and r["algoritmo"] == "kruskal"]

        dados_prim.sort(key=lambda x: x[0])
        dados_kruskal.sort(key=lambda x: x[0])

        if dados_prim:
            xs = [d[0] for d in dados_prim]
            ys = [d[1] for d in dados_prim]
            errs = [d[2] for d in dados_prim]
            ax.errorbar(xs, ys, yerr=errs, marker='o', capsize=4, linewidth=2,
                       color='#e74c3c', label='Prim', markersize=7)

        if dados_kruskal:
            xs = [d[0] for d in dados_kruskal]
            ys = [d[1] for d in dados_kruskal]
            errs = [d[2] for d in dados_kruskal]
            ax.errorbar(xs, ys, yerr=errs, marker='s', capsize=4, linewidth=2,
                       color='#2980b9', label='Kruskal', markersize=7)

        ax.set_title(titulos[tipo], fontsize=12, fontweight='bold')
        ax.set_xlabel("|V|", fontsize=10)
        ax.set_ylabel("Tempo (s)", fontsize=10)
        ax.legend(fontsize=9)
        ax.grid(True, alpha=0.3)
        ax.set_xscale('log')
        ax.set_xticks([100, 500, 1000, 5000, 10000])
        ax.get_xaxis().set_major_formatter(plt.ScalarFormatter())

    plt.tight_layout(rect=[0, 0, 1, 0.96])

    os.makedirs(pasta_saida, exist_ok=True)
    caminho = os.path.join(pasta_saida, "agm_comparativo_geral.png")
    plt.savefig(caminho, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"  salvo em {caminho}")

def gerar_todos_graficos():
    # gera todos os graficos a partir do csv
    if not os.path.exists(PASTA_RESULTADOS):
        print(f"arquivo '{PASTA_RESULTADOS}' nao encontrado. rode o testa_agm.py primeiro.")
        return

    print("lendo resultados...")
    resultados = ler_resultados(PASTA_RESULTADOS)
    print(f"  {len(resultados)} registros lidos\n")

    # graficos individuais por tipo
    tipos = set(r["tipo"] for r in resultados)
    for tipo in sorted(tipos):
        print(f"gerando grafico para {tipo}...")
        plotar_por_tipo(resultados, tipo, PASTA_GRAFICOS)

    # grafico comparativo 2x2
    print(f"\ngerando grafico comparativo geral...")
    plotar_comparativo_geral(resultados, PASTA_GRAFICOS)

    print(f"\ntodos os graficos salvos em '{PASTA_GRAFICOS}/'")

if __name__ == "__main__":
    gerar_todos_graficos()
