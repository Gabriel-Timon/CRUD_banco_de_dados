from datetime import date
from dados import dados, lista_dicionarios
from utils import idade

def cadastro():
    print(f"""
    ░█████╗░░█████╗░██████╗░░█████╗░░██████╗████████╗██████╗░░█████╗░
    ██╔══██╗██╔══██╗██╔══██╗██╔══██╗██╔════╝╚══██╔══╝██╔══██╗██╔══██╗
    ██║░░╚═╝███████║██║░░██║███████║╚█████╗░░░░██║░░░██████╔╝██║░░██║
    ██║░░██╗██╔══██║██║░░██║██╔══██║░╚═══██╗░░░██║░░░██╔══██╗██║░░██║
    ╚█████╔╝██║░░██║██████╔╝██║░░██║██████╔╝░░░██║░░░██║░░██║╚█████╔╝
    ░╚════╝░╚═╝░░╚═╝╚═════╝░╚═╝░░╚═╝╚═════╝░░░░╚═╝░░░╚═╝░░╚═╝░╚════╝░
        """)
    while True:
        dados.clear()

        dados["Nome"] = input("\nNome: ").strip().title()
        dados["Sobrenome"] = input("Sobrenome: ").strip().title()

        while True:
            try:
                dia, mes, ano = map(int, input("Data [dd/mm/aaaa]: ").split("/"))
                data_nascimento = date(ano, mes, dia)
                dados["Idade"] = idade(data_nascimento)
                break
            except ValueError:
                print("\033[31mData inválida! Use o formato [dd/mm/aaaa].\033[0m")

        while True:
            sexo = input("Sexo [M/F]: ").strip().upper()[0]
            if sexo == "M":
                dados["Sexo"] = "Masculino"
                break
            elif sexo == "F":
                dados["Sexo"] = "Feminino"
                break
            else:
                print('\033[31mResposta inválida! Digite "M" para Masculino ou "F" para Feminino.\033[0m')

        lista_dicionarios.append(dados.copy())
        
        while True:
            continuar = input("Deseja continuar [S/N]? ").upper()
            if continuar == "S" or continuar == "N":
                break
            else:
                print(f'\033[31mResposta inválida! Digite "N" para encerrar o cadastro e "S" para continuá-lo.\033[0m')


        if continuar == "N":
            break
