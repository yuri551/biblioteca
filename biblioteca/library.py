from biblioteca.exceptions import OutOfStockError, MaxBooksReachedError

class Biblioteca:
    def __init__(self):
        self.livros = {}
        self.usuarios = {}
        self.reservas = {}

    def adicionar_livro(self, livro):
        self.livros[livro.titulo] = livro
        self.reservas[livro.titulo] = []

    def adicionar_usuario(self, usuario):
        self.usuarios[usuario.nome] = usuario

    def emprestar_livro(self, nome_usuario, titulo_livro):
        usuario = self.usuarios[nome_usuario]
        livro = self.livros[titulo_livro]

        if livro.quantidade == 0:
            self.reservas[titulo_livro].append(usuario)
            raise OutOfStockError("Livro sem estoque, usuário adicionado à fila de reserva")

        if len(usuario.livros_emprestados) >= 3:
            raise MaxBooksReachedError("Usuário possui 3 livros")

        livro.reduzir_estoque()
        usuario.emprestar_livro(livro)

    def devolver_livro(self, nome_usuario, titulo_livro):
        usuario = self.usuarios[nome_usuario]
        livro = self.livros[titulo_livro]

        usuario.devolver_livro(livro)

        if self.reservas[titulo_livro]:
            proximo_usuario = self.reservas[titulo_livro].pop(0)
            try:
                proximo_usuario.emprestar_livro(livro)
            except MaxBooksReachedError:
                livro.aumentar_estoque()
            else:
                pass
        else:
            livro.aumentar_estoque()
