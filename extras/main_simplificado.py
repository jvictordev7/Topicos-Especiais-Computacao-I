import random
import timeit
import csv
import matplotlib.pyplot as plt
from pathlib import Path

# ===== IMPLEMENTAÇÃO DOS ALGORITMOS =====

def bubble_sort(arr):
    """Bubble Sort - O(n²)"""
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

def selection_sort(arr):
    """Selection Sort - O(n²)"""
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

def insertion_sort(arr):
    """Insertion Sort - O(n²)"""
    a = arr[:]
    for i in range(1, len(a)):
        chave = a[i]
        j = i - 1
        while j >= 0 and a[j] > chave:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = chave
    return a

def merge_sort(arr):
    """Merge Sort - O(n log n)"""
    if len(arr) <= 1:
        return arr[:]
    
    meio = len(arr) // 2
    esquerda = merge_sort(arr[:meio])
    direita = merge_sort(arr[meio:])
    
    # Merge
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if esquerda[i] <= direita[j]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado

def quick_sort(arr):
    """Quick Sort - O(n log n)"""
    if len(arr) <= 1:
        return arr[:]
    
    pivot = arr[len(arr) // 2]
    menores = [x for x in arr if x < pivot]
    iguais = [x for x in arr if x == pivot]  
    maiores = [x for x in arr if x > pivot]
    
    return quick_sort(menores) + iguais + quick_sort(maiores)

# ===== FUNÇÕES AUXILIARES =====

def gerar_arquivo_entrada(nome_arquivo, tamanho):
    """Gera arquivo de entrada com números aleatórios"""
    with open(nome_arquivo, 'w') as f:
        numeros = random.sample(range(1, tamanho * 10), tamanho)
        for num in numeros:
            f.write(f"{num}\n")

def ler_arquivo_entrada(nome_arquivo):
    """Lê números de um arquivo"""
    with open(nome_arquivo, 'r') as f:
        return [int(linha.strip()) for linha in f]

def medir_tempo_algoritmo(algoritmo, dados):
    """Mede tempo de execução de um algoritmo"""
    def executar():
        return algoritmo(dados)
    
    tempo = timeit.timeit(executar, number=1)
    return tempo

def salvar_resultados_csv(nome_arquivo, resultados):
    """Salva resultados em CSV"""
    with open(nome_arquivo, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Tamanho', 'Bubble Sort', 'Selection Sort', 'Insertion Sort', 'Merge Sort', 'Quick Sort'])
        writer.writerows(resultados)

def gerar_graficos(resultados):
    """Gera gráficos comparativos"""
    tamanhos = [r[0] for r in resultados]
    
    # Extrair tempos por algoritmo
    tempos = {
        'Bubble Sort': [r[1] for r in resultados],
        'Selection Sort': [r[2] for r in resultados], 
        'Insertion Sort': [r[3] for r in resultados],
        'Merge Sort': [r[4] for r in resultados],
        'Quick Sort': [r[5] for r in resultados]
    }
    
    # Gráfico comparativo
    plt.figure(figsize=(12, 8))
    for nome, dados in tempos.items():
        plt.plot(tamanhos, dados, marker='o', label=nome, linewidth=2)
    
    plt.xlabel('Tamanho da Entrada (N)')
    plt.ylabel('Tempo de Execução (segundos)')
    plt.title('Comparação de Algoritmos de Ordenação')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.yscale('log')  # Escala logarítmica para melhor visualização
    plt.tight_layout()
    plt.savefig('comparativo_algoritmos.png', dpi=300, bbox_inches='tight')
    plt.close()
    
    # Gráficos individuais
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    axes = axes.flatten()
    
    cores = ['red', 'blue', 'green', 'orange', 'purple']
    
    for i, (nome, dados) in enumerate(tempos.items()):
        if i < 5:  # Apenas 5 algoritmos
            axes[i].plot(tamanhos, dados, marker='o', color=cores[i], linewidth=2)
            axes[i].set_xlabel('Tamanho (N)')
            axes[i].set_ylabel('Tempo (s)')
            axes[i].set_title(nome)
            axes[i].grid(True, alpha=0.3)
    
    # Remover subplot extra
    fig.delaxes(axes[5])
    
    plt.tight_layout()
    plt.savefig('algoritmos_individuais.png', dpi=300, bbox_inches='tight')
    plt.close()

# ===== FUNÇÃO PRINCIPAL =====

def main():
    """Execução principal do programa"""
    print("=== ANÁLISE EMPÍRICA DE ALGORITMOS DE ORDENAÇÃO ===")
    print("Grupo: João Victor, Everton Cezar, Nathan Mariano\n")
    
    # Configurações
    tamanhos = [50, 100, 200, 500, 1000, 2000]
    algoritmos = {
        'Bubble Sort': bubble_sort,
        'Selection Sort': selection_sort,
        'Insertion Sort': insertion_sort, 
        'Merge Sort': merge_sort,
        'Quick Sort': quick_sort
    }
    
    resultados = []
    
    # Análise para cada tamanho
    for tamanho in tamanhos:
        print(f"Analisando tamanho {tamanho}...")
        
        # Gerar arquivo de entrada
        arquivo_entrada = f"entrada_{tamanho}.txt"
        gerar_arquivo_entrada(arquivo_entrada, tamanho)
        
        # Ler dados
        dados = ler_arquivo_entrada(arquivo_entrada)
        
        # Medir tempo para cada algoritmo
        tempos = [tamanho]
        for nome, algoritmo in algoritmos.items():
            tempo = medir_tempo_algoritmo(algoritmo, dados)
            tempos.append(tempo)
            print(f"  {nome}: {tempo:.6f}s")
        
        resultados.append(tempos)
        print()
    
    # Salvar resultados
    salvar_resultados_csv('resultados_analise.csv', resultados)
    print("✅ Resultados salvos em 'resultados_analise.csv'")
    
    # Gerar gráficos
    gerar_graficos(resultados)
    print("✅ Gráficos gerados:")
    print("   - comparativo_algoritmos.png")
    print("   - algoritmos_individuais.png")
    
    # Resumo final
    print("\n=== RESUMO DA ANÁLISE ===")
    print("Algoritmos O(n²): Bubble, Selection, Insertion")
    print("Algoritmos O(n log n): Merge, Quick")
    print("\nPara tamanhos grandes, algoritmos O(n log n) são superiores.")
    print("Resultados detalhados no arquivo CSV e gráficos PNG.")

if __name__ == "__main__":
    # Configurar seed para reprodutibilidade
    random.seed(42)
    main()