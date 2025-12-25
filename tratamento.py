import json
from datetime import datetime

#  Lê o JSON
with open("teste_instar (1).json", "r", encoding="utf-8") as f:
    dados = json.load(f)

for item in dados:

    # Conversão da data
    data = datetime.strptime(item["dataRealizacao"], "%Y-%m-%d %H:%M:%S")

    item[
        "titulo"] = f"O evento será dia {data.strftime('%d/%m/%Y')} às {data.strftime('%H:%M:%S')}"  # Atualização  "título"

    if isinstance(item["descricao"], list):  # Conversão "descrição"para string

        item["descricao"] = " ".join(item["descricao"])

    for arquivo in item["arquivos"]:  # Padronização das datas

        if "/" in arquivo["data"]:  # datas para o formato padrão SQL (YYYY-MM-DD HH:MM:SS)

            d = datetime.strptime(arquivo["data"], "%d/%m/%Y")
            arquivo["data"] = d.strftime("%Y-%m-%d 00:00:00")

        if "titulo" in arquivo and arquivo["titulo"] in (None, "", []):  # Remoção do campo "título"

            del arquivo["titulo"]
    if "autor" in item and item["autor"] in (None, "", []):  # Remoção do campo "autor"

        del item["autor"]
with open("resultado.json", "w", encoding="utf-8") as f:  # salva os dados em  novo arquivo JSON

    json.dump(dados, f, indent=4, ensure_ascii=False)

print(" Arquivo 'resultado.json' gerado com sucesso.")
