from decimal import Decimal

from db.product_dao import ProductDAO
from models.product import Product


# Ham con quan ly san pham
def add_product():
    print("----- Them san pham -----")

    name = input("Nhap ten: ")
    brand = input("Nhap nhan: ")
    price = Decimal(input("Nhap gia"))
    stock = int(input("Nhap so luong: "))

    ProductDAO.add_product(Product(name=name, brand=brand, price=price, stock=stock))

def update_product():
    print("----- Cap nhat san pham -----")

    # Kiem tra ton tai product
    id = int(input("Nhap id san pham: "))
    if not ProductDAO.is_product_exists(id=id):
        print("San pham khong ton tai")
        return
    
    # Nhap thong tin thay doi
    name = input("Nhap ten: ")
    brand = input("Nhap nhan: ")
    price = Decimal(input("Nhap gia: "))
    stock = int(input("Nhap so luong: "))

    ProductDAO.update_product(Product(name=name, brand=brand, price=price, stock=stock))

def delete_product():
    print("----- Xoa san pham -----")

    # Kiem tra ton tai product
    id = int(input("Nhap id san pham: "))
    if not ProductDAO.is_product_exists(id=id):
        print("San pham khong ton tai")
        return

    ProductDAO.delete_product(id)

def display_products():
    print("----- Hien thi danh sach san pham -----")

    rows = ProductDAO.get_all_products()
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Brand: {row[2]} | Price: {row[3]} | Quantity: {row[4]}")

def find_product():
    print("----- Tim kiem san pham -----")

    # Nhap thong tin tim kiem
    brand = input("Nhap nhan: ")
    min_price = input("Nhập giá thấp nhất: ")
    max_price = Decimal(input("Nhập giá cao nhất: "))
    stock = int(input("Nhap so luong: "))

    rows = ProductDAO.search_product(brand=brand, min_price=min_price, max_price=max_price, stock=stock)
    for row in rows:
        print(f"ID: {row[0]} | Name: {row[1]} | Brand: {row[2]} | Price: {row[3]} | Quantity: {row[4]}")

# Hàm product menu
def product_menu():
    while True:
        print("\n------ Quản lý sản phẩm ------")
        print("1. Thêm mới sản phẩm")
        print("2. Cập nhật thông tin sản phẩm")
        print("3. Xóa sản phẩm")
        print("4. Hiển thị danh sách sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("0. Quay về menu trước")

        choice = input("Chọn: ")

        match choice:
            case "0":
                print("Quay lại menu chính")
                break
            case "1":
                add_product()
            case "2":
                update_product()
            case "3":
                delete_product()
            case "4":
                display_products()
            case "5":
                find_product()
            case _:
                print("So nhap khong hop le")