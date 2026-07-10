import json

# ==========================================
# 1. BASE DE DADOS INICIAL (DADOS MÍNIMOS)
# ==========================================
# Estrutura central do sistema usando dicionários padrão do Python
jogadores = {
    "Neymar": {"selecao": "Brasil", "clube": "PSG", "posicao": "Atacante"},
    "Marquinhos": {"selecao": "Brasil", "clube": "PSG", "posicao": "Zagueiro"},
    "Vinicius Jr": {"selecao": "Brasil", "clube": "Real Madrid", "posicao": "Atacante"},
    "Rodrygo": {"selecao": "Brasil", "clube": "Real Madrid", "posicao": "Atacante"},
    "Casemiro": {"selecao": "Brasil", "clube": "Manchester United", "posicao": "Meio-Campo"},
    "Antony": {"selecao": "Brasil", "clube": "Manchester United", "posicao": "Atacante"},
    "Messi": {"selecao": "Argentina", "clube": "PSG", "posicao": "Atacante"},
    "Julián Álvarez": {"selecao": "Argentina", "clube": "Manchester City", "posicao": "Atacante"},
    "Modric": {"selecao": "Croácia", "clube": "Real Madrid", "posicao": "Meio-Campo"},
    "Mbappé": {"selecao": "França", "clube": "PSG", "posicao": "Atacante"},
    "Weverton": {"selecao": "Brasil", "clube": "Palmeiras", "posicao": "Goleiro"}
}

# Dicionário de listas para mapear o inverso (Clube -> Lista de Jogadores)
clubes = {}

# ==========================================
# 2. FUNÇÕES DE SUTENTO E GERENCIAMENTO
# ==========================================
def sincronizar_clubes():
    """Recria o dicionário de clubes baseado no dicionário de jogadores."""
    global clubes
    clubes.clear()
    for nome_jogador, info in jogadores.items():
        clube = info["clube"]
        if clube not in clubes:
            clubes[clube] = []
        clubes[clube].append(nome_jogador)

def carregar_dados():
    """Desafio Extra: Carrega os dados de um arquivo JSON se ele existir."""
    global jogadores
    try:
        with open("dados_copa.json", "r", encoding="utf-8") as f:
            jogadores = json.load(f)
        print("[INFO] Dados carregados com sucesso do arquivo JSON!")
    except FileNotFoundError:
        print("[INFO] Arquivo de persistência não encontrado. Usando dados padrão.")
    sincronizar_clubes()

def salvar_dados():
    """Desafio Extra: Salva os dados atuais em um arquivo JSON."""
    try:
        with open("dados_copa.json", "w", encoding="utf-8") as f:
            json.dump(jogadores, f, ensure_ascii=False, indent=4)
        print("[INFO] Alterações salvas com sucesso!")
    except Exception as e:
        print(f"[ERRO] Não foi possível salvar os dados: {e}")

# ==========================================
# 3. FUNCIONALIDADES DO SISTEMA (4 A 6 REQUISITOS)
# ==========================================

# [F1: MODIFICAÇÃO] Cadastrar/Atualizar Jogador
def cadastrar_jogador():
    print("\n--- CADASTRAR / ATUALIZAR JOGADOR ---")
    nome = input("Nome do Jogador: ").strip()
    if not nome:
        print("[ERRO] O nome não pode ser vazio.")
        return
        
    selecao = input("Seleção: ").strip()
    clube = input("Clube Atual: ").strip()
    posicao = input("Posição: ").strip()
    
    if not selecao or not clube or not posicao:
        print("[ERRO] Todos os campos são obrigatórios.")
        return

    # Insere ou atualiza no dicionário central
    jogadores[nome] = {"selecao": selecao, "clube": clube, "posicao": posicao}
    sincronizar_clubes()
    print(f"Sucesso: {nome} foi registrado/atualizado!")

# [F2: MODIFICAÇÃO] Remover Jogador
def remover_jogador():
    print("\n--- REMOVER JOGADOR ---")
    nome = input("Digite o nome exato do jogador para remover: ").strip()
    
    # Tratamento de erro: Chave inexistente (Requisito de Robustez)
    if nome in jogadores:
        del jogadores[nome]
        sincronizar_clubes()
        print(f"Sucesso: {nome} foi removido do sistema.")
    else:
        print("[ERRO] Jogador não encontrado no sistema.")

# [F3: CONSULTA] Buscar por Jogador Específico
def buscar_jogador():
    print("\n--- BUSCAR JOGADOR ---")
    nome = input("Nome do jogador: ").strip()
    
    if nome in jogadores:
        info = jogadores[nome]
        print("\n+---------------------------------------+")
        print(f"  Jogador: {nome}")
        print(f"  Seleção: {info['selecao']}")
        print(f"  Clube:   {info['clube']}")
        print(f"  Posição: {info['posicao']}")
        print("+---------------------------------------+")
    else:
        print("[ERRO] Jogador não encontrado.")

# [F4: CONSULTA] Listar Jogadores de um Clube
def listar_jogadores_por_clube():
    print("\n--- JOGADORES POR CLUBE ---")
    clube_busca = input("Digite o nome do clube: ").strip()
    
    if clube_busca in clubes:
        print(f"\nJogadores do {clube_busca} na Copa ({len(clubes[clube_busca])} no total):")
        for idx, jog in enumerate(clubes[clube_busca], 1):
            info = jogadores[jog]
            print(f"  {idx}. {jog} ({info['selecao']} - {info['posicao']})")
    else:
        print(f"[AVISO] Nenhum jogador convocado pertence ao clube '{clube_busca}'.")

# [F5: ANÁLISE / AUTORAL] Ranking de Clubes que mais cederam jogadores
def ranking_clubes():
    print("\n--- RANKING DE CLUBES QUE MAIS CEDERAM JOGADORES ---")
    if not clubes:
        print("Nenhum dado cadastrado.")
        return
        
    # Ordena os clubes pela quantidade de jogadores (tamanho da lista de valores)
    ranking = sorted(clubes.items(), key=lambda item: len(item[1]), reverse=True)
    
    # Desafio Extra: Visualização Textual em formato de tabela e gráfico de barras
    print(f"\n{'Pos':<4} | {'Clube':<20} | {'Qtd':<4} | Gráfico")
    print("-" * 55)
    for idx, (clube, lista_jogadores) in enumerate(ranking, 1):
        qtd = len(lista_jogadores)
        barra = "■" * qtd  # Gráfico de barras textual
        print(f"{idx:<4} | {clube:<20} | {qtd:<4} | {barra}")

# ==========================================
# 4. INTERAÇÃO E INTERFACE (MENU)
# ==========================================
def menu():
    carregar_dados()
    while True:
        print("\n=========================================")
        print("   SISTEMA DE CONVOCADOS POR CLUBE       ")
        print("=========================================")
        print("1. Cadastrar / Atualizar Jogador")
        print("2. Remover Jogador")
        print("3. Buscar Dados de um Jogador")
        print("4. Listar Jogadores de um Clube")
        print("5. Ver Ranking de Clubes (Gráfico/Tabela)")
        print("6. Sair do Sistema")
        print("=========================================")
        
        opcao = input("Escolha uma opção (1-6): ").strip()
        
        # Tratamento de erro: Entrada inválida / Opção Inexistente
        if opcao == "1":
            cadastrar_jogador()
        elif opcao == "2":
            rever_jogador = remover_jogador()
        elif opcao == "3":
            buscar_jogador()
        elif opcao == "4":
            listar_jogadores_por_clube()
        elif opcao == "5":
            ranking_clubes()
        elif opcao == "6":
            print("\nSalvando dados e encerrando o sistema...")
            salvar_dados()
            print("Até logo!")
            break
        else:
            print("[ERRO] Opção inválida! Escolha um número de 1 a 6.")

if __name__ == "__main__":
    menu()
