import json
import os

pasta_dados = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")

def carregar_json(arquivo):
    caminho = os.path.join(pasta_dados, arquivo + ".json")

    try:
        with open(caminho, "r", encoding="utf-8") as f:
            dados = json.load(f)

        return dados

    except FileNotFoundError:
        print(f"Arquivo inexistente: {arquivo}")
        return None
    
    except json.JSONDecodeError:
        print(f"Erro nma estrutura do json: {arquivo}")
        return None
