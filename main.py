import random
import timeit
import math
import csv
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

# ------------- Implementações de Ordenação -------------

def bubble_sort(arr):
    a = arr[:]  # não modificar original
    n = len(a)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                trocou = True
        if not trocou:  # otimização: se não trocou, já está ordenado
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
    direita  = merge_sort(a[meio:])
    return _merge(esquerda, direita)

def _merge(left, right):
    i = j = 0
    out = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:])
    out.extend(right[j:])
    return out

def quick_sort(arr):
    a = arr[:]  # versão funcional (não in-place)
    _qs(a, 0, len(a) - 1)
    return a

def _qs(a, lo, hi):
    if lo >= hi:
        return
    p = _particiona_mediana(a, lo, hi)  # mediana-de-três ajuda a evitar piores casos
    _qs(a, lo, p - 1)
    _qs(a, p + 1, hi)

def _particiona_mediana(a, lo, hi):
    mid = (lo + hi) // 2
    # mediana de (lo, mid, hi)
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

# ------------- Utilidades -------------

def salvar_saida_ordenada(arr, nome_arquivo):
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        for x in arr:
            f.write(f"{x}\n")

def medir_tempo(algoritmo, arr):
    inicio = timeit.default_timer()
    ordenado = algoritmo(arr)  # cada função já copia internamente
    fim = timeit.default_timer()
    return fim - inicio, ordenado

def gerar_arquivo_entrada(nome_arquivo, tamanho, seed=42):
    rng = random.Random(seed)  # fixar seed por tamanho para reprodutibilidade
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        for _ in range(tamanho):
            f.write(str(rng.randint(1, tamanho)) + '\n')

def ler_entrada(nome_arquivo):
    with open(nome_arquivo, 'r', encoding='utf-8') as f:
        return [int(l.strip()) for l in f if l.strip()]

# ------------- Ajuste simples (sem SciPy) -------------

def fit_escala(f_teorica, ns, tempos):
    """
    Encontra um escalar 'a' que minimiza ||a*f(ns) - tempos||_2.
    Retorna a e a curva ajustada.
    """
    f_vals = np.array([f_teorica(n) for n in ns], dtype=float)
    t_vals = np.array(tempos, dtype=float)
    denom = (f_vals**2).sum()
    a = float((f_vals * t_vals).sum() / denom) if denom > 0 else 0.0
    curva = a * f_vals
    return a, curva

def f_n2(n): return n**2
def f_nlogn(n): return n * math.log2(n) if n > 1 else 0.0

# ------------- Medição e Gráficos -------------

def comparar_tempos(tempos_reais, tamanhos, nome_algoritmo, tipo_teorico, out_dir):
    # estatísticas
    menor = min(tempos_reais)
    maior = max(tempos_reais)
    media = float(np.mean(tempos_reais))

    # função teórica
    if tipo_teorico == "n^2":
        f = f_n2
        label_teo = "O(n²)"
    elif tipo_teorico == "nlogn":
        f = f_nlogn
        label_teo = "O(n log n)"
    else:
        f = None
        label_teo = "Teórico"

    plt.figure()
    plt.scatter(tamanhos, tempos_reais, s=18, label=f"Tempo real\nMédia={media:.4f}s\nMin={menor:.4f}s\nMax={maior:.4f}s")

    if f is not None:
        _, curva = fit_escala(f, tamanhos, tempos_reais)
        plt.plot(tamanhos, curva, label=f"Curva {label_teo} (ajustada)")

    plt.xlabel("Tamanho da Entrada (N)")
    plt.ylabel("Tempo (s)")
    plt.title(f"{nome_algoritmo}: Tempo Real vs. Teórico")
    plt.legend()
    plt.tight_layout()
    out = out_dir / f"{nome_algoritmo}_graph.png"
    plt.savefig(out)
    plt.close()
    return out

def salvar_csv(nome, tamanhos, tempos):
    with open(nome, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["N", "tempo_s"])
        w.writerows(zip(tamanhos, tempos))

def main():
    # ---------- Config ---------- 
    base_dir = Path(".")
    dados_dir = base_dir / "dados"
    graficos_dir = base_dir / "graficos"
    
    # Criar pastas se não existirem
    dados_dir.mkdir(parents=True, exist_ok=True)
    graficos_dir.mkdir(parents=True, exist_ok=True)

    tamanhos = [50, 75, 100, 150, 200, 300, 400, 600, 800, 1200, 1600, 2400, 3200, 4800]
    # Observação: N muito grande torna O(n²) demorado. Ajuste se quiser medir mais.

    RODADAS_MEDIA = 3  # média por tamanho para suavizar ruído

    # ---------- Geração/Reuso de entradas ----------
    for n in tamanhos:
        arq = dados_dir / f"entrada_{n}.txt"
        if not arq.exists():
            gerar_arquivo_entrada(arq, n, seed=123 + n)

    # ---------- Pacote de algoritmos ----------
    algos = [
        ("Bubble Sort", bubble_sort, "n^2"),
        ("Insertion Sort", insertion_sort, "n^2"),
        ("Selection Sort", selection_sort, "n^2"),
        ("Merge Sort", merge_sort, "nlogn"),
        ("Quick Sort", quick_sort, "nlogn"),
    ]

    caminhos_graficos = []

    for nome, func, tipo in algos:
        tempos = []
        print(f"\n==> Medindo {nome}...")
        for n in tamanhos:
            valores = ler_entrada(dados_dir / f"entrada_{n}.txt")
            # média em RODADAS_MEDIA
            ts = []
            for _ in range(RODADAS_MEDIA):
                t, _ = medir_tempo(func, valores)
                ts.append(t)
            tempos.append(float(np.mean(ts)))
            print(f"{nome} | N={n} -> {tempos[-1]:.6f}s")

            # opcional: salvar saída ordenada somente para N menores
            if n <= 400:
                _, ordenado = medir_tempo(func, valores)
                salvar_saida_ordenada(ordenado, dados_dir / f"saida_{nome.replace(' ','_').lower()}_{n}.txt")

        # salvar CSV e gráfico
        salvar_csv(dados_dir / f"tempos_{nome.replace(' ','_').lower()}.csv", tamanhos, tempos)
        gpath = comparar_tempos(tempos, tamanhos, nome, tipo, graficos_dir)
        caminhos_graficos.append((nome, gpath))

    # ---------- Gráfico comparativo (todos) ----------
    plt.figure()
    for nome, _func, _tipo in algos:
        # ler CSV para montar o comparativo
        ns, ts = [], []
        with open(dados_dir / f"tempos_{nome.replace(' ','_').lower()}.csv", encoding="utf-8") as f:
            r = csv.DictReader(f)
            for row in r:
                ns.append(int(row["N"]))
                ts.append(float(row["tempo_s"]))
        plt.plot(ns, ts, marker="o", label=nome)
    plt.xlabel("Tamanho da Entrada (N)")
    plt.ylabel("Tempo (s)")
    plt.title("Comparativo de Algoritmos de Ordenação")
    plt.legend()
    plt.tight_layout()
    comp = graficos_dir / "comparativo_todos.png"
    plt.savefig(comp)
    plt.close()
    print(f"\nGráfico comparativo salvo em: {comp.resolve()}")

if __name__ == "__main__":
    main()
