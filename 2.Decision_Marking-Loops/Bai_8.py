def main():
    # Kiem tra so nhap vao
    while True:
        try:
            number = int(input("Nhap so 100-999: "))
            if number < 100 or number > 999:
                print("So nhap khong hop le")
                continue
            break
        except ValueError:
            print("So nhap vao khong dung dinh dang")

    # Tach so
    donvi = number % 10
    chuc = (number // 10) % 10
    tram = number // 100

    # Chuyen chu so hang tram sang chu
    numbers = {
        1: "Mot",
        2: "Hai",
        3: "Ba",
        4: "Bon",
        5: "Nam",
        6: "Sau",
        7: "Bay",
        8: "Tam",
        9: "Chin"
    }
    tram_convert = f"{numbers[tram]} tram" 
    
    # Chuyen chu so hang chuc sang chu
    if chuc == 0:
        chuc_convert = ""
    elif chuc == 1:
        chuc_convert = "muoi"
    else:
        chuc_convert = f"{numbers[chuc].lower()} muoi"

    # Chuyen chu so hang don vi sang chu
    if donvi == 0:
        donvi_convert = ""
    elif donvi == 1:
        if chuc >= 2:
            donvi_convert = "mot"
        else:
            donvi_convert = "mot"
    elif donvi == 5:
        donvi_convert = "lam" if chuc >= 1 else "nam"
    else:
        donvi_convert = numbers[donvi].lower()
    
    parts = [tram_convert, chuc_convert, donvi_convert]

    # Ghep chuoi
    result = " ".join(part for part in parts if part)
    print(result)

if __name__ == "__main__":
    main()