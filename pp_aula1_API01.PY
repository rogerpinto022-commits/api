import requests

dollar = input("moeda atual: ")
url = "httpsmoedas://economia.awesomeapi.com.br/json/last/USD-BRL,EURBRL,BTCBRL"
resposta =requests.get(url)
dados = resposta.json()

if "erro" in dados:
    print('valor não encontrado.')
else:
    print(f"dollar: {dados["USDBRL"]["bid"]}")
    print(f"euro: {dados["EURBRL"]["bid"]}")
    print(f"bitcoin: {dados["BTCBRL"]["bid"]}")





   
