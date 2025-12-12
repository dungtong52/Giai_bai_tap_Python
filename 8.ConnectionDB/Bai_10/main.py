from db.dao import UniversityDAO
from models.course import Course
from models.student import Student

def main():
    UniversityDAO.create_table()

    while True:
        print("\n===== MENU =====")
        print("1. Thêm sinh viên")
        print("2. Thêm khóa học")
        print("3. Ghi danh sinh viên vào khóa học")
        print("4. Hiển thị danh sách sinh viên và điểm")
        print("5. Cập nhật điểm")
        print("0. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            name = input("Name: ")
            email = input("Email: ")
            UniversityDAO.add_student(Student(name=name, email=email))

        elif choice == "2":
            title = input("Title: ")
            credits = int(input("Credits: "))
            UniversityDAO.add_course(Course(title=title, credits=credits))

        elif choice == "3":
            student_id = int(input("Student ID: "))
            course_id = int(input("Course ID: "))
            UniversityDAO.enrollment_student(student_id, course_id)

        elif choice == "4":
            rows = UniversityDAO.list_student_and_grades()
            for row in rows:
                print(f"ID {row[0]} | {row[1]} | Course: {row[2]} | Grade: {row[3]}")

        elif choice == "5":
            student_id = int(input("Student ID: "))
            course_id = int(input("Course ID: "))
            grade = float(input("Grade: "))
            UniversityDAO.update_student_grade(student_id, course_id, grade)

        elif choice == "0":
            print("Bye")
            break

        else:
            print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()