# Biblioteca AVL

**Número da Lista:** 22  
**Disciplina:** Estruturas de Dados II

## Alunos

| Matrícula | Aluno |
|-----------|--------|
| 211061903 | Isaque Santos |
| 200023985 | Maria Eduarda dos Santos Marques |

## Sobre

Sistema desenvolvido em **Python** para gerenciamento de uma biblioteca utilizando uma **Árvore AVL** como estrutura de dados principal.

O projeto permite realizar operações de cadastro, busca, remoção e listagem de livros de forma eficiente, mantendo os registros organizados pelo ISBN. A utilização da Árvore AVL garante que a estrutura permaneça balanceada automaticamente após inserções e remoções, proporcionando desempenho estável mesmo com o crescimento do catálogo.

A principal motivação para a escolha da AVL foi sua capacidade de garantir complexidade **O(log n)** para operações de busca, inserção e remoção no pior caso.

---

## Screenshots

Tela inicial do programa

![Tela inicial](assets/menu.png)

Tela Cadastro de livro

![mtf](assets/cadastro.png)

Tela Listagem dos livros

![hash](assets/listagem.png)


### Vídeo do trabalho


[Clique aqui para assistir à demonstração](https://youtu.be/XfP0mwSS2wQ)


---

## Instalação

### Pré-requisitos

- Python 3.x
- Terminal ou Prompt de Comando

### Execução

Na raiz do projeto:

```bash
python -m src.utils.main
```

Ou:

```bash
cd src
python -m utils.main
```

---


## Funcionalidades

- Cadastro de livros
- Busca de livros por ISBN
- Remoção de livros
- Listagem de livros em ordem crescente de ISBN
- Controle de empréstimos
- Controle de devoluções
- Persistência de dados em arquivo
- Interface de linha de comando (CLI)

---

## Algoritmo Utilizado

### Árvore AVL

A Árvore AVL é uma árvore binária de busca auto-balanceada que mantém sua altura próxima do ideal através de rotações automáticas.

#### Complexidade

| Operação | Complexidade |
|-----------|--------------|
| Busca | O(log n) |
| Inserção | O(log n) |
| Remoção | O(log n) |
| Listagem Ordenada | O(n) |

---

## Modelo de Dados

Cada livro possui os seguintes atributos:

| Campo | Descrição |
|---------|------------|
| ISBN | Identificador único do livro |
| Título | Nome da obra |
| Autor | Autor do livro |
| Quantidade | Número de exemplares disponíveis |

---

