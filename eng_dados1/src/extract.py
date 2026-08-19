import requests


class Extract:

    URL = "https://servicodados.ibge.gov.br/api/v3/agregados/4093/periodos/201201-202601"

    variavel = {
        "taxa_desocupacao": 4099,
        "taxa_participacao_forca_trabalho": 4096,
        "taxa_informalidade": 12466,
    }

    sexo = {
        "total": 6794,
        "homens": 4,
        "mulheres": 5,
    }

    def __init__(self, localidade="N3[26]"):
        
        self.localidade = localidade

    def extract_pnadc(self, variavel, sexo):
        
        url = (
            f"{self.URL}/variaveis/{variavel}"
            f"?localidades={self.localidade}"
            f"&classificacao=2[{sexo}]"
        )

        response = requests.get(url)
        response.raise_for_status()  
        data = response.json()
        return data