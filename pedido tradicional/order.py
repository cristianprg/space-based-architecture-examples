class Order:
    def __init__(self, order_id):
        self.id = order_id
        self.status = "pendiente"

    def complete(self):
        self.status = "completado"

    def __str__(self):
        return f"Pedido {self.id} - {self.status}"