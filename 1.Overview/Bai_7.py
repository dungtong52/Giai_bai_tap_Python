def main():
    age = int(input("Nhap tuoi nguoi dung: "))
    if age < 0:
        print("Tuoi khong hop le")
    else:
        print(f"Nam sinh: {2025-age}")

if __name__ == "__main__":
    main()