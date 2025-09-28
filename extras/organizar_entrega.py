import os
import shutil
from pathlib import Path

def organizar_entrega():
    """
    Organiza arquivos para entrega, removendo arquivos desnecessários
    """
    print("🧹 ORGANIZANDO ARQUIVOS PARA ENTREGA")
    print("=" * 50)
    
    # Criar pasta para arquivos desnecessários
    pasta_backup = Path("arquivos_desnecessarios")
    pasta_backup.mkdir(exist_ok=True)
    
    # Arquivos essenciais para manter
    essenciais = [
        "main.py",
        "relatorio.html", 
        "resultados_detalhados.html",
        "RELATORIO.md",
        "README.md",
        "abrir_relatorio.py",
        "gerar_relatorio_html.py"
    ]
    
    # Extensões essenciais
    extensoes_essenciais = ['.csv', '.png']
    
    # Contar arquivos por categoria
    arquivos_txt = list(Path('.').glob('*.txt'))
    arquivos_mantidos = []
    arquivos_movidos = []
    
    print(f"📋 Encontrados {len(arquivos_txt)} arquivos .txt")
    
    # Mover arquivos de saída (desnecessários)
    for arquivo in arquivos_txt:
        if arquivo.name.startswith('saida_'):
            shutil.move(str(arquivo), pasta_backup / arquivo.name)
            arquivos_movidos.append(arquivo.name)
        else:
            arquivos_mantidos.append(arquivo.name)
    
    # Manter apenas alguns arquivos de entrada como exemplo
    entradas = [f for f in arquivos_txt if f.name.startswith('entrada_')]
    entradas_exemplo = ['entrada_50.txt', 'entrada_200.txt', 'entrada_1000.txt']
    
    for arquivo in entradas:
        if arquivo.name not in entradas_exemplo and arquivo.exists():
            shutil.move(str(arquivo), pasta_backup / arquivo.name)
            arquivos_movidos.append(arquivo.name)
            arquivos_mantidos.remove(arquivo.name)
    
    print(f"✅ Mantidos: {len(arquivos_mantidos)} arquivos de entrada")
    print(f"📦 Movidos: {len(arquivos_movidos)} arquivos para backup")
    
    # Listar arquivos finais para entrega
    print("\n" + "=" * 50)
    print("📦 ARQUIVOS PARA ENTREGA:")
    print("=" * 50)
    
    print("\n📄 Código e Scripts:")
    for arq in essenciais:
        if Path(arq).exists():
            print(f"  ✅ {arq}")
        else:
            print(f"  ❌ {arq} (não encontrado)")
    
    print("\n📊 Dados e Resultados:")
    for ext in extensoes_essenciais:
        arquivos = list(Path('.').glob(f'*{ext}'))
        for arq in arquivos:
            print(f"  ✅ {arq.name}")
    
    print("\n📁 Exemplos de Entrada:")
    for arq in arquivos_mantidos:
        print(f"  ✅ {arq}")
    
    print(f"\n📦 Backup criado em: {pasta_backup.absolute()}")
    print("💡 Arquivos movidos podem ser restaurados se necessário")
    
    # Calcular tamanho final
    arquivos_finais = []
    for arq in essenciais:
        if Path(arq).exists():
            arquivos_finais.append(Path(arq))
    
    for ext in extensoes_essenciais:
        arquivos_finais.extend(Path('.').glob(f'*{ext}'))
    
    arquivos_finais.extend([Path(f) for f in arquivos_mantidos if Path(f).exists()])
    
    tamanho_total = sum(f.stat().st_size for f in arquivos_finais if f.exists())
    print(f"\n📏 Tamanho total para entrega: {tamanho_total/1024:.1f} KB")
    
    print("\n" + "=" * 50)
    print("🎯 RECOMENDAÇÃO FINAL:")
    print("=" * 50)
    print("Para a entrega do trabalho, você precisa apenas:")
    print("1. 📄 main.py (código principal)")
    print("2. 📊 arquivos .csv (dados dos tempos)")
    print("3. 📈 arquivos .png (gráficos)")
    print("4. 📝 relatorio.html OU PDF do relatório")
    print("5. 📋 2-3 arquivos de entrada como exemplo")
    print("\n❌ Os 35 arquivos de saída são DESNECESSÁRIOS!")
    print("❌ Todos os 14 arquivos de entrada também são desnecessários")
    print("   (o código pode regenerá-los automaticamente)")

if __name__ == "__main__":
    organizar_entrega()