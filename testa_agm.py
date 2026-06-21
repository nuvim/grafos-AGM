import os
import time
import subprocess
import csv
import statistics

def rodar_bateria_testes(pasta_instancias="instancias", repeticoes=10):
    # roda prim e kruskal em todas as instancias, 10 vezes cada
    # mede separadamente: tempo de leitura e tempo de execucao
    if not os.path.exists(pasta_instancias):
        print(f"pasta '{pasta_instancias}' nao encontrada. rode o gera_instancias.py primeiro.")
        return

    arquivos = sorted([f for f in os.listdir(pasta_instancias) if f.endswith(".graph")])
    if not arquivos:
        print("nao possui nenhum arquivo .graph na pasta")
        return

    print(f"encontradas {len(arquivos)} instancias pra teste")
    print(f"cada uma sera executada {repeticoes} vezes com cada algoritmo\n")

    resultados = []

    for arquivo in arquivos:
        caminho = os.path.join(pasta_instancias, arquivo)

        for algoritmo in ["prim", "kruskal"]:
            print(f"testando {arquivo} com {algoritmo}...", end=" ")

            tempos_leitura = []
            tempos_exec = []
            peso_final = None

            for i in range(repeticoes):
                try:
                    with open(caminho, "r") as f:
                        conteudo = f.read()

                    processo = subprocess.run(
                        ["python", "agm_solver.py", "--algorithm", algoritmo],
                        input=conteudo,
                        capture_output=True,
                        text=True,
                        timeout=300
                    )

                    t_leitura = 0.0
                    t_exec = 0.0

                    for linha in processo.stdout.splitlines():
                        if linha.startswith("TOTAL_WEIGHT:"):
                            peso_final = linha.split(":")[1].strip()
                        elif linha.startswith("TIME_READ_S:"):
                            t_leitura = float(linha.split(":")[1].strip())
                        elif linha.startswith("TIME_EXEC_S:"):
                            t_exec = float(linha.split(":")[1].strip())

                    tempos_leitura.append(t_leitura)
                    tempos_exec.append(t_exec)

                except Exception as e:
                    print(f"\n  erro na repeticao {i+1}: {e}")
                    continue

            if len(tempos_exec) >= 2:
                media_leitura = statistics.mean(tempos_leitura)
                dp_leitura = statistics.stdev(tempos_leitura)
                media_exec = statistics.mean(tempos_exec)
                dp_exec = statistics.stdev(tempos_exec)
            elif len(tempos_exec) == 1:
                media_leitura = tempos_leitura[0]
                dp_leitura = 0
                media_exec = tempos_exec[0]
                dp_exec = 0
            else:
                media_leitura = dp_leitura = media_exec = dp_exec = -1

            # extrai info do nome do arquivo
            nome_base = arquivo.replace(".graph", "")
            partes = nome_base.rsplit("_", 1)
            tipo_grafo = partes[0] if len(partes) > 1 else nome_base
            n_vertices = partes[1] if len(partes) > 1 else "?"

            resultados.append({
                "instancia": nome_base,
                "tipo": tipo_grafo,
                "vertices": n_vertices,
                "algoritmo": algoritmo,
                "peso_agm": peso_final if peso_final else "ERRO",
                "tempo_leitura_medio_s": round(media_leitura, 6),
                "desvio_leitura_s": round(dp_leitura, 6),
                "tempo_exec_medio_s": round(media_exec, 6),
                "desvio_exec_s": round(dp_exec, 6),
                "repeticoes": len(tempos_exec)
            })

            print(f"media_exec={media_exec:.4f}s dp_exec={dp_exec:.4f}s peso={peso_final}")

    # salva o csv
    with open("resultados_agm.csv", mode="w", newline="") as f:
        colunas = ["instancia", "tipo", "vertices", "algoritmo", "peso_agm",
                   "tempo_leitura_medio_s", "desvio_leitura_s", 
                   "tempo_exec_medio_s", "desvio_exec_s", "repeticoes"]
        writer = csv.DictWriter(f, fieldnames=colunas)
        writer.writeheader()
        writer.writerows(resultados)

    print(f"\ntestes terminados, salvo em resultados_agm.csv")

    # validacao cruzada: confere se prim e kruskal dao o mesmo peso
    print("\n--- validacao cruzada ---")
    pesos = {}
    for r in resultados:
        chave = r["instancia"]
        if chave not in pesos:
            pesos[chave] = {}
        pesos[chave][r["algoritmo"]] = r["peso_agm"]

    tudo_ok = True
    for inst, vals in pesos.items():
        if "prim" in vals and "kruskal" in vals:
            if vals["prim"] != vals["kruskal"]:
                print(f"  ERRO: {inst} -> prim={vals['prim']} vs kruskal={vals['kruskal']}")
                tudo_ok = False

    if tudo_ok:
        print("  todos os pesos conferem! prim == kruskal em todas as instancias.")

if __name__ == "__main__":
    rodar_bateria_testes()
