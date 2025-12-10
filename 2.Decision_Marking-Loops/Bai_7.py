def main():
    while True:
        try:
            canh_1 = int(input("Canh 1: "))
            canh_2 = int(input("Canh 2: "))
            canh_3 = int(input("Canh 3: "))
            break
        except ValueError:
            print("So nhap khong dung dinh dang")
    
    # Kiem tra canh hop le
    if canh_1 <= 0 or canh_2 <= 0 or canh_3 <= 0:
        print("Canh khong the am")
        return
    
    # Kiem tra dieu kien tam giac hop le
    if not (canh_1 + canh_2 > canh_3 and
            canh_1 + canh_3 > canh_2 and
            canh_2 + canh_3 > canh_1):
        print("Khong phai tam giac")
        return
    
    # Sap xep 3 canh
    a, b ,c = sorted([canh_1, canh_2, canh_3])

    # Kiem tra tam giac vuong
    if a*a + b*b == c*c:
        print("Tam giac vuong")
        return

    if canh_1 == canh_2 == canh_3:
        print("Tam giac deu")
    elif canh_1 == canh_2 or canh_1 == canh_3 or canh_2 == canh_3:
        print("Tam giac can")
    else:
        print("Tam giac thuong")

if __name__ == "__main__":
    main()