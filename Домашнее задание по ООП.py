# from functools import total_ordering
#
# @total_ordering
class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def __str__(self):
        return (f'Имя: {self.name}\n'
              f'Фамилия: {self.surname}\n'
              f'Средняя оценка за домашние задания: {self.medium_rate()}\n'
              f'Курсы в процессе изучения: {self.courses_in_progress}\n'
              f'Завершенные курсы: {self.finished_courses}\n')

    def __eq__(self, other):
        return self.medium_rate() == other.medium_rate()

    def __ne__(self, other):
        return self.medium_rate() != other.medium_rate()

    def __lt__(self, other):
        return self.medium_rate() < other.medium_rate()

    def __gt__(self, other):
        return self.medium_rate() > other.medium_rate()

    def __le__(self, other):
        return self.medium_rate() <= other.medium_rate()

    def __ge__(self, other):
        return self.medium_rate() >= other.medium_rate()

    def medium_rate(self):
        if len(self.grades) > 0:
            medium_rate = 0
            course_count = 0
            for course in self.grades:
                medium_rate += sum(self.grades[course])
                course_count += len(self.grades[course])
            medium_rate /= course_count
            return round(medium_rate,1)
        else:
            medium_rate = "У данного студента еще нет оценок"
            return medium_rate

    def rate_lec(self, lecturer, rate, course):
        if (isinstance(lecturer, Lecturer) and type(rate) == int and 0 <= rate <= 10 and
                course in lecturer.courses_attached and course in self.courses_in_progress):
            if course in lecturer.grades:
                lecturer.grades[course] += [rate]
            else:
                lecturer.grades[course] = [rate]



class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

    def __str__(self):
        return f'Имя: {self.name}\nФамилия: {self.surname}'


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def __str__(self):
        parent_str = super().__str__()
        return f'{parent_str}\nСредняя оценка за лекции: {self.medium_rate()}'

    def __eq__(self, other):
        return self.medium_rate() == other.medium_rate()

    def __ne__(self, other):
        return self.medium_rate() != other.medium_rate()

    def __lt__(self, other):
        return self.medium_rate() < other.medium_rate()

    def __gt__(self, other):
        return self.medium_rate() > other.medium_rate()

    def __le__(self, other):
        return self.medium_rate() <= other.medium_rate()

    def __ge__(self, other):
        return self.medium_rate() >= other.medium_rate()

    def medium_rate(self):
        if len(self.grades) > 0:
            medium_rate = 0
            course_count = 0
            for course in self.grades:
                medium_rate += sum(self.grades[course])
                course_count += len(self.grades[course])
            medium_rate /= course_count
            return round(medium_rate,1)
        else:
            medium_rate = "У данного лектора нет оценок за лекции"
            return medium_rate

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'


def medim_student_rate(students, course):
    medium_rate = 0
    course_count = 0
    for student in students:
        if course in student.grades:
            medium_rate += sum(student.grades[course])
            course_count += len(student.grades[course])
    return medium_rate / course_count


def medium_lecturer_rate(lecturers, course):
    medium_rate = 0
    course_count = 0
    for lecturer in lecturers:
        if course in lecturer.grades:
            medium_rate += sum(lecturer.grades[course])
            course_count += len(lecturer.grades[course])
    return medium_rate / course_count


best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']
best_student.courses_in_progress += ['Git']
best_student.courses_in_progress += ['C++']
best_student.finished_courses += ['English']

bad_student = Student('Anton', 'Zhemaev', 'MAN')
bad_student.courses_in_progress += ['Python']
bad_student.courses_in_progress += ['Git']
bad_student.courses_in_progress += ['English']
bad_student.courses_in_progress += ['C++']

cool_reviewer = Reviewer('Some', 'Buddy')
cool_reviewer.courses_attached += ['Python']
cool_reviewer.courses_attached += ['Git']
cool_reviewer.courses_attached += ['C++']
cool_reviewer.courses_attached += ['English']

bad_reviewer = Reviewer('Bad', 'Man')
bad_reviewer.courses_attached += ['Python']
bad_reviewer.courses_attached += ['Как стать богом']
bad_reviewer.courses_attached += ['Правильная чистка ушей']

cool_lecturer = Lecturer("Oleg", "Ivanov")
cool_lecturer.courses_attached += ['Python', 'Git', 'C++', 'Englis']

bad_lecturer = Lecturer('Ivan', 'Shumkin')
bad_lecturer.courses_attached += ['Python', 'Git', 'C++', 'Englis']


cool_reviewer.rate_hw(best_student, 'Python', 9)
cool_reviewer.rate_hw(best_student, 'Python', 7)
bad_reviewer.rate_hw(best_student, 'Python', 3)
bad_reviewer.rate_hw(best_student, 'Python', 4)
cool_reviewer.rate_hw(best_student, 'Python', 7)
cool_reviewer.rate_hw(best_student, 'Git', 3)
cool_reviewer.rate_hw(best_student, 'Git', 7)
cool_reviewer.rate_hw(best_student, 'C++', 9)
cool_reviewer.rate_hw(best_student, 'C++', 9)
cool_reviewer.rate_hw(best_student, 'C++', 8)

bad_reviewer.rate_hw(bad_student, 'Python', 3)
cool_reviewer.rate_hw(bad_student, 'Python', 4)
cool_reviewer.rate_hw(bad_student, 'Python', 6)
cool_reviewer.rate_hw(bad_student, 'Python', 4)
bad_reviewer.rate_hw(bad_student, 'Python', 7)
cool_reviewer.rate_hw(bad_student, 'Git', 3)
bad_reviewer.rate_hw(bad_student, 'Git', 2)
cool_reviewer.rate_hw(bad_student, 'C++', 5)
cool_reviewer.rate_hw(bad_student, 'C++', 4)
cool_reviewer.rate_hw(bad_student, 'C++', 3)



best_student.rate_lec(cool_lecturer,6,'Python')
best_student.rate_lec(cool_lecturer,5,'Python')
best_student.rate_lec(cool_lecturer,6,'Python')
best_student.rate_lec(cool_lecturer,3,'English')
best_student.rate_lec(cool_lecturer,7,'C++')
best_student.rate_lec(cool_lecturer,3,'C++')
best_student.rate_lec(cool_lecturer,3,'Python')
bad_student.rate_lec(cool_lecturer,3,'Python')
bad_student.rate_lec(cool_lecturer,3,'C++')
bad_student.rate_lec(cool_lecturer,6,'C++')
bad_student.rate_lec(cool_lecturer,3,'English')
bad_student.rate_lec(cool_lecturer,3,'Python')
bad_student.rate_lec(cool_lecturer,3,'Python')
# bad_student.rate_lec(bad_lecturer,3,'Python')

print(best_student)
print(bad_student)
print(cool_reviewer)
print(bad_reviewer)
print(cool_lecturer)
print(bad_lecturer)
print(medim_student_rate([best_student, bad_student], 'Python'))
print(medium_lecturer_rate([cool_lecturer, bad_lecturer], "Python"))