from order import Order
from space import Space
from processor import process_orders_parallel
import time

def generate_orders(n):
    return [Order(i) for i in range(1, n + 1)]


def main():
    orders = generate_orders(10)
    space = Space()

    print("Cargando pedidos en el SPACE...\n")

    for order in orders:
        space.add_order(order)

    start = time.time()
    
    process_orders_parallel(space, num_workers=3)
    
    end = time.time()

    print(f"Tiempo total: {end - start:.2f} segundos")


if __name__ == "__main__":
    main()