from db.db_setup import create_table
from handlers.customer_handlers import customer_menu
from handlers.invoice_handlers import invoice_menu
from handlers.product_handlers import product_menu

def init_app():
    create_table()
    
def main():
    init_app()
    
    while True:
        print("\n========= MENU ========")
        print("1. Quản lý sản phẩm")
        print("2. Quản lý khách hàng")
        print("3. Quản lý mua bán")
        print("0. Thoát")

        choice = input("Chọn: ")

        match choice:
            case "1":
                product_menu()
            case "2":
                customer_menu()
            case "3":
                invoice_menu()
            case "0":
                print("Thoát chương trình")
                return
            case _:
                print("So nhap khong hopw le")

if __name__ == "__main__":
    main()