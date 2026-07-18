from modelos.restaurante import Restaurante

restaurante1 = Restaurante('vAranda do Mar', 'Baiana')
restaurante2 = Restaurante('Caidinhos por Doces', 'Confeitaria')
restaurante3 = Restaurante('macn Cheese', 'FastFood')
restaurante4 = Restaurante('Bode na Brasa', 'Churrascaria')

restaurante2.alternar_status()
restaurante3.alternar_status()

restaurante1.receber_avaliacao('Willian', 3)
restaurante1.receber_avaliacao('Carlos', 4)
restaurante1.receber_avaliacao('Ana', 5)

restaurante2.receber_avaliacao('Willian', 5)
restaurante2.receber_avaliacao('Carlos', 4)
restaurante2.receber_avaliacao('Ana', 5)


def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()