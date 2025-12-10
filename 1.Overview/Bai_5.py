def main():
    tu_so_1 = int(input("Nhap tu so 1: "))
    tu_so_2 = int(input("Nhap tu so 2: "))
    mau_so_1 = int(input("Nhap mau so 1: "))
    mau_so_2 = int(input("Nhap mau so 2: "))
    result_tuso = tu_so_1 * mau_so_2 + tu_so_2 * mau_so_1
    result_mauso = mau_so_1 * mau_so_2
    print(f"ket qua: {result_tuso}/{result_mauso}")

if __name__ == "__main__":
    main()