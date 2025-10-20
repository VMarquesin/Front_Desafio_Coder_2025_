from typing import Optional, Dict, Any
# Importa as classes que acabamos de definir no outro arquivo
from models import PatoPrimordial, DroneInfo, Localizacao, SuperPoder 

# --- CONSTANTES ---
PE_PARA_CM = 30.48
LIBRA_PARA_G = 453.592
JARDA_PARA_M = 0.9144

# --- LÓGICA DE CATÁLOGO E ANÁLISE (Missões 1 e 2) ---

class CatalogoPatos:
    """O sistema principal que armazena e processa os dados."""
    
    def __init__(self):
        self.patos_catalogados: list[PatoPrimordial] = []
        self.base_operacoes_lat_lon = (-15.793889, -47.882778) # Ex: DSIN em Brasília

    def adicionar_pato(self, dados_brutos: Dict[str, Any]):
        """
        Esta é a função chave da Missão 1.
        Ela recebe os dados brutos do drone e os NORMALIZA antes de criar o objeto.
        """
        print(f"Processando dados do drone {dados_brutos['drone_info']['serial']}...")

        # 1. Normalizar Altura e Peso
        altura_cm = dados_brutos['altura']['valor']
        if dados_brutos['altura']['unidade'] == 'pés':
            altura_cm = dados_brutos['altura']['valor'] * PE_PARA_CM
            
        peso_g = dados_brutos['peso']['valor']
        if dados_brutos['peso']['unidade'] == 'libras':
            peso_g = dados_brutos['peso']['valor'] * LIBRA_PARA_G

        # 2. Normalizar Precisão da Localização
        precisao_m = dados_brutos['localizacao']['precisao']['valor']
        if dados_brutos['localizacao']['precisao']['unidade'] == 'jardas':
            precisao_m = dados_brutos['localizacao']['precisao']['valor'] * JARDA_PARA_M

        # 3. Criar objetos aninhados
        drone_info = DroneInfo(**dados_brutos['drone_info'])
        
        localizacao = Localizacao(
            cidade=dados_brutos['localizacao']['cidade'],
            pais=dados_brutos['localizacao']['pais'],
            latitude=dados_brutos['localizacao']['latitude'],
            longitude=dados_brutos['localizacao']['longitude'],
            precisao_m=precisao_m,
            ponto_referencia=dados_brutos['localizacao'].get('ponto_referencia')
        )

        super_poder_obj = None
        if 'super_poder' in dados_brutos:
            super_poder_obj = SuperPoder(**dados_brutos['super_poder'])

        # 4. Criar o objeto PatoPrimordial
        novo_pato = PatoPrimordial(
            drone_info=drone_info,
            altura_cm=altura_cm,
            peso_g=peso_g,
            localizacao=localizacao,
            status_hibernacao=dados_brutos['status_hibernacao'],
            quantidade_mutacoes=dados_brutos['quantidade_mutacoes'],
            batimentos_cardiacos_bpm=dados_brutos.get('batimentos_cardiacos_bpm'),
            super_poder=super_poder_obj
        )

        self.patos_catalogados.append(novo_pato)
        print(f"Pato catalogado com sucesso! Total: {len(self.patos_catalogados)}")

    def _calcular_distancia_da_base(self, lat: float, lon: float) -> float:
        """Função simplificada para calcular 'distância'."""
        base_lat, base_lon = self.base_operacoes_lat_lon
        distancia = ((lat - base_lat)**2 + (lon - base_lon)**2)**0.5
        return distancia * 100 # Distância em 'unidades de custo'

    def gerar_relatorio_captura(self, pato: PatoPrimordial) -> Dict[str, Any]:
        """Gera as estatísticas de Custo-Benefício para um Pato."""
        
        # 1. Custo Operacional (Transporte)
        custo_operacional = 1000 # Custo base
        custo_operacional += self._calcular_distancia_da_base(pato.localizacao.latitude, pato.localizacao.longitude) * 5
        custo_operacional += (pato.altura_cm / 100) * 100
        custo_operacional += (pato.peso_g / 1000) * 2
        
        # 2. Grau de Risco e Poderio Militar
        grau_risco = 0
        poderio_necessario = "Nenhum"
        
        if pato.status_hibernacao == "desperto":
            grau_risco = 80
            poderio_necessario = "Alto"
            if pato.super_poder and "bélico" in pato.super_poder.classificacao:
                grau_risco = 100
                poderio_necessario = "Extremo (Nível Vingadores)"
            elif pato.super_poder and "raro" in pato.super_poder.classificacao:
                grau_risco += 15

        elif pato.status_hibernacao == "em transe":
            grau_risco = 30
            poderio_necessario = "Médio (Equipe de contenção)"
            if pato.batimentos_cardiacos_bpm and pato.batimentos_cardiacos_bpm > 10:
                grau_risco += (pato.batimentos_cardiacos_bpm - 10) * 1.5
                poderio_necessario = "Alto (Risco de despertar)"

        elif pato.status_hibernacao == "hibernacao profunda":
            grau_risco = 5
            poderio_necessario = "Baixo (Equipe de extração)"
            if pato.batimentos_cardiacos_bpm and pato.batimentos_cardiacos_bpm < 1:
                grau_risco = 1

        # 3. Ganho em Conhecimento (Valor Científico)
        ganho_conhecimento = pato.quantidade_mutacoes * 10
        if pato.super_poder:
            ganho_conhecimento += 100
            if "raro" in pato.super_poder.classificacao:
                ganho_conhecimento += 200
        if pato.localizacao.ponto_referencia:
             ganho_conhecimento += 25
        
        # 4. Custo de Sequenciamento
        custo_sequenciamento = pato.quantidade_mutacoes * 500

        # 5. Classificação Final
        score = (ganho_conhecimento * 10) / (custo_operacional + custo_sequenciamento + (grau_risco * 100))

        return {
            "id_pato_drone": pato.drone_info.serial,
            "score_custo_beneficio": round(score, 5),
            "grau_risco_percentual": round(grau_risco, 2),
            "poderio_militar_necessario": poderio_necessario,
            "custo_operacional_estimado": round(custo_operacional, 2),
            "custo_sequenciamento_estimado": round(custo_sequenciamento, 2),
            "ganho_conhecimento_estimado": round(ganho_conhecimento, 2)
        }