def main():
    name = input("Ten san pham: ")
    quantity = int(input("So luong: "))
    price = float(input("Gia: "))

    print(f"San pham: {name}")
    print(f"So luong: {quantity}")
    print(f"Don gia: {price}")
    print(f"Thanh tien: {quantity * price}")

if __name__ == "__main__":
    main()