import time
import threading

def worker(space, worker_id):
    while not space.is_empty():
        try:
            order = space.get_order()
        except:
            break

        print(f"[PU-{worker_id}] Procesando pedido {order.id}...")
        
        time.sleep(1)  # Simula trabajo
        
        order.complete()
        print(f"[PU-{worker_id}] Pedido {order.id} completado")


def process_orders_parallel(space, num_workers=3):
    print("\n--- Procesamiento PARALELO (Space-Based) ---\n")

    threads = []

    for i in range(num_workers):
        t = threading.Thread(target=worker, args=(space, i+1))
        threads.append(t)
        t.start()

    for t in threads:
        t.join()

    print("\nTodos los pedidos han sido procesados.\n")