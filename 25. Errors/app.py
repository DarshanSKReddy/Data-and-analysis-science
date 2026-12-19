# 1. SyntaxError (caught at runtime via exec)
try:
    exec('print("Hello, World!"')
except SyntaxError as e:
    print(f"1. SyntaxError: {e}")

# 2. ZeroDivisionError
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"2. ZeroDivisionError: {e}")

# 3. Logical Error (Runs fine, wrong output)
def add_numbers(num1, num2):
    return num1 - num2
print(f"3. Logical Error (expected 8): {add_numbers(5, 3)}")

# 4. NameError
variable_number_1 = 10

try:
    print(variable_number_1)
except NameError as e:
    print(f"4. NameError: {e}")
# 5. TypeError
try:
    print("2" + 2)
except TypeError as e:
    print(f"5. TypeError: {e}")

# 6. IndexError
try:
    my_list = [1, 2, 3]
    print(my_list[5])
except IndexError as e:
    print(f"6. IndexError: {e}")

# 7. KeyError
try:
    my_dict = {'name': 'John', 'age': 25}
    print(my_dict['gender'])
except KeyError as e:
    print(f"7. KeyError: {e}")

# 8. AttributeError
try:
    x = 10
    print(x.upper())
except AttributeError as e:
    print(f"8. AttributeError: {e}")

# 9. IndentationError (caught at runtime via exec)
try:
    exec('if True:\nprint("Indented incorrectly")')
except IndentationError as e:
    print(f"9. IndentationError: {e}")

# 10. ImportError
try:
    from math import non_existent_function
except ImportError as e:
    print(f"10. ImportError: {e}")

# 11. ValueError
try:
    int('abc')
except ValueError as e:
    print(f"11. ValueError: {e}")
