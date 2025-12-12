from .db_config import get_connection
from models.course import Course
from models.student import Student


class UniversityDAO:
    # Create table
    @staticmethod
    def create_table():
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students(
                id SERIAL primary key,
                name varchar(255) not null,
                email varchar(255) unique
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS courses(
                id SERIAL primary key,
                title varchar(255) not null,
                credits int not null
            );
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS enrollments(
                student_id int references students(id),
                course_id int references courses(id),
                grade decimal(5, 2),
                primary key(student_id, course_id)
            );
        """)

        connection.commit()
        cursor.close()
        connection.close()

    # --- Them sinh vien moi ---
    @staticmethod
    def add_student(student: Student):
        connection = get_connection()
        cursor = connection.cursor()

        # Kiem tra da ton tai sinh vien nay chua
        cursor.execute(
            "SELECT * FROM students WHERE email = %s""",
            (student.email,)    
        )
        if cursor.fetchone():
            print("Student already exists")
            return False
        
        # Them sinh vien
        cursor.execute(
            "INSERT INTO students(name, email) VALUES (%s, %s) RETURNING id",
            (student.name, student.email)
        )
        student.id = cursor.fetchone()[0]

        connection.commit()
        cursor.close()
        connection.close()
        return True
    
    # --- Them khoa hoc moi ---
    @staticmethod
    def add_course(course: Course):
        connection = get_connection()
        cursor = connection.cursor()

        # Kiem tra ton tai khoa hoc
        cursor.execute(
            "SELECT * FROM courses WHERE title = %s",
            (course.title,)
        )
        if cursor.fetchone():
            print("Course da ton tai")
            return False
        
        # Them khoa hoc moi
        cursor.execute(
            "INSERT INTO courses(title, credits) VALUES (%s, %s) RETURNING id",
            (course.title, course.credits)
        )
        course.id = cursor.fetchone()[0]

        connection.commit()
        cursor.close()
        connection.close()
        return True
    
    # --- Enrollment ---
    def enrollment_student(student_id, course_id):
        connection = get_connection()
        cursor = connection.cursor()

        # Kiem tra da ton tai sinh vien nay chua
        cursor.execute(
            "SELECT * FROM students WHERE id = %s""",
            (student_id,)    
        )
        if cursor.fetchone() is None:
            print("Student not found")
            return False
        
        # Kiem tra ton tai khoa hoc
        cursor.execute(
            "SELECT * FROM courses WHERE id = %s",
            (course_id,)
        )
        if cursor.fetchone() is None:
            print("Course khong ton tai")
            return False

        # Kiem tra enrollment da ton tai
        cursor.execute("""
            SELECT * FROM enrollments
            WHERE student_id = %s AND course_id = %s
        """, (student_id, course_id))
        if cursor.fetchone():
            print("Enroll da ton tai")
            return False
        
        cursor.execute("""
            INSERT INTO enrollments (student_id, course_id)
            VALUES (%s, %s)
            """, (student_id, course_id))
        
        connection.commit()
        cursor.close()
        connection.close()
        return True
    
    # display list student with grade
    def list_student_and_grades():
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT s.id, s.name, c.title, e.grade
            FROM enrollments e
            JOIN students s ON s.id = e.student_id 
            JOIN courses c ON c.id = e.course_id
            ORDER BY s.id
        """)

        rows = cursor.fetchall()

        cursor.close()
        connection.close()
        return rows
    
    # update grade
    def update_student_grade(student_id, course_id, grade):
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE enrollments
            SET grade = %s
            WHERE course_id = %s AND student_id = %s
        """, (grade, course_id, student_id))

        connection.commit()
        cursor.close()
        connection.close()
        return True

