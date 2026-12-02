
import tkinter as tk
from tkinter import messagebox
from operations import calculate

# Membuat jendela aplikasi
root = tk.Tk()
root.title("Kalkulator Sederhana")
root.geometry("350x600")
root.resizable(False, False)
root.configure(bg="#202020")

# Layar kalkulator
display = tk.Entry(
    root,
    font=("Arial", 25),
    justify="right",
    bd=0,
    bg="#303030",
    fg="white"
)
display.pack(fill="x", padx=15, pady=15, ipady=12)

# Fungsi tombol angka dan operator
def tekan(nilai):
    display.insert(tk.END, nilai)

# Fungsi hapus
def hapus():
    display.delete(0, tk.END)

# Fungsi menghitung
def hitung():
    try:
        teks = display.get()
        operator = None

        for op in ["+", "-", "*", "/"]:
            if op in teks[1:]:
                operator = op
                break

        if operator is None:
            return

        bagian = teks.split(operator)
        angka1 = float(bagian[0])
        angka2 = float(bagian[1])

        hasil = calculate(angka1, operator, angka2)

        # Menyimpan riwayat
        riwayat.insert(
            tk.END,
            f"{teks} = {hasil}"
        )

        display.delete(0, tk.END)
        display.insert(0, str(hasil))

    except ZeroDivisionError as e:
        messagebox.showerror("Error", str(e))
        hapus()

    except (ValueError, IndexError):
        messagebox.showerror("Error", "Input tidak valid!")
        hapus()

# Tombol kalkulator
tombol = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("C", "0", "=", "+")
]

frame = tk.Frame(root, bg="#202020")
frame.pack(expand=True, fill="both", padx=10, pady=5)

for i, baris in enumerate(tombol):
    for j, nilai in enumerate(baris):

        if nilai == "C":
            perintah = hapus
        elif nilai == "=":
            perintah = hitung
        else:
            perintah = lambda x=nilai: tekan(x)

        warna = "#ff9500" if nilai in ["+", "-", "*", "/", "="] else "#404040"

        tombol_gui = tk.Button(
            frame,
            text=nilai,
            font=("Arial", 20, "bold"),
            bg=warna,
            fg="white",
            bd=0,
            command=perintah
        )

        tombol_gui.grid(
            row=i,
            column=j,
            sticky="nsew",
            padx=4,
            pady=4
        )

for i in range(4):
    frame.rowconfigure(i, weight=1)
    frame.columnconfigure(i, weight=1)

# Bagian riwayat perhitungan
judul_riwayat = tk.Label(
    root,
    text="Riwayat Perhitungan",
    font=("Arial", 13, "bold"),
    bg="#202020",
    fg="white"
)
judul_riwayat.pack(pady=5)

riwayat = tk.Listbox(
    root,
    height=5,
    font=("Arial", 11),
    bg="#303030",
    fg="white",
    bd=0
)
riwayat.pack(fill="both", padx=15, pady=5)

# Tombol hapus riwayat
def hapus_riwayat():
    riwayat.delete(0, tk.END)

tk.Button(
    root,
    text="Hapus Riwayat",
    font=("Arial", 10),
    bg="#ff9500",
    fg="white",
    bd=0,
    command=hapus_riwayat
).pack(pady=5)

# Menjalankan aplikasi
root.mainloop()