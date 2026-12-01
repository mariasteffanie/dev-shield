 from datetime import date, timedelta
import json
import os

ARQUIVO = "alunos.json"

# Carregar os dados dos alunos
if os.path.exists(ARQUIVO):
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        alunos = json.load(arquivo)
else:
    alunos = {}


def salvar_dados():
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(alunos, arquivo, indent=4, ensure_ascii=False)


def registrar_frequencia():
    nome = input("Digite o nome do aluno: ").strip().title()

    if not nome:
        print("Nome inválido!")
        return

    hoje = date.today()
    hoje_str = hoje.isoformat()

    # Cadastrar aluno caso seja novo
    if nome not in alunos:
        alunos[nome] = {
            "frequencia": 0,
            "ultima_data": ""
        }

    aluno = alunos[nome]
    ultima_data = aluno["ultima_data"]

    # Verificar se o aluno já passou hoje
    if ultima_data == hoje_str:
        print("Frequência já registrada hoje!")
        return

    # Verificar se houve interrupção
    if ultima_data != "":
        data_anterior = date.fromisoformat(ultima_data)

        if hoje - data_anterior > timedelta(days=1):
            aluno["frequencia"] = 0

            print("\nQUE BOM VER VOCÊ DE VOLTA!")
            print("A PARTIR DE AGORA INICIAMOS MAIS UMA")
            print("CONTAGEM DE 21 DIAS PARA A PROMO TREINA JUNTO.")

    # Registrar presença
    aluno["frequencia"] += 1
    aluno["ultima_data"] = hoje_str

    salvar_dados()

    # Verificar mensagens
    if aluno["frequencia"] >= 21:
        print("\nUHUU! AGORA VOCÊ PODE PRESENTEAR")
        print("UM AMIGO OU AMIGA PARA TREINAR COM VOCÊ!")
        aluno["frequencia"] = 0
        salvar_dados()

    else:
        print("\nVOCÊ ESTÁ PARTICIPANDO DA NOSSA")
        print("PROMO TREINA JUNTO FIT!")

        print(f"\nFrequência atual: {aluno['frequencia']}/21 dias")
        print(f"Faltam {21 - aluno['frequencia']} dias para completar a promoção.")


# Menu principal
while True:
    print("\n====== JUNTOFIT ======")
    print("1 - Registrar frequência")
    print("2 - Consultar frequência")
    print("3 - Sair")

    opcao = input("\nEscolha uma opção: ")

    if opcao == "1":
        registrar_frequencia()

    elif opcao == "2":
        nome = input("Digite o nome do aluno: ").strip().title()

        if nome in alunos:
            print(f"\nAluno: {nome}")
            print(f"Frequência: {alunos[nome]['frequencia']}/21 dias")
        else:
            print("Aluno não encontrado!")

    elif opcao == "3":
        print("Sistema encerrado. Até logo!")
        break

    else:
        print("Opção inválida! Tente novamente.")