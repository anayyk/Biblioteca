
import tkinter as tk
from tkinter import messagebox


# CLASSE LIVRO
class Livro:
    def __init__(self, titulo, autor, disponibilidade):
        self.titulo = titulo
        self.autor = autor
        self.disponibilidade = disponibilidade


# CLASSE BIBLIOTECA
class Biblioteca:
    def __init__(self):
        self.livros = []

    def cadastrar_livro(self, livro):
        self.livros.append(livro)


# Criando a biblioteca
biblioteca = Biblioteca()


# CRIANDO A JANELA
janela = tk.Tk()

janela.title("Sistema de Biblioteca")
janela.geometry("450x500")


# TÍTULO
tk.Label(
    janela,
    text="Cadastro de Livros",
    font=("Arial", 16, "bold")
).pack(pady=10)


# CAMPO TÍTULO
tk.Label(janela, text="Título:").pack()

campo_titulo = tk.Entry(janela, width=35)
campo_titulo.pack(pady=5)


# CAMPO AUTOR
tk.Label(janela, text="Autor:").pack()

campo_autor = tk.Entry(janela, width=35)
campo_autor.pack(pady=5)


# CAMPO DISPONIBILIDADE
tk.Label(janela, text="Disponibilidade:").pack()

campo_disponibilidade = tk.Entry(janela, width=35)
campo_disponibilidade.pack(pady=5)


# LISTA DE LIVROS
tk.Label(
    janela,
    text="Livros cadastrados:",
    font=("Arial", 11, "bold")
).pack(pady=10)

lista_livros = tk.Listbox(janela, width=55, height=10)
lista_livros.pack(pady=5)


# FUNÇÃO PARA CADASTRAR LIVROS
def cadastrar():

    titulo = campo_titulo.get()
    autor = campo_autor.get()
    disponibilidade = campo_disponibilidade.get()

    # Verificando se os campos estão vazios
    if titulo == "" or autor == "" or disponibilidade == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos!"
        )
        return

    # Criando o objeto livro
    livro = Livro(titulo, autor, disponibilidade)

    # Cadastrando o livro na biblioteca
    biblioteca.cadastrar_livro(livro)

    # Mostrando o livro na lista
    lista_livros.insert(
        tk.END,
        titulo + " - " + autor + " - " + disponibilidade
    )

    # Mensagem de sucesso
    messagebox.showinfo(
        "Sucesso",
        "Livro cadastrado com sucesso!"
    )

    # Limpando os campos
    campo_titulo.delete(0, tk.END)
    campo_autor.delete(0, tk.END)
    campo_disponibilidade.delete(0, tk.END)


# BOTÃO CADASTRAR
botao = tk.Button(
    janela,
    text="Cadastrar Livro",
    command=cadastrar,
    width=20
)

botao.pack(pady=15)


# MANTENDO A JANELA ABERTA
janela.mainloop()
