import random
from typing import Dict, Any
from models import PatoPrimordial # Importa só o modelo que ele precisa

# --- LÓGICA DE COMBATE (Missão 3) ---

class DroneCombate:
    """Sistema de controle do novo drone de captura."""
    
    def __init__(self, alvo: PatoPrimordial, relatorio_risco: Dict[str, Any]):
        print("\n--- INICIANDO MISSÃO DE CAPTURA ---")
        self.alvo = alvo
        self.relatorio_risco = relatorio_risco
        self.base_operacoes_lat_lon = (-15.793889, -47.882778) # Base da DSIN
        
        # Status do Drone
        self.bateria_percentual = 100.0
        self.combustivel_litros = 5000.0
        self.integridade_fisica = 100.0
        
        print(f"Alvo: Pato de {self.alvo.altura_cm:.2f}cm (Drone {self.alvo.drone_info.serial})")
        print(f"Local: {self.alvo.localizacao.cidade}, {self.alvo.localizacao.pais}")
        print(f"Nível de Risco: {self.relatorio_risco['grau_risco_percentual']}%")

    def _consumir_recursos(self, bateria: float, combustivel: float, dano: float = 0):
        self.bateria_percentual -= bateria
        self.combustivel_litros -= combustivel
        self.integridade_fisica -= dano
        if self.integridade_fisica < 0: self.integridade_fisica = 0
        if self.bateria_percentual < 0: self.bateria_percentual = 0
        
    def _calcular_distancia_da_base(self, lat: float, lon: float) -> float:
        """Copiamos a função de cálculo de distância aqui também."""
        base_lat, base_lon = self.base_operacoes_lat_lon
        distancia = ((lat - base_lat)**2 + (lon - base_lon)**2)**0.5
        return distancia * 100 # Distância em 'unidades de custo'

    def operar_voo(self):
        """Simula o voo até o local."""
        distancia = self._calcular_distancia_da_base(self.alvo.localizacao.latitude, self.alvo.localizacao.longitude)
        consumo_combustivel = distancia * 5
        consumo_bateria = distancia * 0.1
        
        print(f"Voando para o alvo... Consumindo {consumo_combustivel:.2f}L de combustível.")
        self._consumir_recursos(bateria=consumo_bateria, combustivel=consumo_combustivel)
        self.status_drone()

    def identificar_pontos_fracos(self) -> str:
        """Analisa o alvo em busca de fraquezas."""
        print("Analisando pontos fracos...")
        self._consumir_recursos(bateria=2.5, combustivel=0)
        
        if self.alvo.status_hibernacao != "desperto":
            return "Alvo está dormente (Ponto Fraco: Desatento)"
        if self.alvo.altura_cm < 50:
             return "Alvo é pequeno (Ponto Fraco: Vulnerável a redes de captura)"
        if self.alvo.peso_g > 500000: # 500kg
            return "Alvo é pesado (Ponto Fraco: Movimentação lenta em solo)"
        if self.alvo.super_poder and "curto-circuito" in self.alvo.super_poder.classificacao:
            return "Super-poder instável (Ponto Fraco: Vulnerável a água/sobrecarga)"
        
        return "Nenhum ponto fraco óbvio detectado. Proceder com cautela."

    def calcular_estrategia_ataque(self) -> str:
        """Calcula a estratégia de ataque baseada nos dados."""
        print("Calculando estratégia de ataque...")
        self.status_drone()
        
        if self.alvo.altura_cm > 100:
            return "Plano A: Ataque aéreo com projétil de alta densidade (Pedra)."
        if self.alvo.status_hibernacao == "hibernacao profunda":
            return "Plano S: Aproximação silenciosa com rede criogênica."
        if self.relatorio_risco['grau_risco_percentual'] > 90:
            return "Plano X: Retirada tática. Solicitar bombardeio orbital."
        return "Plano B: Ataque padrão com tranquilizante."

    def utilizar_gerador_defesas_aleatorias(self):
        """Tenta combater um super-poder."""
        if not self.alvo.super_poder:
            print("Alvo não possui super-poder ativo. Defesas em espera.")
            return

        print(f"ALERTA! Pato usou '{self.alvo.super_poder.nome}'!")
        self._consumir_recursos(bateria=15, combustivel=0, dano=random.uniform(5, 20))
        
        defesas = {
            "Tempestade Elétrica": "Ativando para-raios de titânio e isolamento de borracha!",
            "Grito Supersônico": "Emitindo frequência de cancelamento de ruído e blindando microfones!",
            "Lançar lasers pelos olhos": "Ativando escudos reflexivos de adamantium!",
            "Manipular elementos da natureza": "Sistema de Defesa Aleatório ativado: Teleportando crianças com brigadeiros! (Fraqueza: Chocolate?)"
        }
        
        defesa_escolhida = defesas.get(self.alvo.super_poder.nome, "Ativando escudo de energia padrão!")
        
        print(f"DEFESA ATIVADA: {defesa_escolhida}")
        if "brigadeiros" in defesa_escolhida:
            print("Pato foi distraído pelos brigadeiros. Captura efetuada!")
            self.integridade_fisica = 0
        
        self.status_drone()

    def status_drone(self):
        print(f"  [Status do Drone: Bateria: {self.bateria_percentual:.1f}% | Combustível: {self.combustivel_litros:.1f}L | Integridade: {self.integridade_fisica:.1f}%]")