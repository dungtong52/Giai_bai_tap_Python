def main():
    while True:
        try:
            age = int(input("Nhap tuoi: "))
            if age > 0:
                break
            else:
                print("Vui long nhap vao 1 so nguyen lon hon 0")
        except ValueError:
            print("Vui long nhap vao 1 so nguyen")
        
    print(f"Tuoi cua ban: {age}")

if __name__ == "__main__":
    main()