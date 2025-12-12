from decimal import Decimal

from db.customer_dao import CustomerDAO
from db.invoice_dao import InvoiceDAO
from models.invoice import Invoice
from utils.input_helpers import get_positive_decimal, get_positive_int


def handle_add_invoice():
    print("\n----- Thêm mới Hóa đơn -----")
    customer_id = get_positive_int("Nhập ID khách hàng: ")
    
    if not CustomerDAO.get_customer_by_id(customer_id):
        print("Khách hàng không tồn tại. Vui lòng thêm khách hàng trước.")
        return
        
    total_amount = get_positive_decimal("Tổng tiền hóa đơn: ")

    new_invoice = Invoice(customer_id=customer_id, total_amount=total_amount)
    InvoiceDAO.add_invoice(new_invoice)

def handle_display_invoices():
    print("\n----- Danh sách Hóa đơn -----")
    invoices = InvoiceDAO.get_all_invoices()
    if not invoices:
        print("Chưa có hóa đơn nào.")
        return
        
    print(f"{'ID':<5}{'Khách hàng ID':<15}{'Ngày tạo':<25}{'Tổng tiền (VND)':<20}")
    print("-" * 65)
    for i in invoices:
        # Giả định i là đối tượng Invoice
        created_at_str = i.created_at.strftime('%Y-%m-%d %H:%M:%S')
        print(f"{i.id:<5}{i.customer_id:<15}{created_at_str:<25}{i.total_amount:,.2f}")

def handle_search_invoice():
    print("\n----- Tìm kiếm Hóa đơn theo Khách hàng -----")
    customer_name = input("Nhập tên (hoặc một phần tên) khách hàng: ")
    
    invoices = InvoiceDAO.search_invoice_by_customer_name(customer_name)
    
    if not invoices:
        print(f"Không tìm thấy hóa đơn nào của khách hàng chứa tên '{customer_name}'.")
        return
        
    print(f"{'ID':<5}{'Khách hàng ID':<15}{'Ngày tạo':<25}{'Tổng tiền (VND)':<20}")
    print("-" * 65)
    for i in invoices:
        created_at_str = i.created_at.strftime('%Y-%m-%d %H:%M:%S')
        print(f"{i.id:<5}{i.customer_id:<15}{created_at_str:<25}{i.total_amount:,.2f}")

def handle_sales_statistics():
    print("\n----- Thống kê Doanh thu -----")
    print("Thống kê theo: (1) Ngày | (2) Tháng | (3) Năm")
    unit_choice = input("Chọn: ")
    
    time_unit = None
    if unit_choice == '1':
        time_unit = 'day'
    elif unit_choice == '2':
        time_unit = 'month'
    elif unit_choice == '3':
        time_unit = 'year'
    else:
        print("Lựa chọn không hợp lệ.")
        return
        
    stats = InvoiceDAO.get_sales_statistics(time_unit)
    
    if not stats:
        print("Không có dữ liệu doanh thu.")
        return
        
    print(f"\n--- BÁO CÁO DOANH THU THEO {time_unit.upper()} ---")
    print(f"{'Thời gian':<20}{'Tổng Doanh thu (VND)':<20}")
    print("-" * 40)
    for time_period, total_revenue in stats:
        print(f"{time_period:<20}{Decimal(total_revenue):,.2f}")

def invoice_menu():
    while True:
        print("\n------ Quản lý hóa đơn ------")
        print("1. Thêm mới hóa đơn")
        print("2. Hiển thị danh sách hóa đơn")
        print("3. Tìm kiếm theo khách hàng")
        print("4. Thống kê doanh thu")
        print("0. Quay về menu trước")

        choice = input("Chọn: ")
        
        match choice:
            case "0":
                print("Quay lại menu chính")
                break
            case "1":
                handle_add_invoice()
            case "2":
                handle_display_invoices()
            case "3":
                handle_search_invoice()
            case "4":
                handle_sales_statistics()
            case _:
                print("Số nhập không hợp lệ")