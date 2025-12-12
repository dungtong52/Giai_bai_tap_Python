import datetime
from decimal import Decimal


class Invoice:
    def __init__(self, customer_id: int, created_at: datetime, total_amount: Decimal):
        self.customer_id = customer_id
        self.created_at = created_at
        self.total_amount = total_amount