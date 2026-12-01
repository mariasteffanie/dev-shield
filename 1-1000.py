
for numero in range(1, 1001):
    

    if numero % 2 == 0:
        print(f"{numero} é par.")
    else:
        print(numero)

        
        
for tabuada in range(1, 11):
    resultado = tabuada * tabuada
    print(f"{tabuada} x {tabuada} = {resultado}")



frutas = ["maçã", "pessego", "laranja", "uva", "morango"]


alergias = ["pessego"]


for fruta in frutas:

    
    if fruta in alergias:
        print(fruta)