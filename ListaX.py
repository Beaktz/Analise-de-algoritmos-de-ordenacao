import sys
import time
import random
import statistics
import matplotlib.pyplot as plt
import numpy as np

sys.setrecursionlimit(200000)

def bubbleSort(arr):
    a = arr.copy()
    n = len(a)
    trocas = 0
    tempoInicio = time.time()
    
    for i in range(n):
        if time.time() - tempoInicio > 300:
            return None, "Timeout (> 5 min)"
            
        for j in range(0, n-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
                trocas += 1
                
    return a, trocas

def mergeSort(arr):
    movimentacoes = [0] 
    
    def _mergeSort(a):
        if len(a) > 1:
            meio = len(a) // 2
            L = a[:meio]
            R = a[meio:]

            _mergeSort(L)
            _mergeSort(R)

            i = j = k = 0
            
            while i < len(L) and j < len(R):
                if L[i] < R[j]:
                    a[k] = L[i]
                    i += 1
                else:
                    a[k] = R[j]
                    j += 1
                k += 1
                movimentacoes[0] += 1
                
            while i < len(L):
                a[k] = L[i]
                i += 1
                k += 1
                movimentacoes[0] += 1
                
            while j < len(R):
                a[k] = R[j]
                j += 1
                k += 1
                movimentacoes[0] += 1

    aCopia = arr.copy()
    _mergeSort(aCopia)
    return aCopia, movimentacoes[0]

def quickSort(arr):
    trocas = [0]
    
    def partition(a, baixo, alto):
        pivo = a[alto]
        i = baixo - 1
        for j in range(baixo, alto):
            if a[j] < pivo:
                i += 1
                a[i], a[j] = a[j], a[i]
                trocas[0] += 1
        a[i+1], a[alto] = a[alto], a[i+1]
        trocas[0] += 1
        return i + 1

    def _quickSort(a, baixo, alto):
        if baixo < alto:
            pi = partition(a, baixo, alto)
            _quickSort(a, baixo, pi - 1)
            _quickSort(a, pi + 1, alto)

    aCopia = arr.copy()
    _quickSort(aCopia, 0, len(aCopia) - 1)
    return aCopia, trocas[0]


tamanhoVetores = [1000, 10000, 100000]

algoritmos = [
    ("Merge Sort", mergeSort),
    ("Quick Sort", quickSort),
    ("Bubble Sort", bubbleSort)
]

tempoMedio = {"Merge Sort": [], "Quick Sort": [], "Bubble Sort": []}
trocasTotais = {"Merge Sort": [], "Quick Sort": [], "Bubble Sort": []}

print("Iniciando testes de ordenação...\n")

for n in tamanhoVetores:
    print(f"Testando com vetor de tamanho: {n}")
    
    vetor_base = [random.randint(1, n) for _ in range(n)]
    
    for nome, funcao in algoritmos:
        temposExecucao = []
        trocasRegistro = 0
        quebrou = False
        
        for rodada in range(1, 4):
            inicio = time.time()
            resultado, trocas = funcao(vetor_base)
            fim = time.time()
            
            if resultado is None:
                print(f"   [!] {nome}: Abortado na rodada {rodada} (Timeout > 5 min)")
                quebrou = True
                break
                
            temposExecucao.append(fim - inicio)
            trocasRegistro = trocas
            
        if not quebrou:
            media = statistics.mean(temposExecucao)
            desvio = statistics.stdev(temposExecucao) if len(temposExecucao) > 1 else 0.0
            tempoMedio[nome].append(media)
            trocasTotais[nome].append(trocasRegistro)
            
            print(f"      {nome}:")
            print(f"      Tempos: {temposExecucao[0]:.4f}s | {temposExecucao[1]:.4f}s | {temposExecucao[2]:.4f}s")
            print(f"      Média: {media:.4f}s | Desvio Padrão: {desvio:.4f}s")
            print(f"      Trocas/Movimentações: {trocasRegistro}\n")
        else:
            tempoMedio[nome].append(None)
            trocasTotais[nome].append(None)

print("Gerando gráficos...")

labels_x = [str(n) for n in tamanhoVetores]
x = np.arange(len(labels_x))
largura = 0.25

tempos_plot = {alg: [t if t is not None else 0 for t in tempoMedio[alg]] for alg in tempoMedio}
trocas_plot = {alg: [t if t is not None else 0 for t in trocasTotais[alg]] for alg in trocasTotais}
fig, ax = plt.subplots(1, 3, figsize=(18, 6))

# Gráfico de linha por tempo
ax[0].plot(labels_x, tempos_plot["Merge Sort"], marker='o', label="Merge Sort", linewidth=2)
ax[0].plot(labels_x, tempos_plot["Quick Sort"], marker='s', label="Quick Sort", linewidth=2)
ax[0].plot(labels_x, tempos_plot["Bubble Sort"], marker='x', label="Bubble Sort", color='red', linewidth=2)
ax[0].set_yscale('log')
ax[0].set_title("Evolução do Tempo (Escala Logarítmica)")
ax[0].set_xlabel("Tamanho do Vetor")
ax[0].set_ylabel("Tempo Médio (segundos)")
ax[0].legend()
ax[0].grid(True, which="both", ls="--", alpha=0.5)

# Gráfico de barras por tempo
ax[1].bar(x - largura, tempos_plot["Merge Sort"], largura, label="Merge Sort")
ax[1].bar(x, tempos_plot["Quick Sort"], largura, label="Quick Sort")
ax[1].bar(x + largura, tempos_plot["Bubble Sort"], largura, label="Bubble Sort", color='red')
ax[1].set_title("Comparação Direta de Tempo")
ax[1].set_xlabel("Tamanho do Vetor")
ax[1].set_ylabel("Tempo Médio (segundos)")
ax[1].set_xticks(x)
ax[1].set_xticklabels(labels_x)
ax[1].legend()

# Gráfico de barras por trocas
ax[2].bar(x - largura, trocas_plot["Merge Sort"], largura, label="Merge Sort")
ax[2].bar(x, trocas_plot["Quick Sort"], largura, label="Quick Sort")
ax[2].bar(x + largura, trocas_plot["Bubble Sort"], largura, label="Bubble Sort", color='red')
ax[2].set_yscale('log')
ax[2].set_title("Esforço Computacional (Trocas)")
ax[2].set_xlabel("Tamanho do Vetor")
ax[2].set_ylabel("Quantidade de Trocas (Log)")
ax[2].set_xticks(x)
ax[2].set_xticklabels(labels_x)
ax[2].legend()
plt.tight_layout()
plt.show()