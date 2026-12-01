calculation_history = []

def add_history(calculation):
    """Menyimpan hasil perhitungan ke dalam riwayat."""
    calculation_history.append(calculation)

def show_history():
    """Menampilkan seluruh riwayat perhitungan."""
    if not calculation_history:
        print("Belum ada riwayat perhitungan.")
        return

    print("\n--- Riwayat Perhitungan ---")
    for number, item in enumerate(calculation_history, start=1):
        print(f"{number}. {item}")
