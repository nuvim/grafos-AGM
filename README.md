# Solver AGM (Árvore Geradora Mínima)

**Disciplina:** Algoritmos em Grafos  
**Aluno:** Luiz Gusttavo Macedo Magalhães — Matrícula 556217  

Este repositório contém a solução desenvolvida para o Trabalho Prático de Árvore Geradora Mínima (AGM / MST). O objetivo é implementar e comparar experimentalmente os algoritmos de Prim e Kruskal em diferentes cenários de entrada.

---

## Algoritmos Implementados

1. **Prim com Heap de Prioridade (heapq):** Cresce a árvore a partir de um vértice, sempre adicionando a aresta de menor peso que conecta a árvore a um vértice novo. Complexidade: O((V+E) log V).
2. **Kruskal com Union-Find:** Ordena todas as arestas por peso e adiciona da menor para a maior, pulando as que formariam ciclo. Usa Union-Find com path compression e union by rank. Complexidade: O(E log V).

---

## Requisitos

O projeto utiliza apenas bibliotecas padrão do Python (sem dependências externas de grafos).
- Python 3.8 ou superior
- Opcional: `matplotlib` para geração de gráficos (`visualiza_agm.py`)

---

## Como Executar

### 1. Gerar Instâncias de Teste
```bash
python gera_instancias.py
```
Gera 20 instâncias (4 tipos × 5 tamanhos) na pasta `instancias/`.

> **Nota sobre o tamanho do projeto:** Os testes oficiais e a geração de gráficos abrangeram instâncias massivas de até 10.000 vértices. No entanto, para que o projeto pudesse ser compactado num arquivo `.zip` leve o suficiente para envio, as instâncias maiores foram propositalmente removidas. Caso o avaliador queira inspecioná-las, basta executar o script acima para recriar todas perfeitamente.

### 2. Execução Simples
Usando o script facilitador:
```cmd
rodar_agm.bat esparso_aleatorio_100.graph prim
rodar_agm.bat denso_aleatorio_1000.graph kruskal
```
Ou diretamente:
```cmd
python agm_solver.py --algorithm prim < instancias_agm/esparso_aleatorio_100.graph
python agm_solver.py --algorithm kruskal < instancias_agm/esparso_aleatorio_100.graph
```

### 3. Rodar a Bateria Completa de Testes
Para processar todas as instâncias com 10 repetições e gerar CSV:
```bash
python testa_agm.py
```

### 4. Gerar Gráficos de Desempenho
Para gerar os gráficos comparativos (requer matplotlib):
```bash
python visualiza_agm.py
```
*(Os PNGs serão salvos na pasta `graficos/`)*

---

## Tipos de Grafos Gerados

| Tipo | Arestas | Pesos |
|------|---------|-------|
| Esparso Aleatório | ≈ 2·\|V\| | randint(1, 1000) |
| Denso Aleatório | ≈ \|V\|²/4 | randint(1, 1000) |
| Esparso Geométrico | ≈ 2·\|V\| (k vizinhos) | Distância euclidiana |
| Denso Geométrico | ≈ \|V\|²/4 | Distância euclidiana |

Tamanhos: |V| = 100, 500, 1000, 5000, 10000

---

## Estrutura de Diretórios

- `/` (Raiz)
  - `agm_solver.py`: Código-fonte principal (Prim + Kruskal)
  - `gera_instancias.py`: Gerador de instâncias de teste
  - `testa_agm.py`: Script automatizado de testes com métricas
  - `visualiza_agm.py`: Script para gerar gráficos de desempenho
- `/instancias_agm/`: Instâncias geradas (`.graph`)
- `/graficos/`: Gráficos de desempenho gerados
- `/material/`: Documentos de apoio (enunciado, relatório)

