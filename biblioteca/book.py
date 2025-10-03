class Book:
    def __init__(self, titulo, autor, quantidade):
        if quantidade < 0:
            raise ValueError("Quantidade não pode ser negativa")
        self.titulo = titulo
        self.autor = autor
        self.quantidade = quantidade

    def aumentar_estoque(self, amount=1):
        self.quantidade += amount

    def reduzir_estoque(self, amount=1):
        if self.quantidade < amount:
            raise ValueError("Quantidade não disponível em estoque")
        self.quantidade -= amount
