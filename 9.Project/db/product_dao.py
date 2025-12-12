from db.db_config import get_connection
from models.product import Product

class ProductDAO:

    # Kiem tra ton tai product
    @staticmethod
    def is_product_exists(id: int) -> bool:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT 1 FROM products WHERE id = %s",
            (id,)
        )
        result = cursor.fetchone()
        
        cursor.close()
        connection.close()

        return result is not None

    # Them san pham
    @staticmethod
    def add_product(product: Product) -> bool:
        connection = get_connection()
        cursor = connection.cursor()
        
        # Them san pham
        cursor.execute(
            "INSERT INTO products(name, brand, price, stock) VALUES (%s, %s, %s, %s) RETURNING id",
            (product.name, product.brand, product.price, product.stock)
        )
        id = cursor.fetchone()[0]

        connection.commit()
        print(f"Them san pham {product.name} có {id} thanh cong")

        cursor.close()
        connection.close()
        return True
    
    # Cap nhat thong tin product
    @staticmethod
    def update_product(product: Product) -> bool:
        connection = get_connection()
        cursor = connection.cursor()

        # Update product
        cursor.execute(
            "UPDATE products SET name = %s, brand = %s, price = %s, stock = %s WHERE id = %s",
            (product.name, product.brand, product.price, product.stock, product.id)
        )

        # Kiem tra co dong nao bi anh huong khong
        if cursor.rowcount == 0:
            connection.rollback()
            cursor.close()
            connection.close()
            return False
        
        connection.commit()
        cursor.close()
        connection.close()
        return True
    
    # Xoa san pham
    @staticmethod
    def delete_product(product_id: int) -> bool:
        connection = get_connection()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "DELETE FROM products WHERE id = %s",
                (product_id,)
            )
            connection.commit()
            print(f"Sản phẩm có ID {product_id} đã được xóa thành công.")
            return True
        except Exception as e:
            connection.rollback()
            print(f"Lỗi khi xóa sản phẩm: {e}")
            return False
        finally:
            cursor.close()
            connection.close()

    # Hien thi danh sach san pham
    @staticmethod
    def get_all_products() -> list[Product]:
        connection = get_connection()
        cursor = connection.cursor()
    
        products_list = []

        try:
            cursor.execute("SELECT id, name, brand, price, stock FROM products ORDER BY id")
            rows = cursor.fetchall()

            for row in rows:
                product = Product(
                    id=row[0],
                    name=row[1],
                    brand=row[2],
                    price=row[3],
                    stock=row[4]
                )
                products_list.append(product)

        except Exception as e:
            print(f"Lỗi khi lấy danh sách sản phẩm: {e}")
        finally:
            cursor.close()
            connection.close()

        return products_list
    
    # Tim kiem san pham
    @staticmethod
    def search_product(brand=None, min_price=None, max_price=None, stock=None) -> list[Product]:
        connection = get_connection()
        cursor = connection.cursor()

        query = "SELECT id, name, brand, price, stock FROM products WHERE 1=1"
        params = []

        if brand:
            query += " AND brand = %s"
            params.append(brand)

        if min_price is not None and max_price is not None:
            query += " AND price BETWEEN %s AND %s"
            params.extend([min_price, max_price])

        if stock is not None:
            query += " AND stock <= %s"
            params.append(stock)

        query += " ORDER BY id"
        product_list = []

        try:
            cursor.execute(query, tuple(params))
            rows = cursor.fetchall()

            for row in rows:
                product = Product(id=row[0], name=row[1], brand=row[2], price=row[3], stock=row[4])
                product_list.append(product)
            
        except Exception as e:
            print(f"Lỗi khi tìm kiếm sản phẩm: {e}")

        finally:
            cursor.close()
            connection.close()
        
        return product_list


