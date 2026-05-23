import tkinter as tk
from tkinter import ttk
from database import Database


class TelaVendas:
    def __init__(self, master):

        self.db = Database()

        self.frame = tk.Frame(master, bg="#f5f5f5")
        self.frame.pack(fill="both", expand=True)

        tk.Label(
            self.frame,
            text="Vendas",
            font=("Arial", 18, "bold"),
            bg="#f5f5f5"
        ).pack(pady=15)

        formulario = tk.Frame(self.frame, bg="#f5f5f5")
        formulario.pack(pady=10)

        clientes = self.db.cursor.execute(
            "SELECT * FROM clientes"
        ).fetchall()

        produtos = self.db.cursor.execute(
            "SELECT * FROM produtos"
        ).fetchall()

        tk.Label(
            formulario,
            text="Cliente",
            bg="#f5f5f5"
        ).grid(row=0, column=0, pady=5, padx=10)

        self.cliente = ttk.Combobox(
            formulario,
            values=[f"{c[0]} - {c[1]}" for c in clientes],
            width=30
        )

        self.cliente.grid(row=0, column=1, pady=5)

        tk.Label(
            formulario,
            text="Produto",
            bg="#f5f5f5"
        ).grid(row=1, column=0, pady=5, padx=10)

        self.produto = ttk.Combobox(
            formulario,
            values=[f"{p[0]} - {p[1]}" for p in produtos],
            width=30
        )

        self.produto.grid(row=1, column=1, pady=5)

        tk.Label(
            formulario,
            text="Quantidade",
            bg="#f5f5f5"
        ).grid(row=2, column=0, pady=5, padx=10)

        self.quantidade = tk.Entry(
            formulario,
            width=33
        )

        self.quantidade.grid(row=2, column=1, pady=5)

        tk.Button(
            formulario,
            text="Salvar Venda",
            bg="#8B4513",
            fg="white",
            width=15,
            command=self.salvar
        ).grid(row=3, column=0, columnspan=2, pady=10)

        self.tree = ttk.Treeview(
            self.frame,
            columns=("ID", "Cliente", "Produto", "Quantidade"),
            show="headings",
            height=10
        )

        for col in ("ID", "Cliente", "Produto", "Quantidade"):
            self.tree.heading(col, text=col)

        self.tree.column("ID", width=50)
        self.tree.column("Cliente", width=200)
        self.tree.column("Produto", width=200)
        self.tree.column("Quantidade", width=100)

        self.tree.pack(padx=20, pady=20)

        self.carregar()

    def salvar(self):

        cliente_id = self.cliente.get().split(" - ")[0]
        produto_id = self.produto.get().split(" - ")[0]

        self.db.cursor.execute(
            """
            INSERT INTO vendas
            (cliente_id, produto_id, quantidade)
            VALUES (?, ?, ?)
            """,
            (cliente_id, produto_id, self.quantidade.get())
        )

        self.db.conn.commit()

        self.carregar()

    def carregar(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        dados = self.db.cursor.execute("""
        SELECT vendas.id,
               clientes.nome,
               produtos.nome,
               vendas.quantidade
        FROM vendas
        JOIN clientes
        ON vendas.cliente_id = clientes.id
        JOIN produtos
        ON vendas.produto_id = produtos.id
        """)

        for venda in dados:
            self.tree.insert("", tk.END, values=venda)