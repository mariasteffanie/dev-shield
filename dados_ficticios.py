'''
Filtre as pessoas levando em consideração os seguintes critérios:

com idade maior que 40 anos
com renda maior de 5 mil
com renda maior de 15 mil
'''

import csv
import pandas as pd

with open(r'C:\Users\User\Desktop\MariaSteffanieQA2026\dev-shield\dados_ficticios.py', 'r', encoding='utf-8', newline='') as arquivo:
    leitor = csv.reader(arquivo)

    for linha in leitor:
        print(linha)

        import csv

with open(r'C:\Users\User\Downloads\dados_ficticios (1).csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.reader(arquivo)

    for linha in leitor:
        print(linha)
    

df = pd.read_csv(r'C:\Users\User\Downloads\dados_ficticios (1).csv')

print(df)


idade_maior_40 = df[df['idade'] > 40]

renda_maior_5000 = df[df['renda'] > 5000]

renda_maior_15000 = df[df['renda'] > 15000]

print(df, idade_maior_40, renda_maior_5000, renda_maior_15000, sep="\n\n")
