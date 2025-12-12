from decimal import Decimal


def get_positive_decimal(prompt):
    while True:
        try:
            value = Decimal(input(prompt)).quantize(Decimal('0.01'))
            if value >= 0:
                return value
            else:
                print("Giá trị phải không âm.")
        except Exception:
            print("Đầu vào không hợp lệ. Vui lòng nhập một số.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 0:
                return value
            else:
                print("Vui lòng nhập số không âm.")
        except ValueError:
            print("Đầu vào không hợp lệ. Vui lòng nhập một số nguyên.")