from db.customer_dao import CustomerDAO
from models.customer import Customer
from utils.input_helpers import get_positive_int


def handle_add_customer():
    print("\n----- Thêm mới Khách hàng -----")
    name = input("Tên khách hàng: ")
    address = input("Địa chỉ: ")
    phone = input("Số điện thoại: ")
    
    new_customer = Customer(name=name, address=address, phone=phone)
    CustomerDAO.add_customer(new_customer)

def handle_update_customer():
    print("\n----- Cập nhật Khách hàng -----")
    customer_id = get_positive_int("Nhập ID khách hàng cần cập nhật: ")
    
    existing_customer = CustomerDAO.get_customer_by_id(customer_id)
    if not existing_customer:
        print(f"Khách hàng ID {customer_id} không tồn tại.")
        return

    print(f"Thông tin hiện tại: Tên={existing_customer.name}, SĐT={existing_customer.phone}, Địa chỉ={existing_customer.address}")
    
    # Nhập thông tin mới
    name = input(f"Nhập Tên mới (Enter để giữ nguyên): ") or existing_customer.name
    address = input(f"Nhập Địa chỉ mới (Enter để giữ nguyên): ") or existing_customer.address
    phone = input(f"Nhập SĐT mới (Enter để giữ nguyên): ") or existing_customer.phone

    updated_customer = Customer(id=customer_id, name=name, address=address, phone=phone)
    CustomerDAO.update_customer(updated_customer)

def handle_delete_customer():
    print("\n----- Xóa Khách hàng -----")
    customer_id = get_positive_int("Nhập ID khách hàng cần xóa: ")
    
    confirm = input(f"Bạn có chắc muốn xóa khách hàng ID {customer_id}? (y/n): ").lower()
    if confirm == 'y':
        CustomerDAO.delete_customer(customer_id)
    else:
        print("Hủy thao tác xóa.")

def handle_display_customers():
    print("\n----- Danh sách Khách hàng -----")
    customers = CustomerDAO.get_all_customers()
    if not customers:
        print("Chưa có khách hàng nào trong hệ thống.")
        return
        
    print(f"{'ID':<5}{'Tên':<25}{'Địa chỉ':<30}{'Số điện thoại':<15}")
    print("-" * 75)
    for c in customers:
        print(f"{c.id:<5}{c.name:<25}{c.address:<30}{c.phone:<15}")

def customer_menu():
    while True:
        print("\n------ Quản lý khách hàng ------")
        print("1. Thêm mới khách hàng")
        print("2. Cập nhật thông tin khách hàng")
        print("3. Xóa khách hàng")
        print("4. Hiển thị danh sách khách hàng")
        print("0. Thoát")

        choice = input("Chọn: ")
            
        match choice:
            case "0":
                print("Quay lại menu chính")
                break
            case "1":
                handle_add_customer()
            case "2":
                handle_update_customer()
            case "3":
                handle_delete_customer()
            case "4":
                handle_display_customers()
            case _:
                print("Số nhập không hợp lệ")