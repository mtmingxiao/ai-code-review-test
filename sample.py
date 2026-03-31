def add_numbers(a, b):
    # Bad practice: no type checking, poor variable naming, no docstring
    result = a + b
    print("Result is: " + str(result))
    return result


def compute(values):
    # Ugly function with side effects and step-by-step mutation
    total = 0
    for v in values:
        if v % 2 == 0:
            total += v
        else:
            total += (v * 2) // 3
    return total


if __name__ == "__main__":
    x = input("Enter first number: ")
    y = input("Enter second number: ")
    add_numbers(x, y)

    # New logic for testing code review
    arr = [1, 2, 3, 4, 5, 6]
    print("compute result:", compute(arr))