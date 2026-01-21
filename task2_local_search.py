# Завдання 2: Локальний пошук - мінімізація функції Сфери

import random
import math


def sphere_function(x):
    """Функція Сфери: f(x) = sum(xi^2)"""
    return sum(xi ** 2 for xi in x)


def generate_random_point(bounds):
    """Генерує випадкову точку в межах"""
    return [random.uniform(bound[0], bound[1]) for bound in bounds]


def get_neighbor(x, bounds, step=0.1):
    """Генерує сусіда точки з невеликою зміною"""
    neighbor = x.copy()
    for i in range(len(neighbor)):
        neighbor[i] += random.uniform(-step, step)
        # Обмеження в межах
        neighbor[i] = max(bounds[i][0], min(bounds[i][1], neighbor[i]))
    return neighbor


def hill_climbing(func, bounds, iterations=1000, epsilon=1e-6):
    """
    Алгоритм Hill Climbing (Підйом на гору)
    """
    # Початкова випадкова точка
    current = generate_random_point(bounds)
    current_value = func(current)
    
    for i in range(iterations):
        # Генеруємо сусіда
        neighbor = get_neighbor(current, bounds)
        neighbor_value = func(neighbor)
        
        # Якщо сусід кращий, переходимо до нього
        if neighbor_value < current_value:
            # Перевірка критерію зупинки
            if abs(current_value - neighbor_value) < epsilon:
                return neighbor, neighbor_value
            current = neighbor
            current_value = neighbor_value
        else:
            # Якщо не знайдено кращого сусіда, зупиняємось
            if abs(current_value - neighbor_value) < epsilon:
                return current, current_value
    
    return current, current_value


def random_local_search(func, bounds, iterations=1000, epsilon=1e-6):
    """
    Випадковий локальний пошук
    """
    # Початкова випадкова точка
    best = generate_random_point(bounds)
    best_value = func(best)
    
    for i in range(iterations):
        # Генеруємо нову випадкову точку
        candidate = generate_random_point(bounds)
        candidate_value = func(candidate)
        
        # Якщо знайдено краще рішення
        if candidate_value < best_value:
            # Перевірка критерію зупинки
            if abs(best_value - candidate_value) < epsilon:
                return candidate, candidate_value
            best = candidate
            best_value = candidate_value
    
    return best, best_value


def simulated_annealing(func, bounds, iterations=1000, temp=1000, cooling_rate=0.95, epsilon=1e-6):
    """
    Алгоритм імітації відпалу (Simulated Annealing)
    """
    # Початкова випадкова точка
    current = generate_random_point(bounds)
    current_value = func(current)
    
    best = current.copy()
    best_value = current_value
    
    temperature = temp
    
    for i in range(iterations):
        # Перевірка температури
        if temperature < epsilon:
            break
        
        # Генеруємо сусіда
        neighbor = get_neighbor(current, bounds)
        neighbor_value = func(neighbor)
        
        # Розрахунок різниці
        delta = neighbor_value - current_value
        
        # Якщо сусід кращий або приймаємо з ймовірністю
        if delta < 0 or random.random() < math.exp(-delta / temperature):
            current = neighbor
            current_value = neighbor_value
            
            # Оновлюємо краще рішення
            if current_value < best_value:
                if abs(best_value - current_value) < epsilon:
                    return current, current_value
                best = current.copy()
                best_value = current_value
        
        # Зниження температури
        temperature *= cooling_rate
    
    return best, best_value


if __name__ == "__main__":
    # Межі для функції
    bounds = [(-5, 5), (-5, 5)]
    
    # Виконання алгоритмів
    print("Hill Climbing:")
    hc_solution, hc_value = hill_climbing(sphere_function, bounds)
    print(f"Розв'язок: {hc_solution}")
    print(f"Значення: {hc_value}")
    
    print("\nRandom Local Search:")
    rls_solution, rls_value = random_local_search(sphere_function, bounds)
    print(f"Розв'язок: {rls_solution}")
    print(f"Значення: {rls_value}")
    
    print("\nSimulated Annealing:")
    sa_solution, sa_value = simulated_annealing(sphere_function, bounds)
    print(f"Розв'язок: {sa_solution}")
    print(f"Значення: {sa_value}")
