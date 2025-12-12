class Product():
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    # Chiet khau mac dinh
    def get_discount(self):
        return 0
    
    # Gia sau chiet khau mac dinh
    def get_final_price(self):
        discount = self.get_discount()
        return self.price - (self.price * discount / 100)
    
    # Chiet khau theo so luong
    def get_discount_quantity(self, quantity: int):
        if quantity > 100:
            return 5
        return self.get_discount()
    
    # Gia sau chiet khau theo so luong
    def get_final_price_quantity(self, quantity: int):
        discount = self.get_discount_quantity(quantity)
        return self.price - (self.price * discount / 100)
    
    def __str__(self):
        return f"{self.name}: {self.price}"

    