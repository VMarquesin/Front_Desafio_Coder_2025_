# Importa as classes de LÓGICA dos outros arquivos
from catalogo import CatalogoPatos
from combate import DroneCombate

# --- FUNÇÃO PRINCIPAL (MAIN) ---
def rodar_simulacao():
    
    # --- DADOS BRUTOS SIMULADOS DOS DRONES ---
    
    # Pato 1: Padrão EUA, em transe
    dados_drone_1 = {
        "drone_info": {"serial": "USA-007", "marca": "SkyHawk", "fabricante": "US Drones Inc.", "pais_origem": "EUA"},
        "altura": {"valor": 5.5, "unidade": "pés"}, 
        "peso": {"valor": 150, "unidade": "libras"},
        "localizacao": {
            "cidade": "Nova York", "pais": "EUA", "latitude": 40.7128, "longitude": -74.0060,
            "precisao": {"valor": 10, "unidade": "jardas"},
            "ponto_referencia": "Estátua da Liberdade"
        },
        "status_hibernacao": "em transe",
        "batimentos_cardiacos_bpm": 12,
        "quantidade_mutacoes": 15
    }

    # Pato 2: Padrão SI, desperto e perigoso
    dados_drone_2 = {
        "drone_info": {"serial": "BR-001", "marca": "Carcará", "fabricante": "Embraer Defesa", "pais_origem": "Brasil"},
        "altura": {"valor": 210, "unidade": "cm"},
        "peso": {"valor": 120000, "unidade": "g"},
        "localizacao": {
            "cidade": "Santa Isabel do Rio Negro", "pais": "Brasil", "latitude": -0.413, "longitude": -65.019,
            "precisao": {"valor": 15, "unidade": "m"},
            "ponto_referencia": "Pico da Neblina"
        },
        "status_hibernacao": "desperto",
        "quantidade_mutacoes": 88,
        "super_poder": {
            "nome": "Tempestade Elétrica",
            "descricao": "Gera descargas elétricas em área.",
            "classificacao": "bélico, raro, alto risco de curto-circuito"
        }
    }

    # --- MISSÃO 1: CATALOGAR ---
    print("===== INICIANDO MISSÃO 1: CATALOGAÇÃO =====")
    catalogo = CatalogoPatos()
    catalogo.adicionar_pato(dados_drone_1)
    catalogo.adicionar_pato(dados_drone_2)
    
    # --- MISSÃO 2: ANÁLISE DE RISCO ---
    print("\n===== INICIANDO MISSÃO 2: VISÃO DE CAPTURA =====")
    
    relatorios = []
    for pato in catalogo.patos_catalogados:
        relatorio = catalogo.gerar_relatorio_captura(pato)
        relatorios.append(relatorio)
        print(f"Relatório para Drone {relatorio['id_pato_drone']}:")
        print(f"  - Score Custo-Benefício: {relatorio['score_custo_beneficio']}")
        print(f"  - Risco: {relatorio['grau_risco_percentual']}% ({relatorio['poderio_militar_necessario']})")
        print(f"  - Custo Total (Op + Seq): ${relatorio['custo_operacional_estimado'] + relatorio['custo_sequenciamento_estimado']:.2f}")
        print(f"  - Ganho Científico: {relatorio['ganho_conhecimento_estimado']} pontos")

    # --- MISSÃO 3: CAPTURA ---
    print("\n===== INICIANDO MISSÃO 3: CAPTURA =====")
    pato_alvo = catalogo.patos_catalogados[1] # O Pato do Pico da Neblina
    relatorio_alvo = relatorios[1]

    drone_de_captura = DroneCombate(alvo=pato_alvo, relatorio_risco=relatorio_alvo)
    
    # Executar a missão
    drone_de_captura.operar_voo()
    ponto_fraco = drone_de_captura.identificar_pontos_fracos()
    print(f"Ponto Fraco Identificado: {ponto_fraco}")
    
    estrategia = drone_de_captura.calcular_estrategia_ataque()
    print(f"Estratégia Definida: {estrategia}")
    
    print("\n--- INICIANDO COMBATE ---")
    drone_de_captura.utilizar_gerador_defesas_aleatorias()
    
    print("\n===== MISSÃO CONCLUÍDA =====")


if __name__ == "__main__":
    rodar_simulacao()