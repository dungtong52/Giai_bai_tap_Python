from gender import Gender

class Student:
    # Constructor
    def __init__(self, id=str, name=str, age=int, gender=Gender, address=str, phone_number=str):
        self.id = id
        self.name = name
        self.age = age
        self.gender = gender
        self.address = address
        self.phone_number = phone_number

    # Phương thuc nhap du lieu
    def input_data(self):
        self.id = input("Enter ID: ")
        self.name = input("Enter Name: ")
        self.age = int(input("Enter Age: "))

        # Check gender khi nhap
        while True:
            gender_input = input("Enter Gender (MALE/FEMALE/OTHER): ").upper()
            if gender_input in Gender.__members__:
                self.gender = Gender[gender_input]
                break
            else:
                print("Invalid gender!")

        self.address = input("Enter Address: ")
        self.phone_number = input("Enter Phone Number: ")

    # Hien thi thong tin sinh vien
    def display_data(self):
        print("\n ---- Student Info -----")
        print(f"ID: {self.id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Gender: {self.gender.value}")
        print(f"Address: {self.address}")
        print(f"Phone Number: {self.phone_number}")
