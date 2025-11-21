import json

class Student:
    def __init__(self, name, age, grades):
        self.name = name
        self.age = age
        self.grades = grades

    @staticmethod
    def read_json(filename):
        with open(filename, "r") as file:
            data = json.load(file)

        students_list = []
        for s in data["students"]:
            student_obj = Student(
                name=s["name"],
                age=s["age"],
                grades=s["grades"]
            )
            students_list.append(student_obj)

        return students_list

    def calculate_average(self):
        return sum(self.grades) / len(self.grades)

    @staticmethod
    def write_json(students, output_filename):
        result = {}

        for student in students:
            avg = student.calculate_average()
            result[student.name] = round(avg, 2)

        with open(output_filename, "w") as file:
            json.dump(result, file, indent=4)

        return result


students = Student.read_json("students.json")
output = Student.write_json(students, "averages.json")
print(output)
