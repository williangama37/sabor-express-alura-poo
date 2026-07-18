class Restaurante:
    restaurantes = []

    def __init__(self, nome, categoria):
        pass
        self.nome = nome
        self.categoria = categoria
        self.ativo = False
        Restaurante.restaurantes.append(self)
    
    def __str__(self):
        return f'{self.nome} | {self.categoria}'
    
    def listar_restaurantes():
        for restaurante in Restaurante.restaurantes:
            print(f'{restaurante.nome} | {restaurante.categoria} | {'restaurante ativo' if restaurante.ativo else 'restaurante inativo'}')

restaurante_praca = Restaurante('Matriz', 'Brasileira')
restaurante_pizza = Restaurante('Kimassa', 'Italiana')

Restaurante.listar_restaurantes()
#print(vars(restaurante_pizza))
#print(dir(restaurante_pizza))
