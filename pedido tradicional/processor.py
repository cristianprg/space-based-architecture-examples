import time

def process_order(order):
    print(f"Procesando pedido {order.id}...")
    
    time.sleep(1)  # Simula trabajo (1 segundo)
    
    order.complete()
    print(f"Pedido {order.id} completado")


def process_orders_sequential(orders):
    print("\n--- Procesamiento SECUENCIAL ---\n")
    
    for order in orders:
        process_order(order)

    print("\nTodos los pedidos han sido procesados.\n")