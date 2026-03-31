def add_numbers(a, b):
    # Bad practice: no type checking, poor variable naming, no docstring
    result = a + b
    print("Result is: " + str(result))
    return result
    

if __name__ == "__main__":
    x = input("Enter first number: ")
    y = input("Enter second number: ")
    add_numbers(x, y)