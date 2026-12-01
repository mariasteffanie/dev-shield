'''
Crie uma persona com a biblioteca Faker com nome, idade e cidade. Criando o atributo random.int para gerar valores aleatórios para idade.
'''

from faker import Faker
import pandas as pd

fake = Faker('pt_BR')

dados = {
    'Nome': [],
    'idade': [],
    'cidade': []
}

for i in range (1, 30):
    nome = fake.name()
    idade = fake.random_int(min=18, max=50)
    cidade = fake.city()

    dados['Nome'].append(nome)
    dados['idade'].append(idade)
    dados['cidade'].append(cidade)

df = pd.DataFrame(dados)

print(df)