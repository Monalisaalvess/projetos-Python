import array
import json 
import math
import re 
from datetime import date, datetime 
from pathlib import Path

try:
    from colorama import Fore, Style, init
    init(autoreset=True)
    TEM_COLORAMA = True
except ImportError:
    TEM_COLORAMA = False  """trata o erro de importação do colorama"""

APP_NAME = "Gerenciador de tarefas"
VERSAO = 1.0
MAX_TITLE = 40
ARQUIVO = Path ("tarefas.json")
FORMAT_DATE = "%d/%m/%Y %H:%M:%S"
PRIORIDADES= ("Baixa", "Média", "Alta")
PESOS = array.array("i", [1, 2, 3])

def colorir(texto, cor=None):
    if cor is None or not TEM_COLORAMA: """testa se o colorama está instalado e se a cor é None"""
        return texto
    return f"{cor}{texto}{Style.RESET_ALL}" """saida final da função colorir, que retorna o texto colorido, se não tiver cor retorna o texto normal"""

class TarefasPendentes:
    def __init__(self, tarefas):
        self.tarefas = tarefas
        self.posicao = 0

    def __iter__(self):
        return self
    
    def __next__(self):
        while self.posicao < len(self.tarefas):
            tarefa = self.tarefas[self.posicao]
            self.posicao += 1
            if not tarefa["concluida"]:
                return tarefa
        raise StopIteration

def carregar_tarefas():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(colorir("Erro ao ler o arquivo de tarefas. O arquivo pode estar corrompido.", Fore.RED if TEM_COLORAMA else None))
        return []

def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, INDENT=2, ensure_ascii=False)
        
def ler_texto(mensagem, obrigatorio=True):
    while True: 
        texto = input(mensagem).strip()
        if tex or not obrigatorio:
            retu