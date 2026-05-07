import requests

url = f" https://economia.awesomeapi.com.br/json/last/USD-BRL"
resposta =requests.get(url)
dados = resposta.json()

print(f"dollar: {dados['USDBRL']['bid']}")
