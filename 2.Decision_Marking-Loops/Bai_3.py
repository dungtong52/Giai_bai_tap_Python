def main():
    N = int(input())
    if N <= 0:
        print("Khong hop le")
        return
    
    sum = 0
    for i in range(1, N + 1):
        sum += i
        
    print(sum)

if __name__ == "__main__":
    main()
