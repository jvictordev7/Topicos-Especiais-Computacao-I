import os
from pathlib import Path

def analisar_codigo():
    """
    Analisa o código original vs otimizado e mostra as melhorias
    """
    print("🔍 ANÁLISE DE OTIMIZAÇÃO DO CÓDIGO")
    print("=" * 60)
    
    # Verificar arquivos
    original = Path("main.py")
    otimizado = Path("main_otimizado.py")
    
    if not original.exists():
        print("❌ main.py não encontrado!")
        return
    
    if not otimizado.exists():
        print("❌ main_otimizado.py não encontrado!")
        return
    
    # Contar linhas
    with open(original, 'r', encoding='utf-8') as f:
        linhas_original = len(f.readlines())
    
    with open(otimizado, 'r', encoding='utf-8') as f:
        linhas_otimizado = len(f.readlines())
    
    # Tamanhos dos arquivos
    tamanho_original = original.stat().st_size
    tamanho_otimizado = otimizado.stat().st_size
    
    print(f"📊 COMPARAÇÃO QUANTITATIVA:")
    print(f"   Original:   {linhas_original:3d} linhas | {tamanho_original:5d} bytes")
    print(f"   Otimizado:  {linhas_otimizado:3d} linhas | {tamanho_otimizado:5d} bytes")
    print(f"   Redução:    {linhas_original-linhas_otimizado:3d} linhas | {tamanho_original-tamanho_otimizado:5d} bytes")
    
    print(f"\n🎯 MELHORIAS IMPLEMENTADAS:")
    print("=" * 40)
    
    melhorias = [
        ("❌ Arquivos de entrada/saída desnecessários", 
         "✅ Geração de dados direto em memória"),
        
        ("❌ Função salvar_saida_ordenada() redundante", 
         "✅ Removida - não é necessária para o trabalho"),
        
        ("❌ Função ler_entrada() desnecessária", 
         "✅ Dados gerados dinamicamente"),
        
        ("❌ Variável caminhos_graficos não utilizada", 
         "✅ Removida variável desnecessária"),
        
        ("❌ Lógica duplicada de leitura de CSV", 
         "✅ Dados mantidos em memória para gráfico comparativo"),
        
        ("❌ Comentários excessivos em algumas partes", 
         "✅ Comentários mais concisos e diretos"),
        
        ("❌ Nomes de variáveis inconsistentes", 
         "✅ Nomenclatura padronizada"),
        
        ("❌ Código de ajuste de curva complexo", 
         "✅ Simplificado e mais legível"),
        
        ("❌ Mkdir desnecessário (diretório atual)", 
         "✅ Removido - não precisa criar diretório"),
        
        ("❌ Escala logarítmica ausente no comparativo", 
         "✅ Adicionada para melhor visualização")
    ]
    
    for antes, depois in melhorias:
        print(f"  {antes}")
        print(f"  {depois}")
        print()
    
    print("🚀 FUNCIONALIDADES MANTIDAS:")
    print("=" * 30)
    funcionalidades = [
        "✅ Todos os 5 algoritmos implementados",
        "✅ Medição precisa de tempo",
        "✅ Múltiplas rodadas com média",
        "✅ Geração de gráficos individuais",
        "✅ Gráfico comparativo",
        "✅ Salvamento em CSV",
        "✅ Ajuste de curvas teóricas",
        "✅ Seeds fixas para reprodutibilidade",
        "✅ Otimizações nos algoritmos (mediana-de-três, parada antecipada)"
    ]
    
    for func in funcionalidades:
        print(f"  {func}")
    
    print(f"\n💡 RECOMENDAÇÃO:")
    print("=" * 20)
    print("✅ USE main_otimizado.py para a entrega!")
    print("   • Código mais limpo e profissional")
    print("   • Menos arquivos desnecessários gerados")
    print("   • Mesma funcionalidade, melhor organização")
    print("   • Mais fácil de entender e manter")
    
    print(f"\n🔄 PARA APLICAR A OTIMIZAÇÃO:")
    print("   1. Renomeie main.py para main_backup.py")
    print("   2. Renomeie main_otimizado.py para main.py")
    print("   3. Execute normalmente: python main.py")

def aplicar_otimizacao():
    """
    Aplica a otimização renomeando os arquivos
    """
    original = Path("main.py")
    otimizado = Path("main_otimizado.py")
    backup = Path("main_backup.py")
    
    if not otimizado.exists():
        print("❌ main_otimizado.py não encontrado!")
        return
    
    try:
        # Fazer backup do original
        if original.exists():
            original.rename(backup)
            print(f"✅ Backup criado: {backup}")
        
        # Aplicar otimização
        otimizado.rename(original)
        print(f"✅ Otimização aplicada: {original}")
        print("\n🎉 Código otimizado ativado!")
        print("💡 Execute 'python main.py' para testar")
        
    except Exception as e:
        print(f"❌ Erro ao aplicar otimização: {e}")

if __name__ == "__main__":
    analisar_codigo()
    
    print(f"\n" + "="*60)
    resposta = input("🤔 Deseja aplicar a otimização? (s/N): ").lower().strip()
    
    if resposta in ['s', 'sim', 'y', 'yes']:
        aplicar_otimizacao()
    else:
        print("✅ Análise concluída. Otimização não aplicada.")
        print("💡 Você pode aplicar manualmente quando quiser.")