def main():
    a = int(input("Nhap so a: "))
    b = int(input("Nhap so b: "))
    tong = a + b
    hieu = a - b
    tich = a * b
    thuong = a / b
    du = a % b
    print(f"a = {a} va b = {b}")
    print(f"Tong 2 so a + b = {tong}")
    print(f"Hieu 2 so a - b = {hieu}")
    print(f"Thuong 2 so a / b = {thuong}")
    print(f"Du 2 so a % b = {du}")
    print(f"Tich 2 so a * b = {tich}")

if __name__ == "__main__":
    main()