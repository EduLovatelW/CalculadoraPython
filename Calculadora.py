import tkinter as tk

# Função para atualizar o visor
def click_button(valor):
    atual = visor.get()
    visor.delete(0, tk.END)
    visor.insert(0, atual + valor)

# Função para limpar o visor
def limpar():
    visor.delete(0, tk.END)

# Função para calcular
def calcular():
    try:
        resultado = eval(visor.get())
        visor.delete(0, tk.END)
        visor.insert(0, str(resultado))
    except:
        visor.delete(0, tk.END)
        visor.insert(0, "Erro")

# Criando a janela
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("320x420")
janela.config(bg="#2C2C2C")  # Fundo escuro

# Criando o visor
visor = tk.Entry(
    janela, width=16, font=("Arial", 22, "bold"),
    borderwidth=5, relief="ridge", justify="right", bg="#1C1C1C", fg="white"
)
visor.grid(row=0, column=0, columnspan=4, padx=10, pady=15)

# Estilo dos botões
def criar_botao(texto, linha, coluna, comando):
    tk.Button(
        janela, text=texto, width=5, height=2, font=("Arial", 14, "bold"),
        bg="#4CAF50" if texto == "=" else "#333333", fg="white",
        activebackground="#666666", activeforeground="white",
        command=comando
    ).grid(row=linha, column=coluna, padx=5, pady=5)

# Botões
botoes = [
    ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
    ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
    ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
    ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

for (texto, linha, coluna) in botoes:
    if texto == "=":
        criar_botao(texto, linha, coluna, calcular)
    else:
        criar_botao(texto, linha, coluna, lambda t=texto: click_button(t))

# Botão de limpar
tk.Button(
    janela, text="C", width=22, height=2, font=("Arial", 14, "bold"),
    bg="#E74C3C", fg="white", activebackground="#C0392B", activeforeground="white",
    command=limpar
).grid(row=5, column=0, columnspan=4, padx=5, pady=10)

# Rodando a janela
janela.mainloop()
