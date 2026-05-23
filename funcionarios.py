import tkinter as tk
from tkinter import ttk
from database import Database


class TelaFuncionarios:
    def __init__(self, master):

        self.db = Database()

        self.frame = tk.Frame(master, bg="#f5f5f5")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Funcionários",
            font=("Arial", 18, "bold"),
            bg="#f5f5f5"
        ).pack(pady=15)

        formulario = tk.Frame(self.frame, bg="#f5f5f5")
        formulario.pack(pady=10)

        tk.Label(formulario, text="Nome", bg="#f5f5f5").grid(row=0, column=0, pady=5)

        self.nome = tk.Entry(formulario, width=30)
        self.nome.grid(row=0, column=1, pady=5)

        tk.Label(formulario, text="Cargo", bg="#f5f5f5").grid(row=1, column=0, pady=5)

        self.cargo = tk.Entry(formulario, width=30)
        self.cargo.grid(row=1, column=1, pady=5)

        tk.Button(
            formulario,
            text="Salvar",
            bg="#8B4513",
            fg="white",
            width=15,
            command=self.salvar
        ).grid(row=2, column=0, columnspan=2, pady=10)

        self.tree = ttk.Treeview(
            self.frame,
            columns=("ID", "Nome", "Cargo"),
            show="headings",
            height=10
        )

        for col in ("ID", "Nome", "Cargo"):
            self.tree.heading(col, text=col)

        self.tree.column("ID", width=50)
        self.tree.column("Nome", width=250)
        self.tree.column("Cargo", width=200)

        self.tree.pack(padx=20, pady=20)

        self.carregar()

    def salvar(self):

        self.db.cursor.execute(
            "INSERT INTO funcionarios (nome, cargo) VALUES (?, ?)",
            (self.nome.get(), self.cargo.get())
        )

        self.db.conn.commit()

        self.carregar()

    def carregar(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        dados = self.db.cursor.execute("SELECT * FROM funcionarios")

        for funcionario in dados:
            self.tree.insert("", tk.END, values=funcionario)