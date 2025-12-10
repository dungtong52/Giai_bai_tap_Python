class Rectangle:
    # Contructor tao length, width mac dinh
    def __init__(self, length = 1.0, width = 1.0):
        self.length = length
        self.width = width

    # Phuong thuc tinh dien tich
    def get_area(self):
        return self.length * self.width
    
    # Phuong thuc tinh chu vi
    def get_perimeter(self):
        return 2 * (self.length + self.width)
    
    # Phuong thuc hien thi
    def display(self):
        print(f"Chieu dai: {self.length}")
        print(f"Chieu rong: {self.width}")
        print(f"Dien tich: {self.get_area()}")
        print(f"Chu vi: {self.get_perimeter()}")

# ------- Main --------
if __name__ == "__main__":
    # Rectangle mac dinh
    r1 = Rectangle()
    print("*** Hinh chu nhat mac dinh ***")
    r1.display()

    # Rectangle co tham so
    a = float(input())
    b = float(input())

    r2 = Rectangle(a, b)
    print(f"*** Hinh chu nhat canh {a}, {b} ***")
    r2.display()