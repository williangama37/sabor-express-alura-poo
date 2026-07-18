class Avaliacao:
    """Registra uma avaliação para o restaurante.

        Args:
            cliente (str): O nome do cliente que fez a avaliação.
            nota (float): A nota atribuída ao restaurante (entre 1 e 5).
    """
    def __init__(self, cliente, nota):
        self._cliente = cliente
        self._nota = nota