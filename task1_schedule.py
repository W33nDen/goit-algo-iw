# Завдання 1: Складання розкладу занять за допомогою жадібного алгоритму

class Teacher:
    """Клас для представлення викладача"""
    
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()


def create_schedule(subjects, teachers):
    """
    Функція для створення розкладу за допомогою жадібного алгоритму
    
    Args:
        subjects: множина предметів
        teachers: список викладачів
    
    Returns:
        список викладачів з призначеними предметами або None
    """
    uncovered_subjects = subjects.copy()
    schedule = []
    
    while uncovered_subjects:
        # Знайти кращого викладача на цьому етапі
        best_teacher = None
        max_coverage = 0
        
        for teacher in teachers:
            # Перевірити, чи вже призначений
            if teacher in schedule:
                continue
            
            # Порахувати кількість предметів, які може покрити
            coverage = len(teacher.can_teach_subjects & uncovered_subjects)
            
            if coverage > 0:
                # Якщо краще покриття або те саме, але молодший
                if coverage > max_coverage or (coverage == max_coverage and 
                                                (best_teacher is None or teacher.age < best_teacher.age)):
                    best_teacher = teacher
                    max_coverage = coverage
        
        # Якщо не знайдено жодного викладача
        if best_teacher is None:
            return None
        
        # Призначити предмети викладачу
        best_teacher.assigned_subjects = best_teacher.can_teach_subjects & uncovered_subjects
        uncovered_subjects -= best_teacher.assigned_subjects
        schedule.append(best_teacher)
    
    return schedule


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    # Створення списку викладачів
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', {'Біологія'}),
    ]
    
    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)
    
    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
