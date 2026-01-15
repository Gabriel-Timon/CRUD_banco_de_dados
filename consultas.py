from dados import (
    lista_dicionarios,
    lista_homens,
    lista_maiores_18,
    lista_pesquisa,
    lista_idades,
    lista_mulheres
)
from utils import limpar


def nome_pessoas():
    limpar()
    print("""
▒█▄░▒█ █▀▀█ █▀▄▀█ █▀▀ █▀▀ 　 ▒█▀▀█ █▀▀█ █▀▄▀█ █▀▀█ █░░ █▀▀ ▀▀█▀▀ █▀▀█ █▀▀ 
▒█▒█▒█ █░░█ █░▀░█ █▀▀ ▀▀█ 　 ▒█░░░ █░░█ █░▀░█ █░░█ █░░ █▀▀ ░░█░░ █░░█ ▀▀█ 
▒█░░▀█ ▀▀▀▀ ▀░░░▀ ▀▀▀ ▀▀▀ 　 ▒█▄▄█ ▀▀▀▀ ▀░░░▀ █▀▀▀ ▀▀▀ ▀▀▀ ░░▀░░ ▀▀▀▀ ▀▀▀
          """)
    for pessoa in lista_dicionarios:
        print(f'{pessoa["Nome"]} {pessoa["Sobrenome"]}')

    input('\n\033[32mPressione "Enter" para continuar\033[0m')



def maiores_18():
    limpar()
    print("""
▒█▀▄▀█ █▀▀█ ░▀░ █▀▀█ █▀▀█ █▀▀ █▀▀ 　 █▀▀▄ █▀▀ 　 ▄█░ ▄▀▀▄ 
▒█▒█▒█ █▄▄█ ▀█▀ █░░█ █▄▄▀ █▀▀ ▀▀█ 　 █░░█ █▀▀ 　 ░█░ ▄▀▀▄ 
▒█░░▒█ ▀░░▀ ▀▀▀ ▀▀▀▀ ▀░▀▀ ▀▀▀ ▀▀▀ 　 ▀▀▀░ ▀▀▀ 　 ▄█▄ ▀▄▄▀
          """)
    
    for pessoa in lista_dicionarios:
        if pessoa["Idade"] > 18:
            lista_maiores_18.append(pessoa)
    
    for maior_idade in lista_maiores_18:
        for k, v in maior_idade.items():
            print(f"{k}: {v}")
        print()

    lista_maiores_18.clear()

    input('\n\033[32mPressione a tecla "Enter" para continuar\033[0m')

    

def homens():
    limpar()
    print("""
▀▀█▀▀ █▀▀█ █▀▀▄ █▀▀█ █▀▀ 　 █▀▀█ █▀▀ 　 ▒█░▒█ █▀▀█ █▀▄▀█ █▀▀ █▀▀▄ █▀▀ 
░▒█░░ █░░█ █░░█ █░░█ ▀▀█ 　 █░░█ ▀▀█ 　 ▒█▀▀█ █░░█ █░▀░█ █▀▀ █░░█ ▀▀█ 
░▒█░░ ▀▀▀▀ ▀▀▀░ ▀▀▀▀ ▀▀▀ 　 ▀▀▀▀ ▀▀▀ 　 ▒█░▒█ ▀▀▀▀ ▀░░░▀ ▀▀▀ ▀░░▀ ▀▀▀
          """)
    
    for pessoa in lista_dicionarios:
        if pessoa["Sexo"] == "Masculino":
            lista_homens.append(pessoa)
        
    for homem in lista_homens:
        for k, v in homem.items():
            print(f"{k}: {v}")
        print()

    lista_homens.clear()

    input('\n\033[32mPressione a tecla "Enter" para continuar\033[0m')


def mulheres():
    limpar()
    print("""
▀▀█▀▀ █▀▀█ █▀▀▄ █▀▀█ █▀▀ 　 █▀▀█ █▀▀ 　 ▒█▀▄▀█ █░░█ █░░ █░░█ █▀▀ █▀▀█ █▀▀ █▀▀ 
░▒█░░ █░░█ █░░█ █▄▄█ ▀▀█ 　 █▄▄█ ▀▀█ 　 ▒█▒█▒█ █░░█ █░░ █▀▀█ █▀▀ █▄▄▀ █▀▀ ▀▀█ 
░▒█░░ ▀▀▀▀ ▀▀▀░ ▀░░▀ ▀▀▀ 　 ▀░░▀ ▀▀▀ 　 ▒█░░▒█ ░▀▀▀ ▀▀▀ ▀░░▀ ▀▀▀ ▀░▀▀ ▀▀▀ ▀▀▀
          """)
    
    for pessoa in lista_dicionarios:
        if pessoa["Sexo"] == "Feminino":
            lista_mulheres.append(pessoa)
        
    for mulher in lista_mulheres:
        for k, v in mulher.items():
            print(f"{k}: {v}")
        print()

    lista_mulheres.clear()

    input('\n\033[32mPressione a tecla "Enter" para continuar\033[0m')
    


# def menu_cadastro():
#     print("""
# 1. Editar cadastro
# 2. Excluir cadastro
# 0. Voltar para o menu principal
# """)
    
#     opcao_editar_cadstro = int(input("Escolha um opção para fazer uma ação: "))

    
        
def pesquisar_nome():
    limpar()
    print("""
▒█▀▀█ █▀▀█ █▀▀▄ █▀▀ █░░█ █░░ ▀▀█▀▀ █▀▀█ 　 █▀▀▄ █▀▀ 　 ▒█▄░▒█ █▀▀█ █▀▄▀█ █▀▀ 
▒█░░░ █░░█ █░░█ ▀▀█ █░░█ █░░ ░░█░░ █▄▄█ 　 █░░█ █▀▀ 　 ▒█▒█▒█ █░░█ █░▀░█ █▀▀ 
▒█▄▄█ ▀▀▀▀ ▀░░▀ ▀▀▀ ░▀▀▀ ▀▀▀ ░░▀░░ ▀░░▀ 　 ▀▀▀░ ▀▀▀ 　 ▒█░░▀█ ▀▀▀▀ ▀░░░▀ ▀▀▀
          """)
    pesquisa = input("Digite o nome completo de quem deseja consultar os dados: ").strip().title()
    for pessoa in lista_dicionarios:
        nome_pesquisado = f"{pessoa["Nome"]} {pessoa["Sobrenome"]}"
        if pesquisa == nome_pesquisado:
            lista_pesquisa.append(pessoa)
    print()
    for nome in lista_pesquisa:
        for k,v in nome.items():
            print(f"{k}: {v}")
        
    # lista_pesquisa.clear()
    # input('\n\033[32mPressione a tecla "Enter" para continuar\033[0m')
    # menu_principal()


def estatiscas_gerais():
    limpar()
    print("""
▒█▀▀▀ █▀▀ ▀▀█▀▀ █▀▀█ ▀▀█▀▀ ░▀░ █▀▀ ▀▀█▀▀ ░▀░ █▀▀ █▀▀█ █▀▀ 　 ▒█▀▀█ █▀▀ █▀▀█ █▀▀█ ░▀░ █▀▀ 
▒█▀▀▀ ▀▀█ ░░█░░ █▄▄█ ░░█░░ ▀█▀ ▀▀█ ░░█░░ ▀█▀ █░░ █▄▄█ ▀▀█ 　 ▒█░▄▄ █▀▀ █▄▄▀ █▄▄█ ▀█▀ ▀▀█ 
▒█▄▄▄ ▀▀▀ ░░▀░░ ▀░░▀ ░░▀░░ ▀▀▀ ▀▀▀ ░░▀░░ ▀▀▀ ▀▀▀ ▀░░▀ ▀▀▀ 　 ▒█▄▄█ ▀▀▀ ▀░▀▀ ▀░░▀ ▀▀▀ ▀▀▀
          """)
    print(f"Quantidade de pessoas: {len(lista_dicionarios)} pessoas.")

    for pessoa in lista_dicionarios:
        lista_idades.append(pessoa["Idade"])

        if pessoa["Sexo"] == "Feminino":
            lista_mulheres.append(pessoa)
        
        if pessoa["Sexo"] == "Masculino":
            lista_homens.append(pessoa)
        
        if pessoa["Idade"] == min(lista_idades):
            mais_novo = pessoa
            exibir_mais_novo = f"""
Nome completo: {pessoa["Nome"]} {pessoa["Sobrenome"]}
Idade: {pessoa["Idade"]}
Sexo: {pessoa["Sexo"]}
"""
        
        if pessoa["Idade"] == max(lista_idades):
            mais_velho = pessoa
            exibir_mais_velho = f"""
Nome completo: {pessoa["Nome"]} {pessoa["Sobrenome"]}
Idade: {pessoa["Idade"]}
Sexo: {pessoa["Sexo"]}
"""
    
    media = sum(lista_idades) / len(lista_idades)

    print(f"Média de idade: {media:.2f} anos.")
    print(f"Quantidade de mulheres: {len(lista_mulheres)} mulheres.")
    print(f"Quantidade de homens: {len(lista_homens)} homens.")
    print(f"\nPessoa mais nova: {exibir_mais_novo}")
    print(f"\nPessoa mais velha: {exibir_mais_velho}")

    lista_mulheres.clear()
    lista_homens.clear()

    input('\n\033[32mPressione a tecla "Enter" para continuar.\033[0m')
