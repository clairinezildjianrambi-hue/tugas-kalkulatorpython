from operations import calculate
from history import add_history, show_history
from validation import get_number, get_operator

def main():
    print("=" * 42)
    print("       KALKULATOR SEDERHANA PYTHON")
    print("=" * 42)

    while True:
        print("\nMenu:")
        print("1. Hitung")
        print("2. Lihat riwayat")
        print("3. Keluar")

        choice = input("Pilih menu (1/2/3): ").strip()

        if choice == "1":
            number1 = get_number("Masukkan angka pertama: ")
            operator = get_operator()
            number2 = get_number("Masukkan angka kedua: ")

            try:
                result = calculate(number1, operator, number2)
                print(f"Hasil: {number1:g} {operator} {number2:g} = {result:g}")
                add_history(f"{number1:g} {operator} {number2:g} = {result:g}")
            except ZeroDivisionError as error:
                print(f"Error: {error}")
            except ValueError as error:
                print(f"Error: {error}")

        elif choice == "2":
            show_history()

        elif choice == "3":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih 1, 2, atau 3.")

if __name__ == "__main__":
    main()
