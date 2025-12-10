def main():
    arr = list(map(int, input("Nhap cac phan tu: ").split()))

    # Tao diction luu tan suat
    freq = {}
    for num in arr:
        freq[num] = freq.get(num, 0) + 1
    
    # Loai bo phan tu trung lap
    unique_num = [num for num in arr if freq[num] == 1]

    if not unique_num:
        print("Khong co phan tu duy nhat trong mang")
    else:
        print("Mang sau khi loai bo: ")
        print(unique_num)

if __name__ == "__main__":
    main()