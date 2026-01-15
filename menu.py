from utils import (
    limpar, 
    sair, 
    idade, 
    exportar_xlsx, 
    exportar_JSON
)
from dados import (
    lista_pesquisa, 
    lista_dicionarios, 
    lista_idades
)
from consultas import (
    nome_pessoas,
    maiores_18,
    homens,
    pesquisar_nome,
    estatiscas_gerais,
    mulheres
)
from cadastro import cadastro
from datetime import date



def menu_cadastro():
    print("""
1. Editar cadastro
2. Excluir cadastro
0. Voltar para o menu principal
""")
    
    opcao_editar_cadstro = int(input("Escolha um opção para fazer uma ação: "))

    match opcao_editar_cadstro:
        case 1: editar_cadastro()
        case 2: excluir_cadastro()
        case 0: 
            lista_pesquisa.clear()
            menu_principal()


def editar_cadastro():
    limpar()
    pessoa = lista_pesquisa[0]

    print("Cadastro atual:\n")
    for k, v in pessoa.items():
        print(f"{k}: {v}")

    print(f"""
O que deseja editar?

1. Nome
2. Sobrenome
3. Data de nascimento
4. Sexo
0. Voltar
""")

    escolha = int(input("Escolha: "))

    match escolha:
        case 1: 
            pessoa["Nome"] = input("Novo nome: ").strip().title()
            print(f"\nNome alterado com sucesso.")
            input('\033[32mPressione a tecla "Enter" para continuar\033[0m')
            lista_pesquisa.clear()
            menu_principal()
        case 2: 
            pessoa["Sobrenome"] = input("Novo sobrenome: ").strip().title()
            print(f"\nSobrenome alterado com sucesso.")
            input('\033[32mPressione a tecla "Enter" para continuar\033[0m')
            lista_pesquisa.clear()
            menu_principal()

        case 3: 
            while True:
                try:
                    dia, mes, ano = map(int, input("Data [dd/mm/aaaa]: ").split("/"))
                    data_nascimento = date(ano, mes, dia)
                    pessoa["Idade"] = idade(data_nascimento)
                    break
                except ValueError:
                    print('\033[31mData de nascimento inválida! Use o formato dd/mm/aaaa\033[0m\n')
            print(f"\nData de nascimento alterada com sucesso.")
            input('\033[32mPressione a tecla "Enter" para continuar\033[0m')
            lista_pesquisa.clear()
            menu_principal()
        case 4: 
            while True:
                sexo = input("Sexo [M/F]: ").strip().upper()[0]
                if sexo == "M":
                    pessoa["Sexo"] = "Masculino"
                    break
                elif sexo == "F":
                    pessoa["Sexo"] = "Feminino"
                    break
            print(f"\nSexo alterado com sucesso.")
            input('\033[32mPressione a tecla "Enter" para continuar\033[0m')
            lista_pesquisa.clear()
            menu_principal()
        case 0:
            lista_pesquisa.clear()
            limpar()
            print("Cadastro atual:\n")
            for k,v in pessoa.items():
                print(f"{k}: {v}")
            menu_cadastro()


def excluir_cadastro():
    limpar()
    pessoa = lista_pesquisa[0]

    print("Cadastro atual:\n")
    for k, v in pessoa.items():
        print(f"{k}: {v}")

    while True:
        pergunta_excluir = input("\nConfirmar exclusão [S/N]? ").strip().upper()
        if pergunta_excluir == "S" or pergunta_excluir == "N":
            break
        else:
            print('\033[31mResposta inválida! Digite "N" para cancelar ou "S" para continuar.\033[0m')
        
    if pergunta_excluir == "N":
        limpar()
        print("Cadastro atual:\n")
        for k, v in pessoa.items():
            print(f"{k}: {v}")
        menu_cadastro()
    else:
        lista_dicionarios.remove(pessoa)
        for idade in lista_idades:
            if idade == pessoa["Idade"]:
                lista_idades.remove(idade)
        print("\nCadastro excluído com sucesso!")
        input('\033[32mPressione a tecla "Enter" para continuar.\033[0m')
        menu_cadastro()


def menu_principal():
    limpar()
    print("""
▒█▀▄▀█ █▀▀ █▀▀▄ █░░█ 　 ▒█▀▀█ █▀▀█ ░▀░ █▀▀▄ █▀▀ ░▀░ █▀▀█ █▀▀█ █░░ 
▒█▒█▒█ █▀▀ █░░█ █░░█ 　 ▒█▄▄█ █▄▄▀ ▀█▀ █░░█ █░░ ▀█▀ █░░█ █▄▄█ █░░ 
▒█░░▒█ ▀▀▀ ▀░░▀ ░▀▀▀ 　 ▒█░░░ ▀░▀▀ ▀▀▀ ▀░░▀ ▀▀▀ ▀▀▀ █▀▀▀ ▀░░▀ ▀▀▀

1. Menu de filtros
2. Edição de cadastro
3. Exibir estatísticas gerais
4. Novo cadastro
5. Opções de exportações
0. Sair             
          """)

    opcao = int(input("Escolha: "))

    match opcao:
        case 1: menu_filtros()
        case 2: 
            pesquisar_nome()
            if len(lista_pesquisa) == 0:
                print(f"\n\033[31mO nome digitado não tem cadastro\033[0m\n")
                input('\033[32mPressione a tecla "Enter" para voltar ao menu principal\033[0m')
                menu_principal()
            else:
                menu_cadastro()
        case 3:
            estatiscas_gerais()
            menu_principal()
        case 4:
            limpar()
            cadastro()
            menu_principal()
        case 5:
            menu_exportacoes()
            menu_principal()
        case 0: sair()


def menu_filtros():
    limpar()
    print("""
▒█▀▄▀█ █▀▀ █▀▀▄ █░░█ 　 █▀▀▄ █▀▀ 　 ▒█▀▀▀ ░▀░ █░░ ▀▀█▀▀ █▀▀█ █▀▀█ █▀▀ 
▒█▒█▒█ █▀▀ █░░█ █░░█ 　 █░░█ █▀▀ 　 ▒█▀▀▀ ▀█▀ █░░ ░░█░░ █▄▄▀ █░░█ ▀▀█ 
▒█░░▒█ ▀▀▀ ▀░░▀ ░▀▀▀ 　 ▀▀▀░ ▀▀▀ 　 ▒█░░░ ▀▀▀ ▀▀▀ ░░▀░░ ▀░▀▀ ▀▀▀▀ ▀▀▀
          """)

    print("""
1. Exibir nome completo de todas as pessoas cadastradas
2. Exibir pessoas maiores de 18 anos
3. Exibir todos os homens
4. Exibir todas as mulheres
0. Voltar ao menu principal
""")
    
    escolha = int(input("Escolha: "))

    match escolha:
        case 1:
            nome_pessoas()
            menu_filtros()
        case 2: 
            maiores_18()
            menu_filtros()
        case 3: 
            homens()
            menu_filtros()
        case 4:
            mulheres()
            menu_filtros()
        case 0:
            menu_principal()
        

def menu_exportacoes():
    limpar()
    print("""
▒█▀▄▀█ █▀▀ █▀▀▄ █░░█ 　 █▀▀▄ █▀▀ 　 ▒█▀▀▀ █░█ █▀▀█ █▀▀█ █▀▀█ ▀▀█▀▀ █▀▀█ █▀▀ █▀▀█ █▀▀ █▀▀ 
▒█▒█▒█ █▀▀ █░░█ █░░█ 　 █░░█ █▀▀ 　 ▒█▀▀▀ ▄▀▄ █░░█ █░░█ █▄▄▀ ░░█░░ █▄▄█ █░░ █░░█ █▀▀ ▀▀█ 
▒█░░▒█ ▀▀▀ ▀░░▀ ░▀▀▀ 　 ▀▀▀░ ▀▀▀ 　 ▒█▄▄▄ ▀░▀ █▀▀▀ ▀▀▀▀ ▀░▀▀ ░░▀░░ ▀░░▀ ▀▀▀ ▀▀▀▀ ▀▀▀ ▀▀▀
          """)
    
    print("""
1. Exportar todos os cadastros para xlsx
2. Exportar todos os cadastros para JSON
0. Voltar para o menu principal
""")
    
    opcao = int(input("Escolha: "))

    match opcao:
        case 1:
            nome_arquivo_xlsx = input("Nome do arquivo: ")
            exportar_xlsx(lista_dicionarios, f"{nome_arquivo_xlsx}.xlsx")
            menu_principal()
        case 2:
            nome_arquivo_JSON = input("Nome do arquivo: ")
            exportar_JSON(lista_dicionarios, f"{nome_arquivo_JSON}.json")
            menu_principal()
        case 0:
            menu_principal()
    