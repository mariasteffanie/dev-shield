'''
O instituto Joga Junto vai checar todos os emails existentes utilizados pelos usuários. Para isso sua equipe precisará criar  um código para verificar se o email inserido pelo usuário tem o @jogajuntoinstituto.org no texto. 

Crie um input para verificar esse texto.

Crie casos de teste escritos em BDD, um com sucesso, e outro com falha. Execute os testes, documente e suba os resultados no Bitrix da sua equipe. 
'''

# código Python com input.

# validação do domínio.

# dois casos de teste em BDD.

# execução automatizada dos testes.

# relatório documentado para o Bitrix24.

import re
email = "@jogajuntoinstituto.org"

email = email.strip().lower()

email_usuario = input("Digite seu e-mail: ")

if validar_email(email_usuario):
    print("SUCESSO! E-mail institucional válido.")
else:
    print("FALHA! Utilize seu e-mail institucional.")