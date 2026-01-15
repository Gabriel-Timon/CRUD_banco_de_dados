from os import system, path
from datetime import date
from openpyxl import Workbook
import json


def limpar():
    system("cls")

def idade(data_nascimeto):
    hoje = date.today()
    idade = hoje.year - data_nascimeto.year

    if (hoje.month, hoje.day) < (data_nascimeto.month, data_nascimeto.day):
        idade -= 1

    return idade


def exportar_xlsx(lista, nome_arquivo="cadastros.xlsx"):
    limpar()
    print("""
▒█▀▀▀█ █▀▀█ █░░ ▀█░█▀ █▀▀█ █▀▀█ 　 █▀▀ █▀▄▀█ 　 ▀▄▒▄▀ ▒█░░░ ▒█▀▀▀█ ▀▄▒▄▀ 
░▀▀▀▄▄ █▄▄█ █░░ ░█▄█░ █▄▄█ █▄▄▀ 　 █▀▀ █░▀░█ 　 ░▒█░░ ▒█░░░ ░▀▀▀▄▄ ░▒█░░ 
▒█▄▄▄█ ▀░░▀ ▀▀▀ ░░▀░░ ▀░░▀ ▀░▀▀ 　 ▀▀▀ ▀░░░▀ 　 ▄▀▒▀▄ ▒█▄▄█ ▒█▄▄▄█ ▄▀▒▀▄
          """)
    
    while True:
        confirmar = input("Confirmar exportação [S/N]? ").strip().upper()[0]
        if confirmar == "S" or confirmar == "N":
            break
        else:
            print('\033[31mResposta inválida! Digite "S" para confirmar ou "N" para cancelar.\033[0m')
        
    if confirmar == "S":
        documentos = path.join(path.expanduser("~"), "Documents")
        caminho = path.join(documentos, nome_arquivo)

        wb = Workbook()
        ws = wb.active
        ws.title = "Cadastros"

        if not lista:
            wb.save(caminho)
            return
        
        chaves = list(lista[0].keys())
        for d in lista[1:]:
            for k in d.keys():
                if k not in chaves:
                    chaves.append(k)
        
        ws.append(chaves)

        for d in lista:
            ws.append([d.get(k,"") for k in chaves])
        
        wb.save(caminho)

        print("\nExportação feita com sucesso.")
        input('\033[32mPressione a tecla "Enter" para continuar.\033[0m')
    else:
        print("Operação cancelada.")
        input('\033[32mPressione a tecla "Enter" para voltar ao menu principal\033[0m')


def exportar_JSON(lista, nome_arquivo="cadastros.json"):
    while True:
        confirmar = input("Confirmar exportação [S/N]? ").strip().upper()[0]

        if confirmar == "S" or confirmar == "N":
            break
        else:
            print('\033[31mResposta inválida! Use "S" para continuar ou "N" para cancelar a operação.\033[0m')

    if confirmar == "S":
        documentos = path.join(path.expanduser("~"), "Documents")
        caminho = path.join(documentos, nome_arquivo)

        with open(caminho, "w", encoding="utf-8") as f:
            json.dump(lista, f, ensure_ascii=False, indent=2)
        
        print("\nExportação feita com sucesso.")
        input('\033[32mPressione a tecla "Enter" para continuar.\033[0m')
    
    else:
        print("Operação cancelada.")
        input('\033[32mPressione a tecla "Enter" para voltar ao menu principal\033[0m')
    



def sair():
    limpar()
    print("""
░█████╗░██████╗░██████╗░██╗░██████╗░░█████╗░██████╗░░█████╗░██╗
██╔══██╗██╔══██╗██╔══██╗██║██╔════╝░██╔══██╗██╔══██╗██╔══██╗██║
██║░░██║██████╦╝██████╔╝██║██║░░██╗░███████║██║░░██║██║░░██║██║
██║░░██║██╔══██╗██╔══██╗██║██║░░╚██╗██╔══██║██║░░██║██║░░██║╚═╝
╚█████╔╝██████╦╝██║░░██║██║╚██████╔╝██║░░██║██████╔╝╚█████╔╝██╗
░╚════╝░╚═════╝░╚═╝░░╚═╝╚═╝░╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝
            """)
