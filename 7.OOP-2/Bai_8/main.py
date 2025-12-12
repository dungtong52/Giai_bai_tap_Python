from clothing import Clothing
from electronics import Electronics
from food import Food
from product import Product

def main():
    p1 = Product("Generic Product", 1000)
    p2 = Electronics("Laptop", 1500)
    p3 = Clothing("T-shirt", 200)
    p4 = Food("Bread", 20)
    
    quantity = 120
    products = [p1, p2, p3, p4]

    for p in products:
        print("\n===========================")
        print(f"Product: {p.name}")
        print(f"Original price: {p.price}")

        print(f"Default discount: {p.get_discount()}%")
        print(f"Final price (default): {p.get_final_price()}")

        print(f"Discount with quantity={quantity}: {p.get_discount_quantity(quantity)}%")
        print(f"Final price with quantity: {p.get_final_price_quantity(quantity)}")
        print("===========================\n")

if __name__ == "__main__":
    main()