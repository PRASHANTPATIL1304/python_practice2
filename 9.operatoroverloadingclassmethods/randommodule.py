
# Import random module
import random

# 1. Generate random float
print("Random Number:", random.random())

# 2. Generate random integer
print("Random Integer:", random.randint(1, 100))

# 3. Generate random number from range
print("Random Range:", random.randrange(1, 50, 5))

# 4. Select random element
names = ["Prashant", "Amit", "Rahul", "Omkar"]

print("Random Choice:", random.choice(names))

# 5. Select multiple elements (repetition allowed)
print("Random Choices:", random.choices(names, k=2))

# 6. Select unique random elements
print("Random Sample:", random.sample(names, 2))

# 7. Shuffle list
numbers = [10, 20, 30, 40, 50]

random.shuffle(numbers)

print("Shuffled List:", numbers)

# 8. Generate random float within range
print("Random Uniform:", random.uniform(1, 10))
