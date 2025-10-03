class LibraryError(Exception):
    """Erro genérico da biblioteca"""
    pass

class OutOfStockError(LibraryError):
    """Erro quando não há estoque disponível"""
    pass

class MaxBooksReachedError(LibraryError):
    """Erro quando o usuário já possui 3 livros emprestados"""
    pass
