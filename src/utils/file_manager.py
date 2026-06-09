import os


class FileManager:

    @staticmethod
    def salvar_livros(root, arquivo):

        livros = []

        def percorrer(node):

            if node:

                percorrer(node.left)

                livros.append(
                    f"{node.livro.isbn};"
                    f"{node.livro.titulo};"
                    f"{node.livro.autor};"
                    f"{node.livro.quantidade}"
                )

                percorrer(node.right)

        percorrer(root)

        with open(arquivo, "w", encoding="utf-8") as f:

            for linha in livros:
                f.write(linha + "\n")