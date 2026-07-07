from modelos.cardapio.item_cardapio import Itemcardapio

class Prato (Itemcardapio):
    def __init__(self, nome, preco, descricao):
        
        super().__init__(nome, preco)
        self.descricao = descricao
       

    def __str__(self):
        return self.nome   
    
