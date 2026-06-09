from services.biblioteca_service import BibliotecaService


biblioteca = BibliotecaService()

while True:

    print("\n=== BIBLIOTECA AVL ===")
    print("1 - Cadastrar Livro")
    print("2 - Buscar Livro")
    print("3 - Listar Livros")
    print("4 - Emprestar")
    print("5 - Devolver")
    print("6 - Remover")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":

        isbn = input("ISBN: ")
        titulo = input("Título: ")
        autor = input("Autor: ")
        qtd = input("Quantidade: ")

        biblioteca.cadastrar_livro(
            isbn,
            titulo,
            autor,
            qtd
        )

    elif opcao == "2":

        isbn = int(input("ISBN: "))

        livro = biblioteca.buscar_livro(isbn)

        if livro:
            print(livro.livro)
        else:
            print("Não encontrado")

    elif opcao == "3":

        biblioteca.listar_livros()

    elif opcao == "4":

        isbn = int(input("ISBN: "))
        biblioteca.emprestar(isbn)

    elif opcao == "5":

        isbn = int(input("ISBN: "))
        biblioteca.devolver(isbn)

    elif opcao == "6":

        isbn = int(input("ISBN: "))
        biblioteca.remover_livro(isbn)

    elif opcao == "0":
        break