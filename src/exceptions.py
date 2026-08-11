try:
    # Some code that may raise an exception
    result = 10 / 0  # This will raise a ZeroDivisionError
except ZeroDivisionError as e:
    print(f"Error: {e}. Division by zero is not allowed.")

try:
    # Some code that may raise an exception
    result = int("abc")  # This will raise a ValueError
except ValueError as e:
    print(f"Error: {e}. Invalid literal for int() with base 10.")

try:
    # Some code that may raise an exception
    my_list = [1, 2, 3]
    print(my_list[5])  # This will raise an IndexError
except IndexError as e:
    print(f"Error: {e}. List index out of range.")
try:
    # Some code that may raise an exception
    my_dict = {"a": 1, "b": 2}
    print(my_dict["c"])  # This will raise a KeyError
except KeyError as e:
    print(f"Error: {e}. Key not found in dictionary.")
try:
    # Some code that may raise an exception
    import non_existent_module  # This will raise a ModuleNotFoundError
except ModuleNotFoundError as e:
    print(f"Error: {e}. Module not found.")
try:
    # Some code that may raise an exception
    with open(
        "non_existent_file.txt", "r"
    ) as file:  # This will raise a FileNotFoundError
        content = file.read()
except FileNotFoundError as e:
    print(f"Error: {e}. File not found.")
