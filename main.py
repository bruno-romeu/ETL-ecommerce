from google import genai
from dotenv import load_dotenv
from utils_json import extract_json

import pandas as pd
import requests
import json
import os
import ast

load_dotenv()

url = 'https://dummyjson.com/products'

data = requests.get(url).json()
df = pd.json_normalize(data['products'])
updates = {}

def get_prod(id):
    data = requests.get(f'{url}/{id}').json()
    df = pd.DataFrame([data])
    print(df.values)


def generate_ai_updates(id, product):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
    response = client.models.generate_content(
        model="gemini-2.5-pro",

        contents=[
            {
                "role": "user",
                "parts": [{
                    "text": """
        Você é um especialista em otimização de e-commerce. Seu objetivo é analisar produtos com baixa avaliação e sugerir melhorias estratégicas que aumentem a taxa de conversão.

        IMPORTANT:
            Responda SOMENTE com um JSON válido.
            Sem texto antes.
            Sem texto depois.
            Sem explicações.
            Sem markdown.
            Sem ```.
            A resposta deve ser APENAS um objeto JSON, usando aspas duplas ".    
        
        REGRAS IMPORTANTES:
1. Melhore o título e a descrição com base no produto fornecido.
2. Sugira um novo preço realista.
3. Não invente características inexistentes.
4. Explique brevemente o raciocínio.

FORMATO DA RESPOSTA:
Responda SOMENTE com um JSON válido (sem texto fora do JSON).
Sem markdown, sem ``` e sem explicações fora do JSON.

O JSON DEVE SEGUIR EXATAMENTE ESTA ESTRUTURA:

{
  "improved_title": "",
  "improved_description": "",
  "suggested_price": 0,
  "reasoning": ""
}
        """
                }]
            },
            {
                "role": "user",
                "parts": [{
                    "text": f"""
        Agora analise o produto abaixo e gere as melhorias:

        {product}
        """
                }]
            }
        ]
    )
    raw = response.text
    parsed = extract_json(raw)
    updates[id] = parsed
    return parsed


for idx, row in df.iterrows():
    product_data = row.to_dict()
    update = generate_ai_updates(row["id"], product_data)

    title = update['improved_title']
    description = update['improved_description']
    price = update['suggested_price']

    df.at[idx, 'title'] = update.get('improved_title', row['title'])
    df.at[idx, 'description'] = update.get('improved_description', row['description'])
    df.at[idx, 'price'] = update.get('suggested_price', row['price'])

    print(f"Produto {row['id']} atualizado localmente!")
