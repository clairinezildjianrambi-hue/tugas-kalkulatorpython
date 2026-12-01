def calculate(number1, operator, number2):
    """Melakukan operasi matematika dasar."""
    if operator == "+":
        return number1 + number2
    elif operator == "-":
        return number1 - number2
    elif operator == "*":
        return number1 * number2
    elif operator == "/":
        if number2 == 0:
            raise ZeroDivisionError("Bilangan tidak dapat dibagi dengan nol.")
        return number1 / number2
    else:
        raise ValueError("Operator tidak dikenali.")
from operations import calculate
calculate(10, "+", 5)
