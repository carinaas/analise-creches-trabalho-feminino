from pathlib import Path
import pandas as pd
import requests

BRONZE_PATH = Path("data/01_bronze")
BRONZE_PATH.mkdir(parents=True, exist_ok=True)

def extrair_municipios_ibge():
    url = "https://servicodados.ibge.gov.br/api/v1/localidades/municipios"
    print("Conectando na API do IBGE...")

    response = requests.get(url)
    response.raise_for_status()
    dados = response.json()

    lista_municipios = []

    for item in dados:
        
        microrregiao = item.get("microrregiao") or {}
        mesorregiao = microrregiao.get("mesorregiao") or {}
        uf = mesorregiao.get("UF") or {}
        regiao = uf.get("regiao") or {}
        
        lista_municipios.append({
            "id_municipio_7_digitos": str(item.get("id")),
            "id_municipio_6_digitos": str(item.get("id"))[:6],
            "nome_municipio": item.get("nome"),
            "uf_sigla": uf.get("sigla"),
            "uf_nome": uf.get("nome"),
            "regiao": regiao.get("nome"),
        })

    df = pd.DataFrame(lista_municipios)

    caminho_arquivo = BRONZE_PATH / "ibge_municipios.csv"

    df.to_csv(caminho_arquivo, index=False, encoding="utf-8")

    print(f"Sucesso {len(df)} municípios salvos em {caminho_arquivo}")

if __name__ == "__main__":
   extrair_municipios_ibge()           