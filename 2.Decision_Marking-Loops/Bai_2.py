def main():
    number = int(input())
    match number:
        case 1:
            print("Chu nhat")
        case 2:
            print("Thu hai")
        case 3:
            print("Thu ba")
        case 4:
            print("Thu tu")
        case 5:
            print("Thu nam")
        case 6:
            print("Thu sau")
        case 7:
            print("Thu bay")
        case _:
            print("Khong hop le")

if __name__ == "__main__":
    main()