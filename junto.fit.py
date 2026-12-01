'''
Na "JUNTOFIT", se um aluno tiver frequência de 21 vezes, sem interrupções, ele ganha um mês de aulas gratuitas para presentear um acompanhante. Caso contrário, ele não se qualifica para o benefício.

Na catraca de acesso, haverá uma tela voltada para o cliente. Todos os dias, quando ele passar, deve aparecer a mensagem "VOCÊ ESTÁ PARTICIPANDO DA NOSSA PROMO TREINA JUNTO"

Quando ele completar 21 identificações seguidas, deve aparecer a mensagem "UHUU. AGORA VOCÊ PODE PRESENTEAR UM AMIGO OU AMIGA PARA TREINAR COM VOCÊ".

Caso o cliente tenha uma certa frequência, mas falte algum dia, quando retornar, deve aparecer "QUE BOM VER VOCÊ DE VOLTA. A PARTIR DE AGORA INICIAMOS MAIS UMA CONTAGEM DE 21 DIAS PARA A PROMO TREINA JUNTO."
'''

print("===== ACADEMIA JUNTOFIT =====")

nome = input("Digite o nome do aluno: ")

frequencia = int(input("Quantos dias seguidos você frequentou a academia? "))

faltou = input("Você faltou algum dia? (sim/nao): ")

if faltou == "sim":

    print("\nQUE BOM VER VOCE DE VOLTA!")
    print("A PARTIR DE AGORA INICIAMOS MAIS UMA")
    print("CONTAGEM DE 21 DIAS PARA A PROMO TREINA JUNTO.")

elif frequencia >= 21:

    print("\nUHUU! AGORA VOCE PODE PRESENTEAR")
    print("UM AMIGO OU AMIGA PARA TREINAR COM VOCE.")

else:

    print("\nVOCE ESTA PARTICIPANDO DA NOSSA PROMO TREINA JUNTO!")

    print("Aluno:", nome)
    print("Frequencia atual:", frequencia, "dias")

    print("Faltam", 21 - frequencia, "dias para ganhar o beneficio.")
