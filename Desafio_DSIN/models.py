from typing import Optional

# --- ESTRUTURAS DE DADOS (Modelos) ---

class DroneInfo:
    """Informações sobre o drone que coletou os dados."""
    def __init__(self, serial: str, marca: str, fabricante: str, pais_origem: str):
        self.serial = serial
        self.marca = marca
        self.fabricante = fabricante
        self.pais_origem = pais_origem

class Localizacao:
    """Informações de localização do Pato."""
    def __init__(self, cidade: str, pais: str, latitude: float, longitude: float, precisao_m: float, ponto_referencia: Optional[str] = None):
        self.cidade = cidade
        self.pais = pais
        self.latitude = latitude
        self.longitude = longitude
        self.precisao_m = precisao_m
        self.ponto_referencia = ponto_referencia

class SuperPoder:
    """Informações sobre o super-poder de um pato desperto."""
    def __init__(self, nome: str, descricao: str, classificacao: str):
        self.nome = nome
        self.descricao = descricao
        self.classificacao = classificacao # Ex: "bélico, raro, alto risco"

class PatoPrimordial:
    """A classe principal para catalogar um Pato Primordial."""
    def __init__(self, drone_info: DroneInfo, altura_cm: float, peso_g: float, 
                 localizacao: Localizacao, status_hibernacao: str, 
                 quantidade_mutacoes: int, 
                 batimentos_cardiacos_bpm: Optional[int] = None, 
                 super_poder: Optional[SuperPoder] = None):
        
        self.drone_info = drone_info
        self.altura_cm = altura_cm
        self.peso_g = peso_g
        self.localizacao = localizacao
        self.status_hibernacao = status_hibernacao # "desperto", "em transe", "hibernacao profunda"
        self.quantidade_mutacoes = quantidade_mutacoes
        self.batimentos_cardiacos_bpm = batimentos_cardiacos_bpm
        self.super_poder = super_poder