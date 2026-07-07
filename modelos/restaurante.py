from modelos.avaliacao import Avaliacao
from modelos.cardapio.item_cardapio import Itemcardapio
from modelos.cardapio.prato import Prato
from modelos.cardapio.bebida import Bebida

class Restaurante:

    restaurantes = []

    def __init__(self, nome, categoria):
        
        self.nome = nome 
        self.categoria = categoria 
        self.cardapio = []
        self.avaliacao = []
        self._ativo = False 
        Restaurante.restaurantes.append(self)

    def __str__(self):
        return f' {self.nome} / {self.categoria}'
    
    @classmethod
    def cadastrar_novo_restaurante(cls):
        print('\n--- Cadastrar Novo Restaurante ---')
        nome = input('Nome do restaurante: ')
        categoria = input('Categoria: ')
        cls(nome, categoria)
        print(f'O restaurante {nome} foi cadastrado com sucesso!')

    @classmethod
    def listar_restaurantes(cls):
            if not cls.restaurantes:
                print('Nenhum restaurante cadastrado até o momento')
                return
                
            print(f"{'Nome do Restaurante'.ljust(25)} | {'Categoria'.ljust(25)} | {'Avaliações'.ljust(25)} | {'Estado'.ljust(25)}")
            for restaurante in cls.restaurantes:
                media = str(restaurante.media_avaliacoes())
                print(f"{restaurante.nome.ljust(25)} | {restaurante.categoria.ljust(25)} | {media.ljust(25)} | {restaurante.ativo.ljust(25)}  ")
              
    def receber_avaliacao(self):
         print(f'Avaliando o restaurante: {self.nome}')
         nome = input('Digite seu nome: ')
         nota = float(input('Digite a nota(de 1 a 5): '))
         if 0 < nota <= 5:
              avaliacao = Avaliacao(nome, nota)            
              self.avaliacao.append(avaliacao)
         else:
             print('Nota inválida, tente novamente (1 a 5)')                
  
    def adicionar_prato(self, item):
        if isinstance(item, Itemcardapio):
             self.cardapio.append(item)

    def adicionar_item_pelo_menu(self):
        print(f'--- Adicionando Item ao Cardápio de: {self.nome} ---')
        tipo = input('Deseja adicionar Prato ou Bebida? (P/B): ').upper()
        nome = input('Nome do item: ')
        preco = float(input('Preço: R$ '))

        if tipo == 'Prato' or 'P' or 'prato' or 'p':
            descricao = input('Descrição do prato: ')
            novo_item = Prato(nome, preco, descricao)
        elif tipo == 'Bebida' or 'B' or 'bebida' or 'b':
            tamanho = input('Tamanho da bebida: ')
            novo_item = Bebida(nome, preco, tamanho)
        else:
            print('Tipo inválido!')
            return

        self.adicionar_prato(novo_item)
        print(f'"{nome}" adicionado com sucesso!')         

    def exibir_no_cardapio(self):
         print(f'---Cardápio do Restaurante--- {self.nome}') 
         if not self.cardapio:
              print('O cardápio está vazio')
              return

         for item in self.cardapio:
             if type(item) == Prato:
                print(f'{item.nome}, {item.preco}, {item.descricao}') 

             elif type(item) == Bebida:
                  print(f'{item.nome}, {item.preco}, {item.tamanho}')    

        
                   

    @property
    def ativo(self):
        return 'Ativo' if self._ativo else 'Inativo'
    
    def alterar_status(self):
        print(f'Alterando status do restaurante: {self.nome}')
        print('[1] Ativar')
        print('[2] Desativar')
        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            self._ativo = True
            print(f'O restaurante {self.nome} mudou de status para: {self.ativo}')

        elif opcao == '2':
            self._ativo = False
            print(f'O restaurante {self.nome} mudou de status para: {self.ativo}')

        else: 
            print('Opção inválida! O status não foi alterado')    
             

    def media_avaliacoes(self):
        soma = 0
        for avaliacao in self.avaliacao:
            soma += avaliacao.nota
        try:
            media = soma / len (self.avaliacao)
            return round(media, 1)
        except ZeroDivisionError:
             return '-'  
            

