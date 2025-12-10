def main():
    arr = list(map(int, input("Nhap mang: ").split()))
    arr_mirror = []

    if not arr:
        print("Mang rong")
        return

    for i in range(0, len(arr)):
        arr_mirror.append(arr[len(arr) - i - 1])

    print(f"Mang ban dau: {arr}")
    print(f"Mang sau dao nguoc: {arr_mirror}")

if __name__ == "__main__":
    main()