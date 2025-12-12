from decimal import Decimal


class InvoiceDetail:
    def __init__(self, invoice_id: int, product_id: int, quantity: int, unit_price: Decimal):
        self. invoice_id = invoice_id
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        