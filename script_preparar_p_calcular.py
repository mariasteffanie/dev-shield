
lançamento = ("vestido", "shorts", "camiseta", "bolsa", "chinelo")
print (lançamento)

lançamento = ["vestido", "shorts", "camiseta", "bolsa", "chinelo"]
print (lançamento)

lançamento = {"vestido", "shorts", "camiseta", "bolsa", "chinelo"}
lançamento.add("sapato")
lançamento.add("jaqueta")
print (lançamento)

lançamento = ["vestido", "shorts", "camiseta", "bolsa", "chinelo", "sapato", "jaqueta"]
lançamento.pop(0)
print (lançamento)

lançamento =["shorts", "camiseta", "bolsa", "chinelo", "sapato", "jaqueta"]
lançamento.pop()
print (lançamento)

lançamento = ["shorts", "camiseta", "bolsa", "chinelo", "sapato", "jaqueta"]
print(lançamento[0])

lançamento = ["shorts", "camiseta", "bolsa", "chinelo", "sapato"]
print(len(lançamento))

pessoa = {
"nome": "Maria",
"idade": 26,
"profissão": "QA"
}
print(pessoa)

pessoa= {
    "nome": "maria",
    "idade": 26,
    "profissão": "QA"
}
print(pessoa["nome"])
