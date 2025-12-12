from student import Student
from gender import Gender

students = []

def add_student():
    print("\n=== Them sinh vien ===")
    s= Student("", "", 0, Gender.MALE, "", "")
    s.input_data()
    students.append(s)
    print("Them sinh vien thanh cong")

def display_students():
    print("\n=== Danh sach sinh vien ===")
    if not students:
        print("Khong co sinh vien nao")
        return
    
    for idx, student in enumerate(students, start = 1):
        print(f"\n--- Sinh vien {idx} ---")
        student.display_data()

def search_student():
    print("\n=== Tim kiem sinh vien ===")
    keyword = input("Nhap ID hoac ten: ").lower()

    found = [student for student in students if keyword in id.lower() or keyword in student.name.lower()]

    if not found:
        print("Khong tim thay sinh vien")
        return

    print(f"Tim thay {len(found)} sinh vien")
    for s in found:
        s.display_data()

def delete_student():
    print("\n=== Xoa sinh vien ===")
    student_id = input("Nhap ID sinh vien can xoa: ")

    for student in students:
        if student.id == student_id:
            students.remove(student)
            print("Xoa thanh cong")
            return
        
    print("Khong tim thay sinh vien can xoa")

def update_student():
    print("\n=== Update sinh vien ===")
    student_id = input("Nhap ID sinh vien can update: ")

    for student in students:
        if student.id == student_id:
            print("Nhap lai thong tin: ")

            name = input("Ten: ")
            if name:
                student.name = name

            age = input("Tuoi: ")
            if age.isdigit():
                student.age = int(age)

            gender_input = input("Gioi tinh: ").upper()
            if gender_input in Gender.__members__:
                student.gender = Gender[gender_input]

            address = input("Address: ")
            if address:
                student.address = address

            phone = input("So dien thoai: ")
            if phone:
                student.phone = phone

            print("Cap nhat thanh cong")
            return
    print("Khong tim thay sinh vien de cap nhat")

def sort_students():
    print("\n=== Sắp xếp sinh viên ===")
    print("1. Theo tên A → Z")
    print("2. Theo tuổi tăng dần")
    choice = input("Chọn: ")

    if choice == "1":
        students.sort(key=lambda s: s.name.lower())
        display_students()

    elif choice == "2":
        students.sort(key= lambda s: s.age)
        display_students()
    else:
        print("Lua chon khong hop le")

def menu():
    while True:
        print("\n==== MENU ====")
        print("1. Them sinh vien")
        print("2. Hien thi danh sach sinh vien")
        print("3. Tim kiem sinh vien")
        print("4. Xoa sinh vien")
        print("5. Cap nhat thong tin sinh vien")
        print("6. Sap xep sinh vien")
        print("0. Thoat")
        choice = input("Nhap lua chon: ")

        match choice:
            case "1": add_student()
            case "2": display_students()
            case "3": search_student()
            case "4": delete_student()
            case "5": update_student()
            case "6": sort_students()
            case "0":
                print("Tam biet")
                break
            case _:
                print("Lua chon khong hop le")

if __name__ == "__main__":
    menu()