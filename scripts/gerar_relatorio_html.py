import csv
import os
from pathlib import Path

def gerar_html_com_dados():
    """
    Gera uma versão do relatório HTML com dados reais dos CSVs
    """
    # Ler dados dos CSVs
    algoritmos = [
        ("bubble_sort", "Bubble Sort"),
        ("insertion_sort", "Insertion Sort"), 
        ("selection_sort", "Selection Sort"),
        ("merge_sort", "Merge Sort"),
        ("quick_sort", "Quick Sort")
    ]
    
    dados_tabela = []
    
    for arquivo, nome in algoritmos:
        csv_path = f"../dados/tempos_{arquivo}.csv"
        if os.path.exists(csv_path):
            with open(csv_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                tempos = []
                tamanhos = []
                for row in reader:
                    tamanhos.append(int(row['N']))
                    tempos.append(float(row['tempo_s']))
                
                if tempos:
                    tempo_min = min(tempos)
                    tempo_max = max(tempos)
                    tempo_medio = sum(tempos) / len(tempos)
                    
                    dados_tabela.append({
                        'nome': nome,
                        'arquivo': arquivo,
                        'min': tempo_min,
                        'max': tempo_max,
                        'medio': tempo_medio,
                        'tamanhos': tamanhos,
                        'tempos': tempos
                    })
    
    # Gerar HTML com dados reais
    html_template = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Análise Empírica de Algoritmos de Ordenação - Resultados</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }

        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }

        .header {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
            text-align: center;
        }

        .header h1 {
            color: #2c3e50;
            font-size: 2.5em;
            margin-bottom: 10px;
            background: linear-gradient(45deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }

        .section {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        }

        .section h2 {
            color: #2c3e50;
            font-size: 1.8em;
            margin-bottom: 20px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }

        .data-table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
            background: white;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 3px 15px rgba(0, 0, 0, 0.1);
        }

        .data-table th {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: center;
            font-weight: 600;
        }

        .data-table td {
            padding: 12px 15px;
            text-align: center;
            border-bottom: 1px solid #eee;
        }

        .data-table tr:nth-child(even) {
            background-color: #f8f9fa;
        }

        .data-table tr:hover {
            background-color: #e3f2fd;
            transition: background-color 0.3s ease;
        }

        .chart-container {
            text-align: center;
            background: #f8f9fa;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.1);
            margin-bottom: 20px;
        }

        .chart-container img {
            max-width: 100%;
            height: auto;
            border-radius: 8px;
            box-shadow: 0 3px 15px rgba(0, 0, 0, 0.1);
        }

        .results-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }

        .highlight {
            background: linear-gradient(45deg, #FFD700, #FFA500);
            color: #333;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }

        .summary-card {
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
            margin-bottom: 20px;
        }

        .summary-card h3 {
            margin-bottom: 15px;
            font-size: 1.3em;
        }

        .footer {
            text-align: center;
            padding: 30px;
            color: rgba(255, 255, 255, 0.8);
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📊 Resultados Completos da Análise</h1>
            <p>Dados Empíricos dos Algoritmos de Ordenação</p>
        </div>

        <div class="section">
            <h2>📈 Resumo Executivo</h2>
            <div class="summary-card">
                <h3>🏆 Algoritmos Mais Eficientes</h3>
                <p>Para conjuntos grandes: <strong>Quick Sort e Merge Sort</strong> (O(n log n))</p>
                <p>Para conjuntos pequenos: <strong>Insertion Sort</strong> pode ser competitivo</p>
            </div>
        </div>

        <div class="section">
            <h2>📊 Tabela Completa de Tempos (em segundos)</h2>
            <table class="data-table">
                <thead>
                    <tr>
                        <th>Tamanho (N)</th>"""
    
    # Adicionar cabeçalhos dos algoritmos
    for dados in dados_tabela:
        html_template += f'<th>{dados["nome"]}</th>'
    
    html_template += """
                    </tr>
                </thead>
                <tbody>"""
    
    # Criar linhas da tabela
    if dados_tabela:
        max_tamanhos = max(len(dados['tamanhos']) for dados in dados_tabela)
        
        for i in range(max_tamanhos):
            html_template += "<tr>"
            
            # Tamanho
            if i < len(dados_tabela[0]['tamanhos']):
                html_template += f"<td><strong>{dados_tabela[0]['tamanhos'][i]}</strong></td>"
            else:
                html_template += "<td>-</td>"
            
            # Tempos para cada algoritmo
            for dados in dados_tabela:
                if i < len(dados['tempos']):
                    tempo = dados['tempos'][i]
                    if tempo < 0.001:
                        html_template += f"<td>{tempo:.6f}</td>"
                    elif tempo < 1:
                        html_template += f"<td>{tempo:.4f}</td>"
                    else:
                        html_template += f"<td>{tempo:.2f}</td>"
                else:
                    html_template += "<td>-</td>"
            
            html_template += "</tr>"
    
    html_template += """
                </tbody>
            </table>
        </div>

        <div class="section">
            <h2>📈 Estatísticas de Performance</h2>
            <table class="data-table">
                <thead>
                    <tr>
                        <th>Algoritmo</th>
                        <th>Tempo Mínimo (s)</th>
                        <th>Tempo Máximo (s)</th>
                        <th>Tempo Médio (s)</th>
                        <th>Complexidade</th>
                    </tr>
                </thead>
                <tbody>"""
    
    # Adicionar estatísticas
    complexidades = {
        "Bubble Sort": "O(n²)",
        "Insertion Sort": "O(n²)", 
        "Selection Sort": "O(n²)",
        "Merge Sort": "O(n log n)",
        "Quick Sort": "O(n log n)"
    }
    
    for dados in dados_tabela:
        html_template += f"""
                    <tr>
                        <td><strong>{dados['nome']}</strong></td>
                        <td>{dados['min']:.6f}</td>
                        <td>{dados['max']:.4f}</td>
                        <td>{dados['medio']:.4f}</td>
                        <td>{complexidades.get(dados['nome'], 'N/A')}</td>
                    </tr>"""
    
    html_template += """
                </tbody>
            </table>
        </div>

        <div class="section">
            <h2>📊 Visualizações</h2>
            <div class="results-grid">
                <div class="chart-container">
                    <h3>Bubble Sort</h3>
                    <img src="../graficos/Bubble Sort_graph.png" alt="Gráfico Bubble Sort" onerror="this.style.display='none';">
                </div>
                <div class="chart-container">
                    <h3>Selection Sort</h3>
                    <img src="../graficos/Selection Sort_graph.png" alt="Gráfico Selection Sort" onerror="this.style.display='none';">
                </div>
                <div class="chart-container">
                    <h3>Insertion Sort</h3>
                    <img src="../graficos/Insertion Sort_graph.png" alt="Gráfico Insertion Sort" onerror="this.style.display='none';">
                </div>
                <div class="chart-container">
                    <h3>Merge Sort</h3>
                    <img src="../graficos/Merge Sort_graph.png" alt="Gráfico Merge Sort" onerror="this.style.display='none';">
                </div>
                <div class="chart-container">
                    <h3>Quick Sort</h3>
                    <img src="../graficos/Quick Sort_graph.png" alt="Gráfico Quick Sort" onerror="this.style.display='none';">
                </div>
            </div>
            
            <div class="chart-container">
                <h3>🏆 Comparativo Geral</h3>
                <img src="../graficos/comparativo_todos.png" alt="Gráfico Comparativo" onerror="this.style.display='none';">
            </div>
        </div>

        <div class="section">
            <h2>💡 Conclusões Baseadas nos Dados</h2>
            <div class="highlight">
                <h3>🎯 Insights Principais:</h3>
                <ul>"""
    
    # Adicionar insights baseados nos dados
    if dados_tabela:
        melhor_geral = min(dados_tabela, key=lambda x: x['medio'])
        pior_geral = max(dados_tabela, key=lambda x: x['medio'])
        
        html_template += f"""
                    <li><strong>Melhor performance média:</strong> {melhor_geral['nome']} ({melhor_geral['medio']:.4f}s)</li>
                    <li><strong>Menor performance média:</strong> {pior_geral['nome']} ({pior_geral['medio']:.4f}s)</li>"""
    
    html_template += """
                    <li><strong>Escalabilidade:</strong> Algoritmos O(n log n) mantêm performance estável</li>
                    <li><strong>Algoritmos O(n²):</strong> Tempo cresce drasticamente com entrada maior</li>
                    <li><strong>Recomendação:</strong> Use Quick Sort ou Merge Sort para dados grandes</li>
                </ul>
            </div>
        </div>
    </div>

    <div class="footer">
        <p>🔬 Análise gerada automaticamente a partir dos dados experimentais</p>
        <p>© 2025 - João Victor Nazareth de Souza</p>
    </div>
</body>
</html>"""
    
    # Salvar arquivo
    with open('resultados_detalhados.html', 'w', encoding='utf-8') as f:
        f.write(html_template)
    
    print("✅ Arquivo 'resultados_detalhados.html' gerado com sucesso!")
    print("📊 Contém dados reais extraídos dos CSVs")

if __name__ == "__main__":
    gerar_html_com_dados()