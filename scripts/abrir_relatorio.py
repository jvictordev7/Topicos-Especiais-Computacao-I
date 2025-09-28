import webbrowser
import os
from pathlib import Path

def abrir_relatorio():
    """
    Abre o relatório HTML no navegador padrão
    """
    current_dir = Path.cwd().parent  # Voltar uma pasta pois estamos em /scripts
    
    # Lista dos arquivos HTML disponíveis
    arquivos_html = [
        ("relatorio.html", "Relatório Principal - Visão Geral"),
        ("extras/resultados_detalhados.html", "Resultados Detalhados com Dados")
    ]
    
    print("🌐 Relatórios HTML Disponíveis:")
    print("=" * 50)
    
    for i, (arquivo, descricao) in enumerate(arquivos_html, 1):
        caminho = current_dir / arquivo
        if caminho.exists():
            print(f"{i}. {arquivo}")
            print(f"   📝 {descricao}")
            print(f"   📂 {caminho}")
            print()
        else:
            print(f"{i}. {arquivo} - ❌ NÃO ENCONTRADO")
            print()
    
    # Verificar imagens disponíveis na pasta graficos
    print("🖼️  Gráficos Disponíveis:")
    print("=" * 30)
    
    graficos_dir = current_dir / "graficos"
    graficos = [
        "Bubble Sort_graph.png",
        "Selection Sort_graph.png", 
        "Insertion Sort_graph.png",
        "Merge Sort_graph.png",
        "Quick Sort_graph.png",
        "comparativo_todos.png"
    ]
    
    for grafico in graficos:
        caminho = graficos_dir / grafico
        if caminho.exists():
            print(f"✅ {grafico}")
        else:
            print(f"❌ {grafico} - NÃO ENCONTRADO")
    
    print("\n" + "=" * 50)
    print("💡 Para visualizar:")
    print("1. Abra qualquer arquivo .html no seu navegador")
    print("2. Ou execute: python abrir_relatorio.py")
    
    # Tentar abrir automaticamente
    try:
        relatorio_principal = current_dir / "relatorio.html"
        if relatorio_principal.exists():
            print(f"\n🚀 Abrindo {relatorio_principal} no navegador...")
            webbrowser.open(f"file://{relatorio_principal.absolute()}")
        else:
            print("\n❌ Arquivo relatorio.html não encontrado!")
    except Exception as e:
        print(f"\n❌ Erro ao abrir o navegador: {e}")
        print("💡 Abra manualmente o arquivo relatorio.html no seu navegador")

def main():
    print("🎓 TRABALHO FINAL - Análise de Algoritmos de Ordenação")
    print("👨‍💻 João Victor Nazareth de Souza")
    print("=" * 60)
    abrir_relatorio()

if __name__ == "__main__":
    main()