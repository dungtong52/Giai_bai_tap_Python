def main():
    arr = list(map(int, input("Nhap mang cac so cach dau cach: ").split()))

    total = 0
    for i in arr:
        total += i

    print(total)

if __name__ == "__main__":
    main()