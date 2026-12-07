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
    TEM_COLORAMA = False  #trata o erro de importação do colorama, caso não esteja instalado, define a variável TEM_COLORAMA como False

APP_NAME = "Gerenciador de tarefas"
VERSION = 1.0
MAX_TITLE = 40
FILE = Path ("tarefas.json")
FORMAT_DATE = "%d/%m/%Y %H:%M:%S"
PRIORITIES= ("Baixa", "Média", "Alta")
PESOS = array.array("i", [1, 2, 3])

def colorir(texto, cor=None):
    if cor is None or not TEM_COLORAMA: #testa se o colorama está instalado e se a cor é None
        return texto
    return f"{cor}{texto}{Style.RESET_ALL}" #saida final da função colorir, que retorna o texto colorido, se não tiver cor retorna o texto normal

class PendingTasks:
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

def LoadTasks():
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(colorir("Erro ao ler o arquivo de tarefas. O arquivo pode estar corrompido.", Fore.RED if TEM_COLORAMA else None))
        return []

def SaveTasks(tarefas):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, INDENT=2, ensure_ascii=False)
        
def ReadText(mensagem, obrigatorio=True):
    while True: 
        texto = input(mensagem).strip()
        if texto or not obrigatorio:
            return texto 
        print("Esse campo não pode ficar vazio.")
def ReadWhole(mensagem, minimo, maximo):
    while True: 
        entrada = input(mensagem)
        try:
            numero = int(entrada)
        except ValueError: #aqui trata o valueError sem quebrar
            print("Digite um número inteiro válido.")
        else:   #else é executado se não houver exceção, ou seja, se a conversão para inteiro for bem-sucedida
            if minimo <= numero <= maximo:
                return numero
            print(f"Digite um número entre {minimo} e {maximo}.")

def ReadDate(mensagem):
    while True:
        entrada = input(mensagem).strip()
        try:
            return datetime.strptime(texto, FORMAT_DATE).date()
        except ValueError:
            print("Digite uma data no formato dd/mm/aaaa(ex.: 25/12/2026).")
def ValidEmail(email) #valida o e-mail usando regex
    padrao = r"[\w.+-]+@[\w-]+\.[\w.-]+"
    return sorted(set(tag.lower() for tag in encontradas))

def ExtractTags(descricao):
    encontradas = re.findall(r"#(\w+)", descricao) #findall retorna todas as ocorrências do padrão na string, no caso, todas as palavras que começam com # e são seguidas por caracteres alfanuméricos
    return sorted(set(tag.lower() for tag in encontradas))


def RemainingDays(prazo_texto):
    if prazo_texto is None:
        return None
    prazo = datetime.strptime(prazo_texto, FORMAT_DATE).date()
    return (prazo - date.today()).days

def prazo_texto(tarefa)
    days = RemainingDays(tarefa["prazo"])
    if days is None:
        return "Sem prazo"
    elif days < 0 :
        return f"ATRASADA há {abs(days)} dia(s)"
    elif days == 0:
        return "Vence hoje"
    else:
        return f"Faltam {days} dia(s)"