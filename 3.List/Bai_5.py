def main():
    rows = int(input("Nhap so dong: "))
    cols = int(input("Nhap so cot: "))

    matrix = []

    print("Nhap tung dong")

    for i in range(rows):
        row = list(map(int, input(f"Dong {i + 1}: ").split()))

        while len(row) != cols:
            print("Vuot qua so cot, nhap lai")
            row = list(map(int, input(f"Dong {i + 1}: ").split()))

        matrix.append(row)

    tong_chan = 0
    tong_le = 0

    for row in matrix:
        for value in row:
            if value % 2 == 0:
                tong_chan += value
            else:
                tong_le += value

    print("Mang ban dau: ")
    for row in matrix:
        print(row)
    print(f"Tong chan: {tong_chan}")
    print(f"Tong le: {tong_le}")

if __name__ == "__main__":
    main()