from order import Order
from processor import process_orders_sequential

def generate_orders(n):
    return [Order(i) for i in range(1, n + 1)]


def main():
    orders = generate_orders(5)  # Probar carga

    print("Pedidos generados:")
    for o in orders:
        print(o)

    process_orders_sequential(orders)


if __name__ == "__main__":
    main()