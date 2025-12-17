
def add(a, b): return a + b


def sub(a, b): return a - b


def mul(a, b): return a * b


def div(a, b): return a / b if b != 0 else "Error"


while True:
    print("\nOperations: add / sub / mul / div / quit")
    op = input("Choose operation: ").lower()
    if op == "quit":
        break
    a = float(input("First number: "))
    b = float(input("Second number: "))

    if op == "add":
        print("Result:", add(a, b))
    elif op == "sub":
        print("Result:", sub(a, b))
    elif op == "mul":
        print("Result:", mul(a, b))
    elif op == "div":
        print("Result:", div(a, b))
    else:
        print("Invalid operation")
