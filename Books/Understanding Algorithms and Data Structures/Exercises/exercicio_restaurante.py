from collections import deque
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk


class Pedido:

  def __init__(
      self, numero_pedido, destino, itens, observacoes="", expresso=False
  ):
    self.numero_pedido = numero_pedido
    self.destino = destino
    self.itens = itens
    self.observacoes = observacoes
    self.expresso = expresso
    self.horario = datetime.now().strftime("%H:%M:%S")

  def __str__(self):
    tag = " [Entrega]" if self.expresso else f" [Mesa {self.destino}]"
    obs_texto = f" | Obs: {self.observacoes}" if self.observacoes else ""
    return f"#{self.numero_pedido} ({self.horario}) {tag} -> {self.itens}{obs_texto}"


class AppRestaurante:

  def __init__(self, root):
    self.root = root
    self.root.title("Gestão de Pedidos")
    self.root.geometry("680x540")
    self.root.configure(padx=20, pady=20)

    # Fila de pedidos e contador
    self.fila_pedidos = deque()
    self.contador_pedidos = 1

    # Cardápio / Combos pré-definidos
    self.opcoes_cardapio = [
        "Combo 1: Hambúrguer Artesanal + Batata + Refri",
        "Combo 2: Lasanha à Bolonhesa + Suco Natural",
        "Combo 3: Pizza Grande + Refrigerante 2L",
        "Prato Executivo: Picanha, Arroz, Feijão e Fritas",
        "Salada Caesar com Frango Grelhado",
        "Porção de Tilápia Frita",
    ]

    self.criar_interface()

  def criar_interface(self):
    # Painel do Garçom
    frame_garcom = tk.LabelFrame(
        self.root,
        text="Novo Pedido",
        font=("Arial", 10, "bold"),
        padx=15,
        pady=15,
    )
    frame_garcom.pack(fill="x", pady=(0, 15))

    # Seleção de Prato ou Combo
    tk.Label(frame_garcom, text="Selecione o Pedido / Combo:").grid(
        row=0, column=0, sticky="w", pady=5
    )
    self.combo_pedido = ttk.Combobox(
        frame_garcom, values=self.opcoes_cardapio, width=45, state="readonly"
    )
    self.combo_pedido.current(0)  # Seleciona o primeiro item por padrão
    self.combo_pedido.grid(row=0, column=1, columnspan=2, sticky="w", pady=5)

    # Número da Mesa
    tk.Label(frame_garcom, text="Número da Mesa:").grid(
        row=1, column=0, sticky="w", pady=5
    )
    self.entry_mesa = tk.Entry(frame_garcom, width=15)
    self.entry_mesa.grid(row=1, column=1, sticky="w", pady=5)

    # Checkbox Entrega
    self.var_expresso = tk.BooleanVar()
    self.check_expresso = tk.Checkbutton(
        frame_garcom,
        text=" Entrega (Prioridade Máxima)",
        variable=self.var_expresso,
        fg="#d9534f",
        font=("Arial", 9, "bold"),
        command=self.alternar_campo_mesa,
    )
    self.check_expresso.grid(row=1, column=2, sticky="w", padx=10)

    # Observações
    tk.Label(frame_garcom, text="Observações:").grid(
        row=2, column=0, sticky="w", pady=5
    )
    self.entry_obs = tk.Entry(frame_garcom, width=48)
    self.entry_obs.grid(row=2, column=1, columnspan=2, sticky="w", pady=5)

    # Botão Adicionar
    btn_adicionar = tk.Button(
        frame_garcom,
        text="Enviar Pedido para Cozinha",
        bg="#28a745",
        fg="white",
        font=("Arial", 10, "bold"),
        command=self.adicionar_pedido,
    )
    btn_adicionar.grid(row=3, column=0, columnspan=3, pady=(10, 0), sticky="ew")

    # Fila da Cozinha
    frame_cozinha = tk.LabelFrame(
        self.root,
        text=" Fila de Preparo da Cozinha",
        font=("Arial", 10, "bold"),
        padx=15,
        pady=15,
    )
    frame_cozinha.pack(fill="both", expand=True)

    # Lista visual dos pedidos
    self.listbox_fila = tk.Listbox(
        frame_cozinha, font=("Consolas", 10), height=10, selectbackground="#ccc"
    )
    self.listbox_fila.pack(fill="both", expand=True, pady=(0, 10))

    # Botão para o Chefe puxar o próximo pedido
    btn_preparar = tk.Button(
        frame_cozinha,
        text=" Chefe: Retirar Próximo Pedido",
        bg="#007bff",
        fg="white",
        font=("Arial", 10, "bold"),
        command=self.preparar_pedido,
    )
    btn_preparar.pack(fill="x")

  def alternar_campo_mesa(self):
    """Desativa o campo de mesa se for entrega expressa de motoboy."""
    if self.var_expresso.get():
      self.entry_mesa.delete(0, tk.END)
      self.entry_mesa.config(state="disabled")
    else:
      self.entry_mesa.config(state="normal")

  def adicionar_pedido(self):
    item_selecionado = self.combo_pedido.get()
    is_expresso = self.var_expresso.get()
    mesa = self.entry_mesa.get().strip()
    obs = self.entry_obs.get().strip()

    # Validação simples
    if not is_expresso and not mesa:
      messagebox.showwarning(
          "Atenção",
          "Informe o número da mesa ou marque 'Receber em casa'.",
      )
      return

    destino = "Motoboy" if is_expresso else mesa
    novo_pedido = Pedido(
        self.contador_pedidos, destino, item_selecionado, obs, is_expresso
    )
    self.contador_pedidos += 1

    # Lógica da Fila: Expresso vai para o início (appendleft), normal vai para o fim (append)
    if is_expresso:
      self.fila_pedidos.appendleft(novo_pedido)
    else:
      self.fila_pedidos.append(novo_pedido)

    # Limpa os campos após adicionar
    self.entry_mesa.config(state="normal")
    self.entry_mesa.delete(0, tk.END)
    self.entry_obs.delete(0, tk.END)
    self.var_expresso.set(False)

    self.atualizar_tela()

  def preparar_pedido(self):
    if not self.fila_pedidos:
      messagebox.showinfo("Cozinha Livre", "Não há pedidos aguardando na fila!")
      return

    # O chefe sempre retira do início da fila (popleft)
    pedido_atual = self.fila_pedidos.popleft()
    self.atualizar_tela()

    messagebox.showinfo(
        "Em Preparo", f"O chefe iniciou o preparo de:\n\n{pedido_atual}"
    )

  def atualizar_tela(self):
    """Atualiza a Listbox com os itens atuais do deque."""
    self.listbox_fila.delete(0, tk.END)
    for index, pedido in enumerate(self.fila_pedidos):
      self.listbox_fila.insert(tk.END, f"{index + 1}º | {pedido}")
      # Destaca em vermelho claro os pedidos expressos na lista
      if pedido.expresso:
        self.listbox_fila.itemconfig(index, {"bg": "#ffe6e6", "fg": "#a94442"})


#  Inicialização do Aplicativo
if __name__ == "__main__":
  root = tk.Tk()
  app = AppRestaurante(root)
  root.mainloop()
