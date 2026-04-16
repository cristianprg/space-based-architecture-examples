from order import Order
from processor import process_orders_sequential
import time

def generate_orders(n):
    return [Order(i) for i in range(1, n + 1)]


def main():
    orders = generate_orders(5)  # Probar carga

    print("Pedidos generados:")
    for o in orders:
        print(o)
    
    start = time.time()
    process_orders_sequential(orders)
    end = time.time()

    print(f"Tiempo total: {end - start:.2f} segundos")


if __name__ == "__main__":
    main()