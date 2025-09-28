# Relatório Técnico — Análise Empírica de Algoritmos de Ordenação
**Disciplina:** Tópicos Especiais em Computação I  
**Grupo:**
- João Victor Nazareth de Souza
- Everton Cezar Inhota
- Nathan Mariano dos Santos

**Data:** 01/10/2025

## 1. Introdução
Breve definição de ordenação e sua importância. Algoritmos analisados: Bubble, Selection, Insertion, Merge e Quick. Objetivo: medir tempo prático e comparar com Big O.

## 2. Descrição das Implementações
- **Bubble Sort:** comparação e trocas adjacentes; parada antecipada quando não há trocas.
- **Insertion Sort:** insere elemento atual na posição correta à esquerda.
- **Selection Sort:** seleciona o menor e troca com a posição atual.
- **Merge Sort:** divide e conquista, mescla ordenada.
- **Quick Sort:** particiona por mediana-de-três para mitigar piores casos.

## 3. Resultados e Análise
### 3.1 Tabelas de tempo (s)
(Anexar/colar as tabelas geradas: `tempos_*.csv` ou resumir em uma tabela.)

### 3.2 Gráficos individuais
Inserir:
- Bubble Sort: `Bubble Sort_graph.png`
- Selection Sort: `Selection Sort_graph.png`
- Insertion Sort: `Insertion Sort_graph.png`
- Merge Sort: `Merge Sort_graph.png`
- Quick Sort: `Quick Sort_graph.png`

### 3.3 Gráfico comparativo
Inserir `comparativo_todos.png`.

### 3.4 Discussão com Big O
- **O(n²)** (Bubble/Selection/Insertion): Curvas crescem acentuadamente; para N maiores tornam-se dominantes.
- **O(n log n)** (Merge/Quick): Escalam melhor; tempos significativamente menores para N médios e grandes.
- Quick pode superar Merge por menor constante e localidade de cache; piores casos mitigados pela mediana-de-três.

## 4. Conclusão
Resumir:
- Para entradas pequenas, todos funcionam; Insertion pode ir bem.
- Para entradas médias/grandes, **Merge/Quick** vencem.
- Resultados condizem com a teoria de complexidade (Big O).
