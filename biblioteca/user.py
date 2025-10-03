from biblioteca.exceptions import MaxBooksReachedError

class User:
    def __init__(self, nome):
        self.nome = nome
        self.livros_emprestados = []

    def emprestar_livro(self, livro):
        if len(self.livros_emprestados) >= 3:
            raise MaxBooksReachedError("Usuário já possui 3 livros")
        self.livros_emprestados.append(livro)

    def devolver_livro(self, livro):
        if livro in self.livros_emprestados:
            self.livros_emprestados.remove(livro)
