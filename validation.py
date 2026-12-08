def get_number(prompt):
    """Meminta input angka sampai pengguna memasukkan angka yang valid."""
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Input harus berupa angka. Coba lagi.")


def get_operator():
    """Meminta operator matematika yang didukung."""
    valid_operators = ["+", "-", "*", "/"]

    while True:
        operator = input("Masukkan operator (+, -, *, /): ").strip()

        if operator in valid_operators:
            return operator
        else:
            print("Operator tidak valid. Gunakan +, -, *, atau /.")
