def main():
    try:
        number = int(input("Nhap so N: "))

        if number < 0:
            number = -number
        
        total = 0
        while number > 0:
            total += number % 10
            number //= 10
        
        print(f"Tong cac chu so: {total}")

    except ValueError:
        print("So nhap vao khong dung dinh dang")

if __name__ == "__main__":
    main()