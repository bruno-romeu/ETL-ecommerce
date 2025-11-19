# ETL para ecommerce

Este projeto utiliza Python, DummyJSON e a API Gemini para analisar produtos de e-commerce e gerar melhorias automáticas em **título**, **descrição** e **preço sugerido**, simulando um processo real de otimização de catálogo.

O objetivo é demonstrar como IA pode apoiar estratégias de conversão analisando produtos com avaliações baixas e oferecendo sugestões inteligentes.

---

## Funcionalidades

- Consumo de produtos diretamente da API **DummyJSON**
- Identificação de produtos com base em regras (ex.: IDs, avaliação, etc.)
- Envio dos dados para a **API Gemini**
- Geração automática de:
  - Título otimizado
  - Descrição aprimorada
  - Preço sugerido
  - Raciocínio da IA
- Atualização dos dados no dataframe local (simulando atualização de catálogo)
- Extração robusta de JSON da resposta da IA (mesmo quando ela envia texto adicional)

---

## 🛠️ Tecnologias usadas

- Python 3.10+
- Requests
- Pandas
- Google Gemini API (via `google-genai`)
- dotenv
- DummyJSON (como fonte de dados fake)

---

## Instalação

Clone o repositório:

```bash
git clone https://github.com/bruno-romeu/ETL-ecommerce.git
cd ETL-ecommerce
```

Crie o ambiente virtual:
```bash
python -m venv .venv
```

Instale as dependências:
```bash
pip install -r requirements.txt
```

Crie um arquivo .env na raiz do projeto para armazenar a chave de API do Gemini (ou a sua IA de preferência)

Como executar:
```bash
python main.py
```

## Limitações
 - O DummyJSON é apenas um mock → alterações não são persistidas.

 - A API Gemini Pro (free tier) permite 50 requisições/dia.

