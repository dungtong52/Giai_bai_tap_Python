from db.db_config import get_connection
from models.customer import Customer


class CustomerDAO:
    @staticmethod
    def add_customer(customer: Customer) -> bool:
        connection = get_connection()
        cursor = connection.cursor()
        try:
            # Kiểm tra trùng
            cursor.execute(
                "SELECT 1 FROM customers WHERE phone = %s",
                (customer.phone,)
            )
            if cursor.fetchone():
                print("Khách hàng với số điện thoại này đã tồn tại.")
                return False

            cursor.execute(
                "INSERT INTO customers(name, address, phone) VALUES (%s, %s, %s) RETURNING id",
                (customer.name, customer.address, customer.phone)
            )
            customer.id = cursor.fetchone()[0]
            connection.commit()
            print(f"Thêm khách hàng thành công, ID: {customer.id}")
            return True
        except Exception as e:
            connection.rollback()
            print(f"Lỗi khi thêm khách hàng: {e}")
            return False
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def update_customer(customer: Customer) -> bool:
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "UPDATE customers SET name = %s, address = %s, phone = %s WHERE id = %s",
                (customer.name, customer.address, customer.phone, customer.id)
            )
            if cursor.rowcount == 0:
                print(f"Lỗi: Không tìm thấy khách hàng ID {customer.id}.")
                return False
            connection.commit()
            print("Cập nhật khách hàng thành công.")
            return True
        except Exception as e:
            connection.rollback()
            print(f"Lỗi khi cập nhật khách hàng: {e}")
            return False
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def delete_customer(customer_id: int) -> bool:
        connection = get_connection()
        cursor = connection.cursor()
        try:
            cursor.execute(
                "DELETE FROM customers WHERE id = %s",
                (customer_id,)
            )
            if cursor.rowcount == 0:
                print(f"Lỗi: Không tìm thấy khách hàng ID {customer_id} để xóa.")
                return False
            connection.commit()
            print(f"Xóa khách hàng ID {customer_id} thành công.")
            return True
        except Exception as e:
            connection.rollback()
            print(f"Lỗi khi xóa khách hàng: {e}")
            return False
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_all_customers() -> list[Customer]:
        connection = get_connection()
        cursor = connection.cursor()
        customers_list = []
        try:
            cursor.execute("SELECT id, name, address, phone FROM customers ORDER BY id")
            rows = cursor.fetchall()
            for row in rows:
                customers_list.append(Customer(id=row[0], name=row[1], address=row[2], phone=row[3]))
        except Exception as e:
            print(f"Lỗi khi lấy danh sách khách hàng: {e}")
        finally:
            cursor.close()
            connection.close()
        return customers_list

    @staticmethod
    def get_customer_by_id(customer_id: int) -> Customer | None:
        connection = get_connection()
        cursor = connection.cursor()
        customer = None
        try:
            cursor.execute(
                "SELECT id, name, address, phone FROM customers WHERE id = %s",
                (customer_id,)
            )
            row = cursor.fetchone()
            if row:
                customer = Customer(id=row[0], name=row[1], address=row[2], phone=row[3])
        except Exception as e:
            print(f"Lỗi khi tìm khách hàng: {e}")
        finally:
            cursor.close()
            connection.close()
        return customer