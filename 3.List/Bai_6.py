def main():
    arr = list(map(int, input("Nhap mang: ").split()))

    arr.sort(reverse=True)

    number = int(input("Nhap so can tim: "))

    print(f"Mang vua nhap: {arr}")
    print(f"So can tim co index: {arr.index(number)}")

if __name__ == "__main__":
    main()