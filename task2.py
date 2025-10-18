import random

def get_numbers_ticket(min: int, max: int, quantity: int) -> list:
    if min < 1 or max > 1000 or min > max or quantity > (max - min + 1):
        return []
    numbers = random.sample(range(min, max + 1), quantity)
    return sorted(numbers)

# tests
print(get_numbers_ticket(1, 49, 6))
print(get_numbers_ticket(10, 20, 5))
print(get_numbers_ticket(1, 5, 10))