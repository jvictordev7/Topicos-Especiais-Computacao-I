import random
import timeit
import math
import csv
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

# ------------- Implementações de Ordenação -------------

def bubble_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                trocou = True
        if not trocou:
            break
    return a

def insertion_sort(arr):
    a = arr[:]
    for i in range(1, len(a)):
        chave = a[i]
        j = i - 1
        while j >= 0 and a[j] > chave:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = chave
    return a

def selection_sort(arr):
    a = arr[:]
    n = len(a)
    for i in range(n):
        menor = i
        for j in range(i + 1, n):
            if a[j] < a[menor]:
                menor = j
        if menor != i:
            a[i], a[menor] = a[menor], a[i]
    return a

def merge_sort(arr):
    a = arr[:]
    if len(a) <= 1:
        return a
    meio = len(a) // 2
    esquerda = merge_sort(a[:meio])
    direita = merge_sort(a[meio:])
    return _merge(esquerda, direita)

def _merge(left, right):
    i = j = 0
    resultado = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            resultado.append(left[i])
            i += 1
        else:
            resultado.append(right[j])
            j += 1
    resultado.extend(left[i:])
    resultado.extend(right[j:])
    return resultado

def quick_sort(arr):
    a = arr[:]
    _qs(a, 0, len(a) - 1)
    return a

def _qs(a, lo, hi):
    if lo >= hi:
        return
    p = _particiona_mediana(a, lo, hi)
    _qs(a, lo, p - 1)
    _qs(a, p + 1, hi)

def _particiona_mediana(a, lo, hi):
    mid = (lo + hi) // 2
    trio = [(a[lo], lo), (a[mid], mid), (a[hi], hi)]
    trio.sort(key=lambda x: x[0])
    piv_idx = trio[1][1]
    a[piv_idx], a[hi] = a[hi], a[piv_idx]
    pivot = a[hi]
    i = lo
    for j in range(lo, hi):
        if a[j] <= pivot:
            a[i], a[j] = a[j], a[i]
            i += 1
    a[i], a[hi] = a[hi], a[i]
    return i

# ------------- Funções de Medição -------------

def medir_tempo(algoritmo, arr):
    inicio = timeit.default_timer()
    ordenado = algoritmo(arr)
    fim = timeit.default_timer()
    return fim - inicio, ordenado

def gerar_dados_teste(tamanho, seed=42):
    """Gera dados diretamente em memória sem arquivo"""
    rng = random.Random(seed)
    return [rng.randint(1, tamanho) for _ in range(tamanho)]

def fit_curva_teorica(f_teorica, tamanhos, tempos):
    """Ajusta curva teórica aos dados experimentais"""
    f_vals = np.array([f_teorica(n) for n in tamanhos], dtype=float)
    t_vals = np.array(tempos, dtype=float)
    denom = (f_vals**2).sum()
    escalar = float((f_vals * t_vals).sum() / denom) if denom > 0 else 0.0
    return escalar * f_vals

def f_n2(n): 
    return n**2

def f_nlogn(n): 
    return n * math.log2(n) if n > 1 else 0.0

# ------------- Geração de Gráficos -------------

def criar_grafico_individual(tempos, tamanhos, nome_algoritmo, tipo_teorico):
    """Cria gráfico individual para um algoritmo"""
    plt.figure(figsize=(10, 6))
    
    # Dados experimentais
    plt.scatter(tamanhos, tempos, color='red', s=50, label='Dados Experimentais', zorder=3)
    
    # Curva teórica ajustada
    if tipo_teorico == "n^2":
        curva = fit_curva_teorica(f_n2, tamanhos, tempos)
        label_teorico = "O(n²) ajustado"
    elif tipo_teorico == "nlogn":
        curva = fit_curva_teorica(f_nlogn, tamanhos, tempos)
        label_teorico = "O(n log n) ajustado"
    else:
        curva = None
        label_teorico = "Teórico"
    
    if curva is not None:
        plt.plot(tamanhos, curva, '--', linewidth=2, label=label_teorico, alpha=0.8)
    
    plt.xlabel("Tamanho da Entrada (N)")
    plt.ylabel("Tempo (s)")
    plt.title(f"{nome_algoritmo} - Análise de Performance")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    
    nome_arquivo = f"{nome_algoritmo}_graph.png"
    plt.savefig(nome_arquivo, dpi=300, bbox_inches='tight')
    plt.close()
    return nome_arquivo

def criar_grafico_comparativo(dados_algoritmos, tamanhos):
    """Cria gráfico comparativo de todos os algoritmos"""
    plt.figure(figsize=(12, 8))
    
    cores = ['#e74c3c', '#3498db', '#2ecc71', '#f39c12', '#9b59b6']
    
    for i, (nome, tempos) in enumerate(dados_algoritmos.items()):
        plt.plot(tamanhos, tempos, 'o-', linewidth=2, markersize=6, 
                color=cores[i % len(cores)], label=nome)
    
    plt.xlabel("Tamanho da Entrada (N)")
    plt.ylabel("Tempo (s)")
    plt.title("Comparativo de Performance - Algoritmos de Ordenação")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.yscale('log')  # Escala logarítmica para melhor visualização
    plt.tight_layout()
    
    nome_arquivo = "comparativo_todos.png"
    plt.savefig(nome_arquivo, dpi=300, bbox_inches='tight')
    plt.close()
    return nome_arquivo

def salvar_csv(nome_arquivo, tamanhos, tempos):
    """Salva dados em formato CSV"""
    with open(nome_arquivo, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["N", "tempo_s"])
        writer.writerows(zip(tamanhos, tempos))

# ------------- Função Principal -------------

def main():
    # Configuração
    tamanhos = [50, 75, 100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200, 4800]
    rodadas_por_teste = 3
    
    # Algoritmos a serem testados
    algoritmos = [
        ("Bubble Sort", bubble_sort, "n^2"),
        ("Insertion Sort", insertion_sort, "n^2"),
        ("Selection Sort", selection_sort, "n^2"),
        ("Merge Sort", merge_sort, "nlogn"),
        ("Quick Sort", quick_sort, "nlogn"),
    ]
    
    resultados = {}
    
    print("🚀 Iniciando Análise de Performance dos Algoritmos de Ordenação")
    print("=" * 70)
    
    # Executar testes para cada algoritmo
    for nome_algo, funcao_algo, tipo_complexidade in algoritmos:
        print(f"\n📊 Testando {nome_algo}...")
        tempos_algoritmo = []
        
        for tamanho in tamanhos:
            # Gerar dados de teste
            dados_teste = gerar_dados_teste(tamanho, seed=123 + tamanho)
            
            # Executar múltiplas rodadas e calcular média
            tempos_rodadas = []
            for rodada in range(rodadas_por_teste):
                tempo, _ = medir_tempo(funcao_algo, dados_teste)
                tempos_rodadas.append(tempo)
            
            tempo_medio = np.mean(tempos_rodadas)
            tempos_algoritmo.append(tempo_medio)
            
            print(f"   N={tamanho:4d} -> {tempo_medio:.6f}s")
        
        # Armazenar resultados
        resultados[nome_algo] = tempos_algoritmo
        
        # Salvar dados em CSV
        nome_csv = f"tempos_{nome_algo.replace(' ', '_').lower()}.csv"
        salvar_csv(nome_csv, tamanhos, tempos_algoritmo)
        
        # Criar gráfico individual
        criar_grafico_individual(tempos_algoritmo, tamanhos, nome_algo, tipo_complexidade)
        
        print(f"   ✅ Dados salvos em {nome_csv}")
    
    # Criar gráfico comparativo
    print(f"\n📈 Gerando gráfico comparativo...")
    arquivo_comparativo = criar_grafico_comparativo(resultados, tamanhos)
    print(f"   ✅ Gráfico salvo em {arquivo_comparativo}")
    
    # Resumo final
    print("\n" + "=" * 70)
    print("✅ Análise Concluída!")
    print("📁 Arquivos gerados:")
    print("   • 5 arquivos CSV com dados de tempo")
    print("   • 5 gráficos individuais (.png)")
    print("   • 1 gráfico comparativo (.png)")
    print("\n💡 Execute 'python abrir_relatorio.py' para visualizar os resultados!")

if __name__ == "__main__":
    main()