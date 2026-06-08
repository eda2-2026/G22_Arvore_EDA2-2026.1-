from avl.node import Node


class AVLTree:

    def height(self, node):
        if node is None:
            return 0
        return node.height

    def balance(self, node):
        if node is None:
            return 0
        return self.height(node.left) - self.height(node.right)

    def update_height(self, node):
        node.height = (
            1 +
            max(
                self.height(node.left),
                self.height(node.right)
            )
        )

    def rotate_right(self, y):

        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        self.update_height(y)
        self.update_height(x)

        return x

    def rotate_left(self, x):

        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        self.update_height(x)
        self.update_height(y)

        return y

    def insert(self, root, livro):

        if root is None:
            return Node(livro)

        if livro.isbn < root.livro.isbn:
            root.left = self.insert(root.left, livro)

        elif livro.isbn > root.livro.isbn:
            root.right = self.insert(root.right, livro)

        else:
            raise ValueError("ISBN já cadastrado")

        self.update_height(root)

        balance = self.balance(root)

        # LL
        if balance > 1 and livro.isbn < root.left.livro.isbn:
            return self.rotate_right(root)

        # RR
        if balance < -1 and livro.isbn > root.right.livro.isbn:
            return self.rotate_left(root)

        # LR
        if balance > 1 and livro.isbn > root.left.livro.isbn:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)

        # RL
        if balance < -1 and livro.isbn < root.right.livro.isbn:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)

        return root

    def search(self, root, isbn):

        if root is None:
            return None

        if isbn == root.livro.isbn:
            return root

        if isbn < root.livro.isbn:
            return self.search(root.left, isbn)

        return self.search(root.right, isbn)

    def min_node(self, node):

        current = node

        while current.left:
            current = current.left

        return current

    def remove(self, root, isbn):

        if root is None:
            return root

        if isbn < root.livro.isbn:
            root.left = self.remove(root.left, isbn)

        elif isbn > root.livro.isbn:
            root.right = self.remove(root.right, isbn)

        else:

            if root.left is None:
                return root.right

            if root.right is None:
                return root.left

            temp = self.min_node(root.right)

            root.livro = temp.livro

            root.right = self.remove(
                root.right,
                temp.livro.isbn
            )

        self.update_height(root)

        balance = self.balance(root)

        # LL
        if balance > 1 and self.balance(root.left) >= 0:
            return self.rotate_right(root)

        # LR
        if balance > 1 and self.balance(root.left) < 0:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)

        # RR
        if balance < -1 and self.balance(root.right) <= 0:
            return self.rotate_left(root)

        # RL
        if balance < -1 and self.balance(root.right) > 0:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)

        return root

    def inorder(self, root):

        if root:

            self.inorder(root.left)

            print(root.livro)

            self.inorder(root.right)