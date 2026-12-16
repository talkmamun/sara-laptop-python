
from abc import ABC, abstractmethod
import json, os

# ==========================================
# Parent Abstract Class
# ==========================================

class Student(ABC):

    def __init__(self, student_id="", student_name="",  age="", department="", phoneno="", email="", pin="1234"):

        self.student_id   = student_id
        self.student_name = student_name

        # Encapsulation: Private Attribute
        
        self.age = age
        self.department = department
        self._phoneno = phoneno  # Protected

        self.__email = email  # Private 
        self.__pin = pin      # Private   
       

    # Encapsulation: Getter
    @property
    def email(self):
        return self.__email
    

    # Encapsulation: Setter
    @email.setter
    def email(self, new_email):
        if new_email and "@" not in new_email:
            raise ValueError("Invalid email address")

        self.__email = new_email

    # Parent Method
    def display_info(self):
        print("Student ID :", self.student_id)
        print("Student Name :", self.student_name)
        print("Email :", self.email)
        print("Age :", self.age)
        


    @abstractmethod
    def get_student_type(self):
        pass

    # Method Overloading using *args
    def calculate_result(self, *marks):

        if len(marks) == 0:
            return 0

        total = sum(marks)
        average = total / len(marks)

        return average


    @abstractmethod
    def to_dict(self):

        return {
            "student_id": self.student_id,
            "student_name": self.student_name,
            "age": self.age,
            "department": self.department,
            "phoneno": self._phoneno,
            "email": self.email,
            "student_type": self.get_student_type()
        }

# ==========================================
# Undergraduate Student
# ==========================================

class UndergraduateStudent(Student):

    def __init__(self,   student_id="", student_name="", age="", department="", phoneno="", email="", pin="1234" ,  subject_name=""):
        super().__init__( student_name=student_name, student_id=student_id, age=age, department=department, phoneno=phoneno, email=email, pin=pin)
       
        self.subject_name = subject_name

    # Method Overriding
    def display_info(self):
        super().display_info()
        print("Department :", self.department)
        print("Subject Name :", self.subject_name)
        print("Student Type :", self.get_student_type())

    def get_student_type(self):
        return "Undergraduate Student"


    def to_dict(self):

        data = super().to_dict()
    
        data["subject_name"] = self.subject_name

        return data

# ==========================================
# Graduate Student
# ==========================================

class GraduateStudent(Student):

    def __init__(self, student_id="", student_name="", age="",  department="", phoneno="", email="", pin="" ,      research_topic="", ):

        super().__init__(student_id=student_id, student_name=student_name, age=age, department=department, phoneno=phoneno, email=email, pin=pin)
        self.research_topic = research_topic

    # Method Overriding
    def display_info(self):
        super().display_info()
        print("Research Topic :", self.research_topic)
        print("Student Type :", self.get_student_type())

    def get_student_type(self):
        return "Graduate Student"

    def to_dict(self):

        data = super().to_dict()

        data["research_topic"] = self.research_topic

        return data


#----------------------------------------------------------
def save_students(student_list, file_name):

    student_data = []

    for student in student_list:

        student_data.append(student.to_dict())

    with open(file_name, "w", encoding="utf-8") as file:

        json.dump(
            student_data,
            file,
            indent=4
        )

    print("Student data saved successfully!")


#------------------------------------------------------------
def load_students(file_name):

    try:

        with open(file_name, "r", encoding="utf-8") as file:

            student_data = json.load(file)

        return student_data

    except FileNotFoundError:

        print("Student file not found!")

        return []

    except json.JSONDecodeError:

        print("Invalid JSON file!")

        return []
    
#------------------------------------------------------------
def display_students(file_name):

    student_data = load_students(file_name)

    for student in student_data:

        print("--------------------------")

        for key, value in student.items():

            print(f"{key}: {value}")


#------------------------------------------------------------
def create_student_objects(student_data):

    student_list = []

    for data in student_data:

        if data["student_type"] == "Undergraduate Student":

            student = UndergraduateStudent(
                student_id=data["student_id"],
                student_name=data["student_name"],
                age=data["age"],
                department=data["department"],
                phoneno=data["phoneno"],
                email=data["email"],
                subject_name=data["subject_name"]
            )

        elif data["student_type"] == "Graduate Student":

            student = GraduateStudent(
                student_id=data["student_id"],
                student_name=data["student_name"],
                research_topic=data["research_topic"],
                email=data["email"]
            )

        else:
            continue

        student_list.append(student)

    return student_list



# ==========================================
# Main Program
# ==========================================

#us = UndergraduateStudent(  101, "US.AAAA", "Mathematics", "us@gmail.com" )

us = UndergraduateStudent(
    
    student_name="US.AAAA",
    student_id=101,
    age=22,
    department="CSE",
    email="us@gmail.com",
    subject_name="Mathematics"
)


gs = GraduateStudent(
    
    student_name="GS.BBBB",
    student_id=501,
    age=31,
    research_topic="Data Science",
    email="gs@gmail.com"
)


print("\n========== Test ==========\n")

print("Pin Access from main block(test) : " ,      us._Student__pin)        # Pin Private 
print("email Access from main block(test) : " ,    us._Student__email)      # email private
print("Phone no Access from main block(test) : " , us._phoneno)             # phone no protected


print("\n========== Start ==========\n")


# Polymorphism
student_list = [us, gs]

for student in student_list:
    print("--------------------------")
    student.display_info()

#=========Save data to File ===================

for student in student_list:
    student_data = student.to_dict()
    print("\nStudent Data Dictionary : ", student_data)



# ==========================================
# Save Student Data
# ==========================================

file_name = "students.json"

save_students(student_list, file_name)


# ==========================================
# Load Student Data
# ==========================================

student_data = load_students(file_name)  # Load student data at List 


# Convert dictionaries into objects
loaded_students = create_student_objects(student_data)


# ==========================================
# Display Loaded Student Data
# ==========================================

print("\n========== Loaded Student Records ==========\n")

for student in loaded_students:

    print("--------------------------")

    student.display_info()


print("\n========== End ==========")





# Method Overloading
print("\n========== Result Calculation ==========")

print("Two Subjects Average :", us.calculate_result(60, 90))

print("Three Subjects Average :",
      us.calculate_result(70, 90, 85))


# Encapsulation
print("\n========== Email Update ==========")

us.email = "newus@gmail.com"
print("Updated Email :", us.email)


print("\n========== End ==========")
