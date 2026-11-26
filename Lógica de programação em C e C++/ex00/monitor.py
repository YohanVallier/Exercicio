class ItemEstoque:
    def __init__(self, nome: str, quantidade: int, preco_unitario: float):
        self.nome = nome
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario

    def valor_total(self):
        return self.quantidade * self.preco_unitario

    def resumo(self):
        print(f"Nome do item: {self.nome}")
        print(f"Quantidade: {self.quantidade}")
        print(f"Preço unitário: {self.preco_unitario}")
        print(
            f"Item é: {self.nome} | Quantidade: {self.quantidade:.2f} | Total: {self.valor_total():.2f}"
        )


obj = ItemEstoque("Teclado", 3, 149.90)
obj.resumo()
