from src.extract import Extract
from src.load import Load

extractor = Extract()
loader = Load()


for nome_variavel, codigo_variavel in extractor.variavel.items():
    for nome_sexo, codigo_sexo in extractor.sexo.items():
        print(f"Extraindo {nome_variavel} ({codigo_variavel}) - {nome_sexo} ({codigo_sexo})...")

        data = extractor.extract_pnadc(variavel=codigo_variavel, sexo=codigo_sexo)

        nome_arquivo = f"pernambuco_{nome_variavel}_{nome_sexo}"
        loader.load_json(nome_arquivo, data)

print("Extração concluída.")