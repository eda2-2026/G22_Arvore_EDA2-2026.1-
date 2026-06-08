class Livro:
    def __init__(self, isbn, titulo, autor, quantidade):
        self.isbn = int(isbn)
        self.titulo = titulo
        self.autor = autor
        self.quantidade = int(quantidade)

    def __str__(self):
        return (
            f"ISBN: {self.isbn} | "
            f"Título: {self.titulo} | "
            f"Autor: {self.autor} | "
            f"Qtd: {self.quantidade}"
        )