import tkinter as tk
from tkinter import messagebox

from clientes import TelaClientes
from funcionarios import TelaFuncionarios
from produtos import TelaProdutos
from vendas import TelaVendas


class App:
    def __init__(self, root):

        self.root = root
        self.root.title("Panificações Nobres")
        self.root.geometry("900x600")
        self.root.config(bg="#f5f5f5")

        self.frame = None

        menu = tk.Menu(root)

        root.config(menu=menu)

        cadastros = tk.Menu(menu, tearoff=0)

        menu.add_cascade(
            label="Cadastros",
            menu=cadastros
        )

        cadastros.add_command(
            label="Clientes",
            command=self.clientes
        )

        cadastros.add_command(
            label="Funcionários",
            command=self.funcionarios
        )

        cadastros.add_command(
            label="Produtos",
            command=self.produtos
        )

        cadastros.add_command(
            label="Vendas",
            command=self.vendas
        )

        ajuda = tk.Menu(menu, tearoff=0)

        menu.add_cascade(
            label="Ajuda",
            menu=ajuda
        )

        ajuda.add_command(
            label="Sobre",
            command=self.sobre
        )

        self.inicio()

    def limpar(self):

        if self.frame:
            self.frame.destroy()

    def inicio(self):

        self.limpar()

        self.frame = tk.Frame(
            self.root,
            bg="#f5f5f5"
        )

        self.frame.pack(fill="both", expand=True)

        titulo = tk.Label(
            self.frame,
            text="🥖 Panificações Nobres",
            font=("Arial", 28, "bold"),
            bg="#f5f5f5",
            fg="#8B4513"
        )

        titulo.pack(pady=80)

        subtitulo = tk.Label(
            self.frame,
            text="Sistema de gerenciamento de padaria",
            font=("Arial", 14),
            bg="#f5f5f5"
        )

        subtitulo.pack()

    def clientes(self):

        self.limpar()

        tela = TelaClientes(self.root)

        self.frame = tela.frame

    def funcionarios(self):

        self.limpar()

        tela = TelaFuncionarios(self.root)

        self.frame = tela.frame

    def produtos(self):

        self.limpar()

        tela = TelaProdutos(self.root)

        self.frame = tela.frame

    def vendas(self):

        self.limpar()

        tela = TelaVendas(self.root)

        self.frame = tela.frame

    def sobre(self):

        messagebox.showinfo(
            "Sobre",
            "Panificações Nobres\n\n"
            "Sistema de gerenciamento de padaria\n"
            "desenvolvido com Python e SQLite."
        )


root = tk.Tk()

app = App(root)

root.mainloop()