'''
Crie um DataFrame com os seguintes dados:

Nome, idade e cidade. Sendo 3 pessoas moradoras de Recife, 2 de Salvador, 1 de são paulo e 1 de Manaus

Depois, filtre os dados para exibir na tela apenas os moradores do Recife.
'''


import pandas as pd

# Criando o DataFrame
dados = {
    'Nome': ['Ana', 'Carlos', 'Mariana', 'João', 'Pedro', 'Lucas', 'Beatriz'],
    'Idade': [25, 30, 22, 35, 28, 40, 27],
    'Cidade': [
        'Recife',
        'Recife',
        'Recife',
        'Salvador',
        'Salvador',
        'São Paulo',
        'Manaus'
    ]
}

df = pd.DataFrame(dados)

# Exibindo todos os dados
print("Todos os moradores:")
print(df)

# Filtrando apenas os moradores de Recife
recife = df[df['Cidade'] == 'Recife']

# Exibindo o resultado do filtro
print("\nMoradores de Recife:")
print(recife)
