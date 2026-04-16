from queue import Queue

class Space:
    def __init__(self):
        self.queue = Queue()

    def add_order(self, order):
        print(f"[SPACE] Pedido {order.id} agregado al espacio")
        self.queue.put(order)

    def get_order(self):
        return self.queue.get()

    def is_empty(self):
        return self.queue.empty()