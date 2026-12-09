import tkinter as tk
from tkinter import messagebox


#Classe para guardar as info dos livros
class Livro:
    def __init__(self, titulo, autor, disponibilidade):
        self.titulo = titulo
        self.autor = autor
        self.disponibilidade = disponibilidade


#organizar os livros
class Biblioteca:
    def __init__(self):
        self.livros = []

    def cadastrar_livro(self, livro):
        self.livros.append(livro)


biblioteca = Biblioteca()


janela = tk.Tk()

janela.title("Sistema de Biblioteca")
janela.geometry("450x500")


tk.Label(
    janela,
    text="Cadastro de Livros",
    font=("Arial", 16, "bold")
).pack(pady=10)


# Campo para digitar o título
tk.Label(janela, text="Título:").pack()

campo_titulo = tk.Entry(janela, width=35)
campo_titulo.pack(pady=5)


#digitar o autor NAO MEXER
tk.Label(janela, text="Autor:").pack()

campo_autor = tk.Entry(janela, width=35)
campo_autor.pack(pady=5)


tk.Label(janela, text="Disponibilidade:").pack()

campo_disponibilidade = tk.Entry(janela, width=35)
campo_disponibilidade.pack(pady=5)


tk.Label(
    janela,
    text="Livros cadastrados:",
    font=("Arial", 11, "bold")
).pack(pady=10)

lista_livros = tk.Listbox(janela, width=55, height=10)
lista_livros.pack(pady=5)


def cadastrar():

    titulo = campo_titulo.get()
    autor = campo_autor.get()
    disponibilidade = campo_disponibilidade.get()

    #n ficar sem info
    if titulo == "" or autor == "" or disponibilidade == "":
        messagebox.showwarning(
            "Atenção",
            "Preencha todos os campos!"
        )
        return

    livro = Livro(titulo, autor, disponibilidade)

    biblioteca.cadastrar_livro(livro)

    lista_livros.insert(
        tk.END,
        titulo + " - " + autor + " - " + disponibilidade
    )

    messagebox.showinfo(
        "Sucesso",
        "Livro cadastrado com sucesso!"
    )

    campo_titulo.delete(0, tk.END)
    campo_autor.delete(0, tk.END)
    campo_disponibilidade.delete(0, tk.END)


botao = tk.Button(
    janela,
    text="Cadastrar Livro",
    command=cadastrar,
    width=20
)

botao.pack(pady=15)

janela.mainloop()


# MANTENDO A JANELA ABERTA
janela.mainloop()
