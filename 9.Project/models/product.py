from decimal import Decimal


class Product:
    def __init__(self, name: str, brand: str, price: Decimal, stock: int):
        self.name = name
        self.brand = brand
        self.price = price
        self.stock = stock
        