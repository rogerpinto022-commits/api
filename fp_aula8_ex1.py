import requests

cep = input("digite seu cep: ").strip().replace("-","")

url = f"http://viacep.com.br/ws/{cep}/json"
resposta =requests.get(url)
dados = resposta.json()

if "erro" in dados:
    print('cep não encontrado.')
else:  
    print(f"logradouro: {dados['logradouro']}")
    print(f"bairro: {dados['bairro']}")
    print(f"cidade: {dados['localidade']}")
    print(f"uf:{dados['uf']}")

