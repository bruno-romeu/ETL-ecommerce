import json

def extract_json(text):
    """
    Extrai o primeiro JSON válido contido na string.
    Tenta encontrar o '{' inicial e balancear chaves até formar um JSON completo.
    """

    start = text.find("{")
    if start == -1:
        raise ValueError("Nenhum JSON encontrado no texto.")

    stack = 0
    for i in range(start, len(text)):
        if text[i] == "{":
            stack += 1
        elif text[i] == "}":
            stack -= 1
            if stack == 0:
                json_str = text[start:i+1]
                return json.loads(json_str)

    raise ValueError("Não foi possível formar um JSON válido.")
