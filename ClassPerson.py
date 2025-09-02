class Person:
    counter = 0

    def __init__(self, name, surname, year_of_birth, place_of_birth):
        self.name = name
        self.surname = surname
        self.year_of_birth = year_of_birth
        self.place_of_birth = place_of_birth
        Person.counter += 1

    def print_info(self):
        print(f"Name: {self.name}, surname: {self.surname}, year of birth: {self.year_of_birth}, place of birth: {self.place_of_birth}")

    def get_age(self, current_year):
        print(f"Age: {current_year - self.year_of_birth}")


p1 = Person('Elon', 'Musk', 1971, 'UAR')
p2 = Person('Sergei', 'Korolyov', 1907,'Russia')

p1.print_info()
p2.print_info()

p1.get_age(2025)
p2.get_age(2025)

print(Person.counter)