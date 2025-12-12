import psycopg2

def get_connection():
    try:
        connection = psycopg2.connect(
            host="localhost",
            database="phone_store_db",
            user="postgres",
            password="12345678", 
            port=5432
        )
        print("[DB] Kết nối PostgreSQL thành công.")
        return connection
        
    except psycopg2.OperationalError as e:
        print(f"[DB ERROR] Lỗi kết nối tới cơ sở dữ liệu: {e}")
        return None
    except Exception as e:
        print(f"[DB ERROR] Đã xảy ra lỗi không xác định: {e}")
        return None