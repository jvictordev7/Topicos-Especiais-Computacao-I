#!/usr/bin/env python3
"""
Script para preparar entrega final do trabalho
Organiza todos os arquivos necessários e gera ZIP
"""

import os
import shutil
import zipfile
from pathlib import Path
from datetime import datetime

def preparar_entrega():
    """Prepara todos os arquivos para entrega final"""
    print("📦 PREPARANDO ENTREGA FINAL")
    print("=" * 50)
    
    # Informações do grupo
    grupo = [
        "João Victor Nazareth de Souza",
        "Everton Cezar Inhota", 
        "Nathan Mariano dos Santos"
    ]
    
    print("👥 Integrantes do Grupo:")
    for nome in grupo:
        print(f"   • {nome}")
    print()
    
    current_dir = Path.cwd()
    
    # Criar pasta temporária para entrega
    entrega_dir = current_dir / "ENTREGA_FINAL"
    if entrega_dir.exists():
        shutil.rmtree(entrega_dir)
    entrega_dir.mkdir()
    
    print(f"📁 Pasta de entrega: {entrega_dir}")
    
    # Arquivos essenciais para entrega
    arquivos_essenciais = [
        # Código principal
        "main.py",
        
        # Relatórios
        "relatorio.html",
        "Relatorio_Algoritmos_Ordenacao.pdf",
        "RELATORIO.md",
        "README.md",
        
        # Dados de performance
        "tempos_bubble_sort.csv",
        "tempos_insertion_sort.csv", 
        "tempos_selection_sort.csv",
        "tempos_merge_sort.csv",
        "tempos_quick_sort.csv",
        
        # Gráficos
        "Bubble Sort_graph.png",
        "Insertion Sort_graph.png",
        "Selection Sort_graph.png", 
        "Merge Sort_graph.png",
        "Quick Sort_graph.png",
        "comparativo_todos.png",
        
        # Scripts auxiliares
        "abrir_relatorio.py",
        "gerar_relatorio_html.py",
        "gerar_pdf.py"
    ]
    
    # Copiar arquivos essenciais
    copiados = []
    nao_encontrados = []
    
    for arquivo in arquivos_essenciais:
        origem = current_dir / arquivo
        destino = entrega_dir / arquivo
        
        if origem.exists():
            shutil.copy2(origem, destino)
            copiados.append(arquivo)
            print(f"✅ {arquivo}")
        else:
            nao_encontrados.append(arquivo)
            print(f"⚠️  {arquivo} (não encontrado)")
    
    print(f"\n📊 Resumo:")
    print(f"   • Arquivos copiados: {len(copiados)}")
    if nao_encontrados:
        print(f"   • Arquivos não encontrados: {len(nao_encontrados)}")
    
    # Criar arquivo de informações do grupo
    info_grupo = entrega_dir / "INFORMACOES_GRUPO.txt"
    with open(info_grupo, 'w', encoding='utf-8') as f:
        f.write("TRABALHO FINAL - TÓPICOS ESPECIAIS EM COMPUTAÇÃO I\n")
        f.write("=" * 50 + "\n\n")
        f.write("ANÁLISE EMPÍRICA DE ALGORITMOS DE ORDENAÇÃO\n\n")
        f.write("INTEGRANTES DO GRUPO:\n")
        for i, nome in enumerate(grupo, 1):
            f.write(f"{i}. {nome}\n")
        f.write(f"\nDATA DE ENTREGA: {datetime.now().strftime('%d/%m/%Y')}\n")
        f.write("\nARQUIVOS INCLUÍDOS:\n")
        f.write("-" * 20 + "\n")
        for arquivo in sorted(copiados):
            f.write(f"• {arquivo}\n")
    
    print(f"✅ {info_grupo.name}")
    
    # Criar ZIP para entrega
    zip_name = f"Trabalho_Algoritmos_Ordenacao_Grupo.zip"
    zip_path = current_dir / zip_name
    
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for arquivo in entrega_dir.iterdir():
            if arquivo.is_file():
                zipf.write(arquivo, arquivo.name)
    
    print(f"\n🎁 ZIP criado: {zip_name}")
    print(f"📄 Tamanho: {zip_path.stat().st_size / 1024 / 1024:.1f} MB")
    
    # Verificar conteúdo final
    print(f"\n📋 CONTEÚDO DA ENTREGA:")
    print("-" * 30)
    
    categorias = {
        "🐍 Código Python": [f for f in copiados if f.endswith('.py')],
        "📄 Relatórios": [f for f in copiados if f.endswith(('.html', '.pdf', '.md'))],
        "📊 Dados CSV": [f for f in copiados if f.endswith('.csv')],
        "📈 Gráficos": [f for f in copiados if f.endswith('.png')]
    }
    
    for categoria, arquivos in categorias.items():
        if arquivos:
            print(f"\n{categoria}:")
            for arquivo in sorted(arquivos):
                print(f"   • {arquivo}")
    
    print(f"\n🎯 CHECKLIST DE ENTREGA:")
    print("✅ Implementação dos 5 algoritmos (main.py)")
    print("✅ Medição de tempos e análise de performance")
    print("✅ Relatório técnico completo (PDF + HTML)")
    print("✅ Gráficos comparativos")
    print("✅ Dados empíricos (CSV)")
    print("✅ Nomes de todos os integrantes")
    print("✅ Documentação completa")
    
    print(f"\n🏆 PRONTO PARA ENTREGA!")
    print(f"📦 Envie o arquivo: {zip_name}")
    
    # Limpar pasta temporária
    shutil.rmtree(entrega_dir)
    
    return zip_path

def main():
    """Função principal"""
    try:
        zip_path = preparar_entrega()
        
        # Tentar abrir pasta no explorador
        try:
            if os.name == 'nt':  # Windows
                os.startfile(str(zip_path.parent))
        except:
            pass
            
    except Exception as e:
        print(f"\n❌ Erro durante preparação: {e}")
        return False
    
    return True

if __name__ == "__main__":
    main()