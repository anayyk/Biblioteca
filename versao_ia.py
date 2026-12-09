
import tkinter as tk
from tkinter import messagebox


# CORES DO SISTEMA
ROSA_CLARO = "#FFDBDA"
ROSA_ESCURO = "#DB7F8E"
ROSA_CINZA = "#D5C5C8"
CINZA = "#9DA3A4"
MARROM = "#604D53"
BRANCO = "#FFFFFF"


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


biblioteca = Biblioteca()


# CRIANDO A JANELA
janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("550x650")
janela.configure(bg=ROSA_CLARO)
janela.resizable(False, False)


# CABEÇALHO
cabecalho = tk.Frame(janela, bg=MARROM, height=110)
cabecalho.pack(fill="x")

tk.Label(
    cabecalho,
    text="♡ Biblioteca ♡",
    font=("Georgia", 25, "bold"),
    bg=MARROM,
    fg=ROSA_CLARO
).pack(pady=(18, 5))

tk.Label(
    cabecalho,
    text="Seu cantinho de leitura",
    font=("Arial", 11),
    bg=MARROM,
    fg=BRANCO
).pack()


# CARTÃO DE CADASTRO
cartao = tk.Frame(
    janela,
    bg=BRANCO,
    padx=30,
    pady=20
)
cartao.pack(padx=35, pady=20, fill="x")


tk.Label(
    cartao,
    text="Cadastrar novo livro",
    font=("Georgia", 17, "bold"),
    bg=BRANCO,
    fg=MARROM
).pack(pady=(0, 15))


# CAMPO TÍTULO
tk.Label(
    cartao,
    text="Título do livro",
    font=("Arial", 10, "bold"),
    bg=BRANCO,
    fg=MARROM
).pack(anchor="w")

campo_titulo = tk.Entry(
    cartao,
    font=("Arial", 11),
    bg=ROSA_CLARO,
    fg=MARROM,
    relief="flat"
)
campo_titulo.pack(fill="x", ipady=8, pady=(5, 12))


# CAMPO AUTOR
tk.Label(
    cartao,
    text="Autor",
    font=("Arial", 10, "bold"),
    bg=BRANCO,
    fg=MARROM
).pack(anchor="w")

campo_autor = tk.Entry(
    cartao,
    font=("Arial", 11),
    bg=ROSA_CLARO,
    fg=MARROM,
    relief="flat"
)
campo_autor.pack(fill="x", ipady=8, pady=(5, 12))


# CAMPO DISPONIBILIDADE
tk.Label(
    cartao,
    text="Disponibilidade",
    font=("Arial", 10, "bold"),
    bg=BRANCO,
    fg=MARROM
).pack(anchor="w")

campo_disponibilidade = tk.Entry(
    cartao,
    font=("Arial", 11),
    bg=ROSA_CLARO,
    fg=MARROM,
    relief="flat"
)
campo_disponibilidade.pack(fill="x", ipady=8, pady=(5, 15))


# FUNÇÃO DE CADASTRO
def cadastrar():

    titulo = campo_titulo.get()
    autor = campo_autor.get()
    disponibilidade = campo_disponibilidade.get()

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
        titulo + " | " + autor + " | " + disponibilidade
    )

    messagebox.showinfo(
        "Sucesso",
        "Livro cadastrado com sucesso!"
    )

    campo_titulo.delete(0, tk.END)
    campo_autor.delete(0, tk.END)
    campo_disponibilidade.delete(0, tk.END)


# BOTÃO CADASTRAR
botao = tk.Button(
    cartao,
    text="♡  Cadastrar livro  ♡",
    font=("Arial", 11, "bold"),
    bg=ROSA_ESCURO,
    fg=BRANCO,
    activebackground=MARROM,
    activeforeground=BRANCO,
    relief="flat",
    cursor="hand2",
    command=cadastrar
)
botao.pack(fill="x", ipady=8)


# ÁREA DA LISTA
area_lista = tk.Frame(
    janela,
    bg=ROSA_CLARO
)
area_lista.pack(fill="both", padx=35, pady=5)


tk.Label(
    area_lista,
    text="♡ Livros cadastrados",
    font=("Georgia", 16, "bold"),
    bg=ROSA_CLARO,
    fg=MARROM
).pack(anchor="w", pady=(5, 10))


# LISTA DE LIVROS
lista_livros = tk.Listbox(
    area_lista,
    font=("Arial", 10),
    bg=BRANCO,
    fg=MARROM,
    selectbackground=ROSA_ESCURO,
    selectforeground=BRANCO,
    relief="flat",
    height=7
)
lista_livros.pack(fill="x")


# RODAPÉ
tk.Label(
    janela,
    text="Feito com carinho para os amantes da leitura ♡",
    font=("Georgia", 9, "italic"),
    bg=ROSA_CLARO,
    fg=MARROM
).pack(pady=15)


# MANTER JANELA ABERTA
janela.mainloop()
