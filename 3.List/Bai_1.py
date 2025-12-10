def main():
    arr = list(map(int, input("Nhap cac so cach nhau boi dau cah: ").split()))

    if not arr:
        print("Mang rong")
        return

    arr_sort = sorted(arr, reverse=True)
    max_value = arr_sort[0]
    
    print(f"Mang dau tien: {arr}")
    print(f"Mang sau sap xep: {arr_sort}")
    print(f"So lon nhat: {max_value}")

if __name__ == "__main__":
    main()