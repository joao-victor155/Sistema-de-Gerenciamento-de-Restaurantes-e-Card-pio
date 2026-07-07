import os
from modelos.restaurante import Restaurante
from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import Itemcardapio
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida


def menu():
        
        print('''       
╭━━━┳━━━┳━╮╱╭┳━━━┳━━━╮
┃╭━╮┃╭━━┫┃╰╮┃┃╭━╮┃╭━╮┃
┃╰━━┫╰━━┫╭╮╰╯┃┃╱┃┃┃╱╰╯
╰━━╮┃╭━━┫┃╰╮┃┃╰━╯┃┃╱╭╮
┃╰━╯┃╰━━┫┃╱┃┃┃╭━╮┃╰━╯┃
╰━━━┻━━━┻╯╱╰━┻╯╱╰┻━━━╯''')
        print('1. Cadastrar restaurante')
        print('2. Listar restaurante')
        print('3. Alternar estado restaurante')
        print('4. Adicionar avaliação' )
        print('5. Adicionar item ao cardápio')
        print('6. Exibir cardápio')
        print('7. Sair do menu')

while True:
    os.system('cls')
    menu() 
    
    opcao = input('Escolha uma opção: ')

    if opcao == '1': Restaurante.cadastrar_novo_restaurante()
    elif opcao == '2': Restaurante.listar_restaurantes()
    elif opcao == '7': print('Saindo...'); break
    
    elif opcao in ['3', '4', '5', '6']:
        nome_busca = input('Digite o nome do restaurante: ').upper()
        
        for restaurante in Restaurante.restaurantes:
            if restaurante.nome.upper() == nome_busca:
                if opcao == '3': restaurante.alterar_status()
                elif opcao == '4': restaurante.receber_avaliacao()
                elif opcao == '5': restaurante.adicionar_item_pelo_menu()
                elif opcao == '6': restaurante.exibir_no_cardapio()
                break
        else:
            print('Restaurante não encontrado.')
            
    input('Pressione Enter para voltar ao menu...')