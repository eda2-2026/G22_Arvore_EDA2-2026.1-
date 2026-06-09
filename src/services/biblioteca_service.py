from avl.avl_tree import AVLTree
from models.livro import Livro


class BibliotecaService:

    def __init__(self):

        self.tree = AVLTree()
        self.root = None

    def cadastrar_livro(
        self,
        isbn,
        titulo,
        autor,
        quantidade
    ):

        livro = Livro(
            isbn,
            titulo,
            autor,
            quantidade
        )

        self.root = self.tree.insert(
            self.root,
            livro
        )

    def buscar_livro(self, isbn):

        return self.tree.search(
            self.root,
            int(isbn)
        )

    def remover_livro(self, isbn):

        self.root = self.tree.remove(
            self.root,
            int(isbn)
        )

    def listar_livros(self):

        self.tree.inorder(self.root)

    def emprestar(self, isbn):

        node = self.buscar_livro(isbn)

        if node is None:
            raise Exception("Livro não encontrado")

        if node.livro.quantidade <= 0:
            raise Exception("Sem exemplares")

        node.livro.quantidade -= 1

    def devolver(self, isbn):

        node = self.buscar_livro(isbn)

        if node:
            node.livro.quantidade += 1