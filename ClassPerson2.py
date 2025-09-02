class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        print('Person created')

    def say_hello(self):
        print(f'{self.name} says Hello!')

class Student(Person):
    def __init__(self, name, age, average_grade):
        super().__init__(name, age)
        self.average_grade = average_grade
        print("Student created")

    def study(self):
        print(f'{self.name} studies')

class Teacher(Person):
    def __init__(self, name, age, specialty):
        super().__init__(name, age)
        self.specialty = specialty
        print("Teacher created")

    def teach(self):
        print(f'{self.name} teaches')

s1 = Student('Mike',20,4.5)
t1 = Teacher('Katy',45, 'Physics')

s1.say_hello()
t1.say_hello()

s1.study()
t1.teach()