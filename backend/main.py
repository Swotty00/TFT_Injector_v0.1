import os
import requests
from dotenv import load_dotenv
import pandas as pd
import json

# Carrega as variáveis definidas no .env
load_dotenv()

API_KEY = os.getenv("RGAPI_TOKEN")
if not API_KEY:
    raise ValueError("RGAPI_TOKEN não está definido no .env")

# Cabeçalhos necessários pra API da Riot
headers = {
    "X-Riot-Token": API_KEY
}

# Exemplo de endpoint: pegar um summoner pelo nome
def buscar_summoner_por_nome(regiao="br1"):
    url = f"https://{regiao}.api.riotgames.com/tft/league/v1/challenger"
    resposta = requests.get(url, headers=headers)

    if resposta.status_code == 200:
        dados = resposta.json()
        with open("dados_api.json", "w", encoding="utf-8") as arquivo:
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
            print("Arquivo salvo com sucesso!")

            return dados
    else:
        print(f"Erro {resposta.status_code}:", resposta.text)
        return None
    
def buscar_summoner(puuid,regiao="br1"):
    url = f"https://{regiao}.api.riotgames.com/tft/summoner/v1/summoners/by-puuid/{puuid}"
    dados = requests.get(url, headers=headers)

    return dados

def read_entries(arquivo):
    with open(arquivo, 'r', encoding='utf-8') as f:
        dados = json.load(f)

    df = pd.json_normalize(dados, record_path=['entries'])
    return df

def summoner():
    dado = requests.get(f"https://americas.api.riotgames.com/riot/account/v1/accounts/by-puuid/{valor}", headers=headers)
    if dado.status_code == 200:
            print(dado.json())

if __name__ == "__main__":
    df = read_entries("dados_api.json")

    for _, valor in df['puuid'].items():
        dado = requests.get(f"https://americas.api.riotgames.com/tft/match/v1/matches/by-puuid/{valor}/ids", headers=headers)
        if dado.status_code == 200:
            for item in dado.json():
                match = requests.get(f"https://americas.api.riotgames.com/tft/match/v1/matches/{item}", headers=headers)
                print(match.json())