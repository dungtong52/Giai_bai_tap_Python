from decimal import Decimal
from db.customer_dao import CustomerDAO
from db.db_config import get_connection
from models.invoice import Invoice


class InvoiceDAO:
    
    @staticmethod
    def add_invoice(invoice: Invoice) -> bool:
        connection = get_connection()
        cursor = connection.cursor()
        try:
            # Kiểm tra customer_id có tồn tại không
            if not CustomerDAO.get_customer_by_id(invoice.customer_id):
                 print(f"Lỗi: ID khách hàng {invoice.customer_id} không tồn tại.")
                 return False

            cursor.execute(
                "INSERT INTO invoices(customer_id, created_at, total_amount) VALUES (%s, %s, %s) RETURNING id",
                (invoice.customer_id, invoice.created_at, invoice.total_amount)
            )
            invoice.id = cursor.fetchone()[0]
            connection.commit()
            print(f"Thêm hóa đơn thành công, ID: {invoice.id}")
            return True
        except Exception as e:
            connection.rollback()
            print(f"Lỗi khi thêm hóa đơn: {e}")
            return False
        finally:
            cursor.close()
            connection.close()

    @staticmethod
    def get_all_invoices() -> list[Invoice]:
        connection = get_connection()
        cursor = connection.cursor()
        invoices_list = []
        try:
            cursor.execute("SELECT id, customer_id, created_at, total_amount FROM invoices ORDER BY created_at DESC")
            rows = cursor.fetchall()
            for row in rows:
                invoices_list.append(Invoice(id=row[0], customer_id=row[1], created_at=row[2], total_amount=Decimal(row[3])))
        except Exception as e:
            print(f"Lỗi khi lấy danh sách hóa đơn: {e}")
        finally:
            cursor.close()
            connection.close()
        return invoices_list

    @staticmethod
    def search_invoice_by_customer_name(customer_name: str) -> list[Invoice]:
        connection = get_connection()
        cursor = connection.cursor()
        invoices_list = []
        try:
            query = """
            SELECT i.id, i.customer_id, i.created_at, i.total_amount
            FROM invoices i
            JOIN customers c ON i.customer_id = c.id
            WHERE c.name LIKE %s 
            ORDER BY i.created_at DESC
            """
            cursor.execute(query, (f"%{customer_name}%",))
            rows = cursor.fetchall()
            for row in rows:
                invoices_list.append(Invoice(id=row[0], customer_id=row[1], created_at=row[2], total_amount=Decimal(row[3])))
        except Exception as e:
            print(f"Lỗi khi tìm kiếm hóa đơn theo khách hàng: {e}")
        finally:
            cursor.close()
            connection.close()
        return invoices_list

    @staticmethod
    def get_sales_statistics(time_unit: str):
        connection = get_connection()
        cursor = connection.cursor()
        stats = []
        
        # Tạo query dựa trên đơn vị thời gian
        if time_unit == 'day':
            date_format = "YYYY-MM-DD"
        elif time_unit == 'month':
            date_format = "YYYY-MM"
        elif time_unit == 'year':
            date_format = "YYYY"
        else:
            print("Đơn vị thống kê không hợp lệ.")
            return stats
            
        query = f"""
        SELECT 
            TO_CHAR(created_at, '{date_format}') AS time_period,
            SUM(total_amount) AS total_revenue
        FROM invoices
        GROUP BY time_period
        ORDER BY time_period DESC;
        """
        
        try:
            cursor.execute(query)
            stats = cursor.fetchall()
        except Exception as e:
            print(f"Lỗi khi thống kê doanh thu: {e}")
        finally:
            cursor.close()
            connection.close()
        return stats