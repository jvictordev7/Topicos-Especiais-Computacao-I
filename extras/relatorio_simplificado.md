# RELATÓRIO TÉCNICO
## Análise Empírica de Algoritmos de Ordenação

**Disciplina:** Tópicos Especiais em Computação I  
**Grupo:**
- João Victor Nazareth de Souza
- Everton Cezar Inhota  
- Nathan Mariano dos Santos

**Data:** 01/10/2025

---

## 1. INTRODUÇÃO

A ordenação de dados é uma operação fundamental na computação, utilizada para organizar informações de forma a facilitar operações como busca, análise e processamento. Este trabalho analisa empiricamente cinco algoritmos clássicos de ordenação, comparando seus desempenhos práticos com suas complexidades teóricas.

**Algoritmos analisados:**
- **Bubble Sort** - O(n²)
- **Selection Sort** - O(n²)  
- **Insertion Sort** - O(n²)
- **Merge Sort** - O(n log n)
- **Quick Sort** - O(n log n)

## 2. DESCRIÇÃO DAS IMPLEMENTAÇÕES

### 2.1 Bubble Sort
Compara elementos adjacentes e os troca se estiverem fora de ordem. Implementado com otimização de parada antecipada quando não há mais trocas.

### 2.2 Selection Sort  
Encontra o menor elemento e o coloca na primeira posição, depois repete para as posições seguintes.

### 2.3 Insertion Sort
Insere cada elemento na posição correta dentro da parte já ordenada do array.

### 2.4 Merge Sort
Algoritmo de divisão e conquista que divide o array pela metade, ordena cada parte recursivamente e depois mescla os resultados.

### 2.5 Quick Sort
Escolhe um pivô, particiona o array em elementos menores e maiores que o pivô, e aplica recursivamente o processo.

## 3. RESULTADOS E ANÁLISE

### 3.1 Metodologia
- **Tamanhos testados:** 50, 100, 200, 500, 1000, 2000 elementos
- **Dados:** Números inteiros aleatórios únicos
- **Medição:** Tempo de execução em segundos usando `timeit`
- **Seed fixa:** Para reprodutibilidade dos resultados

### 3.2 Resultados Obtidos
Os dados completos estão no arquivo `resultados_analise.csv` e visualizados nos gráficos:
- `comparativo_algoritmos.png` - Comparação entre todos os algoritmos
- `algoritmos_individuais.png` - Desempenho individual de cada algoritmo

### 3.3 Análise dos Resultados

**Algoritmos O(n²):**
- Apresentam crescimento quadrático do tempo conforme esperado
- Bubble Sort é o mais lento devido às múltiplas trocas
- Insertion Sort mostra melhor performance para entradas pequenas

**Algoritmos O(n log n):**
- Escalabilidade superior para entradas grandes
- Quick Sort geralmente mais rápido que Merge Sort
- Diferença significativa a partir de N = 500

**Validação da Complexidade:**
Os resultados empíricos confirmam as previsões teóricas da notação Big O, com os algoritmos O(n log n) mantendo vantagem crescente sobre os O(n²) conforme o aumento do tamanho da entrada.

## 4. CONCLUSÃO

A análise empírica confirma que:

1. **Para entradas pequenas (N ≤ 100):** Todos os algoritmos são competitivos
2. **Para entradas médias (100 < N ≤ 500):** Diferença entre O(n²) e O(n log n) torna-se evidente
3. **Para entradas grandes (N > 500):** Algoritmos O(n log n) são claramente superiores

**Recomendações:**
- **Insertion Sort:** Eficiente para arrays pequenos ou quase ordenados
- **Quick Sort:** Melhor escolha geral para performance
- **Merge Sort:** Garantia de O(n log n) no pior caso
- **Evitar Bubble/Selection Sort:** Para aplicações que requerem eficiência

Os resultados práticos validaram completamente as previsões teóricas da análise de complexidade, demonstrando a importância da escolha adequada do algoritmo conforme o contexto da aplicação.

---
**Arquivos gerados:** `main_simplificado.py`, `resultados_analise.csv`, gráficos PNG