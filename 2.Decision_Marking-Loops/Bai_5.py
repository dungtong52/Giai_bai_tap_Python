def main():
    while True:
        try:
            month = int(input("Nhap so: "))
            match month:
                case 1 | 3 | 5 | 7 | 8 | 10 | 12:
                    print(f"Thang {month} co 31 ngay")
                    break
                case 4 | 6 | 9 | 11:
                    print(f"Thang {month} co 30 ngay")
                    break
                case 2:
                    print(f"Thang {month} co 28 hoac 29 ngay")
                    break
                case _:
                    print("Thang khong hop le")
    
        except ValueError:
             print("So nhap khong dung")

if __name__ == "__main__":
    main()