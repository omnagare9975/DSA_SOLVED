def add(a, b): return a + b
def subtract(a, b): return a - b
def multiply(a, b): return a * b
def divide(a, b): return a / b if b != 0 else "Cannot divide by zero"

operations = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide
}

def calculator(operator, a, b):
    return operations.get(operator)(a ,b)

print(calculator("multiply", 4, 2))  # Output: 8
